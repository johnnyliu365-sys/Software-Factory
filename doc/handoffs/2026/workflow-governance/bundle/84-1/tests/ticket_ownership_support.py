"""Shared helpers of the ticket ownership acceptance tests (ticket 84).

The tests call the script only as a command line; nothing here imports it.
"""

from __future__ import annotations

import os
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Final, TextIO

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
# The one place that names where the script lives; the next release moves it.
TOOL: Final[Path] = (
    REPO_ROOT / "unreleased" / "skills" / "johnny-project-takeover" / "scripts" / "ticket_ownership.py"
)
MAP_PATH: Final[str] = "modules/tickets/ownership-map.json"
CONTENT_MODES: Final[tuple[str, ...]] = ("100644", "100755")

ALPHA: Final[str] = "modules/tickets/feat/01-alpha.md"
BETA: Final[str] = "modules/tickets/feat/02-beta.md"
GAMMA: Final[str] = "modules/tickets/feat/03-gamma.md"
DELTA: Final[str] = "modules/tickets/feat/04-delta.md"


@dataclass(frozen=True)
class Result:
    code: int
    stdout: str
    stderr: str

    @property
    def lines(self) -> list[str]:
        return self.stdout.splitlines()

    def codes(self) -> list[str]:
        return [line.split(" ", 1)[0] for line in self.lines]


def run_tool(*args: str, stdout: TextIO | None = None) -> Result:
    """Run the script; every test fails here, for the right reason, while the script does not exist."""
    assert TOOL.is_file(), f"the script does not exist: {TOOL}"
    completed = subprocess.run(
        [sys.executable, "-I", "-X", "utf8", str(TOOL), *args],
        stdout=subprocess.PIPE if stdout is None else stdout,
        stderr=subprocess.PIPE,
        stdin=subprocess.DEVNULL,
        env=git_env(),
        check=False,
    )
    out = b"" if completed.stdout is None else completed.stdout
    return Result(
        completed.returncode,
        out.decode("utf-8", errors="backslashreplace").replace("\r\n", "\n"),
        completed.stderr.decode("utf-8", errors="backslashreplace").replace("\r\n", "\n"),
    )


def git_env() -> dict[str, str]:
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env.update(
        {
            "GIT_AUTHOR_NAME": "ownership-test",
            "GIT_AUTHOR_EMAIL": "",
            "GIT_COMMITTER_NAME": "ownership-test",
            "GIT_COMMITTER_EMAIL": "",
        }
    )
    return env


def git(repo: Path, *args: str, stdin: bytes | None = None) -> str:
    completed = subprocess.run(
        ["git", "-c", "core.autocrlf=false", "-c", "user.useConfigOnly=false", "-c", "commit.gpgsign=false", *args],
        cwd=repo,
        env=git_env(),
        input=stdin,
        capture_output=True,
        check=False,
    )
    assert completed.returncode == 0, completed.stderr.decode("utf-8", errors="replace")
    return completed.stdout.decode("utf-8", errors="replace").strip()


def new_repo(root: Path) -> Path:
    root.mkdir(parents=True, exist_ok=True)
    git(root, "init", "-q")
    return root


def write(repo: Path, relative: str, text: str) -> None:
    path = repo / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))


def commit_all(repo: Path, message: str) -> str:
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "--allow-empty", "-m", message)
    return git(repo, "rev-parse", "HEAD")


def boundary(*lines: str) -> str:
    return "```johnny-boundary\n" + "".join(line + "\n" for line in lines) + "```\n"


def ownership(*features: str) -> str:
    return "```johnny-ownership\n" + "".join(f"feature = {name}\n" for name in features) + "```\n"


def lookup(*lines: str) -> str:
    return "```johnny-ownership-lookup\n" + "".join(line + "\n" for line in lines) + "```\n"


def leaf(title: str, *blocks: str) -> str:
    return f"# {title}\n\n| 欄位 | 內容 |\n| --- | --- |\n| 狀態 | `PLANNED` |\n\n" + "\n".join(blocks)


def write_map(repo: Path) -> None:
    result = run_tool("map", "--repo", str(repo), "--write")
    assert result.code == 0, result.stdout + result.stderr


def gate(repo: Path, base: str, candidate: str) -> Result:
    return run_tool("gate", "--repo", str(repo), "--base", base, "--candidate", candidate)


def base_repo(root: Path) -> tuple[Path, str]:
    """Three tickets and the files they own, the map written, one commit; returns the repository and its commit.

    01-alpha owns src/alpha.py and the feature "Alpha Parser"; 02-beta owns docs/ and declares no feature;
    03-gamma has no boundary block. The root template and the README of the feature are not ticket leaves.
    """
    repo = new_repo(root)
    write(repo, "src/alpha.py", "print('alpha')\n")
    write(repo, "docs/index.md", "# docs\n")
    write(repo, "modules/tickets/TEMPLATE.md", leaf("template", boundary("modify = src/alpha.py")))
    write(repo, "modules/tickets/feat/README.md", "# feat\n\n" + boundary("modify = src/alpha.py"))
    write(
        repo,
        ALPHA,
        leaf("01 alpha", boundary("modify = src/alpha.py", "create = src/alpha_test.py"), ownership("Alpha Parser")),
    )
    write(repo, BETA, leaf("02 beta", boundary("modify = docs/", "forbid = src/")))
    write(repo, GAMMA, leaf("03 gamma", "No boundary block.\n"))
    git(repo, "add", "-A")
    write_map(repo)
    return repo, commit_all(repo, "base")


def delta_text(*lookups: str) -> str:
    """A new ticket that overlaps 01-alpha (src/alpha.py) and 02-beta (docs/guide.md under docs/)."""
    return leaf(
        "04 delta",
        boundary("modify = src/alpha.py", "create = docs/guide.md"),
        ownership("delta report"),
        lookup(*lookups),
    )


def add_and_map(repo: Path, relative: str, text: str, message: str) -> str:
    write(repo, relative, text)
    git(repo, "add", "-A")
    write_map(repo)
    return commit_all(repo, message)
