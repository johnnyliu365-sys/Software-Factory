"""Shared helpers of the acceptance tests of ticket 92: the plugin's hook before a subagent is started.

The tests run the check program and the hook's command only as programs; nothing here imports them. No test
starts a session of an agent host: each one gives the program a standard input of the shape the control plane
saw in the sessions of order item 0ap (5) (its keys are the control plane's record, not that row's) and reads
its exit and its standard error.

Each test builds a plugin folder of its own in a temporary folder, laid out as the release will lay it out: the
check program beside the published spec_bundle_runner.py in skills/johnny-project-takeover/scripts/, and the
changed hook file at hooks/hooks.json. A test project is a git repository the test makes, with a bundle whose
manifest and confirmation record the test writes. Every program a test starts runs with an empty global git
configuration, no system configuration and a home folder inside the test's temporary folder.
"""

from __future__ import annotations

import hashlib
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
RELEASE: Final[Path] = REPO_ROOT / "doc" / "handoffs" / "2026" / "workflow-governance" / "release-edits" / "92"
GUARD_SOURCE: Final[Path] = RELEASE / "subagent_start_guard.py"
HOOKS_OLD: Final[Path] = RELEASE / "hooks-json.old"
HOOKS_NEW: Final[Path] = RELEASE / "hooks-json.new"
# Ticket 89's new hook file, read from where ticket 89 keeps it until the same release: the old text of this edit.
HOOKS_89_NEW: Final[Path] = REPO_ROOT / "doc" / "handoffs" / "2026" / "workflow-governance" / "release-edits" / "89" / "hooks-json.new"
SCRIPTS: Final[str] = "skills/johnny-project-takeover/scripts"
RUNNER: Final[str] = "spec_bundle_runner.py"
RUNNER_SOURCE: Final[Path] = REPO_ROOT / SCRIPTS / RUNNER
SEAT_INSTRUCTION: Final[Path] = REPO_ROOT / "skills" / "johnny-project-takeover" / "references" / "spec-bundle-seat-instruction.md"
GUARD: Final[str] = "subagent_start_guard.py"
MATCHER: Final[str] = "Agent|Task"

FIRST_LINE: Final[str] = 'ACTION_REQUIRED: "make the acceptance tests of the spec bundle pass"'
KINDS: Final[tuple[str, ...]] = ("ticket-drafting", "review", "decision-support", "search")
BUNDLE: Final[str] = "doc/handoffs/2026/demo/bundle/7-1"
MANIFEST: Final[str] = BUNDLE + "/manifest.json"
MANIFEST_BYTES: Final[bytes] = b'{"schema_version": 3, "made_by": "the test"}\n'

PREFIX: Final[str] = "subagent start refused: "
LAST: Final[str] = "this check judges the start of a seat only; it does not judge what a started seat does"
FIX_NESTED: Final[str] = (
    "fix: in a project that uses spec bundles only the main session starts a seat; return to the agent that"
    " started you and say what you needed"
)
FIX_NO_BUNDLE: Final[str] = (
    "fix: write the ticket's spec bundle, show the owner its read-back, record the owner's answer beside the bundle,"
    " then start the seat with the seat instruction of spec-bundle-seat-instruction.md; a seat that writes no product"
    ' code starts with the first line seat_kind: "<kind>", where <kind> is ticket-drafting, review, decision-support or search'
)
FIX_MANIFEST: Final[str] = (
    'fix: name one manifest of this project\'s bundles in the line manifest: "<path>", at'
    " doc/handoffs/<year>/<feature>/bundle/<ticket-id>-<n>/manifest.json, and the sha256 of its bytes in the line"
    ' manifest_sha256: "<sha256>"'
)
FIX_CONFIRMATION: Final[str] = (
    "fix: show the owner the read-back of this bundle with spec_bundle_readback.py show, record the owner's answer"
    " with spec_bundle_readback.py record, then start the seat again"
)
FIX_FAULT: Final[str] = "fix: the check could not judge the start, so it refuses it; tell the user the line above"
NO_BUNDLE: Final[str] = "NO_BUNDLE the instruction is not the seat instruction of a spec bundle"
NESTED: Final[str] = "NESTED_START a subagent starts a seat"
NO_PYTHON: Final[str] = "subagent start refused: no Python 3.11 or later (tried py -3, python3, python)"
PARAGRAPH: Final[str] = (
    "Implement ticket 7. Change src/app.py so that the report shows the totals, add tests, and commit when they pass."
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
    for path in (GUARD_SOURCE, HOOKS_OLD, HOOKS_NEW, RUNNER_SOURCE):
        assert path.is_file(), f"the file does not exist: {path}"


def host_path() -> list[Path]:
    return [Path(entry) for entry in os.environ.get("PATH", "").split(os.pathsep) if entry]


def stub(folder: Path, name: str, body: str) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / name
    path.write_bytes(("#!/bin/sh\n" + body + "\n").encode("utf-8"))
    path.chmod(path.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)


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
        # The hook's command tries `py -3` first; this one runs the test's own Python.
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
        shutil.copyfile(RUNNER_SOURCE, scripts / RUNNER)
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


def hook_input(
    prompt: str,
    cwd: Path,
    tool: str = "Agent",
    *,
    subagent: bool = False,
    background: bool = False,
    subagent_type: str = "general-purpose",
) -> bytes:
    """The standard input of the hook, with the keys the control plane saw on the first host in the sessions of
    order item 0ap (5) (the control plane's record of them, not the row)."""
    document: dict[str, object] = {
        "cwd": str(cwd),
        "effort": "high",
        "hook_event_name": "PreToolUse",
        "permission_mode": "default",
        "prompt_id": "prompt-1",
        "session_id": "session-1",
        "tool_input": {
            "prompt": prompt,
            "description": "a seat of the test",
            "subagent_type": subagent_type,
            "run_in_background": background,
        },
        "tool_name": tool,
        "tool_use_id": "tool-use-1",
        "transcript_path": str(cwd / "transcript.jsonl"),
    }
    if subagent:
        document["agent_id"] = "agent-1"
        document["agent_type"] = "general-purpose"
    return json.dumps(document).encode("utf-8")


def judge_input(sandbox: Sandbox, stdin: bytes, cwd: Path) -> Result:
    """The check program of the test's plugin folder, run as the hook runs it."""
    argv = [sys.executable, "-I", "-X", "utf8", str(sandbox.guard)]
    return run(argv, cwd, sandbox.env, stdin)


def judge(
    sandbox: Sandbox,
    prompt: str,
    cwd: Path,
    tool: str = "Agent",
    *,
    subagent: bool = False,
    background: bool = False,
    subagent_type: str = "general-purpose",
) -> Result:
    stdin = hook_input(prompt, cwd, tool, subagent=subagent, background=background, subagent_type=subagent_type)
    return judge_input(sandbox, stdin, cwd)


def git_program() -> str:
    found = shutil.which("git")
    assert found is not None, "git is not on PATH"
    return found


def git(sandbox: Sandbox, folder: Path, *args: str) -> str:
    result = run([git_program(), "-c", "core.autocrlf=false", *args], folder, sandbox.env)
    assert result.code == 0, f"git {' '.join(args)} failed\n{result.text()}"
    return result.stdout


def make_repository(sandbox: Sandbox, path: Path) -> Path:
    """A git repository with one commit and no bundle: a project that does not use spec bundles."""
    path.mkdir(parents=True)
    git(sandbox, path, "-c", "init.defaultBranch=main", "init", "-q")
    (path / "README.md").write_bytes(b"# A target project\n")
    git(sandbox, path, "add", "-A")
    git(sandbox, path, "commit", "-q", "-m", "first")
    return path


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def write_bundle(project: Path, bundle: str = BUNDLE, content: bytes = MANIFEST_BYTES) -> Path:
    """A bundle directory with its manifest; the guard reads the manifest's bytes only."""
    folder = project / bundle
    folder.mkdir(parents=True, exist_ok=True)
    manifest = folder / "manifest.json"
    manifest.write_bytes(content)
    return manifest


def record(manifest: Path, digest: str | None = None) -> Path:
    """The owner's confirmation record of spec-bundle.md section 6, beside the bundle directory."""
    document = {
        "schema_version": 1,
        "manifest_sha256": digest if digest is not None else sha256(manifest.read_bytes()),
        "owner_answer": {
            "date": "2026-12-24",
            "source": "doc/requirements/active/2026/demo/REQ-20261224-001.md",
            "row": "Owner answer 2026-12-24 (the read-back of ticket 7)",
            "quote": "確認",
        },
    }
    path = manifest.parent.parent / (manifest.parent.name + ".confirmation.json")
    path.write_bytes((json.dumps(document, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    return path


def bundle_project(sandbox: Sandbox, path: Path, *, confirmed: bool = True) -> tuple[Path, Path]:
    """A project that uses spec bundles: one bundle, committed, with its record when `confirmed`."""
    project = make_repository(sandbox, path)
    manifest = write_bundle(project)
    if confirmed:
        record(manifest)
    git(sandbox, project, "add", "-A")
    git(sandbox, project, "commit", "-q", "-m", "the bundle of ticket 7")
    return project, manifest


def seat_instruction(manifest: str, digest: str) -> str:
    """The fixed seat instruction of spec-bundle-seat-instruction.md, its manifest and digest filled in."""
    template = SEAT_INSTRUCTION.read_bytes().decode("utf-8")
    assert template.split("\n", 1)[0] == FIRST_LINE, "the seat instruction's first line changed"
    return template.replace("<MANIFEST_PATH>", manifest).replace("<MANIFEST_SHA256>", digest)


def refused(result: Result) -> list[str]:
    """The three lines of a refusal; it fails the test when the start was not refused."""
    assert result.code == 2, result.text()
    lines = result.lines
    assert len(lines) == 3 and lines[0].startswith(PREFIX) and lines[2] == LAST, result.text()
    assert result.stdout == "", result.text()
    return lines


def finding(result: Result) -> str:
    """The finding of a refusal: its first line after the prefix."""
    return refused(result)[0][len(PREFIX):]


def allowed(result: Result) -> None:
    """The start goes ahead, and the program says nothing."""
    assert result.code == 0, result.text()
    assert result.stdout == "" and result.stderr == "", result.text()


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
    """The command of the one hook whose matcher is that of this ticket."""
    groups = [group for group in entries(hook_document(path), "PreToolUse") if isinstance(group, dict) and group.get("matcher") == MATCHER]
    assert len(groups) == 1, groups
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


def run_hook(sandbox: Sandbox, prompt: str, cwd: Path, *, env: dict[str, str] | None = None) -> Result:
    """The hook's command as the first host starts a hook's command on Windows, by the control plane's record of
    the sessions of order items 0am and 0ap: through bash, with CLAUDE_PLUGIN_ROOT in its environment. The test
    also writes the plugin's folder into the command, as the second host did for its SessionStart hook."""
    root = sandbox.plugin.as_posix()
    text = hook_command(sandbox.plugin / "hooks" / "hooks.json").replace("${CLAUDE_PLUGIN_ROOT}", root)
    environment = dict(env or sandbox.env)
    environment["CLAUDE_PLUGIN_ROOT"] = root
    return run([str(bash_program()), "-c", text], cwd, environment, hook_input(prompt, cwd))
