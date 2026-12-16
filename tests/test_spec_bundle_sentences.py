"""Ticket 83 revision09 acceptance: schema 3 holds the plain-language sentence of each new case, the list of
what is not built and the language of both, as keys of the manifest (reference sections 2, 3 and 5.4).

The lint judges the form of the keys; `red`, which collects the cases, judges that every case not in
`pass_at_base` has its sentence and that every sentence names a case. Both scripts are called as command lines.
"""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

import pytest

from spec_bundle_support import (
    FEATURE_TEST,
    Project,
    Result,
    assert_lint_red,
    capture_lines,
    lint,
    make_project,
    obj,
    read_manifest,
    runner,
    sha256_bytes,
    to_schema_three,
    write_manifest,
)

FEATURE_CASE = "tests/test_feature.py::test_feature_exists"
KEPT_CASE = "tests/test_feature.py::test_config_is_kept"
TWO_CASES = FEATURE_TEST + (
    b"\n\n"
    b"def test_config_is_kept() -> None:\n"
    b"    assert (Path(__file__).resolve().parents[1] / \"config.txt\").exists()\n"
)
SENTENCE = "做好之後，專案裡會有 feature.txt 這個檔案。"

Change = Callable[[dict[str, object]], None]


def schema_three_project(tmp_path: Path, sentences: dict[str, str] | None = None) -> Project:
    """One case that fails at the base with its sentence, and one listed case that passes there."""
    project = make_project(tmp_path, schema=2, test_body=TWO_CASES, pass_at_base=[KEPT_CASE])
    to_schema_three(project, {FEATURE_CASE: SENTENCE} if sentences is None else sentences)
    return project


def red(project: Project) -> list[str]:
    """The defect and verdict lines of RED.txt."""
    result = runner("red", *project.common(), *project.clones())
    lines = capture_lines(project.out / "RED.txt")
    assert lines[-1] == f"exit={result.code}", result.stdout + result.stderr
    return [line for line in lines if line.startswith("RED ")]


def changed(tmp_path: Path, change: Change) -> Path:
    project = schema_three_project(tmp_path)
    manifest = read_manifest(project.bundle)
    change(manifest)
    write_manifest(project.bundle, manifest)
    return project.bundle


def test_a_valid_schema_three_bundle_passes(tmp_path: Path) -> None:
    result = lint(schema_three_project(tmp_path).bundle)
    assert result.code == 0, result.stdout + result.stderr
    assert result.lines == ["LINT PASS"]


def _sentences_missing(manifest: dict[str, object]) -> None:
    del manifest["sentences"]


def _not_built_missing(manifest: dict[str, object]) -> None:
    del manifest["not_built"]


def _language_missing(manifest: dict[str, object]) -> None:
    del manifest["sentence_language"]


def _effort_variable_missing(manifest: dict[str, object]) -> None:
    del obj(manifest["seat"])["effort_variable"]


def _sentence(text: str) -> Change:
    def change(manifest: dict[str, object]) -> None:
        manifest["sentences"] = [{"case": FEATURE_CASE, "text": text}]

    return change


def _sentence_case(case: str) -> Change:
    def change(manifest: dict[str, object]) -> None:
        manifest["sentences"] = [{"case": case, "text": SENTENCE}]

    return change


def _sentence_twice(manifest: dict[str, object]) -> None:
    manifest["sentences"] = [{"case": FEATURE_CASE, "text": SENTENCE}, {"case": FEATURE_CASE, "text": "另一句。"}]


def _sentence_unknown_key(manifest: dict[str, object]) -> None:
    manifest["sentences"] = [{"case": FEATURE_CASE, "text": SENTENCE, "note": "x"}]


def _sentences_not_a_list(manifest: dict[str, object]) -> None:
    manifest["sentences"] = {FEATURE_CASE: SENTENCE}


def _not_built_empty(manifest: dict[str, object]) -> None:
    manifest["not_built"] = []


def _not_built_line_break(manifest: dict[str, object]) -> None:
    manifest["not_built"] = ["這次不做\n讀回產生器。"]


def _language_malformed(manifest: dict[str, object]) -> None:
    manifest["sentence_language"] = "Traditional Chinese"


def _effort_variable_lower_case(manifest: dict[str, object]) -> None:
    obj(manifest["seat"])["effort_variable"] = "seat_effort"


@pytest.mark.parametrize(
    ("code", "change"),
    [
        ("MISSING_KEY", _sentences_missing),
        ("MISSING_KEY", _not_built_missing),
        ("MISSING_KEY", _language_missing),
        ("MISSING_KEY", _effort_variable_missing),
        ("BAD_VALUE", _sentence_case("tests/test_other.py::test_feature_exists")),
        ("BAD_VALUE", _sentence_case(KEPT_CASE)),
        ("BAD_VALUE", _sentence_twice),
        ("BAD_VALUE", _sentence(" ")),
        ("BAD_VALUE", _sentence("第一行\n第二行")),
        ("BAD_VALUE", _sentence("通過 | 失敗")),
        ("BAD_VALUE", _sentence("會有 `feature.txt` 這個檔案。")),
        ("BAD_VALUE", _sentence("會有這個檔案​。")),
        ("BAD_VALUE", _sentence("字" * 201)),
        ("BAD_VALUE", _not_built_empty),
        ("BAD_VALUE", _not_built_line_break),
        ("BAD_VALUE", _language_malformed),
        ("BAD_VALUE", _effort_variable_lower_case),
        ("UNKNOWN_KEY", _sentence_unknown_key),
        ("WRONG_TYPE", _sentences_not_a_list),
    ],
    ids=[
        "sentences-missing",
        "not-built-missing",
        "language-missing",
        "effort-variable-missing",
        "sentence-case-not-an-acceptance-test",
        "sentence-case-passes-at-the-base",
        "sentence-case-twice",
        "sentence-blank",
        "sentence-line-break",
        "sentence-bar",
        "sentence-markup",
        "sentence-format-character",
        "sentence-too-long",
        "not-built-empty",
        "not-built-line-break",
        "language-malformed",
        "effort-variable-lower-case",
        "sentence-unknown-key",
        "sentences-not-a-list",
    ],
)
def test_schema_three_refusals(tmp_path: Path, code: str, change: Change) -> None:
    assert_lint_red(lint(changed(tmp_path, change)), code)


def test_a_sentence_of_two_hundred_characters_passes(tmp_path: Path) -> None:
    result = lint(changed(tmp_path, _sentence("字" * 200)))
    assert result.code == 0, result.stdout + result.stderr


@pytest.mark.parametrize("key", ["sentences", "not_built", "sentence_language"])
def test_a_key_of_schema_three_is_refused_in_schema_two(tmp_path: Path, key: str) -> None:
    project = make_project(tmp_path, schema=2)
    manifest = read_manifest(project.bundle)
    manifest[key] = [] if key != "sentence_language" else "zh-Hant"
    write_manifest(project.bundle, manifest)
    assert_lint_red(lint(project.bundle), "UNKNOWN_KEY")


def test_the_effort_variable_is_refused_in_schema_two(tmp_path: Path) -> None:
    project = make_project(tmp_path, schema=2)
    manifest = read_manifest(project.bundle)
    obj(manifest["seat"])["effort_variable"] = None
    write_manifest(project.bundle, manifest)
    assert_lint_red(lint(project.bundle), "UNKNOWN_KEY")


def test_red_is_valid_when_every_case_that_fails_at_the_base_has_its_sentence(tmp_path: Path) -> None:
    assert red(schema_three_project(tmp_path)) == ["RED VALID"]


def test_a_case_without_a_sentence_makes_the_red_invalid(tmp_path: Path) -> None:
    project = schema_three_project(tmp_path, {})
    assert red(project) == [f"RED SENTENCE_MISSING {FEATURE_CASE}", "RED INVALID (1)"]


def test_a_sentence_that_names_no_case_makes_the_red_invalid(tmp_path: Path) -> None:
    absent = "tests/test_feature.py::test_absent"
    project = schema_three_project(tmp_path, {FEATURE_CASE: SENTENCE, absent: "這一句沒有對應的測試。"})
    assert red(project) == [f"RED SENTENCE_UNMATCHED {absent}", "RED INVALID (1)"]


def test_red_asks_no_sentence_of_a_schema_two_bundle(tmp_path: Path) -> None:
    project = make_project(tmp_path, schema=2, test_body=TWO_CASES, pass_at_base=[KEPT_CASE])
    assert red(project) == ["RED VALID"]


def test_a_sentence_changed_after_the_confirmation_is_not_confirmed(tmp_path: Path) -> None:
    project = schema_three_project(tmp_path)
    confirmed = sha256_bytes((project.bundle / "manifest.json").read_bytes())
    manifest = read_manifest(project.bundle)
    manifest["sentences"] = [{"case": FEATURE_CASE, "text": "做好之後，專案裡不會有任何新檔案。"}]
    now = sha256_bytes(write_manifest(project.bundle, manifest))
    result: Result = runner("check", *project.common())
    assert result.code == 1, result.stdout + result.stderr
    assert f"CONFIRMATION MISMATCH {confirmed} manifest={now}" in capture_lines(project.out / "CHECK.txt")
