"""Ticket 85 revision05 acceptance: the read-back shows the bundle's answers to the project's list of cases.

For a manifest with the key `cases`, `show` reads the list at the manifest's base and adds, before the block of
sources, a block that the owner reads before confirming: the list and its digest, how many open rows the tests
cover, how many are answered "does not apply" and how many rows are closed, then each open row in the order of
the list, with its case and its answer, a covering case in the sentence that the read-back already shows for it.
The script refuses answers to another list than the one at the base. The script is called as a command line,
beside the lint of the list or beside a lint that passes everything, which shows what the script checks itself.
"""

from __future__ import annotations

import json
import os
import shutil
from pathlib import Path

import pytest

from spec_bundle_readback_support import (
    CASE_ONE,
    CASE_THREE,
    CASE_TWO,
    LEAF,
    ROW_ANSWER,
    SOURCE,
    commit_all,
    git,
    obj,
    sha256_bytes,
    write_answer,
    write_manifest,
)
from spec_bundle_readback_cases_support import (
    KEPT_CASE,
    LIST_PATH,
    STAND_IN_LINT,
    CasesProject,
    block_of,
    cases_key,
    closed_row,
    covered,
    list_bytes,
    make_cases_project,
    new_readback,
    not_applying,
    open_row,
    published_readback,
    record_args,
    refused,
    shown,
)

SCREEN = "數量超過一個畫面能顯示的筆數"
DEVICE = "每一種支援的裝置"
TWICE = "同一個動作連做兩次"
TWICE_CLOSED = "這個專案已沒有可重複送出的動作"
MISSING_FILE = "設定檔不存在時"
NO_SCREEN = "這張票沒有畫面，只有命令列。"
SENTENCE_ONE = "第一個測試通過時，你會看到第一件事做好了。"
SENTENCE_TWO = "第二個測試通過時，你會看到第二件事做好了。"
SENTENCE_THREE = "第三個測試通過時，你會看到第三件事做好了。"
HEADING = "要測的情況清單的回答"
SOURCES = "每一列的出處"
CLOSING = "這一段只列出每一列的回答：沒有程式檢查涵蓋的測試是否真的測到那一列，也沒有檢查不適用的理由是否成立。"
KEPT_SHOWN = "tests/test\\_feature.py::test\\_kept"


def four_rows() -> bytes:
    """Two rows covered, one that does not apply and one closed: the example of reference section 3."""
    return list_bytes(open_row(1, SCREEN), open_row(2, DEVICE), closed_row(3, TWICE, TWICE_CLOSED), open_row(4, MISSING_FILE))


def four_answers(listed: bytes) -> dict[str, object]:
    """The answers to `four_rows`, in an order that is not the order of the list."""
    return cases_key(
        listed,
        covered("C4", CASE_ONE),
        not_applying("C2", NO_SCREEN),
        covered("C1", CASE_TWO, KEPT_CASE),
    )


def test_the_answers_stand_in_their_block_before_the_sources(tmp_path: Path) -> None:
    listed = four_rows()
    project = make_cases_project(tmp_path, listed, four_answers(listed))
    out = tmp_path / "read-back.md"
    read_back = shown(project, out)
    expected = (
        "# 票 85 第 2 版的讀回\n"
        "\n"
        f"- 票: {LEAF}，第 2 版\n"
        "- 是新票還是舊票: 新票（基準提交裡票的狀態列寫 PLANNED，沒有重開註記）\n"
        f"- 規格包清單的指紋（sha256）: {project.digest()}\n"
        f"- 基準提交: {project.base}\n"
        "- 席位: 角色 implementation-standard，模型 model-a，強度 high\n"
        "- 強度檢查: 沒有：沒有程式檢查席位實際用的強度\n"
        "- 句子的語言: zh-Hant\n"
        "- 列數: 你的原話 2 列（W），會做的事 3 列（S），不做的事 2 列（N），各照規格包清單裡的順序\n"
        "\n"
        "| # | 你的原話 | 會做的事 | 不做的事 |\n"
        "| --- | --- | --- | --- |\n"
        "| W1 | AAA |  |  |\n"
        "| W2 | 1A |  |  |\n"
        f"| S1 |  | {SENTENCE_TWO} |  |\n"
        f"| S2 |  | {SENTENCE_ONE} |  |\n"
        f"| S3 |  | {SENTENCE_THREE} |  |\n"
        "| N1 |  |  | 這次不做第四件事。 |\n"
        "| N2 |  |  | 這次不發布新版本。 |\n"
        "\n"
        "每一列只放一項：列的位置不表示哪一句對應你的哪一句原話。\n"
        "\n"
        f"## {HEADING}\n"
        "\n"
        f"- 清單: {LIST_PATH}，基準提交裡的版本，指紋（sha256）：{sha256_bytes(listed)}\n"
        "- 回答: 開著的列 3 列：測試涵蓋 2 列，回答不適用 1 列；已關閉的列 1 列，不必回答\n"
        "\n"
        "| # | 要測的情況 | 這張票的回答 |\n"
        "| --- | --- | --- |\n"
        f"| C1 | {SCREEN} | 涵蓋：S1 {SENTENCE_TWO} |\n"
        f"| C1 |  | 涵蓋：基準提交時就通過的測試 {KEPT_SHOWN}（沒有句子） |\n"
        f"| C2 | {DEVICE} | 不適用：{NO_SCREEN} |\n"
        f"| C4 | {MISSING_FILE} | 涵蓋：S2 {SENTENCE_ONE} |\n"
        "\n"
        f"{CLOSING}\n"
        "\n"
        f"## {SOURCES}\n"
        "\n"
        "```text\n"
        f'W1 2026-12-11 {SOURCE} Owner decisions 2026-12-11 ("AAA")\n'
        f"W2 2026-12-16 {SOURCE} {ROW_ANSWER}\n"
        f"S1 {CASE_TWO}\n"
        f"S2 {CASE_ONE}\n"
        f"S3 {CASE_THREE}\n"
        "```\n"
        "\n"
        "你對這份讀回的任何回覆，都會一字不改地記成你的確認。\n"
    ).encode("utf-8")
    assert read_back == expected


def test_an_english_bundle_gets_the_block_in_english_words(tmp_path: Path) -> None:
    listed = four_rows()
    project = make_cases_project(tmp_path, listed, four_answers(listed), language="en")
    read_back = shown(project, tmp_path / "read-back.md")
    assert block_of(read_back, "Answers to the list of cases to test", "Where each row comes from") == (
        "\n"
        f"- list: {LIST_PATH} at the base, sha256 {sha256_bytes(listed)}\n"
        '- answers: 3 open rows: 2 covered by tests of this ticket, 1 answered "does not apply"; '
        "1 closed rows, which take no answer\n"
        "\n"
        "| # | Case to test | This ticket's answer |\n"
        "| --- | --- | --- |\n"
        f"| C1 | {SCREEN} | covered by S1: When the second test passes, you see that the second thing is done. |\n"
        f"| C1 |  | covered by a test that passes at the base, which has no sentence: {KEPT_SHOWN} |\n"
        f"| C2 | {DEVICE} | does not apply: {NO_SCREEN} |\n"
        f"| C4 | {MISSING_FILE} | covered by S2: When the first test passes, you see that the first thing is done. |\n"
        "\n"
        "This part only lists the answer to each row: no program checks that a covering test truly tests its row,"
        " or that a reason holds.\n"
    )


def test_the_rows_stand_in_the_order_of_the_list_and_not_of_the_answers(tmp_path: Path) -> None:
    listed = list_bytes(open_row(1, SCREEN), open_row(2, DEVICE), open_row(3, MISSING_FILE))
    answers = cases_key(listed, covered("C3", CASE_THREE), covered("C2", CASE_TWO), covered("C1", CASE_ONE))
    project = make_cases_project(tmp_path, listed, answers)
    block = block_of(shown(project, tmp_path / "read-back.md"), HEADING, SOURCES)
    rows = [line.split(" | ")[0] for line in block.split("\n") if line.startswith("| C")]
    assert rows == ["| C1", "| C2", "| C3"], block


def test_a_row_covered_by_several_cases_shows_each_case_on_its_own_line_in_the_order_of_its_answer(
    tmp_path: Path,
) -> None:
    listed = list_bytes(open_row(1, SCREEN))
    project = make_cases_project(tmp_path, listed, cases_key(listed, covered("C1", CASE_THREE, CASE_ONE, CASE_TWO)))
    block = block_of(shown(project, tmp_path / "read-back.md"), HEADING, SOURCES)
    assert [line for line in block.split("\n") if line.startswith("| C")] == [
        f"| C1 | {SCREEN} | 涵蓋：S3 {SENTENCE_THREE} |",
        f"| C1 |  | 涵蓋：S2 {SENTENCE_ONE} |",
        f"| C1 |  | 涵蓋：S1 {SENTENCE_TWO} |",
    ]


def test_a_covering_case_that_passes_at_the_base_is_shown_by_its_name(tmp_path: Path) -> None:
    listed = list_bytes(open_row(1, SCREEN))
    project = make_cases_project(tmp_path, listed, cases_key(listed, covered("C1", KEPT_CASE)))
    block = block_of(shown(project, tmp_path / "read-back.md"), HEADING, SOURCES)
    assert f"| C1 | {SCREEN} | 涵蓋：基準提交時就通過的測試 {KEPT_SHOWN}（沒有句子） |" in block.split("\n"), block


def test_a_closed_row_is_counted_and_not_shown(tmp_path: Path) -> None:
    listed = list_bytes(closed_row(1, TWICE, TWICE_CLOSED), open_row(2, SCREEN), closed_row(3, DEVICE, NO_SCREEN))
    project = make_cases_project(tmp_path, listed, cases_key(listed, covered("C2", CASE_ONE)))
    block = block_of(shown(project, tmp_path / "read-back.md"), HEADING, SOURCES)
    assert "- 回答: 開著的列 1 列：測試涵蓋 1 列，回答不適用 0 列；已關閉的列 2 列，不必回答" in block.split("\n"), block
    assert TWICE not in block and DEVICE not in block and "| C1 " not in block and "| C3 " not in block, block
    assert TWICE_CLOSED not in block and NO_SCREEN not in block, block


@pytest.mark.parametrize(
    "rows",
    [
        pytest.param((closed_row(1, TWICE, TWICE_CLOSED),), id="all-closed"),
        pytest.param((), id="no-row"),
    ],
)
def test_a_list_without_an_open_row_gives_the_counts_and_no_table(tmp_path: Path, rows: tuple[tuple[str, str, str, str], ...]) -> None:
    listed = list_bytes(*rows)
    project = make_cases_project(tmp_path, listed, cases_key(listed))
    block = block_of(shown(project, tmp_path / "read-back.md"), HEADING, SOURCES)
    assert block == (
        "\n"
        f"- 清單: {LIST_PATH}，基準提交裡的版本，指紋（sha256）：{sha256_bytes(listed)}\n"
        f"- 回答: 開著的列 0 列：測試涵蓋 0 列，回答不適用 0 列；已關閉的列 {len(rows)} 列，不必回答\n"
        "\n"
        f"{CLOSING}\n"
    )


def test_a_cover_that_has_nothing_to_do_with_its_row_stands_beside_the_row(tmp_path: Path) -> None:
    listed = list_bytes(open_row(1, SCREEN), open_row(2, DEVICE))
    answers = cases_key(listed, covered("C1", CASE_THREE), not_applying("C2", "不"))
    project = make_cases_project(tmp_path, listed, answers)
    block = block_of(shown(project, tmp_path / "read-back.md"), HEADING, SOURCES)
    assert [line for line in block.split("\n") if line.startswith("| C")] == [
        f"| C1 | {SCREEN} | 涵蓋：S3 {SENTENCE_THREE} |",
        f"| C2 | {DEVICE} | 不適用：不 |",
    ]


@pytest.mark.parametrize(
    "listed",
    [
        pytest.param(None, id="no-list"),
        pytest.param(list_bytes(closed_row(1, TWICE, TWICE_CLOSED)), id="no-open-row"),
    ],
)
def test_a_bundle_without_answers_gets_the_bytes_of_the_published_script(tmp_path: Path, listed: bytes | None) -> None:
    project = make_cases_project(tmp_path, listed, None)
    new_out = tmp_path / "new.md"
    published_out = tmp_path / "published.md"
    read_back = shown(project, new_out)
    published = published_readback(*project.show_args(published_out))
    assert published.code == 0, published.explain()
    assert read_back == published_out.read_bytes()
    assert f"## {HEADING}" not in read_back.decode("utf-8")


@pytest.mark.parametrize(
    "case",
    ["another-sha", "no-list", "other-case-name"],
)
def test_answers_to_another_list_are_refused_even_when_the_lint_beside_passes_them(tmp_path: Path, case: str) -> None:
    listed = list_bytes(open_row(1, SCREEN))
    answered = list_bytes(open_row(1, DEVICE))
    at_base: bytes | None = listed
    if case == "another-sha":
        cases = cases_key(answered, covered("C1", CASE_ONE))
    else:
        at_base = None
        cases = cases_key(listed, covered("C1", CASE_ONE))
    project = make_cases_project(tmp_path, at_base, cases, lint=STAND_IN_LINT)
    if case == "other-case-name":
        (project.repo / "modules" / "tickets").mkdir(parents=True)
        (project.repo / "modules" / "tickets" / "cases.md").write_bytes(listed)
        git(project.repo, "add", "-A", "modules")
        git(project.repo, "commit", "-q", "-m", "a list under another name")
        project = CasesProject(project.tmp, project.repo, project.bundle, git(project.repo, "rev-parse", "HEAD"), project.script)
        manifest = obj(json.loads((project.bundle / "manifest.json").read_bytes().decode("utf-8")))
        manifest["base"] = project.base
        (project.bundle / "manifest.json").write_bytes((json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    out = tmp_path / "read-back.md"
    if case == "another-sha":
        assert refused(project, out) == [
            f"CASES_LIST_DIFFERS {LIST_PATH}: the list at the base has sha256 {sha256_bytes(listed)}, not"
            " cases.list_sha256; to fix: answer the open rows of the list at the base again and write this sha256"
        ]
    else:
        assert refused(project, out) == [
            f"CASES_LIST_DIFFERS {LIST_PATH}: the base holds no list, and cases answers one; to fix: make the"
            " read-back with the lint of the list beside this script and the bundle's repository as --repo"
        ]


def test_the_list_is_read_at_the_base_and_not_in_the_work_tree(tmp_path: Path) -> None:
    listed = list_bytes(open_row(1, SCREEN))
    project = make_cases_project(tmp_path, listed, cases_key(listed, covered("C1", CASE_ONE)))
    (project.repo / LIST_PATH).write_bytes(list_bytes(open_row(1, DEVICE), open_row(2, MISSING_FILE)))
    block = block_of(shown(project, tmp_path / "read-back.md"), HEADING, SOURCES)
    assert [line for line in block.split("\n") if line.startswith("| C")] == [f"| C1 | {SCREEN} | 涵蓋：S2 {SENTENCE_ONE} |"]


def test_answers_to_another_list_are_refused_by_the_lint_beside_the_script_first(tmp_path: Path) -> None:
    listed = list_bytes(open_row(1, SCREEN))
    project = make_cases_project(tmp_path, listed, cases_key(list_bytes(open_row(1, DEVICE)), covered("C1", CASE_ONE)))
    assert refused(project, tmp_path / "read-back.md") == ["LINT exit=1"]


def test_a_bundle_with_answers_outside_any_git_work_tree_gets_no_read_back(tmp_path: Path) -> None:
    listed = list_bytes(open_row(1, SCREEN))
    project = make_cases_project(tmp_path, listed, cases_key(listed, covered("C1", CASE_ONE)))
    outside = tmp_path / "outside" / "85-9"
    shutil.copytree(project.bundle, outside)
    moved = CasesProject(project.tmp, project.repo, outside, project.base, project.script)
    assert refused(moved, tmp_path / "read-back.md") == ["LINT exit=1"]


@pytest.mark.parametrize(
    "case",
    [
        pytest.param("tests/test_feature.py::test_kept​", id="zero-width-space"),
        pytest.param("tests/test_feature.py::test_kept⁠", id="word-joiner"),
    ],
)
def test_a_covering_case_with_a_character_that_cannot_be_seen_is_refused(tmp_path: Path, case: str) -> None:
    listed = list_bytes(open_row(1, SCREEN), open_row(2, DEVICE))
    answers = cases_key(listed, not_applying("C2", NO_SCREEN), covered("C1", CASE_ONE, case))
    project = make_cases_project(tmp_path, listed, answers, pass_at_base=(case,))
    code_point = f"U+{ord(case[-1]):04X}"
    assert refused(project, tmp_path / "read-back.md") == [f"UNSHOWABLE cases.answers[1].covered_by[1]: {code_point}"]


def test_a_variable_that_points_git_at_another_repository_is_not_followed(tmp_path: Path) -> None:
    listed = list_bytes(open_row(1, SCREEN))
    project = make_cases_project(tmp_path, listed, cases_key(listed, covered("C1", CASE_ONE)))
    other = tmp_path / "other"
    other.mkdir()
    git(other, "init", "-q")
    env = dict(os.environ)
    env["GIT_DIR"] = str(other / ".git")
    block = block_of(shown(project, tmp_path / "read-back.md", env), HEADING, SOURCES)
    assert f"| C1 | {SCREEN} | 涵蓋：S2 {SENTENCE_ONE} |" in block.split("\n"), block


def test_a_repo_given_as_a_folder_of_its_work_tree_reads_the_list_at_the_base(tmp_path: Path) -> None:
    listed = list_bytes(open_row(1, SCREEN))
    project = make_cases_project(tmp_path, listed, cases_key(listed, covered("C1", CASE_ONE)))
    out = tmp_path / "read-back.md"
    args = ["show", "--bundle", str(project.bundle), "--repo", str(project.repo / "doc"), "--out", str(out)]
    result = new_readback(project.script, *args)
    assert result.code == 0, result.explain()
    block = block_of(out.read_bytes(), HEADING, SOURCES)
    assert [line for line in block.split("\n") if line.startswith("| C")] == [f"| C1 | {SCREEN} | 涵蓋：S2 {SENTENCE_ONE} |"]


def test_the_objects_of_another_repository_named_in_the_environment_are_not_read(tmp_path: Path) -> None:
    listed = list_bytes(open_row(1, SCREEN))
    project = make_cases_project(tmp_path, listed, cases_key(listed, covered("C1", CASE_ONE)), lint=STAND_IN_LINT)
    other = tmp_path / "other"
    (other / LEAF).parent.mkdir(parents=True)
    (other / LEAF).write_bytes((project.repo / LEAF).read_bytes())
    (other / LIST_PATH).parent.mkdir(parents=True)
    (other / LIST_PATH).write_bytes(listed)
    git(other, "init", "-q")
    foreign = commit_all(other, "a base that only another repository holds")
    manifest = obj(json.loads((project.bundle / "manifest.json").read_bytes().decode("utf-8")))
    manifest["base"] = foreign
    write_manifest(project.bundle, manifest)
    env = dict(os.environ)
    env["GIT_ALTERNATE_OBJECT_DIRECTORIES"] = str(other / ".git" / "objects")
    out = tmp_path / "read-back.md"
    result = new_readback(project.script, *project.show_args(out), env=env)
    assert result.code == 2, result.explain()
    assert result.raw == b""
    assert not out.exists()


@pytest.mark.parametrize("case", ["unanswered", "closed-row", "unknown-case"])
def test_answers_that_do_not_fit_the_list_are_a_tool_fault_when_the_lint_beside_passes_them(
    tmp_path: Path, case: str
) -> None:
    listed = list_bytes(open_row(1, SCREEN), closed_row(2, TWICE, TWICE_CLOSED), open_row(3, DEVICE))
    if case == "unanswered":
        answers = cases_key(listed, covered("C1", CASE_ONE))
    elif case == "closed-row":
        answers = cases_key(listed, covered("C1", CASE_ONE), covered("C2", CASE_TWO), not_applying("C3", NO_SCREEN))
    else:
        answers = cases_key(listed, covered("C1", "tests/test_feature.py::test_four"), not_applying("C3", NO_SCREEN))
    project = make_cases_project(tmp_path, listed, answers, lint=STAND_IN_LINT)
    out = tmp_path / "read-back.md"
    result = new_readback(project.script, *project.show_args(out))
    assert result.code == 2, result.explain()
    assert result.raw == b""
    assert not out.exists()


def test_the_record_of_a_bundle_with_answers_is_written_from_the_read_back_that_shows_them(tmp_path: Path) -> None:
    listed = four_rows()
    project = make_cases_project(tmp_path, listed, four_answers(listed))
    read_back = tmp_path / "read-back.md"
    shown(project, read_back)
    answer = write_answer(tmp_path / "answer.txt", "A")
    result = new_readback(project.script, *record_args(project, read_back, answer))
    assert result.code == 0, result.explain()
    assert result.lines == [f"RECORD WRITTEN sha256={project.digest()}"]
    record = json.loads(project.record_path.read_bytes().decode("utf-8"))
    assert record == {
        "schema_version": 1,
        "manifest_sha256": project.digest(),
        "owner_answer": {"date": "2026-12-16", "source": SOURCE, "row": ROW_ANSWER, "quote": "A"},
    }


def test_a_read_back_without_the_block_is_refused_for_a_bundle_with_answers(tmp_path: Path) -> None:
    listed = four_rows()
    project = make_cases_project(tmp_path, listed, four_answers(listed))
    read_back = tmp_path / "read-back.md"
    text = shown(project, read_back).decode("utf-8")
    start = text.index(f"## {HEADING}\n")
    end = text.index(f"## {SOURCES}\n")
    read_back.write_bytes((text[:start] + text[end:]).encode("utf-8"))
    answer = write_answer(tmp_path / "answer.txt", "A")
    result = new_readback(project.script, *record_args(project, read_back, answer))
    assert result.code == 1, result.explain()
    assert result.lines == [
        f"READBACK_DIFFERS {read_back}: not the read-back of this manifest",
        "RECORD REFUSED (1)",
    ]
    assert not project.record_path.exists()

