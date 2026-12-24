"""Ticket 92, items A and E: the plugin's hook file gains one hook before a subagent is started, and its command
fails closed (reference sections 1 and 7).

The hook file of the next version is kept as an exact edit whose old text is ticket 89's new hook file
(hooks-json.old to hooks-json.new). The command is run through bash, as the first host starts a hook's command on
Windows, with the plugin folder of the test written into it; no session of an agent host is started.
"""

from __future__ import annotations

import json
from pathlib import Path

from subagent_start_guard_support import (
    FIX_NO_BUNDLE,
    GUARD,
    HOOKS_89_NEW,
    HOOKS_NEW,
    HOOKS_OLD,
    LAST,
    MANIFEST,
    MANIFEST_BYTES,
    MATCHER,
    NO_BUNDLE,
    NO_PYTHON,
    PARAGRAPH,
    PREFIX,
    SCRIPTS,
    Sandbox,
    bundle_project,
    entries,
    hook_command,
    hook_document,
    refused,
    require_release_files,
    run_hook,
    seat_instruction,
    sha256,
)

TIMEOUT = 10
PROGRAM = "${CLAUDE_PLUGIN_ROOT}/skills/johnny-project-takeover/scripts/subagent_start_guard.py"
DIGEST = sha256(MANIFEST_BYTES)


def test_the_kept_old_text_is_the_new_hook_file_of_ticket_89() -> None:
    require_release_files()
    assert HOOKS_89_NEW.is_file(), f"the file does not exist: {HOOKS_89_NEW}"
    assert HOOKS_OLD.read_bytes() == HOOKS_89_NEW.read_bytes()


def test_the_new_hook_file_keeps_every_entry_and_adds_one_hook_before_a_subagent_is_started() -> None:
    require_release_files()
    old = hook_document(HOOKS_OLD)
    new = hook_document(HOOKS_NEW)
    assert list(new) == ["hooks"]
    hooks = new["hooks"]
    old_hooks = old["hooks"]
    assert isinstance(hooks, dict) and isinstance(old_hooks, dict), hooks
    assert list(hooks) == list(old_hooks) and "PreToolUse" in hooks, hooks
    for event in old_hooks:
        if event != "PreToolUse":
            assert entries(new, event) == entries(old, event), event
    assert entries(new, "PreToolUse") == [
        *entries(old, "PreToolUse"),
        {
            "matcher": MATCHER,
            "hooks": [{"type": "command", "command": hook_command(), "timeout": TIMEOUT, "onFailure": "block"}],
        },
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


def test_the_command_refuses_a_paragraph_through_the_program(tmp_path: Path) -> None:
    sandbox = Sandbox(tmp_path / "sandbox")
    project, _ = bundle_project(sandbox, tmp_path / "project")
    result = run_hook(sandbox, PARAGRAPH, project)
    assert refused(result) == [PREFIX + NO_BUNDLE, FIX_NO_BUNDLE, LAST], result.text()
    confirmed = run_hook(sandbox, seat_instruction(MANIFEST, DIGEST), project)
    assert confirmed.code == 0 and confirmed.stderr == "", confirmed.text()
    plain = tmp_path / "plain-folder"
    plain.mkdir()
    elsewhere = run_hook(sandbox, PARAGRAPH, plain)
    assert elsewhere.code == 0 and elsewhere.stderr == "", elsewhere.text()


def test_the_command_refuses_every_start_when_no_python_is_found(tmp_path: Path) -> None:
    sandbox = Sandbox(tmp_path / "sandbox")
    plain = tmp_path / "plain-folder"
    plain.mkdir()
    result = run_hook(sandbox, 'seat_kind: "search"\nFind the tests.', plain, env=sandbox.no_python())
    assert result.code == 2, result.text()
    assert result.stderr.splitlines() == [NO_PYTHON], result.text()


def test_the_command_refuses_when_the_program_is_missing_or_fails(tmp_path: Path) -> None:
    sandbox = Sandbox(tmp_path / "sandbox")
    plain = tmp_path / "plain-folder"
    plain.mkdir()
    program = sandbox.plugin / SCRIPTS / GUARD
    for code in (1, 3):
        program.write_bytes(f"raise SystemExit({code})\n".encode("utf-8"))
        failed = run_hook(sandbox, PARAGRAPH, plain)
        assert failed.code == 2, failed.text()
        assert failed.stderr.splitlines() == [f"subagent start refused: the check failed (exit {code})"], failed.text()
    program.unlink()
    missing = run_hook(sandbox, PARAGRAPH, plain)
    assert missing.code == 2, missing.text()
    assert missing.stderr.splitlines() == [f"subagent start refused: the check {program.as_posix()} is missing"], missing.text()
