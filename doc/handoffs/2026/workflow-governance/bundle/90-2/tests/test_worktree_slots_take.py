"""Ticket 90, items B and D: taking a slot, the stray check, the lock and every refusal of a take."""

from __future__ import annotations

import os
import re
import shutil
import stat
import subprocess
import sys
from pathlib import Path

from worktree_slots_support import PROGRAM, Project, made, make_project, rebase_stopped

TIME: str = r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z"


def test_take_hands_the_lowest_free_slot_detached_at_the_commit(tmp_path: Path) -> None:
    project = made(tmp_path, 2)
    first = project.head(project.root)
    project.commit("b.txt")
    done = project.slots("take", "--holder", "D90-1", "--commit", first)
    assert done.exit == 0, done.describe()
    assert done.lines == [f"SLOT slot-01 holder=D90-1 commit={first} branch=-", f"TAKEN {project.slot_text(1)}"]
    assert project.head(project.slot(1)) == first
    assert project.branch(project.slot(1)) == "-"
    assert project.status(project.slot(1)) == []
    report = project.slots("report")
    assert re.fullmatch(f"SLOT slot-01 HELD D90-1 since {TIME} commit={first} branch=-", report.lines[0]), report.describe()


def test_take_with_a_new_branch_leaves_the_slot_on_it_at_the_commit(tmp_path: Path) -> None:
    project = made(tmp_path, 2)
    head = project.head(project.root)
    done = project.slots("take", "--holder", "S-1", "--commit", head, "--branch", "implement/90-slots")
    assert done.exit == 0, done.describe()
    assert done.lines[0] == f"SLOT slot-01 holder=S-1 commit={head} branch=implement/90-slots"
    assert project.branch(project.slot(1)) == "implement/90-slots"
    assert project.head(project.slot(1)) == head
    assert project.status(project.slot(1)) == []


def test_take_with_an_existing_branch_at_the_commit_switches_to_it(tmp_path: Path) -> None:
    project = made(tmp_path, 2)
    head = project.head(project.root)
    project.git("branch", "fix-1", head)
    done = project.slots("take", "--holder", "S-2", "--commit", "fix-1", "--branch", "fix-1")
    assert done.exit == 0, done.describe()
    assert project.branch(project.slot(1)) == "fix-1"
    assert project.head(project.slot(1)) == head


def test_take_refuses_a_branch_that_points_at_another_commit(tmp_path: Path) -> None:
    project = made(tmp_path, 2)
    first = project.head(project.root)
    second = project.commit("b.txt")
    project.git("branch", "old", first)
    done = project.slots("take", "--holder", "S-3", "--commit", second, "--branch", "old")
    assert done.exit == 1, done.describe()
    assert done.lines == [
        f"BRANCH_ELSEWHERE old: at {first}, not {second}",
        "fix: take the slot at the branch's tip, or name a new branch",
        "TAKE REFUSED (1)",
    ], done.describe()
    assert project.slots("report").lines[0] == "SLOT slot-01 FREE"


def test_take_refuses_a_branch_checked_out_in_another_worktree(tmp_path: Path) -> None:
    project = made(tmp_path, 2)
    head = project.head(project.root)
    done = project.slots("take", "--holder", "S-4", "--commit", head, "--branch", "main")
    assert done.exit == 1, done.describe()
    assert done.lines[0] == f"BRANCH_IN_USE main: checked out in {project.top}", done.describe()
    assert done.lines[-1] == "TAKE REFUSED (1)"


def test_take_leaves_no_file_of_anyone_before_it_in_the_slot(tmp_path: Path) -> None:
    project = made(tmp_path, 1)
    head = project.head(project.root)
    slot = project.slot(1)
    (slot / "a.txt").write_text("changed\n", encoding="utf-8")
    (slot / "new.txt").write_text("new\n", encoding="utf-8")
    (slot / "build").mkdir()
    (slot / "build" / "out.cache").write_text("cache\n", encoding="utf-8")
    done = project.slots("take", "--holder", "S-5", "--commit", head)
    assert done.exit == 0, done.describe()
    assert project.status(slot) == []
    assert (slot / "a.txt").read_text(encoding="utf-8") == "a\n"
    assert not (slot / "new.txt").exists()
    assert not (slot / "build").exists()


def test_take_refuses_when_every_slot_is_held_and_names_each_holder(tmp_path: Path) -> None:
    project = made(tmp_path, 2)
    head = project.head(project.root)
    assert project.slots("take", "--holder", "A-1", "--commit", head).exit == 0
    assert project.slots("take", "--holder", "B-1", "--commit", head).exit == 0
    done = project.slots("take", "--holder", "C-1", "--commit", head)
    assert done.exit == 1, done.describe()
    assert done.lines[0] == f"NO_FREE_SLOT {project.top}: 2 slots, none free", done.describe()
    assert re.fullmatch(f"  HELD slot-01 A-1 since {TIME}", done.lines[1]), done.describe()
    assert re.fullmatch(f"  HELD slot-02 B-1 since {TIME}", done.lines[2]), done.describe()
    assert done.lines[3] == (
        "fix: wait until a holder gives its slot back; for a holder that will not come back: "
        f'"{project.python_text()}" "{project.program_text()}" reclaim --repo "{project.top}" --slot <slot>'
    ), done.describe()
    assert done.lines[4:] == ["TAKE REFUSED (1)"]
    assert len(project.registered()) == 3


def test_take_refuses_while_a_stray_copy_exists_and_prints_the_command_that_removes_it(tmp_path: Path) -> None:
    project = made(tmp_path, 2)
    head = project.head(project.root)
    stray = f"{project.top}/.worktrees/88-impl"
    project.git("worktree", "add", "-q", "--detach", stray, head)
    done = project.slots("take", "--holder", "S-6", "--commit", head)
    assert done.exit == 1, done.describe()
    assert done.lines == [
        f"STRAY {stray}: a registered worktree that is not a slot",
        f'fix: git -C "{project.top}" worktree remove "{stray}"',
        "TAKE REFUSED (1)",
    ], done.describe()
    assert project.slots("report").lines[0] == "SLOT slot-01 FREE"
    project.git("-C", project.top, "worktree", "remove", stray)
    assert project.slots("take", "--holder", "S-6", "--commit", head).exit == 0


def test_a_stray_whose_folder_is_gone_is_named_with_prune(tmp_path: Path) -> None:
    project = made(tmp_path, 1)
    head = project.head(project.root)
    stray = f"{project.top}/.worktrees/gone"
    project.git("worktree", "add", "-q", "--detach", stray, head)
    shutil.rmtree(project.root / ".worktrees" / "gone")
    done = project.slots("take", "--holder", "S-7", "--commit", head)
    assert done.exit == 1, done.describe()
    assert done.lines == [
        f"STRAY {stray}: a registered worktree that is not a slot; its folder is gone",
        f'fix: git -C "{project.top}" worktree prune',
        "TAKE REFUSED (1)",
    ], done.describe()


PLACES: tuple[tuple[str, bool], ...] = (
    (".claude/worktrees/first-host-run", False),
    (".claude/worktrees-old/run", True),
    (".claude/run", True),
    (".worktrees/slot-1", True),
    (".worktrees/slot-03", True),
    (".worktrees/slot-01-old", True),
    ("../sibling", True),
)


def test_only_the_slots_and_the_first_hosts_own_worktree_folder_are_not_strays(tmp_path: Path) -> None:
    project = made(tmp_path, 2)
    head = project.head(project.root)
    for place, stray in PLACES:
        path = os.path.normpath(os.path.join(project.top, place)).replace(os.sep, "/")
        project.git("worktree", "add", "-q", "--detach", path, head)
        done = project.slots("report")
        if stray:
            assert done.exit == 1, (place, done.describe())
            assert done.lines[2].lower() == f"stray {path}: a registered worktree that is not a slot".lower(), done.describe()
        else:
            assert done.exit == 0, (place, done.describe())
        project.git("worktree", "remove", "--force", path)
    done = project.slots("take", "--holder", "S-8", "--commit", head)
    assert done.exit == 0, done.describe()


def test_two_takes_at_the_same_moment_get_two_different_slots(tmp_path: Path) -> None:
    project = made(tmp_path, 2)
    head = project.head(project.root)
    argv = [sys.executable, "-I", "-X", "utf8", str(PROGRAM), "take", "--repo", str(project.root), "--commit", head]
    started = [
        subprocess.Popen([*argv, "--holder", name], env=project.environment, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        for name in ("P-1", "P-2")
    ]
    outputs = [process.communicate(timeout=300) for process in started]
    assert [process.returncode for process in started] == [0, 0], outputs
    taken = sorted(out.decode("utf-8").splitlines()[-1] for out, _ in outputs)
    assert taken == [f"TAKEN {project.slot_text(1)}", f"TAKEN {project.slot_text(2)}"], outputs


def test_a_take_that_finds_the_lock_held_waits_and_then_stops_as_a_fault(tmp_path: Path) -> None:
    project = made(tmp_path, 2)
    head = project.head(project.root)
    common = Path(project.git("rev-parse", "--path-format=absolute", "--git-common-dir").strip())
    lock = common / "worktree-slots.lock"
    lock.write_text("take X-1 pid=1 since=2026-12-24T00:00:00Z\n", encoding="utf-8")
    done = project.slots("take", "--holder", "S-9", "--commit", head, "--lock-wait", "1")
    assert done.exit == 2, done.describe()
    assert done.stdout == ""
    assert done.stderr.strip() == (
        f"LOCK_BUSY {lock.as_posix()}: take X-1 pid=1 since=2026-12-24T00:00:00Z; "
        "if no worktree_slots.py command is running, remove that file"
    ), done.describe()
    lock.unlink()
    assert project.slots("report").lines[0] == "SLOT slot-01 FREE"


def test_take_refuses_a_holder_that_already_holds_a_slot(tmp_path: Path) -> None:
    project = made(tmp_path, 2)
    head = project.head(project.root)
    assert project.slots("take", "--holder", "A-1", "--commit", head).exit == 0
    done = project.slots("take", "--holder", "A-1", "--commit", head)
    assert done.exit == 1, done.describe()
    assert done.lines[0] == "HOLDER_HAS_SLOT A-1: holds slot-01", done.describe()
    assert done.lines[-1] == "TAKE REFUSED (1)"
    assert project.slots("report").lines[1] == "SLOT slot-02 FREE"


def test_take_refuses_a_commit_that_this_clone_does_not_have(tmp_path: Path) -> None:
    project = made(tmp_path, 2)
    done = project.slots("take", "--holder", "A-1", "--commit", "0" * 40)
    assert done.exit == 1, done.describe()
    assert done.lines == [
        f"COMMIT_UNKNOWN {'0' * 40}: names no commit of this clone",
        "fix: name a commit of this clone; fetch it first when it is on a remote",
        "TAKE REFUSED (1)",
    ], done.describe()


def test_take_in_a_project_without_the_mark_refuses_and_names_the_command_that_makes_the_slots(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    done = project.slots("take", "--holder", "A-1", "--commit", "HEAD")
    assert done.exit == 1, done.describe()
    assert done.lines == [
        f"NOT_MARKED {project.top}: no .worktree-slots.json: the project does not use fixed slots",
        f'fix: the project\'s owner runs this once: "{project.python_text()}" "{project.program_text()}" make --repo "{project.top}"',
        "TAKE REFUSED (1)",
    ], done.describe()
    assert len(project.registered()) == 1


def test_take_passes_over_a_slot_whose_folder_is_missing(tmp_path: Path) -> None:
    project = made(tmp_path, 2)
    shutil.rmtree(project.slot(1))
    done = project.slots("take", "--holder", "A-1", "--commit", "HEAD")
    assert done.exit == 0, done.describe()
    assert done.lines[-1] == f"TAKEN {project.slot_text(2)}"
    assert len(project.registered()) == 3


USAGE: tuple[tuple[str, ...], ...] = (
    ("--holder", "A-1"),
    ("--commit", "HEAD"),
    ("--holder", "-A", "--commit", "HEAD"),
    ("--holder", "A 1", "--commit", "HEAD"),
    ("--holder", "", "--commit", "HEAD"),
    ("--holder", "A-1", "--commit", ""),
    ("--holder", "A-1", "--commit", "HEAD", "--lock-wait", "0"),
    ("--holder", "A-1", "--commit", "HEAD", "--lock-wait", "1_0"),
    ("--holder", "A-1", "--commit", "HEAD", "--lock-wait", " 5 "),
    ("--holder", "A-1", "--commit", "HEAD", "--lock-wait", "1e1"),
    ("--holder", "A-1", "--commit", "HEAD", "--slot", "slot-01"),
)


def test_take_usage_errors_exit_3_and_print_nothing(tmp_path: Path) -> None:
    project = made(tmp_path, 1)
    for args in USAGE:
        done = project.slots("take", *args)
        assert done.exit == 3, (args, done.describe())
        assert done.stdout == "", args
    assert project.slots("report").lines[0] == "SLOT slot-01 FREE"


def test_take_that_cannot_clean_the_slot_makes_no_branch_and_leaves_it_free(tmp_path: Path) -> None:
    project = made(tmp_path, 1)
    head = project.head(project.root)
    slot = project.slot(1)
    holder: subprocess.Popen[bytes] | None = None
    locked = slot / "held"
    if sys.platform == "win32":
        code = "import sys,time;f=open(sys.argv[1],'w');print('open',flush=True);time.sleep(120)"
        holder = subprocess.Popen([sys.executable, "-c", code, str(slot / "held.cache")], stdout=subprocess.PIPE)
        assert holder.stdout is not None and holder.stdout.readline().strip() == b"open"
        entry = "  !! held.cache"
    else:
        locked.mkdir()
        (locked / "inner.cache").write_text("cache\n", encoding="utf-8")
        locked.chmod(stat.S_IRUSR | stat.S_IXUSR)
        entry = "  !! held/"
    try:
        done = project.slots("take", "--holder", "S-10", "--commit", head, "--branch", "new-work")
    finally:
        if holder is not None:
            holder.kill()
            holder.wait()
        if locked.exists():
            locked.chmod(stat.S_IRWXU)
    assert done.exit == 1, done.describe()
    assert done.lines == [
        "NOT_CLEANED slot-01: 1 entries could not be removed",
        entry,
        "fix: stop the process that holds these files open, then run the command again; the slot stays free",
        "TAKE REFUSED (1)",
    ], done.describe()
    assert project.branch(slot) == "-"
    assert project.git_result("rev-parse", "--verify", "--quiet", "refs/heads/new-work").exit == 1
    again = project.slots("take", "--holder", "S-10", "--commit", head, "--branch", "new-work")
    assert again.exit == 0, again.describe()
    assert project.branch(slot) == "new-work"


def test_a_stray_with_work_or_a_lock_is_named_with_what_keeps_it(tmp_path: Path) -> None:
    project = made(tmp_path, 1)
    head = project.head(project.root)
    worked = f"{project.top}/.worktrees/87-impl"
    kept = f"{project.top}/.worktrees/87-kept"
    project.git("worktree", "add", "-q", "--detach", worked, head)
    loose = project.commit("b.txt", cwd=Path(worked))
    (Path(worked) / "new.txt").write_text("new\n", encoding="utf-8")
    project.git("worktree", "add", "-q", "--lock", "--detach", kept, head)
    done = project.slots("take", "--holder", "S-11", "--commit", head)
    assert done.exit == 1, done.describe()
    assert done.lines == [
        f"STRAY {worked}: a registered worktree that is not a slot",
        "  1 changes would be lost",
        f"  1 commits on no branch, head {loose}",
        "fix: keep its work first: commit or remove its changes, and keep its commits on a branch with"
        f' git -C "{worked}" switch -c <name>; then: git -C "{project.top}" worktree remove "{worked}"',
        f"STRAY {kept}: a registered worktree that is not a slot; it is locked",
        f'fix: git -C "{project.top}" worktree unlock "{kept}"; then run the command again',
        "TAKE REFUSED (2)",
    ], done.describe()
    assert (Path(worked) / "new.txt").is_file()
    assert len(project.registered()) == 4


def test_take_that_cannot_switch_the_slot_names_gits_line_and_leaves_it_free(tmp_path: Path) -> None:
    project = made(tmp_path, 1)
    head = project.head(project.root)
    slot = project.slot(1)
    project.git("switch", "-q", "-c", "by-hand", cwd=slot)
    said = rebase_stopped(project, slot)
    done = project.slots("take", "--holder", "S-12", "--commit", head)
    assert done.exit == 1, done.describe()
    assert done.lines == [
        "NOT_CLEANED slot-01: 1 entries could not be removed",
        f"  {said}",
        f'fix: finish or stop what git names above in "{project.slot_text(1)}", then run the command again;'
        " the slot stays free",
        "TAKE REFUSED (1)",
    ], done.describe()
    assert project.slots("report").lines[0] == "SLOT slot-01 FREE"
    project.git("rebase", "--abort", cwd=slot)
    again = project.slots("take", "--holder", "S-12", "--commit", head)
    assert again.exit == 0, again.describe()
    assert project.head(slot) == head


def test_a_clone_at_a_slot_path_is_not_a_free_slot(tmp_path: Path) -> None:
    project = made(tmp_path, 2)
    shutil.rmtree(project.slot(1))
    project.git("clone", "-q", "--no-hardlinks", str(project.root), str(project.slot(1)))
    (project.slot(1) / "work.txt").write_text("work\n", encoding="utf-8")
    report = project.slots("report")
    assert report.lines[:2] == [
        "SLOT slot-01 MISSING",
        "fix: move the folder out of the project, then the project's owner runs make again, which makes it again:"
        f' "{project.python_text()}" "{project.program_text()}" make --repo "{project.top}"',
    ], report.describe()
    done = project.slots("take", "--holder", "A-1", "--commit", "HEAD")
    assert done.exit == 0, done.describe()
    assert done.lines[-1] == f"TAKEN {project.slot_text(2)}", done.describe()
    assert (project.slot(1) / "work.txt").is_file()
    refused = project.slots("make")
    assert refused.exit == 1, refused.describe()
    assert refused.lines == [
        f"SLOT_PATH_TAKEN {project.slot_text(1)}: a folder that is not a slot of this clone",
        "fix: move the folder away, then run make again",
        "MAKE REFUSED (1)",
    ], refused.describe()
    assert (project.slot(1) / "work.txt").is_file()
    moved = tmp_path / "moved"
    shutil.move(str(project.slot(1)), str(moved))
    again = project.slots("make")
    assert again.exit == 0, again.describe()
    assert again.lines[0] == "SLOT slot-01 REMADE", again.describe()
    assert (moved / "work.txt").is_file()


def test_a_stray_whose_folder_still_stands_is_named_with_moving_it_away(tmp_path: Path) -> None:
    project = made(tmp_path, 1)
    head = project.head(project.root)
    stray = f"{project.top}/.worktrees/87-impl"
    project.git("worktree", "add", "-q", "--detach", stray, head)
    (Path(stray) / "work.txt").write_text("work\n", encoding="utf-8")
    (Path(stray) / ".git").unlink()
    named = [
        f"STRAY {stray}: a registered worktree that is not a slot; its folder is still there and is not a worktree",
        f'fix: move the folder out of the project, then: git -C "{project.top}" worktree prune',
    ]
    done = project.slots("take", "--holder", "S-13", "--commit", head)
    assert done.exit == 1, done.describe()
    assert done.lines == [*named, "TAKE REFUSED (1)"], done.describe()
    listed = project.slots("report")
    assert listed.exit == 1, listed.describe()
    assert listed.lines == ["SLOT slot-01 FREE", *named, "SLOTS FAIL (1)"], listed.describe()
    moved = tmp_path / "moved"
    shutil.move(stray, str(moved))
    project.git("-C", project.top, "worktree", "prune")
    report = project.slots("report")
    assert report.lines == ["SLOT slot-01 FREE", "SLOTS PASS 1"], report.describe()
    assert sorted(os.listdir(project.root / ".worktrees")) == ["slot-01"]
    assert (moved / "work.txt").is_file()


def test_take_refuses_a_branch_that_a_free_slot_has_and_says_how_to_free_it(tmp_path: Path) -> None:
    project = made(tmp_path, 2)
    head = project.head(project.root)
    project.git("switch", "-q", "-c", "work", head, cwd=project.slot(2))
    done = project.slots("take", "--holder", "A-1", "--commit", head, "--branch", "work")
    assert done.exit == 1, done.describe()
    assert done.lines == [
        f"BRANCH_IN_USE work: checked out in {project.slot_text(2)}",
        f'fix: that worktree is a free slot; detach it: git -C "{project.slot_text(2)}" switch --detach;'
        " then run the command again",
        "TAKE REFUSED (1)",
    ], done.describe()
    main = project.slots("take", "--holder", "B-1", "--commit", head, "--branch", "main")
    assert main.lines == [
        f"BRANCH_IN_USE main: checked out in {project.top}",
        "fix: the holder of that worktree gives it back first, or name another branch",
        "TAKE REFUSED (1)",
    ], main.describe()
    project.git("-C", project.slot_text(2), "switch", "--detach")
    again = project.slots("take", "--holder", "A-1", "--commit", head, "--branch", "work")
    assert again.exit == 0, again.describe()
    assert again.lines[0] == f"SLOT slot-01 holder=A-1 commit={head} branch=work", again.describe()
    held = project.slots("take", "--holder", "B-1", "--commit", head, "--branch", "work")
    assert held.lines == [
        f"BRANCH_IN_USE work: checked out in {project.slot_text(1)}",
        "fix: the holder of that worktree gives it back first, or name another branch",
        "TAKE REFUSED (1)",
    ], held.describe()
    project.git("switch", "-q", "-c", "gone", head, cwd=project.slot(2))
    shutil.rmtree(project.slot(2))
    lost = project.slots("take", "--holder", "B-1", "--commit", head, "--branch", "gone")
    assert lost.lines == [
        f"BRANCH_IN_USE gone: checked out in {project.slot_text(2)}",
        "fix: the project's owner runs make again, which makes it again:"
        f' "{project.python_text()}" "{project.program_text()}" make --repo "{project.top}"',
        "TAKE REFUSED (1)",
    ], lost.describe()
    assert project.slots("make").exit == 0
    assert project.slots("take", "--holder", "B-1", "--commit", head, "--branch", "gone").exit == 0


CONTROL: tuple[tuple[str, ...], ...] = (
    ("--commit", "HEAD\nSLOTS PASS 9"),
    ("--commit", "HEAD\t"),
    ("--commit", "HEAD", "--branch", "work\nSLOTS PASS 9"),
    ("--commit", "HEAD", "--branch", "work\x7f"),
)


def test_a_commit_or_a_branch_with_a_control_character_is_a_usage_error(tmp_path: Path) -> None:
    project = made(tmp_path, 1)
    for args in CONTROL:
        done = project.slots("take", "--holder", "A-1", *args)
        assert done.exit == 3, (args, done.describe())
        assert done.stdout == "", args
    assert project.slots("report").lines == ["SLOT slot-01 FREE", "SLOTS PASS 1"]
