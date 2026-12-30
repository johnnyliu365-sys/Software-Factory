"""Ticket 90, items C, D and F: giving a slot back, reclaiming it, the report, and what the reference hands on."""

from __future__ import annotations

import os
import re
import shutil
import stat
import subprocess
import sys
from pathlib import Path

from worktree_slots_support import REFERENCE, Project, made, rebase_stopped, require

TIME: str = r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z"


def taken(project: Project, holder: str, *more: str) -> Path:
    done = project.slots("take", "--holder", holder, "--commit", project.head(project.root), *more)
    assert done.exit == 0, done.describe()
    return Path(done.lines[-1][len("TAKEN "):])


def test_give_cleans_the_slot_and_frees_it(tmp_path: Path) -> None:
    project = made(tmp_path, 1)
    slot = taken(project, "A-1")
    (slot / "pytest.cache").write_text("cache\n", encoding="utf-8")
    (slot / "out").mkdir()
    (slot / "out" / "build.cache").write_text("cache\n", encoding="utf-8")
    done = project.slots("give", "--holder", "A-1")
    assert done.exit == 0, done.describe()
    assert done.lines == ["GIVEN slot-01 holder=A-1"]
    assert project.status(project.slot(1)) == []
    assert project.branch(project.slot(1)) == "-"
    assert project.slots("report").lines[0] == "SLOT slot-01 FREE"


def test_a_branch_given_back_can_be_taken_again_in_a_slot(tmp_path: Path) -> None:
    project = made(tmp_path, 2)
    slot = taken(project, "A-1", "--branch", "work")
    tip = project.commit("b.txt", cwd=slot)
    assert project.slots("give", "--holder", "A-1").exit == 0
    assert project.git("rev-parse", "refs/heads/work").strip() == tip
    done = project.slots("take", "--holder", "B-1", "--commit", tip, "--branch", "work")
    assert done.exit == 0, done.describe()
    assert project.branch(project.slot(1)) == "work"
    assert (project.slot(1) / "b.txt").is_file()


def test_give_refuses_uncommitted_work_and_says_what_is_there(tmp_path: Path) -> None:
    project = made(tmp_path, 1)
    slot = taken(project, "A-1")
    (slot / "a.txt").write_text("edited\n", encoding="utf-8")
    (slot / "new.txt").write_text("new\n", encoding="utf-8")
    done = project.slots("give", "--holder", "A-1")
    assert done.exit == 1, done.describe()
    assert done.lines == [
        "UNCOMMITTED slot-01: 2 changes would be lost",
        "   M a.txt",
        "  ?? new.txt",
        f'fix: commit them on a branch, or remove them yourself, in "{project.slot_text(1)}"; then run the command again',
        "GIVE REFUSED (1)",
    ], done.describe()
    assert (slot / "a.txt").read_text(encoding="utf-8") == "edited\n"
    assert (slot / "new.txt").is_file()
    assert project.slots("report").lines[0].startswith("SLOT slot-01 HELD A-1 ")


def test_give_refuses_commits_on_no_branch_until_they_are_kept(tmp_path: Path) -> None:
    project = made(tmp_path, 1)
    slot = taken(project, "A-1")
    loose = project.commit("b.txt", cwd=slot)
    done = project.slots("give", "--holder", "A-1")
    assert done.exit == 1, done.describe()
    assert done.lines == [
        f"COMMITS_ON_NO_BRANCH slot-01: 1 commits on no branch, head {loose}",
        f'fix: keep them on a branch: git -C "{project.slot_text(1)}" switch -c <name>; then run the command again',
        "GIVE REFUSED (1)",
    ], done.describe()
    project.git("switch", "-q", "-c", "kept", cwd=slot)
    assert project.slots("give", "--holder", "A-1").exit == 0
    assert project.git("rev-parse", "refs/heads/kept").strip() == loose


def test_give_refuses_a_holder_that_holds_no_slot(tmp_path: Path) -> None:
    project = made(tmp_path, 1)
    taken(project, "A-1")
    done = project.slots("give", "--holder", "B-1")
    assert done.exit == 1, done.describe()
    assert done.lines == [
        "NOT_HOLDER B-1: holds no slot",
        f'fix: see who holds each slot: "{project.python_text()}" "{project.program_text()}" report --repo "{project.top}"',
        "GIVE REFUSED (1)",
    ], done.describe()


def test_give_with_a_file_that_cannot_be_removed_says_what_is_left_and_keeps_the_slot_held(tmp_path: Path) -> None:
    project = made(tmp_path, 1)
    slot = taken(project, "A-1")
    holder: subprocess.Popen[bytes] | None = None
    locked = slot / "held"
    if sys.platform == "win32":
        target = slot / "held.cache"
        code = "import sys,time;f=open(sys.argv[1],'w');print('open',flush=True);time.sleep(120)"
        holder = subprocess.Popen([sys.executable, "-c", code, str(target)], stdout=subprocess.PIPE)
        assert holder.stdout is not None and holder.stdout.readline().strip() == b"open"
        entry = "  !! held.cache"
    else:
        locked.mkdir()
        (locked / "inner.cache").write_text("cache\n", encoding="utf-8")
        locked.chmod(stat.S_IRUSR | stat.S_IXUSR)
        entry = "  !! held/"
    try:
        done = project.slots("give", "--holder", "A-1")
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
        "fix: stop the process that holds these files open, then run the command again; the slot stays held",
        "GIVE REFUSED (1)",
    ], done.describe()
    assert project.slots("report").lines[0].startswith("SLOT slot-01 HELD A-1 ")
    again = project.slots("give", "--holder", "A-1")
    assert again.exit == 0, again.describe()


def test_reclaim_first_shows_what_the_slot_holds_and_changes_nothing(tmp_path: Path) -> None:
    project = made(tmp_path, 1)
    head = project.head(project.root)
    slot = taken(project, "GONE-1")
    (slot / "new.txt").write_text("new\n", encoding="utf-8")
    (slot / "x.cache").write_text("cache\n", encoding="utf-8")
    done = project.slots("reclaim", "--slot", "slot-01")
    assert done.exit == 1, done.describe()
    assert re.fullmatch(f"SHOW slot-01 holder=GONE-1 since={TIME} commit={head} branch=-", done.lines[0]), done.describe()
    assert done.lines[1:] == [
        f"SHOW head {head} detached",
        "SHOW ?? new.txt",
        "SHOW !! x.cache",
        "SHOW commits on no branch: 0",
        "RECLAIM SHOWN slot-01: nothing was changed; to take it back from GONE-1, run again with --holder GONE-1",
    ], done.describe()
    assert (slot / "new.txt").is_file() and (slot / "x.cache").is_file()


def test_reclaim_with_the_holder_takes_back_a_slot_whose_work_is_safe(tmp_path: Path) -> None:
    project = made(tmp_path, 1)
    slot = taken(project, "GONE-1")
    (slot / "x.cache").write_text("cache\n", encoding="utf-8")
    done = project.slots("reclaim", "--slot", "slot-01", "--holder", "GONE-1")
    assert done.exit == 0, done.describe()
    assert done.lines[0].startswith("SHOW slot-01 holder=GONE-1 "), done.describe()
    assert done.lines[-1] == "RECLAIMED slot-01 from GONE-1"
    assert project.status(project.slot(1)) == []
    assert project.slots("report").lines[0] == "SLOT slot-01 FREE"


def test_reclaim_refuses_work_that_would_be_lost(tmp_path: Path) -> None:
    project = made(tmp_path, 1)
    slot = taken(project, "GONE-1")
    (slot / "new.txt").write_text("new\n", encoding="utf-8")
    done = project.slots("reclaim", "--slot", "slot-01", "--holder", "GONE-1")
    assert done.exit == 1, done.describe()
    assert "UNCOMMITTED slot-01: 1 changes would be lost" in done.lines, done.describe()
    assert done.lines[-1] == "RECLAIM REFUSED (1)"
    assert (slot / "new.txt").is_file()


def test_reclaim_refuses_a_holder_that_is_not_the_slots(tmp_path: Path) -> None:
    project = made(tmp_path, 1)
    taken(project, "GONE-1")
    done = project.slots("reclaim", "--slot", "slot-01", "--holder", "OTHER-1")
    assert done.exit == 1, done.describe()
    assert done.lines[-3:] == [
        "NOT_HOLDER slot-01: held by GONE-1, not OTHER-1",
        "fix: name the holder that the lines above show: --holder GONE-1",
        "RECLAIM REFUSED (1)",
    ], done.describe()
    assert project.slots("report").lines[0].startswith("SLOT slot-01 HELD GONE-1 ")


def test_report_lists_each_slot_with_its_holder_and_since_when(tmp_path: Path) -> None:
    project = made(tmp_path, 3)
    head = project.head(project.root)
    taken(project, "A-1", "--branch", "work")
    shutil.rmtree(project.slot(3))
    done = project.slots("report")
    assert done.exit == 0, done.describe()
    assert re.fullmatch(f"SLOT slot-01 HELD A-1 since {TIME} commit={head} branch=work", done.lines[0]), done.describe()
    assert done.lines[1:] == [
        "SLOT slot-02 FREE",
        "SLOT slot-03 MISSING",
        f'fix: the project\'s owner runs make again, which makes it again: "{project.python_text()}" "{project.program_text()}" make --repo "{project.top}"',
        "SLOTS PASS 3",
    ], done.describe()


def test_report_finds_a_stray_copy_and_says_so_by_its_exit(tmp_path: Path) -> None:
    project = made(tmp_path, 1)
    stray = f"{project.top}/.worktrees/89-review"
    project.git("worktree", "add", "-q", "--detach", stray, "HEAD")
    done = project.slots("report")
    assert done.exit == 1, done.describe()
    assert done.lines == [
        "SLOT slot-01 FREE",
        f"STRAY {stray}: a registered worktree that is not a slot",
        f'fix: git -C "{project.top}" worktree remove "{stray}"',
        "SLOTS FAIL (1)",
    ], done.describe()


def test_a_copy_outside_the_worktree_list_is_not_found(tmp_path: Path) -> None:
    project = made(tmp_path, 1)
    project.git("clone", "-q", "--no-hardlinks", str(project.root), str(project.root / ".worktrees" / "a-clone"))
    shutil.copytree(project.root, tmp_path / "copy", ignore=shutil.ignore_patterns(".worktrees"))
    done = project.slots("report")
    assert done.exit == 0, done.describe()
    assert done.lines == ["SLOT slot-01 FREE", "SLOTS PASS 1"], done.describe()


def test_report_in_a_project_without_the_mark_says_so(tmp_path: Path) -> None:
    project = made(tmp_path, 1)
    project.git("rm", "-q", "--", ".worktree-slots.json")
    done = project.slots("report")
    assert done.exit == 1, done.describe()
    assert done.lines == [
        f"NOT_MARKED {project.top}: no .worktree-slots.json: the project does not use fixed slots",
        f'fix: the project\'s owner runs this once: "{project.python_text()}" "{project.program_text()}" make --repo "{project.top}"',
        "SLOTS FAIL (1)",
    ], done.describe()


HANDED_TO_TICKET_89: tuple[str, ...] = (
    "Copying the project is any of these commands: `git clone` whose source is the project's top folder, a folder"
    " inside it, its git folder or the address of one of its remotes; `git worktree add` run in any folder of the"
    " project; a recursive copy whose source is the project's top folder. A clone of another repository is not"
    " copying the project.",
    "A project uses fixed slots when the file `.worktree-slots.json` stands at the top of its work tree or of the"
    " main worktree of its clone.",
    "    fix: this project uses fixed working copies; take one instead, and give it back when you are done:"
    ' "<python>" "<program>" take --repo "<top>" --holder <run id> --commit <commit>',
)


def test_the_reference_states_what_the_guard_of_ticket_89_reads() -> None:
    require(REFERENCE)
    text = REFERENCE.read_bytes().decode("utf-8").replace("\r\n", "\n")
    assert "\r" not in text
    lines = text.split("\n")
    for sentence in HANDED_TO_TICKET_89:
        if sentence.startswith("    "):
            assert lines.count(sentence) == 1, sentence
        else:
            assert text.count(sentence) == 1, sentence


def test_give_refuses_an_untracked_file_when_the_clone_hides_untracked_files(tmp_path: Path) -> None:
    project = made(tmp_path, 1)
    slot = taken(project, "A-1")
    project.git("config", "status.showUntrackedFiles", "no")
    (slot / "new.txt").write_text("new\n", encoding="utf-8")
    done = project.slots("give", "--holder", "A-1")
    assert done.exit == 1, done.describe()
    assert done.lines[:2] == ["UNCOMMITTED slot-01: 1 changes would be lost", "  ?? new.txt"], done.describe()
    assert (slot / "new.txt").is_file()
    shown = project.slots("reclaim", "--slot", "slot-01")
    assert "SHOW ?? new.txt" in shown.lines, shown.describe()
    project.git("config", "--unset", "status.showUntrackedFiles")
    Path(project.environment["GIT_CONFIG_GLOBAL"]).write_text("[status]\n\tshowUntrackedFiles = no\n", encoding="utf-8")
    stray = f"{project.top}/.worktrees/87-impl"
    project.git("worktree", "add", "-q", "--detach", stray, "HEAD")
    (Path(stray) / "notes.txt").write_text("mine\n", encoding="utf-8")
    report = project.slots("report")
    assert report.lines[1:3] == [
        f"STRAY {stray}: a registered worktree that is not a slot",
        "  1 changes would be lost",
    ], report.describe()
    assert (slot / "new.txt").is_file() and (Path(stray) / "notes.txt").is_file()


def test_give_does_not_remove_an_untracked_file_written_after_its_check(tmp_path: Path) -> None:
    project = made(tmp_path, 1)
    slot = taken(project, "A-1")
    common = Path(project.git("rev-parse", "--path-format=absolute", "--git-common-dir").strip())
    hook = common / "hooks" / "post-checkout"
    hook.parent.mkdir(exist_ok=True)
    hook.write_text("#!/bin/sh\necho late > late.txt\n", encoding="utf-8")
    hook.chmod(0o755)
    done = project.slots("give", "--holder", "A-1")
    assert (slot / "late.txt").is_file(), done.describe()
    assert done.lines == [
        "NOT_CLEANED slot-01: 1 entries could not be removed",
        "  ?? late.txt",
        "fix: stop the process that holds these files open, then run the command again; the slot stays held",
        "GIVE REFUSED (1)",
    ], done.describe()
    assert project.slots("report").lines[0].startswith("SLOT slot-01 HELD A-1 ")


def test_give_with_a_rebase_in_progress_keeps_the_slot_held(tmp_path: Path) -> None:
    project = made(tmp_path, 2)
    slot = taken(project, "A-1", "--branch", "feat")
    said = rebase_stopped(project, slot)
    refusal = [
        "NOT_CLEANED slot-01: 1 entries could not be removed",
        f"  {said}",
        f'fix: finish or stop what git names above in "{project.slot_text(1)}", then run the command again;'
        " the slot stays held",
    ]
    done = project.slots("give", "--holder", "A-1")
    assert done.exit == 1, done.describe()
    assert done.lines == [*refusal, "GIVE REFUSED (1)"], done.describe()
    assert project.slots("report").lines[0].startswith("SLOT slot-01 HELD A-1 ")
    other = project.slots("take", "--holder", "B-1", "--commit", project.head(project.root))
    assert other.lines[-1] == f"TAKEN {project.slot_text(2)}", other.describe()
    back = project.slots("reclaim", "--slot", "slot-01", "--holder", "A-1")
    assert back.exit == 1, back.describe()
    assert back.lines[-4:] == [*refusal, "RECLAIM REFUSED (1)"], back.describe()
    project.git("rebase", "--abort", cwd=slot)
    again = project.slots("give", "--holder", "A-1")
    assert again.exit == 0, again.describe()


def test_a_slot_whose_folder_stands_but_is_not_a_worktree_is_named_with_moving_it_away(tmp_path: Path) -> None:
    project = made(tmp_path, 2)
    slot = taken(project, "A-1")
    (slot / "work.txt").write_text("work\n", encoding="utf-8")
    (slot / ".git").unlink()
    move_fix = (
        "fix: move the folder out of the project, then the project's owner runs make again, which makes it again:"
        f' "{project.python_text()}" "{project.program_text()}" make --repo "{project.top}"'
    )
    report = project.slots("report")
    assert re.fullmatch(f"SLOT slot-01 MISSING held by A-1 since {TIME}", report.lines[0]), report.describe()
    assert report.lines[1:] == [move_fix, "SLOT slot-02 FREE", "SLOTS PASS 2"], report.describe()
    done = project.slots("give", "--holder", "A-1")
    assert done.lines == [
        "SLOT_MISSING slot-01: the slot's folder is gone or is not a worktree of this clone",
        move_fix,
        "GIVE REFUSED (1)",
    ], done.describe()
    shown = project.slots("reclaim", "--slot", "slot-01")
    assert shown.lines[1:] == [
        "SHOW folder is not a worktree",
        "RECLAIM SHOWN slot-01: nothing was changed; to take it back from A-1, run again with --holder A-1",
    ], shown.describe()
    moved = tmp_path / "moved"
    shutil.move(str(slot), str(moved))
    again = project.slots("make")
    assert again.exit == 0, again.describe()
    assert again.lines[0] == "SLOT slot-01 REMADE (was held by A-1)", again.describe()
    assert project.slots("report").lines == ["SLOT slot-01 FREE", "SLOT slot-02 FREE", "SLOTS PASS 2"]
    assert sorted(os.listdir(project.root / ".worktrees")) == ["slot-01", "slot-02"]
    assert (moved / "work.txt").is_file()


def test_report_lists_a_worktree_in_the_first_hosts_own_folder_on_a_line_of_its_own(tmp_path: Path) -> None:
    project = made(tmp_path, 1)
    host = f"{project.top}/.claude/worktrees/run-1"
    project.git("worktree", "add", "-q", "--detach", host, "HEAD")
    done = project.slots("report")
    assert done.exit == 0, done.describe()
    assert done.lines == [
        "SLOT slot-01 FREE",
        f"HOST {host}: in the first host's own worktree folder; not a stray",
        "SLOTS PASS 1",
    ], done.describe()
    assert project.slots("take", "--holder", "A-1", "--commit", "HEAD").exit == 0
