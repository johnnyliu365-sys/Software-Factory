"""Ticket 83 revision09 acceptance: what the pytest commands of `red` and `mutate` run with, how a subtest's
summary line is read, and the time limit of those commands (reference sections 5.4 and 5.9; findings S83R8-03,
S83R8-04 and S83R8-05 of the code review of closure revision08, and the note on a time limit).

The runner is called only as a command line. Each bundle's acceptance test is a small file written here.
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
    make_project,
    mutation,
    python_cell,
    runner,
    runner_with,
    steps,
)

FEATURE_CASE = "tests/test_feature.py::test_feature_exists"
KEPT_CASE = "tests/test_feature.py::test_config_is_kept"
TWO_CASES = FEATURE_TEST + (
    b"\n\n"
    b"def test_config_is_kept() -> None:\n"
    b"    assert (Path(__file__).resolve().parents[1] / \"config.txt\").exists()\n"
)
# A stand-in for pytest that reports the one case of the feature as failed, and nothing else.
FORGED_PYTEST = (
    b"import sys\n"
    b"if '--collect-only' in sys.argv:\n"
    b"    print('tests/test_feature.py::test_feature_exists')\n"
    b"    print()\n"
    b"    print('1 test collected in 0.01s')\n"
    b"    raise SystemExit(0)\n"
    b"print('=' * 27 + ' short test summary info ' + '=' * 27)\n"
    b"print('FAILED tests/test_feature.py::test_feature_exists - assert False')\n"
    b"print('1 failed in 0.01s')\n"
    b"raise SystemExit(1)\n"
)
LEAVE_OUT_THE_KEPT_CASE = (
    b"def pytest_collection_modifyitems(config, items):\n"
    b"    items[:] = [item for item in items if 'test_config_is_kept' not in item.nodeid]\n"
)
# Python that makes feature.txt look absent: what a file read before the test could do.
HIDE_FEATURE = (
    b"import pathlib\n"
    b"_exists = pathlib.Path.exists\n"
    b"pathlib.Path.exists = lambda self, *a, **k: False if self.name == 'feature.txt' else _exists(self, *a, **k)\n"
)
DELETE_FEATURE = (
    b"diff --git a/feature.txt b/feature.txt\n"
    b"deleted file mode 100644\n"
    b"--- a/feature.txt\n"
    b"+++ /dev/null\n"
    b"@@ -1 +0,0 @@\n"
    b"-feature\n"
)


def red(project: Project, changes: dict[str, str | None] | None = None, *extra: str) -> list[str]:
    """The defect and verdict lines of RED.txt, after a `red` whose exit agrees with them."""
    result = runner_with(changes or {}, "red", *project.common(), *project.clones(), *extra)
    assert result.code in (0, 1), result.stdout + result.stderr
    lines = capture_lines(project.out / "RED.txt")
    assert lines[-1] == f"exit={result.code}"
    assert list(project.scratch.iterdir()) == []
    return [line for line in lines if line.startswith("RED ")]


def added_file(path: str, data: bytes) -> bytes:
    """A patch in the form `git apply` reads that adds one file."""
    lines = data.split(b"\n")[:-1]
    header = (
        f"diff --git a/{path} b/{path}\nnew file mode 100644\n--- /dev/null\n+++ b/{path}\n@@ -0,0 +1,{len(lines)} @@\n"
    ).encode("utf-8")
    return header + b"".join(b"+" + line + b"\n" for line in lines)


def mutate_one(
    tmp_path: Path,
    patch: bytes,
    *extra: str,
    test_body: bytes = FEATURE_TEST,
    extra_files: dict[str, bytes] | None = None,
) -> tuple[Result, list[str]]:
    """A candidate on which every acceptance test passes, one mutation M1 naming the feature case, its capture."""
    project = make_project(
        tmp_path,
        schema=2,
        test_body=test_body,
        extra_files=extra_files,
        mutations=[mutation("M1", "test_feature_exists", "The patch makes feature.txt look absent.")],
    )
    assert runner("install", *project.common()).code == 0
    (project.repo / "feature.txt").write_bytes(b"feature\n")
    candidate = commit_all(project.repo, "candidate")
    project.out.mkdir(parents=True, exist_ok=True)
    (project.out / "M1.patch").write_bytes(patch)
    result = runner("mutate", *project.common(), *project.clones(), "--candidate", candidate, *extra)
    assert [(step.id, step.exit) for step in steps(result)] == [("M1", result.code)], result.stdout + result.stderr
    lines = capture_lines(project.out / "M1.txt")
    assert lines[-1] == f"exit={result.code}"
    assert list(project.scratch.iterdir()) == []
    return result, lines


# ----------------------------------------------------------------------------- the seat's environment (S83R8-04)


def test_pytest_addopts_of_the_seat_s_environment_does_not_reach_pytest(tmp_path: Path) -> None:
    project = make_project(tmp_path, schema=2, test_body=TWO_CASES)
    lines = red(project, {"PYTEST_ADDOPTS": '-k "not test_config_is_kept"'})
    assert lines == [f"RED UNEXPECTED PASSED {KEPT_CASE}", "RED INVALID (1)"]


def test_a_plugin_named_by_the_seat_s_environment_is_not_loaded(tmp_path: Path) -> None:
    plugins = tmp_path / "plugins"
    plugins.mkdir()
    (plugins / "t83_leave_out.py").write_bytes(LEAVE_OUT_THE_KEPT_CASE)
    project = make_project(tmp_path, schema=2, test_body=TWO_CASES)
    lines = red(project, {"PYTEST_PLUGINS": "t83_leave_out", "PYTHONPATH": str(plugins)})
    assert lines == [f"RED UNEXPECTED PASSED {KEPT_CASE}", "RED INVALID (1)"]


def test_a_pytest_found_through_pythonpath_does_not_run_in_place_of_pytest(tmp_path: Path) -> None:
    stand_in = tmp_path / "stand-in"
    stand_in.mkdir()
    (stand_in / "pytest.py").write_bytes(FORGED_PYTEST)
    project = make_project(tmp_path, schema=2, test_body=TWO_CASES)
    lines = red(project, {"PYTHONPATH": str(stand_in)})
    assert lines == [f"RED UNEXPECTED PASSED {KEPT_CASE}", "RED INVALID (1)"]


def test_a_pytest_py_at_the_top_of_the_base_does_not_run_in_place_of_pytest(tmp_path: Path) -> None:
    project = make_project(tmp_path, schema=2, test_body=TWO_CASES, extra_files={"pytest.py": FORGED_PYTEST})
    assert red(project) == [f"RED UNEXPECTED PASSED {KEPT_CASE}", "RED INVALID (1)"]


# An acceptance test that imports a package of the base's own from the top of the clone, as this repository's do.
TOP_PACKAGE = {"t83_top/__init__.py": b"MARK = 'top'\n"}
TOP_PACKAGE_TEST = (
    b"from pathlib import Path\n\n"
    b"from t83_top import MARK\n\n\n"
    b"def test_feature_exists() -> None:\n"
    b"    assert MARK == 'top'\n"
    b"    assert (Path(__file__).resolve().parents[1] / \"feature.txt\").exists()\n"
)


def test_an_acceptance_test_that_imports_a_package_at_the_top_of_the_base_is_collected(tmp_path: Path) -> None:
    project = make_project(tmp_path, schema=2, test_body=TOP_PACKAGE_TEST, extra_files=TOP_PACKAGE)
    assert red(project) == ["RED VALID"]


def test_a_mutation_whose_test_imports_a_package_at_the_top_of_the_clone_is_red(tmp_path: Path) -> None:
    result, lines = mutate_one(tmp_path, DELETE_FEATURE, test_body=TOP_PACKAGE_TEST, extra_files=TOP_PACKAGE)
    assert result.code == 0, result.stdout + result.stderr
    assert lines[-2] == f"MUTATION RED {FEATURE_CASE}"


def test_a_case_that_a_setting_of_the_base_deselects_makes_the_red_invalid(tmp_path: Path) -> None:
    settings = b'[pytest]\naddopts = -k "not test_config_is_kept"\n'
    project = make_project(tmp_path, schema=2, test_body=TWO_CASES, extra_files={"pytest.ini": settings})
    assert red(project) == ["RED DESELECTED 1", "RED INVALID (1)"]


# ----------------------------------------------------------------------------- files pytest reads before a test (S83R8-03)


@pytest.mark.parametrize(
    ("path", "data"),
    [
        ("conftest.py", HIDE_FEATURE),
        ("tests/conftest.py", HIDE_FEATURE),
        ("__init__.py", HIDE_FEATURE),
        ("tests/__init__.py", HIDE_FEATURE),
        ("pytest.ini", b"[pytest]\naddopts = -q\n"),
        ("tests/pytest.ini", b"[pytest]\naddopts = -q\n"),
        (".pytest.ini", b"[pytest]\naddopts = -q\n"),
        ("pytest.toml", b'[pytest]\naddopts = ["-q"]\n'),
        (".pytest.toml", b'[pytest]\naddopts = ["-q"]\n'),
        ("tox.ini", b"[pytest]\naddopts = -q\n"),
        ("setup.cfg", b"[tool:pytest]\naddopts = -q\n"),
        ("pyproject.toml", b'[tool.pytest.ini_options]\naddopts = "-q"\n'),
    ],
    ids=[
        "conftest",
        "tests-conftest",
        "init",
        "tests-init",
        "pytest-ini",
        "tests-pytest-ini",
        "dot-pytest-ini",
        "pytest-toml",
        "dot-pytest-toml",
        "tox-ini",
        "setup-cfg",
        "pyproject-toml",
    ],
)
def test_a_patch_that_adds_a_file_pytest_reads_before_the_test_is_refused(tmp_path: Path, path: str, data: bytes) -> None:
    result, lines = mutate_one(tmp_path, added_file(path, data))
    assert result.code == 1, result.stdout + result.stderr
    assert f"CHANGES {path}" in lines
    assert lines[-2] == f"MUTATION CHANGES_TEST {path}"
    assert not any(line.startswith(("PASSED ", "FAILED ")) for line in lines)


def test_a_conftest_beside_the_tests_is_not_a_file_of_the_tests(tmp_path: Path) -> None:
    result, lines = mutate_one(tmp_path, added_file("docs/conftest.py", HIDE_FEATURE) + DELETE_FEATURE)
    assert result.code == 0, result.stdout + result.stderr
    assert lines[-2] == f"MUTATION RED {FEATURE_CASE}"


def test_a_pytest_py_that_a_patch_adds_at_the_top_does_not_run_in_place_of_pytest(tmp_path: Path) -> None:
    result, lines = mutate_one(tmp_path, added_file("pytest.py", FORGED_PYTEST))
    assert result.code == 1, result.stdout + result.stderr
    assert lines[-2] == f"MUTATION NOT_RED PASSED {FEATURE_CASE}"


# ----------------------------------------------------------------------------- subtests (S83R8-05)

FIXTURE_SUBTEST_FAILS = (
    b"from pathlib import Path\n\n\n"
    b"def test_feature_exists(subtests):\n"
    b"    with subtests.test(i=0):\n"
    b"        assert (Path(__file__).resolve().parents[1] / \"feature.txt\").exists()\n\n\n"
    b"def test_config_is_kept() -> None:\n"
    b"    assert (Path(__file__).resolve().parents[1] / \"config.txt\").exists()\n"
)
FIXTURE_SUBTEST_PASSES = FEATURE_TEST + (
    b"\n\n"
    b"def test_config_is_kept(subtests):\n"
    b"    for i in range(2):\n"
    b"        with subtests.test(i=i):\n"
    b"            assert (Path(__file__).resolve().parents[1] / \"config.txt\").exists()\n"
)
UNITTEST_SUBTEST_FAILS = (
    b"import unittest\nfrom pathlib import Path\n\n\n"
    b"class T(unittest.TestCase):\n"
    b"    def test_feature_exists(self) -> None:\n"
    b"        with self.subTest(i=0):\n"
    b"            self.assertTrue((Path(__file__).resolve().parents[1] / \"feature.txt\").exists())\n"
)
UNITTEST_SUBTEST_PASSES = FEATURE_TEST + (
    b"\n\nimport unittest\n\n\n"
    b"class T(unittest.TestCase):\n"
    b"    def test_config_is_kept(self) -> None:\n"
    b"        for i in range(2):\n"
    b"            with self.subTest(i=i):\n"
    b"                self.assertTrue((Path(__file__).resolve().parents[1] / \"config.txt\").exists())\n"
)


def test_a_case_whose_subtest_fails_reads_failed_with_the_subtests_fixture(tmp_path: Path) -> None:
    project = make_project(tmp_path, schema=2, test_body=FIXTURE_SUBTEST_FAILS, pass_at_base=[KEPT_CASE])
    assert red(project) == ["RED VALID"]


def test_a_unittest_case_whose_subtest_fails_is_never_read_as_passed(tmp_path: Path) -> None:
    project = make_project(tmp_path, schema=2, test_body=UNITTEST_SUBTEST_FAILS)
    case = "tests/test_feature.py::T::test_feature_exists"
    assert red(project) == [f"RED UNEXPECTED PASSED+FAILED {case}", "RED INVALID (1)"]


def test_a_case_whose_subtests_pass_reads_passed_with_the_subtests_fixture(tmp_path: Path) -> None:
    project = make_project(tmp_path, schema=2, test_body=FIXTURE_SUBTEST_PASSES, pass_at_base=[KEPT_CASE])
    assert red(project) == ["RED VALID"]


def test_a_unittest_case_whose_subtests_pass_reads_passed(tmp_path: Path) -> None:
    kept = "tests/test_feature.py::T::test_config_is_kept"
    project = make_project(tmp_path, schema=2, test_body=UNITTEST_SUBTEST_PASSES, pass_at_base=[kept])
    assert red(project) == ["RED VALID"]


# ----------------------------------------------------------------------------- the time limit

SLOW_CASE = FEATURE_TEST + b"\n\nimport time\n\n\ndef test_slow() -> None:\n    time.sleep(30)\n"
SLOW_WHEN_ABSENT = (
    b"import time\nfrom pathlib import Path\n\n\n"
    b"def test_feature_exists() -> None:\n"
    b"    if not (Path(__file__).resolve().parents[1] / \"feature.txt\").exists():\n"
    b"        time.sleep(30)\n"
    b"    assert (Path(__file__).resolve().parents[1] / \"feature.txt\").exists()\n"
)


def test_a_pytest_command_of_red_that_runs_past_its_time_limit_makes_the_red_invalid(tmp_path: Path) -> None:
    project = make_project(tmp_path, schema=2, test_body=SLOW_CASE)
    assert red(project, None, "--pytest-timeout", "5") == ["RED TIMEOUT 5", "RED INVALID (1)"]


def test_a_pytest_command_of_mutate_that_runs_past_its_time_limit_gives_the_case_no_outcome(tmp_path: Path) -> None:
    result, lines = mutate_one(tmp_path, DELETE_FEATURE, "--pytest-timeout", "5", test_body=SLOW_WHEN_ABSENT)
    assert result.code == 1, result.stdout + result.stderr
    assert "TIMEOUT 5" in lines
    assert lines[-2] == f"MUTATION NOT_RED NONE {FEATURE_CASE}"


@pytest.mark.parametrize(
    ("option", "value"),
    [("--pytest-timeout", "0"), ("--pytest-timeout", "inf"), ("--lock-renew", "0"), ("--lock-renew", "2700")],
    ids=["timeout-zero", "timeout-infinite", "renew-zero", "renew-too-long"],
)
def test_an_option_value_out_of_its_range_is_a_usage_error(tmp_path: Path, option: str, value: str) -> None:
    project = make_project(tmp_path, schema=2, cells=[python_cell("H1", "held", "print('h1')", host_lock=True)])
    if option == "--pytest-timeout":
        command = ["red", *project.common(), *project.clones()]
        good = "1800"
    else:
        locks = str(tmp_path / "locks")
        command = ["run", *project.common(), *project.clones(), "--group", "held", "--lock-root", locks]
        good = "2699"
    accepted = runner(*command, option, good)
    assert accepted.code == 0, accepted.stdout + accepted.stderr
    refused = runner(*command, option, value)
    assert refused.code == 3, refused.stdout + refused.stderr
