"""Ticket 90, items A and D: the one command that makes the fixed set of slots, and what it refuses."""

from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

from worktree_slots_support import MARK_NAME, Project, made, make_project


def slot_keys(project: Project) -> list[str]:
    return sorted(path.lower() for path in project.registered()[1:])


def test_make_makes_four_slots_by_default_and_stages_the_mark(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    done = project.slots("make")
    assert done.exit == 0, done.describe()
    assert done.lines == [
        "SLOT slot-01 MADE",
        "SLOT slot-02 MADE",
        "SLOT slot-03 MADE",
        "SLOT slot-04 MADE",
        f"MARK {MARK_NAME} count=4 staged",
        "SLOTS MADE 4",
    ], done.describe()
    assert slot_keys(project) == sorted(project.slot_text(n).lower() for n in range(1, 5))
    assert (project.root / MARK_NAME).read_bytes() == b'{"count": 4, "schema": 1}\n'
    assert project.git("diff", "--cached", "--name-only").split() == [MARK_NAME]
    head = project.head(project.root)
    for number in range(1, 5):
        assert project.head(project.slot(number)) == head
        assert project.branch(project.slot(number)) == "-"
        assert project.status(project.slot(number)) == []


def test_make_run_again_with_the_same_number_keeps_every_slot(tmp_path: Path) -> None:
    project = made(tmp_path, 2)
    (project.slot(1) / "kept.cache").write_text("cache\n", encoding="utf-8")
    done = project.slots("make")
    assert done.exit == 0, done.describe()
    assert done.lines == ["SLOT slot-01 KEPT", "SLOT slot-02 KEPT", f"MARK {MARK_NAME} count=2 staged", "SLOTS MADE 2"]
    assert (project.slot(1) / "kept.cache").is_file()
    assert len(project.registered()) == 3


def test_make_with_a_larger_number_adds_slots(tmp_path: Path) -> None:
    project = made(tmp_path, 2)
    done = project.slots("make", "--count", "3")
    assert done.exit == 0, done.describe()
    assert done.lines[:3] == ["SLOT slot-01 KEPT", "SLOT slot-02 KEPT", "SLOT slot-03 MADE"]
    assert slot_keys(project) == sorted(project.slot_text(n).lower() for n in range(1, 4))
    assert (project.root / MARK_NAME).read_bytes() == b'{"count": 3, "schema": 1}\n'


def test_make_with_a_smaller_number_removes_the_free_slots_above_it(tmp_path: Path) -> None:
    project = made(tmp_path, 3)
    done = project.slots("make", "--count", "1")
    assert done.exit == 0, done.describe()
    assert done.lines == [
        "SLOT slot-01 KEPT",
        "SLOT slot-02 REMOVED",
        "SLOT slot-03 REMOVED",
        f"MARK {MARK_NAME} count=1 staged",
        "SLOTS MADE 1",
    ], done.describe()
    assert slot_keys(project) == [project.slot_text(1).lower()]
    assert not project.slot(2).exists()


def test_make_with_a_smaller_number_refuses_while_a_slot_above_it_is_held(tmp_path: Path) -> None:
    project = made(tmp_path, 2)
    head = project.head(project.root)
    assert project.slots("take", "--holder", "A-1", "--commit", head).exit == 0
    assert project.slots("take", "--holder", "B-1", "--commit", head).exit == 0
    done = project.slots("make", "--count", "1")
    assert done.exit == 1, done.describe()
    assert done.lines[0].startswith("SLOT_HELD slot-02: held by B-1 since "), done.describe()
    assert done.lines[1].startswith("fix: the holder gives it back first: "), done.describe()
    assert done.lines[1].endswith(" give --repo \"" + project.top + "\" --holder B-1"), done.describe()
    assert done.lines[-1] == "MAKE REFUSED (1)"
    assert len(project.registered()) == 3
    assert (project.root / MARK_NAME).read_bytes() == b'{"count": 2, "schema": 1}\n'


def test_make_in_a_fresh_clone_reads_the_number_from_the_mark(tmp_path: Path) -> None:
    project = made(tmp_path, 3)
    clone = tmp_path / "clone"
    project.git("clone", "-q", "--no-hardlinks", str(project.root), str(clone))
    other = Project(clone, project.environment)
    done = other.slots("make")
    assert done.exit == 0, done.describe()
    assert done.lines[-1] == "SLOTS MADE 3"
    assert len(other.registered()) == 4


def test_make_remakes_a_slot_whose_folder_was_removed_by_hand_and_frees_it(tmp_path: Path) -> None:
    project = made(tmp_path, 2)
    head = project.head(project.root)
    assert project.slots("take", "--holder", "A-1", "--commit", head).exit == 0
    shutil.rmtree(project.slot(1))
    report = project.slots("report")
    assert "SLOT slot-01 MISSING held by A-1 since " in report.stdout, report.describe()
    done = project.slots("make")
    assert done.exit == 0, done.describe()
    assert done.lines[0] == "SLOT slot-01 REMADE (was held by A-1)", done.describe()
    assert project.status(project.slot(1)) == []
    assert project.slots("report").lines[0] == "SLOT slot-01 FREE"


def test_make_refuses_a_folder_at_a_slot_path_that_is_not_a_slot(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    (project.root / ".worktrees" / "slot-02").mkdir(parents=True)
    (project.root / ".worktrees" / "slot-02" / "notes.txt").write_text("mine\n", encoding="utf-8")
    done = project.slots("make", "--count", "2")
    assert done.exit == 1, done.describe()
    assert done.lines == [
        f"SLOT_PATH_TAKEN {project.slot_text(2)}: a folder that is not a slot of this clone",
        "fix: move the folder away, then run make again",
        "MAKE REFUSED (1)",
    ], done.describe()
    assert len(project.registered()) == 1
    assert not (project.root / MARK_NAME).exists()
    assert (project.root / ".worktrees" / "slot-02" / "notes.txt").is_file()


def test_make_refuses_when_the_folder_of_the_slots_is_not_ignored(tmp_path: Path) -> None:
    project = make_project(tmp_path, ignore="*.cache\n")
    done = project.slots("make")
    assert done.exit == 1, done.describe()
    assert done.lines == [
        "NOT_IGNORED .worktrees/: the folder of the slots is not ignored",
        "fix: add the line /.worktrees/ to the project's .gitignore, then run make again",
        "MAKE REFUSED (1)",
    ], done.describe()
    assert len(project.registered()) == 1
    assert not (project.root / MARK_NAME).exists()


def test_make_refuses_a_folder_of_the_slots_reached_through_a_link(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    target = tmp_path / "elsewhere"
    target.mkdir()
    link = project.root / ".worktrees"
    if sys.platform == "win32":
        import _winapi

        _winapi.CreateJunction(str(target), str(link))
    else:
        link.symlink_to(target, target_is_directory=True)
    done = project.slots("make")
    assert done.exit == 1, done.describe()
    assert done.lines[0] == f"REPARSE_POINT {project.top}/.worktrees: reached through a link or junction", done.describe()
    assert done.lines[-1] == "MAKE REFUSED (1)"
    assert list(target.iterdir()) == []
    assert len(project.registered()) == 1


def test_make_refuses_in_a_repository_without_a_commit(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    empty = tmp_path / "empty"
    empty.mkdir()
    other = Project(empty, project.environment)
    other.git("init", "-q", "-b", "main")
    (empty / ".gitignore").write_text("/.worktrees/\n", encoding="utf-8")
    done = other.slots("make")
    assert done.exit == 1, done.describe()
    assert done.lines == [
        f"NO_COMMIT {other.top}: the main worktree has no commit",
        "fix: make a first commit, then run make again",
        "MAKE REFUSED (1)",
    ], done.describe()


def test_make_refuses_a_mark_it_cannot_read_unless_a_number_is_given(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    (project.root / MARK_NAME).write_text(json.dumps({"count": "four", "schema": 1}) + "\n", encoding="utf-8")
    done = project.slots("make")
    assert done.exit == 1, done.describe()
    assert done.lines[0] == f"MARK_UNREADABLE {MARK_NAME}: not a mark of schema 1 with a count from 1 to 99"
    assert done.lines[-1] == "MAKE REFUSED (1)"
    assert len(project.registered()) == 1
    again = project.slots("make", "--count", "1")
    assert again.exit == 0, again.describe()
    assert (project.root / MARK_NAME).read_bytes() == b'{"count": 1, "schema": 1}\n'


USAGE: tuple[tuple[str, ...], ...] = (
    ("--count", "0"),
    ("--count", "100"),
    ("--count", "four"),
    ("--count", "2", "--count", "3"),
    ("--size", "2"),
    ("--count",),
    ("extra",),
)


def test_make_usage_errors_exit_3_and_print_nothing(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    for args in USAGE:
        done = project.slots("make", *args)
        assert done.exit == 3, (args, done.describe())
        assert done.stdout == "", args
    assert len(project.registered()) == 1
    assert not (project.root / MARK_NAME).exists()


def test_a_folder_outside_git_is_a_fault_and_prints_nothing(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    outside = tmp_path / "outside"
    outside.mkdir()
    assert project.git_result("rev-parse", "--git-dir", cwd=outside).exit != 0, "git finds a repository above the folder"
    for args in (["make"], ["report"], ["take", "--holder", "A-1", "--commit", "HEAD"], ["give", "--holder", "A-1"]):
        done = project.slots(*args, repo=outside)
        assert done.exit == 2, done.describe()
        assert done.stdout == ""
        assert done.stderr.strip() != ""


def test_make_refuses_to_remake_a_held_slot_with_commits_on_no_branch(tmp_path: Path) -> None:
    project = made(tmp_path, 1)
    head = project.head(project.root)
    assert project.slots("take", "--holder", "A-1", "--commit", head).exit == 0
    loose = project.commit("b.txt", cwd=project.slot(1))
    shutil.rmtree(project.slot(1))
    done = project.slots("make")
    assert done.exit == 1, done.describe()
    assert done.lines == [
        f"COMMITS_ON_NO_BRANCH slot-01: 1 commits on no branch, head {loose}",
        f'fix: keep them on a branch: git -C "{project.top}" branch <name> {loose}; then run make again',
        "MAKE REFUSED (1)",
    ], done.describe()
    project.git("branch", "kept", loose)
    again = project.slots("make")
    assert again.exit == 0, again.describe()
    assert again.lines[0] == "SLOT slot-01 REMADE (was held by A-1)", again.describe()


def test_make_with_a_smaller_number_refuses_a_free_slot_above_it_with_commits_on_no_branch(tmp_path: Path) -> None:
    project = made(tmp_path, 3)
    loose = project.commit("b.txt", cwd=project.slot(2))
    gone = project.commit("c.txt", cwd=project.slot(3))
    shutil.rmtree(project.slot(3))
    done = project.slots("make", "--count", "1")
    assert done.exit == 1, done.describe()
    assert done.lines == [
        f"COMMITS_ON_NO_BRANCH slot-02: 1 commits on no branch, head {loose}",
        f'fix: keep them on a branch: git -C "{project.top}" branch <name> {loose}; then run make again',
        f"COMMITS_ON_NO_BRANCH slot-03: 1 commits on no branch, head {gone}",
        f'fix: keep them on a branch: git -C "{project.top}" branch <name> {gone}; then run make again',
        "MAKE REFUSED (2)",
    ], done.describe()
    assert len(project.registered()) == 4
    assert (project.root / MARK_NAME).read_bytes() == b'{"count": 3, "schema": 1}\n'
    project.git("branch", "kept", loose)
    project.git("branch", "kept-too", gone)
    again = project.slots("make", "--count", "1")
    assert again.exit == 0, again.describe()
    assert again.lines[:3] == ["SLOT slot-01 KEPT", "SLOT slot-02 REMOVED", "SLOT slot-03 REMOVED"], again.describe()
    assert project.git("rev-parse", "refs/heads/kept").strip() == loose
    assert project.git("rev-parse", "refs/heads/kept-too").strip() == gone
