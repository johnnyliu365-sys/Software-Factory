"""Shared helpers of the acceptance tests of ticket 89: the plugin's hook before an agent's shell command.

The tests run the check program and the hook's command only as programs; nothing here imports them. No test
starts a session of an agent host: each one gives the program a standard input of the shape the control plane
saw in the sessions of order item 0am (its keys are the control plane's record, not that row's) and reads its
exit and its standard error.

Each test builds a plugin folder of its own in a temporary folder, laid out as the release will lay it out: the
check program beside ticket 88's project_hooks.py, index_pins.py and reference-transaction and ticket 90's
worktree_slots.py in skills/johnny-project-takeover/scripts/, and the changed hook file at hooks/hooks.json.
Every program a test starts runs with an empty global git configuration, no system configuration and a home
folder inside the test's temporary folder, so no git setting of the host or the user is read or written.
"""

from __future__ import annotations

import json
import os
import shutil
import stat
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Final

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
# The one place that names where the files of this ticket stand until the release of the next version, which
# moves them into the plugin and changes this constant.
RELEASE: Final[Path] = REPO_ROOT / "doc" / "handoffs" / "2026" / "workflow-governance" / "release-edits" / "89"
GUARD_SOURCE: Final[Path] = RELEASE / "git_command_guard.py"
HOOKS_OLD: Final[Path] = RELEASE / "hooks-json.old"
HOOKS_NEW: Final[Path] = RELEASE / "hooks-json.new"
# Ticket 88's files, read from where ticket 88 keeps them until the same release.
RELEASE_88: Final[Path] = REPO_ROOT / "doc" / "handoffs" / "2026" / "workflow-governance" / "release-edits" / "88"
FILES_88: Final[tuple[str, ...]] = ("project_hooks.py", "index_pins.py", "reference-transaction")
# Ticket 90's program and reference, read from where ticket 90 keeps them until the same release.
RELEASE_90: Final[Path] = REPO_ROOT / "doc" / "handoffs" / "2026" / "workflow-governance" / "release-edits" / "90"
SLOTS_PROGRAM: Final[str] = "worktree_slots.py"
SLOTS_REFERENCE: Final[Path] = RELEASE_90 / "worktree-slots.md"
PUBLISHED_HOOKS: Final[Path] = REPO_ROOT / "hooks" / "hooks.json"

SCRIPTS: Final[str] = "skills/johnny-project-takeover/scripts"
GUARD: Final[str] = "git_command_guard.py"
MARK: Final[str] = ".githooks/hooks-manifest.json"

INSIST: Final[str] = "if the user insists: the user runs the command in their own terminal; this check stops agents only"
FIX_NO_VERIFY: Final[str] = "fix: run it without that option; an agent does not skip git's hooks, which are the project's checks"
FIX_HOOKS_PATH: Final[str] = "fix: run it without changing core.hooksPath; to read the setting, use git config --get core.hooksPath"
FIX_FAULT: Final[str] = "fix: the check could not judge the command, so it refuses it; tell the user the line above"
OFF_UNSET: Final[str] = "status: OFF HOOKS_PATH_UNSET core.hooksPath is not set in this clone"
OFF_NOT_INSTALLED: Final[str] = "status: OFF NOT_INSTALLED .githooks/hooks-manifest.json is missing in this worktree"
SET_PATH: Final[str] = "git config core.hooksPath .githooks"
NO_PYTHON: Final[str] = "git command refused: no Python 3.11 or later (tried py -3, python3, python)"
# The three statements of section 8 of ticket 90's reference that item F reads, byte for byte.
SLOTS_MARK: Final[str] = ".worktree-slots.json"
COPYING_STATEMENT: Final[str] = (
    "Copying the project is any of these commands: `git clone` whose source is the project's top folder, a folder"
    " inside it, its git folder or the address of one of its remotes; `git worktree add` run in any folder of the"
    " project; a recursive copy whose source is the project's top folder. A clone of another repository is not"
    " copying the project."
)
MARK_STATEMENT: Final[str] = (
    "A project uses fixed slots when the file `.worktree-slots.json` stands at the top of its work tree or of the"
    " main worktree of its clone."
)
FIX_SLOTS: Final[str] = (
    'fix: this project uses fixed working copies; take one instead, and give it back when you are done: "<python>"'
    ' "<program>" take --repo "<top>" --holder <run id> --commit <commit>'
)


@dataclass(frozen=True)
class Result:
    code: int
    stdout: str
    stderr: str

    @property
    def lines(self) -> list[str]:
        """The lines of standard error, where the program writes everything it says."""
        return self.stderr.splitlines()

    def text(self) -> str:
        return f"exit={self.code}\n--- stdout\n{self.stdout}\n--- stderr\n{self.stderr}"


def require_release_files() -> None:
    """Every test fails here, for the right reason, while the files of the ticket do not exist."""
    for path in (GUARD_SOURCE, HOOKS_OLD, HOOKS_NEW, *(RELEASE_88 / name for name in FILES_88), RELEASE_90 / SLOTS_PROGRAM, SLOTS_REFERENCE):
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


class Sandbox:
    """The environment of every program a test starts, and the plugin folder of the test."""

    def __init__(self, root: Path) -> None:
        require_release_files()
        self.root = root
        home = root / "home"
        home.mkdir(parents=True, exist_ok=True)
        empty = root / "empty-gitconfig"
        empty.write_bytes(b"")
        self.stubs = root / "stubs"
        real = Path(sys.executable).as_posix()
        # The hook's command and ticket 88's git hook try `py -3` first; this one runs the test's own Python.
        stub(self.stubs, "py", f"[ \"$1\" = -3 ] || exit 9\nshift\nexec '{real}' \"$@\"")
        base = {
            key: value
            for key, value in os.environ.items()
            if not key.upper().startswith("GIT_") and key.upper() not in {"HOME", "XDG_CONFIG_HOME"}
        }
        base.update(
            {
                "HOME": str(home),
                "GIT_CONFIG_GLOBAL": str(empty),
                "GIT_CONFIG_NOSYSTEM": "1",
                "GIT_CEILING_DIRECTORIES": str(root),
                "GIT_AUTHOR_NAME": "guard-test",
                "GIT_AUTHOR_EMAIL": "",
                "GIT_COMMITTER_NAME": "guard-test",
                "GIT_COMMITTER_EMAIL": "",
                "PATH": os.pathsep.join(str(entry) for entry in [self.stubs, *host_path()]),
            }
        )
        self.env: dict[str, str] = base
        self.plugin = root / "plugin"
        scripts = self.plugin / SCRIPTS
        scripts.mkdir(parents=True)
        shutil.copyfile(GUARD_SOURCE, scripts / GUARD)
        for name in FILES_88:
            shutil.copyfile(RELEASE_88 / name, scripts / name)
        shutil.copyfile(RELEASE_90 / SLOTS_PROGRAM, scripts / SLOTS_PROGRAM)
        (self.plugin / "hooks").mkdir()
        shutil.copyfile(HOOKS_NEW, self.plugin / "hooks" / "hooks.json")
        self.guard = scripts / GUARD

    def no_python(self) -> dict[str, str]:
        """An environment in which every name the hook's command tries fails."""
        folder = self.root / "no-python"
        for name in ("py", "python3", "python"):
            stub(folder, name, "exit 9009")
        env = dict(self.env)
        env["PATH"] = os.pathsep.join(str(entry) for entry in [folder, *host_path()])
        return env


def run(argv: list[str], cwd: Path, env: dict[str, str], stdin: bytes = b"") -> Result:
    completed = subprocess.run(argv, cwd=cwd, env=env, input=stdin, capture_output=True, check=False)
    return Result(
        completed.returncode,
        completed.stdout.decode("utf-8", errors="backslashreplace").replace("\r\n", "\n"),
        completed.stderr.decode("utf-8", errors="backslashreplace").replace("\r\n", "\n"),
    )


def hook_input(command: str, cwd: Path, tool: str = "Bash", *, subagent: bool = False) -> bytes:
    """The standard input of the hook, with the keys the control plane saw on the first host in the sessions of
    order item 0am (the control plane's record of them, not the row)."""
    document: dict[str, object] = {
        "cwd": str(cwd),
        "effort": "high",
        "hook_event_name": "PreToolUse",
        "permission_mode": "default",
        "prompt_id": "prompt-1",
        "session_id": "session-1",
        "tool_input": {"command": command, "description": "a command of the test"},
        "tool_name": tool,
        "tool_use_id": "tool-use-1",
        "transcript_path": str(cwd / "transcript.jsonl"),
    }
    if subagent:
        document["agent_id"] = "agent-1"
        document["agent_type"] = "general-purpose"
    return json.dumps(document).encode("utf-8")


def judge(sandbox: Sandbox, command: str, cwd: Path, tool: str = "Bash", *, subagent: bool = False) -> Result:
    """The check program of the test's plugin folder, run as the hook runs it, on one command."""
    argv = [sys.executable, "-I", "-X", "utf8", str(sandbox.guard)]
    return run(argv, cwd, sandbox.env, hook_input(command, cwd, tool, subagent=subagent))


def git_program() -> str:
    found = shutil.which("git")
    assert found is not None, "git is not on PATH"
    return found


def git(sandbox: Sandbox, folder: Path, *args: str) -> str:
    result = run([git_program(), "-c", "core.autocrlf=false", *args], folder, sandbox.env)
    assert result.code == 0, f"git {' '.join(args)} failed\n{result.text()}"
    return result.stdout


def make_repository(sandbox: Sandbox, path: Path) -> Path:
    """A git repository with one commit and no hook turned on: a project that never turned the hooks on."""
    path.mkdir(parents=True)
    git(sandbox, path, "-c", "init.defaultBranch=main", "init", "-q")
    (path / "README.md").write_bytes(b"# A target project\n")
    git(sandbox, path, "add", "-A")
    git(sandbox, path, "commit", "-q", "-m", "first")
    return path


def turn_hooks_on(sandbox: Sandbox, project: Path) -> None:
    """Ticket 88's command, run by the project's owner, and its files committed."""
    installer = sandbox.plugin / SCRIPTS / "project_hooks.py"
    result = run([sys.executable, "-I", "-X", "utf8", str(installer), "install", "--repo", str(project)], project, sandbox.env)
    assert result.code == 0, result.text()
    git(sandbox, project, "commit", "-q", "-m", "turn the hooks on")


def marked_project(sandbox: Sandbox, path: Path) -> Path:
    project = make_repository(sandbox, path)
    turn_hooks_on(sandbox, project)
    return project


def use_slots(sandbox: Sandbox, project: Path) -> Path:
    """Ticket 90's command, run by the project's owner with one slot, and its mark committed. Returns the slot."""
    (project / ".gitignore").write_bytes(b"/.worktrees/\n")
    git(sandbox, project, "add", ".gitignore")
    git(sandbox, project, "commit", "-q", "-m", "ignore the slots")
    maker = sandbox.plugin / SCRIPTS / SLOTS_PROGRAM
    result = run([sys.executable, "-I", "-X", "utf8", str(maker), "make", "--repo", str(project), "--count", "1"], project, sandbox.env)
    assert result.code == 0, result.text()
    git(sandbox, project, "commit", "-q", "-m", "use fixed slots")
    slot = project / ".worktrees" / "slot-01"
    assert slot.is_dir() and (project / SLOTS_MARK).is_file(), result.text()
    return slot


def fresh_clone(sandbox: Sandbox, project: Path, path: Path) -> Path:
    """A clone of the project in which ticket 88's command was never run: git has no hook there."""
    git(sandbox, project.parent, "clone", "-q", str(project), str(path))
    return path


def refused(result: Result) -> list[str]:
    """The lines of a refusal; it fails the test when the command was not refused."""
    assert result.code == 2, result.text()
    lines = result.lines
    assert lines and lines[0].startswith("git command refused ("), result.text()
    assert lines[-1] == INSIST, result.text()
    return lines


def allowed(result: Result) -> None:
    """The command runs, and the program says nothing."""
    assert result.code == 0, result.text()
    assert result.stdout == "" and result.stderr == "", result.text()


def finding_lines(result: Result) -> list[str]:
    """The lines between the first line and the first `fix:` line."""
    lines = refused(result)
    kept: list[str] = []
    for line in lines[1:]:
        if line.startswith("fix: "):
            break
        kept.append(line)
    return kept


def same_folder(printed: str, folder: Path) -> bool:
    return Path(printed).is_dir() and os.path.samefile(printed, folder)


def hook_document(path: Path = HOOKS_NEW) -> dict[str, object]:
    parsed: object = json.loads(path.read_bytes().decode("utf-8"))
    assert isinstance(parsed, dict), f"{path} is not a JSON object"
    return {str(key): value for key, value in parsed.items()}


def entries(document: dict[str, object], event: str) -> list[object]:
    hooks = document.get("hooks")
    assert isinstance(hooks, dict), "the file has no hooks object"
    found = hooks.get(event)
    assert isinstance(found, list), f"the file has no {event} list"
    return list(found)


def hook_command(path: Path = HOOKS_NEW) -> str:
    """The command of the one hook before a tool call."""
    groups = entries(hook_document(path), "PreToolUse")
    assert len(groups) == 1 and isinstance(groups[0], dict), groups
    inner = groups[0].get("hooks")
    assert isinstance(inner, list) and len(inner) == 1 and isinstance(inner[0], dict), groups
    command = inner[0].get("command")
    assert isinstance(command, str), groups
    return command


def bash_program() -> Path:
    """Git Bash on Windows, never a bare `bash` (it can be the WSL launcher); bash elsewhere."""
    if os.name == "nt":
        named = os.environ.get("CLAUDE_CODE_GIT_BASH_PATH")
        path = Path(named) if named else Path(r"C:\Program Files\Git\bin\bash.exe")
    else:
        found = shutil.which("bash")
        assert found is not None, "bash is not on PATH"
        path = Path(found)
    assert path.is_file(), f"no bash at {path}"
    return path


def run_hook(sandbox: Sandbox, command: str, cwd: Path, *, env: dict[str, str] | None = None) -> Result:
    """The hook's command as the first host started it on Windows in the sessions of order item 0am, by the
    control plane's record of them: through bash, with CLAUDE_PLUGIN_ROOT in its environment. The test also
    writes the plugin's folder into the command, as the second host did for its SessionStart hook."""
    root = sandbox.plugin.as_posix()
    text = hook_command(sandbox.plugin / "hooks" / "hooks.json").replace("${CLAUDE_PLUGIN_ROOT}", root)
    environment = dict(env or sandbox.env)
    environment["CLAUDE_PLUGIN_ROOT"] = root
    return run([str(bash_program()), "-c", text], cwd, environment, hook_input(command, cwd))
