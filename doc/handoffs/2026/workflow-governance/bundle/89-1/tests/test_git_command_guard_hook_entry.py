"""Ticket 89, items A and D: the plugin's hook file gains one hook before a shell command, and its command fails
closed (reference sections 7 and 8).

The hook file of the next version is kept as an exact edit of the published one (hooks-json.old to
hooks-json.new). The command is run through bash, as the first host starts it on Windows (order item 0am), with
the plugin folder of the test written into it; no session of an agent host is started.
"""

from __future__ import annotations

import json
from pathlib import Path

from git_command_guard_support import (
    FIX_NO_VERIFY,
    HOOKS_NEW,
    HOOKS_OLD,
    INSIST,
    NO_PYTHON,
    PUBLISHED_HOOKS,
    SCRIPTS,
    GUARD,
    Sandbox,
    entries,
    hook_command,
    hook_document,
    make_repository,
    refused,
    require_release_files,
    run_hook,
)

MATCHER = "Bash|PowerShell"
TIMEOUT = 10
PROGRAM = "${CLAUDE_PLUGIN_ROOT}/skills/johnny-project-takeover/scripts/git_command_guard.py"


def test_the_kept_old_text_is_the_published_hook_file() -> None:
    require_release_files()
    assert HOOKS_OLD.read_bytes() == PUBLISHED_HOOKS.read_bytes()


def test_the_new_hook_file_keeps_the_session_hook_and_adds_one_hook_before_a_shell_command() -> None:
    require_release_files()
    old = hook_document(HOOKS_OLD)
    new = hook_document(HOOKS_NEW)
    assert list(new) == ["hooks"]
    hooks = new["hooks"]
    assert isinstance(hooks, dict) and list(hooks) == ["SessionStart", "PreToolUse"], hooks
    assert entries(new, "SessionStart") == entries(old, "SessionStart")
    assert entries(new, "PreToolUse") == [
        {
            "matcher": MATCHER,
            "hooks": [{"type": "command", "command": hook_command(), "timeout": TIMEOUT, "onFailure": "block"}],
        }
    ]
    text = HOOKS_NEW.read_bytes().decode("utf-8")
    assert text == json.dumps(new, indent=2, ensure_ascii=False) + "\n"
    assert b"\r" not in HOOKS_NEW.read_bytes()


def test_the_command_is_ascii_and_names_the_program_in_the_plugin_folder() -> None:
    require_release_files()
    command = hook_command()
    assert command.isascii()
    assert command.count(PROGRAM) == 1
    assert command.startswith("input=$(cat); ")


def test_an_ordinary_command_runs_without_starting_python(tmp_path: Path) -> None:
    sandbox = Sandbox(tmp_path / "sandbox")
    folder = make_repository(sandbox, tmp_path / "plain")
    assert "git" not in str(folder).casefold(), f"the case needs a folder whose path holds no 'git': {folder}"
    for command in ("ls -la", "python -m pytest tests -q"):
        result = run_hook(sandbox, command, folder, env=sandbox.no_python())
        assert result.code == 0 and result.stderr == "", result.text()


def test_the_command_refuses_a_skipping_flag_through_the_program(tmp_path: Path) -> None:
    sandbox = Sandbox(tmp_path / "sandbox")
    folder = make_repository(sandbox, tmp_path / "plain")
    result = run_hook(sandbox, "git commit --no-verify -m x", folder)
    assert refused(result) == ["git command refused (1)", "NO_VERIFY --no-verify", FIX_NO_VERIFY, INSIST], result.text()
    environment = run_hook(sandbox, "GIT_CONFIG_COUNT=1 ls", folder)
    assert environment.code == 2 and "HOOKS_PATH_ENV GIT_CONFIG_COUNT" in environment.lines, environment.text()
    plain = run_hook(sandbox, "git status", folder)
    assert plain.code == 0 and plain.stderr == "", plain.text()


def test_the_command_refuses_a_git_command_when_no_python_is_found(tmp_path: Path) -> None:
    sandbox = Sandbox(tmp_path / "sandbox")
    folder = make_repository(sandbox, tmp_path / "plain")
    result = run_hook(sandbox, "git status", folder, env=sandbox.no_python())
    assert result.code == 2, result.text()
    assert result.stderr.splitlines() == [NO_PYTHON], result.text()


def test_the_command_refuses_when_the_program_is_missing_or_fails(tmp_path: Path) -> None:
    sandbox = Sandbox(tmp_path / "sandbox")
    folder = make_repository(sandbox, tmp_path / "plain")
    program = sandbox.plugin / SCRIPTS / GUARD
    program.write_bytes(b"raise SystemExit(1)\n")
    failed = run_hook(sandbox, "git status", folder)
    assert failed.code == 2, failed.text()
    assert failed.stderr.splitlines() == ["git command refused: the check failed (exit 1)"], failed.text()
    program.unlink()
    missing = run_hook(sandbox, "git status", folder)
    assert missing.code == 2, missing.text()
    assert missing.stderr.splitlines() == [f"git command refused: the check {program.as_posix()} is missing"], missing.text()
