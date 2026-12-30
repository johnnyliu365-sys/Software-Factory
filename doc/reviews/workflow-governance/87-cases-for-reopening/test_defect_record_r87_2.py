"""Cases proposed by the code review R87-2 of ticket 87 revision04 (not part of the bundle).

Each case names the finding of R87-2 it rests on. They use the bundle's helper and run the script as a command line only.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest

from defect_record_support import count_lines, git, heads, leaf_text, record, run, ticket_repository, write_record

INTEGRATED = "`INTEGRATED`"


# S87-06: a --repo with no work tree is a fault, not a repository without integrated tickets.
def test_a_repo_without_a_work_tree_is_a_fault(tmp_path: Path) -> None:
    records = tmp_path / "defects"
    records.mkdir()
    bare = tmp_path / "bare.git"
    bare.mkdir()
    git(bare, "init", "-q", "--bare")
    plain = ticket_repository(tmp_path / "project", {})
    for place in (bare, plain / ".git"):
        result = run(["count", "--records", str(records), "--repo", str(place)], tmp_path, ceiling=tmp_path)
        assert (result.code, result.stdout) == (2, ""), (place, result.code, result.stdout)
        assert result.stderr.startswith("input fault: ") and result.stderr.count("\n") == 1, result.stderr


# S87-07: a record whose folder can be listed but whose entries cannot be looked at is a record that cannot be read.
@pytest.mark.skipif(sys.platform == "win32", reason="a folder that can be listed but not searched is a POSIX mode")
def test_a_record_in_a_folder_that_cannot_be_searched_is_a_fault(tmp_path: Path) -> None:
    repository = ticket_repository(tmp_path / "project", {"modules/tickets/shop/01-done.md": INTEGRATED})
    records = tmp_path / "defects"
    write_record(records / "2026", record(1))
    folder = records / "2026"
    folder.chmod(0o444)
    try:
        if os.access(folder / "DEF-20261221-001.json", os.R_OK):
            pytest.skip("this host reads the file anyway")
        result = run(["count", "--records", str(records), "--repo", str(repository)], tmp_path)
    finally:
        folder.chmod(0o755)
    assert result.code == 2, (result.stdout, result.stderr)
    assert result.stderr.startswith("input fault: "), result.stderr


# S87-08 (CM1): a ticket leaf holds no control character.
def test_a_ticket_with_a_control_character_is_refused(tmp_path: Path) -> None:
    names = [
        write_record(tmp_path, record(1, fixed_by="modules/tickets/shop/1\x7f.md")).name,
        write_record(tmp_path, record(2, introduced_by="modules/tickets/shop/1\x01.md")).name,
    ]
    result = run(["check", *names], tmp_path)
    assert result.code == 1, result.stdout
    assert heads(result.lines) == [
        f"VALUE_INVALID {names[0]}: fixed_by",
        f"VALUE_INVALID {names[1]}: introduced_by",
        "RECORDS FAIL (2)",
    ]


# S87-08 (CM5): a text holds no character of Co, Cs, Cn, Zl or Zp.
def test_a_text_with_a_separator_a_private_a_surrogate_or_an_unassigned_character_is_refused(tmp_path: Path) -> None:
    names = [
        write_record(tmp_path, record(1, what="a b")).name,
        write_record(tmp_path, record(2, what="a b")).name,
        write_record(tmp_path, record(3, what="ab")).name,
        write_record(tmp_path, record(4, what="a͸b")).name,
    ]
    surrogate = tmp_path / "DEF-20261221-005.json"
    surrogate.write_bytes(
        ('{"schema": 1, "id": "DEF-20261221-005", "seen_on": "2026-12-20", "found": "IN_USE", "where": "x", '
         '"what": "a\\ud800b", "introduced_by": null, "gate": "CODE_REVIEW", "kind": "UNLISTED", '
         '"missed_because": "y", "fixed_by": null}\n').encode("ascii")
    )
    names.append(surrogate.name)
    result = run(["check", *names], tmp_path)
    assert result.code == 1, result.stdout
    assert heads(result.lines) == [f"VALUE_INVALID {name}: what" for name in names] + ["RECORDS FAIL (5)"]


# S87-08 (CM2): only an index entry of mode 100644 or 100755 is a leaf.
def test_an_index_entry_that_is_not_a_regular_file_is_not_a_leaf(tmp_path: Path) -> None:
    repository = ticket_repository(tmp_path / "project", {"modules/tickets/shop/01-done.md": INTEGRATED})
    blob = subprocess.run(
        ["git", "hash-object", "-w", "--stdin"], cwd=repository, input=b"01-done.md", capture_output=True, check=True
    ).stdout.decode("ascii").strip()
    git(repository, "update-index", "--add", "--cacheinfo", f"120000,{blob},modules/tickets/shop/02-link.md")
    (repository / "modules/tickets/shop/02-link.md").write_bytes(leaf_text(INTEGRATED).encode("utf-8"))
    records = tmp_path / "defects"
    records.mkdir()
    result = run(["count", "--records", str(records), "--repo", str(repository)], tmp_path)
    assert result.code == 0, result.stdout
    assert result.lines[-1] == "TOTAL records=0 integrated=1 per_integrated=0.000", result.stdout


# S87-08 (CM3): the records are judged in code-point order of their paths, whatever order the file system lists.
def test_the_records_are_judged_in_code_point_order(tmp_path: Path) -> None:
    repository = ticket_repository(tmp_path / "project", {})
    records = tmp_path / "defects"
    write_record(records / "a", record(1))
    write_record(records / "B", record(1))
    result = run(["count", "--records", str(records), "--repo", str(repository)], tmp_path)
    assert result.code == 1, result.stdout
    assert result.lines[20:] == ["ID_REPEATED a/DEF-20261221-001.json: DEF-20261221-001 is also the id of B/DEF-20261221-001.json"]
    assert result.lines[:20] == count_lines({"ACCEPTANCE_TESTS": 1}, {"MISSING_VALUES": 1}) + [
        "TOTAL records=1 integrated=0 per_integrated=none"
    ]


# S87-08 (CM4): the state row is the row whose first cell is exactly 狀態.
def test_a_row_whose_first_cell_only_starts_with_the_state_key_is_not_the_state_row(tmp_path: Path) -> None:
    repository = ticket_repository(tmp_path / "project", {"modules/tickets/shop/01-done.md": INTEGRATED})
    other = repository / "modules/tickets/shop/02-note.md"
    other.write_bytes("# t\n\n| 欄位 | 內容 |\n| --- | --- |\n| 狀態說明 | `INTEGRATED` |\n".encode("utf-8"))
    git(repository, "add", "--", "modules/tickets/shop/02-note.md")
    records = tmp_path / "defects"
    records.mkdir()
    result = run(["count", "--records", str(records), "--repo", str(repository)], tmp_path)
    assert result.code == 0, result.stdout
    assert result.lines[-1] == "TOTAL records=0 integrated=1 per_integrated=0.000", result.stdout
