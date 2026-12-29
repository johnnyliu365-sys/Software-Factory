"""The cases of the mark of ticket 93, kept for its reopening (seat D93-2, the cut of finding S93R1-01).

This is a plain file, not a test file of any bundle and not installed anywhere. It holds, as they stood after the exact fixes of
the rule-only review RR93-1 (bundle 93-1 at f6c02d9882511c8485118faead7349632cab53af):

- part 1, nine whole cases of tests/test_baseline_mark_and_gate.py that are the mark's alone;
- part 2, two cases of that file whose gate half revision02 keeps and whose mark half is the reopening's, each whole as it stood;
- part 3, two cases of tests/test_baseline_build_and_check.py whose mark line revision02 removed, each whole as it stood.

Parts 2 and 3 replace, at the reopening, the cases revision02 holds under the same name or under the renamed
test_bound_at_gits_hook_a_commit_that_breaks_a_row_does_not_land. The helper parts that only these cases use are in
support_parts.py beside this file. The imports below are those the cases need once those parts are back in
tests/baseline_support.py.
"""

from __future__ import annotations

import hashlib
from pathlib import Path

from baseline_support import (
    ABORTED,
    BASELINE,
    BUILD_NEXT,
    FIX,
    MARK_MISSING_LINE,
    THREE_ROWS,
    Project,
    break_hello,
    built_project,
    make_project,
    own_terminal_line,
    row_digest,
)

ZERO = "0" * 40


# Part 1: the cases of the mark alone (tests/test_baseline_mark_and_gate.py).


def test_the_owner_sets_the_mark_after_the_baseline_passes(tmp_path: Path) -> None:
    project = built_project(tmp_path, marked=False)
    head = project.tip()
    result = project.mark()
    assert result.code == 0, result.text()
    assert result.lines == [f"MARK SET last-good/1 {head}", "next: push the mark yourself: git push origin last-good/1"]
    assert project.git("cat-file", "-t", "refs/tags/last-good/1").strip() == "tag"
    assert project.tip("last-good/1^{commit}") == head
    digest = hashlib.sha256((project.path / BASELINE).read_bytes()).hexdigest()
    message = project.git("tag", "-l", "--format=%(contents)", "last-good/1")
    assert message.splitlines()[:4] == ["last good version", "", f"baseline sha256:{digest}", "rows 3"]
    again = project.mark()
    assert again.lines == [f"MARK KEPT last-good/1 {head}"], again.text()
    project.write("README.md", "# A project\n\nMore words.\n")
    project.commit_all("words")
    moved = project.mark()
    assert moved.code == 0, moved.text()
    assert moved.lines[0] == f"MARK SET last-good/2 {project.tip()}"
    assert project.tip("last-good/1^{commit}") == head, "a mark that was set is never moved"


def test_mark_is_refused_in_an_agents_shell(tmp_path: Path) -> None:
    project = built_project(tmp_path, marked=False)
    result = project.mark(agent=True)
    assert result.code == 1, result.text()
    assert result.lines == [
        "REFUSED AGENT_SHELL mark: the owner's own command; run it in your own terminal",
        own_terminal_line(project, "mark"),
    ]
    assert project.git("tag", "-l").strip() == ""


def test_mark_is_refused_when_a_row_differs_or_the_work_tree_has_changes(tmp_path: Path) -> None:
    project = built_project(tmp_path, marked=False)
    break_hello(project)
    dirty = project.mark()
    assert dirty.code == 1 and dirty.lines == ["REFUSED DIRTY 1: commit or stash every change first"], dirty.text()
    project.commit_all("broken greeting")
    failing = project.mark()
    assert failing.code == 1, failing.text()
    assert failing.lines[0] == "DIFFERS hello"
    assert failing.lines[-1] == "REFUSED BASELINE_FAILS (1 of 3)"
    assert project.git("tag", "-l").strip() == ""


def test_check_prints_the_mark_or_says_that_there_is_none(tmp_path: Path) -> None:
    project = built_project(tmp_path, marked=False)
    assert project.check().lines[0] == MARK_MISSING_LINE
    assert project.mark().code == 0
    first = project.check().lines[0]
    assert first.startswith(f"MARK last-good/1 {project.tip()} tagged "), first


def test_a_project_without_a_mark_is_refused_at_every_commit_but_the_first_baseline_commit(tmp_path: Path) -> None:
    project = built_project(tmp_path, marked=False)
    first = project.gate()
    assert first.code == 0 and first.lines == ["GATE PASS 3"], first.text()
    project.write("README.md", "# A project\n\nMore words.\n")
    project.commit_all("words")
    result = project.gate(agent=True)
    assert result.code == 1, result.text()
    assert result.lines == ["GATE REFUSED (1)", MARK_MISSING_LINE, FIX["MARK_MISSING"]]


def test_a_mark_that_mark_did_not_make_is_invalid(tmp_path: Path) -> None:
    project = built_project(tmp_path)
    project.write("README.md", "# A project\n\nMore words.\n")
    project.commit_all("words")
    project.git("tag", "last-good/2")
    plain = project.gate()
    assert plain.code == 1, plain.text()
    assert plain.lines[1] == "MARK_INVALID last-good/2: not an annotated tag that baseline.py mark makes"
    assert plain.lines[-1] == FIX["MARK_INVALID"]
    project.git("tag", "-d", "last-good/2")
    project.git("tag", "-a", "-m", "last good version\n\nbaseline sha256:" + "0" * 64 + "\nrows 3\n", "last-good/3")
    forged = project.gate()
    assert forged.code == 1, forged.text()
    assert forged.lines[1] == f"MARK_INVALID last-good/3: its baseline digest does not match {BASELINE} at its commit"


def test_guard_refuses_an_agents_change_of_a_mark_and_passes_the_owners(tmp_path: Path) -> None:
    project = built_project(tmp_path)
    head = project.tip()
    tag = project.tip("refs/tags/last-good/1")
    lines = (
        f"{ZERO} {head} refs/tags/last-good/2\n"
        f"{tag} {head} refs/tags/last-good/1\n"
        f"{tag} {ZERO} refs/tags/last-good/1\n"
        f"{ZERO} {head} refs/tags/release-1\n"
        f"{head} {head} refs/tags/last-good/1\n"
        f"{ZERO} {head} refs/heads/feature\n"
    )
    agent = project.guard(lines, agent=True)
    assert agent.code == 1, agent.text()
    assert agent.lines == [
        "GUARD REFUSED (3)",
        "MARK_BY_AGENT refs/tags/last-good/2: an agent does not set, move or delete the mark",
        "MARK_BY_AGENT refs/tags/last-good/1: an agent does not set, move or delete the mark",
        "MARK_BY_AGENT refs/tags/last-good/1: an agent does not set, move or delete the mark",
        "fix: only the owner sets the mark, with baseline.py mark in the owner's own terminal",
    ]
    owner = project.guard(lines)
    assert owner.code == 0 and owner.lines == ["GUARD PASS 3"], owner.text()


def test_guard_refuses_a_line_of_another_form_as_a_fault(tmp_path: Path) -> None:
    project = built_project(tmp_path)
    result = project.guard("one-field-only\n", agent=True)
    assert result.code == 2, result.text()
    assert result.stdout == ""


def test_at_gits_hook_an_agents_deletion_of_a_mark_is_refused_and_its_fetch_of_the_owners_mark_is_not(tmp_path: Path) -> None:
    owner = built_project(tmp_path)
    remote = tmp_path / "remote.git"
    owner.git("-c", "init.defaultBranch=main", "init", "-q", "--bare", str(remote))
    owner.git("remote", "add", "origin", remote.as_uri())
    owner.git("push", "-q", "origin", "main", "last-good/1")
    clone_path = tmp_path / "agent-clone"
    owner.git("clone", "-q", remote.as_uri(), str(clone_path))
    agent = Project(clone_path, owner.sandbox)
    agent.hook_on()
    deleted = agent.git_result("tag", "-d", "last-good/1", env=agent.sandbox.agent)
    assert deleted.code != 0, deleted.text()
    assert "MARK_BY_AGENT refs/tags/last-good/1: an agent does not set, move or delete the mark" in deleted.all_lines
    assert agent.git("tag", "-l").split() == ["last-good/1"]
    owner.write("README.md", "# A project\n\nMore words.\n")
    owner.commit_all("words")
    assert owner.mark().code == 0
    owner.git("push", "-q", "origin", "main", "last-good/2")
    fetched = agent.git_result("fetch", "-q", "origin", env=agent.sandbox.agent)
    assert fetched.code == 0, fetched.text()
    assert agent.git("tag", "-l").split() == ["last-good/1", "last-good/2"]
    assert agent.tip("refs/remotes/origin/main") == owner.tip()


# Part 2: whole as they stood; revision02 keeps the gate half of the first and the commit half of the second
# (tests/test_baseline_mark_and_gate.py).


def test_a_project_that_has_not_turned_it_on_is_refused_nothing_and_told_nothing(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    project.git("tag", "last-good/1")
    gate = project.gate(agent=True, all_rows=True)
    assert (gate.code, gate.stdout) == (0, ""), gate.text()
    line = f"{ZERO} {project.tip()} refs/tags/last-good/2\n"
    guard = project.guard(line, agent=True)
    assert (guard.code, guard.stdout) == (0, ""), guard.text()


def test_bound_at_gits_hook_a_commit_that_breaks_a_row_and_an_agents_mark_do_not_land(tmp_path: Path) -> None:
    project = built_project(tmp_path)
    project.hook_on()
    before = project.tip()
    break_hello(project)
    project.git("add", "-A")
    refused = project.git_result("commit", "-q", "--no-verify", "-m", "an agent's fix", env=project.sandbox.agent)
    assert refused.code == 128, refused.text()
    assert "DIFFERS hello" in refused.all_lines and ABORTED in refused.all_lines
    assert project.tip() == before, "the branch did not move"
    project.git("reset", "-q", "--hard")
    tag = project.git_result("tag", "-a", "-m", "mine", "last-good/2", env=project.sandbox.agent)
    assert tag.code == 128, tag.text()
    assert "MARK_BY_AGENT refs/tags/last-good/2: an agent does not set, move or delete the mark" in tag.all_lines
    assert project.git("tag", "-l").split() == ["last-good/1"]
    project.write("README.md", "# A project\n\nMore words.\n")
    assert project.commit_all("words", env=project.sandbox.agent).code == 0
    marked = project.mark()
    assert marked.code == 0, marked.text()
    assert project.git("tag", "-l").split() == ["last-good/1", "last-good/2"]


# Part 3: whole as they stood; revision02 removed the line `assert checked.lines[0] == MARK_MISSING_LINE` of the first
# and the call `project.mark()` of the second (tests/test_baseline_build_and_check.py).


def test_build_writes_each_rows_value_and_digest_and_check_passes(tmp_path: Path) -> None:
    project = make_project(tmp_path, rows=THREE_ROWS)
    result = project.build()
    assert result.code == 0, result.text()
    assert result.lines == [
        "NEW hello",
        "  + exit=0",
        "  + hello, world",
        "NEW sum",
        "  + exit=0",
        "  + 5",
        "NEW missing",
        "  + exit=4",
        "  + no such invoice",
        f"WROTE {BASELINE}",
        BUILD_NEXT,
        "BUILD DONE 3",
    ]
    assert project.expected_of("hello") == {"exit": 0, "lines": ["hello, world"], "sha256": row_digest(0, ["hello, world"])}
    assert project.expected_of("missing") == {"exit": 4, "lines": ["no such invoice"], "sha256": row_digest(4, ["no such invoice"])}
    assert project.git("status", "--porcelain").splitlines() == [f" M {BASELINE}"], "build stages and commits nothing"
    project.commit_all("baseline")
    checked = project.check()
    assert checked.code == 0, checked.text()
    assert checked.lines[0] == MARK_MISSING_LINE
    assert checked.lines[-1] == "BASELINE PASS 3"


def test_a_project_without_the_file_is_told_not_on_by_the_commands_a_person_runs(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    line = f"REFUSED NOT_ON {BASELINE} is missing: write its rows first (baseline reference, section 2)"
    for result in (project.build(), project.check(), project.mark()):
        assert result.code == 1, result.text()
        assert result.lines == [line]
