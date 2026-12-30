"""Ticket 88, items B, C and E: the check of a commit, bound at git's own hook (reference project-hooks.md,
sections 2, 3 and 6).

Each test turns the hooks on in a target project of its own with the real command, then commits with the
real git, so the real hook file and the project's own copy of index_pins.py run. A test of a pull makes a
shared remote in its temporary folder and a teammate's clone of it in which the hooks were never turned on.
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
    WHY,
    Project,
    change_leaf,
    git_program,
    index_text,
    installed_project,
    refusal_lines,
    row,
    run,
    share,
    text_digest,
)

REFUSED_ONE: list[str] = ["COMMIT REFUSED (1)", WHY, f"INDEX_PIN_MISMATCH {INDEX} row {ROW_LINE}", FIX_MISMATCH]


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
        ("tag", "detached"),
        ("checkout", "-q", "main"),
    ]
    for step in steps:
        result = project.git_result(*step, env=blind)
        assert result.code == 0, f"git {' '.join(step)}\n{result.text()}"
        assert NO_PYTHON not in result.all_lines, f"git {' '.join(step)}\n{result.text()}"
    change_leaf(project)
    for step in (("commit", "-q", "-m", "on main"), ("branch", "newer", "detached")):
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
    assert refusal_lines(result) == ["COMMIT REFUSED (1)", WHY, f"INDEX_PIN_NO_LEAF {INDEX} row {ROW_LINE + 1}", FIX_NO_LEAF], result.text()


def test_a_sealed_row_whose_leaf_changed_is_refused(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    project.write(INDEX, index_text(row(text_digest(LEAF_TEXT), state="SEALED")))
    project.git("add", "--", INDEX)
    assert project.commit("seal the ticket").code == 0
    change_leaf(project)
    result = project.commit("change a sealed leaf")
    assert result.code != 0, result.text()
    assert refusal_lines(result) == ["COMMIT REFUSED (1)", WHY, f"INDEX_PIN_SEALED {INDEX} row {ROW_LINE}", FIX_SEALED], result.text()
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
        WHY,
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
    assert blind.all_lines[blind.all_lines.index(NO_PYTHON) + 1] == WHY, blind.text()
    (project.path / COPY).unlink()
    missing = project.commit("no script")
    assert missing.code != 0, missing.text()
    assert NO_SCRIPT in missing.all_lines, missing.text()
    assert missing.all_lines[missing.all_lines.index(NO_SCRIPT) + 1] == WHY, missing.text()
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


def teammate_pushes_a_leaf_without_its_row(teammate: Project, leaf: str = LEAF) -> str:
    """A ticket change whose index row was not updated, made where no hook runs and pushed to the shared remote."""
    teammate.write(leaf, teammate.read_bytes(leaf).decode("utf-8") + "\nChanged by a teammate.\n")
    teammate.git("add", "--", leaf)
    teammate.git("commit", "-q", "-m", "leaf without its row, where no hook runs")
    teammate.git("push", "-q", "origin", "main")
    return teammate.tip()


def own_commit(project: Project, name: str) -> None:
    project.write(name, f"# {name}\n")
    project.git("add", "--", name)
    result = project.commit(f"add {name}")
    assert result.code == 0, result.text()


def test_a_pull_of_a_teammates_unchecked_commit_passes_and_the_next_own_commit_is_checked(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    pushed = teammate_pushes_a_leaf_without_its_row(share(project, tmp_path))
    pulled = project.git_result("pull", "-q", "--ff-only", env=project.sandbox.no_python())
    assert pulled.code == 0, pulled.text()
    assert NO_PYTHON not in pulled.all_lines, pulled.text()
    assert project.tip() == pushed
    project.write("CHANGELOG.md", "# Changes\n")
    project.git("add", "--", "CHANGELOG.md")
    result = project.commit("a change of this clone on top of the pulled one")
    assert result.code != 0, result.text()
    assert refusal_lines(result) == REFUSED_ONE, result.text()
    assert project.tip() == pushed


def test_a_branch_moved_or_made_at_a_commit_the_remote_holds_is_not_checked(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    teammate = share(project, tmp_path)
    pushed = teammate_pushes_a_leaf_without_its_row(teammate)
    teammate.git("push", "-q", "origin", "main:refs/heads/topic")
    blind = project.sandbox.no_python()
    steps: list[tuple[str, ...]] = [
        ("fetch", "-q", "origin", "main:refs/heads/fetched"),
        ("fetch", "-q", "origin"),
        ("merge", "-q", "--ff-only", "origin/main"),
        ("reset", "-q", "--hard", "HEAD~1"),
        ("reset", "-q", "--hard", "origin/main"),
        ("switch", "-q", "-c", "from-the-remote", "origin/main"),
        ("checkout", "-q", "topic"),
    ]
    for step in steps:
        result = project.git_result(*step, env=blind)
        assert result.code == 0, f"git {' '.join(step)}\n{result.text()}"
        assert NO_PYTHON not in result.all_lines, f"git {' '.join(step)}\n{result.text()}"
    for branch in ("fetched", "main", "from-the-remote", "topic"):
        assert project.tip(f"refs/heads/{branch}") == pushed


def test_a_pull_that_makes_a_merge_passes_a_disagreement_that_came_from_the_remote(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    pushed = teammate_pushes_a_leaf_without_its_row(share(project, tmp_path))
    own_commit(project, "CHANGELOG.md")
    before = project.tip()
    result = project.git_result("pull", "-q", "--no-rebase", "--no-edit")
    assert result.code == 0, result.text()
    assert project.git("rev-parse", "HEAD^1", "HEAD^2").split() == [before, pushed]


def test_a_merge_made_by_a_pull_is_refused_for_a_disagreement_of_this_clones_own_side(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    project.write(OTHER_LEAF, "# 13｜Refund\n")
    refund = row(text_digest("# 13｜Refund\n"), leaf="[13-refund](13-refund.md)", ticket="13")
    project.write(INDEX, index_text(row(text_digest(LEAF_TEXT)), refund))
    project.git("add", "--", OTHER_LEAF, INDEX)
    assert project.commit("a second ticket").code == 0
    teammate_pushes_a_leaf_without_its_row(share(project, tmp_path), OTHER_LEAF)
    change_leaf(project)
    before = project.commit_without_hooks("made where the hook did not run")
    result = project.git_result("pull", "-q", "--no-rebase", "--no-edit")
    assert result.code != 0, result.text()
    assert refusal_lines(result) == REFUSED_ONE, result.text()
    assert project.tip() == before


def test_a_pull_with_rebase_passes_a_disagreement_that_came_from_the_remote(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    pushed = teammate_pushes_a_leaf_without_its_row(share(project, tmp_path))
    own_commit(project, "CHANGELOG.md")
    own_commit(project, "NOTES.md")
    result = project.git_result("pull", "-q", "--rebase")
    assert result.code == 0, result.text()
    assert project.git("rev-list", "--count", f"{pushed}..refs/heads/main").strip() == "2"
    assert project.git("merge-base", "refs/heads/main", pushed).strip() == pushed


def test_only_a_commit_that_a_remote_tracking_ref_reaches_passes_unchecked(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    share(project, tmp_path)
    change_leaf(project)
    bad = project.commit_without_hooks("made where the hook did not run")
    refused = project.git_result("branch", "copy", bad)
    assert refused.code != 0, refused.text()
    assert refusal_lines(refused) == REFUSED_ONE, refused.text()
    project.git("update-ref", "refs/remotes/origin/by-hand", bad)
    result = project.git_result("branch", "copy", bad)
    assert result.code == 0, result.text()
    assert project.tip("refs/heads/copy") == bad


def test_a_separator_line_under_a_content_row_does_not_hide_the_rows(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    project.write(OTHER_LEAF, "# 13｜Refund\n")
    rows = row(text_digest(LEAF_TEXT)) + "| --- | --- | --- | --- | --- |\n" + row("0" * 64, leaf="[13-refund](13-refund.md)", ticket="13")
    project.write(INDEX, index_text() + rows)
    project.git("add", "-A")
    before = project.tip()
    hidden = ["COMMIT REFUSED (1)", WHY, f"INDEX_PIN_MISMATCH {INDEX} row {ROW_LINE + 2}", FIX_MISMATCH]
    result = project.commit("a stale row under a separator line")
    assert result.code != 0, result.text()
    assert refusal_lines(result) == hidden, result.text()
    assert project.tip() == before
    staged = project.pins("--check")
    assert staged.code == 1, staged.text()
    assert f"STALE {INDEX}:{ROW_LINE + 2} {OTHER_LEAF}" in staged.lines, staged.text()
    assert any(line.split()[:2] == [f"{INDEX}:{ROW_LINE + 1}", "ROW_SHAPE_MISMATCH"] for line in staged.lines), staged.text()
    project.commit_without_hooks("made where the hook did not run")
    ci = project.pins("--check", "--tree", "HEAD")
    assert ci.code == 1, ci.text()
    assert ci.lines == hidden, ci.text()
    pinned = row(text_digest(LEAF_TEXT), revision=f"`git:{project.tip()}`")
    project.write(INDEX, index_text() + pinned + "| --- | --- | --- | --- | --- |\n" + row("0" * 64, leaf="[13-refund](13-refund.md)", ticket="13"))
    project.git("add", "--", INDEX)
    before = project.tip()
    under_a_commit_pin = project.commit("a stale row under a separator line that follows a commit pin")
    assert under_a_commit_pin.code != 0, under_a_commit_pin.text()
    assert refusal_lines(under_a_commit_pin) == hidden, under_a_commit_pin.text()
    assert project.tip() == before
    project.commit_without_hooks("made where the hook did not run, under a commit pin")
    ci = project.pins("--check", "--tree", "HEAD")
    assert ci.code == 1, ci.text()
    assert ci.lines == hidden, ci.text()


def test_a_merging_pull_is_refused_when_this_clones_side_changed_the_same_leaf_as_the_remote(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    teammate_pushes_a_leaf_without_its_row(share(project, tmp_path))
    change_leaf(project, "# 12｜Invoice total (own heading)\n\nThe invoice shows its total.\n")
    before = project.commit_without_hooks("the same leaf changed here, where the hook did not run")
    result = project.git_result("pull", "-q", "--no-rebase", "--no-edit")
    assert result.code != 0, result.text()
    assert refusal_lines(result) == REFUSED_ONE, result.text()
    assert project.tip() == before


def test_a_leaf_cell_that_is_a_repository_path_is_judged(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    project.write(INDEX, index_text(row(text_digest(LEAF_TEXT), leaf=f"`{LEAF}`")))
    project.git("add", "--", INDEX)
    agreed = project.commit("the leaf cell names the repository path")
    assert agreed.code == 0, agreed.text()
    change_leaf(project)
    before = project.tip()
    refused = project.commit("leaf without its row")
    assert refused.code != 0, refused.text()
    assert refusal_lines(refused) == REFUSED_ONE, refused.text()
    assert project.tip() == before


def test_a_fault_of_the_check_inside_the_hook_refuses_the_commit_with_the_why_line(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    before = project.tip()
    folder = project.path / "modules" / "tickets" / "latin1"
    folder.mkdir(parents=True)
    (folder / "README.md").write_bytes(b"| a |\n\xff\n")
    project.git("add", "-A")
    result = project.commit("an index file that is not UTF-8")
    assert result.code != 0, result.text()
    faults = [number for number, line in enumerate(result.all_lines) if line.startswith("index_pins.py: tool fault: ")]
    assert faults, result.text()
    assert result.all_lines[faults[0] + 1] == WHY, result.text()
    assert ABORTED in result.all_lines, result.text()
    assert project.tip() == before


def test_a_kind_cell_without_backticks_is_a_content_row(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    project.write(INDEX, index_text(row(text_digest(LEAF_TEXT), revision="same-commit")))
    project.git("add", "--", INDEX)
    agreed = project.commit("the kind cell without backticks")
    assert agreed.code == 0, agreed.text()
    change_leaf(project)
    before = project.tip()
    refused = project.commit("leaf without its row")
    assert refused.code != 0, refused.text()
    assert refusal_lines(refused) == REFUSED_ONE, refused.text()
    assert project.tip() == before


def test_r88_2_a_merging_pull_is_refused_when_this_clones_side_changed_the_row_of_the_leaf_the_remote_changed(
    tmp_path: Path,
) -> None:
    project = installed_project(tmp_path)
    teammate_pushes_a_leaf_without_its_row(share(project, tmp_path))
    project.write(INDEX, index_text(row(text_digest(LEAF_TEXT), state="IN_PROGRESS")))
    project.git("add", "--", INDEX)
    own = project.commit("this clone changes the state cell of the row; row and leaf agree here")
    assert own.code == 0, own.text()
    before = project.tip()
    result = project.git_result("pull", "-q", "--no-rebase", "--no-edit")
    assert result.code != 0, result.text()
    assert refusal_lines(result) == REFUSED_ONE, result.text()
    assert project.tip() == before


def test_r88_2_a_content_row_whose_line_has_no_leading_bar_is_judged(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    project.write(OTHER_LEAF, "# 13｜Refund\n")
    stale = "13 | PLANNED | `same-commit` | `sha256:" + "0" * 64 + "` | [13-refund](13-refund.md) |\n"
    project.write(INDEX, index_text(row(text_digest(LEAF_TEXT))) + stale)
    project.git("add", "-A")
    before = project.tip()
    result = project.commit("a stale row written without its leading bar")
    assert result.code != 0, result.text()
    assert project.tip() == before
    assert project.pins("--check").code == 1
