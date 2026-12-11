"""Ticket 83 revision04 acceptance: the step `red` proves, in a disposable clone at the base, that the
acceptance tests fail before the work starts (reference section 5.4).

The runner is called only as a command line. Each bundle's acceptance test is a small file written
here; the clone, the repository and the bundle live under the test's own temporary directory.
"""

from __future__ import annotations

from pathlib import Path

from spec_bundle_support import (
    FEATURE_TEST,
    Project,
    Result,
    capture_lines,
    commit_all,
    git,
    make_project,
    runner,
    same_path,
    steps,
)

FEATURE_CASE = "tests/test_feature.py::test_feature_exists"
KEPT_CASE = "tests/test_feature.py::test_config_is_kept"
# One case that fails at the base (no feature.txt there) and one that passes there (config.txt is at the base).
TWO_CASES = FEATURE_TEST + (
    b"\n\n"
    b"def test_config_is_kept() -> None:\n"
    b"    assert (Path(__file__).resolve().parents[1] / \"config.txt\").exists()\n"
)
# A case that passes at the base and whose id starts with the id of a case that fails there.
PREFIX_CASE = "tests/test_feature.py::test_feature_exists_or_config_is_kept"
PREFIX_CASES = FEATURE_TEST + (
    b"\n\n"
    b"def test_feature_exists_or_config_is_kept() -> None:\n"
    b"    assert (Path(__file__).resolve().parents[1] / \"config.txt\").exists()\n"
)


def red(project: Project) -> Result:
    return runner("red", *project.common(), *project.clones())


def red_lines(project: Project, result: Result, code: int) -> list[str]:
    assert result.code == code, result.stdout + result.stderr
    found = steps(result)
    assert [(step.id, step.exit, step.expected) for step in found] == [("RED", code, None)], result.stdout
    assert same_path(found[0].capture, project.out / "RED.txt")
    lines = capture_lines(project.out / "RED.txt")
    assert lines[-1] == f"exit={code}"
    return lines


def verdicts(lines: list[str]) -> list[str]:
    return [line for line in lines if line.startswith("RED ")]


def test_red_is_valid_when_every_case_fails_at_the_base(tmp_path: Path) -> None:
    project = make_project(tmp_path, schema=2)
    (project.repo / "feature.txt").write_bytes(b"feature\n")
    head = commit_all(project.repo, "work after the base: the case would pass here")
    lines = red_lines(project, red(project), 0)
    assert verdicts(lines) == ["RED VALID"]
    assert lines[-2] == "RED VALID"
    assert any(line.startswith("FAILED " + FEATURE_CASE) for line in lines)
    assert list(project.scratch.iterdir()) == []
    assert git(project.repo, "rev-parse", "HEAD") == head
    assert git(project.repo, "status", "--porcelain", "--untracked-files=all") == ""


def test_red_takes_a_schema_one_bundle_as_one_with_no_case_passing_at_the_base(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    lines = red_lines(project, red(project), 0)
    assert verdicts(lines) == ["RED VALID"]


def test_a_case_that_passes_at_the_base_and_is_not_listed_makes_the_red_invalid(tmp_path: Path) -> None:
    project = make_project(tmp_path, schema=2, test_body=TWO_CASES)
    lines = red_lines(project, red(project), 1)
    assert verdicts(lines) == [f"RED UNEXPECTED PASSED {KEPT_CASE}", "RED INVALID (1)"]


def test_a_listed_case_that_passes_at_the_base_keeps_the_red_valid(tmp_path: Path) -> None:
    project = make_project(tmp_path, schema=2, test_body=TWO_CASES, pass_at_base=[KEPT_CASE])
    lines = red_lines(project, red(project), 0)
    assert verdicts(lines) == ["RED VALID"]
    assert f"PASSED {KEPT_CASE}" in lines


def test_a_case_is_read_by_its_whole_node_id(tmp_path: Path) -> None:
    project = make_project(tmp_path, schema=2, test_body=PREFIX_CASES, pass_at_base=[PREFIX_CASE])
    lines = red_lines(project, red(project), 0)
    assert verdicts(lines) == ["RED VALID"]
    assert f"PASSED {PREFIX_CASE}" in lines
    assert any(line.startswith("FAILED " + FEATURE_CASE) for line in lines)


def test_a_listed_case_that_fails_at_the_base_makes_the_red_invalid(tmp_path: Path) -> None:
    project = make_project(tmp_path, schema=2, test_body=TWO_CASES, pass_at_base=[KEPT_CASE, FEATURE_CASE])
    lines = red_lines(project, red(project), 1)
    assert verdicts(lines) == [f"RED UNEXPECTED FAILED {FEATURE_CASE}", "RED INVALID (1)"]


def test_a_listed_case_that_is_not_collected_makes_the_red_invalid(tmp_path: Path) -> None:
    absent = "tests/test_feature.py::test_absent"
    project = make_project(tmp_path, schema=2, pass_at_base=[absent])
    lines = red_lines(project, red(project), 1)
    assert verdicts(lines) == [f"RED NOT_COLLECTED {absent}", "RED INVALID (1)"]


def test_a_test_file_that_cannot_be_collected_makes_the_red_invalid(tmp_path: Path) -> None:
    broken = b"import module_that_does_not_exist_t83\n\n\ndef test_never() -> None:\n    pass\n"
    project = make_project(tmp_path, schema=2, extra_tests={"tests/test_broken.py": broken})
    lines = red_lines(project, red(project), 1)
    assert verdicts(lines) == ["RED COLLECTION_FAILED 2", "RED INVALID (1)"]
    assert list(project.scratch.iterdir()) == []


def test_a_test_file_with_no_case_makes_the_red_invalid(tmp_path: Path) -> None:
    project = make_project(tmp_path, schema=2, extra_tests={"tests/test_empty.py": b"VALUE = 1\n"})
    lines = red_lines(project, red(project), 1)
    assert verdicts(lines) == ["RED NOT_COLLECTED tests/test_empty.py", "RED INVALID (1)"]


def test_a_skipped_case_makes_the_red_invalid(tmp_path: Path) -> None:
    skipped = b"import pytest\n\n\ndef test_skipped() -> None:\n    pytest.skip('not here')\n"
    project = make_project(tmp_path, schema=2, extra_tests={"tests/test_skipped.py": skipped})
    lines = red_lines(project, red(project), 1)
    assert verdicts(lines) == ["RED UNEXPECTED NONE tests/test_skipped.py::test_skipped", "RED INVALID (1)"]


def test_a_red_with_no_failure_is_invalid(tmp_path: Path) -> None:
    kept = b"from pathlib import Path\n\n\ndef test_config() -> None:\n    assert (Path(__file__).resolve().parents[1] / \"config.txt\").exists()\n"
    project = make_project(tmp_path, schema=2, test_body=kept, pass_at_base=["tests/test_feature.py::test_config"])
    lines = red_lines(project, red(project), 1)
    assert verdicts(lines) == ["RED NO_FAILURE", "RED INVALID (1)"]


def test_red_runs_at_the_base_with_the_tests_only(tmp_path: Path) -> None:
    reads_the_data = (
        b"from pathlib import Path\n\n\n"
        b"def test_the_data_file_is_not_installed() -> None:\n"
        b"    assert (Path(__file__).resolve().parents[1] / \"docs\" / \"notice.md\").exists()\n"
    )
    project = make_project(tmp_path, schema=2, test_body=reads_the_data)
    assert runner("install", *project.common()).code == 0
    commit_all(project.repo, "candidate")
    lines = red_lines(project, red(project), 0)
    assert verdicts(lines) == ["RED VALID"]


def test_a_scratch_entry_of_the_run_id_is_a_tool_fault_for_red(tmp_path: Path) -> None:
    project = make_project(tmp_path, schema=2)
    (project.scratch / "t83-red").mkdir()
    result = red(project)
    assert result.code == 2, result.stdout + result.stderr
    assert not (project.out / "RED.txt").exists()
