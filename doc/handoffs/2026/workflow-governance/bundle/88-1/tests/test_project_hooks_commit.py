"""Ticket 88, items B, C and E: the check of a commit, bound at git's own hook (reference project-hooks.md,
sections 2, 3 and 6).

Each test turns the hooks on in a target project of its own with the real command, then commits with the
real git, so the real hook file and the project's own copy of index_pins.py run.
"""

from __future__ import annotations

import sys
from pathlib import Path

from project_hooks_support import (
    ABORTED,
    COPY,
    FIX_MISMATCH,
    FIX_NO_LEAF,
    FIX_SEALED,
    INDEX,
    LEAF,
    LEAF_TEXT,
    NO_PYTHON,
    NO_SCRIPT,
    OTHER_LEAF,
    ROW_LINE,
    Project,
    change_leaf,
    git_program,
    index_text,
    installed_project,
    refusal_lines,
    row,
    run,
    text_digest,
)

REFUSED_ONE: list[str] = ["COMMIT REFUSED (1)", f"INDEX_PIN_MISMATCH {INDEX} row {ROW_LINE}", FIX_MISMATCH]


def test_a_commit_whose_row_and_leaf_agree_is_made(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    change_leaf(project)
    assert project.pins("--write").code == 0
    project.git("add", "--", INDEX)
    before = project.tip()
    result = project.commit("invoice total includes tax")
    assert result.code == 0, result.text()
    assert project.tip() != before
    assert project.pins("--check", "--tree", "HEAD").stdout == "COMMIT PASS 1\n"


def test_a_commit_whose_row_and_leaf_disagree_is_refused_with_the_code_the_row_and_the_fix(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    change_leaf(project)
    before = project.tip()
    result = project.commit("leaf without its row")
    assert result.code != 0, result.text()
    assert refusal_lines(result) == REFUSED_ONE, result.text()
    assert ABORTED in result.all_lines, result.text()
    assert project.tip() == before
    assert project.staged() == [LEAF]


def test_no_verify_does_not_skip_the_check(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    change_leaf(project)
    before = project.tip()
    result = project.commit("leaf without its row", "--no-verify")
    assert result.code != 0, result.text()
    assert refusal_lines(result) == REFUSED_ONE, result.text()
    assert project.tip() == before


def test_the_fix_the_refusal_names_lets_the_next_commit_through(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    changed = change_leaf(project)
    assert project.commit("leaf without its row").code != 0
    fixed = project.pins("--write")
    assert fixed.code == 0, fixed.text()
    project.git("add", "--", INDEX)
    result = project.commit("leaf with its row")
    assert result.code == 0, result.text()
    shown = project.git("show", f"HEAD:{INDEX}")
    assert f"`sha256:{text_digest(changed)}`" in shown


def test_only_a_branch_that_moves_is_judged(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    project.git("branch", "side")
    remote = tmp_path / "remote.git"
    project.git("init", "-q", "--bare", str(remote))
    project.git("push", "-q", str(remote), "main")
    project.git("remote", "add", "origin", str(remote))
    blind = project.sandbox.no_python()
    project.write("notes.txt", "a note\n")
    steps: list[tuple[str, ...]] = [
        ("tag", "v1"),
        ("stash", "-q", "-u"),
        ("stash", "pop", "-q"),
        ("branch", "-d", "side"),
        ("fetch", "-q", "origin"),
        ("checkout", "-q", "--detach"),
        ("add", "notes.txt"),
        ("commit", "-q", "-m", "a detached commit"),
        ("checkout", "-q", "main"),
    ]
    for step in steps:
        result = project.git_result(*step, env=blind)
        assert result.code == 0, f"git {' '.join(step)}\n{result.text()}"
        assert NO_PYTHON not in result.all_lines, f"git {' '.join(step)}\n{result.text()}"
    change_leaf(project)
    for step in (("commit", "-q", "-m", "on main"), ("branch", "newer")):
        result = project.git_result(*step, env=blind)
        assert result.code != 0, f"git {' '.join(step)}\n{result.text()}"
        assert NO_PYTHON in result.all_lines, f"git {' '.join(step)}\n{result.text()}"


def test_a_rebase_is_judged_once_at_its_last_commit(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    project.git("checkout", "-q", "-b", "feature")
    change_leaf(project)
    project.commit_without_hooks("leaf first, its row in the next commit")
    assert project.pins("--write").code == 0
    project.git("add", "--", INDEX)
    assert project.commit("the row").code == 0
    project.git("checkout", "-q", "main")
    project.write("CHANGELOG.md", "# Changes\n")
    project.git("add", "--", "CHANGELOG.md")
    assert project.commit("changelog").code == 0
    result = project.git_result("rebase", "-q", "main", "feature")
    assert result.code == 0, result.text()
    assert project.git("merge-base", "--is-ancestor", "main", "feature") == ""
    assert project.pins("--check", "--tree", "feature").stdout == "COMMIT PASS 1\n"


def test_a_branch_created_or_reset_to_a_commit_that_disagrees_is_refused(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    good = project.tip()
    change_leaf(project)
    bad = project.commit_without_hooks("made where the hook did not run")
    created = project.git_result("branch", "copy", bad)
    assert created.code != 0, created.text()
    assert refusal_lines(created) == REFUSED_ONE, created.text()
    assert project.git_result("rev-parse", "--verify", "-q", "refs/heads/copy").code != 0
    back = project.git_result("reset", "-q", "--hard", good)
    assert back.code == 0, back.text()
    again = project.git_result("reset", "-q", "--hard", bad)
    assert again.code != 0, again.text()
    assert project.tip() == good


def test_a_row_whose_leaf_is_not_in_the_commit_is_refused(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    project.write(INDEX, index_text(row(text_digest(LEAF_TEXT)), row("0" * 64, leaf="[99-missing](99-missing.md)", ticket="99")))
    project.git("add", "--", INDEX)
    result = project.commit("a row without its leaf")
    assert result.code != 0, result.text()
    assert refusal_lines(result) == ["COMMIT REFUSED (1)", f"INDEX_PIN_NO_LEAF {INDEX} row {ROW_LINE + 1}", FIX_NO_LEAF], result.text()


def test_a_sealed_row_whose_leaf_changed_is_refused(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    project.write(INDEX, index_text(row(text_digest(LEAF_TEXT), state="SEALED")))
    project.git("add", "--", INDEX)
    assert project.commit("seal the ticket").code == 0
    change_leaf(project)
    result = project.commit("change a sealed leaf")
    assert result.code != 0, result.text()
    assert refusal_lines(result) == ["COMMIT REFUSED (1)", f"INDEX_PIN_SEALED {INDEX} row {ROW_LINE}", FIX_SEALED], result.text()
    project.write(LEAF, LEAF_TEXT)
    project.git("add", "--", LEAF)
    assert project.staged() == []


def test_every_red_row_is_listed_in_order_with_one_fix_line_per_code(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    auth = "modules/tickets/auth/README.md"
    project.write("modules/tickets/auth/03-login.md", "# 03｜Login\n")
    project.write(auth, index_text(row("1" * 64, leaf="[03-login](03-login.md)", ticket="03")))
    project.write(
        INDEX,
        index_text(
            row("2" * 64),
            row("3" * 64, leaf="[99-missing](99-missing.md)", ticket="99"),
            row("4" * 64, state="SEALED", leaf="[13-refund](13-refund.md)", ticket="13"),
            row("5" * 64, revision="`git:" + "6" * 40 + "`", leaf="[13-refund](13-refund.md)", ticket="13"),
        ),
    )
    project.write(OTHER_LEAF, "# 13｜Refund\n")
    project.git("add", "-A")
    project.commit_without_hooks("four red rows in two indexes")
    result = project.pins("--check", "--tree", "HEAD")
    assert result.code == 1, result.text()
    assert result.lines == [
        "COMMIT REFUSED (4)",
        f"INDEX_PIN_MISMATCH {auth} row {ROW_LINE}",
        f"INDEX_PIN_MISMATCH {INDEX} row {ROW_LINE}",
        f"INDEX_PIN_NO_LEAF {INDEX} row {ROW_LINE + 1}",
        f"INDEX_PIN_SEALED {INDEX} row {ROW_LINE + 2}",
        FIX_MISMATCH,
        FIX_NO_LEAF,
        FIX_SEALED,
    ], result.text()


def test_rows_of_the_commit_kind_are_not_judged_at_a_commit(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    project.write(INDEX, index_text(row("7" * 64, revision="`git:" + "8" * 40 + "`")))
    project.git("add", "--", INDEX)
    result = project.commit("a stale row of the commit kind")
    assert result.code == 0, result.text()
    assert project.pins("--check", "--tree", "HEAD").stdout == "COMMIT PASS 0\n"


def test_the_check_reads_the_commit_not_the_work_tree_or_the_index(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    change_leaf(project)
    assert project.pins("--check", "--tree", "HEAD").stdout == "COMMIT PASS 1\n"
    project.commit_without_hooks("made where the hook did not run")
    assert project.pins("--write").code == 0
    project.git("add", "--", INDEX)
    result = project.pins("--check", "--tree", "HEAD")
    assert result.code == 1, result.text()
    assert result.lines == REFUSED_ONE, result.text()


def test_a_missing_python_or_script_refuses_the_commit(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    before = project.tip()
    change_leaf(project)
    assert project.pins("--write").code == 0
    project.git("add", "--", INDEX)
    blind = project.commit("no Python", env=project.sandbox.no_python())
    assert blind.code != 0, blind.text()
    assert NO_PYTHON in blind.all_lines, blind.text()
    (project.path / COPY).unlink()
    missing = project.commit("no script")
    assert missing.code != 0, missing.text()
    assert NO_SCRIPT in missing.all_lines, missing.text()
    assert project.tip() == before


def test_a_linked_worktree_whose_branch_holds_the_hook_is_judged(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    linked = tmp_path / "linked"
    project.git("worktree", "add", "-q", "-b", "linked", str(linked), "main")
    other = Project(linked, project.sandbox)
    change_leaf(other)
    result = other.commit("leaf without its row, in a linked worktree")
    assert result.code != 0, result.text()
    assert refusal_lines(result) == REFUSED_ONE, result.text()


def test_the_ci_command_judges_the_tip_in_a_clone_of_depth_one_without_hooks(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    change_leaf(project)
    project.commit_without_hooks("made where the hook did not run")
    clone = tmp_path / "ci"
    cloned = run([git_program(), "clone", "-q", "--depth", "1", project.path.as_uri(), str(clone)], tmp_path, project.sandbox.env)
    assert cloned.code == 0, cloned.text()
    ci = [sys.executable, "-I", "-X", "utf8", ".githooks/index_pins.py", "--check", "--tree", "HEAD"]
    red = run(ci, clone, project.sandbox.env)
    assert red.code == 1, red.text()
    assert red.lines == REFUSED_ONE, red.text()
    assert project.pins("--write").code == 0
    project.git("add", "--", INDEX)
    assert project.commit("the row").code == 0
    fresh = tmp_path / "ci-again"
    assert run([git_program(), "clone", "-q", "--depth", "1", project.path.as_uri(), str(fresh)], tmp_path, project.sandbox.env).code == 0
    green = run(ci, fresh, project.sandbox.env)
    assert green.code == 0, green.text()
    assert green.stdout == "COMMIT PASS 1\n"
