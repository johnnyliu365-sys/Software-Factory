"""Ticket 83 revision09 acceptance: in schema 3, `check` reads the effort the seat runs on from the environment
variable the bundle names, and stops when it differs from the seat entry or cannot be read (reference
section 5.2; REQ-20261120-044 order item 0o, layer (1), and order item 0v (2)).

The runner is called as a command line, with the variable set, set to another value, set empty or removed.
The test variable is one no host sets, so the cases do not depend on the host that runs them.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from spec_bundle_support import (
    EFFORT_VARIABLE,
    Project,
    capture_lines,
    make_project,
    runner_with,
    sha256_bytes,
    to_schema_three,
)

FEATURE_CASE = "tests/test_feature.py::test_feature_exists"
SENTENCE = "做好之後，專案裡會有 feature.txt 這個檔案。"


def seat_project(tmp_path: Path, *, effort_variable: str | None = EFFORT_VARIABLE) -> Project:
    """A schema 3 bundle whose seat entry has the effort `high` (the helper's) and names `effort_variable`."""
    project = make_project(tmp_path, schema=2)
    to_schema_three(project, {FEATURE_CASE: SENTENCE}, effort_variable=effort_variable)
    return project


def check_lines(project: Project, value: str | None, code: int) -> list[str]:
    result = runner_with({EFFORT_VARIABLE: value}, "check", *project.common())
    assert result.code == code, result.stdout + result.stderr
    lines = capture_lines(project.out / "CHECK.txt")
    assert lines[-1] == f"exit={code}"
    return lines[:-1]


def four_lines(project: Project) -> list[str]:
    digest = sha256_bytes((project.bundle / "manifest.json").read_bytes())
    return [f"HEAD OK {project.base}", "BRANCH OK work", "STATUS CLEAN", f"CONFIRMATION OK {digest}"]


def test_check_names_the_effort_the_seat_runs_on_when_it_matches(tmp_path: Path) -> None:
    project = seat_project(tmp_path)
    assert check_lines(project, "high", 0) == [*four_lines(project), "EFFORT OK high"]


def test_check_stops_when_the_effort_differs_from_the_seat_entry(tmp_path: Path) -> None:
    project = seat_project(tmp_path)
    assert check_lines(project, "low", 1) == [*four_lines(project), "EFFORT MISMATCH low expected=high"]


@pytest.mark.parametrize("value", [None, ""], ids=["unset", "empty"])
def test_check_stops_when_the_effort_cannot_be_read(tmp_path: Path, value: str | None) -> None:
    project = seat_project(tmp_path)
    assert check_lines(project, value, 1) == [*four_lines(project), f"EFFORT UNREADABLE {EFFORT_VARIABLE}"]


def test_check_says_so_when_the_bundle_names_no_effort_variable(tmp_path: Path) -> None:
    project = seat_project(tmp_path, effort_variable=None)
    assert check_lines(project, "low", 0) == [*four_lines(project), "EFFORT NOT_CHECKED"]


def test_install_writes_nothing_when_the_effort_differs(tmp_path: Path) -> None:
    project = seat_project(tmp_path)
    result = runner_with({EFFORT_VARIABLE: "low"}, "install", *project.common())
    assert result.code == 1, result.stdout + result.stderr
    lines = capture_lines(project.out / "INSTALL.txt")
    assert lines == [*four_lines(project), "EFFORT MISMATCH low expected=high", "exit=1"]
    assert not (project.repo / "tests" / "test_feature.py").exists()
    assert not (project.repo / "docs" / "notice.md").exists()


def test_install_writes_the_bundle_when_the_effort_matches(tmp_path: Path) -> None:
    project = seat_project(tmp_path)
    result = runner_with({EFFORT_VARIABLE: "high"}, "install", *project.common())
    assert result.code == 0, result.stdout + result.stderr
    lines = capture_lines(project.out / "INSTALL.txt")
    assert lines[:5] == [*four_lines(project), "EFFORT OK high"]
    assert (project.repo / "tests" / "test_feature.py").is_file()


def test_a_schema_two_bundle_has_no_effort_line(tmp_path: Path) -> None:
    project = make_project(tmp_path, schema=2)
    assert check_lines(project, "low", 0) == four_lines(project)
