"""Spec bundle runner: check a worktree, install a bundle, run its cells, verify a candidate, build a receipt.

usage:
  python spec_bundle_runner.py check    --bundle DIR --worktree DIR --out DIR
  python spec_bundle_runner.py install  --bundle DIR --worktree DIR --out DIR
  python spec_bundle_runner.py run      --bundle DIR --worktree DIR --out DIR --scratch DIR --run-id ID --group NAME
                                        [--lock-root DIR] [--lock-wait SECONDS]
  python spec_bundle_runner.py verify   --bundle DIR --worktree DIR --out DIR --candidate SHA
  python spec_bundle_runner.py receipt  --bundle DIR --worktree DIR --out DIR --candidate SHA --tool PATH [--tool PATH ...]
                                        [--extra-cell ID ...] [--statement FILE]
  python spec_bundle_runner.py boundary --ticket FILE CHANGE [CHANGE ...]

The one home of what each group does is references/spec-bundle.md, section 5. Every command but
`boundary` runs spec_bundle_lint.py (beside this file) on the bundle first and prints one step
line per step. Exit codes: 0 pass, 1 red, 2 tool fault, 3 usage error. Standard library only.
"""

from __future__ import annotations

import fnmatch
import hashlib
import io
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import time
import traceback
from collections.abc import Iterator, Sequence
from contextlib import contextmanager
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Final

LINT_SCRIPT: Final[str] = "spec_bundle_lint.py"
MANIFEST_NAME: Final[str] = "manifest.json"
FENCE: Final[str] = "`" * 4
FULL_SHA: Final[re.Pattern[str]] = re.compile(r"[0-9a-f]{40}")
ITEM: Final[re.Pattern[str]] = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")
CELL_ID: Final[re.Pattern[str]] = re.compile(r"[A-Z][A-Z0-9]{0,15}")
EXIT_LINE: Final[re.Pattern[str]] = re.compile(r"exit=-?[0-9]+")
EXIT_VALUE: Final[re.Pattern[str]] = re.compile(r"exit=(-?[0-9]+)")
STATEMENT_FIELD: Final[re.Pattern[str]] = re.compile(r"(cell|candidate|capture|exit):")
CHANGE: Final[re.Pattern[str]] = re.compile(r"([AMD]):([0-9]{6}):(.*)", re.DOTALL)
OBJECT_HEADER: Final[re.Pattern[str]] = re.compile(r"([0-9a-f]{40}|[0-9a-f]{64}) ([a-z]+) ([0-9]+)")
DRIVE: Final[re.Pattern[str]] = re.compile(r"[A-Za-z]:")
STEP_NAMES: Final[frozenset[str]] = frozenset(
    {"CHECK", "INSTALL", "LINT", "RED", "VERIFY", "RECEIPT", "STATEMENT", "USAGE"}
)
LOCK_NAME: Final[str] = "jas-fullsuite.lock"
OWNER_FILE: Final[str] = "owner.txt"
STALE_NANOSECONDS: Final[int] = 2700 * 1_000_000_000
DEFAULT_LOCK_WAIT: Final[float] = 3600.0
RELEASE_ATTEMPTS: Final[int] = 30
GIT_REPOSITORY_VARIABLES: Final[frozenset[str]] = frozenset(
    {
        "GIT_DIR",
        "GIT_WORK_TREE",
        "GIT_INDEX_FILE",
        "GIT_OBJECT_DIRECTORY",
        "GIT_ALTERNATE_OBJECT_DIRECTORIES",
        "GIT_COMMON_DIR",
        "GIT_NAMESPACE",
        "GIT_PREFIX",
    }
)


class UsageError(Exception):
    """A missing or unknown argument, or a value the command cannot work with: exit 3."""


class ToolFault(Exception):
    """git, the file system or a clone cannot serve the command: exit 2."""


# ----------------------------------------------------------------------------- output


def printable(text: str) -> str:
    """One line whatever the text holds: control characters are written as escapes."""
    return "".join(
        character if (character.isprintable() or character == " ") else character.encode("unicode_escape").decode("ascii")
        for character in text
    )


def render_capture(output: bytes, code: int) -> bytes:
    """Reference section 5.1: LF only, UTF-8 with `\\xhh` escapes, receipt-breaking lines escaped, then `exit=<n>`."""
    text = output.replace(b"\r\n", b"\n").replace(b"\r", b"\n").decode("utf-8", errors="backslashreplace")
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    rendered: list[str] = []
    for line in lines:
        bare = line.strip()
        if bare == FENCE or EXIT_LINE.fullmatch(bare) is not None:
            line = "\\" + line
        rendered.append(line + "\n")
    rendered.append(f"exit={code}\n")
    return "".join(rendered).encode("utf-8")


def write_capture(out: Path, name: str, output: bytes, code: int) -> Path:
    path = out / name
    try:
        path.write_bytes(render_capture(output, code))
    except OSError as error:
        raise ToolFault(f"cannot write the capture {path}: {error}") from error
    return path


def lines_output(lines: Sequence[str]) -> bytes:
    return "".join(line + "\n" for line in lines).encode("utf-8")


def step_line(step_id: str, code: int, capture: Path | None, expected: int | None = None) -> None:
    shown = "-" if capture is None else os.path.abspath(capture)
    middle = f" expected={expected}" if expected is not None and expected != code else ""
    print(f"{step_id} exit={code}{middle} capture={shown}", flush=True)


# ----------------------------------------------------------------------------- processes and git


def exit_code(returncode: int) -> int:
    return 128 - returncode if returncode < 0 else returncode


def execute(argv: Sequence[str], cwd: Path | None) -> tuple[bytes, int]:
    """Run one program with both streams on one pipe and an empty standard input."""
    try:
        completed = subprocess.run(
            list(argv),
            cwd=None if cwd is None else str(cwd),
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            env=dict(os.environ),
            check=False,
        )
    except (OSError, ValueError) as error:
        return f"NOT_STARTED {printable(str(error))}\n".encode("utf-8"), 127
    return completed.stdout, exit_code(completed.returncode)


def git_environment() -> dict[str, str]:
    return {key: value for key, value in os.environ.items() if key not in GIT_REPOSITORY_VARIABLES}


def git(repo: Path, *args: str, stdin: bytes | None = None, accept: tuple[int, ...] = (0,)) -> tuple[int, bytes]:
    argv = ["git", "-C", str(repo), "-c", "core.autocrlf=false", "-c", "core.quotepath=false", *args]
    try:
        completed = subprocess.run(
            argv,
            input=b"" if stdin is None else stdin,
            capture_output=True,
            env=git_environment(),
            check=False,
        )
    except (OSError, ValueError) as error:
        raise ToolFault(f"git cannot be started: {error}") from error
    if completed.returncode not in accept:
        detail = completed.stderr.decode("utf-8", errors="replace").strip()
        raise ToolFault(f"git {' '.join(args)} exited {completed.returncode}: {printable(detail)}")
    return completed.returncode, completed.stdout


def git_text(repo: Path, *args: str) -> str:
    return git(repo, *args)[1].decode("utf-8", errors="replace").strip()


def require_commit(repo: Path, revision: str) -> None:
    git(repo, "cat-file", "-e", f"{revision}^{{commit}}")


@dataclass(frozen=True)
class TreeEntry:
    """What `<revision>:<path>` names: nothing, a blob with its bytes, or another object."""

    kind: str
    data: bytes = b""


def entry_at(repo: Path, revision: str, path: str) -> TreeEntry:
    request = f"{revision}:{path}"
    if "\n" in request or "\r" in request:
        return TreeEntry("missing")
    _, reply = git(repo, "cat-file", "--batch", stdin=(request + "\n").encode("utf-8"))
    header, _, rest = reply.partition(b"\n")
    text = header.decode("utf-8", errors="replace")
    if text.endswith(" missing"):
        return TreeEntry("missing")
    matched = OBJECT_HEADER.fullmatch(text)
    if matched is None:
        raise ToolFault(f"git cat-file answered {printable(text)!r} for {printable(request)!r}")
    size = int(matched.group(3))
    if matched.group(2) != "blob":
        return TreeEntry(matched.group(2))
    if len(rest) < size:
        raise ToolFault(f"git cat-file gave {len(rest)} of {size} bytes for {printable(request)!r}")
    return TreeEntry("blob", rest[:size])


# ----------------------------------------------------------------------------- the manifest


@dataclass(frozen=True)
class FileEntry:
    file: str
    sha256: str
    install_to: str


@dataclass(frozen=True)
class EditEntry:
    target: str
    old: str
    old_sha256: str
    new: str
    new_sha256: str


@dataclass(frozen=True)
class Cell:
    id: str
    group: str
    argv: tuple[str, ...]
    cwd: str
    expect_exit: int | None
    capture: str
    host_lock: bool


@dataclass(frozen=True)
class Manifest:
    leaf: str
    base: str
    branch: str
    tests: tuple[FileEntry, ...]
    data: tuple[FileEntry, ...]
    edits: tuple[EditEntry, ...]
    cells: tuple[Cell, ...]


def _object(value: object, where: str) -> dict[str, object]:
    if not isinstance(value, dict):
        raise ToolFault(f"the manifest's {where} is not an object after the lint passed")
    return {str(key): item for key, item in value.items()}


def _list(value: object, where: str) -> list[object]:
    if not isinstance(value, list):
        raise ToolFault(f"the manifest's {where} is not a list after the lint passed")
    return list(value)


def _string(value: dict[str, object], key: str, where: str) -> str:
    item = value.get(key)
    if not isinstance(item, str):
        raise ToolFault(f"the manifest's {where}.{key} is not a string after the lint passed")
    return item


def read_manifest(bundle: Path) -> Manifest:
    try:
        loaded: object = json.loads((bundle / MANIFEST_NAME).read_bytes().decode("utf-8"))
    except (OSError, ValueError) as error:
        raise ToolFault(f"cannot read the manifest after the lint passed: {error}") from error
    top = _object(loaded, "top level")
    ticket = _object(top.get("ticket"), "ticket")

    def files(key: str) -> tuple[FileEntry, ...]:
        built: list[FileEntry] = []
        for index, item in enumerate(_list(top.get(key), key)):
            entry = _object(item, f"{key}[{index}]")
            where = f"{key}[{index}]"
            built.append(
                FileEntry(_string(entry, "file", where), _string(entry, "sha256", where), _string(entry, "install_to", where))
            )
        return tuple(built)

    edits: list[EditEntry] = []
    for index, item in enumerate(_list(top.get("edits"), "edits")):
        where = f"edits[{index}]"
        entry = _object(item, where)
        edits.append(
            EditEntry(
                _string(entry, "target", where),
                _string(entry, "old", where),
                _string(entry, "old_sha256", where),
                _string(entry, "new", where),
                _string(entry, "new_sha256", where),
            )
        )
    cells: list[Cell] = []
    for index, item in enumerate(_list(top.get("cells"), "cells")):
        where = f"cells[{index}]"
        entry = _object(item, where)
        argv = [part for part in _list(entry.get("argv"), f"{where}.argv") if isinstance(part, str)]
        expect = entry.get("expect_exit")
        host_lock = entry.get("host_lock")
        cells.append(
            Cell(
                _string(entry, "id", where),
                _string(entry, "group", where),
                tuple(argv),
                _string(entry, "cwd", where),
                expect if isinstance(expect, int) and not isinstance(expect, bool) else None,
                _string(entry, "capture", where),
                host_lock is True,
            )
        )
    return Manifest(
        _string(ticket, "leaf", "ticket"),
        _string(top, "base", "top level"),
        _string(top, "branch", "top level"),
        files("tests"),
        files("data"),
        tuple(edits),
        tuple(cells),
    )


def bundle_bytes(bundle: Path, relative: str, digest: str) -> bytes:
    """A bundle file's bytes, refused when they no longer have the digest the lint checked."""
    path = bundle / relative
    try:
        data = path.read_bytes()
    except OSError as error:
        raise ToolFault(f"cannot read the bundle file {path}: {error}") from error
    if hashlib.sha256(data).hexdigest() != digest:
        raise ToolFault(f"the bundle file {path} changed after the lint")
    return data


# ----------------------------------------------------------------------------- the lint first


def run_lint(bundle: Path, out: Path) -> int | None:
    """None when the lint passes; else the command's exit after the LINT step line."""
    lint_path = Path(__file__).resolve().with_name(LINT_SCRIPT)
    output, code = execute([sys.executable, "-I", "-X", "utf8", str(lint_path), str(bundle)], None)
    capture = write_capture(out, "LINT.txt", output, code)
    if code == 0:
        return None
    step_line("LINT", code, capture)
    return {1: 1, 3: 3}.get(code, 2)


# ----------------------------------------------------------------------------- check and install


def check_lines(worktree: Path, manifest: Manifest) -> tuple[list[str], bool]:
    head = git_text(worktree, "rev-parse", "--verify", "HEAD")
    code, raw = git(worktree, "symbolic-ref", "-q", "HEAD", accept=(0, 1))
    reference = raw.decode("utf-8", errors="replace").strip() if code == 0 else ""
    name = reference[len("refs/heads/") :] if reference.startswith("refs/heads/") else (reference or "HEAD")
    _, status = git(worktree, "status", "--porcelain", "--untracked-files=normal")
    dirty = sum(1 for line in status.split(b"\n") if line.strip())
    lines = [
        f"HEAD OK {head}" if head == manifest.base else f"HEAD MISMATCH {head} base={manifest.base}",
        f"BRANCH OK {name}" if reference == f"refs/heads/{manifest.branch}" else f"BRANCH MISMATCH {name} expected={manifest.branch}",
        "STATUS CLEAN" if dirty == 0 else f"STATUS DIRTY {dirty}",
    ]
    return lines, head == manifest.base and reference == f"refs/heads/{manifest.branch}" and dirty == 0


def command_check(options: Options) -> int:
    bundle, worktree, out = options.bundle(), options.worktree(), options.out()
    failed = run_lint(bundle, out)
    if failed is not None:
        return failed
    manifest = read_manifest(bundle)
    lines, ok = check_lines(worktree, manifest)
    code = 0 if ok else 1
    step_line("CHECK", code, write_capture(out, "CHECK.txt", lines_output(lines), code))
    return code


def count_occurrences(data: bytes, text: bytes) -> int:
    """How many times `text` occurs in `data`, overlapping occurrences included."""
    count = 0
    start = data.find(text)
    while start != -1:
        count += 1
        start = data.find(text, start + 1)
    return count


@dataclass(frozen=True)
class EditOutcome:
    line: str
    ok: bool
    result: bytes = b""


def apply_edits(repo: Path, base: str, target: str, edits: Sequence[tuple[bytes, bytes]]) -> EditOutcome:
    """V10: the target's blob at the base with each edit applied in order, or the line naming the failure."""
    entry = entry_at(repo, base, target)
    if entry.kind != "blob":
        return EditOutcome(f"EDIT MISSING {target}", False)
    data = entry.data
    for old, new in edits:
        found = count_occurrences(data, old)
        if found != 1:
            return EditOutcome(f"EDIT OLD_COUNT={found} {target}", False)
        data = data.replace(old, new, 1)
    return EditOutcome(f"EDIT OK {target}", True, data)


def edits_by_target(bundle: Path, manifest: Manifest) -> dict[str, list[tuple[bytes, bytes]]]:
    grouped: dict[str, list[tuple[bytes, bytes]]] = {}
    for edit in manifest.edits:
        old = bundle_bytes(bundle, edit.old, edit.old_sha256)
        new = bundle_bytes(bundle, edit.new, edit.new_sha256)
        grouped.setdefault(edit.target, []).append((old, new))
    return grouped


def command_install(options: Options) -> int:
    bundle, worktree, out = options.bundle(), options.worktree(), options.out()
    failed = run_lint(bundle, out)
    if failed is not None:
        return failed
    manifest = read_manifest(bundle)
    lines, ok = check_lines(worktree, manifest)
    if not ok:
        step_line("INSTALL", 1, write_capture(out, "INSTALL.txt", lines_output(lines), 1))
        return 1
    writes: list[tuple[str, bytes]] = []
    for word, entries in (("TEST", manifest.tests), ("DATA", manifest.data)):
        for entry in entries:
            writes.append((entry.install_to, bundle_bytes(bundle, entry.file, entry.sha256)))
            lines.append(f"{word} {entry.install_to}")
    all_applied = True
    for target, edits in edits_by_target(bundle, manifest).items():
        outcome = apply_edits(worktree, manifest.base, target, edits)
        lines.append(outcome.line)
        if outcome.ok:
            writes.append((target, outcome.result))
        else:
            all_applied = False
    if not all_applied:
        step_line("INSTALL", 1, write_capture(out, "INSTALL.txt", lines_output(lines), 1))
        return 1
    for relative, data in writes:
        path = worktree / relative
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        except OSError as error:
            raise ToolFault(f"cannot write {path}: {error}") from error
    step_line("INSTALL", 0, write_capture(out, "INSTALL.txt", lines_output(lines), 0))
    return 0


# ----------------------------------------------------------------------------- the host lock


class LockBusy(Exception):
    """The lock is being changed by another process right now (pitfall B2): look again at the next check."""


def first_line(data: bytes) -> str:
    lines = data.decode("utf-8", errors="replace").splitlines()
    return lines[0] if lines else ""


def unique_name(lock: Path, run_id: str, purpose: str) -> Path:
    return lock.with_name(f"{LOCK_NAME}.{run_id}-{purpose}-{os.getpid()}-{time.time_ns()}")


def observe(lock: Path) -> tuple[str | None, int] | None:
    """The owner's first line (None without owner.txt) and the time judged for staleness; None when gone."""
    owner = lock / OWNER_FILE
    try:
        modified = os.stat(owner).st_mtime_ns
        return first_line(owner.read_bytes()), modified
    except FileNotFoundError:
        pass
    except OSError as error:
        raise LockBusy(str(error)) from error
    try:
        return None, os.stat(lock).st_mtime_ns
    except FileNotFoundError:
        return None
    except OSError as error:
        raise LockBusy(str(error)) from error


def make_writable_and_remove(path: Path) -> bool:
    """Remove a tree the runner made; git's read-only object files get the write bit first (Windows)."""
    for _ in range(10):
        try:
            for folder, directories, files in os.walk(path):
                for name in [*directories, *files]:
                    entry = os.path.join(folder, name)
                    try:
                        mode = os.lstat(entry).st_mode
                        if not stat.S_ISLNK(mode):  # never follow a link out of the tree
                            os.chmod(entry, stat.S_IMODE(mode) | stat.S_IWRITE)
                    except OSError:
                        pass
            shutil.rmtree(path)
            return True
        except FileNotFoundError:
            return True
        except OSError:
            time.sleep(0.5)
    return not path.exists()


def try_take(lock: Path, run_id: str) -> bool:
    try:
        os.mkdir(lock)
    except OSError:
        return False
    try:
        (lock / OWNER_FILE).write_bytes(f"{run_id}\n".encode("utf-8"))
    except OSError:
        try:
            os.rmdir(lock)
        except OSError:
            pass
        return False
    return True


def break_if_stale(lock: Path, run_id: str) -> bool:
    """True when the lock was gone or a stale lock was moved away, so taking it is tried again at once."""
    try:
        seen = observe(lock)
    except LockBusy:
        return False
    if seen is None:
        return True
    if time.time_ns() - seen[1] <= STALE_NANOSECONDS:
        return False
    moved = unique_name(lock, run_id, "stale")
    try:
        os.rename(lock, moved)
    except FileNotFoundError:
        return True
    except OSError:
        return False
    try:
        again = observe(moved)
    except LockBusy:
        again = None
    if again == seen:
        if not make_writable_and_remove(moved):
            print(f"spec_bundle_runner.py: warning: cannot remove the stale lock moved to {moved}", file=sys.stderr)
        return True
    try:
        os.rename(moved, lock)
    except OSError:
        pass  # the lock path has been taken again: the moved lock stays under its unique name
    return True


def acquire_lock(root: Path, run_id: str, wait: float) -> Path | None:
    try:
        root.mkdir(parents=True, exist_ok=True)
    except OSError as error:
        raise ToolFault(f"cannot create the lock root {root}: {error}") from error
    lock = root / LOCK_NAME
    deadline = time.monotonic() + wait
    while True:
        if try_take(lock, run_id):
            return lock
        if break_if_stale(lock, run_id):
            if try_take(lock, run_id):
                return lock
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            return None
        time.sleep(min(1.0, remaining))


def release_lock(lock: Path, run_id: str) -> bool:
    """Release only a lock whose owner.txt still names this run; False when ours could not be removed."""
    for _ in range(RELEASE_ATTEMPTS):
        try:
            owner = first_line((lock / OWNER_FILE).read_bytes())
        except FileNotFoundError:
            return True
        except OSError:
            time.sleep(1.0)
            continue
        if owner != run_id:
            return True
        moved = unique_name(lock, run_id, "released")
        try:
            os.rename(lock, moved)
        except FileNotFoundError:
            return True
        except OSError:
            time.sleep(1.0)
            continue
        try:
            still_ours = first_line((moved / OWNER_FILE).read_bytes()) == run_id
        except FileNotFoundError:  # a lock without owner.txt was never read as this run's: give it back
            still_ours = False
        except OSError:
            still_ours = True
        if not still_ours:
            try:
                os.rename(moved, lock)
            except OSError:
                pass
            return True
        return make_writable_and_remove(moved)
    return False


# ----------------------------------------------------------------------------- run


@dataclass
class ClonePlace:
    """The one disposable clone `<scratch>/<run-id>-base` of a command, made when a cell first needs it."""

    path: Path
    made: bool = False
    left: bool = False

    def ensure(self, source: Path, base: str) -> Path:
        if not self.made:
            self.made = True
            try:
                completed = subprocess.run(
                    [
                        "git",
                        "-c",
                        "core.autocrlf=false",
                        "clone",
                        "-q",
                        "--no-hardlinks",
                        "--no-checkout",
                        "-c",
                        "core.autocrlf=false",
                        str(source),
                        str(self.path),
                    ],
                    capture_output=True,
                    env=git_environment(),
                    stdin=subprocess.DEVNULL,
                    check=False,
                )
            except OSError as error:
                raise ToolFault(f"git cannot be started for the clone: {error}") from error
            if completed.returncode != 0:
                detail = completed.stderr.decode("utf-8", errors="replace").strip()
                raise ToolFault(f"the clone {self.path} cannot be made: {printable(detail)}")
            git(self.path, "checkout", "-q", "--detach", base)
        return self.path


@contextmanager
def base_clone(scratch: Path, run_id: str) -> Iterator[ClonePlace]:
    place = ClonePlace(scratch / f"{run_id}-base")
    try:
        yield place
    finally:
        if place.made and not make_writable_and_remove(place.path):
            place.left = True


def substitute(item: str, values: dict[str, str]) -> str:
    for name, value in values.items():
        item = item.replace("{" + name + "}", value)
    return item


def command_run(options: Options) -> int:
    bundle, worktree, out = options.bundle(), options.worktree(), options.out()
    scratch = options.path("--scratch")
    run_id = options.run_id()
    group = options.value("--group")
    lock_root = options.optional_path("--lock-root")
    wait = options.lock_wait()
    failed = run_lint(bundle, out)
    if failed is not None:
        return failed
    manifest = read_manifest(bundle)
    cells = [cell for cell in manifest.cells if cell.group == group]
    if not cells:
        raise UsageError(f"the group {group!r} names no cell")
    if lock_root is None and any(cell.host_lock for cell in cells):
        raise UsageError(f"the group {group!r} has a host-lock cell and no --lock-root is given")
    try:
        scratch.mkdir(parents=True, exist_ok=True)
        present = [entry.name for entry in scratch.iterdir() if entry.name.startswith(f"{run_id}-")]
    except OSError as error:
        raise ToolFault(f"cannot read the scratch directory {scratch}: {error}") from error
    if present:
        raise ToolFault(f"the scratch directory already holds {', '.join(sorted(present))} of run {run_id}")
    values = {"python": sys.executable, "base": manifest.base, "head": git_text(worktree, "rev-parse", "--verify", "HEAD")}
    missed = False
    with base_clone(scratch, run_id) as clone:
        for cell in cells:
            cwd = worktree if cell.cwd == "worktree" else clone.ensure(worktree, manifest.base)
            argv = [substitute(item, values) for item in cell.argv]
            if cell.host_lock:
                assert lock_root is not None
                lock = acquire_lock(lock_root, run_id, wait)
                if lock is None:
                    print(f"{cell.id} lock=timeout capture=-", flush=True)
                    return 2
                try:
                    output, code = execute(argv, cwd)
                finally:
                    released = release_lock(lock, run_id)
                if not released:
                    raise ToolFault(f"the host lock {lock} of run {run_id} cannot be released")
            else:
                output, code = execute(argv, cwd)
            capture = write_capture(out, cell.capture, output, code)
            step_line(cell.id, code, capture, cell.expect_exit)
            if cell.expect_exit is not None and code != cell.expect_exit:
                missed = True
    if clone.left:
        raise ToolFault(f"the clone {clone.path} cannot be removed")
    return 1 if missed else 0


# ----------------------------------------------------------------------------- the boundary grammar
# The same rules as library/local_orchestration/document_mutation_gate.py (read_boundary and
# evaluate_change); tests/test_spec_bundle_boundary_parity.py holds the two equal.

BLOCK: Final[re.Pattern[str]] = re.compile(r"```johnny-boundary\r?\n(.*?)```", re.DOTALL)
LIST_KEYS: Final[tuple[str, ...]] = ("modify", "create", "delete", "forbid")
WILDCARDS: Final[tuple[str, ...]] = ("*", "?", "[")
RECURSIVE: Final[str] = "**"
CONTENT_MODES: Final[frozenset[str]] = frozenset({"100644", "100755"})


class Verdict(str, Enum):
    OK = "OK"
    PATH_NOT_REPOSITORY_RELATIVE = "PATH_NOT_REPOSITORY_RELATIVE"
    REDIRECTION_ENTRY_NOT_ADMISSIBLE = "REDIRECTION_ENTRY_NOT_ADMISSIBLE"
    PATH_FORBIDDEN = "PATH_FORBIDDEN"
    MODIFICATION_OUTSIDE_BOUNDARY = "MODIFICATION_OUTSIDE_BOUNDARY"
    CREATION_NOT_AUTHORIZED = "CREATION_NOT_AUTHORIZED"
    DELETION_NOT_AUTHORIZED = "DELETION_NOT_AUTHORIZED"


KIND_REFUSAL: Final[dict[str, Verdict]] = {
    "M": Verdict.MODIFICATION_OUTSIDE_BOUNDARY,
    "A": Verdict.CREATION_NOT_AUTHORIZED,
    "D": Verdict.DELETION_NOT_AUTHORIZED,
}


@dataclass(frozen=True)
class Boundary:
    modify: tuple[str, ...]
    create: tuple[str, ...] = ()
    delete: tuple[str, ...] = ()
    forbid: tuple[str, ...] = ()


class BoundaryUnparsable(ValueError):
    """A block that is there but does not parse."""


def normalize_change_path(raw: str) -> str | None:
    if not raw:
        return None
    if "\\" in raw or "\x00" in raw:
        return None
    if raw.startswith("/") or (len(raw) > 1 and raw[1] == ":"):
        return None
    parts: list[str] = []
    for part in raw.split("/"):
        if part in ("", "."):
            return None
        if part == "..":
            if not parts:
                return None
            parts.pop()
            continue
        parts.append(part)
    if not parts:
        return None
    return "/".join(parts)


def pattern_components(entry: str) -> tuple[str, ...] | None:
    if not entry or "\\" in entry or entry.startswith("/"):
        return None
    if entry.endswith("/"):
        entry = entry + RECURSIVE
    parts = entry.split("/")
    for index, part in enumerate(parts):
        if part in ("", ".", ".."):
            return None
        if part == RECURSIVE and index != len(parts) - 1:
            return None
    return tuple(parts)


def component_matches(component: str, pattern: str, fold: bool) -> bool:
    if fold:
        component = component.casefold()
        pattern = pattern.casefold()
    if any(character in pattern for character in WILDCARDS):
        return fnmatch.fnmatchcase(component, pattern)
    return component == pattern


def parts_match(parts: tuple[str, ...], pattern: tuple[str, ...], fold: bool) -> bool:
    if not pattern:
        return not parts
    if pattern[0] == RECURSIVE:
        return True
    if not parts:
        return False
    if not component_matches(parts[0], pattern[0], fold):
        return False
    return parts_match(parts[1:], pattern[1:], fold)


def matches_any(path: str, entries: tuple[str, ...], fold: bool) -> bool:
    for entry in entries:
        pattern = pattern_components(entry)
        if pattern is not None and parts_match(tuple(path.split("/")), pattern, fold):
            return True
    return False


def parse_block(body: str) -> Boundary:
    collected: dict[str, list[str]] = {key: [] for key in LIST_KEYS}
    for raw in body.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            raise BoundaryUnparsable(f"a line is not key = value: {line!r}")
        key, value = (part.strip() for part in line.split("=", 1))
        if key not in collected:
            raise BoundaryUnparsable(f"unknown key {key!r}")
        if not value:
            raise BoundaryUnparsable(f"the key {key!r} has an empty value")
        if pattern_components(value) is None:
            raise BoundaryUnparsable(f"the key {key!r} has a malformed path {value!r}")
        if value in collected[key]:
            raise BoundaryUnparsable(f"the key {key!r} declares {value!r} twice")
        collected[key].append(value)
    for entry in collected["delete"]:
        if any(character in entry for character in WILDCARDS):
            raise BoundaryUnparsable(f"delete takes exact paths without wildcards: {entry!r}")
        if entry.endswith("/") or normalize_change_path(entry) != entry:
            raise BoundaryUnparsable(f"delete takes the exact path of one file: {entry!r}")
    if not collected["modify"]:
        raise BoundaryUnparsable("the required key 'modify' is missing")
    return Boundary(
        tuple(collected["modify"]), tuple(collected["create"]), tuple(collected["delete"]), tuple(collected["forbid"])
    )


def read_block(text: str) -> Boundary | None:
    """The leaf's first block, None when it has none; BoundaryUnparsable when it does not parse."""
    found = BLOCK.search(text)
    if found is None:
        return None
    return parse_block(found.group(1))


def judge(boundary: Boundary, letter: str, mode: str, raw_path: str) -> Verdict:
    path = normalize_change_path(raw_path)
    if path is None:
        return Verdict.PATH_NOT_REPOSITORY_RELATIVE
    if letter != "D" and mode not in CONTENT_MODES:
        return Verdict.REDIRECTION_ENTRY_NOT_ADMISSIBLE
    if matches_any(path, boundary.forbid, fold=True):
        return Verdict.PATH_FORBIDDEN
    allowed = {"M": boundary.modify, "A": boundary.create, "D": boundary.delete}[letter]
    if not matches_any(path, allowed, fold=False):
        return KIND_REFUSAL[letter]
    return Verdict.OK


def command_boundary(options: Options) -> int:
    changes: list[tuple[str, str, str]] = []
    if not options.positional:
        raise UsageError("give at least one CHANGE")
    for raw in options.positional:
        matched = CHANGE.fullmatch(raw)
        if matched is None:
            raise UsageError(f"the change {raw!r} is not <A|M|D>:<six-digit mode>:<path>")
        changes.append((matched.group(1), matched.group(2), matched.group(3)))
    ticket = options.path("--ticket")
    try:
        text = ticket.read_bytes().decode("utf-8", errors="replace")
    except OSError as error:
        raise UsageError(f"cannot read the leaf {ticket}: {error}") from error
    try:
        boundary = read_block(text)
    except BoundaryUnparsable as error:
        print(f"BOUNDARY_UNPARSABLE {printable(str(error))}")
        return 1
    if boundary is None:
        print("BOUNDARY_UNDECLARED")
        return 1
    all_ok = True
    for letter, mode, path in changes:
        verdict = judge(boundary, letter, mode, path)
        all_ok = all_ok and verdict is Verdict.OK
        print(f"{verdict.value} {letter} {printable(path)}")
    return 0 if all_ok else 1


# ----------------------------------------------------------------------------- verify


def raw_changes(repo: Path, base: str, candidate: str) -> list[tuple[str, str, str]]:
    """`git diff --raw -z --no-renames`: (letter, the mode judged, path); a type change is M."""
    _, payload = git(
        repo, "diff", "--raw", "-z", "--no-renames", "--no-color", "--no-ext-diff", "--ignore-submodules=none", base, candidate
    )
    tokens = payload.split(b"\x00")
    changes: list[tuple[str, str, str]] = []
    index = 0
    while index < len(tokens):
        token = tokens[index]
        index += 1
        if not token:
            continue
        fields = token[1:].decode("utf-8", errors="replace").split(" ") if token.startswith(b":") else []
        if len(fields) != 5 or not fields[4] or index >= len(tokens):
            raise ToolFault("git diff --raw -z gave an entry the runner cannot read")
        source_mode, target_mode, letter = fields[0], fields[1], fields[4][0]
        path = tokens[index].decode("utf-8", errors="replace")
        index += 1
        if letter == "A":
            changes.append(("A", target_mode, path))
        elif letter == "D":
            changes.append(("D", source_mode, path))
        elif letter in ("M", "T"):
            changes.append(("M", target_mode, path))
        else:
            raise ToolFault(f"git diff --raw -z gave the status {letter!r} for {printable(path)!r}")
    return changes


def command_verify(options: Options) -> int:
    bundle, worktree, out = options.bundle(), options.worktree(), options.out()
    candidate = options.candidate()
    failed = run_lint(bundle, out)
    if failed is not None:
        return failed
    manifest = read_manifest(bundle)
    require_commit(worktree, manifest.base)
    require_commit(worktree, candidate)
    lines: list[str] = []
    leaf = entry_at(worktree, manifest.base, manifest.leaf)
    if leaf.kind != "blob":
        lines.append(f"BOUNDARY TICKET_UNREADABLE {manifest.leaf}")
    else:
        try:
            boundary = read_block(leaf.data.decode("utf-8", errors="replace"))
        except BoundaryUnparsable:
            lines.append(f"BOUNDARY BOUNDARY_UNPARSABLE {manifest.leaf}")
        else:
            if boundary is None:
                lines.append(f"BOUNDARY BOUNDARY_UNDECLARED {manifest.leaf}")
            else:
                for letter, mode, path in raw_changes(worktree, manifest.base, candidate):
                    lines.append(f"BOUNDARY {judge(boundary, letter, mode, path).value} {letter} {printable(path)}")
    for entry in (*manifest.tests, *manifest.data):
        expected = bundle_bytes(bundle, entry.file, entry.sha256)
        found = entry_at(worktree, candidate, entry.install_to)
        if found.kind == "missing":
            lines.append(f"INSTALLED MISSING {entry.install_to}")
        elif found.kind != "blob" or found.data != expected:
            lines.append(f"INSTALLED DIFFERS {entry.install_to}")
        else:
            lines.append(f"INSTALLED OK {entry.install_to}")
    for target, edits in edits_by_target(bundle, manifest).items():
        outcome = apply_edits(worktree, manifest.base, target, edits)
        if not outcome.ok:
            lines.append(outcome.line)
            continue
        found = entry_at(worktree, candidate, target)
        if found.kind == "missing":
            lines.append(f"EDIT MISSING {target}")
        elif found.kind != "blob" or found.data != outcome.result:
            lines.append(f"EDIT DIFFERS {target}")
        else:
            lines.append(f"EDIT OK {target}")
    code = 0 if all(line.split(" ", 2)[1] == "OK" for line in lines) else 1
    step_line("VERIFY", code, write_capture(out, "VERIFY.txt", lines_output(lines), code))
    return code


# ----------------------------------------------------------------------------- receipt


@dataclass(frozen=True)
class ReceiptCell:
    id: str
    capture: str


def capture_problem(data: bytes) -> str | None:
    if b"\r" in data:
        return "a CR byte"
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return "invalid UTF-8"
    lines = text.split("\n")
    if any(line.strip() == FENCE for line in lines):
        return "a line of four backticks"
    if not any(EXIT_LINE.fullmatch(line) for line in lines):
        return "no exit=<n> line"
    return None


def statement_problem(line: str) -> bool:
    return line.startswith("## ") or line.strip() == FENCE or STATEMENT_FIELD.match(line) is not None


def tool_path_valid(path: str) -> bool:
    if not path or path.startswith(("/", ":")) or "\\" in path or DRIVE.match(path):
        return False
    if any(ord(character) < 32 or ord(character) == 127 for character in path):
        return False
    return all(segment not in ("", ".", "..") for segment in path.split("/"))


def command_receipt(options: Options) -> int:
    bundle, worktree, out = options.bundle(), options.worktree(), options.out()
    candidate = options.candidate()
    tools = list(dict.fromkeys(options.values("--tool")))
    if not tools:
        raise UsageError("give at least one --tool")
    extras = options.values("--extra-cell")
    statement_path = options.optional_path("--statement")
    statement_lines: list[str] | None = None
    if statement_path is not None:
        try:
            statement_text = statement_path.read_bytes().decode("utf-8")
        except (OSError, UnicodeDecodeError) as error:
            raise UsageError(f"cannot read the statement {statement_path} as UTF-8: {error}") from error
        statement_lines = statement_text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
        if statement_lines and statement_lines[-1] == "":
            statement_lines.pop()
    failed = run_lint(bundle, out)
    if failed is not None:
        return failed
    manifest = read_manifest(bundle)
    require_commit(worktree, candidate)
    problems: list[str] = []
    cells: list[ReceiptCell] = []
    for step in ("CHECK", "INSTALL", "RED"):
        if (out / f"{step}.txt").is_file():
            cells.append(ReceiptCell(step, f"{step}.txt"))
    manifest_ids = {cell.id for cell in manifest.cells}
    cells.extend(ReceiptCell(manifest_cell.id, manifest_cell.capture) for manifest_cell in manifest.cells)
    seen_extras: set[str] = set()
    for extra in extras:
        if CELL_ID.fullmatch(extra) is None or extra in STEP_NAMES or extra in manifest_ids or extra in seen_extras:
            problems.append(f"EXTRA_CELL_INVALID {printable(extra)}")
        else:
            cells.append(ReceiptCell(extra, f"{extra}.txt"))
        seen_extras.add(extra)
    if (out / "VERIFY.txt").is_file():
        cells.append(ReceiptCell("VERIFY", "VERIFY.txt"))
    captures: dict[str, bytes] = {}
    for cell in cells:
        path = out / cell.capture
        if not path.is_file():
            problems.append(f"CELL_NOT_RUN {cell.id}")
            continue
        try:
            data = path.read_bytes()
        except OSError as error:
            raise ToolFault(f"cannot read the capture {path}: {error}") from error
        problem = capture_problem(data)
        if problem is not None:
            problems.append(f"CAPTURE_INVALID {cell.id}")
            continue
        captures[cell.id] = data
    digests: dict[str, str] = {}
    for tool in tools:
        found = entry_at(worktree, candidate, tool) if tool_path_valid(tool) else TreeEntry("missing")
        if found.kind != "blob":
            problems.append(f"TOOL_MISSING {printable(tool)}")
        else:
            digests[tool] = hashlib.sha256(found.data).hexdigest()
    for number, line in enumerate(statement_lines or [], 1):
        if statement_problem(line):
            problems.append(f"STATEMENT_INVALID {number}")
    if problems:
        step_line("RECEIPT", 1, write_capture(out, "RECEIPT.txt", lines_output(problems), 1))
        return 1
    parts: list[str] = []
    if statement_lines is not None:
        parts.append("\n".join(["## STATEMENT", "cell: STATEMENT", *statement_lines]) + "\n\n")
    for cell in cells:
        data = captures[cell.id]
        exits = [
            matched.group(1)
            for matched in (EXIT_VALUE.fullmatch(line) for line in data.decode("utf-8").split("\n"))
            if matched is not None
        ]
        header = [
            f"## {cell.id}",
            f"cell: {cell.id}",
            f"candidate: {candidate}",
            "tool_digest:",
            *[f"- {tool}={digest}" for tool, digest in digests.items()],
            f"capture: {cell.capture}",
            f"exit: {','.join(exits)}",
            FENCE,
        ]
        parts.append("\n".join(header) + "\n" + data.decode("utf-8") + FENCE + "\n\n")
    receipt = out / "RETURN.md"
    try:
        receipt.write_bytes("".join(parts).rstrip("\n").encode("utf-8") + b"\n")
    except OSError as error:
        raise ToolFault(f"cannot write the receipt {receipt}: {error}") from error
    step_line("RECEIPT", 0, receipt)
    return 0


# ----------------------------------------------------------------------------- command line


COMMON: Final[tuple[str, ...]] = ("--bundle", "--worktree", "--out")


@dataclass(frozen=True)
class CommandSpec:
    required: tuple[str, ...]
    optional: tuple[str, ...] = ()
    repeated: tuple[str, ...] = ()
    positional: bool = False


COMMANDS: Final[dict[str, CommandSpec]] = {
    "check": CommandSpec(COMMON),
    "install": CommandSpec(COMMON),
    "run": CommandSpec((*COMMON, "--scratch", "--run-id", "--group"), ("--lock-root", "--lock-wait")),
    "verify": CommandSpec((*COMMON, "--candidate")),
    "receipt": CommandSpec((*COMMON, "--candidate"), ("--statement",), ("--tool", "--extra-cell")),
    "boundary": CommandSpec(("--ticket",), positional=True),
}


@dataclass
class Options:
    single: dict[str, str] = field(default_factory=dict)
    multiple: dict[str, list[str]] = field(default_factory=dict)
    positional: list[str] = field(default_factory=list)

    def value(self, name: str) -> str:
        return self.single[name]

    def values(self, name: str) -> list[str]:
        return self.multiple.get(name, [])

    def path(self, name: str) -> Path:
        return Path(self.single[name])

    def optional_path(self, name: str) -> Path | None:
        return Path(self.single[name]) if name in self.single else None

    def bundle(self) -> Path:
        return self.path("--bundle")

    def worktree(self) -> Path:
        return self.path("--worktree")

    def out(self) -> Path:
        out = self.path("--out")
        try:
            out.mkdir(parents=True, exist_ok=True)
        except OSError as error:
            raise ToolFault(f"cannot create the out directory {out}: {error}") from error
        return out

    def candidate(self) -> str:
        candidate = self.single["--candidate"]
        if FULL_SHA.fullmatch(candidate) is None:
            raise UsageError(f"--candidate {candidate!r} is not 40 lower-case hex digits")
        return candidate

    def run_id(self) -> str:
        run_id = self.single["--run-id"]
        if ITEM.fullmatch(run_id) is None:
            raise UsageError(f"--run-id {run_id!r} is not one item [A-Za-z0-9][A-Za-z0-9._-]*")
        return run_id

    def lock_wait(self) -> float:
        raw = self.single.get("--lock-wait")
        if raw is None:
            return DEFAULT_LOCK_WAIT
        try:
            wait = float(raw)
        except ValueError as error:
            raise UsageError(f"--lock-wait {raw!r} is not a number of seconds") from error
        if not wait >= 0 or wait == float("inf"):
            raise UsageError(f"--lock-wait {raw!r} is not a finite number of seconds >= 0")
        return wait


def parse_arguments(argv: Sequence[str]) -> tuple[str, Options]:
    if not argv:
        raise UsageError("give a command: " + ", ".join(COMMANDS))
    command = argv[0]
    spec = COMMANDS.get(command)
    if spec is None:
        raise UsageError(f"unknown command {command!r}")
    options = Options()
    known_single = (*spec.required, *spec.optional)
    index = 1
    while index < len(argv):
        argument = argv[index]
        if argument in known_single or argument in spec.repeated:
            if index + 1 >= len(argv):
                raise UsageError(f"{argument} needs a value")
            value = argv[index + 1]
            index += 2
            if argument in spec.repeated:
                options.multiple.setdefault(argument, []).append(value)
            elif argument in options.single:
                raise UsageError(f"{argument} is given twice")
            else:
                options.single[argument] = value
            continue
        if argument.startswith("-") or not spec.positional:
            raise UsageError(f"unknown argument {argument!r}")
        options.positional.append(argument)
        index += 1
    for name in spec.required:
        if name not in options.single:
            raise UsageError(f"{command} needs {name}")
    return command, options


HANDLERS: Final = {
    "check": command_check,
    "install": command_install,
    "run": command_run,
    "verify": command_verify,
    "receipt": command_receipt,
    "boundary": command_boundary,
}


def configure_streams() -> None:
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            try:
                stream.reconfigure(errors="backslashreplace")
            except (OSError, ValueError):
                pass


def main(argv: Sequence[str]) -> int:
    configure_streams()
    try:
        command, options = parse_arguments(argv)
        return HANDLERS[command](options)
    except UsageError as error:
        print(__doc__.split("\n\n")[1] if __doc__ else "", file=sys.stderr)
        print(f"spec_bundle_runner.py: usage error: {error}", file=sys.stderr)
        return 3
    except ToolFault as error:
        print(f"spec_bundle_runner.py: tool fault: {error}", file=sys.stderr)
        return 2
    except Exception:  # an unexpected error is a tool fault, never a pass or a red
        traceback.print_exc()
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
