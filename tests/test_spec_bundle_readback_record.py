"""Ticket 85 acceptance: `record` writes the confirmation record of spec-bundle.md section 6 from the owner's
answer (reference spec-bundle-readback.md, sections 5 and 6).

The record names the sha256 of the manifest's bytes, quotes the answer byte for byte from a file, and is written
only when a read-back of the same manifest was made, the source holds the row, and no record is there yet. The
read-back it makes again follows the same rule of language as `show`. The script judges no answer. The read-back
script and the runner are called as command lines.
"""

from __future__ import annotations

import json
import shutil
from pathlib import Path

import pytest

from spec_bundle_readback_support import (
    BRANCH,
    BUNDLE_83_4,
    LEAF,
    RECORD_83_4,
    REPO_ROOT,
    ROW_ANSWER,
    SOURCE,
    Project,
    make_project,
    obj,
    read_manifest,
    readback,
    record_args,
    runner,
    show_ok,
    text,
    write_answer,
    write_manifest,
)


def recorded(project: Project, quote: str = "1A") -> dict[str, object]:
    """Make the read-back, record `quote`, and return the record as JSON; both commands must pass."""
    read_back = project.tmp / "read-back.md"
    show_ok(project, read_back)
    answer = write_answer(project.tmp / "answer.txt", quote)
    result = readback(*record_args(project, read_back, answer))
    assert result.code == 0, result.explain()
    assert result.lines == [f"RECORD WRITTEN sha256={project.digest()}"]
    loaded: object = json.loads(project.record_path.read_bytes().decode("utf-8"))
    return obj(loaded)


def refused(result_lines: list[str], code: int) -> list[str]:
    """The defect lines of a refused `record`, whose last line counts them."""
    assert code == 1, "\n".join(result_lines)
    assert result_lines[-1] == f"RECORD REFUSED ({len(result_lines) - 1})", "\n".join(result_lines)
    return result_lines[:-1]


def test_the_record_of_bundle_83_4_is_written_again_byte_for_byte(tmp_path: Path) -> None:
    bundle = tmp_path / "83-4"
    shutil.copytree(BUNDLE_83_4, bundle)
    read_back = tmp_path / "read-back-83-4.md"
    made = readback("show", "--bundle", str(bundle), "--repo", str(REPO_ROOT), "--out", str(read_back))
    assert made.code == 0, made.explain()
    answer = obj(obj(json.loads(RECORD_83_4.read_bytes().decode("utf-8")))["owner_answer"])
    answer_file = write_answer(tmp_path / "answer.txt", text(answer["quote"]))
    result = readback(
        "record",
        "--bundle",
        str(bundle),
        "--repo",
        str(REPO_ROOT),
        "--read-back",
        str(read_back),
        "--answer",
        str(answer_file),
        "--date",
        text(answer["date"]),
        "--source",
        text(answer["source"]),
        "--row",
        text(answer["row"]),
    )
    assert result.code == 0, result.explain()
    assert (tmp_path / "83-4.confirmation.json").read_bytes() == RECORD_83_4.read_bytes()


def test_the_runner_reads_the_written_record_as_the_confirmation_of_the_bundle(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    recorded(project)
    out = tmp_path / "out"
    result = runner("check", "--bundle", str(project.bundle), "--worktree", str(project.repo), "--out", str(out))
    assert result.code == 0, result.explain()
    lines = (out / "CHECK.txt").read_bytes().decode("utf-8").split("\n")
    assert lines[:5] == [
        f"HEAD OK {project.base}",
        f"BRANCH OK {BRANCH}",
        "STATUS CLEAN",
        f"CONFIRMATION OK {project.digest()}",
        "EFFORT NOT_CHECKED",
    ]
    confirmed = project.digest()
    manifest = read_manifest(project.bundle)
    manifest["not_built"] = ["這次不做第四件事，也不做第五件事。", "這次不發布新版本。"]
    write_manifest(project.bundle, manifest)
    changed = tmp_path / "out-changed"
    again = runner("check", "--bundle", str(project.bundle), "--worktree", str(project.repo), "--out", str(changed))
    assert again.code == 1, again.explain()
    lines = (changed / "CHECK.txt").read_bytes().decode("utf-8").split("\n")
    assert lines[3] == f"CONFIRMATION MISMATCH {confirmed} manifest={project.digest()}"


def test_an_answer_with_line_breaks_and_shell_characters_is_recorded_byte_for_byte(tmp_path: Path) -> None:
    quote = "1A\n2A\n\n\n2 有一個問題 | \"引號\" 'x' $HOME %PATH% `ls` !! \\n ~ & 結尾"
    project = make_project(tmp_path)
    record = recorded(project, quote)
    assert record == {
        "schema_version": 1,
        "manifest_sha256": project.digest(),
        "owner_answer": {"date": "2026-12-16", "source": SOURCE, "row": ROW_ANSWER, "quote": quote},
    }


def test_any_answer_is_recorded_without_being_judged(tmp_path: Path) -> None:
    quote = "不要，第 2 點先改"
    record = recorded(make_project(tmp_path), quote)
    assert obj(record["owner_answer"])["quote"] == quote


def test_an_existing_record_is_not_replaced(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    read_back = tmp_path / "read-back.md"
    show_ok(project, read_back)
    project.record_path.write_bytes(b"kept\n")
    answer = write_answer(tmp_path / "answer.txt", "1A")
    result = readback(*record_args(project, read_back, answer))
    lines = refused(result.lines, result.code)
    assert len(lines) == 1 and lines[0].startswith("RECORD_EXISTS "), result.stdout
    assert project.record_path.read_bytes() == b"kept\n"


def test_a_read_back_made_from_another_manifest_is_refused(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    read_back = tmp_path / "read-back.md"
    show_ok(project, read_back)
    manifest = read_manifest(project.bundle)
    manifest["not_built"] = ["這次不做第四件事，也不做第五件事。", "這次不發布新版本。"]
    write_manifest(project.bundle, manifest)
    answer = write_answer(tmp_path / "answer.txt", "1A")
    result = readback(*record_args(project, read_back, answer))
    assert refused(result.lines, result.code) == [
        f"READBACK_DIFFERS {read_back}: not the read-back of this manifest"
    ]
    assert not project.record_path.exists()


def test_a_read_back_that_was_not_made_is_refused(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    read_back = tmp_path / "never-made.md"
    answer = write_answer(tmp_path / "answer.txt", "1A")
    result = readback(*record_args(project, read_back, answer))
    assert refused(result.lines, result.code) == [f"READBACK_MISSING {read_back}"]
    assert not project.record_path.exists()


@pytest.mark.parametrize(
    ("data", "reason"),
    [
        pytest.param(b"\xef\xbb\xbf1A", "a byte-order mark", id="byte-order-mark"),
        pytest.param(b"1A\r\n2A", "a carriage return", id="carriage-return"),
        pytest.param(b"1A\n", "it ends with a line break", id="final-line-break"),
        pytest.param(b" \n ", "blank", id="blank"),
        pytest.param(b"1A \xe7\x8b", "not UTF-8", id="not-utf8"),
    ],
)
def test_an_answer_file_that_would_change_the_quotation_is_refused(tmp_path: Path, data: bytes, reason: str) -> None:
    project = make_project(tmp_path)
    read_back = tmp_path / "read-back.md"
    show_ok(project, read_back)
    answer = tmp_path / "answer.txt"
    answer.write_bytes(data)
    result = readback(*record_args(project, read_back, answer))
    assert refused(result.lines, result.code) == [f"ANSWER_INVALID {answer}: {reason}"]
    assert not project.record_path.exists()


@pytest.mark.parametrize("date", [pytest.param("2026-02-30", id="no-such-day"), pytest.param("2026-2-3", id="short-form")])
def test_a_date_that_is_not_a_day_of_the_form_yyyy_mm_dd_is_refused(tmp_path: Path, date: str) -> None:
    project = make_project(tmp_path)
    read_back = tmp_path / "read-back.md"
    show_ok(project, read_back)
    answer = write_answer(tmp_path / "answer.txt", "1A")
    result = readback(*record_args(project, read_back, answer, date=date))
    assert refused(result.lines, result.code) == [f"DATE_INVALID {date}"]
    assert not project.record_path.exists()


@pytest.mark.parametrize(
    "source",
    [
        pytest.param("/doc/requirement.md", id="leading-slash"),
        pytest.param("doc/../doc/requirement.md", id="parent-segment"),
        pytest.param("-doc/requirement.md", id="leading-dash"),
        pytest.param("doc\\requirement.md", id="backslash"),
    ],
)
def test_a_source_that_is_not_a_repository_path_is_refused(tmp_path: Path, source: str) -> None:
    project = make_project(tmp_path)
    read_back = tmp_path / "read-back.md"
    show_ok(project, read_back)
    answer = write_answer(tmp_path / "answer.txt", "1A")
    result = readback(*record_args(project, read_back, answer, source=source))
    lines = refused(result.lines, result.code)
    assert len(lines) == 1 and lines[0].startswith(f"SOURCE_INVALID {source}: "), result.stdout
    assert not project.record_path.exists()


def test_a_source_that_names_no_file_is_refused(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    read_back = tmp_path / "read-back.md"
    show_ok(project, read_back)
    answer = write_answer(tmp_path / "answer.txt", "1A")
    result = readback(*record_args(project, read_back, answer, source="doc/other.md"))
    assert refused(result.lines, result.code) == ["SOURCE_MISSING doc/other.md"]
    assert not project.record_path.exists()


@pytest.mark.parametrize(
    "row",
    [
        pytest.param('The owner answered "1A".', id="a-later-cell"),
        pytest.param("Owner decisions 2026-12-16", id="part-of-a-first-cell"),
        pytest.param("Owner decisions 2026-12-17 (another)", id="not-in-the-source"),
    ],
)
def test_a_row_that_is_not_the_first_cell_of_a_row_of_the_source_is_refused(tmp_path: Path, row: str) -> None:
    project = make_project(tmp_path)
    read_back = tmp_path / "read-back.md"
    show_ok(project, read_back)
    answer = write_answer(tmp_path / "answer.txt", "1A")
    result = readback(*record_args(project, read_back, answer, row=row))
    assert refused(result.lines, result.code) == [f"ROW_NOT_FOUND {SOURCE}"]
    assert not project.record_path.exists()


def test_every_defect_is_listed_and_nothing_is_written(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    read_back = tmp_path / "never-made.md"
    answer = write_answer(tmp_path / "answer.txt", "1A\n")
    result = readback(*record_args(project, read_back, answer, date="2026-13-01", source="doc/other.md"))
    assert refused(result.lines, result.code) == [
        f"READBACK_MISSING {read_back}",
        f"ANSWER_INVALID {answer}: it ends with a line break",
        "DATE_INVALID 2026-13-01",
        "SOURCE_MISSING doc/other.md",
    ]
    assert not project.record_path.exists()


def test_a_bundle_whose_read_back_is_refused_gets_no_record(tmp_path: Path) -> None:
    project = make_project(tmp_path, state_cell="`INTEGRATED`")
    read_back = tmp_path / "read-back.md"
    read_back.write_bytes(b"a read-back made by hand\n")
    answer = write_answer(tmp_path / "answer.txt", "1A")
    result = readback(*record_args(project, read_back, answer, date="2026-13-01"))
    assert refused(result.lines, result.code) == [
        f"OWNERSHIP_UNSAID {LEAF}: the state is INTEGRATED",
        "DATE_INVALID 2026-13-01",
    ]
    assert not project.record_path.exists()


def test_an_english_bundle_gets_its_record_from_the_read_back_in_english_words(tmp_path: Path) -> None:
    project = make_project(tmp_path, language="en")
    record = recorded(project)
    assert record["manifest_sha256"] == project.digest()
    assert (tmp_path / "read-back.md").read_bytes().startswith(b"# Read-back of ticket 85, revision 2\n")


def test_a_read_back_in_english_words_for_a_bundle_in_traditional_chinese_is_refused(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    made = show_ok(project, tmp_path / "made.md").decode("utf-8")
    # The read-back of this very manifest with only the fixed words in English (reference section 3):
    # the digest, the base, the tag and every entry are those of the manifest.
    english = [
        ("# 票 85 第 2 版的讀回\n", "# Read-back of ticket 85, revision 2\n"),
        (f"- 票: {LEAF}，第 2 版\n", f"- ticket: {LEAF}, revision 2\n"),
        (
            "- 是新票還是舊票: 新票（基準提交裡票的狀態列寫 PLANNED，沒有重開註記）\n",
            "- ownership: a new ticket (the 狀態 row at the base: PLANNED, no reopening)\n",
        ),
        ("- 規格包清單的指紋（sha256）: ", "- manifest sha256: "),
        ("- 基準提交: ", "- base: "),
        (
            "- 席位: 角色 implementation-standard，模型 model-a，強度 high\n",
            "- seat: profile implementation-standard, model model-a, effort high\n",
        ),
        (
            "- 強度檢查: 沒有：沒有程式檢查席位實際用的強度\n",
            "- effort check: none: no program checks the effort the seat runs on\n",
        ),
        ("- 句子的語言: ", "- sentence language: "),
        (
            "- 列數: 你的原話 2 列（W），會做的事 3 列（S），不做的事 2 列（N），各照規格包清單裡的順序\n",
            "- rows: 2 of the owner's words (W), 3 of what will be built (S), 2 of what will not be built (N), "
            "each list in the order of the manifest\n",
        ),
        (
            "| # | 你的原話 | 會做的事 | 不做的事 |\n",
            "| # | The owner's words | What will be built | What will not be built |\n",
        ),
        (
            "每一列只放一項：列的位置不表示哪一句對應你的哪一句原話。\n",
            "Each row holds one entry: the place of a row does not pair a sentence with any of the owner's words.\n",
        ),
        ("## 每一列的出處\n", "## Where each row comes from\n"),
        (
            "你對這份讀回的任何回覆，都會一字不改地記成你的確認。\n",
            "Any reply you give to this read-back will be recorded word for word as your confirmation.\n",
        ),
    ]
    for chinese, words in english:
        assert made.count(chinese) == 1, chinese
        made = made.replace(chinese, words)
    read_back = tmp_path / "read-back.md"
    read_back.write_bytes(made.encode("utf-8"))
    answer = write_answer(tmp_path / "answer.txt", "1A")
    result = readback(*record_args(project, read_back, answer))
    assert refused(result.lines, result.code) == [
        f"READBACK_DIFFERS {read_back}: not the read-back of this manifest"
    ]
    assert not project.record_path.exists()


def test_a_bundle_in_another_language_gets_no_record(tmp_path: Path) -> None:
    project = make_project(tmp_path, language="ja")
    read_back = tmp_path / "read-back.md"
    read_back.write_bytes(b"a read-back made by hand\n")
    answer = write_answer(tmp_path / "answer.txt", "1A")
    result = readback(*record_args(project, read_back, answer))
    assert refused(result.lines, result.code) == ["LANGUAGE_UNSUPPORTED ja"]
    assert not project.record_path.exists()


def test_a_record_command_without_its_answer_is_a_usage_error(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    read_back = tmp_path / "read-back.md"
    show_ok(project, read_back)
    args = record_args(project, read_back, tmp_path / "answer.txt")
    at = args.index("--answer")
    result = readback(*args[:at], *args[at + 2 :])
    assert result.code == 3, result.explain()
    assert result.raw == b""
    assert not project.record_path.exists()


def test_a_read_back_without_its_line_on_replies_is_refused(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    made = show_ok(project, tmp_path / "made.md")
    # The read-back of this very manifest without its last line and the empty line before it (reference section 3).
    line = "\n你對這份讀回的任何回覆，都會一字不改地記成你的確認。\n".encode("utf-8")
    assert made.endswith(b"```\n" + line)
    read_back = tmp_path / "read-back.md"
    read_back.write_bytes(made[: -len(line)])
    answer = write_answer(tmp_path / "answer.txt", "1A")
    result = readback(*record_args(project, read_back, answer))
    assert refused(result.lines, result.code) == [
        f"READBACK_DIFFERS {read_back}: not the read-back of this manifest"
    ]
    assert not project.record_path.exists()
