"""Shared helpers of the project-hooks acceptance tests (ticket 88).

The tests run index_pins.py, project_hooks.py and the hook only as programs; nothing here imports them.
Each test makes its own target project in a temporary folder. Every git command of a test, and every
program a test starts, runs with an empty global git configuration, no system configuration and a home
folder inside the test's temporary folder, so no git setting of the host or the user is read or written.
"""

from __future__ import annotations

import hashlib
import os
import shutil
import stat
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Final

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
# The one place that names where the files stand until the release of the next version, which moves the
# scripts and the hook file to skills/johnny-project-takeover/scripts/ and changes this constant.
RELEASE: Final[Path] = REPO_ROOT / "doc" / "handoffs" / "2026" / "workflow-governance" / "release-edits" / "88"
INDEX_PINS: Final[Path] = RELEASE / "index_pins.py"
INSTALLER: Final[Path] = RELEASE / "project_hooks.py"
HOOK_SOURCE: Final[Path] = RELEASE / "reference-transaction"
PUBLISHED_INDEX_PINS: Final[Path] = REPO_ROOT / "skills" / "johnny-project-takeover" / "scripts" / "index_pins.py"

INDEX: Final[str] = "modules/tickets/billing/README.md"
LEAF: Final[str] = "modules/tickets/billing/12-invoice.md"
OTHER_LEAF: Final[str] = "modules/tickets/billing/13-refund.md"
ROW_LINE: Final[int] = 5
HOOK: Final[str] = ".githooks/reference-transaction"
COPY: Final[str] = ".githooks/index_pins.py"
ATTRIBUTES: Final[str] = ".githooks/.gitattributes"
MARK: Final[str] = ".githooks/hooks-manifest.json"
WRITTEN: Final[tuple[str, ...]] = (ATTRIBUTES, COPY, HOOK, MARK)

FIX_MISMATCH: Final[str] = (
    "fix: in the project's top folder, git add the ticket files you changed, run py -3 .githooks/index_pins.py --write "
    "(if py is not found, python3 or python in place of py -3), then git add each index file named above and commit "
    "again; a digest cell that has no hash first needs sha256: and 64 zeros"
)
FIX_NO_LEAF: Final[str] = "fix: stage the leaf or correct the leaf cell of the row, commit again"
FIX_SEALED: Final[str] = "fix: a sealed row's leaf does not change; restore the leaf, stage it, commit again"
FIX_OUTSIDE: Final[str] = (
    "fix: move each row named above into its ticket table (a table whose header has revision, digest and leaf cells "
    "and whose lines do not start with >; if the file has none, write that header and a separator line first), as a "
    "line that starts with | directly below the table's other rows, with no blank or other line between, then git add "
    "the index file and commit again; a row meant only as an example goes inside a fenced code block instead; a file "
    "that starts with a byte-order mark first needs to be saved without one"
)
WHY: Final[str] = (
    "why: this check keeps the ticket index and the tickets saying the same thing, so that no one who reads the index "
    "is misled"
)
NO_PYTHON: Final[str] = "commit refused: no Python 3.11 or later (tried py -3, python3, python)"
NO_SCRIPT: Final[str] = "commit refused: .githooks/index_pins.py is missing in this worktree"
ABORTED: Final[str] = "fatal: in 'prepared' phase, update aborted by the reference-transaction hook"

LEAF_TEXT: Final[str] = "# 12｜Invoice total\n\nThe invoice shows its total.\n"


@dataclass(frozen=True)
class Result:
    code: int
    stdout: str
    stderr: str

    @property
    def lines(self) -> list[str]:
        return self.stdout.splitlines()

    @property
    def all_lines(self) -> list[str]:
        """What a person sees: git writes a hook's output on standard error."""
        return (self.stdout + self.stderr).splitlines()

    def text(self) -> str:
        return f"exit={self.code}\n--- stdout\n{self.stdout}\n--- stderr\n{self.stderr}"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def text_digest(text: str) -> str:
    return sha256(text.encode("utf-8"))


def as_written(data: bytes) -> bytes:
    """The bytes the command writes for a file beside it: a checkout with core.autocrlf=true holds CR LF there."""
    return data.replace(b"\r\n", b"\n")


def require_release_files() -> None:
    """Every test fails here, for the right reason, while the files of the ticket do not exist."""
    for path in (INDEX_PINS, INSTALLER, HOOK_SOURCE):
        assert path.is_file(), f"the file does not exist: {path}"


def host_path() -> list[Path]:
    return [Path(entry) for entry in os.environ.get("PATH", "").split(os.pathsep) if entry]


def make_executable(path: Path) -> None:
    path.chmod(path.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)


def stub(folder: Path, name: str, body: str) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / name
    path.write_bytes(("#!/bin/sh\n" + body + "\n").encode("utf-8"))
    make_executable(path)


def without_python(folders: list[Path]) -> list[Path]:
    """The folders that hold none of the names the hook tries, so only stubs answer to them."""
    names = ("python3", "python", "py")
    return [
        entry
        for entry in folders
        if not any((entry / name).exists() or shutil.which(name, path=str(entry)) for name in names)
    ]


class Sandbox:
    """The environment of every program a test starts."""

    def __init__(self, root: Path) -> None:
        self.root = root
        home = root / "home"
        home.mkdir(parents=True, exist_ok=True)
        empty = root / "empty-gitconfig"
        empty.write_bytes(b"")
        self.stubs = root / "stubs"
        real = Path(sys.executable).as_posix()
        # The hook tries `py -3` first; this one runs the test's own Python, on every host.
        stub(self.stubs, "py", f"[ \"$1\" = -3 ] || exit 9\nshift\nexec '{real}' \"$@\"")
        dropped = {"HOME", "XDG_CONFIG_HOME"}
        base = {
            key: value
            for key, value in os.environ.items()
            if not key.upper().startswith("GIT_") and key.upper() not in dropped
        }
        base.update(
            {
                "HOME": str(home),
                "GIT_CONFIG_GLOBAL": str(empty),
                "GIT_CONFIG_NOSYSTEM": "1",
                "GIT_AUTHOR_NAME": "hooks-test",
                "GIT_AUTHOR_EMAIL": "",
                "GIT_COMMITTER_NAME": "hooks-test",
                "GIT_COMMITTER_EMAIL": "",
                "PATH": os.pathsep.join(str(entry) for entry in [self.stubs, *host_path()]),
            }
        )
        self.env: dict[str, str] = base

    def no_python(self) -> dict[str, str]:
        """An environment in which every name the hook tries fails."""
        folder = self.root / "no-python"
        for name in ("py", "python3", "python"):
            stub(folder, name, "exit 9009")
        env = dict(self.env)
        env["PATH"] = os.pathsep.join(str(entry) for entry in [folder, *without_python(host_path())])
        return env


def run(argv: list[str], cwd: Path, env: dict[str, str]) -> Result:
    completed = subprocess.run(argv, cwd=cwd, env=env, stdin=subprocess.DEVNULL, capture_output=True, check=False)
    return Result(
        completed.returncode,
        completed.stdout.decode("utf-8", errors="backslashreplace").replace("\r\n", "\n"),
        completed.stderr.decode("utf-8", errors="backslashreplace").replace("\r\n", "\n"),
    )


def git_program() -> str:
    found = shutil.which("git")
    assert found is not None, "git is not on PATH"
    return found


class Project:
    """A target project: a git repository with a ticket index and a ticket leaf."""

    def __init__(self, path: Path, sandbox: Sandbox) -> None:
        self.path = path
        self.sandbox = sandbox

    def git_result(self, *args: str, env: dict[str, str] | None = None) -> Result:
        return run([git_program(), "-c", "core.autocrlf=false", *args], self.path, env or self.sandbox.env)

    def git(self, *args: str) -> str:
        result = self.git_result(*args)
        assert result.code == 0, f"git {' '.join(args)} failed\n{result.text()}"
        return result.stdout

    def write(self, relative: str, text: str) -> None:
        path = self.path / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8"))

    def read_bytes(self, relative: str) -> bytes:
        return (self.path / relative).read_bytes()

    def tip(self, ref: str = "refs/heads/main") -> str:
        return self.git("rev-parse", ref).strip()

    def staged(self) -> list[str]:
        return self.git("diff", "--cached", "--name-only").splitlines()

    def commit(self, message: str, *extra: str, env: dict[str, str] | None = None) -> Result:
        return self.git_result("commit", "-q", "-m", message, *extra, env=env)

    def commit_without_hooks(self, message: str) -> str:
        self.git("-c", "core.hooksPath=/dev/null", "commit", "-q", "-m", message)
        return self.tip("HEAD")

    def install(self) -> Result:
        require_release_files()
        return run([sys.executable, "-I", "-X", "utf8", str(INSTALLER), "install", "--repo", str(self.path)], self.path, self.sandbox.env)

    def status(self, folder: Path | None = None) -> Result:
        require_release_files()
        where = folder or self.path
        return run([sys.executable, "-I", "-X", "utf8", str(INSTALLER), "status", "--repo", str(where)], where, self.sandbox.env)

    def pins(self, *args: str, script: Path | None = None) -> Result:
        """The project's own copy of index_pins.py when it has one, else the ticket's script."""
        require_release_files()
        copy = self.path / COPY
        program = script or (copy if copy.is_file() else INDEX_PINS)
        return run([sys.executable, "-I", "-X", "utf8", str(program), "--root", str(self.path), *args], self.path, self.sandbox.env)


def row(digest: str, *, state: str = "PLANNED", revision: str = "`same-commit`", leaf: str = "[12-invoice](12-invoice.md)", ticket: str = "12") -> str:
    return f"| {ticket} | {state} | {revision} | `sha256:{digest}` | {leaf} |\n"


def index_text(*rows: str) -> str:
    return "# Billing tickets\n\n| ticket | state | revision | digest | leaf |\n| --- | --- | --- | --- | --- |\n" + "".join(rows)


def make_project(root: Path, *, with_index: bool = True, name: str = "project") -> Project:
    """A project whose first commit holds a leaf and an index row that agree; no hook is on yet."""
    sandbox = Sandbox(root / f"{name}-sandbox")
    path = root / name
    path.mkdir(parents=True)
    project = Project(path, sandbox)
    project.git("-c", "init.defaultBranch=main", "init", "-q")
    project.write("README.md", "# A target project\n")
    if with_index:
        project.write(LEAF, LEAF_TEXT)
        project.write(INDEX, index_text(row(text_digest(LEAF_TEXT))))
    project.git("add", "-A")
    project.git("commit", "-q", "-m", "first")
    return project


def installed_project(root: Path, *, with_index: bool = True) -> Project:
    project = make_project(root, with_index=with_index)
    result = project.install()
    assert result.code == 0, result.text()
    project.git("commit", "-q", "-m", "turn the hooks on")
    return project


def share(project: Project, root: Path) -> Project:
    """A shared remote that the project pushes its main branch to, and a teammate's clone of it in which the hooks
    were never turned on, so that a commit made there is not checked."""
    remote = root / "shared.git"
    project.git("-c", "init.defaultBranch=main", "init", "-q", "--bare", str(remote))
    project.git("remote", "add", "origin", str(remote))
    project.git("push", "-q", "-u", "origin", "main")
    teammate = root / "teammate"
    project.git("clone", "-q", str(remote), str(teammate))
    return Project(teammate, project.sandbox)


def change_leaf(project: Project, text: str = LEAF_TEXT + "\nThe total includes tax.\n") -> str:
    """Change the leaf and stage it, without touching its index row."""
    project.write(LEAF, text)
    project.git("add", "--", LEAF)
    return text


def refusal_lines(result: Result) -> list[str]:
    """The lines of the check as the person sees them: from `COMMIT REFUSED` to its last `fix:` line."""
    lines = result.all_lines
    starts = [number for number, line in enumerate(lines) if line.startswith("COMMIT REFUSED (")]
    assert starts, result.text()
    kept: list[str] = []
    for line in lines[starts[0]:]:
        if not line.startswith(("COMMIT REFUSED (", "why: ", "INDEX_PIN_", "fix: ")):
            break
        kept.append(line)
    return kept
