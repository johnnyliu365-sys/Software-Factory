"""Ticket 83 revision13 acceptance: the runner's walk, the gate after the review (reference section 8.6).

walk runs every command step itself on the candidate and measures it, and judges the record of the screen steps:
the review seat's walks with their pictures, and the owner's walks recorded from the owner's words. A candidate
whose walk is missing a step, names another candidate, shows something else or is too slow is refused.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from spec_bundle_cases_support import rewrite
from spec_bundle_support import BRANCH, commit_all, git, read_manifest, write_manifest
from spec_bundle_walk_support import (
    PICTURE_NAME,
    REVIEW_SEAT,
    assert_walk_pass,
    assert_walk_refused,
    command_step,
    owner_entry,
    review_entry,
    screen_step,
    walk_lines,
    walked,
)


def test_a_command_step_that_prints_its_lines_in_time_passes(tmp_path: Path) -> None:
    walk = walked(tmp_path, [command_step(1)])
    lines = assert_walk_pass(walk.walk(), 1)
    assert lines[0].startswith("WALK_OK W1: command, "), lines
    assert lines[0].endswith(" of at most 60 seconds, capture WALK-W1.txt"), lines
    assert (walk.project.out / "WALK-W1.txt").read_bytes().decode("utf-8").split("\n")[:2] == ["ready", "exit=0"]


def test_a_command_step_is_walked_on_the_candidate_and_not_on_the_work_tree(tmp_path: Path) -> None:
    walk = walked(tmp_path, [command_step(1)])
    (walk.project.repo / "feature.txt").write_bytes(b"not ready\n")
    assert_walk_pass(walk.walk(), 1)
    assert (walk.project.repo / "feature.txt").read_bytes() == b"not ready\n"


def test_a_command_step_that_ends_with_another_exit_is_not_seen(tmp_path: Path) -> None:
    walk = walked(tmp_path, [command_step(1, "import sys; print('ready'); sys.exit(4)")])
    [line] = assert_walk_refused(walk.walk(), "WALK_NOT_SEEN W1: ")
    assert line == (
        "WALK_NOT_SEEN W1: the exit is 4, not 0; to fix: make the command end as the step says, in a new candidate"
    )


def test_a_command_step_whose_line_is_not_printed_is_not_seen(tmp_path: Path) -> None:
    walk = walked(tmp_path, [command_step(1, lines=("ready", "done"))])
    [line] = assert_walk_refused(walk.walk(), "WALK_NOT_SEEN W1: ")
    assert line == (
        'WALK_NOT_SEEN W1: the line "done" was not printed after the lines before it; to fix: make the command print'
        " what the step says, in a new candidate"
    )


def test_the_lines_must_be_printed_in_their_order(tmp_path: Path) -> None:
    code = "print('second'); print('first')"
    walk = walked(tmp_path, [command_step(1, code, ("first", "second")), command_step(2, code, ("second", "first"))])
    lines = walk_lines(walk.walk())
    assert lines[0].startswith('WALK_NOT_SEEN W1: the line "second" was not printed'), lines
    assert lines[1].startswith("WALK_OK W2: "), lines
    assert lines[2] == "WALK FAIL (1)", lines


def test_a_command_step_over_its_limit_is_ended_and_refused(tmp_path: Path) -> None:
    walk = walked(tmp_path, [command_step(1, "import time; time.sleep(30); print('ready')", seconds=2)])
    [line] = assert_walk_refused(walk.walk(), "WALK_TOO_SLOW W1: ")
    assert line == (
        "WALK_TOO_SLOW W1: not done after 2 seconds, so it was ended; to fix: make the step faster in a new candidate,"
        " or write a new bundle whose limit the owner confirms"
    )


def test_a_screen_step_walked_by_the_review_seat_and_seen_in_time_passes(tmp_path: Path) -> None:
    walk = walked(tmp_path, [command_step(1), screen_step(2)])
    walk.picture()
    walk.record_with(review_entry(2))
    lines = assert_walk_pass(walk.walk(), 2)
    assert lines[1] == (
        f"WALK_OK W2: screen, walked by the review seat {REVIEW_SEAT}, 3.5 of at most 30 seconds, picture {PICTURE_NAME}"
    )


def test_an_owner_step_recorded_from_the_owner_words_passes(tmp_path: Path) -> None:
    walk = walked(tmp_path, [screen_step(1, "owner")])
    walk.record_with(owner_entry(1))
    lines = assert_walk_pass(walk.walk(), 1)
    assert lines[0] == "WALK_OK W1: screen, walked by the owner, 5.0 of at most 30 seconds"


def test_a_screen_step_without_a_record_is_refused(tmp_path: Path) -> None:
    walk = walked(tmp_path, [command_step(1), screen_step(2)])
    result = walk.walk()
    [line] = assert_walk_refused(result, "WALK_RECORD_MISSING record: ")
    assert line.endswith(" is not a file; to fix: walk the screen steps and record each with walk-record"), line
    assert walk_lines(result)[1].startswith("WALK_OK W1: "), walk_lines(result)


@pytest.mark.parametrize(
    ("walker", "fix"),
    [
        ("review", "the review seat walks it and records it with walk-record"),
        ("owner", "the owner walks it, and the control plane records the owner's words with walk-record"),
    ],
    ids=["review", "owner"],
)
def test_a_record_that_lacks_a_step_is_refused_and_says_who_walks_it(tmp_path: Path, walker: str, fix: str) -> None:
    walk = walked(tmp_path, [screen_step(1), screen_step(2, walker)])
    walk.picture()
    walk.record_with(review_entry(1))
    [line] = assert_walk_refused(walk.walk(), "WALK_STEP_MISSING W2: ")
    assert line == f"WALK_STEP_MISSING W2: the record has no entry for the step; to fix: {fix}"


@pytest.mark.parametrize("other", ["candidate", "manifest"])
def test_a_record_of_another_candidate_or_manifest_is_refused(tmp_path: Path, other: str) -> None:
    walk = walked(tmp_path, [screen_step(1)])
    walk.picture()
    if other == "candidate":
        walk.record_with(review_entry(1), candidate=walk.project.base)
    else:
        walk.record_with(review_entry(1), manifest="0" * 64)
    [line] = assert_walk_refused(walk.walk(), "WALK_RECORD_OTHER record: it names the manifest ")
    assert line.endswith(f"; to fix: walk the candidate {walk.candidate} of the manifest {walk.manifest_sha256()} and record that walk")


def test_a_candidate_changed_after_the_walk_is_walked_again(tmp_path: Path) -> None:
    walk = walked(tmp_path, [screen_step(1)])
    walk.picture()
    walk.record_with(review_entry(1))
    git(walk.project.repo, "checkout", "-q", BRANCH)
    (walk.project.repo / "feature.txt").write_bytes(b"ready again\n")
    later = commit_all(walk.project.repo, "correction")
    assert_walk_refused(walk.walk(later), "WALK_RECORD_OTHER record: ")


def test_a_bundle_changed_after_the_walk_is_walked_again(tmp_path: Path) -> None:
    walk = walked(tmp_path, [screen_step(1)])
    walk.picture()
    walk.record_with(review_entry(1))
    rewrite(walk.project.bundle, walk={"steps": [screen_step(1, seconds=20)]})
    assert_walk_refused(walk.walk(), "WALK_RECORD_OTHER record: ")


def test_a_screen_step_that_was_not_seen_is_refused(tmp_path: Path) -> None:
    walk = walked(tmp_path, [screen_step(1)])
    walk.picture()
    walk.record_with(review_entry(1, seen=False))
    assert_walk_refused(walk.walk(), "WALK_NOT_SEEN W1: the walker did not see what the step says must be seen")


@pytest.mark.parametrize("walker", ["review", "owner"])
def test_a_screen_step_over_its_limit_is_refused(tmp_path: Path, walker: str) -> None:
    walk = walked(tmp_path, [screen_step(1, walker)])
    walk.picture()
    walk.record_with(review_entry(1, seconds=30.5) if walker == "review" else owner_entry(1, seconds=31))
    [line] = assert_walk_refused(walk.walk(), "WALK_TOO_SLOW W1: ")
    assert line.startswith("WALK_TOO_SLOW W1: 3"), line
    assert " seconds, more than the most of 30; " in line, line


def test_a_step_at_its_limit_passes(tmp_path: Path) -> None:
    walk = walked(tmp_path, [screen_step(1, "owner")])
    walk.record_with(owner_entry(1, seconds=30))
    assert_walk_pass(walk.walk(), 1)


@pytest.mark.parametrize("picture", ["missing", "changed"])
def test_a_picture_that_is_not_in_the_evidence_folder_by_its_sha256_is_refused(tmp_path: Path, picture: str) -> None:
    walk = walked(tmp_path, [screen_step(1)])
    if picture == "changed":
        walk.picture(b"another picture\n")
    walk.record_with(review_entry(1))
    [line] = assert_walk_refused(walk.walk(), "WALK_PICTURE_MISSING W1: ")
    assert line.startswith(f"WALK_PICTURE_MISSING W1: {PICTURE_NAME} is not a file with that sha256 in the evidence folder;")


def test_an_owner_picture_is_checked_when_one_is_named(tmp_path: Path) -> None:
    walk = walked(tmp_path, [screen_step(1, "owner")])
    walk.record_with(owner_entry(1, picture=PICTURE_NAME))
    assert_walk_refused(walk.walk(), "WALK_PICTURE_MISSING W1: ")


def test_an_entry_of_the_other_walker_is_refused(tmp_path: Path) -> None:
    walk = walked(tmp_path, [screen_step(1, "owner")])
    walk.picture()
    walk.record_with(review_entry(1))
    [line] = assert_walk_refused(walk.walk(), "WALK_WALKER W1: ")
    assert line == (
        "WALK_WALKER W1: the entry is the review seat's and the step is the owner's; to fix: record the walk of the"
        " walker that the step names"
    )


def test_an_entry_for_a_step_that_is_not_a_screen_step_is_refused(tmp_path: Path) -> None:
    walk = walked(tmp_path, [command_step(1), screen_step(2)])
    walk.picture()
    walk.record_with(review_entry(1), review_entry(2))
    [line] = assert_walk_refused(walk.walk(), "WALK_STEP_UNKNOWN record.steps[0]: ")
    assert line == (
        "WALK_STEP_UNKNOWN record.steps[0]: W1 is not a screen step of the bundle; to fix: write the record again"
        " without it"
    )


def _broken(name: str, entry: dict[str, object]) -> dict[str, object]:
    document: dict[str, object] = {"schema_version": 1, "manifest_sha256": "", "candidate": "", "steps": [entry]}
    if name == "no-candidate":
        del document["candidate"]
    elif name == "schema-two":
        document["schema_version"] = 2
    elif name == "duplicate-step":
        document["steps"] = [entry, dict(entry)]
    elif name == "out-of-order":
        document["steps"] = [{**entry, "step": "W2"}, entry]
    return document


@pytest.mark.parametrize(
    ("name", "change", "reason"),
    [
        ("no-candidate", {}, "the keys are not exactly schema_version, manifest_sha256, candidate, steps"),
        ("schema-two", {}, "schema_version is not 1"),
        ("seen-a-string", {"seen": "yes"}, "steps[0].seen is not true or false"),
        ("seconds-negative", {"seconds": -1}, "steps[0].seconds is not a finite number of seconds >= 0"),
        ("picture-a-path", {"picture": "shots/one.png"}, "steps[0].picture is not <sha256>.<png|jpg|jpeg|gif|webp>"),
        ("no-picture", {"picture": None}, "steps[0].picture is not <sha256>.<png|jpg|jpeg|gif|webp>"),
        ("saw-two-lines", {"saw": "看到了\n第二行"}, "steps[0].saw is not a plain sentence of V13"),
        ("walker", {"walker": "seat"}, "steps[0].walker is neither review nor owner"),
        ("duplicate-step", {}, "steps[1].step W1 is given twice"),
        ("out-of-order", {}, "steps[1].step W1 does not stand after the step before it"),
    ],
    ids=[
        "no-candidate",
        "schema-two",
        "seen-a-string",
        "seconds-negative",
        "picture-a-path",
        "no-picture",
        "saw-two-lines",
        "walker",
        "duplicate-step",
        "out-of-order",
    ],
)
def test_a_record_that_breaks_its_form_is_refused(tmp_path: Path, name: str, change: dict[str, object], reason: str) -> None:
    walk = walked(tmp_path, [screen_step(1)])
    walk.picture()
    entry = review_entry(1)
    entry.update(change)
    document = _broken(name, entry)
    document["manifest_sha256"] = walk.manifest_sha256()
    if "candidate" in document:
        document["candidate"] = walk.candidate
    walk.record.parent.mkdir(parents=True, exist_ok=True)
    walk.record.write_bytes((json.dumps(document, ensure_ascii=False) + "\n").encode("utf-8"))
    [line] = assert_walk_refused(walk.walk(), "WALK_RECORD_INVALID record: ")
    assert line == f"WALK_RECORD_INVALID record: {reason}; to fix: write the record again with walk-record"


def test_the_lines_stand_in_step_order_and_each_refusal_says_what_to_do(tmp_path: Path) -> None:
    walk = walked(
        tmp_path,
        [command_step(1, lines=("done",)), screen_step(2), screen_step(3, "owner"), command_step(4), screen_step(5)],
    )
    walk.picture()
    walk.record_with(review_entry(2, seen=False), owner_entry(3), review_entry(6))
    lines = walk_lines(walk.walk())
    assert [line.split(":", 1)[0] for line in lines] == [
        "WALK_NOT_SEEN W1",
        "WALK_NOT_SEEN W2",
        "WALK_OK W3",
        "WALK_OK W4",
        "WALK_STEP_MISSING W5",
        "WALK_STEP_UNKNOWN record.steps[2]",
        "WALK FAIL (4)",
    ], lines


def test_a_bundle_that_names_no_walk_passes_and_says_so(tmp_path: Path) -> None:
    walk = walked(tmp_path, [command_step(1)])
    manifest = read_manifest(walk.project.bundle)
    del manifest["walk"]
    write_manifest(walk.project.bundle, manifest)
    result = walk.walk()
    assert result.code == 0, result.stdout + result.stderr
    assert walk_lines(result) == ["WALK NOT_NAMED"]


def test_a_bundle_of_documents_only_passes_and_says_so(tmp_path: Path) -> None:
    walk = walked(tmp_path, [command_step(1)])
    rewrite(walk.project.bundle, walk={"documents_only": "這次只改說明文件，沒有使用者看得到的結果。"})
    result = walk.walk()
    assert result.code == 0, result.stdout + result.stderr
    assert walk_lines(result) == ["WALK DOCUMENTS_ONLY"]


def test_the_walk_stops_when_the_lint_does_not_pass(tmp_path: Path) -> None:
    walk = walked(tmp_path, [command_step(1)])
    rewrite(walk.project.bundle, walk={"steps": [command_step(2)]})
    result = walk.walk()
    assert result.code == 1, result.stdout + result.stderr
    assert [line.split(" ", 1)[0] for line in result.lines] == ["LINT"], result.stdout
    assert not (walk.project.out / "WALK.txt").exists()


def test_a_candidate_that_is_not_a_commit_of_the_repository_is_a_fault(tmp_path: Path) -> None:
    walk = walked(tmp_path, [command_step(1)])
    result = walk.walk("2" * 40)
    assert result.code == 2, result.stdout + result.stderr
    assert result.stdout == "", result.stdout


def test_a_variable_that_points_git_at_another_repository_does_not_reach_a_step(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    step = command_step(1, lines=("candidate",))
    step["argv"] = ["git", "log", "-1", "--format=%s"]
    walk = walked(tmp_path, [step])
    other = tmp_path / "other"
    other.mkdir()
    git(other, "init", "-q")
    commit_all(other, "another repository")
    monkeypatch.setenv("GIT_DIR", str(other / ".git"))
    assert_walk_pass(walk.walk(), 1)


def test_the_walk_leaves_no_clone_in_the_scratch_folder(tmp_path: Path) -> None:
    walk = walked(tmp_path, [command_step(1)])
    assert_walk_pass(walk.walk(), 1)
    assert list(walk.project.scratch.iterdir()) == []

