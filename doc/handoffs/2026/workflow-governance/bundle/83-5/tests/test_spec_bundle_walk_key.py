"""Ticket 83 revision13 acceptance: the key walk of a manifest and the lint's lines for it (reference section 8.1 and 8.3).

A bundle names the steps a user can see, or says in documents_only why its revision has none. The lint checks the
form before the dispatch, so the steps are fixed by the confirmation that names the manifest's digest.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from spec_bundle_cases_support import assert_one, assert_only, assert_pass, published_lint
from spec_bundle_walk_support import OWNER_BECAUSE, command_step, lint_bundle, new_lint, screen_step


def test_a_bundle_with_steps_of_both_kinds_passes(tmp_path: Path) -> None:
    bundle = lint_bundle(tmp_path / "bundle", {"steps": [command_step(1), screen_step(2), screen_step(3, "owner")]})
    assert_pass(new_lint(bundle))


def test_a_bundle_of_documents_only_passes(tmp_path: Path) -> None:
    bundle = lint_bundle(tmp_path / "bundle", {"documents_only": "這次只改說明文件，沒有使用者看得到的結果。"})
    assert_pass(new_lint(bundle))


def test_a_bundle_without_the_key_gets_the_lines_of_the_published_lint(tmp_path: Path) -> None:
    bundle = lint_bundle(tmp_path / "bundle", None)
    new = new_lint(bundle)
    assert (new.code, new.stdout) == (published_lint(bundle).code, published_lint(bundle).stdout), new.stdout
    assert_pass(new)


@pytest.mark.parametrize("schema", [1, 2], ids=["schema-1", "schema-2"])
def test_the_key_is_unknown_in_an_older_schema(tmp_path: Path, schema: int) -> None:
    bundle = lint_bundle(tmp_path / "bundle", {"steps": [command_step(1)]}, schema=schema)
    assert assert_one(new_lint(bundle), "UNKNOWN_KEY", "manifest") == 'the key "walk" is not defined'


@pytest.mark.parametrize(
    ("walk", "line"),
    [
        (
            {},
            "WALK_CHOICE walk: the key gives neither steps nor documents_only; to fix: name the steps that show the"
            " result a user sees, or say in documents_only why this revision has none",
        ),
        (
            {"steps": [command_step(1)], "documents_only": "這次只改文件。"},
            "WALK_CHOICE walk: the key gives both steps and documents_only; to fix: keep the one that is true",
        ),
    ],
    ids=["neither", "both"],
)
def test_the_key_says_either_its_steps_or_documents_only(tmp_path: Path, walk: dict[str, object], line: str) -> None:
    assert_only(new_lint(lint_bundle(tmp_path / "bundle", walk)), line)


@pytest.mark.parametrize("count", [0, 21], ids=["none", "twenty-one"])
def test_a_walk_names_one_to_twenty_steps(tmp_path: Path, count: int) -> None:
    walk = {"steps": [command_step(number) for number in range(1, count + 1)]}
    assert_only(
        new_lint(lint_bundle(tmp_path / "bundle", walk)),
        f"WALK_STEP_COUNT walk.steps: {count} steps, not 1 to 20; to fix: name at least 1 step and at most 20",
    )


def test_the_steps_are_numbered_in_their_order(tmp_path: Path) -> None:
    second = command_step(2)
    first = command_step(1)
    assert_only(
        new_lint(lint_bundle(tmp_path / "bundle", {"steps": [second, first]})),
        'WALK_STEP_ID walk.steps[0].id: "W2" is not W1; to fix: number the steps W1, W2 and so on, in their order',
        'WALK_STEP_ID walk.steps[1].id: "W1" is not W2; to fix: number the steps W1, W2 and so on, in their order',
    )


def test_an_owner_step_says_why_the_review_seat_cannot_walk_it(tmp_path: Path) -> None:
    step = screen_step(1, "owner")
    del step["owner_because"]
    assert_only(
        new_lint(lint_bundle(tmp_path / "bundle", {"steps": [step]})),
        "WALK_OWNER_REASON walk.steps[0]: the step is the owner's and gives no owner_because; to fix: say in"
        " owner_because why the review seat cannot walk it",
    )


def test_a_step_of_the_review_seat_gives_no_owner_reason(tmp_path: Path) -> None:
    step = screen_step(1)
    step["owner_because"] = OWNER_BECAUSE
    assert_only(
        new_lint(lint_bundle(tmp_path / "bundle", {"steps": [step]})),
        "WALK_OWNER_REASON walk.steps[0].owner_because: the step is the review seat's; to fix: remove owner_because,"
        " or make the step the owner's",
    )


def _set(step: dict[str, object], key: str, value: object) -> dict[str, object]:
    changed = dict(step)
    changed[key] = value
    return changed


@pytest.mark.parametrize(
    ("step", "where"),
    [
        (_set(command_step(1), "kind", "page"), "walk.steps[0].kind"),
        (_set(command_step(1), "seconds", 0), "walk.steps[0].seconds"),
        (_set(command_step(1), "seconds", 3601), "walk.steps[0].seconds"),
        (_set(command_step(1), "exit", 256), "walk.steps[0].exit"),
        (_set(command_step(1), "lines", []), "walk.steps[0].lines"),
        (_set(command_step(1), "lines", [""]), "walk.steps[0].lines[0]"),
        (_set(command_step(1), "lines", ["a\tb"]), "walk.steps[0].lines[0]"),
        (_set(command_step(1), "argv", ["{python}", "{base}"]), "walk.steps[0].argv"),
        (_set(screen_step(1), "walker", "seat"), "walk.steps[0].walker"),
        (_set(screen_step(1), "see", "看到 | 這一筆"), "walk.steps[0].see"),
        (_set(screen_step(1), "where", " "), "walk.steps[0].where"),
        (_set(screen_step(1, "owner"), "owner_because", "x" * 201), "walk.steps[0].owner_because"),
    ],
    ids=[
        "kind",
        "seconds-zero",
        "seconds-over-an-hour",
        "exit",
        "no-line",
        "empty-line",
        "line-with-a-tab",
        "placeholder",
        "walker",
        "see-with-a-bar",
        "where-blank",
        "reason-too-long",
    ],
)
def test_a_step_value_that_breaks_its_rule_is_refused(tmp_path: Path, step: dict[str, object], where: str) -> None:
    assert_one(new_lint(lint_bundle(tmp_path / "bundle", {"steps": [step]})), "BAD_VALUE", where)


def test_a_documents_only_reason_is_a_plain_sentence(tmp_path: Path) -> None:
    bundle = lint_bundle(tmp_path / "bundle", {"documents_only": "只改 `README`"})
    assert_one(new_lint(bundle), "BAD_VALUE", "walk.documents_only")


@pytest.mark.parametrize(
    ("walk", "where"),
    [
        ([command_step(1)], "walk"),
        ({"steps": command_step(1)}, "walk.steps"),
        ({"steps": [_set(command_step(1), "seconds", True)]}, "walk.steps[0].seconds"),
        ({"steps": [_set(command_step(1), "seconds", "5")]}, "walk.steps[0].seconds"),
        ({"steps": [_set(command_step(1), "lines", "ready")]}, "walk.steps[0].lines"),
        ({"steps": ["W1"]}, "walk.steps[0]"),
    ],
    ids=["walk-a-list", "steps-an-object", "seconds-a-boolean", "seconds-a-string", "lines-a-string", "step-a-string"],
)
def test_a_value_of_the_wrong_type_is_refused(tmp_path: Path, walk: object, where: str) -> None:
    assert_one(new_lint(lint_bundle(tmp_path / "bundle", walk)), "WRONG_TYPE", where)


def test_a_shell_string_is_refused_in_a_command_step(tmp_path: Path) -> None:
    bundle = lint_bundle(tmp_path / "bundle", {"steps": [_set(command_step(1), "argv", ["bash", "-c", "echo ready"])]})
    assert_one(new_lint(bundle), "SHELL_STRING", "walk.steps[0].argv")


@pytest.mark.parametrize(
    ("step", "code", "detail"),
    [
        (_set(screen_step(1), "lines", ["ready"]), "UNKNOWN_KEY", 'the key "lines" is not defined'),
        ({key: value for key, value in command_step(1).items() if key != "lines"}, "MISSING_KEY", 'the key "lines" is required'),
        ({key: value for key, value in screen_step(1).items() if key != "walker"}, "MISSING_KEY", 'the key "walker" is required'),
        ({key: value for key, value in command_step(1).items() if key != "seconds"}, "MISSING_KEY", 'the key "seconds" is required'),
    ],
    ids=["a-command-key-in-a-screen-step", "no-lines", "no-walker", "no-seconds"],
)
def test_each_kind_has_exactly_its_keys(tmp_path: Path, step: dict[str, object], code: str, detail: str) -> None:
    assert assert_one(new_lint(lint_bundle(tmp_path / "bundle", {"steps": [step]})), code, "walk.steps[0]") == detail


def test_the_lines_of_the_key_stand_before_the_lines_of_the_files(tmp_path: Path) -> None:
    bundle = lint_bundle(tmp_path / "bundle", {"steps": [_set(command_step(1), "seconds", 0)]})
    (bundle / "stray.txt").write_bytes(b"stray\n")
    result = new_lint(bundle)
    assert result.code == 1, result.stdout
    assert result.lines[0].startswith("BAD_VALUE walk.steps[0].seconds: "), result.stdout
    assert result.lines[1:] == ["FILE_UNLISTED stray.txt: no entry of the manifest lists this file", "LINT FAIL (2)"], result.stdout
