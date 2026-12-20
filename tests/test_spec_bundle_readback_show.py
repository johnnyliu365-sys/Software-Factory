"""Ticket 85 acceptance: `show` makes the read-back of a bundle of schema 3 (reference spec-bundle-readback.md,
sections 1 to 4).

The read-back sets the owner's words, the sentences and the list of what is not built in three columns, one entry
per row, in the order of the manifest; it states the ticket, whether it reopens a ticket, the manifest's digest,
the base, the seat and its effort check and the language; and it is the same bytes for the same manifest.
Its fixed words follow the manifest's sentence_language: Traditional Chinese for zh-Hant, English for en, and no
read-back for any other tag. The script is called as a command line.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from spec_bundle_readback_support import (
    BUNDLE_83_4,
    CASE_ONE,
    CASE_THREE,
    CASE_TWO,
    EFFORT_VARIABLE,
    INTEGRATION,
    LEAF,
    PLANNED,
    REASON,
    REOPENED,
    REPO_ROOT,
    SOURCE,
    Project,
    commit_all,
    git,
    header_value,
    items,
    leaf_text,
    make_project,
    obj,
    owner_word,
    read_manifest,
    readback,
    readback_on_a_legacy_console,
    sha256_bytes,
    table_rows,
    text,
    write_manifest,
)

NEW_TICKET = "新票（基準提交裡票的狀態列寫 PLANNED，沒有重開註記）"
NEW_TICKET_EN = "a new ticket (the 狀態 row at the base: PLANNED, no reopening)"
OWNERSHIP = "是新票還是舊票"
EFFORT_CHECK = "強度檢查"


def refused(project: Project, out: Path) -> list[str]:
    """The lines of a `show` that is refused; nothing may be written."""
    result = readback(*project.show_args(out))
    assert result.code == 1, result.explain()
    assert not out.exists()
    assert result.lines[-1] == f"READBACK REFUSED ({len(result.lines) - 1})", result.stdout
    return result.lines[:-1]


def test_the_read_back_sets_each_entry_in_its_own_row_of_three_columns(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    out = tmp_path / "read-back.md"
    result = readback(*project.show_args(out))
    assert result.code == 0, result.explain()
    expected = (
        "# 票 85 第 2 版的讀回\n"
        "\n"
        f"- 票: {LEAF}，第 2 版\n"
        f"- {OWNERSHIP}: {NEW_TICKET}\n"
        f"- 規格包清單的指紋（sha256）: {project.digest()}\n"
        f"- 基準提交: {project.base}\n"
        "- 席位: 角色 implementation-standard，模型 model-a，強度 high\n"
        f"- {EFFORT_CHECK}: 沒有：沒有程式檢查席位實際用的強度\n"
        "- 句子的語言: zh-Hant\n"
        "- 列數: 你的原話 2 列（W），會做的事 3 列（S），不做的事 2 列（N），各照規格包清單裡的順序\n"
        "\n"
        "| # | 你的原話 | 會做的事 | 不做的事 |\n"
        "| --- | --- | --- | --- |\n"
        "| W1 | AAA |  |  |\n"
        "| W2 | 1A |  |  |\n"
        "| S1 |  | 第二個測試通過時，你會看到第二件事做好了。 |  |\n"
        "| S2 |  | 第一個測試通過時，你會看到第一件事做好了。 |  |\n"
        "| S3 |  | 第三個測試通過時，你會看到第三件事做好了。 |  |\n"
        "| N1 |  |  | 這次不做第四件事。 |\n"
        "| N2 |  |  | 這次不發布新版本。 |\n"
        "\n"
        "每一列只放一項：列的位置不表示哪一句對應你的哪一句原話。\n"
        "\n"
        "## 每一列的出處\n"
        "\n"
        "```text\n"
        f'W1 2026-12-11 {SOURCE} Owner decisions 2026-12-11 ("AAA")\n'
        f'W2 2026-12-16 {SOURCE} Owner decisions 2026-12-16 (the read-back of the sample, "1A")\n'
        f"S1 {CASE_TWO}\n"
        f"S2 {CASE_ONE}\n"
        f"S3 {CASE_THREE}\n"
        "```\n"
        "\n"
        "你對這份讀回的任何回覆，都會一字不改地記成你的確認。\n"
    ).encode("utf-8")
    assert out.read_bytes() == expected
    assert result.lines == [f"READBACK WRITTEN sha256={sha256_bytes(expected)}"]


def test_an_english_bundle_gets_its_read_back_in_english_words(tmp_path: Path) -> None:
    project = make_project(tmp_path, language="en")
    out = tmp_path / "read-back.md"
    result = readback(*project.show_args(out))
    assert result.code == 0, result.explain()
    expected = (
        "# Read-back of ticket 85, revision 2\n"
        "\n"
        f"- ticket: {LEAF}, revision 2\n"
        f"- ownership: {NEW_TICKET_EN}\n"
        f"- manifest sha256: {project.digest()}\n"
        f"- base: {project.base}\n"
        "- seat: profile implementation-standard, model model-a, effort high\n"
        "- effort check: none: no program checks the effort the seat runs on\n"
        "- sentence language: en\n"
        "- rows: 2 of the owner's words (W), 3 of what will be built (S), 2 of what will not be built (N), "
        "each list in the order of the manifest\n"
        "\n"
        "| # | The owner's words | What will be built | What will not be built |\n"
        "| --- | --- | --- | --- |\n"
        "| W1 | AAA |  |  |\n"
        "| W2 | 1A |  |  |\n"
        "| S1 |  | When the second test passes, you see that the second thing is done. |  |\n"
        "| S2 |  | When the first test passes, you see that the first thing is done. |  |\n"
        "| S3 |  | When the third test passes, you see that the third thing is done. |  |\n"
        "| N1 |  |  | The fourth thing is not done. |\n"
        "| N2 |  |  | No new version is published. |\n"
        "\n"
        "Each row holds one entry: the place of a row does not pair a sentence with any of the owner's words.\n"
        "\n"
        "## Where each row comes from\n"
        "\n"
        "```text\n"
        f'W1 2026-12-11 {SOURCE} Owner decisions 2026-12-11 ("AAA")\n'
        f'W2 2026-12-16 {SOURCE} Owner decisions 2026-12-16 (the read-back of the sample, "1A")\n'
        f"S1 {CASE_TWO}\n"
        f"S2 {CASE_ONE}\n"
        f"S3 {CASE_THREE}\n"
        "```\n"
        "\n"
        "Any reply you give to this read-back will be recorded word for word as your confirmation.\n"
    ).encode("utf-8")
    assert out.read_bytes() == expected
    assert result.lines == [f"READBACK WRITTEN sha256={sha256_bytes(expected)}"]


@pytest.mark.parametrize(
    ("cell", "ownership"),
    [
        pytest.param(
            REOPENED,
            f"reopens ticket 85, INTEGRATED at {INTEGRATION}; reason: {REASON}",
            id="reopened",
        ),
        pytest.param(
            f"`CONVERGENCE_REPLANNED`; reopened from `INTEGRATED` at `{INTEGRATION}`; reason: {REASON}",
            f"reopens ticket 85, INTEGRATED at {INTEGRATION}; reason: {REASON}",
            id="replanned-after-its-reopening",
        ),
        pytest.param(
            "`CONVERGENCE_REPLANNED`（closure revision02 after the initial review）",
            "replans ticket 85, which is not INTEGRATED (the 狀態 row at the base: CONVERGENCE\\_REPLANNED, no reopening)",
            id="replanned-never-integrated",
        ),
    ],
)
def test_the_line_on_ownership_and_the_effort_check_of_an_english_bundle_are_in_english(
    tmp_path: Path, cell: str, ownership: str
) -> None:
    project = make_project(tmp_path, state_cell=cell, effort_variable=EFFORT_VARIABLE, language="en")
    out = tmp_path / "read-back.md"
    result = readback(*project.show_args(out))
    assert result.code == 0, result.explain()
    assert header_value(out.read_bytes(), "ownership") == ownership
    assert header_value(out.read_bytes(), "effort check") == (
        "the seat's first step stops unless the variable T85\\_SEAT\\_EFFORT is high"
    )


@pytest.mark.parametrize(
    "language",
    [
        pytest.param("ja", id="ja"),
        pytest.param("zh-Hant-TW", id="zh-Hant-TW"),
        pytest.param("en-GB", id="en-GB"),
        pytest.param("zh-hant", id="zh-hant"),
    ],
)
def test_a_bundle_in_another_language_gets_no_read_back(tmp_path: Path, language: str) -> None:
    project = make_project(tmp_path, language=language)
    assert refused(project, tmp_path / "read-back.md") == [f"LANGUAGE_UNSUPPORTED {language}"]


def test_the_same_manifest_gives_the_same_bytes_on_a_console_that_is_not_utf8(tmp_path: Path) -> None:
    project = make_project(
        tmp_path,
        words=[owner_word("2026-12-16", "Owner decisions 2026-12-16 (the read-back of the sample, \"1A\")", "可以，照做")],
    )
    first, second = tmp_path / "first.md", tmp_path / "second.md"
    utf8 = readback(*project.show_args(first))
    legacy = readback_on_a_legacy_console(*project.show_args(second))
    assert utf8.code == 0 and legacy.code == 0, utf8.explain() + legacy.explain()
    assert first.read_bytes() == second.read_bytes()
    assert b"\r" not in first.read_bytes()
    assert first.read_bytes().endswith(b"\n") and not first.read_bytes().startswith(b"\xef\xbb\xbf")
    assert utf8.raw == legacy.raw
    assert utf8.raw.isascii()


def test_a_quotation_is_shown_as_written_with_its_line_breaks_and_markup_characters(tmp_path: Path) -> None:
    quote = "1A\n2A\n\n可以 | *照做* `x` <b> [y] a\\b ~c~ & d_e"
    project = make_project(tmp_path, words=[owner_word("2026-12-16", "Owner decisions 2026-12-16", quote)])
    out = tmp_path / "read-back.md"
    result = readback(*project.show_args(out))
    assert result.code == 0, result.explain()
    assert table_rows(out.read_bytes(), "W") == [
        ["W1", "1A<br>2A<br><br>可以 \\| \\*照做\\* \\`x\\` \\<b\\> \\[y\\] a\\\\b \\~c\\~ \\& d\\_e", "", ""]
    ]


@pytest.mark.parametrize(
    ("character", "code_point"),
    [
        pytest.param("\t", "U+0009", id="tab"),
        pytest.param("\r", "U+000D", id="carriage-return"),
        pytest.param("\u200b", "U+200B", id="zero-width-space"),
    ],
)
def test_a_quotation_with_a_character_that_cannot_be_seen_is_refused(
    tmp_path: Path, character: str, code_point: str
) -> None:
    quote = f"1A{character}2A"
    row = f"Owner decisions{character}2026-12-16"
    cell = f"`PLANNED`; reopened from `INTEGRATED` at `{INTEGRATION}`; reason: the sample\u200bchanges"
    project = make_project(tmp_path, state_cell=cell, words=[owner_word("2026-12-16", row, quote)])
    assert refused(project, tmp_path / "read-back.md") == [
        "UNSHOWABLE state: U+200B",
        f"UNSHOWABLE owner_words[0].quote: {code_point}",
        f"UNSHOWABLE owner_words[0].row: {code_point}",
    ]


def test_a_sentence_is_set_as_it_is_written(tmp_path: Path) -> None:
    sentence = "做好之後（第 2 版）會有 #1、+2、-3、4.5、「六」、'七'、\"八\"、{九}、十=10 和 11: 這些字！"
    sentences: list[dict[str, object]] = [
        {"case": CASE_ONE, "text": sentence},
        {"case": CASE_TWO, "text": "第二句。"},
        {"case": CASE_THREE, "text": "第三句。"},
    ]
    project = make_project(tmp_path, sentences=sentences)
    out = tmp_path / "read-back.md"
    result = readback(*project.show_args(out))
    assert result.code == 0, result.explain()
    assert table_rows(out.read_bytes(), "S")[0] == ["S1", "", sentence, ""]


def test_a_reopened_ticket_is_named_with_its_integration_commit_and_reason(tmp_path: Path) -> None:
    project = make_project(tmp_path, state_cell=REOPENED)
    out = tmp_path / "read-back.md"
    result = readback(*project.show_args(out))
    assert result.code == 0, result.explain()
    assert header_value(out.read_bytes(), OWNERSHIP) == (
        f"重開票 85：它已在提交 {INTEGRATION} 整合（INTEGRATED）；重開的理由：{REASON}"
    )


def test_a_ticket_replanned_after_its_reopening_still_says_that_it_reopens(tmp_path: Path) -> None:
    cell = f"`CONVERGENCE_REPLANNED`; reopened from `INTEGRATED` at `{INTEGRATION}`; reason: {REASON}"
    project = make_project(tmp_path, state_cell=cell)
    out = tmp_path / "read-back.md"
    result = readback(*project.show_args(out))
    assert result.code == 0, result.explain()
    assert header_value(out.read_bytes(), OWNERSHIP) == (
        f"重開票 85：它已在提交 {INTEGRATION} 整合（INTEGRATED）；重開的理由：{REASON}"
    )


def test_a_replanned_ticket_that_was_never_integrated_says_so(tmp_path: Path) -> None:
    project = make_project(tmp_path, state_cell="`CONVERGENCE_REPLANNED`（closure revision02 after the initial review）")
    out = tmp_path / "read-back.md"
    result = readback(*project.show_args(out))
    assert result.code == 0, result.explain()
    assert header_value(out.read_bytes(), OWNERSHIP) == (
        "重新規劃票 85：這張票還沒整合過（基準提交裡票的狀態列寫 CONVERGENCE\\_REPLANNED，沒有重開註記）"
    )


@pytest.mark.parametrize(
    ("cell", "detail"),
    [
        pytest.param(
            "`INTEGRATED`; dispatch=sha256:" + "a" * 64 + " (`d.yaml`); reopened from `INTEGRATED` at "
            f"`{INTEGRATION}`; reason: {REASON}",
            "the state is INTEGRATED",
            id="integrated-with-an-old-note",
        ),
        pytest.param("`IN_PROGRESS`; dispatch=sha256:" + "a" * 64 + " (`d.yaml`)", "the state is IN_PROGRESS", id="in-progress"),
        pytest.param(
            f"`PLANNED`; reopened from `INTEGRATED` at `{INTEGRATION[:12]}`; reason: {REASON}",
            "the reopening note is not of its form",
            id="short-commit-in-the-note",
        ),
        pytest.param(
            f"`PLANNED`; reopened from `INTEGRATED` at `{INTEGRATION}`; reason: ",
            "the reopening note is not of its form",
            id="blank-reason",
        ),
        pytest.param("planned", "the state cell names no state", id="no-state"),
    ],
)
def test_a_state_row_that_says_neither_new_nor_reopened_refuses_the_read_back(
    tmp_path: Path, cell: str, detail: str
) -> None:
    project = make_project(tmp_path, state_cell=cell)
    assert refused(project, tmp_path / "read-back.md") == [f"OWNERSHIP_UNSAID {LEAF}: {detail}"]


@pytest.mark.parametrize("case", ["absent", "not-utf8", "no-state-row", "not-a-file"])
def test_a_leaf_that_cannot_be_read_at_the_base_refuses_the_read_back(tmp_path: Path, case: str) -> None:
    project = make_project(tmp_path)
    leaf = project.repo / LEAF
    if case == "not-a-file":
        # A link (mode 120000) whose target text holds a state row: read as a blob it would pass.
        target = tmp_path / "link-target.txt"
        target.write_bytes(leaf_text(PLANNED).encode("utf-8"))
        blob = git(project.repo, "hash-object", "-w", str(target))
        git(project.repo, "rm", "-q", "--cached", LEAF)
        leaf.unlink()
        git(project.repo, "update-index", "--add", "--cacheinfo", f"120000,{blob},{LEAF}")
        git(project.repo, "commit", "-q", "-m", "the leaf becomes a link")
        new_base = git(project.repo, "rev-parse", "HEAD")
        detail = "not a file at the base"
    else:
        if case == "absent":
            leaf.unlink()
            detail = "absent at the base"
        elif case == "not-utf8":
            leaf.write_bytes(b"| \xe7\x8b | `PLANNED` |\n\xff\n")
            detail = "not UTF-8 at the base"
        else:
            leaf.write_bytes(leaf_text(PLANNED).replace("狀態", "State").encode("utf-8"))
            detail = "no state row at the base"
        new_base = commit_all(project.repo, "change the leaf")
    manifest = read_manifest(project.bundle)
    manifest["base"] = new_base
    write_manifest(project.bundle, manifest)
    assert refused(project, tmp_path / "read-back.md") == [f"OWNERSHIP_UNREADABLE {LEAF}: {detail}"]


def test_the_state_row_is_read_at_the_base_and_not_in_the_work_tree(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    (project.repo / LEAF).write_bytes(leaf_text("`INTEGRATED`").encode("utf-8"))
    commit_all(project.repo, "the leaf moves on after the base")
    (project.repo / LEAF).write_bytes(leaf_text("`IN_PROGRESS`").encode("utf-8"))
    out = tmp_path / "read-back.md"
    result = readback(*project.show_args(out))
    assert result.code == 0, result.explain()
    assert header_value(out.read_bytes(), OWNERSHIP) == NEW_TICKET


def test_the_effort_check_names_the_variable_of_the_seat_entry(tmp_path: Path) -> None:
    project = make_project(tmp_path, effort_variable=EFFORT_VARIABLE)
    out = tmp_path / "read-back.md"
    result = readback(*project.show_args(out))
    assert result.code == 0, result.explain()
    assert header_value(out.read_bytes(), EFFORT_CHECK) == "席位的第一步會看環境變數 T85\\_SEAT\\_EFFORT，不是 high 就停下"


def test_a_bundle_that_the_lint_refuses_gives_no_read_back(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    manifest = read_manifest(project.bundle)
    manifest["base"] = "<AT_DISPATCH>"
    write_manifest(project.bundle, manifest)
    assert refused(project, tmp_path / "read-back.md") == ["LINT exit=1"]
    project.manifest_path.unlink()
    assert refused(project, tmp_path / "read-back.md") == ["LINT exit=3"]


def test_a_bundle_of_schema_two_gives_no_read_back(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    manifest = read_manifest(project.bundle)
    manifest["schema_version"] = 2
    for key in ("sentences", "not_built", "sentence_language"):
        del manifest[key]
    del obj(manifest["seat"])["effort_variable"]
    write_manifest(project.bundle, manifest)
    assert refused(project, tmp_path / "read-back.md") == ["SCHEMA 2"]


def test_a_base_that_is_not_in_the_repository_is_a_tool_fault(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    manifest = read_manifest(project.bundle)
    manifest["base"] = "f" * 40
    write_manifest(project.bundle, manifest)
    out = tmp_path / "read-back.md"
    result = readback(*project.show_args(out))
    assert result.code == 2, result.explain()
    assert result.raw == b""
    assert result.stderr.strip()
    assert not out.exists()


@pytest.mark.parametrize(
    "case", ["no-command", "unknown-command", "missing-option", "option-twice", "extra-argument", "out-parent-missing"]
)
def test_a_usage_error_exits_3_and_prints_nothing(tmp_path: Path, case: str) -> None:
    project = make_project(tmp_path)
    out = tmp_path / "read-back.md"
    args = project.show_args(out)
    if case == "no-command":
        args = []
    elif case == "unknown-command":
        args = ["draw", *args[1:]]
    elif case == "missing-option":
        args = args[:-2]
    elif case == "option-twice":
        args = [*args, "--repo", str(project.repo)]
    elif case == "extra-argument":
        args = [*args, "more"]
    else:
        args = [*args[:-1], str(tmp_path / "missing" / "read-back.md")]
    result = readback(*args)
    assert result.code == 3, result.explain()
    assert result.raw == b""
    assert not out.exists()


def test_the_read_back_of_bundle_83_4_lists_every_entry_of_its_manifest_in_order(tmp_path: Path) -> None:
    manifest = read_manifest(BUNDLE_83_4)
    out = tmp_path / "read-back-83-4.md"
    result = readback("show", "--bundle", str(BUNDLE_83_4), "--repo", str(REPO_ROOT), "--out", str(out))
    assert result.code == 0, result.explain()
    made = out.read_bytes()
    sentences = [text(obj(entry)["text"]) for entry in items(manifest["sentences"])]
    cases = [text(obj(entry)["case"]) for entry in items(manifest["sentences"])]
    not_built = [text(entry) for entry in items(manifest["not_built"])]
    assert len(sentences) == 63 and len(not_built) == 7
    assert table_rows(made, "S") == [[f"S{index}", "", sentence, ""] for index, sentence in enumerate(sentences, 1)]
    assert table_rows(made, "N") == [[f"N{index}", "", "", entry] for index, entry in enumerate(not_built, 1)]
    assert len(table_rows(made, "W")) == len(items(manifest["owner_words"])) == 11
    lines = made.decode("utf-8").split("\n")
    for index, case in enumerate(cases, 1):
        assert f"S{index} {case}" in lines
    assert header_value(made, "規格包清單的指紋（sha256）") == sha256_bytes((BUNDLE_83_4 / "manifest.json").read_bytes())
    assert header_value(made, OWNERSHIP).startswith(
        "重開票 83：它已在提交 9a8674e04cd79a06814ccbdca293c68027c3745a 整合（INTEGRATED）；重開的理由："
    )
