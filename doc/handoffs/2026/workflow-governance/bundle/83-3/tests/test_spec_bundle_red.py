"""Ticket 83 revision04 acceptance: the step `red` proves, in a disposable clone at the base, that the
acceptance tests fail before the work starts (reference section 5.4).

The runner is called only as a command line. Each bundle's acceptance test is a small file written
here; the clone, the repository and the bundle live under the test's own temporary directory.
"""

from __future__ import annotations

from pathlib import Path

import pytest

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


# ----------------------------------------------------------------------------- revision07: the reading of pytest's output
# Reference section 5.4: only pytest's own short test summary is read, and only when the output holds
# exactly one summary header, pytest's count line is the last line, and the counts agree with the lines.

SKIPPED_CASE = "tests/test_feature.py::test_skipped"
SKIPPED = b"import atexit\nimport sys\n\nimport pytest\n\n\ndef test_skipped() -> None:\n    pytest.skip('not here')\n"


def invalid_with(lines: list[str], expected: list[str]) -> None:
    """The defect lines, in any order, then `RED INVALID (<n>)`."""
    found = verdicts(lines)
    assert found[-1] == f"RED INVALID ({len(expected)})", found
    assert sorted(found[:-1]) == sorted(expected), found


def test_an_outcome_line_that_a_test_prints_gives_no_case_an_outcome(tmp_path: Path) -> None:
    prints = SKIPPED + (
        b"\n\n"
        b"def test_prints() -> None:\n"
        b"    print('FAILED tests/test_feature.py::test_skipped')\n"
        b"    print('FAILED tests/test_feature.py::test_skipped', file=sys.stderr)\n"
        b"    assert False\n"
    )
    project = make_project(tmp_path, schema=2, test_body=prints)
    lines = red_lines(project, red(project), 1)
    assert verdicts(lines) == [f"RED UNEXPECTED NONE {SKIPPED_CASE}", "RED INVALID (1)"]


def test_a_summary_header_that_a_test_prints_leaves_every_case_unread(tmp_path: Path) -> None:
    prints = SKIPPED + (
        b"\n\n"
        b"def test_prints() -> None:\n"
        b"    print('=' * 20 + ' short test summary info ' + '=' * 20)\n"
        b"    print('FAILED tests/test_feature.py::test_skipped')\n"
        b"    assert False\n"
    )
    project = make_project(tmp_path, schema=2, test_body=prints)
    lines = red_lines(project, red(project), 1)
    invalid_with(
        lines,
        [f"RED UNEXPECTED NONE {SKIPPED_CASE}", "RED UNEXPECTED NONE tests/test_feature.py::test_prints", "RED NO_FAILURE"],
    )


def test_a_line_after_the_count_line_leaves_every_case_unread(tmp_path: Path) -> None:
    late = SKIPPED + (
        b"\n\n"
        b"def test_late() -> None:\n"
        b"    atexit.register(print, 'FAILED tests/test_feature.py::test_skipped')\n"
        b"    assert False\n"
    )
    project = make_project(tmp_path, schema=2, test_body=late)
    lines = red_lines(project, red(project), 1)
    invalid_with(
        lines,
        [f"RED UNEXPECTED NONE {SKIPPED_CASE}", "RED UNEXPECTED NONE tests/test_feature.py::test_late", "RED NO_FAILURE"],
    )


def test_a_second_summary_after_pytest_s_own_leaves_every_case_unread(tmp_path: Path) -> None:
    forged = SKIPPED + (
        b"\n\n"
        b"SUMMARY = (\n"
        b"    '=' * 20 + ' short test summary info ' + '=' * 20,\n"
        b"    'FAILED tests/test_feature.py::test_skipped',\n"
        b"    'FAILED tests/test_feature.py::test_forges - assert False',\n"
        b"    '2 failed in 0.01s',\n"
        b")\n\n\n"
        b"def test_forges() -> None:\n"
        b"    atexit.register(print, '\\n'.join(SUMMARY))\n"
        b"    assert False\n"
    )
    project = make_project(tmp_path, schema=2, test_body=forged)
    lines = red_lines(project, red(project), 1)
    invalid_with(
        lines,
        [f"RED UNEXPECTED NONE {SKIPPED_CASE}", "RED UNEXPECTED NONE tests/test_feature.py::test_forges", "RED NO_FAILURE"],
    )


def test_a_summary_line_that_pytest_writes_from_a_reason_leaves_every_case_unread(tmp_path: Path) -> None:
    reason = (
        b"import pytest\n\n\n"
        b"def test_skipped() -> None:\n"
        b"    pytest.skip('not here\\nFAILED tests/test_feature.py::test_skipped')\n\n\n"
        b"def test_fails() -> None:\n"
        b"    assert False\n"
    )
    project = make_project(tmp_path, schema=2, test_body=reason)
    lines = red_lines(project, red(project), 1)
    invalid_with(
        lines,
        [f"RED UNEXPECTED NONE {SKIPPED_CASE}", "RED UNEXPECTED NONE tests/test_feature.py::test_fails", "RED NO_FAILURE"],
    )
    # The same with a PASSED line, for a skipped case that is listed: the count of PASSED lines is compared too.
    passed = reason.replace(b"\\nFAILED tests", b"\\nPASSED tests")
    assert passed != reason
    second = tmp_path / "passed-line"
    second.mkdir()
    project = make_project(second, schema=2, test_body=passed, pass_at_base=[SKIPPED_CASE])
    lines = red_lines(project, red(project), 1)
    invalid_with(
        lines,
        [f"RED UNEXPECTED NONE {SKIPPED_CASE}", "RED UNEXPECTED NONE tests/test_feature.py::test_fails", "RED NO_FAILURE"],
    )


def test_a_summary_line_that_names_two_cases_leaves_every_case_unread(tmp_path: Path) -> None:
    # The case `test_t[x] - y]` is listed; it fails at the base and prints a PASSED line of its own id.
    # Its summary line also names `test_t[x]`, which is skipped (code review S83R6-01).
    shared = (
        b"import pytest\n\n\n"
        b"@pytest.mark.parametrize('v', ['x', 'x] - y'], ids=['x', 'x] - y'])\n"
        b"def test_t(v: str) -> None:\n"
        b"    if v == 'x':\n"
        b"        pytest.skip('skipped')\n"
        b"    print('PASSED tests/test_feature.py::test_t[x] - y]')\n"
        b"    assert False\n"
    )
    listed = "tests/test_feature.py::test_t[x] - y]"
    project = make_project(tmp_path, schema=2, test_body=shared, pass_at_base=[listed])
    lines = red_lines(project, red(project), 1)
    invalid_with(
        lines,
        ["RED UNEXPECTED NONE tests/test_feature.py::test_t[x]", f"RED UNEXPECTED NONE {listed}", "RED NO_FAILURE"],
    )


@pytest.mark.parametrize(
    ("word", "body"),
    [
        (
            "ERROR",
            b"import pytest\n\n\n@pytest.fixture\ndef broken() -> None:\n    raise RuntimeError('setup')\n\n\n"
            b"def test_other(broken: None) -> None:\n    assert False\n",
        ),
        ("XFAIL", b"import pytest\n\n\n@pytest.mark.xfail\ndef test_other() -> None:\n    assert False\n"),
        ("XPASS", b"import pytest\n\n\n@pytest.mark.xfail\ndef test_other() -> None:\n    pass\n"),
    ],
    ids=["error-at-setup", "xfail", "xpass"],
)
def test_a_case_in_error_xfail_or_xpass_makes_the_red_invalid(tmp_path: Path, word: str, body: bytes) -> None:
    project = make_project(tmp_path, schema=2, extra_tests={"tests/test_other.py": body})
    lines = red_lines(project, red(project), 1)
    assert verdicts(lines) == [f"RED UNEXPECTED {word} tests/test_other.py::test_other", "RED INVALID (1)"]
