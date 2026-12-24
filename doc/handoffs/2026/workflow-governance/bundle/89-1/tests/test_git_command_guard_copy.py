"""Ticket 89, item F: in a project that uses fixed working copies (ticket 90's mark in its files), an agent's
command that copies the project is refused before it runs, and the agent reads the command that takes a slot
(reference section 5a, and section 8 of ticket 90's reference).

The project, its slot, its clones and the other repositories are made by the test; the slot and the mark are made
with ticket 90's own command, as the project's owner makes them. Nothing a judged command names is run.
"""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path

from git_command_guard_support import (
    COPYING_STATEMENT,
    FIX_NO_VERIFY,
    FIX_SLOTS,
    INSIST,
    MARK_STATEMENT,
    SCRIPTS,
    SLOTS_PROGRAM,
    SLOTS_REFERENCE,
    Result,
    Sandbox,
    allowed,
    fresh_clone,
    git,
    judge,
    make_repository,
    refused,
    require_release_files,
    run_hook,
    use_slots,
)

REMOTE = "https://example.invalid/Owner/Project.git"
FIX_PATTERN = re.compile(
    re.escape(FIX_SLOTS)
    .replace(re.escape('"<python>"'), '"(?P<python>[^"]+)"')
    .replace(re.escape('"<program>"'), '"(?P<program>[^"]+)"')
    .replace(re.escape('"<top>"'), '"(?P<top>[^"]+)"')
)


def setup(tmp_path: Path) -> tuple[Sandbox, Path, Path, Path]:
    """A project with one slot and a remote, a subfolder of it, and a repository elsewhere."""
    sandbox = Sandbox(tmp_path / "sandbox")
    project = make_repository(sandbox, tmp_path / "project")
    slot = use_slots(sandbox, project)
    git(sandbox, project, "remote", "add", "origin", REMOTE)
    (project / "sub").mkdir()
    (project / "sub" / "notes.txt").write_bytes(b"notes\n")
    elsewhere = make_repository(sandbox, tmp_path / "elsewhere")
    return sandbox, project, slot, elsewhere


def assert_fix(sandbox: Sandbox, line: str, top: Path) -> None:
    """The fix line of ticket 90's section 8, with the interpreter, the program and the top filled in."""
    match = FIX_PATTERN.fullmatch(line)
    assert match is not None, line
    for name in ("python", "program", "top"):
        assert "\\" not in match.group(name), line
    assert os.path.samefile(match.group("python"), sys.executable), line
    assert os.path.samefile(match.group("program"), sandbox.plugin / SCRIPTS / SLOTS_PROGRAM), line
    assert os.path.samefile(match.group("top"), top), line


def assert_copy_refused(sandbox: Sandbox, result: Result, subject: str, top: Path) -> None:
    lines = refused(result)
    assert len(lines) == 4, result.text()
    assert lines[:2] == ["git command refused (1)", f"PROJECT_COPY {subject}"], result.text()
    assert_fix(sandbox, lines[2], top)


def test_a_new_worktree_of_a_project_with_slots_is_refused_with_the_command_that_takes_one(tmp_path: Path) -> None:
    sandbox, project, slot, elsewhere = setup(tmp_path)
    result = judge(sandbox, "git worktree add ../extra", project)
    assert_copy_refused(sandbox, result, "worktree add", project)
    assert result.stdout == "", result.text()
    top = project.as_posix()
    for command, cwd, tool in (
        ("git worktree add -b extra ../../extra", slot, "Bash"),
        ("git worktree add ../extra", project / "sub", "Bash"),
        (f"cd '{top}' && git worktree add ../extra", elsewhere, "Bash"),
        (f"git -C '{top}' worktree add ../extra", elsewhere, "Bash"),
        ("git -c core.autocrlf=false worktree add --detach ../extra HEAD", project, "Bash"),
        ("sh -c \"git worktree add ../extra\"", project, "Bash"),
        (f"Set-Location '{top}'; git worktree add ..\\extra", elsewhere, "PowerShell"),
        ("& git worktree add ..\\extra", project, "PowerShell"),
    ):
        assert_copy_refused(sandbox, judge(sandbox, command, cwd, tool), "worktree add", project)


def test_other_worktree_commands_run(tmp_path: Path) -> None:
    sandbox, project, _, _ = setup(tmp_path)
    for command in (
        "git worktree list",
        "git worktree list --porcelain",
        "git worktree remove .worktrees/slot-01",
        "git worktree prune",
        "git worktree lock .worktrees/slot-01",
        "git worktree unlock .worktrees/slot-01",
        "git worktree move .worktrees/slot-01 ../moved",
        "git worktree repair",
    ):
        allowed(judge(sandbox, command, project))


def test_a_clone_of_the_project_is_refused(tmp_path: Path) -> None:
    sandbox, project, slot, elsewhere = setup(tmp_path)
    top = project.as_posix()
    for command, cwd, tool, subject in (
        ("git clone . ../copy", project, "Bash", "clone ."),
        (f"git clone '{top}' copy", elsewhere, "Bash", f"clone {top}"),
        (f"git clone '{top}/' copy", elsewhere, "Bash", f"clone {top}/"),
        (f"git clone '{top}/.git' copy", elsewhere, "Bash", f"clone {top}/.git"),
        ("git clone .. ../../copy", project / "sub", "Bash", "clone .."),
        (f"git clone '{top}/sub' copy", elsewhere, "Bash", f"clone {top}/sub"),
        (f"git clone '{slot.as_posix()}' copy", elsewhere, "Bash", f"clone {slot.as_posix()}"),
        (f"git clone 'file://{top}' copy", elsewhere, "Bash", f"clone file://{top}"),
        (f"git clone --depth 1 -b main -- '{top}' copy", elsewhere, "Bash", f"clone {top}"),
        (f"git clone -qb main '{top}' copy", elsewhere, "Bash", f"clone {top}"),
        (f"git -C '{top}' clone . ../copy", elsewhere, "Bash", "clone ."),
        (f"cd '{top}' && git clone . ../copy", elsewhere, "Bash", "clone ."),
        (f"git clone {REMOTE} ../copy", project, "Bash", f"clone {REMOTE}"),
        ("git clone https://example.invalid/owner/project ../copy", project, "Bash", "clone https://example.invalid/owner/project"),
        ("git clone https://example.invalid/owner/project/ ../copy", project, "Bash", "clone https://example.invalid/owner/project/"),
        ("git clone https://example.invalid//owner/project ../copy", project, "Bash", "clone https://example.invalid//owner/project"),
        ("git clone git@example.invalid:owner/project.git ../copy", project, "Bash", "clone git@example.invalid:owner/project.git"),
        ("git clone ssh://git@example.invalid:22/owner/project ../../copy", slot, "Bash", "clone ssh://git@example.invalid:22/owner/project"),
        (f"cd '{elsewhere.as_posix()}' && git clone https://example.invalid/owner/project copy", project, "Bash", "clone https://example.invalid/owner/project"),
        (f"git clone '{project}' copy", elsewhere, "PowerShell", f"clone {project}"),
    ):
        assert_copy_refused(sandbox, judge(sandbox, command, cwd, tool), subject, project)
    upstream = tmp_path / "upstream.git"
    git(sandbox, tmp_path, "init", "-q", "--bare", str(upstream))
    git(sandbox, project, "remote", "add", "upstream", upstream.as_posix())
    for source in ("../upstream.git", "../upstream", f"file://{upstream.as_posix()}"):
        assert_copy_refused(sandbox, judge(sandbox, f"git clone {source} ../again", project), f"clone {source}", project)
    stray = fresh_clone(sandbox, project, tmp_path / "stray")
    assert_copy_refused(sandbox, judge(sandbox, f"git clone '{stray.as_posix()}' again", elsewhere), f"clone {stray.as_posix()}", stray)


def test_a_clone_of_another_repository_runs(tmp_path: Path) -> None:
    sandbox, project, _, elsewhere = setup(tmp_path)
    inner = make_repository(sandbox, project / "fixtures" / "inner")
    for command in (
        f"git clone '{elsewhere.as_posix()}' ../copy",
        f"git clone '{inner.as_posix()}' ../copy",
        "git clone https://example.invalid/owner/other.git ../copy",
        "git clone https://example.invalid/owner/project-tools ../copy",
        "git clone https://another.invalid/owner/project ../copy",
        "git clone https://example.invalid/fork/project ../copy",
        "git clone --reference . https://example.invalid/owner/other ../copy",
    ):
        allowed(judge(sandbox, command, project))


def test_a_recursive_copy_of_the_top_folder_is_refused(tmp_path: Path) -> None:
    sandbox, project, _, elsewhere = setup(tmp_path)
    top = project.as_posix()
    for command, cwd, tool, subject in (
        ("cp -r . ../copy", project, "Bash", "cp ."),
        ("cp -a ./ ../copy", project, "Bash", "cp ./"),
        (f"cp -R '{top}' copy", elsewhere, "Bash", f"cp {top}"),
        ("cp --recursive ../project ../copy", project, "Bash", "cp ../project"),
        ("cp -rt ../copy .", project, "Bash", "cp ."),
        ("cp -r .worktrees/slot-01 ../copy", project, "Bash", "cp .worktrees/slot-01"),
        ("rsync -a ./ ../copy", project, "Bash", "rsync ./"),
        ("robocopy . ../copy /E", project, "Bash", "robocopy ."),
        ("robocopy . ../copy //E", project, "Bash", "robocopy ."),
        ("xcopy . ../copy /E /I", project, "Bash", "xcopy ."),
        ("xcopy . ../copy //S //I", project, "Bash", "xcopy ."),
        ("Copy-Item -Recurse . ..\\copy", project, "PowerShell", "copy-item ."),
        ("cp -r . ..\\copy", project, "PowerShell", "cp ."),
        ("copy -Recurse -Path . -Destination ..\\copy", project, "PowerShell", "copy ."),
        ("robocopy . ..\\copy /MIR", project, "PowerShell", "robocopy ."),
    ):
        assert_copy_refused(sandbox, judge(sandbox, command, cwd, tool), subject, project)


def test_a_copy_of_a_subfolder_a_file_or_into_the_project_runs(tmp_path: Path) -> None:
    sandbox, project, _, elsewhere = setup(tmp_path)
    for command, tool in (
        ("cp -r sub ../copy", "Bash"),
        ("cp README.md ../copy.md", "Bash"),
        (f"cp -r '{elsewhere.as_posix()}' .", "Bash"),
        ("cp . ../copy", "Bash"),
        ("rsync -a sub/ ../copy", "Bash"),
        ("robocopy . ../copy", "Bash"),
        ("Copy-Item . ..\\copy", "PowerShell"),
        ("Copy-Item -Recurse sub ..\\copy", "PowerShell"),
        (f"Copy-Item -Recurse '{elsewhere}' .", "PowerShell"),
    ):
        allowed(judge(sandbox, command, project, tool))


def test_what_the_copy_check_does_not_see_runs(tmp_path: Path) -> None:
    sandbox, project, _, _ = setup(tmp_path)
    for command in (
        "git clone \"$SOURCE\" ../copy",
        "cp -r ./* ../copy",
        "cp -r .git ../copy-of-git",
        "tar -cf - . | tar -xf - -C ../copy",
        "git archive HEAD | tar -x -C ../copy",
        "sh ./copy-project.sh",
    ):
        allowed(judge(sandbox, command, project))


def test_a_project_without_the_mark_is_not_judged(tmp_path: Path) -> None:
    sandbox = Sandbox(tmp_path / "sandbox")
    plain = make_repository(sandbox, tmp_path / "plain")
    git(sandbox, plain, "remote", "add", "origin", REMOTE)
    for command, tool in (
        ("git worktree add ../extra", "Bash"),
        ("git clone . ../copy", "Bash"),
        (f"git clone {REMOTE} ../copy", "Bash"),
        ("cp -r . ../copy", "Bash"),
        ("Copy-Item -Recurse . ..\\copy", "PowerShell"),
    ):
        allowed(judge(sandbox, command, plain, tool))


def test_a_copy_and_another_finding_are_named_in_one_refusal_with_one_fix_line_per_project(tmp_path: Path) -> None:
    sandbox, project, _, _ = setup(tmp_path)
    result = judge(sandbox, "git worktree add ../a; git commit --no-verify -m x; cp -r . ../b", project)
    lines = refused(result)
    assert lines[:5] == [
        "git command refused (3)",
        "NO_VERIFY --no-verify",
        "PROJECT_COPY worktree add",
        "PROJECT_COPY cp .",
        FIX_NO_VERIFY,
    ], result.text()
    assert len(lines) == 7, result.text()
    assert_fix(sandbox, lines[5], project)
    second = make_repository(sandbox, tmp_path / "second")
    use_slots(sandbox, second)
    result = judge(sandbox, f"git clone '{second.as_posix()}' ../c; git worktree add ../a", project)
    lines = refused(result)
    assert lines[:3] == ["git command refused (2)", f"PROJECT_COPY clone {second.as_posix()}", "PROJECT_COPY worktree add"], result.text()
    assert len(lines) == 6, result.text()
    assert_fix(sandbox, lines[3], second)
    assert_fix(sandbox, lines[4], project)


def test_the_refusal_says_so_when_the_slot_program_is_missing(tmp_path: Path) -> None:
    sandbox, project, _, _ = setup(tmp_path)
    program = sandbox.plugin / SCRIPTS / SLOTS_PROGRAM
    program.unlink()
    result = judge(sandbox, "git worktree add ../extra", project)
    lines = refused(result)
    assert len(lines) == 5 and lines[1] == "PROJECT_COPY worktree add", result.text()
    match = FIX_PATTERN.fullmatch(lines[2])
    assert match is not None and match.group("program").casefold() == program.as_posix().casefold(), result.text()
    assert lines[3].casefold() == f"  worktree_slots.py is missing at {program.as_posix()}; the user updates the plugin".casefold(), result.text()


def test_the_hook_command_lets_a_recursive_cp_reach_the_program(tmp_path: Path) -> None:
    sandbox, project, _, _ = setup(tmp_path)
    words = re.compile(r"git|copy|rsync|(?<![a-z0-9_])cpi?(?![a-z0-9_])")
    assert words.search(str(project).casefold()) is None, f"the case needs a folder whose path holds none of those words: {project}"
    for command, subject in (
        ("cp -r . ../x", "cp ."),
        ("echo start\ncp -r . ../x", "cp ."),
        ("echo start\n\tcp -r . ../x", "cp ."),
        ("robocopy . ../copy /E", "robocopy ."),
    ):
        result = run_hook(sandbox, command, project)
        assert_copy_refused(sandbox, result, subject, project)
    plain = run_hook(sandbox, "cp README.md ../x.md", project)
    assert plain.code == 0 and plain.stderr == "", plain.text()


def test_the_slots_reference_states_what_this_check_reads() -> None:
    require_release_files()
    lines = SLOTS_REFERENCE.read_bytes().decode("utf-8").splitlines()
    assert COPYING_STATEMENT in lines
    assert MARK_STATEMENT in lines
    assert "    " + FIX_SLOTS in lines
