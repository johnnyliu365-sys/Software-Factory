"""Ticket 83 revision11 acceptance: a bundle's answers to the project's list of cases, the key `cases` of the
manifest (reference sections 2, 3, 4 and 7.2).

Each test writes a git repository whose base commit holds a list, and a bundle at its place there whose
answers are changed in one way, and runs the new lint on it as a command line. A test of a line that stops the
comparison with the list writes a base whose list has a fourth open row that no answer names, so a comparison
made all the same would add lines.
"""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

import pytest

from spec_bundle_cases_support import (
    KEPT_CASE,
    NEW_CASE,
    REASON,
    answer,
    assert_one,
    assert_only,
    assert_pass,
    bundle_in,
    cases_key,
    closed_row,
    defect_lines,
    list_bytes,
    make_bundle,
    make_repo,
    new_lint,
    open_row,
    rewrite,
)
from spec_bundle_support import obj, read_manifest, write_manifest

LISTED = list_bytes(open_row(1), open_row(2, "每一種支援的裝置"), closed_row(3))
GROWN = list_bytes(open_row(1), open_row(2, "每一種支援的裝置"), closed_row(3), open_row(4, "同一個動作連做兩次"))

Change = Callable[[dict[str, object]], None]


def answered_bundle(tmp_path: Path, at_base: bytes = LISTED) -> Path:
    """A bundle that answers both open rows of LISTED, C1 with a new case and C2 with a reason; `at_base` is the list at its base."""
    repo, base = make_repo(tmp_path, at_base)
    bundle = bundle_in(repo)
    make_bundle(bundle, base, cases_key(LISTED, answer("C1", NEW_CASE), answer("C2", reason=REASON)))
    return bundle


def changed(tmp_path: Path, change: Change, at_base: bytes = LISTED) -> Path:
    bundle = answered_bundle(tmp_path, at_base)
    manifest = read_manifest(bundle)
    change(obj(manifest["cases"]))
    write_manifest(bundle, manifest)
    return bundle


def answers(cases: dict[str, object]) -> list[object]:
    value = cases["answers"]
    assert isinstance(value, list)
    return value


def test_a_row_covered_by_a_case_that_passes_at_the_base_passes(tmp_path: Path) -> None:
    def kept(cases: dict[str, object]) -> None:
        answers(cases)[0] = answer("C1", KEPT_CASE)

    assert_pass(new_lint(changed(tmp_path, kept)))


def test_a_row_covered_by_several_cases_passes(tmp_path: Path) -> None:
    def several(cases: dict[str, object]) -> None:
        answers(cases)[0] = answer("C1", NEW_CASE, KEPT_CASE)

    assert_pass(new_lint(changed(tmp_path, several)))


def test_the_answers_may_stand_in_any_order(tmp_path: Path) -> None:
    def reversed_order(cases: dict[str, object]) -> None:
        answers(cases).reverse()

    assert_pass(new_lint(changed(tmp_path, reversed_order)))


@pytest.mark.parametrize(
    ("row", "detail"),
    [
        ("C9", '"C9" is not a row of the list at the base; to fix: remove this answer'),
        ("C3", '"C3" is a closed row of the list at the base; to fix: remove this answer'),
    ],
    ids=["not-in-the-list", "closed"],
)
def test_an_answer_to_a_row_that_is_not_an_open_row_of_the_list_is_refused(tmp_path: Path, row: str, detail: str) -> None:
    def extra(cases: dict[str, object]) -> None:
        answers(cases).append(answer(row, NEW_CASE))

    found = assert_one(new_lint(changed(tmp_path, extra)), "CASES_ROW_UNKNOWN", "cases.answers[2].row")
    assert found == detail, found


def test_a_covering_case_that_is_not_a_case_of_the_bundle_is_refused(tmp_path: Path) -> None:
    def unknown(cases: dict[str, object]) -> None:
        answers(cases)[0] = answer("C1", "tests/test_feature.py::test_nothing_like_it")

    found = assert_one(new_lint(changed(tmp_path, unknown, GROWN)), "CASES_CASE_UNKNOWN", "cases.answers[0].covered_by[0]")
    assert found == (
        '"tests/test_feature.py::test_nothing_like_it" is neither the case of an entry of sentences nor an entry'
        " of pass_at_base; to fix: name a case of this bundle that tests the row"
    ), found


def _neither(cases: dict[str, object]) -> None:
    answers(cases)[0] = {"row": "C1"}


def _empty_covering(cases: dict[str, object]) -> None:
    answers(cases)[0] = answer("C1")


def _blank_reason(cases: dict[str, object]) -> None:
    answers(cases)[1] = answer("C2", reason="   ")


@pytest.mark.parametrize(
    ("change", "where", "detail"),
    [
        (_neither, "cases.answers[0]", 'the answer to "C1" gives neither covered_by nor does_not_apply; to fix: give one of them'),
        (_empty_covering, "cases.answers[0].covered_by", "the list is empty; to fix: name at least one case that tests the row"),
        (_blank_reason, "cases.answers[1].does_not_apply", "the reason is blank; to fix: say why the row does not apply to this revision"),
    ],
    ids=["neither", "empty-covering-list", "blank-reason"],
)
def test_an_answer_without_a_covering_case_or_a_reason_is_refused(
    tmp_path: Path, change: Change, where: str, detail: str
) -> None:
    found = assert_one(new_lint(changed(tmp_path, change, GROWN)), "CASES_REASON_MISSING", where)
    assert found == detail, found


def _unknown_key(cases: dict[str, object]) -> None:
    cases["list"] = "modules/tickets/CASES.md"


def _missing_digest(cases: dict[str, object]) -> None:
    del cases["list_sha256"]


def _bad_digest(cases: dict[str, object]) -> None:
    cases["list_sha256"] = "ABC"


def _answers_not_a_list(cases: dict[str, object]) -> None:
    cases["answers"] = {"row": "C1"}


def _bad_row(cases: dict[str, object]) -> None:
    obj(answers(cases)[0])["row"] = "c1"


def _row_twice(cases: dict[str, object]) -> None:
    answers(cases)[1] = answer("C1", reason=REASON)


def _both(cases: dict[str, object]) -> None:
    obj(answers(cases)[0])["does_not_apply"] = REASON


def _unknown_key_in_answer(cases: dict[str, object]) -> None:
    obj(answers(cases)[0])["note"] = "見 S1"


def _covering_not_a_list(cases: dict[str, object]) -> None:
    obj(answers(cases)[0])["covered_by"] = NEW_CASE


def _case_of_another_form(cases: dict[str, object]) -> None:
    answers(cases)[0] = answer("C1", "test_feature_exists")


def _case_twice(cases: dict[str, object]) -> None:
    answers(cases)[0] = answer("C1", NEW_CASE, NEW_CASE)


def _reason_not_plain(cases: dict[str, object]) -> None:
    answers(cases)[1] = answer("C2", reason="這張票沒有 <畫面>。")


FORM: list[tuple[str, Change, str, str]] = [
    ("unknown-key", _unknown_key, "UNKNOWN_KEY", "cases"),
    ("missing-digest", _missing_digest, "MISSING_KEY", "cases"),
    ("digest-of-another-form", _bad_digest, "BAD_VALUE", "cases.list_sha256"),
    ("answers-not-a-list", _answers_not_a_list, "WRONG_TYPE", "cases.answers"),
    ("row-of-another-form", _bad_row, "BAD_VALUE", "cases.answers[0].row"),
    ("row-answered-twice", _row_twice, "BAD_VALUE", "cases.answers[1].row"),
    ("both-answers", _both, "BAD_VALUE", "cases.answers[0]"),
    ("unknown-key-in-an-answer", _unknown_key_in_answer, "UNKNOWN_KEY", "cases.answers[0]"),
    ("covering-not-a-list", _covering_not_a_list, "WRONG_TYPE", "cases.answers[0].covered_by"),
    ("case-of-another-form", _case_of_another_form, "BAD_VALUE", "cases.answers[0].covered_by[0]"),
    ("case-named-twice", _case_twice, "BAD_VALUE", "cases.answers[0].covered_by[1]"),
    ("reason-not-a-plain-sentence", _reason_not_plain, "BAD_VALUE", "cases.answers[1].does_not_apply"),
]


@pytest.mark.parametrize(
    ("change", "code", "where"),
    [(change, code, where) for _, change, code, where in FORM],
    ids=[name for name, _, _, _ in FORM],
)
def test_answers_of_the_wrong_form_give_one_line_and_are_not_compared_with_the_list(
    tmp_path: Path, change: Change, code: str, where: str
) -> None:
    assert_one(new_lint(changed(tmp_path, change, GROWN)), code, where)


def test_the_lines_of_the_form_of_the_key_stand_before_the_lines_of_the_files(tmp_path: Path) -> None:
    bundle = changed(tmp_path, _blank_reason, GROWN)
    (bundle / "notes.txt").write_bytes(b"not listed\n")
    assert_only(
        new_lint(bundle),
        "CASES_REASON_MISSING cases.answers[1].does_not_apply: the reason is blank; to fix: say why the row does not"
        " apply to this revision",
        "FILE_UNLISTED notes.txt: no entry of the manifest lists this file",
    )


def test_the_key_is_not_an_object(tmp_path: Path) -> None:
    bundle = answered_bundle(tmp_path, GROWN)
    rewrite(bundle, cases=["C1"])
    assert_one(new_lint(bundle), "WRONG_TYPE", "cases")


def test_the_key_is_refused_in_schema_two(tmp_path: Path) -> None:
    repo, base = make_repo(tmp_path, None)
    bundle = bundle_in(repo)
    make_bundle(bundle, base, schema=2)
    rewrite(bundle, cases=cases_key(LISTED, answer("C1", NEW_CASE)))
    assert_one(new_lint(bundle), "UNKNOWN_KEY", "manifest")


def test_the_lines_stand_in_their_order_and_each_says_what_to_do(tmp_path: Path) -> None:
    listed = list_bytes(open_row(1), open_row(2, "每一種支援的裝置"), closed_row(3), open_row(4, "同一個動作連做兩次"))
    repo, base = make_repo(tmp_path, listed)
    bundle = bundle_in(repo)
    make_bundle(bundle, base, cases_key(LISTED, answer("C9", NEW_CASE), answer("C3", reason=REASON), answer("C2", NEW_CASE)))
    result = new_lint(bundle)
    found = defect_lines(result)
    assert [line.split(" ", 2)[:2] for line in found] == [
        ["CASES_LIST_MISMATCH", "cases.list_sha256:"],
        ["CASES_ROW_UNKNOWN", "cases.answers[0].row:"],
        ["CASES_ROW_UNKNOWN", "cases.answers[1].row:"],
        ["CASES_UNANSWERED", "C1:"],
        ["CASES_UNANSWERED", "C4:"],
    ], result.stdout
    assert all("; to fix: " in line for line in found), result.stdout
    assert result.lines[-1] == "LINT FAIL (5)", result.stdout
    assert result.code == 1


def test_a_reason_is_a_plain_sentence_of_up_to_two_hundred_characters(tmp_path: Path) -> None:
    def longest(cases: dict[str, object]) -> None:
        answers(cases)[1] = answer("C2", reason="不" * 200)

    assert_pass(new_lint(changed(tmp_path, longest)))

    def too_long(cases: dict[str, object]) -> None:
        answers(cases)[1] = answer("C2", reason="不" * 201)

    assert_only(
        new_lint(changed(tmp_path / "again", too_long)),
        "BAD_VALUE cases.answers[1].does_not_apply: the text has 201 characters, more than 200",
    )
