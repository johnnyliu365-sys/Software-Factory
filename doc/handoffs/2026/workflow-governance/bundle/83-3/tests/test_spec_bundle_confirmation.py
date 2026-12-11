"""Ticket 83 revision04 acceptance: `check` and `install` stop when no confirmation on record matches the bundle.

The record lies beside the bundle directory (reference section 6). The runner is called only as a
command line, on repositories and bundles built under the test's own temporary directory.
"""

from __future__ import annotations

import json
import os
from collections.abc import Callable
from pathlib import Path

import pytest

from spec_bundle_support import (
    CONFIG_BASE,
    Project,
    capture_lines,
    confirmation,
    confirmation_path,
    make_project,
    obj,
    runner,
    sha256_bytes,
    steps,
    write_confirmation,
)


Spoil = Callable[[Path, str], None]


def manifest_digest(project: Project) -> str:
    return sha256_bytes((project.bundle / "manifest.json").read_bytes())


def check_lines(project: Project) -> tuple[int, list[str]]:
    result = runner("check", *project.common())
    found = steps(result)
    assert [step.id for step in found] == ["CHECK"], result.stdout + result.stderr
    assert found[0].exit == result.code
    return result.code, capture_lines(project.out / "CHECK.txt")


def test_check_names_the_confirmation_that_matches_the_manifest(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    code, lines = check_lines(project)
    assert code == 0, lines
    assert lines == [
        f"HEAD OK {project.base}",
        "BRANCH OK work",
        "STATUS CLEAN",
        f"CONFIRMATION OK {manifest_digest(project)}",
        "exit=0",
    ]


def test_check_stops_when_no_confirmation_is_on_record(tmp_path: Path) -> None:
    project = make_project(tmp_path, confirmed=False)
    code, lines = check_lines(project)
    assert code == 1
    missing = [line for line in lines if line.startswith("CONFIRMATION ")]
    assert len(missing) == 1, lines
    assert missing[0].startswith("CONFIRMATION MISSING ")
    assert Path(missing[0][len("CONFIRMATION MISSING ") :]).resolve() == confirmation_path(project.bundle).resolve()
    assert lines[:3] == [f"HEAD OK {project.base}", "BRANCH OK work", "STATUS CLEAN"]
    assert lines[-1] == "exit=1"


def test_check_stops_when_the_confirmation_names_another_digest(tmp_path: Path) -> None:
    project = make_project(tmp_path, confirmed=False)
    write_confirmation(project.bundle, confirmation("f" * 64))
    code, lines = check_lines(project)
    assert code == 1
    assert f"CONFIRMATION MISMATCH {'f' * 64} manifest={manifest_digest(project)}" in lines
    assert lines[-1] == "exit=1"


def test_a_confirmation_of_the_bundle_before_a_change_does_not_confirm_it(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    before = manifest_digest(project)
    manifest = project.bundle / "manifest.json"
    manifest.write_bytes(manifest.read_bytes().replace(b'"revision": 1', b'"revision": 2'))
    code, lines = check_lines(project)
    assert code == 1
    assert f"CONFIRMATION MISMATCH {before} manifest={manifest_digest(project)}" in lines


def _not_json(path: Path, _: str) -> None:
    path.write_bytes(b"{not json\n")


def _repeated_key(path: Path, digest: str) -> None:
    path.write_bytes(f'{{"schema_version": 1, "schema_version": 1, "manifest_sha256": "{digest}"}}\n'.encode("utf-8"))


def _byte_order_mark(path: Path, digest: str) -> None:
    path.write_bytes(b"\xef\xbb\xbf" + path.read_bytes())


def _owner_answer_missing(path: Path, digest: str) -> None:
    record = confirmation(digest)
    del record["owner_answer"]
    write_record(path, record)


def _quote_blank(path: Path, digest: str) -> None:
    record = confirmation(digest)
    obj(record["owner_answer"])["quote"] = " "
    write_record(path, record)


def _row_blank(path: Path, digest: str) -> None:
    record = confirmation(digest)
    obj(record["owner_answer"])["row"] = ""
    write_record(path, record)


def _date_malformed(path: Path, digest: str) -> None:
    record = confirmation(digest)
    obj(record["owner_answer"])["date"] = "2026-12-1"
    write_record(path, record)


def _unknown_key(path: Path, digest: str) -> None:
    record = confirmation(digest)
    record["confirmed_by"] = "control plane"
    write_record(path, record)


def _digest_upper_case(path: Path, digest: str) -> None:
    write_record(path, confirmation(digest.upper()))


def _schema_two(path: Path, digest: str) -> None:
    record = confirmation(digest)
    record["schema_version"] = 2
    write_record(path, record)


def _owner_answer_unknown_key(path: Path, digest: str) -> None:
    record = confirmation(digest)
    obj(record["owner_answer"])["confirmed_by"] = "control plane"
    write_record(path, record)


def _not_utf_8(path: Path, digest: str) -> None:
    path.write_bytes(path.read_bytes().replace("派".encode("utf-8"), b"\xff"))


def write_record(path: Path, record: dict[str, object]) -> None:
    path.write_bytes((json.dumps(record, ensure_ascii=False) + "\n").encode("utf-8"))


@pytest.mark.parametrize(
    "spoil",
    [
        _not_json,
        _repeated_key,
        _byte_order_mark,
        _owner_answer_missing,
        _quote_blank,
        _row_blank,
        _date_malformed,
        _unknown_key,
        _digest_upper_case,
        _schema_two,
        _owner_answer_unknown_key,
        _not_utf_8,
    ],
    ids=[
        "not-json",
        "repeated-key",
        "byte-order-mark",
        "owner-answer-missing",
        "quote-blank",
        "row-blank",
        "date-malformed",
        "unknown-key",
        "digest-upper-case",
        "schema-2",
        "owner-answer-unknown-key",
        "not-utf-8",
    ],
)
def test_check_stops_when_the_confirmation_is_not_a_record_of_the_format(tmp_path: Path, spoil: Spoil) -> None:
    project = make_project(tmp_path)
    spoil(confirmation_path(project.bundle), manifest_digest(project))
    code, lines = check_lines(project)
    assert code == 1
    invalid = [line for line in lines if line.startswith("CONFIRMATION ")]
    assert len(invalid) == 1 and invalid[0].startswith("CONFIRMATION INVALID "), lines
    assert lines[-1] == "exit=1"


def test_check_finds_the_record_from_a_bundle_path_with_a_parent_step_and_a_trailing_separator(
    tmp_path: Path,
) -> None:
    project = make_project(tmp_path)
    given = str(project.scratch / ".." / project.bundle.name) + os.sep
    result = runner("check", "--bundle", given, "--worktree", str(project.repo), "--out", str(project.out))
    assert result.code == 0, result.stdout + result.stderr
    assert capture_lines(project.out / "CHECK.txt")[3] == f"CONFIRMATION OK {manifest_digest(project)}"


def test_install_writes_nothing_without_a_confirmation(tmp_path: Path) -> None:
    project = make_project(tmp_path, confirmed=False)
    result = runner("install", *project.common())
    assert result.code == 1, result.stdout + result.stderr
    assert [step.id for step in steps(result)] == ["INSTALL"]
    lines = capture_lines(project.out / "INSTALL.txt")
    assert any(line.startswith("CONFIRMATION MISSING ") for line in lines)
    assert lines[-1] == "exit=1"
    assert not (project.repo / "tests" / "test_feature.py").exists()
    assert not (project.repo / "docs" / "notice.md").exists()
    assert (project.repo / "config.txt").read_bytes() == CONFIG_BASE


def test_a_schema_two_bundle_needs_its_confirmation_too(tmp_path: Path) -> None:
    project = make_project(tmp_path, confirmed=False, schema=2)
    code, lines = check_lines(project)
    assert code == 1
    assert any(line.startswith("CONFIRMATION MISSING ") for line in lines)
    write_confirmation(project.bundle)
    code, lines = check_lines(project)
    assert code == 0, lines
    assert f"CONFIRMATION OK {manifest_digest(project)}" in lines


# ----------------------------------------------------------------------------- revision07
# Pins of behaviour that the candidate of revision06 has and no case held (code review S83R6-04).


def _another_digest(path: Path, _: str) -> None:
    write_record(path, confirmation("f" * 64))


@pytest.mark.parametrize(
    ("spoil", "word"),
    [(_another_digest, "MISMATCH"), (_not_json, "INVALID")],
    ids=["another-digest", "not-json"],
)
def test_install_writes_nothing_when_the_confirmation_does_not_match(tmp_path: Path, spoil: Spoil, word: str) -> None:
    project = make_project(tmp_path)
    spoil(confirmation_path(project.bundle), manifest_digest(project))
    result = runner("install", *project.common())
    assert result.code == 1, result.stdout + result.stderr
    assert [step.id for step in steps(result)] == ["INSTALL"]
    lines = capture_lines(project.out / "INSTALL.txt")
    found = [line for line in lines if line.startswith("CONFIRMATION ")]
    assert len(found) == 1 and found[0].startswith(f"CONFIRMATION {word} "), lines
    assert lines[-1] == "exit=1"
    assert not (project.repo / "tests" / "test_feature.py").exists()
    assert not (project.repo / "docs" / "notice.md").exists()
    assert (project.repo / "config.txt").read_bytes() == CONFIG_BASE


def test_a_digest_that_differs_from_the_manifest_s_only_in_its_last_digit_is_a_mismatch(tmp_path: Path) -> None:
    project = make_project(tmp_path, confirmed=False)
    digest = manifest_digest(project)
    near = digest[:63] + ("1" if digest[63] == "0" else "0")
    write_confirmation(project.bundle, confirmation(near))
    code, lines = check_lines(project)
    assert code == 1
    assert f"CONFIRMATION MISMATCH {near} manifest={digest}" in lines
    assert lines[-1] == "exit=1"
