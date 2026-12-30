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
    FIX_OUTSIDE,
    INDEX,
    INDEX_PINS,
    LEAF,
    LEAF_TEXT,
    OTHER_LEAF,
    REPO_ROOT,
    ROW_LINE,
    WHY,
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
REFUND_TEXT: str = "# 13｜Refund\n"
SEPARATOR: str = "| --- | --- | --- | --- | --- |\n"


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


def test_r88_2_a_content_row_after_a_blank_line_is_reported_by_check(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    project.write(OTHER_LEAF, REFUND_TEXT)
    stale = row(ZERO, leaf="[13-refund](13-refund.md)", ticket="13")
    project.write(INDEX, index_text(row(text_digest(LEAF_TEXT))) + "\n" + stale)
    project.git("add", "-A")
    result = project.pins("--check")
    assert result.code == 1, result.text()
    assert any(line.split()[:2] == [f"{INDEX}:{ROW_LINE + 2}", "ORPHAN_PINNED_ROW"] for line in result.lines), result.text()


def test_r88_2_a_content_row_whose_leaf_is_a_symbolic_link_is_pinned_to_its_link_text(tmp_path: Path) -> None:
    # The link is an entry of the index of mode 120000 that git writes; no link is made on disk, so the case runs
    # the same on a host that cannot make links.
    project = make_project(tmp_path)
    link = "modules/tickets/billing/15-link.md"
    target = "12-invoice.md"
    written = project.path / "link-target.txt"
    written.write_bytes(target.encode("utf-8"))
    blob_id = project.git("hash-object", "-w", str(written)).strip()
    written.unlink()
    project.git("update-index", "--add", "--cacheinfo", f"120000,{blob_id},{link}")
    project.write(INDEX, index_text(row(text_digest(LEAF_TEXT)), row(ZERO, leaf="[15-link](15-link.md)", ticket="15")))
    project.git("add", "--", INDEX)
    result = project.pins("--write")
    assert result.code == 0, result.text()
    assert f"`sha256:{text_digest(target)}`" in project.read_bytes(INDEX).decode("utf-8")
    assert project.pins("--check").code == 0


STALE_REFUND: str = row(ZERO, leaf="[13-refund](13-refund.md)", ticket="13")
AGREED_INDEX: str = index_text(row(text_digest(LEAF_TEXT)))

# Each way a content row can stand on a line that is not a row of a table the readers recognise (reference section 2),
# with the number of the line, counted from 1, on which the stale row stands.
OUTSIDE: dict[str, tuple[str, int]] = {
    "blank-line": (AGREED_INDEX + "\n" + STALE_REFUND, ROW_LINE + 2),
    "html-comment": (AGREED_INDEX + "<!-- a note -->\n" + STALE_REFUND, ROW_LINE + 2),
    "line-of-text": (AGREED_INDEX + "a line of text\n" + STALE_REFUND, ROW_LINE + 2),
    "no-leading-bar": (AGREED_INDEX + STALE_REFUND[2:], ROW_LINE + 1),
    "row-without-bar-then-row": (AGREED_INDEX + "14 | PLANNED | x | y | z |\n" + STALE_REFUND, ROW_LINE + 2),
    "quoted-table": (
        AGREED_INDEX + "\n> | ticket | state | revision | digest | leaf |\n> " + SEPARATOR + "> " + STALE_REFUND,
        ROW_LINE + 4,
    ),
    "white-space-after-the-last-table": (AGREED_INDEX + " \t \n" + STALE_REFUND, ROW_LINE + 2),
    "header-without-pin-columns": (
        AGREED_INDEX + "\n| ticket | state | rev | dig | file |\n" + SEPARATOR + STALE_REFUND,
        ROW_LINE + 4,
    ),
    "row-and-separator-after-a-blank-line": (AGREED_INDEX + "\n" + STALE_REFUND + SEPARATOR, ROW_LINE + 2),
    "crlf": ((AGREED_INDEX + "\n" + STALE_REFUND).replace("\n", "\r\n"), ROW_LINE + 2),
    "byte-order-mark": (
        "\ufeff| ticket | state | revision | digest | leaf |\n" + SEPARATOR + row(text_digest(LEAF_TEXT)),
        3,
    ),
    "after-a-closed-fence": (AGREED_INDEX + "\n```text\nan example\n```\n\n" + STALE_REFUND, ROW_LINE + 6),
    "after-an-unclosed-fence": (AGREED_INDEX + "\n```text\nan example\n\n" + STALE_REFUND, ROW_LINE + 5),
    "under-a-row-of-neither-kind-and-a-separator": (
        AGREED_INDEX + "| 14 | PLANNED | x | y | z |\n" + SEPARATOR + STALE_REFUND,
        ROW_LINE + 3,
    ),
}


@pytest.mark.parametrize("variant", list(OUTSIDE), ids=list(OUTSIDE))
def test_a_content_row_outside_a_table_is_a_red_in_both_readers(tmp_path: Path, variant: str) -> None:
    text, line = OUTSIDE[variant]
    project = make_project(tmp_path)
    project.write(OTHER_LEAF, REFUND_TEXT)
    project.write(INDEX, text)
    project.git("add", "-A")
    before = project.read_bytes(INDEX)
    # A file whose only header starts with a byte-order mark is not found by the search for index files, which does not
    # change; named as an argument, it is read (reference section 2).
    named = [INDEX] if variant == "byte-order-mark" else []
    for mode in ("--check", "--write"):
        result = project.pins(mode, *named)
        assert result.code == 1, result.text()
        assert any(entry.split()[:2] == [f"{INDEX}:{line}", "ORPHAN_PINNED_ROW"] for entry in result.lines), result.text()
        assert project.read_bytes(INDEX) == before
    project.git("commit", "-q", "-m", "a content row outside a table")
    tree = project.pins("--check", "--tree", "HEAD")
    assert tree.code == 1, tree.text()
    assert tree.lines == ["COMMIT REFUSED (1)", WHY, f"INDEX_PIN_OUTSIDE_TABLE {INDEX} row {line}", FIX_OUTSIDE], tree.text()


AGREED_REFUND: str = row(text_digest(REFUND_TEXT), leaf="[13-refund](13-refund.md)", ticket="13")

# An honest index: text that mentions a content pin, or shows one as an example, and is not a row of the index; and a
# table in a list item, which is a table. Each passes both readers, with the number of rows the check of a commit judges.
HONEST: dict[str, tuple[str, int]] = {
    "running-text": (
        AGREED_INDEX + "\n新增一列時，`revision` 寫 `same-commit`，`digest` 先寫 `sha256:" + ZERO + "`，再執行 --write。\n",
        1,
    ),
    "backtick-fence": (AGREED_INDEX + "\nAn example row:\n\n```text\n" + STALE_REFUND + "```\n", 1),
    "tilde-fence": (AGREED_INDEX + "\nAn example row:\n\n~~~\n" + STALE_REFUND + "~~~\n", 1),
    "table-in-a-list-item": (
        AGREED_INDEX + "\n- Refunds:\n\n  | ticket | state | revision | digest | leaf |\n  " + SEPARATOR + "  " + AGREED_REFUND,
        2,
    ),
    "fence-in-a-list-item": (AGREED_INDEX + "\n- An example row:\n\n  ```text\n  " + STALE_REFUND + "  ``` \n", 1),
}


@pytest.mark.parametrize("variant", list(HONEST), ids=list(HONEST))
def test_an_index_that_mentions_or_shows_a_content_row_outside_a_table_passes(tmp_path: Path, variant: str) -> None:
    text, judged = HONEST[variant]
    project = make_project(tmp_path)
    project.write(OTHER_LEAF, REFUND_TEXT)
    project.write(INDEX, text)
    project.git("add", "-A")
    before = project.read_bytes(INDEX)
    for mode in ("--check", "--write"):
        result = project.pins(mode)
        assert result.code == 0, result.text()
        assert "drift=0 files=0 defects=0 indexes=1" in result.lines, result.text()
        assert project.read_bytes(INDEX) == before
    project.git("commit", "-q", "-m", "an index with examples")
    tree = project.pins("--check", "--tree", "HEAD")
    assert tree.code == 0, tree.text()
    assert tree.stdout == f"COMMIT PASS {judged}\n", tree.text()
