"""Ticket 88, item A: the content pin of index_pins.py (reference project-hooks.md, sections 1 and 2).

A row whose revision cell is `same-commit` pins the leaf's bytes as staged, so a leaf and its row are
written in one commit. Rows of the commit kind are read and judged exactly as before.
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

import pytest

from project_hooks_support import (
    INDEX,
    INDEX_PINS,
    LEAF,
    LEAF_TEXT,
    OTHER_LEAF,
    REPO_ROOT,
    ROW_LINE,
    Project,
    Sandbox,
    index_text,
    make_project,
    require_release_files,
    row,
    run,
    sha256,
    text_digest,
)

ZERO: str = "0" * 64


def index_cells(project: Project, line: int = ROW_LINE) -> list[str]:
    text = project.read_bytes(INDEX).decode("utf-8")
    return [cell.strip() for cell in text.splitlines()[line - 1].strip().strip("|").split("|")]


def test_write_pins_the_staged_leaf_and_keeps_the_rest_of_the_row(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    project.write(INDEX, index_text(row(ZERO)))
    project.git("add", "--", INDEX)
    result = project.pins("--write")
    assert result.code == 0, result.text()
    assert index_cells(project) == ["12", "PLANNED", "`same-commit`", f"`sha256:{text_digest(LEAF_TEXT)}`", "[12-invoice](12-invoice.md)"]
    assert project.read_bytes(INDEX).decode("utf-8").splitlines()[:4] == index_text().splitlines()[:4]


def test_check_reports_a_stale_content_row_and_write_repairs_it(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    changed = LEAF_TEXT + "\nA second paragraph.\n"
    project.write(LEAF, changed)
    project.git("add", "--", LEAF)
    stale = project.pins("--check")
    assert stale.code == 1, stale.text()
    assert f"STALE {INDEX}:{ROW_LINE} {LEAF}" in stale.lines, stale.text()
    assert project.pins("--write").code == 0
    assert index_cells(project)[3] == f"`sha256:{text_digest(changed)}`"
    again = project.pins("--check")
    assert again.code == 0, again.text()


def test_the_staged_bytes_are_pinned_not_the_work_tree(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    staged = LEAF_TEXT + "\nStaged.\n"
    project.write(LEAF, staged)
    project.git("add", "--", LEAF)
    project.write(LEAF, LEAF_TEXT + "\nOnly in the work tree.\n")
    assert project.pins("--write").code == 0
    assert index_cells(project)[3] == f"`sha256:{text_digest(staged)}`"


def test_a_file_with_both_kinds_is_judged_row_by_row(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    project.write(OTHER_LEAF, "# 13｜Refund\n")
    project.git("add", "--", OTHER_LEAF)
    project.git("commit", "-q", "-m", "refund ticket")
    first = project.tip()
    project.write(OTHER_LEAF, "# 13｜Refund\n\nA refund is shown.\n")
    project.git("add", "--", OTHER_LEAF)
    project.git("commit", "-q", "-m", "refund ticket again")
    last = project.tip()
    commit_row = row(ZERO, revision=f"`git:{first}`", leaf="[13-refund](13-refund.md)", ticket="13")
    project.write(INDEX, index_text(row(ZERO), commit_row))
    project.git("add", "--", INDEX)
    stale = project.pins("--check")
    assert stale.code == 1, stale.text()
    assert f"STALE {INDEX}:{ROW_LINE} {LEAF}" in stale.lines, stale.text()
    assert f"STALE {INDEX}:{ROW_LINE + 1} {OTHER_LEAF}" in stale.lines, stale.text()
    assert project.pins("--write").code == 0
    assert index_cells(project)[2:4] == ["`same-commit`", f"`sha256:{text_digest(LEAF_TEXT)}`"]
    at_last = project.git_result("show", f"{last}:{OTHER_LEAF}").stdout.encode("utf-8")
    assert index_cells(project, ROW_LINE + 1)[2:4] == [f"`git:{last}`", f"`sha256:{sha256(at_last)}`"]


def test_a_sealed_content_row_is_verified_and_never_rewritten(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    project.write(INDEX, index_text(row(ZERO, state="SEALED")))
    project.git("add", "--", INDEX)
    before = project.read_bytes(INDEX)
    for mode in ("--check", "--write"):
        result = project.pins(mode)
        assert result.code == 1, result.text()
        assert any("SEALED_PIN_INVALID" in line for line in result.lines), result.text()
        assert project.read_bytes(INDEX) == before
    project.write(INDEX, index_text(row(text_digest(LEAF_TEXT), state="SEALED")))
    project.git("add", "--", INDEX)
    assert project.pins("--check").code == 0


def test_a_repository_without_a_commit_pins_its_staged_leaf(tmp_path: Path) -> None:
    sandbox = Sandbox(tmp_path / "sandbox")
    path = tmp_path / "unborn"
    path.mkdir()
    project = Project(path, sandbox)
    project.git("-c", "init.defaultBranch=main", "init", "-q")
    project.write(LEAF, LEAF_TEXT)
    project.write(INDEX, index_text(row(ZERO)))
    project.git("add", "-A")
    result = project.pins("--write")
    assert result.code == 0, result.text()
    assert index_cells(project)[3] == f"`sha256:{text_digest(LEAF_TEXT)}`"


def test_the_existing_tests_pass_unchanged_against_the_new_script(tmp_path: Path) -> None:
    require_release_files()
    layout = tmp_path / "layout"
    scripts = layout / "skills" / "johnny-project-takeover" / "scripts"
    scripts.mkdir(parents=True)
    (layout / "tests").mkdir()
    shutil.copyfile(INDEX_PINS, scripts / "index_pins.py")
    shutil.copyfile(REPO_ROOT / "tests" / "test_gate_index_pins.py", layout / "tests" / "test_gate_index_pins.py")
    env = {key: value for key, value in Sandbox(tmp_path / "sandbox").env.items() if not key.upper().startswith("PYTEST_")}
    result = run(
        [sys.executable, "-I", "-X", "utf8", "-m", "pytest", "tests/test_gate_index_pins.py", "-q", "-p", "no:cacheprovider"],
        layout,
        env,
    )
    assert result.code == 0, result.text()
    summary = result.lines[-1] if result.lines else ""
    assert " passed" in summary and "failed" not in summary and "error" not in summary, result.text()


@pytest.mark.parametrize(
    "extra",
    [
        ["--tree"],
        ["--tree", "HEAD", "--tree", "HEAD"],
        ["--write", "--tree", "HEAD"],
        ["--tree", "HEAD", "--json", "report.json"],
        ["--tree", "HEAD", INDEX],
        ["--moved-from", "HEAD"],
        ["--tree", "HEAD", "--moved-from", "HEAD", "--moved-from", "HEAD"],
    ],
    ids=["no-value", "twice", "with-write", "with-json", "with-an-index", "moved-from-without-tree", "moved-from-twice"],
)
def test_a_tree_check_usage_error_exits_3_with_nothing_on_standard_output(tmp_path: Path, extra: list[str]) -> None:
    project = make_project(tmp_path)
    args = extra if "--write" in extra else ["--check", *extra]
    result = project.pins(*args, script=INDEX_PINS)
    assert result.code == 3, result.text()
    assert result.stdout == ""
    assert not (project.path / "report.json").exists()


def test_a_tree_that_names_no_commit_is_a_fault_and_prints_nothing(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    result = project.pins("--check", "--tree", "1" * 40, script=INDEX_PINS)
    assert result.code == 2, result.text()
    assert result.stdout == ""
    assert result.stderr.strip() != ""


def test_a_project_without_a_ticket_index_passes_in_one_line(tmp_path: Path) -> None:
    project = make_project(tmp_path, with_index=False)
    wrong = index_text(row(ZERO, leaf="`README.md`"))
    for place in ("doc/INDEX.md", "modules/tickets/README.md", "modules/tickets/billing/archive/README.md"):
        project.write(place, wrong)
    project.git("add", "-A")
    project.git("commit", "-q", "-m", "indexes outside the place of a ticket index")
    result = project.pins("--check", "--tree", "HEAD", script=INDEX_PINS)
    assert result.code == 0, result.text()
    assert result.stdout == "COMMIT PASS 0\n"


def test_a_content_row_whose_leaf_is_a_gitlink_is_a_red_not_a_fault(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    gitlink = "modules/tickets/billing/16-sub.md"
    project.git("update-index", "--add", "--cacheinfo", f"160000,{project.tip()},{gitlink}")
    project.write(INDEX, index_text(row(text_digest(LEAF_TEXT)), row(ZERO, leaf="[16-sub](16-sub.md)", ticket="16")))
    project.git("add", "--", INDEX)
    before = project.read_bytes(INDEX)
    for mode in ("--check", "--write"):
        result = project.pins(mode)
        assert result.code == 1, result.text()
        assert any(line.split()[:2] == [f"{INDEX}:{ROW_LINE + 1}", "SKIP_NO_BLOB"] for line in result.lines), result.text()
        assert project.read_bytes(INDEX) == before
