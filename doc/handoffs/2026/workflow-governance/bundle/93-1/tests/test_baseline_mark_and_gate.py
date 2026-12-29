"""Acceptance tests of ticket 93, revision02: the gate of a commit against the baseline (reference sections 8 and 10).

The cases of the mark, of mark and of guard (reference sections 7 and 9) come with this ticket's reopening.
"""

from __future__ import annotations

import json
from pathlib import Path

from baseline_support import (
    ABORTED,
    BASELINE,
    FIX,
    THREE_ROWS,
    Project,
    app_row,
    break_hello,
    built_project,
    make_project,
    refusal,
    rows_text,
)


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


def test_bound_at_gits_hook_a_commit_that_breaks_a_row_does_not_land(tmp_path: Path) -> None:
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
    project.write("README.md", "# A project\n\nMore words.\n")
    assert project.commit_all("words", env=project.sandbox.agent).code == 0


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
