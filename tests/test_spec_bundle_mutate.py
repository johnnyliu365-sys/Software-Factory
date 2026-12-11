"""Ticket 83 revision04 acceptance: the step `mutate` applies each mutation's patch in a disposable clone
of the candidate and requires its named test red (reference section 5.9).

The bundle names each mutation; the patch `<out>/<id>.patch` is written after the candidate's commit,
as the implementing seat writes it. The runner is called only as a command line.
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
