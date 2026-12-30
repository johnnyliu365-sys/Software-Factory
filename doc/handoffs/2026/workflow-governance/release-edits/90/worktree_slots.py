#!/usr/bin/env python3
"""Fixed working-copy slots of a project: make them once, take one, give it back, report.

The reference is `worktree-slots.md` beside this file. Python 3.11, standard library only.
Exit codes are those of every gate script: 0 pass, 1 refused or red, 2 tool fault, 3 usage error.

    python worktree_slots.py make    --repo DIR [--count N] [--lock-wait SECONDS]
    python worktree_slots.py take    --repo DIR --holder ID --commit REV [--branch NAME] [--lock-wait SECONDS]
    python worktree_slots.py give    --repo DIR --holder ID [--lock-wait SECONDS]
    python worktree_slots.py reclaim --repo DIR --slot NAME [--holder ID] [--lock-wait SECONDS]
    python worktree_slots.py report  --repo DIR
"""

from __future__ import annotations

import enum
import json
import math
import os
import re
import stat
import subprocess
import sys
import time
from contextlib import contextmanager
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Final, Iterator, NewType, Sequence

Holder = NewType("Holder", str)
CommitId = NewType("CommitId", str)

PYTHON: Final[str] = Path(sys.executable).as_posix()
PROGRAM: Final[str] = Path(__file__).resolve().as_posix()

MARK_NAME: Final[str] = ".worktree-slots.json"
TABLE_NAME: Final[str] = "worktree-slots.json"
LOCK_NAME: Final[str] = "worktree-slots.lock"
DEFAULT_COUNT: Final[int] = 4
MAX_COUNT: Final[int] = 99
DEFAULT_LOCK_WAIT: Final[float] = 30.0
MAX_LOCK_WAIT: Final[float] = 3600.0
LOCK_POLL: Final[float] = 0.1
GIT_TIME_LIMIT: Final[float] = 900.0
NO_COMMIT_ID: Final[str] = "0" * 40
GIT_SELECTORS: Final[tuple[str, ...]] = (
    "GIT_DIR",
    "GIT_WORK_TREE",
    "GIT_INDEX_FILE",
    "GIT_COMMON_DIR",
    "GIT_OBJECT_DIRECTORY",
    "GIT_ALTERNATE_OBJECT_DIRECTORIES",
    "GIT_NAMESPACE",
    "GIT_PREFIX",
)

HOLDER_RE: Final[re.Pattern[str]] = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}")
COUNT_RE: Final[re.Pattern[str]] = re.compile(r"[0-9]{1,2}")
SLOT_RE: Final[re.Pattern[str]] = re.compile(r"slot-([0-9]{2})")
TIME_RE: Final[re.Pattern[str]] = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z")
SHA_RE: Final[re.Pattern[str]] = re.compile(r"[0-9a-f]{40}")


class Command(enum.Enum):
    MAKE = "make"
    TAKE = "take"
    GIVE = "give"
    RECLAIM = "reclaim"
    REPORT = "report"


class Option(enum.Enum):
    REPO = "--repo"
    COUNT = "--count"
    HOLDER = "--holder"
    COMMIT = "--commit"
    BRANCH = "--branch"
    SLOT = "--slot"
    LOCK_WAIT = "--lock-wait"


class Code(enum.Enum):
    MARK_UNREADABLE = "MARK_UNREADABLE"
    NOT_MARKED = "NOT_MARKED"
    NOT_IGNORED = "NOT_IGNORED"
    NO_COMMIT = "NO_COMMIT"
    REPARSE_POINT = "REPARSE_POINT"
    SLOT_PATH_TAKEN = "SLOT_PATH_TAKEN"
    SLOT_HELD = "SLOT_HELD"
    COMMITS_ON_NO_BRANCH = "COMMITS_ON_NO_BRANCH"
    STRAY = "STRAY"
    HOLDER_HAS_SLOT = "HOLDER_HAS_SLOT"
    COMMIT_UNKNOWN = "COMMIT_UNKNOWN"
    BRANCH_INVALID = "BRANCH_INVALID"
    BRANCH_IN_USE = "BRANCH_IN_USE"
    BRANCH_ELSEWHERE = "BRANCH_ELSEWHERE"
    NO_FREE_SLOT = "NO_FREE_SLOT"
    NOT_CLEANED = "NOT_CLEANED"
    NOT_HOLDER = "NOT_HOLDER"
    SLOT_MISSING = "SLOT_MISSING"
    UNCOMMITTED = "UNCOMMITTED"
    SLOT_UNKNOWN = "SLOT_UNKNOWN"
    SLOT_FREE = "SLOT_FREE"


class MarkKind(enum.Enum):
    MISSING = "missing"
    UNREADABLE = "unreadable"
    VALID = "valid"


class SlotAction(enum.Enum):
    MAKE = "make"
    REMAKE = "remake"
    REMOVE = "remove"


class Fault(Exception):
    """A tool fault: exit 2, the reason on standard error, nothing on standard output."""


class Usage(Exception):
    """A usage error: exit 3, nothing on standard output."""


@dataclass(frozen=True)
class Options:
    repo: str
    count: int | None = None
    holder: Holder | None = None
    commit: str | None = None
    branch: str | None = None
    slot: int | None = None
    lock_wait: float = DEFAULT_LOCK_WAIT


@dataclass(frozen=True)
class Outcome:
    lines: list[str]
    exit: int


@dataclass(frozen=True)
class Refusal:
    """One red line `<CODE> <subject>: <detail>`, its detail lines and its one `fix:` line."""

    code: Code
    subject: str
    detail: str
    fix: str
    lines: tuple[str, ...] = ()

    def render(self) -> list[str]:
        shown = [f"{self.code.value} {self.subject}: {self.detail}"]
        shown.extend(f"  {line}" for line in self.lines)
        shown.append(f"fix: {self.fix}")
        return shown


@dataclass(frozen=True)
class GitResult:
    code: int
    out: str
    err: str

    def last_line(self) -> str:
        for text in (self.err, self.out):
            lines = [line.strip() for line in text.splitlines() if line.strip()]
            if lines:
                return lines[-1]
        return f"exit {self.code}"


@dataclass(frozen=True)
class Worktree:
    path: str
    head: str
    branch: str | None
    bare: bool
    locked: bool
    prunable: bool


@dataclass(frozen=True)
class Held:
    holder: Holder
    since: str
    commit: CommitId
    branch: str | None


@dataclass(frozen=True)
class Mark:
    kind: MarkKind
    count: int = 0


@dataclass(frozen=True)
class Project:
    top: str
    common: str
    entries: list[Worktree] = field(default_factory=list)


# ---------------------------------------------------------------------------------------------------------------
# git


def git_environment() -> dict[str, str]:
    return {name: value for name, value in os.environ.items() if name not in GIT_SELECTORS}


def git(cwd: str, *args: str) -> GitResult:
    try:
        done = subprocess.run(
            ["git", *args],
            cwd=cwd,
            env=git_environment(),
            capture_output=True,
            stdin=subprocess.DEVNULL,
            timeout=GIT_TIME_LIMIT,
        )
    except (OSError, subprocess.SubprocessError) as error:
        raise Fault(f"git cannot be run: {error}") from error
    return GitResult(done.returncode, done.stdout.decode("utf-8", "replace"), done.stderr.decode("utf-8", "replace"))


def git_ok(cwd: str, *args: str) -> str:
    done = git(cwd, *args)
    if done.code != 0:
        raise Fault(f"git {' '.join(args)} failed in {cwd}: {done.last_line()}")
    return done.out


def parse_worktrees(text: str) -> list[Worktree]:
    records: list[list[str]] = []
    current: list[str] = []
    for item in text.split("\0"):
        if item == "":
            if current:
                records.append(current)
                current = []
        else:
            current.append(item)
    if current:
        records.append(current)
    found: list[Worktree] = []
    for record in records:
        path = ""
        head = NO_COMMIT_ID
        branch: str | None = None
        bare = locked = prunable = False
        for item in record:
            if item.startswith("worktree "):
                path = item[len("worktree "):]
            elif item.startswith("HEAD "):
                head = item[len("HEAD "):]
            elif item.startswith("branch "):
                branch = item[len("branch "):]
            elif item == "bare":
                bare = True
            elif item == "locked" or item.startswith("locked "):
                locked = True
            elif item == "prunable" or item.startswith("prunable "):
                prunable = True
        if path == "":
            raise Fault("git worktree list printed a record without a path")
        found.append(Worktree(path, head, branch, bare, locked, prunable))
    return found


def list_worktrees(cwd: str) -> list[Worktree]:
    return parse_worktrees(git_ok(cwd, "worktree", "list", "--porcelain", "-z"))


def open_project(repo: str) -> Project:
    inside = git_ok(repo, "rev-parse", "--is-inside-work-tree").strip()
    if inside != "true":
        raise Fault(f"{repo} is not in a work tree")
    common = git_ok(repo, "rev-parse", "--path-format=absolute", "--git-common-dir").strip()
    entries = list_worktrees(repo)
    if not entries or entries[0].bare:
        raise Fault(f"{repo} is in a bare repository or has no main worktree")
    return Project(entries[0].path, common, entries)


def status_lines(cwd: str, ignored: bool) -> list[str]:
    args = ["status", "--porcelain", "--ignored"] if ignored else ["status", "--porcelain"]
    return [line for line in git_ok(cwd, *args).split("\n") if line != ""]


def count_off_branch(cwd: str, head: str, taken: str | None) -> int:
    args = ["rev-list", "--count", head, "--not", "--branches", "--tags", "--remotes"]
    if taken is not None:
        args.append(taken)
    text = git_ok(cwd, *args).strip()
    if not text.isdigit():
        raise Fault(f"git rev-list --count printed {text!r}")
    return int(text)


def resolve_commit(top: str, rev: str) -> CommitId | None:
    if rev.startswith("-"):
        return None
    done = git(top, "rev-parse", "--verify", "--quiet", f"{rev}^{{commit}}")
    text = done.out.strip()
    if done.code != 0 or not SHA_RE.fullmatch(text):
        return None
    return CommitId(text)


def branch_tip(top: str, name: str) -> CommitId | None:
    done = git(top, "rev-parse", "--verify", "--quiet", f"refs/heads/{name}")
    text = done.out.strip()
    if done.code != 0 or not SHA_RE.fullmatch(text):
        return None
    return CommitId(text)


def valid_branch_name(top: str, name: str) -> bool:
    if name == "" or name.startswith("-") or "\0" in name:
        return False
    done = git(top, "check-ref-format", "--branch", name)
    return done.code == 0 and done.out.strip() == name


# ---------------------------------------------------------------------------------------------------------------
# paths


def normal(path: str) -> str:
    text = os.path.normpath(path).replace("\\", "/")
    return text.casefold() if sys.platform == "win32" else text


def slot_name(number: int) -> str:
    return f"slot-{number:02d}"


def slot_path(top: str, number: int) -> str:
    return f"{top}/.worktrees/{slot_name(number)}"


def is_link(path: str) -> bool:
    try:
        if sys.platform == "win32":
            return bool(os.lstat(path).st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT)
        return os.path.islink(path)
    except OSError:
        return False


def registered_map(entries: Sequence[Worktree]) -> dict[str, Worktree]:
    return {normal(entry.path): entry for entry in entries[1:]}


def slot_present(project: Project, number: int) -> bool:
    """A slot is present when it is registered, its folder exists and neither it nor `.worktrees` is a link."""
    path = slot_path(project.top, number)
    entry = registered_map(project.entries).get(normal(path))
    if entry is None or entry.prunable or not os.path.isdir(path):
        return False
    return not is_link(path) and not is_link(f"{project.top}/.worktrees")


# ---------------------------------------------------------------------------------------------------------------
# the mark, the table and the lock


def read_mark(top: str) -> Mark:
    path = f"{top}/{MARK_NAME}"
    if not os.path.lexists(path):
        return Mark(MarkKind.MISSING)
    try:
        text = Path(path).read_bytes().decode("utf-8")
        raw: object = json.loads(text)
    except (OSError, ValueError):
        return Mark(MarkKind.UNREADABLE)
    if not isinstance(raw, dict) or set(raw.keys()) != {"count", "schema"}:
        return Mark(MarkKind.UNREADABLE)
    schema: object = raw.get("schema")
    count: object = raw.get("count")
    if isinstance(schema, bool) or schema != 1 or isinstance(count, bool) or not isinstance(count, int):
        return Mark(MarkKind.UNREADABLE)
    if not 1 <= count <= MAX_COUNT:
        return Mark(MarkKind.UNREADABLE)
    return Mark(MarkKind.VALID, count)


def mark_text(count: int) -> bytes:
    return (json.dumps({"count": count, "schema": 1})).encode("utf-8") + b"\n"


def program_command(top: str, command: str, *rest: str) -> str:
    tail = "".join(f" {item}" for item in rest)
    return f'"{PYTHON}" "{PROGRAM}" {command} --repo "{top}"{tail}'


def mark_fix(top: str) -> str:
    return f"write it again with {program_command(top, 'make', '--count', '<the number of slots>')}"


def mark_refusal(top: str, mark: Mark) -> Refusal | None:
    if mark.kind is MarkKind.MISSING:
        return Refusal(
            Code.NOT_MARKED,
            top,
            f"no {MARK_NAME}: the project does not use fixed slots",
            f"the project's owner runs this once: {program_command(top, 'make')}",
        )
    if mark.kind is MarkKind.UNREADABLE:
        return Refusal(
            Code.MARK_UNREADABLE, MARK_NAME, "not a mark of schema 1 with a count from 1 to 99", mark_fix(top)
        )
    return None


def now_text() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def table_fault(path: str, reason: str) -> Fault:
    return Fault(
        f"TABLE_UNREADABLE {path}: {reason}; nothing was changed; "
        "the file was written by hand or by another version of this program"
    )


def read_table(common: str) -> dict[int, Held]:
    path = f"{common}/{TABLE_NAME}"
    text: str | None = None
    for attempt in range(20):
        try:
            text = Path(path).read_bytes().decode("utf-8")
            break
        except FileNotFoundError:
            return {}
        except PermissionError:
            time.sleep(0.05)
        except (OSError, UnicodeDecodeError) as error:
            raise table_fault(path, str(error)) from error
    if text is None:
        raise table_fault(path, "the file cannot be read")
    try:
        raw: object = json.loads(text)
    except ValueError as error:
        raise table_fault(path, f"not JSON: {error}") from error
    if not isinstance(raw, dict) or set(raw.keys()) != {"schema", "slots"}:
        raise table_fault(path, "not a table of schema 1")
    schema: object = raw.get("schema")
    slots: object = raw.get("slots")
    if isinstance(schema, bool) or schema != 1 or not isinstance(slots, dict):
        raise table_fault(path, "not a table of schema 1")
    table: dict[int, Held] = {}
    for key, row in slots.items():
        matched = SLOT_RE.fullmatch(key) if isinstance(key, str) else None
        if matched is None or not isinstance(row, dict) or set(row.keys()) != {"branch", "commit", "holder", "since"}:
            raise table_fault(path, "a row is not of the form of schema 1")
        number = int(matched.group(1))
        holder: object = row.get("holder")
        since: object = row.get("since")
        commit: object = row.get("commit")
        branch: object = row.get("branch")
        if not (
            1 <= number <= MAX_COUNT
            and isinstance(holder, str)
            and HOLDER_RE.fullmatch(holder)
            and isinstance(since, str)
            and TIME_RE.fullmatch(since)
            and isinstance(commit, str)
            and SHA_RE.fullmatch(commit)
            and (branch is None or isinstance(branch, str))
        ):
            raise table_fault(path, f"the row of {key} is not of the form of schema 1")
        table[number] = Held(Holder(holder), since, CommitId(commit), branch if isinstance(branch, str) else None)
    return table


def write_table(common: str, table: dict[int, Held]) -> None:
    rows: dict[str, object] = {
        slot_name(number): {"branch": held.branch, "commit": held.commit, "holder": held.holder, "since": held.since}
        for number, held in sorted(table.items())
    }
    payload: dict[str, object] = {"schema": 1, "slots": rows}
    data = (json.dumps(payload, indent=2, sort_keys=True) + "\n").encode("utf-8")
    final = f"{common}/{TABLE_NAME}"
    temporary = f"{common}/{TABLE_NAME}.tmp"
    Path(temporary).write_bytes(data)
    for attempt in range(20):
        try:
            os.replace(temporary, final)
            return
        except PermissionError:
            if attempt == 19:
                raise
            time.sleep(0.05)


@contextmanager
def locked(common: str, command: Command, who: str, wait: float) -> Iterator[None]:
    path = f"{common}/{LOCK_NAME}"
    deadline = time.monotonic() + wait
    while True:
        try:
            descriptor = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            break
        except (FileExistsError, PermissionError) as error:
            if time.monotonic() >= deadline:
                try:
                    content = Path(path).read_bytes().decode("utf-8", "replace").strip()
                except OSError:
                    content = str(error)
                raise Fault(
                    f"LOCK_BUSY {path}: {content}; if no worktree_slots.py command is running, remove that file"
                ) from error
            time.sleep(LOCK_POLL)
    try:
        with os.fdopen(descriptor, "wb") as handle:
            handle.write(f"{command.value} {who} pid={os.getpid()} since={now_text()}\n".encode("utf-8"))
        yield
    finally:
        try:
            os.remove(path)
        except OSError:
            pass


# ---------------------------------------------------------------------------------------------------------------
# output


def refused(command: Command, refusals: Sequence[Refusal]) -> Outcome:
    lines: list[str] = []
    for refusal in refusals:
        lines.extend(refusal.render())
    lines.append(f"{command.value.upper()} REFUSED ({len(refusals)})")
    return Outcome(lines, 1)


def report_fix(top: str) -> str:
    return f"see who holds each slot: {program_command(top, 'report')}"


def give_fix(top: str, holder: str) -> str:
    return program_command(top, "give", "--holder", holder)


def missing_fix(top: str) -> str:
    return f"the project's owner runs make again, which makes it again: {program_command(top, 'make')}"


# ---------------------------------------------------------------------------------------------------------------
# stray copies


def describe_stray(top: str, entry: Worktree) -> Refusal:
    detail = "a registered worktree that is not a slot"
    if entry.prunable:
        return Refusal(Code.STRAY, entry.path, f"{detail}; its folder is gone", f'git -C "{top}" worktree prune')
    if entry.locked:
        return Refusal(
            Code.STRAY,
            entry.path,
            f"{detail}; it is locked",
            f'git -C "{top}" worktree unlock "{entry.path}"; then run the command again',
        )
    lines: list[str] = []
    changes = len(status_lines(entry.path, False))
    if changes > 0:
        lines.append(f"{changes} changes would be lost")
    if entry.head != NO_COMMIT_ID:
        loose = count_off_branch(entry.path, "HEAD", None)
        if loose > 0:
            lines.append(f"{loose} commits on no branch, head {entry.head}")
    remove = f'git -C "{top}" worktree remove "{entry.path}"'
    if lines:
        fix = (
            "keep its work first: commit or remove its changes, and keep its commits on a branch with"
            f' git -C "{entry.path}" switch -c <name>; then: {remove}'
        )
    else:
        fix = remove
    return Refusal(Code.STRAY, entry.path, detail, fix, tuple(lines))


def stray_refusals(project: Project, count: int) -> list[Refusal]:
    slots = {normal(slot_path(project.top, number)) for number in range(1, count + 1)}
    exempt = normal(project.top) + "/.claude/worktrees/"
    found: list[Refusal] = []
    for entry in project.entries[1:]:
        key = normal(entry.path)
        if key in slots or (key.startswith(exempt) and len(key) > len(exempt)):
            continue
        found.append(describe_stray(project.top, entry))
    return found


# ---------------------------------------------------------------------------------------------------------------
# make


def run_slot_git(project: Project, action: SlotAction, number: int) -> str | None:
    """Make, make again or remove one slot; None when it is done, else git's last line."""
    path = slot_path(project.top, number)
    if action is SlotAction.MAKE:
        done = git(project.top, "worktree", "add", "--detach", path, "HEAD")
    elif action is SlotAction.REMAKE:
        done = git(project.top, "worktree", "add", "--force", "--detach", path, "HEAD")
    else:
        done = git(project.top, "worktree", "remove", path)
    return None if done.code == 0 else done.last_line()


def make_refusals(project: Project, count: int, table: dict[int, Held]) -> list[Refusal]:
    top = project.top
    links = [f"{top}/.worktrees"] + [slot_path(top, number) for number in range(1, count + 1)]
    reparse = [
        Refusal(Code.REPARSE_POINT, path, "reached through a link or junction", "remove the link and run make again; make creates the folder")
        for path in links
        if is_link(path)
    ]
    if reparse:
        return reparse
    found: list[Refusal] = []
    if git(top, "check-ignore", "-q", "--no-index", ".worktrees/slot-01").code != 0:
        found.append(
            Refusal(
                Code.NOT_IGNORED,
                ".worktrees/",
                "the folder of the slots is not ignored",
                "add the line /.worktrees/ to the project's .gitignore, then run make again",
            )
        )
    if git(top, "rev-parse", "--verify", "--quiet", "HEAD").code != 0:
        found.append(
            Refusal(Code.NO_COMMIT, top, "the main worktree has no commit", "make a first commit, then run make again")
        )
    registered = registered_map(project.entries)
    for number in range(1, count + 1):
        path = slot_path(top, number)
        if os.path.lexists(path) and normal(path) not in registered:
            found.append(
                Refusal(Code.SLOT_PATH_TAKEN, path, "a folder that is not a slot of this clone", "move the folder away, then run make again")
            )
    for number, held in sorted(table.items()):
        if number > count:
            found.append(
                Refusal(
                    Code.SLOT_HELD,
                    slot_name(number),
                    f"held by {held.holder} since {held.since}",
                    f"the holder gives it back first: {give_fix(top, held.holder)}",
                )
            )
    for number in range(1, count + 1):
        entry = registered.get(normal(slot_path(top, number)))
        if entry is None or not entry.prunable or entry.head == NO_COMMIT_ID:
            continue
        held_row = table.get(number)
        loose = count_off_branch(top, entry.head, held_row.commit if held_row is not None else None)
        if loose > 0:
            found.append(
                Refusal(
                    Code.COMMITS_ON_NO_BRANCH,
                    slot_name(number),
                    f"{loose} commits on no branch, head {entry.head}",
                    f'keep them on a branch: git -C "{top}" branch <name> {entry.head}; then run make again',
                )
            )
    return found


def command_make(options: Options) -> Outcome:
    project = open_project(options.repo)
    top = project.top
    mark = read_mark(top)
    if options.count is None:
        problem = mark_refusal(top, mark)
        if mark.kind is MarkKind.UNREADABLE and problem is not None:
            return refused(Command.MAKE, [problem])
    count = options.count if options.count is not None else (mark.count if mark.kind is MarkKind.VALID else DEFAULT_COUNT)
    with locked(project.common, Command.MAKE, "-", options.lock_wait):
        table = read_table(project.common)
        project = Project(top, project.common, list_worktrees(top))
        refusals = make_refusals(project, count, table)
        if refusals:
            return refused(Command.MAKE, refusals)
        lines: list[str] = []
        failures = 0
        freed = False
        registered = registered_map(project.entries)
        for number in range(1, count + 1):
            path = slot_path(top, number)
            entry = registered.get(normal(path))
            if entry is not None and not entry.prunable and os.path.isdir(path):
                lines.append(f"SLOT {slot_name(number)} KEPT")
                continue
            action = SlotAction.MAKE if entry is None else SlotAction.REMAKE
            problem_text = run_slot_git(project, action, number)
            if problem_text is not None:
                failures += 1
                lines.append(f"NOT_DONE {slot_name(number)}: {action.value}: {problem_text}")
                continue
            word = "MADE" if action is SlotAction.MAKE else "REMADE"
            was = table.pop(number, None)
            freed = freed or was is not None
            suffix = f" (was held by {was.holder})" if was is not None else ""
            lines.append(f"SLOT {slot_name(number)} {word}{suffix}")
        for number in range(count + 1, MAX_COUNT + 1):
            if normal(slot_path(top, number)) not in registered:
                continue
            problem_text = run_slot_git(project, SlotAction.REMOVE, number)
            if problem_text is not None:
                failures += 1
                lines.append(f"NOT_DONE {slot_name(number)}: {SlotAction.REMOVE.value}: {problem_text}")
            else:
                lines.append(f"SLOT {slot_name(number)} REMOVED")
        if freed:
            write_table(project.common, table)
        Path(f"{top}/{MARK_NAME}").write_bytes(mark_text(count))
        git_ok(top, "add", "--", MARK_NAME)
        lines.append(f"MARK {MARK_NAME} count={count} staged")
        if failures > 0:
            lines.append(f"MAKE INCOMPLETE ({failures})")
            return Outcome(lines, 1)
        lines.append(f"SLOTS MADE {count}")
        return Outcome(lines, 0)


# ---------------------------------------------------------------------------------------------------------------
# cleaning, giving back


def clean_entries(path: str, commit: CommitId | None, detach_first: bool) -> list[str]:
    """Clean a slot and return what could not be removed; empty when the slot is clean."""
    if commit is not None:
        git(path, "reset", "--hard")
        git(path, "clean", "-fdx")
        git(path, "switch", "--detach", "--discard-changes", commit)
    else:
        if detach_first:
            git(path, "switch", "--detach")
        git(path, "clean", "-fdx")
    left = status_lines(path, True)
    if commit is not None:
        head = git_ok(path, "rev-parse", "HEAD").strip()
        if head != commit:
            left.append(f"HEAD is {head}, not {commit}")
    elif git(path, "symbolic-ref", "--quiet", "HEAD").code == 0:
        left.append("the slot is still on a branch")
    return left


def not_cleaned(number: int, left: Sequence[str], stays: str) -> Refusal:
    return Refusal(
        Code.NOT_CLEANED,
        slot_name(number),
        f"{len(left)} entries could not be removed",
        f"stop the process that holds these files open, then run the command again; the slot stays {stays}",
        tuple(left),
    )


def release_refusals(project: Project, number: int, held: Held) -> list[Refusal]:
    top = project.top
    path = slot_path(top, number)
    if not slot_present(project, number):
        return [
            Refusal(
                Code.SLOT_MISSING,
                slot_name(number),
                "the slot's folder is gone or is not a worktree of this clone",
                missing_fix(top),
            )
        ]
    found: list[Refusal] = []
    changes = status_lines(path, False)
    if changes:
        found.append(
            Refusal(
                Code.UNCOMMITTED,
                slot_name(number),
                f"{len(changes)} changes would be lost",
                f'commit them on a branch, or remove them yourself, in "{path}"; then run the command again',
                tuple(changes),
            )
        )
    loose = count_off_branch(path, "HEAD", held.commit)
    if loose > 0:
        head = git_ok(path, "rev-parse", "HEAD").strip()
        found.append(
            Refusal(
                Code.COMMITS_ON_NO_BRANCH,
                slot_name(number),
                f"{loose} commits on no branch, head {head}",
                f'keep them on a branch: git -C "{path}" switch -c <name>; then run the command again',
            )
        )
    return found


def release(project: Project, number: int, held: Held, table: dict[int, Held]) -> Refusal | None:
    """Detach and clean a slot whose checks passed, and drop it from the table; a refusal when it cannot be cleaned."""
    left = clean_entries(slot_path(project.top, number), None, True)
    if left:
        return not_cleaned(number, left, "held")
    del table[number]
    write_table(project.common, table)
    return None


def command_give(options: Options) -> Outcome:
    project = open_project(options.repo)
    holder = options.holder
    if holder is None:
        raise Usage("--holder is missing")
    with locked(project.common, Command.GIVE, holder, options.lock_wait):
        table = read_table(project.common)
        project = Project(project.top, project.common, list_worktrees(project.top))
        number = next((key for key, row in sorted(table.items()) if row.holder == holder), None)
        if number is None:
            return refused(
                Command.GIVE,
                [Refusal(Code.NOT_HOLDER, holder, "holds no slot", report_fix(project.top))],
            )
        held = table[number]
        refusals = release_refusals(project, number, held)
        if refusals:
            return refused(Command.GIVE, refusals)
        problem = release(project, number, held, table)
        if problem is not None:
            return refused(Command.GIVE, [problem])
        return Outcome([f"GIVEN {slot_name(number)} holder={holder}"], 0)


def branch_text(branch: str | None) -> str:
    return branch if branch is not None else "-"


def command_reclaim(options: Options) -> Outcome:
    project = open_project(options.repo)
    top = project.top
    number = options.slot
    if number is None:
        raise Usage("--slot is missing")
    mark = read_mark(top)
    problem = mark_refusal(top, mark)
    if problem is not None:
        return refused(Command.RECLAIM, [problem])
    with locked(project.common, Command.RECLAIM, slot_name(number), options.lock_wait):
        table = read_table(project.common)
        project = Project(top, project.common, list_worktrees(top))
        if number > mark.count:
            return refused(
                Command.RECLAIM,
                [
                    Refusal(
                        Code.SLOT_UNKNOWN,
                        slot_name(number),
                        f"the project has {mark.count} slots",
                        f"name a slot from slot-01 to {slot_name(mark.count)}",
                    )
                ],
            )
        held = table.get(number)
        if held is None:
            return refused(
                Command.RECLAIM,
                [Refusal(Code.SLOT_FREE, slot_name(number), "held by nobody", report_fix(top))],
            )
        path = slot_path(top, number)
        lines = [
            f"SHOW {slot_name(number)} holder={held.holder} since={held.since} commit={held.commit}"
            f" branch={branch_text(held.branch)}"
        ]
        if slot_present(project, number):
            entry = registered_map(project.entries)[normal(path)]
            where = entry.branch.removeprefix("refs/heads/") if entry.branch is not None else "detached"
            head = git_ok(path, "rev-parse", "HEAD").strip()
            lines.append(f"SHOW head {head} {where}")
            lines.extend(f"SHOW {line}" for line in status_lines(path, True))
            lines.append(f"SHOW commits on no branch: {count_off_branch(path, 'HEAD', held.commit)}")
        else:
            lines.append("SHOW folder missing")
        if options.holder is None:
            lines.append(
                f"RECLAIM SHOWN {slot_name(number)}: nothing was changed; to take it back from {held.holder},"
                f" run again with --holder {held.holder}"
            )
            return Outcome(lines, 1)
        if options.holder != held.holder:
            wrong = Refusal(
                Code.NOT_HOLDER,
                slot_name(number),
                f"held by {held.holder}, not {options.holder}",
                f"name the holder that the lines above show: --holder {held.holder}",
            )
            outcome = refused(Command.RECLAIM, [wrong])
            return Outcome(lines + outcome.lines, 1)
        refusals = release_refusals(project, number, held)
        if not refusals:
            cleaning = release(project, number, held, table)
            if cleaning is not None:
                refusals = [cleaning]
        if refusals:
            outcome = refused(Command.RECLAIM, refusals)
            return Outcome(lines + outcome.lines, 1)
        lines.append(f"RECLAIMED {slot_name(number)} from {held.holder}")
        return Outcome(lines, 0)


# ---------------------------------------------------------------------------------------------------------------
# take


def command_take(options: Options) -> Outcome:
    project = open_project(options.repo)
    top = project.top
    holder = options.holder
    rev = options.commit
    if holder is None or rev is None:
        raise Usage("--holder or --commit is missing")
    mark = read_mark(top)
    problem = mark_refusal(top, mark)
    if problem is not None:
        return refused(Command.TAKE, [problem])
    count = mark.count
    with locked(project.common, Command.TAKE, holder, options.lock_wait):
        table = read_table(project.common)
        project = Project(top, project.common, list_worktrees(top))
        refusals = stray_refusals(project, count)
        for number, row in sorted(table.items()):
            if row.holder == holder:
                refusals.append(
                    Refusal(
                        Code.HOLDER_HAS_SLOT,
                        holder,
                        f"holds {slot_name(number)}",
                        f"use {slot_name(number)}, or give it back first: {give_fix(top, holder)}",
                    )
                )
                break
        commit = resolve_commit(top, rev)
        if commit is None:
            refusals.append(
                Refusal(
                    Code.COMMIT_UNKNOWN,
                    rev,
                    "names no commit of this clone",
                    "name a commit of this clone; fetch it first when it is on a remote",
                )
            )
        name = options.branch
        tip: CommitId | None = None
        if name is not None:
            if not valid_branch_name(top, name):
                refusals.append(Refusal(Code.BRANCH_INVALID, name, "not a valid branch name", "name a valid branch"))
            else:
                tip = branch_tip(top, name)
                if tip is not None:
                    for entry in project.entries:
                        if entry.branch == f"refs/heads/{name}":
                            refusals.append(
                                Refusal(
                                    Code.BRANCH_IN_USE,
                                    name,
                                    f"checked out in {entry.path}",
                                    "the holder of that worktree gives it back first, or name another branch",
                                )
                            )
                    if commit is not None and tip != commit:
                        refusals.append(
                            Refusal(
                                Code.BRANCH_ELSEWHERE,
                                name,
                                f"at {tip}, not {commit}",
                                "take the slot at the branch's tip, or name a new branch",
                            )
                        )
        chosen = next(
            (
                number
                for number in range(1, count + 1)
                if number not in table and slot_present(project, number)
            ),
            None,
        )
        if not refusals and chosen is None:
            details = tuple(
                f"HELD {slot_name(number)} {table[number].holder} since {table[number].since}"
                if number in table
                else f"MISSING {slot_name(number)}"
                for number in range(1, count + 1)
            )
            refusals.append(
                Refusal(
                    Code.NO_FREE_SLOT,
                    top,
                    f"{count} slots, none free",
                    "wait until a holder gives its slot back; for a holder that will not come back: "
                    + program_command(top, "reclaim", "--slot", "<slot>"),
                    details,
                )
            )
        if refusals:
            return refused(Command.TAKE, refusals)
        if chosen is None or commit is None:
            raise Fault("no slot was chosen")
        path = slot_path(top, chosen)
        left = clean_entries(path, commit, False)
        if left:
            return refused(Command.TAKE, [not_cleaned(chosen, left, "free")])
        if name is not None:
            if tip is not None:
                git(path, "switch", name)
            else:
                git(path, "switch", "-c", name)
            on = git(path, "symbolic-ref", "--quiet", "--short", "HEAD")
            head = git_ok(path, "rev-parse", "HEAD").strip()
            if on.code != 0 or on.out.strip() != name or head != commit:
                git(path, "switch", "--detach", commit)
                raise Fault(f"git could not put {slot_name(chosen)} on the branch {name} at {commit}; the slot stays free")
        table[chosen] = Held(holder, now_text(), commit, name)
        write_table(project.common, table)
        return Outcome(
            [
                f"SLOT {slot_name(chosen)} holder={holder} commit={commit} branch={branch_text(name)}",
                f"TAKEN {path}",
            ],
            0,
        )


# ---------------------------------------------------------------------------------------------------------------
# report


def command_report(options: Options) -> Outcome:
    project = open_project(options.repo)
    top = project.top
    mark = read_mark(top)
    problem = mark_refusal(top, mark)
    if problem is not None:
        return Outcome(problem.render() + ["SLOTS FAIL (1)"], 1)
    table = read_table(project.common)
    lines: list[str] = []
    for number in range(1, mark.count + 1):
        held = table.get(number)
        if not slot_present(project, number):
            suffix = f" held by {held.holder} since {held.since}" if held is not None else ""
            lines.append(f"SLOT {slot_name(number)} MISSING{suffix}")
            lines.append(f"fix: {missing_fix(top)}")
        elif held is None:
            lines.append(f"SLOT {slot_name(number)} FREE")
        else:
            lines.append(
                f"SLOT {slot_name(number)} HELD {held.holder} since {held.since} commit={held.commit}"
                f" branch={branch_text(held.branch)}"
            )
    strays = stray_refusals(project, mark.count)
    for stray in strays:
        lines.extend(stray.render())
    if strays:
        lines.append(f"SLOTS FAIL ({len(strays)})")
        return Outcome(lines, 1)
    lines.append(f"SLOTS PASS {mark.count}")
    return Outcome(lines, 0)


# ---------------------------------------------------------------------------------------------------------------
# arguments and main

ALLOWED: Final[dict[Command, tuple[Option, ...]]] = {
    Command.MAKE: (Option.REPO, Option.COUNT, Option.LOCK_WAIT),
    Command.TAKE: (Option.REPO, Option.HOLDER, Option.COMMIT, Option.BRANCH, Option.LOCK_WAIT),
    Command.GIVE: (Option.REPO, Option.HOLDER, Option.LOCK_WAIT),
    Command.RECLAIM: (Option.REPO, Option.SLOT, Option.HOLDER, Option.LOCK_WAIT),
    Command.REPORT: (Option.REPO,),
}
REQUIRED: Final[dict[Command, tuple[Option, ...]]] = {
    Command.MAKE: (Option.REPO,),
    Command.TAKE: (Option.REPO, Option.HOLDER, Option.COMMIT),
    Command.GIVE: (Option.REPO, Option.HOLDER),
    Command.RECLAIM: (Option.REPO, Option.SLOT),
    Command.REPORT: (Option.REPO,),
}


def parse_holder(text: str) -> Holder:
    if not HOLDER_RE.fullmatch(text):
        raise Usage(f"--holder {text!r} is not a run id")
    return Holder(text)


def parse_count(text: str) -> int:
    if not COUNT_RE.fullmatch(text) or not 1 <= int(text) <= MAX_COUNT:
        raise Usage(f"--count {text!r} is not a number from 1 to {MAX_COUNT}")
    return int(text)


def parse_slot(text: str) -> int:
    matched = SLOT_RE.fullmatch(text)
    if matched is None or not 1 <= int(matched.group(1)) <= MAX_COUNT:
        raise Usage(f"--slot {text!r} is not slot-NN")
    return int(matched.group(1))


def parse_wait(text: str) -> float:
    try:
        value = float(text)
    except ValueError as error:
        raise Usage(f"--lock-wait {text!r} is not a number") from error
    if not math.isfinite(value) or not 0 < value <= MAX_LOCK_WAIT:
        raise Usage(f"--lock-wait {text!r} is not above 0 and at most {MAX_LOCK_WAIT:g}")
    return value


def parse_arguments(argv: Sequence[str]) -> tuple[Command, Options]:
    if not argv:
        raise Usage("no command")
    try:
        command = Command(argv[0])
    except ValueError as error:
        raise Usage(f"unknown command {argv[0]!r}") from error
    given: dict[Option, str] = {}
    index = 1
    while index < len(argv):
        try:
            option = Option(argv[index])
        except ValueError as error:
            raise Usage(f"unknown option or extra argument {argv[index]!r}") from error
        if option not in ALLOWED[command]:
            raise Usage(f"{option.value} is not an option of {command.value}")
        if option in given:
            raise Usage(f"{option.value} is given twice")
        if index + 1 >= len(argv) or argv[index + 1].startswith("--"):
            raise Usage(f"{option.value} has no value")
        given[option] = argv[index + 1]
        index += 2
    for option in REQUIRED[command]:
        if option not in given:
            raise Usage(f"{option.value} is missing")
    repo = given[Option.REPO]
    if not os.path.isdir(repo):
        raise Usage(f"--repo {repo!r} is not a folder")
    commit = given.get(Option.COMMIT)
    if commit == "":
        raise Usage("--commit is empty")
    holder_text = given.get(Option.HOLDER)
    count_text = given.get(Option.COUNT)
    slot_text = given.get(Option.SLOT)
    wait_text = given.get(Option.LOCK_WAIT)
    return command, Options(
        repo=repo,
        count=parse_count(count_text) if count_text is not None else None,
        holder=parse_holder(holder_text) if holder_text is not None else None,
        commit=commit,
        branch=given.get(Option.BRANCH),
        slot=parse_slot(slot_text) if slot_text is not None else None,
        lock_wait=parse_wait(wait_text) if wait_text is not None else DEFAULT_LOCK_WAIT,
    )


def write_stream(stream: int, text: str) -> None:
    data = text.encode("utf-8")
    target = sys.stdout if stream == 1 else sys.stderr
    target.flush()
    target.buffer.write(data)
    target.buffer.flush()


def main(argv: Sequence[str]) -> int:
    try:
        command, options = parse_arguments(argv)
    except Usage as error:
        write_stream(2, f"usage error: {error}\n")
        return 3
    try:
        if command is Command.MAKE:
            outcome = command_make(options)
        elif command is Command.TAKE:
            outcome = command_take(options)
        elif command is Command.GIVE:
            outcome = command_give(options)
        elif command is Command.RECLAIM:
            outcome = command_reclaim(options)
        else:
            outcome = command_report(options)
    except Usage as error:
        write_stream(2, f"usage error: {error}\n")
        return 3
    except Fault as error:
        write_stream(2, f"{error}\n")
        return 2
    except Exception as error:  # a fault is never a pass
        write_stream(2, f"unexpected error: {type(error).__name__}: {error}\n")
        return 2
    write_stream(1, "".join(f"{line}\n" for line in outcome.lines))
    return outcome.exit


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
