"""Ticket 83 revision11 acceptance: the project's list of cases to test, read at the bundle's base
(reference sections 7.1, 7.3 and 7.4).

Each test writes a git repository with or without the list modules/tickets/CASES.md at its base commit, a
bundle at its place in that repository, and runs the new lint on it as a command line.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest

from spec_bundle_cases_support import (
    LIST_PATH,
    NEW_CASE,
    NEW_LINT,
    REASON,
    answer,
    assert_one,
    assert_only,
    assert_pass,
    bundle_in,
    cases_key,
    closed_row,
    commit_list,
    list_bytes,
    make_bundle,
    make_repo,
    new_lint,
    open_row,
    rewrite,
    unanswered,
)
from spec_bundle_support import commit_all, git, sha256_bytes

THREE_ROWS = list_bytes(open_row(1), open_row(2, "每一種支援的裝置"), closed_row(3))


def test_a_bundle_that_answers_every_open_row_passes(tmp_path: Path) -> None:
    repo, base = make_repo(tmp_path, THREE_ROWS)
    bundle = bundle_in(repo)
    make_bundle(bundle, base, cases_key(THREE_ROWS, answer("C1", NEW_CASE), answer("C2", reason=REASON)))
    assert_pass(new_lint(bundle))


def test_an_open_row_without_an_answer_is_refused_with_its_row_and_what_to_do(tmp_path: Path) -> None:
    repo, base = make_repo(tmp_path, THREE_ROWS)
    bundle = bundle_in(repo)
    make_bundle(bundle, base, cases_key(THREE_ROWS, answer("C1", NEW_CASE)))
    assert_only(new_lint(bundle), unanswered("C2"))


def test_a_bundle_without_the_key_is_refused_for_each_open_row(tmp_path: Path) -> None:
    repo, base = make_repo(tmp_path, THREE_ROWS)
    bundle = bundle_in(repo)
    make_bundle(bundle, base)
    assert_only(new_lint(bundle), unanswered("C1"), unanswered("C2"))


@pytest.mark.parametrize("schema", [1, 2], ids=["schema-1", "schema-2"])
def test_a_bundle_of_an_older_schema_is_refused_for_each_open_row(tmp_path: Path, schema: int) -> None:
    repo, base = make_repo(tmp_path, THREE_ROWS)
    bundle = bundle_in(repo)
    make_bundle(bundle, base, schema=schema)
    assert_only(new_lint(bundle), unanswered("C1"), unanswered("C2"))


def test_a_list_whose_rows_are_all_closed_asks_nothing(tmp_path: Path) -> None:
    listed = list_bytes(closed_row(1))
    repo, base = make_repo(tmp_path, listed)
    bundle = bundle_in(repo)
    make_bundle(bundle, base)
    assert_pass(new_lint(bundle))


def test_a_list_with_no_row_asks_nothing(tmp_path: Path) -> None:
    listed = list_bytes()
    repo, base = make_repo(tmp_path, listed)
    bundle = bundle_in(repo)
    make_bundle(bundle, base)
    assert_pass(new_lint(bundle))


def test_the_list_is_read_at_the_base_and_not_in_the_work_tree(tmp_path: Path) -> None:
    listed = list_bytes(open_row(1))
    repo, base = make_repo(tmp_path, listed)
    bundle = bundle_in(repo)
    make_bundle(bundle, base, cases_key(listed, answer("C1", NEW_CASE)))
    commit_list(repo, list_bytes(open_row(1), open_row(2, "每一種支援的裝置")))
    (repo / LIST_PATH).write_bytes(list_bytes(open_row(1), open_row(2), open_row(3)))
    assert_pass(new_lint(bundle))


def test_a_row_added_after_the_base_is_met_by_a_bundle_given_a_later_base(tmp_path: Path) -> None:
    listed = list_bytes(open_row(1))
    repo, _ = make_repo(tmp_path, listed)
    later_list = list_bytes(open_row(1), open_row(2, "每一種支援的裝置"))
    later = commit_list(repo, later_list)
    bundle = bundle_in(repo)
    make_bundle(bundle, later, cases_key(listed, answer("C1", NEW_CASE)))
    assert_only(
        new_lint(bundle),
        f"CASES_LIST_MISMATCH cases.list_sha256: the list at the base has sha256 {sha256_bytes(later_list)};"
        " to fix: read the list at the base again, answer each of its open rows and write this sha256",
        unanswered("C2"),
    )


def test_answers_to_a_list_that_changed_after_they_were_written_are_refused(tmp_path: Path) -> None:
    older = list_bytes(open_row(1, "數量超過一頁"))
    listed = list_bytes(open_row(1))
    repo, base = make_repo(tmp_path, listed)
    bundle = bundle_in(repo)
    make_bundle(bundle, base, cases_key(older, answer("C1", NEW_CASE)))
    detail = assert_one(new_lint(bundle), "CASES_LIST_MISMATCH", "cases.list_sha256")
    assert detail.startswith(f"the list at the base has sha256 {sha256_bytes(listed)}; to fix: "), detail


def test_a_project_without_a_list_is_refused_nothing(tmp_path: Path) -> None:
    repo, base = make_repo(tmp_path, None)
    bundle = bundle_in(repo)
    make_bundle(bundle, base)
    assert_pass(new_lint(bundle))


def test_answers_to_a_list_that_the_base_does_not_hold_are_refused(tmp_path: Path) -> None:
    repo, base = make_repo(tmp_path, None)
    bundle = bundle_in(repo)
    make_bundle(bundle, base, cases_key(THREE_ROWS, answer("C1", NEW_CASE)))
    assert_only(
        new_lint(bundle),
        f"CASES_LIST_MISMATCH cases: the base holds no list {LIST_PATH}; to fix: remove the key cases",
    )


UNREADABLE: list[tuple[str, bytes, str]] = [
    ("bom", b"\xef\xbb\xbf" + list_bytes(open_row(1)), "a byte-order mark"),
    ("not-utf8", list_bytes(open_row(1)) + b"| \xff |\n", "not UTF-8"),
    ("no-header", "# 要測的情況\n\n沒有表格。\n".encode("utf-8"), "no header row"),
    (
        "wrong-header",
        list_bytes(open_row(1), header="| 編號 | 狀態 | 情況 | 關閉原因 |\n| --- | --- | --- | --- |\n"),
        "line 3: the header is not | id | state | case | closed because |",
    ),
    (
        "no-rule",
        list_bytes(open_row(1), header="| id | state | case | closed because |\n"),
        "line 4: the second table line is not the rule of four cells",
    ),
    (
        "not-four-cells",
        list_bytes() + "| C1 | open | 數量超過一個畫面能顯示的筆數 | | 多一格 |\n".encode("utf-8"),
        "line 5: 5 cells, not 4",
    ),
    ("id-not-in-order", list_bytes(open_row(1), open_row(3)), 'line 6: the id "C3" is not C2'),
    (
        "unknown-state",
        list_bytes(("C1", "opened", "數量超過一個畫面能顯示的筆數", "")),
        'line 5: the state "opened" is neither open nor closed',
    ),
    (
        "open-with-a-reason",
        list_bytes(("C1", "open", "數量超過一個畫面能顯示的筆數", "還沒決定")),
        "line 5: an open row has a reason",
    ),
    (
        "closed-without-a-reason",
        list_bytes(("C1", "closed", "數量超過一個畫面能顯示的筆數", "")),
        "line 5: a closed row has no reason",
    ),
    (
        "case-not-a-plain-sentence",
        list_bytes(open_row(1, "數量 > 一個畫面")),
        "line 5: the case: the text holds the character",
    ),
    (
        "no-first-bar",
        list_bytes(open_row(1)) + "C2 | open | 每一種支援的裝置 | |\n".encode("utf-8"),
        "line 6: a line that holds a bar but does not start with |",
    ),
    (
        "full-width-bars",
        list_bytes(open_row(1)) + "\uff5c C2 \uff5c open \uff5c 每一種支援的裝置 \uff5c \uff5c\n".encode("utf-8"),
        "line 6: a line that holds a bar but does not start with |",
    ),
    (
        "no-last-bar",
        list_bytes() + "| C1 | open | 數量超過一個畫面能顯示的筆數\n".encode("utf-8"),
        "line 5: a table line that does not end with |",
    ),
    (
        "reason-not-a-plain-sentence",
        list_bytes(closed_row(1, reason="這個專案已沒有 <重複送出>")),
        "line 5: the reason: the text holds the character",
    ),
]


@pytest.mark.parametrize(("listed", "start"), [(listed, start) for _, listed, start in UNREADABLE], ids=[name for name, _, _ in UNREADABLE])
def test_an_unreadable_list_refuses_every_bundle_with_one_line(tmp_path: Path, listed: bytes, start: str) -> None:
    repo, base = make_repo(tmp_path, listed)
    bundle = bundle_in(repo)
    make_bundle(bundle, base)
    detail = assert_one(new_lint(bundle), "CASES_LIST_UNREADABLE", LIST_PATH)
    assert detail.startswith(start), detail
    assert detail.endswith(
        "; to fix: correct the list in a new commit and give the bundle that commit or a later one as its base"
    ), detail


def test_a_list_that_is_not_a_file_at_the_base_is_unreadable(tmp_path: Path) -> None:
    repo, _ = make_repo(tmp_path, None)
    oid = subprocess.run(
        ["git", "hash-object", "-w", "--stdin"], cwd=repo, input=b"elsewhere.md", capture_output=True, check=True
    ).stdout.decode("ascii").strip()
    git(repo, "update-index", "--add", "--cacheinfo", f"120000,{oid},{LIST_PATH}")
    git(repo, "commit", "-q", "-m", "a link at the list's place")
    base = git(repo, "rev-parse", "HEAD")
    bundle = bundle_in(repo)
    make_bundle(bundle, base)
    detail = assert_one(new_lint(bundle), "CASES_LIST_UNREADABLE", LIST_PATH)
    assert detail.startswith("not a file at the base (mode 120000); to fix: "), detail


def test_a_list_whose_name_differs_only_in_case_is_unreadable(tmp_path: Path) -> None:
    repo, _ = make_repo(tmp_path, None)
    named = repo / "modules" / "tickets" / "cases.md"
    named.parent.mkdir(parents=True)
    named.write_bytes(list_bytes(open_row(1)))
    base = commit_all(repo, "a list under another name")
    bundle = bundle_in(repo)
    make_bundle(bundle, base)
    detail = assert_one(new_lint(bundle), "CASES_LIST_UNREADABLE", LIST_PATH)
    assert detail.startswith("named cases.md, not CASES.md; to fix: "), detail


def test_a_variable_that_points_git_at_another_repository_is_not_followed(tmp_path: Path) -> None:
    other, _ = make_repo(tmp_path / "other", list_bytes(open_row(1)))
    repo, base = make_repo(tmp_path / "mine", None)
    bundle = bundle_in(repo)
    make_bundle(bundle, base)
    assert NEW_LINT.is_file(), f"the new lint does not exist: {NEW_LINT}"
    completed = subprocess.run(
        [sys.executable, "-I", "-X", "utf8", str(NEW_LINT), str(bundle)],
        capture_output=True,
        check=False,
        env={**os.environ, "GIT_DIR": str(other / ".git")},
    )
    output = completed.stdout.decode("utf-8", errors="backslashreplace").replace("\r\n", "\n")
    assert completed.returncode == 0, output + completed.stderr.decode("utf-8", errors="backslashreplace")
    assert output == "LINT PASS\n", output


def test_a_bundle_outside_any_git_work_tree_is_not_compared(tmp_path: Path) -> None:
    bundle = tmp_path / "bundle"
    make_bundle(bundle, "1234567890abcdef1234567890abcdef12345678")
    assert_pass(new_lint(bundle))
    rewrite(bundle, cases=cases_key(THREE_ROWS, answer("C1", NEW_CASE)))
    assert_only(
        new_lint(bundle),
        "CASES_LIST_UNREADABLE cases: the bundle directory is in no git work tree, so the list at the base cannot"
        " be read; to fix: lint the bundle at its place in the repository",
    )


def test_a_base_that_is_not_a_commit_of_the_repository_is_refused(tmp_path: Path) -> None:
    repo, _ = make_repo(tmp_path, None)
    bundle = bundle_in(repo)
    missing = "1234567890abcdef1234567890abcdef12345678"
    make_bundle(bundle, missing)
    assert_only(
        new_lint(bundle),
        f"CASES_LIST_UNREADABLE base: {missing} is not a commit of the repository that holds the bundle;"
        " to fix: give a base that is a commit of that repository",
    )


def test_a_bundle_in_a_linked_worktree_finds_the_list_of_its_repository(tmp_path: Path) -> None:
    repo, base = make_repo(tmp_path, THREE_ROWS)
    linked = tmp_path / "linked"
    git(repo, "worktree", "add", "-q", "--detach", str(linked), base)
    assert (linked / ".git").is_file()
    bundle = bundle_in(linked)
    make_bundle(bundle, base)
    assert_only(new_lint(bundle), unanswered("C1"), unanswered("C2"))


def test_a_git_that_cannot_read_the_repository_is_a_fault(tmp_path: Path) -> None:
    project = tmp_path / "project"
    project.mkdir()
    (project / ".git").write_bytes(b"gitdir: nowhere\n")
    bundle = bundle_in(project)
    make_bundle(bundle, "1234567890abcdef1234567890abcdef12345678")
    result = new_lint(bundle)
    assert result.code == 2, result.stdout + result.stderr
    assert result.stdout == "", result.stdout
    assert result.stderr != ""


def test_a_row_added_and_committed_is_asked_of_the_next_bundle_only(tmp_path: Path) -> None:
    listed = list_bytes(open_row(1))
    repo, base = make_repo(tmp_path, listed)
    confirmed = bundle_in(repo)
    make_bundle(confirmed, base, cases_key(listed, answer("C1", NEW_CASE)))
    grown = list_bytes(open_row(1), open_row(2, "同一個動作連做兩次"))
    later = commit_list(repo, grown)
    assert_pass(new_lint(confirmed))
    following = repo / "doc/handoffs/2026/feature/bundle/8-1"
    make_bundle(following, later, cases_key(grown, answer("C1", NEW_CASE)))
    assert_only(new_lint(following), unanswered("C2"))
    rewrite(following, cases=cases_key(grown, answer("C1", NEW_CASE), answer("C2", reason=REASON)))
    assert_pass(new_lint(following))
