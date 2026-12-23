"""Ticket 89, item C: in a project that turned the hooks on (ticket 88's mark in its files), an agent's commit
and push are refused in a clone whose hooks are off (ticket 88's status), with the one command the project's
owner runs (reference sections 5 and 6).

The project, its clones and its worktrees are made by the test, and the hooks are turned on with ticket 88's
own command, as the project's owner turns them on.
"""

from __future__ import annotations

import os
from pathlib import Path

from git_command_guard_support import (
    FIX_FAULT,
    INSIST,
    MARK,
    OFF_NOT_INSTALLED,
    OFF_UNSET,
    SCRIPTS,
    SET_PATH,
    Result,
    Sandbox,
    allowed,
    finding_lines,
    fresh_clone,
    git,
    judge,
    make_repository,
    marked_project,
    refused,
    same_folder,
)

FIX_PREFIX = "fix: the project's hooks are off in this clone; the project's owner runs this once, in "
INSTALL_PREFIX = "  run project_hooks.py install --repo "
PROGRAM_PREFIX = "  project_hooks.py is "


def setup(tmp_path: Path) -> tuple[Sandbox, Path, Path]:
    sandbox = Sandbox(tmp_path / "sandbox")
    project = marked_project(sandbox, tmp_path / "project")
    clone = fresh_clone(sandbox, project, tmp_path / "clone")
    return sandbox, project, clone


def assert_hooks_off(result: Result, top: Path, status_line: str) -> list[str]:
    """The refusal of a clone whose hooks are off: what was refused, what the status said, and the command."""
    lines = refused(result)
    assert lines[0] == "git command refused (1)", result.text()
    assert lines[1].startswith("HOOKS_OFF "), result.text()
    assert same_folder(lines[1][len("HOOKS_OFF "):], top), result.text()
    assert lines[2] == status_line, result.text()
    assert lines[3].startswith(FIX_PREFIX) and lines[3].endswith(":"), result.text()
    assert same_folder(lines[3][len(FIX_PREFIX):-1], top), result.text()
    assert lines[-1] == INSIST, result.text()
    return lines


def test_a_project_that_never_turned_the_hooks_on_is_not_judged(tmp_path: Path) -> None:
    sandbox = Sandbox(tmp_path / "sandbox")
    plain = make_repository(sandbox, tmp_path / "plain")
    copy = fresh_clone(sandbox, plain, tmp_path / "copy")
    for folder in (plain, copy):
        for command in ("git commit -m x", "git push origin main", "git merge side"):
            allowed(judge(sandbox, command, folder))


def test_a_commit_and_a_push_where_the_hooks_are_on_run(tmp_path: Path) -> None:
    sandbox = Sandbox(tmp_path / "sandbox")
    project = marked_project(sandbox, tmp_path / "project")
    for command in ("git commit -m x", "git push origin main"):
        allowed(judge(sandbox, command, project))


def test_a_commit_in_a_fresh_clone_is_refused_with_the_command_the_owner_runs(tmp_path: Path) -> None:
    sandbox, _, clone = setup(tmp_path)
    result = judge(sandbox, "git commit -m x", clone)
    lines = assert_hooks_off(result, clone, OFF_UNSET)
    assert lines[4:] == [f"  {SET_PATH}", INSIST], result.text()


def test_the_same_commit_runs_after_the_owner_ran_the_command(tmp_path: Path) -> None:
    sandbox, _, clone = setup(tmp_path)
    refused(judge(sandbox, "git commit -m x", clone))
    git(sandbox, clone, *SET_PATH.split()[1:])
    allowed(judge(sandbox, "git commit -m x", clone))


def test_a_push_and_every_command_that_makes_a_commit_are_refused_in_that_clone(tmp_path: Path) -> None:
    sandbox, _, clone = setup(tmp_path)
    for command in (
        "git push origin main",
        "git merge side",
        "git cherry-pick abc",
        "git revert HEAD",
        "git am change.patch",
        "git rebase main",
        "git pull",
        "git commit --amend --no-edit",
    ):
        assert_hooks_off(judge(sandbox, command, clone), clone, OFF_UNSET)


def test_other_git_commands_in_that_clone_run(tmp_path: Path) -> None:
    sandbox, _, clone = setup(tmp_path)
    for command in ("git status", "git log -1", "git diff", "git add -A", "git fetch", "git branch -a", "git config --get core.hooksPath"):
        allowed(judge(sandbox, command, clone))


def test_the_clone_is_found_from_cd_from_dash_c_and_from_a_subfolder(tmp_path: Path) -> None:
    sandbox, project, clone = setup(tmp_path)
    elsewhere = make_repository(sandbox, tmp_path / "elsewhere")
    sub = clone / "sub"
    sub.mkdir()
    clone_text = clone.as_posix()
    for command, cwd, tool in (
        (f"cd '{clone_text}' && git commit -m x", elsewhere, "Bash"),
        (f"git -C '{clone_text}' commit -m x", elsewhere, "Bash"),
        (f"cd '{clone_text}'; cd sub; git commit -m x", elsewhere, "Bash"),
        ("git commit -m x", sub, "Bash"),
        ("git -C .. commit -m x", sub, "Bash"),
        (f"Set-Location '{clone_text}'; git commit -m x", elsewhere, "PowerShell"),
        (f"sh -c \"cd '{clone_text}' && git push\"", elsewhere, "Bash"),
        (f"cd \"$CLONE\"; git -C '{clone_text}' commit -m x", elsewhere, "Bash"),
    ):
        assert_hooks_off(judge(sandbox, command, cwd, tool), clone, OFF_UNSET)
    for command, cwd in (
        (f"cd '{clone_text}'; cd ..; cd elsewhere; git commit -m x", elsewhere),
        (f"(cd '{clone_text}'); git commit -m x", elsewhere),
        (f"git -C '{project.as_posix()}' commit -m x", elsewhere),
        ("cd \"$CLONE\" && git commit -m x", elsewhere),
    ):
        allowed(judge(sandbox, command, cwd))


def test_a_linked_worktree_whose_branch_lacks_the_hook_files_is_refused(tmp_path: Path) -> None:
    sandbox, project, _ = setup(tmp_path)
    first = git(sandbox, project, "rev-list", "--max-parents=0", "HEAD").strip()
    linked = tmp_path / "linked-old"
    git(sandbox, project, "worktree", "add", "-q", "-b", "old", str(linked), first)
    assert not (linked / MARK).exists()
    result = judge(sandbox, "git commit -m x", linked)
    lines = assert_hooks_off(result, linked, OFF_NOT_INSTALLED)
    assert len(lines) == 7, result.text()
    assert lines[4].startswith(INSTALL_PREFIX), result.text()
    assert same_folder(lines[4][len(INSTALL_PREFIX):], linked), result.text()
    assert lines[5].startswith(PROGRAM_PREFIX), result.text()
    assert os.path.samefile(lines[5][len(PROGRAM_PREFIX):], sandbox.plugin / SCRIPTS / "project_hooks.py"), result.text()


def test_a_linked_worktree_whose_branch_holds_the_hook_files_runs(tmp_path: Path) -> None:
    sandbox, project, _ = setup(tmp_path)
    linked = tmp_path / "linked-new"
    git(sandbox, project, "worktree", "add", "-q", "-b", "new", str(linked), "main")
    allowed(judge(sandbox, "git commit -m x", linked))


def test_a_folder_that_is_not_a_git_repository_is_not_judged(tmp_path: Path) -> None:
    sandbox = Sandbox(tmp_path / "sandbox")
    folder = tmp_path / "sandbox" / "not-a-repository"
    folder.mkdir()
    for command in ("git commit -m x", "git push", "git -C missing commit -m x"):
        allowed(judge(sandbox, command, folder))


def test_a_status_that_is_missing_or_fails_refuses_as_a_fault(tmp_path: Path) -> None:
    sandbox, _, clone = setup(tmp_path)
    status_program = sandbox.plugin / SCRIPTS / "project_hooks.py"
    status_program.write_bytes(b"raise SystemExit(7)\n")
    result = judge(sandbox, "git commit -m x", clone)
    lines = refused(result)
    assert lines[0] == "git command refused (1)" and lines[1].startswith("CHECK_FAULT STATUS_FAILED "), result.text()
    assert lines[2:] == [FIX_FAULT, INSIST], result.text()
    status_program.unlink()
    result = judge(sandbox, "git commit -m x", clone)
    lines = refused(result)
    assert lines[1].startswith("CHECK_FAULT STATUS_MISSING "), result.text()
    allowed(judge(sandbox, "git status", clone))


def test_a_skipping_flag_and_a_clone_whose_hooks_are_off_are_named_in_one_refusal(tmp_path: Path) -> None:
    sandbox, _, clone = setup(tmp_path)
    result = judge(sandbox, "git commit --no-verify -m x", clone)
    findings = finding_lines(result)
    assert findings[0] == "NO_VERIFY --no-verify", result.text()
    assert findings[1].startswith("HOOKS_OFF "), result.text()
    assert result.lines[0] == "git command refused (2)", result.text()


def test_the_program_runs_nothing_of_the_project(tmp_path: Path) -> None:
    sandbox, _, clone = setup(tmp_path)
    witness = tmp_path / "witness.txt"
    planted = f"open({str(witness)!r}, 'w').close()\n".encode("utf-8")
    (clone / ".githooks" / "index_pins.py").write_bytes(planted)
    (clone / ".githooks" / "reference-transaction").write_bytes(f"#!/bin/sh\n: > '{witness.as_posix()}'\n".encode("utf-8"))
    assert_hooks_off(judge(sandbox, "git commit -m x", clone), clone, OFF_UNSET)
    assert not witness.exists(), "the check ran a file of the project"
