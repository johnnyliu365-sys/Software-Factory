"""Ticket 83 revision13 acceptance: walk-record, the writer of the record of a walk (reference sections 8.4 and 8.5).

The review seat records each screen step it walked, with what it saw, the seconds and its picture; the control
plane records each of the owner's steps from the owner's words. A record is appended to and never rewritten, and
the picture is kept in the evidence folder under its sha256.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from spec_bundle_support import items, obj
from spec_bundle_walk_support import (
    OWNER_ANSWER,
    PICTURE,
    PICTURE_NAME,
    REVIEW_SEAT,
    SAW,
    assert_walk_pass,
    assert_walk_refused,
    command_step,
    owner_options,
    recorded,
    review_options,
    screen_step,
    walked,
)


def _picture(tmp_path: Path) -> Path:
    path = tmp_path / "shot.PNG"
    path.write_bytes(PICTURE)
    return path


def test_the_review_seat_records_its_step_with_its_picture_named_by_sha256(tmp_path: Path) -> None:
    walk = walked(tmp_path, [screen_step(1)])
    result = walk.record_step(1, *review_options(_picture(tmp_path)))
    assert result.code == 0, result.stdout + result.stderr
    assert result.lines[-1].startswith("WALK_RECORDED W1 "), result.stdout
    assert (walk.evidence / PICTURE_NAME).read_bytes() == PICTURE
    assert recorded(walk.record) == {
        "schema_version": 1,
        "manifest_sha256": walk.manifest_sha256(),
        "candidate": walk.candidate,
        "steps": [
            {
                "step": "W1",
                "walker": "review",
                "seat": REVIEW_SEAT,
                "saw": SAW,
                "seen": True,
                "seconds": 3.5,
                "picture": PICTURE_NAME,
            }
        ],
    }


def test_the_owner_step_is_recorded_from_the_owner_words_and_the_walk_waits_for_it(tmp_path: Path) -> None:
    walk = walked(tmp_path, [screen_step(1), screen_step(2, "owner")])
    assert walk.record_step(1, *review_options(_picture(tmp_path))).code == 0
    assert_walk_refused(walk.walk(), "WALK_STEP_MISSING W2: ")
    result = walk.record_step(2, *owner_options(), seconds="5")
    assert result.code == 0, result.stdout + result.stderr
    entry = obj(items(recorded(walk.record)["steps"])[1])
    assert entry == {"step": "W2", "walker": "owner", "owner_answer": OWNER_ANSWER, "seen": True, "seconds": 5, "picture": None}
    assert_walk_pass(walk.walk(), 2)


def test_a_recorded_step_is_never_rewritten(tmp_path: Path) -> None:
    walk = walked(tmp_path, [screen_step(1)])
    picture = _picture(tmp_path)
    assert walk.record_step(1, *review_options(picture)).code == 0
    before = walk.record.read_bytes()
    result = walk.record_step(1, *review_options(picture), seen="no")
    assert result.code == 1, result.stdout + result.stderr
    assert result.lines == [
        "WALK_STEP_RECORDED W1: the record already holds the step; to fix: a record is never rewritten, so walk a new candidate"
    ]
    assert walk.record.read_bytes() == before


@pytest.mark.parametrize("step", [1, 3], ids=["a-command-step", "no-such-step"])
def test_a_step_that_is_not_a_screen_step_of_the_bundle_is_refused(tmp_path: Path, step: int) -> None:
    walk = walked(tmp_path, [command_step(1), screen_step(2)])
    result = walk.record_step(step, *review_options(_picture(tmp_path)))
    assert result.code == 1, result.stdout + result.stderr
    assert result.lines == [
        f"WALK_STEP_UNKNOWN W{step}: it is not a screen step of the bundle; to fix: give the id of a screen step"
    ]
    assert not walk.record.exists()


@pytest.mark.parametrize("walker", ["review", "owner"])
def test_the_walk_given_must_be_of_the_walker_that_the_step_names(tmp_path: Path, walker: str) -> None:
    walk = walked(tmp_path, [screen_step(1, "owner" if walker == "review" else "review")])
    options = review_options(_picture(tmp_path)) if walker == "review" else owner_options()
    result = walk.record_step(1, *options)
    assert result.code == 1, result.stdout + result.stderr
    assert len(result.lines) == 1 and result.lines[0].startswith("WALK_WALKER W1: the walk given is "), result.stdout
    assert not walk.record.exists()


def test_a_record_of_another_candidate_is_not_added_to(tmp_path: Path) -> None:
    walk = walked(tmp_path, [screen_step(1), screen_step(2)])
    walk.record_with(candidate=walk.project.base)
    before = walk.record.read_bytes()
    result = walk.record_step(2, *review_options(_picture(tmp_path)))
    assert result.code == 1, result.stdout + result.stderr
    assert result.lines[0].startswith("WALK_RECORD_OTHER record: it names the manifest "), result.stdout
    assert walk.record.read_bytes() == before


@pytest.mark.parametrize(
    "options",
    [
        ["--seat", REVIEW_SEAT, "--saw", SAW],
        ["--seat", REVIEW_SEAT, "--saw", "看到 | 了", "--picture", "{picture}"],
        ["--seat", "a seat", "--saw", SAW, "--picture", "{picture}"],
        ["--saw", SAW, "--picture", "{picture}"],
        [*owner_options(), "--seat", REVIEW_SEAT, "--saw", SAW, "--picture", "{picture}"],
    ],
    ids=["no-picture", "saw-with-a-bar", "seat-with-a-space", "no-seat", "both-walkers"],
)
def test_a_review_walk_needs_its_seat_its_sentence_and_its_picture(tmp_path: Path, options: list[str]) -> None:
    walk = walked(tmp_path, [screen_step(1)])
    picture = str(_picture(tmp_path))
    result = walk.record_step(1, *(picture if option == "{picture}" else option for option in options))
    assert result.code == 3, result.stdout + result.stderr
    assert result.stdout == "", result.stdout
    assert not walk.record.exists()


def test_the_entries_stand_in_step_order(tmp_path: Path) -> None:
    walk = walked(tmp_path, [screen_step(1), screen_step(2)])
    picture = _picture(tmp_path)
    assert walk.record_step(2, *review_options(picture)).code == 0
    assert walk.record_step(1, *review_options(picture)).code == 0
    assert [obj(entry)["step"] for entry in items(recorded(walk.record)["steps"])] == ["W1", "W2"]
    assert_walk_pass(walk.walk(), 2)
