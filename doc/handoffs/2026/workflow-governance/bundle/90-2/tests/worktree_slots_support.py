"""Shared helper of the acceptance tests of ticket 90 (fixed working-copy slots).

Every test makes its own project with `git init` in a temporary folder and runs the real git and the program
`worktree_slots.py` as processes. Nothing of the program is imported. Every program a test starts runs with an
empty global git configuration, no system configuration and a home folder inside the temporary folder, so no
setting of the host or the user is read or written, and with `GIT_CEILING_DIRECTORIES` set to the temporary
folder, so that git never finds a repository above it, wherever the temporary folder stands.

The program waits outside the published payload until the release (ticket 87, decision 2); `RELEASE` is the one
place that names its folder.
"""

from __future__ import annotations

import os
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Final, Sequence

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
RELEASE: Final[Path] = REPO_ROOT / "doc" / "handoffs" / "2026" / "workflow-governance" / "release-edits" / "90"
PROGRAM: Final[Path] = RELEASE / "worktree_slots.py"
REFERENCE: Final[Path] = RELEASE / "worktree-slots.md"
MARK_NAME: Final[str] = ".worktree-slots.json"
IDENTITY: Final[tuple[str, ...]] = ("-c", "user.name=slot-test", "-c", "user.email=noreply@anthropic.com")
TIME_LIMIT: Final[float] = 300.0


@dataclass(frozen=True)
class Result:
    """One finished process: its exit, standard output and standard error, decoded as UTF-8."""

    exit: int
    stdout: str
    stderr: str

    @property
    def lines(self) -> list[str]:
        return self.stdout.splitlines()

    def describe(self) -> str:
        return f"exit={self.exit}\n--- stdout\n{self.stdout}--- stderr\n{self.stderr}"


def require(path: Path) -> None:
    """Every case fails at the base, where the files of the ticket do not exist."""
    assert path.is_file(), f"the file does not exist: {path}"


def clean_environment(home: Path) -> dict[str, str]:
    """The host's environment without git's own variables, with an empty global configuration in `home`."""
    home.mkdir(parents=True, exist_ok=True)
    empty = home / "gitconfig"
    empty.write_bytes(b"")
    environment = {name: value for name, value in os.environ.items() if not name.startswith("GIT_")}
    environment["GIT_CONFIG_GLOBAL"] = str(empty)
    environment["GIT_CONFIG_NOSYSTEM"] = "1"
    environment["GIT_CEILING_DIRECTORIES"] = str(home.parent)
    environment["HOME"] = str(home)
    environment["USERPROFILE"] = str(home)
    environment["PYTHONUTF8"] = "1"
    return environment


def run(argv: Sequence[str], cwd: Path, environment: dict[str, str]) -> Result:
    done = subprocess.run(
        list(argv), cwd=cwd, env=environment, capture_output=True, stdin=subprocess.DEVNULL, timeout=TIME_LIMIT
    )
    return Result(done.returncode, done.stdout.decode("utf-8", "replace"), done.stderr.decode("utf-8", "replace"))


@dataclass(frozen=True)
class Project:
    """A project made by `git init`, with one commit, `/.worktrees/` ignored, and its own git environment."""

    root: Path
    environment: dict[str, str]

    def git(self, *args: str, cwd: Path | None = None) -> str:
        done = run(["git", *IDENTITY, *args], cwd or self.root, self.environment)
        assert done.exit == 0, f"git {' '.join(args)} failed\n{done.describe()}"
        return done.stdout

    def git_result(self, *args: str, cwd: Path | None = None) -> Result:
        return run(["git", *IDENTITY, *args], cwd or self.root, self.environment)

    def slots(self, *args: str, repo: Path | None = None) -> Result:
        """Run the program with `--repo` set to `repo` (the project's root by default) after the command name."""
        require(PROGRAM)
        command, rest = args[0], list(args[1:])
        argv = [sys.executable, "-I", "-X", "utf8", str(PROGRAM), command, "--repo", str(repo or self.root), *rest]
        return run(argv, self.root, self.environment)

    @property
    def top(self) -> str:
        """The main worktree's folder as git prints it, which is how the program prints its paths."""
        return self.git("rev-parse", "--show-toplevel").strip()

    def slot(self, number: int) -> Path:
        return self.root / ".worktrees" / f"slot-{number:02d}"

    def slot_text(self, number: int) -> str:
        return f"{self.top}/.worktrees/slot-{number:02d}"

    def commit(self, name: str, text: str = "x\n", cwd: Path | None = None) -> str:
        where = cwd or self.root
        (where / name).write_text(text, encoding="utf-8")
        self.git("add", "--", name, cwd=where)
        self.git("commit", "-q", "-m", f"add {name}", cwd=where)
        return self.git("rev-parse", "HEAD", cwd=where).strip()

    def registered(self) -> list[str]:
        """The paths of every registered worktree, the main one first, as git prints them."""
        listed = self.git("worktree", "list", "--porcelain", "-z")
        return [item[len("worktree "):] for item in listed.split("\0") if item.startswith("worktree ")]

    def head(self, cwd: Path) -> str:
        return self.git("rev-parse", "HEAD", cwd=cwd).strip()

    def branch(self, cwd: Path) -> str:
        done = self.git_result("symbolic-ref", "--quiet", "--short", "HEAD", cwd=cwd)
        return done.stdout.strip() if done.exit == 0 else "-"

    def status(self, cwd: Path) -> list[str]:
        return [line for line in self.git("status", "--porcelain", "--ignored", cwd=cwd).splitlines() if line]

    def program_text(self) -> str:
        return PROGRAM.resolve().as_posix()

    def python_text(self) -> str:
        return Path(sys.executable).as_posix()


def make_project(tmp_path: Path, ignore: str = "/.worktrees/\n/.claude/worktrees/\n*.cache\n") -> Project:
    require(PROGRAM)
    root = tmp_path / "project"
    root.mkdir()
    project = Project(root, clean_environment(tmp_path / "home"))
    project.git("init", "-q", "-b", "main")
    (root / ".gitignore").write_text(ignore, encoding="utf-8")
    project.git("add", "--", ".gitignore")
    project.commit("a.txt", "a\n")
    return project


def made(tmp_path: Path, count: int = 2) -> Project:
    """A project whose slots are made, with `count` slots, and the mark committed."""
    project = make_project(tmp_path)
    done = project.slots("make", "--count", str(count))
    assert done.exit == 0, done.describe()
    project.git("commit", "-q", "-m", "mark")
    return project


def rebase_stopped(project: Project, slot: Path) -> str:
    """Two commits on a branch in `slot`, an interactive rebase stopped at the first, and git's own line for a switch."""
    project.commit("b.txt", cwd=slot)
    project.commit("c.txt", cwd=slot)
    environment = dict(project.environment)
    environment["GIT_SEQUENCE_EDITOR"] = (
        f'"{sys.executable}" -c "import sys,pathlib;p=pathlib.Path(sys.argv[1]);'
        "p.write_text(p.read_text().replace('pick','edit',1))\""
    )
    rebasing = Project(project.root, environment)
    assert rebasing.git_result("rebase", "-i", "HEAD~2", cwd=slot).exit == 0
    refused = project.git_result("switch", "--detach", cwd=slot)
    assert refused.exit != 0, refused.describe()
    return [line.strip() for line in refused.stderr.splitlines() if line.strip()][0]
