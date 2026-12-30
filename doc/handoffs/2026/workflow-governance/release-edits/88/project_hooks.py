#!/usr/bin/env python3
"""Turn the commit check of a target project on, and say whether it is on (reference project-hooks.md).

Usage: project_hooks.py install --repo DIR
       project_hooks.py status  --repo DIR

install  writes four files of the project's own into .githooks/ (the hook file reference-transaction, a copy of
         index_pins.py, an attributes file and the mark hooks-manifest.json), stages them and sets
         `core.hooksPath .githooks` with --local in the clone it is run in. It commits nothing.
status   prints one line per finding and, last, `HOOKS ON` (exit 0) or `HOOKS OFF (<n>)` (exit 1).

Both read index_pins.py and reference-transaction from the folder of this script. Exit codes: 0 pass, 1 red
(a refusal of install, hooks off), 2 tool fault (reason on standard error, nothing on standard output), 3 usage
error (nothing on standard output). Python 3.11, standard library only.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import stat
import subprocess
import sys
from collections.abc import Sequence
from enum import Enum
from pathlib import Path

USAGE = "usage: project_hooks.py (install | status) --repo DIR"

# Set by the release ticket to the version of the plugin that carries this script.
SOURCE_VERSION = "0.6.0+ticket-88"
MINIMUM_GIT = (2, 29, 0)
MINIMUM_GIT_TEXT = "2.29.0"

HOOKS_FOLDER = ".githooks"
ATTRIBUTES = ".githooks/.gitattributes"
COPY = ".githooks/index_pins.py"
HOOK = ".githooks/reference-transaction"
MARK = ".githooks/hooks-manifest.json"
FILES = (ATTRIBUTES, COPY, HOOK)
FOUR = frozenset(name.rsplit("/", 1)[1] for name in (*FILES, MARK))
ATTRIBUTES_TEXT = b"* text eol=lf\n"
HERE = Path(__file__).resolve().parent

# The repository-selecting variables of git: a command of this script always works on the folder it is given.
_SELECTING = (
    "GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES",
    "GIT_NAMESPACE", "GIT_COMMON_DIR", "GIT_PREFIX", "GIT_QUARANTINE_PATH",
)


class Command(Enum):
    """The two commands of this script."""

    INSTALL = "install"
    STATUS = "status"


class Refusal(Enum):
    """The codes of a refusal of `install`, in the order of the reference's table."""

    GIT_TOO_OLD = "GIT_TOO_OLD"
    HOOKS_PATH_OTHER = "HOOKS_PATH_OTHER"
    ACTIVE_HOOKS = "ACTIVE_HOOKS"
    MANIFEST_UNREADABLE = "MANIFEST_UNREADABLE"
    PROJECT_FILE = "PROJECT_FILE"
    CHANGED_COPY = "CHANGED_COPY"
    PROJECT_HOOKS = "PROJECT_HOOKS"


class Off(Enum):
    """The codes of an `OFF` line of `status`, in the order of the reference's table."""

    GIT_TOO_OLD = "GIT_TOO_OLD"
    NOT_INSTALLED = "NOT_INSTALLED"
    FILE_MISSING = "FILE_MISSING"
    HOOKS_PATH_UNSET = "HOOKS_PATH_UNSET"
    HOOKS_PATH_OTHER = "HOOKS_PATH_OTHER"


class WriteState(Enum):
    """What `install` did to one file: it did not exist, its bytes changed, or its bytes stay."""

    WROTE = "WROTE"
    UPDATED = "UPDATED"
    KEPT = "KEPT"


class Fault(Exception):
    """A tool fault: exit 2, the reason on standard error."""


class Usage(Exception):
    """A usage error: exit 3."""


def _environment() -> dict[str, str]:
    return {name: value for name, value in os.environ.items() if name.upper() not in _SELECTING}


def git(cwd: Path, *args: str) -> tuple[int, str]:
    """(exit code, standard output) of one git command; git that cannot be started is a fault."""
    try:
        done = subprocess.run(
            ["git", *args], cwd=cwd, capture_output=True, env=_environment(), stdin=subprocess.DEVNULL, check=False,
        )
    except OSError as exc:
        raise Fault(f"git cannot be started: {exc}") from exc
    text = done.stdout.decode("utf-8", errors="replace")
    if done.returncode != 0 and not (args[:2] == ("config", "--get") or args[:3] == ("config", "--local", "--get")):
        message = done.stderr.decode("utf-8", errors="replace").strip()
        raise Fault(f"git {' '.join(args)} failed with exit {done.returncode}: {message}")
    return done.returncode, text


def git_version(cwd: Path) -> tuple[str, tuple[int, int, int]]:
    _, out = git(cwd, "version")
    match = re.search(r"(\d+)\.(\d+)\.(\d+)", out)
    if match is None:
        raise Fault(f"git version printed an unexpected answer: {out.strip()!r}")
    numbers = (int(match.group(1)), int(match.group(2)), int(match.group(3)))
    return ".".join(match.groups()), numbers


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def as_written(data: bytes) -> bytes:
    """The bytes written for a file beside this script: each CR LF as LF."""
    return data.replace(b"\r\n", b"\n")


def wanted_files() -> dict[str, bytes]:
    """What `install` would write now for each of the three files."""
    try:
        return {
            ATTRIBUTES: ATTRIBUTES_TEXT,
            COPY: as_written((HERE / "index_pins.py").read_bytes()),
            HOOK: as_written((HERE / "reference-transaction").read_bytes()),
        }
    except OSError as exc:
        raise Fault(f"a file beside this script cannot be read: {exc}") from exc


def mark_bytes(files: dict[str, bytes]) -> bytes:
    document = {"schema": 1, "source": SOURCE_VERSION, "files": {name: sha256(data) for name, data in files.items()}}
    return (json.dumps(document, indent=2, sort_keys=True) + "\n").encode("utf-8")


def read_mark(top: Path) -> dict[str, str] | None:
    """The listed files of the mark ({path: sha256}); None when the mark exists and is not a mark of the form."""
    try:
        document = json.loads((top / MARK).read_bytes().decode("utf-8"))
    except (OSError, UnicodeDecodeError, ValueError):
        return None
    if not isinstance(document, dict) or document.get("schema") != 1 or not isinstance(document.get("source"), str):
        return None
    files = document.get("files")
    if not isinstance(files, dict):
        return None
    listed: dict[str, str] = {}
    for name, digest in files.items():
        if not isinstance(name, str) or not isinstance(digest, str):
            return None
        listed[name] = digest
    return listed


def hooks_path(top: Path, *, local: bool = False) -> str | None:
    code, out = git(top, "config", *(["--local"] if local else []), "--get", "core.hooksPath")
    return out.strip() if code == 0 else None


def parse(argv: Sequence[str]) -> tuple[Command, Path]:
    commands = {command.value: command for command in Command}
    if not argv or argv[0] not in commands:
        raise Usage("a command is needed: install or status")
    repo: str | None = None
    index = 1
    while index < len(argv):
        arg = argv[index]
        if arg == "--repo":
            if index + 1 >= len(argv):
                raise Usage("--repo needs a value")
            if repo is not None:
                raise Usage("--repo is given twice")
            repo = argv[index + 1]
            index += 2
        elif arg.startswith("-"):
            raise Usage(f"unknown option {arg}")
        else:
            raise Usage(f"unexpected argument {arg}")
    if repo is None:
        raise Usage("--repo is needed")
    if not Path(repo).is_dir():
        raise Usage(f"--repo {repo} is not a directory")
    return commands[argv[0]], Path(repo)


def toplevel(folder: Path) -> str:
    _, out = git(folder, "rev-parse", "--show-toplevel")
    top = out.strip()
    if not top:
        raise Fault(f"{folder} is not in a git work tree")
    return top


def refusals(top: Path, version: tuple[str, tuple[int, int, int]]) -> list[str]:
    """The refusal lines of `install`, in the order of the table of the reference; empty when it may write."""
    found: list[str] = []
    if version[1] < MINIMUM_GIT:
        found.append(f"REFUSED {Refusal.GIT_TOO_OLD.value} {version[0]}: update git to {MINIMUM_GIT_TEXT} or later")
    path = hooks_path(top)
    if path is not None and path != HOOKS_FOLDER:
        found.append(
            f"REFUSED {Refusal.HOOKS_PATH_OTHER.value} {path}: add the check of the reference to the project's own hooks, "
            f"or move them into {HOOKS_FOLDER}"
        )
    if path is None:
        _, folder_out = git(top, "rev-parse", "--git-path", "hooks")
        folder = folder_out.strip()
        folder_path = top / folder
        active = sorted(entry.name for entry in folder_path.iterdir() if entry.is_file() and not entry.name.endswith(".sample")) if folder_path.is_dir() else []
        if active:
            found.append(
                f"REFUSED {Refusal.ACTIVE_HOOKS.value} {folder}/{active[0]}: setting core.hooksPath would turn this hook off; "
                f"add the check of the reference to it, or move it into {HOOKS_FOLDER}"
            )
    listed: dict[str, str] = {}
    if (top / MARK).exists():
        mark = read_mark(top)
        if mark is None:
            found.append(f"REFUSED {Refusal.MANIFEST_UNREADABLE.value} {MARK}: restore it from the commit that added it, or remove it")
        else:
            listed = mark
    for name in FILES:
        if (top / name).exists() and name not in listed:
            found.append(f"REFUSED {Refusal.PROJECT_FILE.value} {name}: rename or remove the file, or restore it from the commit that added it")
    for name in FILES:
        target = top / name
        if name in listed and target.is_file() and sha256(target.read_bytes()) != listed[name]:
            found.append(f"REFUSED {Refusal.CHANGED_COPY.value} {name}: restore it from the commit that added it, or remove it")
    if path is None and (top / HOOKS_FOLDER).is_dir():
        others = sorted(entry.name for entry in (top / HOOKS_FOLDER).iterdir() if entry.name not in FOUR)
        if others:
            found.append(
                f"REFUSED {Refusal.PROJECT_HOOKS.value} {HOOKS_FOLDER}/{others[0]}: setting core.hooksPath would turn it on; "
                "move it elsewhere or set the path yourself first"
            )
    return found


def write_file(target: Path, data: bytes) -> WriteState:
    """The file now holds `data` with LF line ends; what it took to get there."""
    if target.is_file():
        if target.read_bytes() == data:
            return WriteState.KEPT
        state = WriteState.UPDATED
    else:
        state = WriteState.WROTE
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    return state


def install(folder: Path) -> int:
    top_text = toplevel(folder)
    top = Path(top_text)
    version = git_version(top)
    found = refusals(top, version)
    if found:
        print("\n".join(found))
        print(f"INSTALL REFUSED ({len(found)})")
        return 1
    files = wanted_files()
    lines: list[str] = []
    try:
        for name in FILES:
            lines.append(f"{write_file(top / name, files[name]).value} {name}")
        lines.append(f"{write_file(top / MARK, mark_bytes(files)).value} {MARK}")
        hook = top / HOOK
        hook.chmod(hook.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    except OSError as exc:
        raise Fault(f"a file cannot be written: {exc}") from exc
    git(top, "add", "--", ATTRIBUTES, COPY, MARK)
    git(top, "add", "--chmod=+x", "--", HOOK)
    lines.append("STAGED 4")
    if hooks_path(top, local=True) == HOOKS_FOLDER:
        lines.append(f"KEPT core.hooksPath {HOOKS_FOLDER}")
    else:
        git(top, "config", "--local", "core.hooksPath", HOOKS_FOLDER)
        lines.append(f"SET core.hooksPath {HOOKS_FOLDER}")
    lines.append(f"next: commit the files in {HOOKS_FOLDER}; in every other clone run git config core.hooksPath {HOOKS_FOLDER} once")
    lines.append("HOOKS ON")
    print("\n".join(lines))
    return 0


def status(folder: Path) -> int:
    top_text = toplevel(folder)
    top = Path(top_text)
    version = git_version(top)
    off: list[str] = []
    stale: list[str] = []
    if version[1] < MINIMUM_GIT:
        off.append(f"OFF {Off.GIT_TOO_OLD.value} git {version[0]} is older than {MINIMUM_GIT_TEXT}")
    only_unset = True
    if not (top / MARK).is_file():
        off.append(f"OFF {Off.NOT_INSTALLED.value} {MARK} is missing in this worktree")
        only_unset = False
    else:
        for name in (HOOK, COPY):
            if not (top / name).is_file():
                off.append(f"OFF {Off.FILE_MISSING.value} {name}")
                only_unset = False
        files = wanted_files()
        for name in FILES:
            target = top / name
            if target.is_file() and target.read_bytes() != files[name]:
                stale.append(f"STALE {name} differs from the copy this command would write: run project_hooks.py install again")
    path = hooks_path(top)
    if path is None:
        off.append(f"OFF {Off.HOOKS_PATH_UNSET.value} core.hooksPath is not set in this clone")
    elif path != HOOKS_FOLDER:
        off.append(f"OFF {Off.HOOKS_PATH_OTHER.value} core.hooksPath is {path}, not {HOOKS_FOLDER}")
        only_unset = False
    if version[1] < MINIMUM_GIT:
        only_unset = False
    lines = [*off, *stale]
    if off:
        lines.append(
            f"fix: git config core.hooksPath {HOOKS_FOLDER}" if only_unset else f"fix: run project_hooks.py install --repo {top_text}"
        )
        lines.append(f"HOOKS OFF ({len(off)})")
    else:
        lines.append("HOOKS ON")
    print("\n".join(lines))
    return 1 if off else 0


def main(argv: Sequence[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    try:
        command, folder = parse(args)
        return install(folder) if command is Command.INSTALL else status(folder)
    except Usage as exc:
        print(USAGE, file=sys.stderr)
        print(f"project_hooks.py: error: {exc}", file=sys.stderr)
        return 3
    except Fault as exc:
        print(f"project_hooks.py: tool fault: {exc}", file=sys.stderr)
        return 2
    except Exception as exc:  # noqa: BLE001 - an unexpected error is a tool fault, never a refusal
        print(f"project_hooks.py: tool fault: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
