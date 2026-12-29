"""Shared helpers of the baseline acceptance tests (ticket 93).

The tests run baseline.py only as a program; nothing here imports it. Each test makes its own project in a
temporary folder. Every git command of a test, and every program a test starts, runs with an empty global git
configuration, no system configuration and a home folder inside the test's temporary folder, so no git setting
of the host or the user is read or written.

The owner's shell and an agent's shell differ by one variable, CLAUDECODE, which the first host sets to 1 in
the shell of an agent's tool call. Every program a test starts gets it set or removed explicitly, because the
test itself may run in an agent's shell.
"""

from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Final

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
# The one place that names where the program stands until the release of the next version, which moves it to
# skills/johnny-project-takeover/scripts/ and changes this constant.
RELEASE: Final[Path] = REPO_ROOT / "doc" / "handoffs" / "2026" / "workflow-governance" / "release-edits" / "93"
PROGRAM: Final[Path] = RELEASE / "baseline.py"

BASELINE: Final[str] = "doc/baseline.json"
AGENT_VARIABLE: Final[str] = "CLAUDECODE"
ABORTED: Final[str] = "fatal: in 'prepared' phase, update aborted by the reference-transaction hook"
MARK_MISSING_LINE: Final[str] = (
    "MARK_MISSING no tag last-good/<n>: the owner names the last good version; no agent guesses it"
)

FIX: Final[dict[str, str]] = {
    "BASELINE_UNREADABLE": (
        "fix: correct doc/baseline.json by its form (baseline reference, section 2); the owner commits it alone"
    ),
    "BASELINE_WITH_OTHER_PATHS": "fix: commit doc/baseline.json alone; commit the other paths in a commit of their own",
    "BASELINE_BY_AGENT": (
        "fix: an agent does not change the baseline; restore doc/baseline.json and ask the owner to run "
        "baseline.py build in the owner's own terminal"
    ),
    "EDITED": (
        "fix: an expected value is written only by baseline.py build; restore doc/baseline.json from the last "
        "commit that build wrote"
    ),
    "MARK_MISSING": (
        'fix: fetch the marks with git fetch origin "refs/tags/last-good/*:refs/tags/last-good/*"; when there is '
        "none, the owner names the last good version with baseline.py mark; no agent guesses it"
    ),
    "MARK_INVALID": "fix: the owner deletes that tag and names the last good version again with baseline.py mark",
    "DIFFERS": (
        "fix: change the code until the row prints what it printed before; when the change of the row is meant, "
        "the owner runs baseline.py build --row <id> and commits doc/baseline.json alone"
    ),
    "ROWS_NOT_RUN": "fix: check out the commit with a clean work tree, run baseline.py check, then push again",
}

# The project's own program: each argument names one path a user takes.
APP_TEXT: Final[str] = """import sys
command = sys.argv[1]
if command == "hello":
    print("hello, world")
elif command == "sum":
    print(sum(int(word) for word in sys.argv[2:]))
elif command == "missing":
    print("no such invoice", file=sys.stderr)
    sys.exit(4)
"""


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


def require_program() -> None:
    """Every test fails here, for the right reason, while the program of the ticket does not exist."""
    assert PROGRAM.is_file(), f"the file does not exist: {PROGRAM}"


def python() -> str:
    return Path(sys.executable).as_posix()


def row_digest(exit_code: int, lines: list[str]) -> str:
    text = f"exit={exit_code}\n" + "".join(line + "\n" for line in lines)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def run(argv: list[str], cwd: Path, env: dict[str, str], stdin: bytes = b"") -> Result:
    completed = subprocess.run(argv, cwd=cwd, env=env, input=stdin, capture_output=True, check=False, timeout=600)
    return Result(
        completed.returncode,
        completed.stdout.decode("utf-8", errors="backslashreplace").replace("\r\n", "\n"),
        completed.stderr.decode("utf-8", errors="backslashreplace").replace("\r\n", "\n"),
    )


class Sandbox:
    """The environments of every program a test starts: the owner's shell and an agent's shell."""

    def __init__(self, root: Path) -> None:
        home = root / "home"
        home.mkdir(parents=True, exist_ok=True)
        empty = root / "empty-gitconfig"
        empty.write_bytes(b"")
        dropped = {"HOME", "XDG_CONFIG_HOME", AGENT_VARIABLE}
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
                "GIT_AUTHOR_NAME": "baseline-test",
                "GIT_AUTHOR_EMAIL": "",
                "GIT_COMMITTER_NAME": "baseline-test",
                "GIT_COMMITTER_EMAIL": "",
            }
        )
        self.owner: dict[str, str] = base
        agent = dict(base)
        agent[AGENT_VARIABLE] = "1"
        self.agent: dict[str, str] = agent


def git_program() -> str:
    return "git"


class Project:
    """A project with its own small program and, once written, its baseline file."""

    def __init__(self, path: Path, sandbox: Sandbox) -> None:
        self.path = path
        self.sandbox = sandbox

    def git_result(self, *args: str, env: dict[str, str] | None = None) -> Result:
        return run([git_program(), "-c", "core.autocrlf=false", *args], self.path, env or self.sandbox.owner)

    def git(self, *args: str, env: dict[str, str] | None = None) -> str:
        result = self.git_result(*args, env=env)
        assert result.code == 0, f"git {' '.join(args)} failed\n{result.text()}"
        return result.stdout

    def write(self, relative: str, text: str) -> None:
        path = self.path / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8"))

    def read_text(self, relative: str) -> str:
        return (self.path / relative).read_bytes().decode("utf-8")

    def tip(self, ref: str = "HEAD") -> str:
        return self.git("rev-parse", ref).strip()

    def commit_all(self, message: str, env: dict[str, str] | None = None) -> Result:
        self.git("add", "-A")
        return self.git_result("commit", "-q", "-m", message, env=env)

    def program(self, *args: str, agent: bool = False, stdin: bytes = b"", folder: Path | None = None) -> Result:
        require_program()
        env = self.sandbox.agent if agent else self.sandbox.owner
        where = folder or self.path
        return run([sys.executable, "-I", "-X", "utf8", str(PROGRAM), *args, "--repo", str(where)], where, env, stdin)

    def build(self, *rows: str, agent: bool = False) -> Result:
        extra: list[str] = []
        for ident in rows:
            extra += ["--row", ident]
        return self.program("build", *extra, agent=agent)

    def check(self, agent: bool = False) -> Result:
        return self.program("check", agent=agent)

    def mark(self, agent: bool = False) -> Result:
        return self.program("mark", agent=agent)

    def gate(self, commit: str = "HEAD", *, all_rows: bool = False, agent: bool = False) -> Result:
        extra = ["--all-rows"] if all_rows else []
        return self.program("gate", "--commit", commit, *extra, agent=agent)

    def guard(self, lines: str, agent: bool = False) -> Result:
        return self.program("guard", agent=agent, stdin=lines.encode("utf-8"))

    def baseline(self) -> dict[str, object]:
        loaded = json.loads(self.read_text(BASELINE))
        assert isinstance(loaded, dict)
        return loaded

    def expected_of(self, ident: str) -> dict[str, object]:
        rows = self.baseline()["rows"]
        assert isinstance(rows, list)
        for item in rows:
            assert isinstance(item, dict)
            if item["id"] == ident:
                expected = item.get("expected")
                assert isinstance(expected, dict), f"row {ident} is not built"
                return expected
        raise AssertionError(f"no row {ident}")

    def hook_on(self) -> None:
        """A reference-transaction hook that stands for the project's hook: it runs gate and guard as section 10 says."""
        require_program()
        program = PROGRAM.as_posix()
        body = (
            "#!/bin/sh\n"
            '[ "$1" = prepared ] || exit 0\n'
            "input=$(cat)\n"
            "top=$(git rev-parse --show-toplevel) || exit 1\n"
            f"printf '%s\\n' \"$input\" | '{python()}' -I -X utf8 '{program}' guard --repo \"$top\" >&2 || exit 1\n"
            "for new in $(printf '%s\\n' \"$input\" | while read -r old new ref; do\n"
            "    case $ref in refs/heads/*) ;; *) continue ;; esac\n"
            "    case $new in ref:*) continue ;; *[!0]*) ;; *) continue ;; esac\n"
            '    [ "$new" = "$old" ] || echo "$new"\n'
            "done); do\n"
            f"    '{python()}' -I -X utf8 '{program}' gate --repo \"$top\" --commit \"$new\" >&2 || exit 1\n"
            "done\n"
            "exit 0\n"
        )
        hook = self.path / ".git" / "test-hooks" / "reference-transaction"
        hook.parent.mkdir(parents=True, exist_ok=True)
        hook.write_bytes(body.encode("utf-8"))
        hook.chmod(0o755)
        self.git("config", "--local", "core.hooksPath", ".git/test-hooks")


def rows_text(rows: list[dict[str, object]]) -> str:
    return json.dumps({"schema": 1, "rows": rows}, indent=1) + "\n"


def app_row(ident: str, *words: str, seconds: int = 1) -> dict[str, object]:
    """A row of the project's program, started by {python}, which the program replaces with its own interpreter."""
    return {"id": ident, "argv": ["{python}", "app.py", *words], "seconds": seconds}


THREE_ROWS: Final[list[dict[str, object]]] = [
    app_row("hello", "hello"),
    app_row("sum", "sum", "2", "3"),
    app_row("missing", "missing"),
]


def make_project(root: Path, *, rows: list[dict[str, object]] | None = None, name: str = "project") -> Project:
    """A project whose first commit holds its program, and whose second commit holds its rows, not yet built."""
    sandbox = Sandbox(root / f"{name}-sandbox")
    path = root / name
    path.mkdir(parents=True)
    project = Project(path, sandbox)
    project.git("-c", "init.defaultBranch=main", "init", "-q")
    project.write("app.py", APP_TEXT)
    project.write("README.md", "# A project\n")
    project.git("add", "-A")
    project.git("commit", "-q", "-m", "first")
    if rows is not None:
        project.write(BASELINE, rows_text(rows))
        project.git("add", "-A")
        project.git("commit", "-q", "-m", "rows")
    return project


def built_project(root: Path, *, rows: list[dict[str, object]] | None = None, marked: bool = True) -> Project:
    """The owner built the rows and committed the file alone; with marked, the owner also set the mark."""
    project = make_project(root, rows=rows if rows is not None else THREE_ROWS)
    built = project.build()
    assert built.code == 0, built.text()
    committed = project.commit_all("baseline")
    assert committed.code == 0, committed.text()
    if marked:
        marking = project.mark()
        assert marking.code == 0, marking.text()
    return project


def break_hello(project: Project) -> None:
    project.write("app.py", APP_TEXT.replace('print("hello, world")', 'print("Hello, World!")'))


def path_word(text: str) -> str:
    """A path in a line that the owner copies into a terminal: in double quotes when it holds a space."""
    return f'"{text}"' if " " in text else text


def own_terminal_line(project: Project, command: str) -> str:
    """The line after an AGENT_SHELL refusal: the command the owner runs in the owner's own terminal."""
    top = project.git("rev-parse", "--show-toplevel").strip()
    words = [path_word(python()), path_word(PROGRAM.resolve().as_posix()), command, "--repo", path_word(top)]
    return "next: in your own terminal, not an agent's, run: " + " ".join(words)


BUILD_NEXT: Final[str] = f"next: read every NEW and CHANGED row above; commit {BASELINE} alone and push it, in your own terminal"


def refusal(result: Result) -> list[str]:
    """The lines from the first REFUSED counting line to the end of what was printed."""
    lines = result.all_lines
    starts = [n for n, line in enumerate(lines) if line.startswith("GATE REFUSED (") or line.startswith("GUARD REFUSED (")]
    assert starts, result.text()
    return lines[starts[0]:]
