"""Unit tests of the read-back script that the implementing seat added (ticket 85).

They call the script as a command line, as the acceptance tests do, and cover edges that those leave open.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from spec_bundle_readback_support import (
    INTEGRATION,
    SOURCE,
    git,
    make_project,
    owner_word,
    read_manifest,
    readback,
    record_args,
    show_ok,
    write_answer,
    write_manifest,
)


def test_the_fence_of_the_sources_is_longer_than_any_run_of_backticks_in_it(tmp_path: Path) -> None:
    row = "Owner decisions 2026-12-16 (a ```fence``` in the row)"
    project = make_project(tmp_path, words=[owner_word("2026-12-16", row, "1A")])
    made = show_ok(project, tmp_path / "read-back.md").decode("utf-8").split("\n")
    assert "````text" in made
    assert made.count("````") == 1
    assert f"W1 2026-12-16 {SOURCE} {row}" in made


def test_a_row_with_a_line_break_cannot_be_shown_but_a_quotation_can(tmp_path: Path) -> None:
    project = make_project(tmp_path, words=[owner_word("2026-12-16", "Owner decisions\n2026-12-16", "1A\n2A")])
    result = readback(*project.show_args(tmp_path / "read-back.md"))
    assert result.code == 1, result.explain()
    assert result.lines == ["UNSHOWABLE owner_words[0].row: U+000A", "READBACK REFUSED (1)"]


def test_show_replaces_a_read_back_that_is_there(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    out = tmp_path / "read-back.md"
    out.write_bytes(b"an older read-back\n")
    made = show_ok(project, out)
    assert made.startswith("# 票 85 第 2 版的讀回\n".encode("utf-8"))


def test_the_record_is_written_beside_a_bundle_given_with_a_trailing_separator(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    read_back = tmp_path / "read-back.md"
    show_ok(project, read_back)
    answer = write_answer(tmp_path / "answer.txt", "1A")
    args = record_args(project, read_back, answer)
    at = args.index("--bundle")
    args[at + 1] = str(project.bundle) + "/"
    result = readback(*args)
    assert result.code == 0, result.explain()
    assert project.record_path.is_file()


def test_a_blank_row_is_refused_without_a_second_line_for_the_source(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    read_back = tmp_path / "read-back.md"
    show_ok(project, read_back)
    answer = write_answer(tmp_path / "answer.txt", "1A")
    result = readback(*record_args(project, read_back, answer, row=" "))
    assert result.code == 1, result.explain()
    assert result.lines == ["ROW_INVALID: blank", "RECORD REFUSED (1)"]
    assert not project.record_path.exists()


@pytest.mark.parametrize(
    "code_point",
    [0x2028, 0x2029, 0x85, 0x0B, 0x0C, 0x1C, 0x1D, 0x1E],
    ids=["u2028", "u2029", "u0085", "u000b", "u000c", "u001c", "u001d", "u001e"],
)
def test_a_reopening_reason_with_a_line_separator_other_than_lf_is_refused_not_cut_off(
    tmp_path: Path, code_point: int
) -> None:
    separator = chr(code_point)
    cell = f"`PLANNED`; reopened from `INTEGRATED` at `{INTEGRATION}`; reason: a{separator}b |"
    project = make_project(tmp_path, state_cell=cell)
    result = readback(*project.show_args(tmp_path / "read-back.md"))
    assert result.code == 1, result.explain()
    assert result.lines == [f"UNSHOWABLE state: U+{code_point:04X}", "READBACK REFUSED (1)"]
    assert not (tmp_path / "read-back.md").exists()


def test_every_line_on_standard_error_is_ascii_for_a_command_that_is_not(tmp_path: Path) -> None:
    result = readback("票")
    assert result.code == 3, result.explain()
    assert result.raw == b""
    assert result.stderr.isascii(), result.stderr
    assert "unknown command" in result.stderr


def test_every_line_on_standard_error_is_ascii_for_an_argument_that_is_not(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    result = readback(*project.show_args(tmp_path / "read-back.md"), "票")
    assert result.code == 3, result.explain()
    assert result.raw == b""
    assert result.stderr.isascii(), result.stderr
    assert "extra argument" in result.stderr


def test_a_base_that_is_an_annotated_tags_id_is_a_tool_fault(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    git(project.repo, "tag", "-a", "-m", "a tag", "marker", project.base)
    tag_id = git(project.repo, "rev-parse", "marker")
    assert tag_id != project.base
    manifest = read_manifest(project.bundle)
    manifest["base"] = tag_id
    write_manifest(project.bundle, manifest)
    out = tmp_path / "read-back.md"
    result = readback(*project.show_args(out))
    assert result.code == 2, result.explain()
    assert result.raw == b""
    assert "not a commit" in result.stderr
    assert not out.exists()
