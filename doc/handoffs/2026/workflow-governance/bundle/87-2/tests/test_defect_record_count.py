"""Acceptance tests of `defect_record.py count` (ticket 87, reference sections 3, 6 and 7)."""

from __future__ import annotations

from pathlib import Path

from defect_record_support import (
    count_lines,
    git,
    heads,
    record,
    record_id,
    run,
    ticket_repository,
    unreadable,
    write_record,
)

INTEGRATED = "`INTEGRATED`; dispatch=sha256:" + "0" * 64 + " (`doc/handoffs/dispatch/12.yaml`)"
PLANNED = "`PLANNED`"


def leaves(integrated: int, planned: int = 0) -> dict[str, str]:
    states = {f"modules/tickets/shop/{number:02d}-done.md": INTEGRATED for number in range(1, integrated + 1)}
    states.update({f"modules/tickets/shop/{number:02d}-open.md": PLANNED for number in range(1, planned + 1)})
    return states


def test_records_are_counted_per_gate_per_kind_and_per_integrated_ticket(tmp_path: Path) -> None:
    repository = ticket_repository(tmp_path / "project", leaves(4, planned=1))
    records = tmp_path / "defects"
    write_record(records / "2026", record(1, gate="CODE_REVIEW", kind="MISSING_VALUES"))
    write_record(records / "2026", record(2, gate="CODE_REVIEW", kind="MISSING_VALUES", introduced_by=None))
    write_record(records / "2025", record(3, id="DEF-20251230-001", seen_on="2025-12-29", kind="ERROR_CODE_CONSISTENCY"))
    result = run(["count", "--records", str(records), "--repo", str(repository)], tmp_path)
    assert (result.code, result.stderr) == (0, ""), (result.stdout, result.stderr)
    assert result.lines == count_lines(
        {"ACCEPTANCE_TESTS": 1, "CODE_REVIEW": 2},
        {"MISSING_VALUES": 2, "ERROR_CODE_CONSISTENCY": 1},
    ) + [
        "REPEAT CODE_REVIEW MISSING_VALUES records=2",
        "TOTAL records=3 integrated=4 per_integrated=0.750",
    ]


def test_no_record_gives_zero_counts(tmp_path: Path) -> None:
    records = tmp_path / "defects"
    records.mkdir()
    some = ticket_repository(tmp_path / "some", leaves(2))
    result = run(["count", "--records", str(records), "--repo", str(some)], tmp_path)
    assert result.code == 0, result.stdout
    assert result.lines == count_lines({}, {}) + ["TOTAL records=0 integrated=2 per_integrated=0.000"]
    none = ticket_repository(tmp_path / "none", leaves(0, planned=1))
    empty = run(["count", "--records", str(records), "--repo", str(none)], tmp_path)
    assert empty.code == 0, empty.stdout
    assert empty.lines == count_lines({}, {}) + ["TOTAL records=0 integrated=0 per_integrated=none"]


def test_only_leaves_whose_state_is_integrated_are_counted(tmp_path: Path) -> None:
    reopened = "`PLANNED`; reopened from `INTEGRATED` at `" + "a" * 40 + "`; reason: the total shows 0"
    repository = ticket_repository(
        tmp_path / "project",
        {
            "modules/tickets/shop/01-cart.md": INTEGRATED,
            "modules/tickets/shop/02-pay.md": "`INTEGRATED`",
            "modules/tickets/shop/03-list.md": reopened,
            "modules/tickets/shop/04-page.md": "`REVIEW_APPROVED`",
            "modules/tickets/shop/05-mail.md": "`PLANNED` | `INTEGRATED`",
            "modules/tickets/shop/06-note.md": "INTEGRATED",
            "modules/tickets/shop/README.md": INTEGRATED,
            "modules/tickets/TEMPLATE.md": INTEGRATED,
            "doc/tickets/shop/07-old.md": INTEGRATED,
        },
        untracked={"modules/tickets/shop/08-draft.md": INTEGRATED},
    )
    records = tmp_path / "defects"
    write_record(records, record(1))
    result = run(["count", "--records", str(records), "--repo", str(repository)], tmp_path)
    assert result.code == 0, result.stdout
    assert result.lines[-1] == "TOTAL records=1 integrated=2 per_integrated=0.500", result.stdout


def test_a_malformed_record_is_listed_and_not_counted(tmp_path: Path) -> None:
    repository = ticket_repository(tmp_path / "project", leaves(2))
    records = tmp_path / "defects"
    write_record(records / "2026", record(1, gate="CODE_REVIEW"))
    write_record(records / "2026", record(2, gate="REVIEW"))
    write_record(records / "old", record(1, gate="READ_BACK"))
    result = run(["count", "--records", str(records), "--repo", str(repository)], tmp_path)
    assert result.code == 1, result.stdout
    assert result.lines[:20] == count_lines({"CODE_REVIEW": 1}, {"MISSING_VALUES": 1}) + [
        "TOTAL records=1 integrated=2 per_integrated=0.500"
    ]
    assert heads(result.lines[20:]) == [
        f"VALUE_INVALID 2026/{record_id(2)}.json: gate",
        f"ID_REPEATED old/{record_id(1)}.json: {record_id(1)} is also the id of 2026/{record_id(1)}.json",
    ]


def test_only_files_whose_name_ends_in_json_are_read(tmp_path: Path) -> None:
    repository = ticket_repository(tmp_path / "project", leaves(1))
    records = tmp_path / "defects"
    write_record(records, record(1))
    (records / "README.md").write_bytes(b"not a record\n")
    (records / "notes.txt").write_bytes(b"{}\n")
    (records / "folder.json").mkdir()
    result = run(["count", "--records", str(records), "--repo", str(repository)], tmp_path)
    assert result.code == 0, result.stdout
    assert result.lines[-1] == "TOTAL records=1 integrated=1 per_integrated=1.000", result.stdout


def test_a_repository_that_git_cannot_read_is_a_fault(tmp_path: Path) -> None:
    plain = tmp_path / "plain"
    plain.mkdir()
    records = tmp_path / "defects"
    write_record(records, record(1))
    result = run(["count", "--records", str(records), "--repo", str(plain)], tmp_path, ceiling=tmp_path)
    assert (result.code, result.stdout) == (2, ""), result.stdout
    assert result.stderr.startswith("input fault: "), result.stderr


def test_a_folder_below_the_records_that_cannot_be_listed_is_a_fault(tmp_path: Path) -> None:
    repository = ticket_repository(tmp_path / "project", leaves(1))
    records = tmp_path / "defects"
    write_record(records / "2026", record(1))
    write_record(records / "hidden", record(2))
    with unreadable(records / "hidden"):
        result = run(["count", "--records", str(records), "--repo", str(repository)], tmp_path)
    assert result.code == 2, (result.stdout, result.stderr)
    assert result.lines == count_lines({"ACCEPTANCE_TESTS": 1}, {"MISSING_VALUES": 1}) + [
        "TOTAL records=1 integrated=1 per_integrated=1.000"
    ]
    assert result.stderr.startswith("input fault: ") and result.stderr.count("\n") == 1, result.stderr
    with unreadable(records):
        whole = run(["count", "--records", str(records), "--repo", str(repository)], tmp_path)
    assert whole.code == 2, (whole.stdout, whole.stderr)
    assert whole.lines == count_lines({}, {}) + ["TOTAL records=0 integrated=1 per_integrated=0.000"]
    assert whole.stderr.startswith("input fault: ") and whole.stderr.count("\n") == 1, whole.stderr


def test_a_repo_below_the_top_of_its_work_tree_is_a_fault(tmp_path: Path) -> None:
    repository = ticket_repository(tmp_path / "project", leaves(2))
    records = tmp_path / "defects"
    records.mkdir()
    for inner in (repository / "modules", repository / "modules" / "tickets"):
        result = run(["count", "--records", str(records), "--repo", str(inner)], tmp_path)
        assert (result.code, result.stdout, result.stderr) == (
            2,
            "",
            "input fault: --repo is not the top of its work tree\n",
        ), (inner, result.code, result.stdout, result.stderr)


def test_the_git_variables_of_the_caller_are_not_used(tmp_path: Path) -> None:
    repository = ticket_repository(tmp_path / "project", leaves(1))
    other = ticket_repository(tmp_path / "other", leaves(3))
    records = tmp_path / "defects"
    records.mkdir()
    added = {"GIT_DIR": str(other / ".git"), "GIT_WORK_TREE": str(other)}
    result = run(["count", "--records", str(records), "--repo", str(repository)], tmp_path, added=added)
    assert (result.code, result.stderr) == (0, ""), (result.stdout, result.stderr)
    assert result.lines[-1] == "TOTAL records=0 integrated=1 per_integrated=0.000", result.stdout


def test_only_the_first_state_row_of_a_leaf_decides(tmp_path: Path) -> None:
    later = "modules/tickets/shop/01-later.md"
    first = "modules/tickets/shop/02-first.md"
    again = "modules/tickets/shop/03-first.md"
    repository = ticket_repository(tmp_path / "project", {later: PLANNED, first: INTEGRATED, again: INTEGRATED})
    for path, state in ((later, INTEGRATED), (first, PLANNED), (again, PLANNED)):
        target = repository / path
        target.write_bytes(target.read_bytes() + f"| 狀態 | {state} |\n".encode("utf-8"))
        git(repository, "add", "--", path)
    records = tmp_path / "defects"
    records.mkdir()
    result = run(["count", "--records", str(records), "--repo", str(repository)], tmp_path)
    assert result.code == 0, result.stdout
    assert result.lines[-1] == "TOTAL records=0 integrated=2 per_integrated=0.000", result.stdout


def test_a_leaf_that_cannot_be_read_is_a_fault(tmp_path: Path) -> None:
    repository = ticket_repository(tmp_path / "project", leaves(2))
    (repository / "modules" / "tickets" / "shop" / "02-done.md").unlink()
    records = tmp_path / "defects"
    records.mkdir()
    result = run(["count", "--records", str(records), "--repo", str(repository)], tmp_path)
    assert (result.code, result.stdout) == (2, ""), result.stdout
    assert result.stderr.startswith("input fault: ") and result.stderr.count("\n") == 1, result.stderr


def test_a_record_that_cannot_be_read_makes_the_count_a_fault(tmp_path: Path) -> None:
    repository = ticket_repository(tmp_path / "project", leaves(1))
    records = tmp_path / "defects"
    write_record(records, record(1))
    locked = write_record(records, record(2))
    with unreadable(locked):
        result = run(["count", "--records", str(records), "--repo", str(repository)], tmp_path)
    assert result.code == 2, (result.stdout, result.stderr)
    assert result.lines == count_lines({"ACCEPTANCE_TESTS": 1}, {"MISSING_VALUES": 1}) + [
        "TOTAL records=1 integrated=1 per_integrated=1.000"
    ]
    assert result.stderr.startswith("input fault: ") and result.stderr.count("\n") == 1, result.stderr
