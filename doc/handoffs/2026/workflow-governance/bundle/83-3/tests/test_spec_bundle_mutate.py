"""Ticket 83 revision04 acceptance: the step `mutate` applies each mutation's patch in a disposable clone
of the candidate and requires its named test red (reference section 5.9).

The bundle names each mutation; the patch `<out>/<id>.patch` is written after the candidate's commit,
as the implementing seat writes it. The runner is called only as a command line.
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
    mutation,
    runner,
    same_path,
    sha256_bytes,
    steps,
)

FEATURE_CASE = "tests/test_feature.py::test_feature_exists"
TWO_CASES = FEATURE_TEST + (
    b"\n\n"
    b"def test_config_is_kept() -> None:\n"
    b"    assert (Path(__file__).resolve().parents[1] / \"config.txt\").exists()\n"
)
# A case that passes under the patch and whose id starts with the id of the named case.
PREFIX_CASE = "tests/test_feature.py::test_feature_exists_or_config_is_kept"
PREFIX_CASES = FEATURE_TEST + (
    b"\n\n"
    b"def test_feature_exists_or_config_is_kept() -> None:\n"
    b"    assert (Path(__file__).resolve().parents[1] / \"config.txt\").exists()\n"
)
DELETE_FEATURE = (
    b"diff --git a/feature.txt b/feature.txt\n"
    b"deleted file mode 100644\n"
    b"--- a/feature.txt\n"
    b"+++ /dev/null\n"
    b"@@ -1 +0,0 @@\n"
    b"-feature\n"
)
CHANGE_CONFIG = (
    b"diff --git a/config.txt b/config.txt\n"
    b"--- a/config.txt\n"
    b"+++ b/config.txt\n"
    b"@@ -1,3 +1,3 @@\n"
    b" alpha\n"
    b"-beta two\n"
    b"+beta three\n"
    b" gamma\n"
)
DELETE_CONFIG = (
    b"diff --git a/config.txt b/config.txt\n"
    b"deleted file mode 100644\n"
    b"--- a/config.txt\n"
    b"+++ /dev/null\n"
    b"@@ -1,3 +0,0 @@\n"
    b"-alpha\n"
    b"-beta two\n"
    b"-gamma\n"
)
CHANGE_TEST = (
    b"diff --git a/tests/test_feature.py b/tests/test_feature.py\n"
    b"--- a/tests/test_feature.py\n"
    b"+++ b/tests/test_feature.py\n"
    b"@@ -4,2 +4,2 @@\n"
    b" def test_feature_exists() -> None:\n"
    b"-    assert (Path(__file__).resolve().parents[1] / \"feature.txt\").exists()\n"
    b"+    assert False\n"
)
STALE_CONTEXT = (
    b"diff --git a/config.txt b/config.txt\n"
    b"--- a/config.txt\n"
    b"+++ b/config.txt\n"
    b"@@ -1,3 +1,3 @@\n"
    b" alpha\n"
    b"-beta\n"
    b"+beta three\n"
    b" gamma\n"
)


def candidate_of(project: Project) -> str:
    """The bundle installed, feature.txt written, one commit: every acceptance test passes there."""
    assert runner("install", *project.common()).code == 0
    (project.repo / "feature.txt").write_bytes(b"feature\n")
    return commit_all(project.repo, "candidate")


def write_patch(project: Project, mutation_id: str, data: bytes) -> Path:
    project.out.mkdir(parents=True, exist_ok=True)
    path = project.out / f"{mutation_id}.patch"
    path.write_bytes(data)
    return path


def mutate(project: Project, candidate: str) -> Result:
    return runner("mutate", *project.common(), *project.clones(), "--candidate", candidate)


def one_mutation(tmp_path: Path, patch: bytes | None, *, test_body: bytes = FEATURE_TEST) -> tuple[Project, str, Result]:
    project = make_project(
        tmp_path,
        schema=2,
        test_body=test_body,
        mutations=[mutation("M1", "test_feature_exists", "The patch removes feature.txt.")],
    )
    candidate = candidate_of(project)
    if patch is not None:
        write_patch(project, "M1", patch)
    return project, candidate, mutate(project, candidate)


def mutation_lines(project: Project, result: Result, code: int) -> list[str]:
    assert result.code == code, result.stdout + result.stderr
    found = steps(result)
    assert [(step.id, step.exit, step.expected) for step in found] == [("M1", code, None)], result.stdout
    assert same_path(found[0].capture, project.out / "M1.txt")
    lines = capture_lines(project.out / "M1.txt")
    assert lines[-1] == f"exit={code}"
    return lines


def test_a_patch_that_turns_its_test_red_passes(tmp_path: Path) -> None:
    project, candidate, result = one_mutation(tmp_path, DELETE_FEATURE)
    lines = mutation_lines(project, result, 0)
    head, _, digest = lines[0].rpartition(" sha256=")
    assert head.startswith("PATCH ")
    assert same_path(head[len("PATCH ") :], project.out / "M1.patch")
    assert digest == sha256_bytes(DELETE_FEATURE)
    assert lines[1] == "CHANGES feature.txt"
    assert any(line.startswith("FAILED " + FEATURE_CASE) for line in lines)
    assert lines[-2] == f"MUTATION RED {FEATURE_CASE}"
    assert list(project.scratch.iterdir()) == []
    assert git(project.repo, "rev-parse", "HEAD") == candidate
    assert (project.repo / "feature.txt").read_bytes() == b"feature\n"
    assert git(project.repo, "status", "--porcelain") == ""


def test_a_patch_that_leaves_its_test_green_is_refused(tmp_path: Path) -> None:
    project, _, result = one_mutation(tmp_path, CHANGE_CONFIG)
    lines = mutation_lines(project, result, 1)
    assert lines[-2] == f"MUTATION NOT_RED PASSED {FEATURE_CASE}"


def test_only_the_named_test_counts(tmp_path: Path) -> None:
    project, _, result = one_mutation(tmp_path, DELETE_CONFIG, test_body=TWO_CASES)
    lines = mutation_lines(project, result, 1)
    assert any(line.startswith("FAILED tests/test_feature.py::test_config_is_kept") for line in lines)
    assert lines[-2] == f"MUTATION NOT_RED PASSED {FEATURE_CASE}"


def test_the_named_case_is_read_by_its_whole_node_id(tmp_path: Path) -> None:
    project, _, result = one_mutation(tmp_path, DELETE_FEATURE, test_body=PREFIX_CASES)
    lines = mutation_lines(project, result, 0)
    assert f"PASSED {PREFIX_CASE}" in lines
    assert lines[-2] == f"MUTATION RED {FEATURE_CASE}"


def test_a_patch_that_changes_an_acceptance_test_is_refused(tmp_path: Path) -> None:
    project, _, result = one_mutation(tmp_path, CHANGE_TEST)
    lines = mutation_lines(project, result, 1)
    assert lines[-2] == "MUTATION CHANGES_TEST tests/test_feature.py"
    assert not any(line.startswith("FAILED ") for line in lines)
    assert list(project.scratch.iterdir()) == []


def test_a_patch_that_does_not_apply_is_refused(tmp_path: Path) -> None:
    project, _, result = one_mutation(tmp_path, STALE_CONTEXT)
    lines = mutation_lines(project, result, 1)
    assert lines[-2] == "MUTATION NOT_APPLIED"
    assert list(project.scratch.iterdir()) == []


def test_a_missing_patch_is_refused(tmp_path: Path) -> None:
    project, _, result = one_mutation(tmp_path, None)
    lines = mutation_lines(project, result, 1)
    assert len(lines) == 2
    assert lines[0].startswith("MUTATION PATCH_MISSING ")
    assert same_path(lines[0][len("MUTATION PATCH_MISSING ") :], project.out / "M1.patch")


def test_a_mutation_that_is_not_red_does_not_stop_the_later_ones(tmp_path: Path) -> None:
    project = make_project(
        tmp_path,
        schema=2,
        mutations=[
            mutation("M1", "test_feature_exists", "The patch changes config.txt only."),
            mutation("M2", "test_feature_exists", "The patch removes feature.txt."),
        ],
    )
    candidate = candidate_of(project)
    write_patch(project, "M1", CHANGE_CONFIG)
    write_patch(project, "M2", DELETE_FEATURE)
    result = mutate(project, candidate)
    assert result.code == 1, result.stdout + result.stderr
    assert [(step.id, step.exit) for step in steps(result)] == [("M1", 1), ("M2", 0)]
    assert capture_lines(project.out / "M2.txt")[-2] == f"MUTATION RED {FEATURE_CASE}"
    assert list(project.scratch.iterdir()) == []


def test_a_bundle_without_a_mutation_is_a_usage_error(tmp_path: Path) -> None:
    project = make_project(tmp_path, schema=2)
    candidate = candidate_of(project)
    result = mutate(project, candidate)
    assert result.code == 3, result.stdout + result.stderr
    assert steps(result) == []


# ----------------------------------------------------------------------------- revision07
# Reference section 5.9: the outcomes are read as section 5.4 reads them, after the test file is collected,
# and the test guard holds for every form of patch that `git apply` takes.

ADD_SKIPFLAG = (
    b"diff --git a/skipflag b/skipflag\n"
    b"new file mode 100644\n"
    b"--- /dev/null\n"
    b"+++ b/skipflag\n"
    b"@@ -0,0 +1 @@\n"
    b"+1\n"
)
FLAGGED = b"from pathlib import Path\n\nimport pytest\n\nROOT = Path(__file__).resolve().parents[1]\n\n\n"
# `test_t[x]` is skipped under the patch and `test_t[x] - y]` fails; the failing case's summary line names both.
SHARED_IDS = FLAGGED + (
    b"@pytest.mark.parametrize('v', ['x', 'x] - y'], ids=['x', 'x] - y'])\n"
    b"def test_t(v: str) -> None:\n"
    b"    flag = (ROOT / 'skipflag').exists()\n"
    b"    if v == 'x':\n"
    b"        if flag:\n"
    b"            pytest.skip('flag')\n"
    b"        return\n"
    b"    assert not flag\n"
)
# Under the patch `test_t[x]` fails with the message `y]`, so its summary line is the whole id of the other
# case, which is skipped.
MESSAGE_IS_AN_ID = FLAGGED + (
    b"@pytest.mark.parametrize('v', ['x', 'x] - Failed: y'], ids=['x', 'x] - Failed: y'])\n"
    b"def test_t(v: str) -> None:\n"
    b"    if not (ROOT / 'skipflag').exists():\n"
    b"        return\n"
    b"    if v == 'x':\n"
    b"        pytest.fail('y]')\n"
    b"    pytest.skip('flag')\n"
)
# Under the patch the only case, `test_t[x] - y]`, fails; its summary line names `test_t[x]`, which is not collected.
NOT_COLLECTED = FLAGGED + (
    b"@pytest.mark.parametrize('v', ['x] - y'], ids=['x] - y'])\n"
    b"def test_t(v: str) -> None:\n"
    b"    assert not (ROOT / 'skipflag').exists()\n"
)
# Under the patch the named case is skipped and another case prints a FAILED line of the named case.
PRINTS_THE_NAMED_ID = FLAGGED + (
    b"def test_named() -> None:\n"
    b"    if (ROOT / 'skipflag').exists():\n"
    b"        pytest.skip('flag')\n\n\n"
    b"def test_other() -> None:\n"
    b"    if (ROOT / 'skipflag').exists():\n"
    b"        print('FAILED tests/test_feature.py::test_named')\n"
    b"        assert False\n"
)


def named_mutation(tmp_path: Path, test: str, body: bytes, patch: bytes) -> tuple[Project, Result]:
    project = make_project(
        tmp_path,
        schema=2,
        test_body=body,
        mutations=[mutation("M1", test, "The patch adds the file skipflag.")],
    )
    candidate = candidate_of(project)
    write_patch(project, "M1", patch)
    return project, mutate(project, candidate)


def test_a_failing_case_whose_summary_line_also_names_the_named_case_does_not_make_it_red(tmp_path: Path) -> None:
    project, result = named_mutation(tmp_path, "test_t[x]", SHARED_IDS, ADD_SKIPFLAG)
    lines = mutation_lines(project, result, 1)
    assert lines[-2] == "MUTATION NOT_RED NONE tests/test_feature.py::test_t[x]"
    # The same when the named case is not collected at all: a case that is not collected has no outcome.
    second = tmp_path / "not-collected"
    second.mkdir()
    project, result = named_mutation(second, "test_t[x]", NOT_COLLECTED, ADD_SKIPFLAG)
    lines = mutation_lines(project, result, 1)
    assert lines[-2] == "MUTATION NOT_RED NONE tests/test_feature.py::test_t[x]"


def test_a_summary_line_that_is_the_whole_id_of_the_named_case_and_names_another_does_not_make_it_red(
    tmp_path: Path,
) -> None:
    project, result = named_mutation(tmp_path, "test_t[x] - Failed: y]", MESSAGE_IS_AN_ID, ADD_SKIPFLAG)
    lines = mutation_lines(project, result, 1)
    assert lines[-2] == "MUTATION NOT_RED NONE tests/test_feature.py::test_t[x] - Failed: y]"


def test_an_outcome_line_that_a_test_prints_does_not_make_the_named_case_red(tmp_path: Path) -> None:
    project, result = named_mutation(tmp_path, "test_named", PRINTS_THE_NAMED_ID, ADD_SKIPFLAG)
    lines = mutation_lines(project, result, 1)
    assert lines[-2] == "MUTATION NOT_RED NONE tests/test_feature.py::test_named"


def test_the_patch_is_applied_to_the_candidate_and_not_to_head(tmp_path: Path) -> None:
    project = make_project(
        tmp_path, schema=2, mutations=[mutation("M1", "test_feature_exists", "The patch removes feature.txt.")]
    )
    candidate = candidate_of(project)
    (project.repo / "feature.txt").unlink()
    later = commit_all(project.repo, "after the candidate: feature.txt is removed, so the patch does not apply here")
    write_patch(project, "M1", DELETE_FEATURE)
    lines = mutation_lines(project, mutate(project, candidate), 0)
    assert lines[-2] == f"MUTATION RED {FEATURE_CASE}"
    assert git(project.repo, "rev-parse", "HEAD") == later


UMLAUT_TEST = "tests/test_\u00fc.py"
DELETE_TEST = (
    b"diff --git a/tests/test_feature.py b/tests/test_feature.py\n"
    b"deleted file mode 100644\n"
    b"--- a/tests/test_feature.py\n"
    b"+++ /dev/null\n"
    b"@@ -1,5 +0,0 @@\n" + b"".join(b"-" + line for line in FEATURE_TEST.splitlines(keepends=True))
)
MODE_OF_TEST = b"diff --git a/tests/test_feature.py b/tests/test_feature.py\nold mode 100644\nnew mode 100755\n"
# Written by `git diff --binary` for FEATURE_TEST replaced by nine bytes that are not text.
BINARY_TEST = (
    b'diff --git a/tests/test_feature.py b/tests/test_feature.py\n'
    b'index 2ab6a8c6f11ed4341a9b40573d667306a5896ab2..57ac8dfea0a9e139b853b7046845ac161d6d2bd5 100644\n'
    b'GIT binary patch\n'
    b'literal 9\n'
    b'QcmZQzOv=nlEUIJx01GDqhX4Qo\n'
    b'\n'
    b'literal 136\n'
    b'zcmXwxu?hk)5C!{u#d1|r7_qhR6U1I*$>9qIa+k2X%6+~Oyy>Qx$<h|;$zHY0RF>Yv\n'
    b'z=r+_j_e3Ux8fPSX3m98bQy=JXp=(=lb~H$;7?J-~o;jBa<`4zi>IXi=o&>Au{q&$C\n'
    b'OP5)W6&886drTYSYFfGmi\n'
    b'\n'
)
RENAME_FROM_TO = (
    b"diff --git a/tests/test_feature.py b/tests/test_moved.py\n"
    b"similarity index 100%\n"
    b"rename from tests/test_feature.py\n"
    b"rename to tests/test_moved.py\n"
)
# A rename that git apply reads from the two names of the `diff --git` line, with no rename header at all.
RENAME_BY_NAMES = (
    b"diff --git a/tests/test_feature.py b/tests/test_moved.py\n"
    b"--- a/tests/test_feature.py\n"
    b"+++ b/tests/test_moved.py\n"
    b"@@ -1,3 +1,3 @@\n"
    b" from pathlib import Path\n"
    b"-\n"
    b"+# moved\n"
    b" \n"
)
RENAME_OLD_NEW = (
    b"diff --git a/tests/test_feature.py b/tests/test_moved.py\n"
    b"similarity index 100%\n"
    b"rename old tests/test_feature.py\n"
    b"rename new tests/test_moved.py\n"
)
QUOTED_TEST = (
    b'diff --git "a/tests/test_\\303\\274.py" "b/tests/test_\\303\\274.py"\n'
    b'--- "a/tests/test_\\303\\274.py"\n'
    b'+++ "b/tests/test_\\303\\274.py"\n'
    b"@@ -1,2 +1,2 @@\n"
    b" def test_u() -> None:\n"
    b"-    pass\n"
    b"+    assert False\n"
)
HELPER = (
    b"diff --git a/tests/feature_support.py b/tests/feature_support.py\n"
    b"--- a/tests/feature_support.py\n"
    b"+++ b/tests/feature_support.py\n"
    b"@@ -1 +1 @@\n"
    b"-VALUE = 1\n"
    b"+VALUE = 2\n"
)


@pytest.mark.parametrize(
    ("patch", "extra", "path"),
    [
        (DELETE_TEST, None, "tests/test_feature.py"),
        (MODE_OF_TEST, None, "tests/test_feature.py"),
        (BINARY_TEST, None, "tests/test_feature.py"),
        (RENAME_FROM_TO, None, "tests/test_feature.py"),
        (RENAME_OLD_NEW, None, "tests/test_feature.py"),
        (RENAME_BY_NAMES, None, "tests/test_feature.py"),
        (QUOTED_TEST, {UMLAUT_TEST: b"def test_u() -> None:\n    pass\n"}, UMLAUT_TEST),
        (CHANGE_CONFIG + CHANGE_TEST, None, "tests/test_feature.py"),
        (HELPER, {"tests/feature_support.py": b"VALUE = 1\n"}, "tests/feature_support.py"),
    ],
    ids=[
        "deletion",
        "mode",
        "binary",
        "rename-from-to",
        "rename-old-new",
        "rename-by-names",
        "quoted-path",
        "test-path-second",
        "helper",
    ],
)
def test_every_form_of_patch_that_changes_a_file_of_the_tests_is_refused(
    tmp_path: Path, patch: bytes, extra: dict[str, bytes] | None, path: str
) -> None:
    project = make_project(
        tmp_path,
        schema=2,
        extra_tests=extra,
        mutations=[mutation("M1", "test_feature_exists", "The patch changes a file of the tests.")],
    )
    candidate = candidate_of(project)
    write_patch(project, "M1", patch)
    lines = mutation_lines(project, mutate(project, candidate), 1)
    assert lines[-2] == f"MUTATION CHANGES_TEST {path}"
    assert f"CHANGES {path}" in lines
    assert not any(line.startswith(("PASSED ", "FAILED ")) for line in lines)
    assert list(project.scratch.iterdir()) == []
