"""Acceptance tests of ticket 93: the mark, gate and guard (reference sections 7 to 10)."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

from baseline_support import (
    ABORTED,
    BASELINE,
    FIX,
    MARK_MISSING_LINE,
    THREE_ROWS,
    Project,
    app_row,
    break_hello,
    built_project,
    make_project,
    own_terminal_line,
    refusal,
    rows_text,
)

ZERO = "0" * 40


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


def test_gate_refuses_a_commit_that_breaks_a_row_with_the_row_what_was_expected_what_came_and_the_fix(tmp_path: Path) -> None:
    project = built_project(tmp_path)
    break_hello(project)
    project.commit_all("an agent's fix of something else")
    result = project.gate(agent=True)
    assert result.code == 1, result.text()
    assert result.lines == [
        "GATE REFUSED (1)",
        "DIFFERS hello",
        "  - exit=0",
        "  - hello, world",
        "  + exit=0",
        "  + Hello, World!",
        FIX["DIFFERS"],
    ]


def test_gate_passes_a_commit_that_keeps_every_row(tmp_path: Path) -> None:
    project = built_project(tmp_path)
    project.write("README.md", "# A project\n\nNothing a user runs changes.\n")
    project.commit_all("words")
    result = project.gate(agent=True)
    assert result.code == 0, result.text()
    assert result.lines == ["GATE PASS 3"]


def test_a_baseline_change_beside_other_paths_is_refused(tmp_path: Path) -> None:
    project = built_project(tmp_path)
    project.write(BASELINE, rows_text([*THREE_ROWS, app_row("sum-two", "sum", "1", "1")]))
    project.write("README.md", "# A project\n\nA new row.\n")
    project.commit_all("rows and words")
    result = project.gate()
    assert result.code == 1, result.text()
    assert refusal(result)[:2] == ["GATE REFUSED (1)", f"BASELINE_WITH_OTHER_PATHS {project.tip()}: 1 other paths"]
    assert refusal(result)[-1] == FIX["BASELINE_WITH_OTHER_PATHS"]
    # A replace ref that gives the parent the new README makes the commit look like the baseline file alone.
    parent = project.tip("HEAD~1")
    project.git("read-tree", "HEAD")
    project.git("update-index", "--cacheinfo", f"100644,{project.tip('HEAD~1:' + BASELINE)},{BASELINE}")
    fake = project.git("commit-tree", project.git("write-tree").strip(), "-p", project.tip("HEAD~2"), "-m", "fake").strip()
    project.git("read-tree", "HEAD")
    project.git("replace", parent, fake)
    replaced = project.gate()
    assert refusal(replaced)[:2] == ["GATE REFUSED (1)", f"BASELINE_WITH_OTHER_PATHS {project.tip()}: 1 other paths"], replaced.text()


def test_a_baseline_change_in_an_agents_shell_is_refused_and_the_owners_passes(tmp_path: Path) -> None:
    project = built_project(tmp_path)
    project.write(BASELINE, project.read_text(BASELINE).replace('"seconds": 1', '"seconds": 2', 1))
    project.commit_all("longer limit")
    agent = project.gate(agent=True)
    assert agent.code == 1, agent.text()
    assert agent.lines == [
        "GATE REFUSED (1)",
        f"BASELINE_BY_AGENT {project.tip()}: {BASELINE} changes in an agent's shell",
        FIX["BASELINE_BY_AGENT"],
    ]
    owner = project.gate()
    assert owner.code == 0, owner.text()
    assert owner.lines[-1] == "GATE PASS 3"


def test_an_agents_pull_of_the_owners_baseline_commit_is_not_refused(tmp_path: Path) -> None:
    project = built_project(tmp_path)
    project.write(BASELINE, project.read_text(BASELINE).replace('"seconds": 1', '"seconds": 2', 1))
    project.commit_all("the owner's commit, pushed and fetched")
    project.git("update-ref", "refs/remotes/origin/main", project.tip())
    result = project.gate(agent=True)
    assert result.code == 0, result.text()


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


def test_a_slow_baseline_is_deferred_at_the_commit_and_run_with_all_rows(tmp_path: Path) -> None:
    rows = [app_row("hello", "hello", seconds=4), app_row("sum", "sum", "2", "3", seconds=2)]
    project = built_project(tmp_path, rows=rows)
    break_hello(project)
    project.commit_all("broken greeting")
    commit = project.gate(agent=True)
    assert commit.code == 0, commit.text()
    assert commit.lines == [
        "ROWS DEFERRED 6 seconds, above 5: they run with --all-rows at the push, in CI and before the integration",
        "GATE PASS 0",
    ]
    push = project.gate(all_rows=True, agent=True)
    assert push.code == 1, push.text()
    assert push.lines[:2] == ["GATE REFUSED (1)", "DIFFERS hello"]


def test_all_rows_refuses_a_commit_that_is_not_the_work_tree_and_reads_a_result_of_its_tree(tmp_path: Path) -> None:
    project = built_project(tmp_path)
    project.write("README.md", "# A project\n\nMore words.\n")
    project.commit_all("words")
    earlier = project.tip("HEAD~1")
    elsewhere = project.gate(earlier, all_rows=True)
    assert elsewhere.code == 1, elsewhere.text()
    assert elsewhere.lines[:2] == ["GATE REFUSED (1)", f"ROWS_NOT_RUN {earlier}: the work tree is not this commit"]
    assert elsewhere.lines[-1] == FIX["ROWS_NOT_RUN"]
    assert project.check().code == 0
    break_hello(project)
    reused = project.gate(all_rows=True)
    assert reused.code == 0, reused.text()
    assert reused.lines == [f"ROWS FROM RESULT {project.tip('HEAD^{tree}')}", "GATE PASS 3"]
    result_file = project.path / ".git" / "baseline-result.json"
    document = json.loads(result_file.read_bytes().decode("utf-8"))
    document["tree"] = project.tip("HEAD~1^{tree}")
    result_file.write_bytes((json.dumps(document, sort_keys=True) + "\n").encode("utf-8"))
    stale = project.gate(all_rows=True)
    assert stale.code == 1, stale.text()
    assert stale.lines[:2] == ["GATE REFUSED (1)", f"ROWS_NOT_RUN {project.tip()}: the work tree is not this commit"]


def test_a_merge_that_changes_the_baseline_file_itself_is_refused(tmp_path: Path) -> None:
    project = built_project(tmp_path)
    project.git("switch", "-q", "-c", "side")
    project.write("README.md", "# A project\n\nSide words.\n")
    project.commit_all("side")
    project.git("switch", "-q", "main")
    project.git("merge", "-q", "--no-ff", "--no-commit", "side")
    project.write(BASELINE, project.read_text(BASELINE).replace('"seconds": 1', '"seconds": 2', 1))
    project.git("add", "-A")
    project.git("commit", "-q", "-m", "merge with a baseline change")
    result = project.gate()
    assert result.code == 1, result.text()
    assert result.lines[1] == f"BASELINE_WITH_OTHER_PATHS {project.tip()}: a merge; {BASELINE} changes only in a commit of its own"
    project.git("reset", "-q", "--hard", "HEAD~1")
    project.git("merge", "-q", "--no-ff", "-m", "a plain merge", "side")
    plain = project.gate()
    assert plain.code == 0, plain.text()


def test_a_project_that_has_not_turned_it_on_is_refused_nothing_and_told_nothing(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    project.git("tag", "last-good/1")
    gate = project.gate(agent=True, all_rows=True)
    assert (gate.code, gate.stdout) == (0, ""), gate.text()
    line = f"{ZERO} {project.tip()} refs/tags/last-good/2\n"
    guard = project.guard(line, agent=True)
    assert (guard.code, guard.stdout) == (0, ""), guard.text()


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


def test_every_red_line_is_counted_and_followed_by_one_fix_line_per_code_in_order(tmp_path: Path) -> None:
    project = built_project(tmp_path)
    break_hello(project)
    document = json.loads(project.read_text(BASELINE))
    assert isinstance(document, dict)
    rows = document["rows"]
    assert isinstance(rows, list)
    rows.append(app_row("sum-two", "sum", "1", "1"))
    project.write(BASELINE, json.dumps(document, indent=2) + "\n")
    project.commit_all("an agent's fix that also lists a row")
    result = project.gate(agent=True)
    assert result.code == 1, result.text()
    tip = project.tip()
    assert result.lines == [
        "GATE REFUSED (3)",
        f"BASELINE_WITH_OTHER_PATHS {tip}: 1 other paths",
        f"BASELINE_BY_AGENT {tip}: {BASELINE} changes in an agent's shell",
        "DIFFERS hello",
        "  - exit=0",
        "  - hello, world",
        "  + exit=0",
        "  + Hello, World!",
        FIX["BASELINE_WITH_OTHER_PATHS"],
        FIX["BASELINE_BY_AGENT"],
        FIX["DIFFERS"],
    ]


def test_gate_of_a_revision_that_names_no_commit_is_a_fault_and_prints_nothing(tmp_path: Path) -> None:
    project = built_project(tmp_path)
    result = project.gate("no-such-revision")
    assert result.code == 2, result.text()
    assert result.stdout == "" and result.stderr.strip() != ""
    shallow_path = tmp_path / "shallow"
    project.git("clone", "-q", "--depth=1", project.path.as_uri(), str(shallow_path))
    shallow = Project(shallow_path, project.sandbox)
    cut = shallow.gate()
    assert cut.code == 2, f"a parent that the clone does not hold is not read as no parent\n{cut.text()}"
    assert cut.stdout == "" and cut.stderr.strip() != ""


def test_guard_refuses_a_line_of_another_form_as_a_fault(tmp_path: Path) -> None:
    project = built_project(tmp_path)
    result = project.guard("one-field-only\n", agent=True)
    assert result.code == 2, result.text()
    assert result.stdout == ""


def test_removing_the_baseline_file_is_judged_as_a_change_of_it(tmp_path: Path) -> None:
    project = built_project(tmp_path)
    project.git("rm", "-q", BASELINE)
    project.write("README.md", "# A project\n\nNo baseline any more.\n")
    project.commit_all("an agent turns it off beside another path")
    agent = project.gate(agent=True, all_rows=True)
    assert agent.code == 1, agent.text()
    tip = project.tip()
    assert agent.lines == [
        "GATE REFUSED (2)",
        f"BASELINE_WITH_OTHER_PATHS {tip}: 1 other paths",
        f"BASELINE_BY_AGENT {tip}: {BASELINE} changes in an agent's shell",
        FIX["BASELINE_WITH_OTHER_PATHS"],
        FIX["BASELINE_BY_AGENT"],
    ]
    project.git("reset", "-q", "--hard", "HEAD~1")
    project.git("rm", "-q", BASELINE)
    assert project.commit_all("the owner turns it off").code == 0
    owner = project.gate(all_rows=True)
    assert (owner.code, owner.lines) == (0, ["GATE PASS 0"]), owner.text()
    project.write("README.md", "# A project\n\nOff.\n")
    project.commit_all("words")
    after = project.gate(agent=True, all_rows=True)
    assert (after.code, after.stdout) == (0, ""), after.text()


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
