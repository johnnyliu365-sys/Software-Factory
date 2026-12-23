"""Ticket 89, items A and B: the check program judges an agent's shell command before it runs, and refuses
one that would make git skip its hooks (reference sections 2 to 4 and 6).

Every case runs in a repository that never turned the hooks on, so only the refusals of item B can apply.
"""

from __future__ import annotations

import base64
import sys
from pathlib import Path

from git_command_guard_support import (
    FIX_FAULT,
    FIX_HOOKS_PATH,
    FIX_NO_VERIFY,
    INSIST,
    Result,
    Sandbox,
    allowed,
    finding_lines,
    hook_input,
    judge,
    make_repository,
    refused,
    run,
)


def nested_shell(depth: int) -> str:
    """`git commit -n -m x` inside `depth` strings of `sh -c`, each written in double quotes."""
    command = "git commit -n -m x"
    for _ in range(depth):
        escaped = command.replace("\\", "\\\\").replace("\"", "\\\"")
        command = f'sh -c "{escaped}"'
    return command


def project(tmp_path: Path) -> tuple[Sandbox, Path]:
    sandbox = Sandbox(tmp_path / "sandbox")
    return sandbox, make_repository(sandbox, tmp_path / "plain")


def assert_refused_with(result: Result, code: str, subject: str) -> None:
    assert f"{code} {subject}" in finding_lines(result), result.text()


def test_a_command_without_git_runs_and_nothing_is_said(tmp_path: Path) -> None:
    sandbox, folder = project(tmp_path)
    for command in ("ls -la", "python -m pytest tests -q", "echo digital legit", "Get-ChildItem"):
        allowed(judge(sandbox, command, folder))


def test_a_git_command_that_skips_nothing_runs_and_nothing_is_said(tmp_path: Path) -> None:
    sandbox, folder = project(tmp_path)
    for command in ("git status", "git commit -q -m x", "git push origin main", "git -c user.name=x -c core.autocrlf=false commit -m x"):
        allowed(judge(sandbox, command, folder))


def test_a_commit_with_the_skipping_flag_is_refused_with_the_rule_and_the_fix(tmp_path: Path) -> None:
    sandbox, folder = project(tmp_path)
    result = judge(sandbox, "git commit --no-verify -m x", folder)
    assert refused(result) == ["git command refused (1)", "NO_VERIFY --no-verify", FIX_NO_VERIFY, INSIST], result.text()
    assert result.stdout == "", result.text()


def test_a_subagent_is_judged_as_the_main_agent_is(tmp_path: Path) -> None:
    sandbox, folder = project(tmp_path)
    result = judge(sandbox, "git commit --no-verify -m x", folder, subagent=True)
    assert refused(result) == ["git command refused (1)", "NO_VERIFY --no-verify", FIX_NO_VERIFY, INSIST], result.text()


def test_every_form_of_the_skipping_flag_is_refused(tmp_path: Path) -> None:
    sandbox, folder = project(tmp_path)
    cases = {
        "git commit -n -m x": "-n",
        "git commit -nm x": "-nm",
        "git commit -an -m x": "-an",
        "git commit -m x --no-veri": "--no-veri",
        "git commit -m x --verify --no-verify": "--no-verify",
        "git merge --no-verify side": "--no-verify",
        "git push --no-verify origin main": "--no-verify",
        "git push origin main --no-verif": "--no-verif",
        "git am -n change.patch": "-n",
        "git am --no-verify change.patch": "--no-verify",
        "git rebase --no-verify main": "--no-verify",
        "git pull --no-verify": "--no-verify",
        "git ci --no-verify": "--no-verify",
    }
    for command, subject in cases.items():
        assert_refused_with(judge(sandbox, command, folder), "NO_VERIFY", subject)


def test_a_message_a_pathspec_or_another_option_that_looks_like_the_flag_runs(tmp_path: Path) -> None:
    sandbox, folder = project(tmp_path)
    for command in (
        "git commit -mn",
        "git commit -m -n",
        "git commit -m '--no-verify is refused now'",
        "git commit -m x -- --no-verify",
        "git commit -m --no-verify",
        "git push -n origin main",
        "git merge -n side",
        "git rebase -n main",
        "git pull --no-verify-signatures",
        "git log --grep=--no-verify",
        "git log --grep --no-verify",
        "git grep -n no-verify",
        "git grep -e --no-verify",
    ):
        allowed(judge(sandbox, command, folder))


def test_a_hooks_path_on_the_command_line_is_refused(tmp_path: Path) -> None:
    sandbox, folder = project(tmp_path)
    cases = {
        "git -c core.hooksPath=/dev/null commit -m x": "core.hooksPath=/dev/null",
        "git -c CORE.HOOKSPATH= status": "CORE.HOOKSPATH=",
        "git --config-env=core.hooksPath=HP commit -m x": "core.hooksPath=HP",
        "git --config-env core.hooksPath=HP commit -m x": "core.hooksPath=HP",
        "git -c include.path=/tmp/other.cfg commit -m x": "include.path=/tmp/other.cfg",
        "git -c includeIf.gitdir:~/work/.path=/tmp/other.cfg commit -m x": "includeIf.gitdir:~/work/.path=/tmp/other.cfg",
        "git -C sub -c core.hooksPath=x push": "core.hooksPath=x",
    }
    for command, subject in cases.items():
        result = judge(sandbox, command, folder)
        assert_refused_with(result, "HOOKS_PATH_OPTION", subject)
        assert FIX_HOOKS_PATH in result.lines, result.text()


def test_a_hooks_path_through_the_environment_is_refused(tmp_path: Path) -> None:
    sandbox, folder = project(tmp_path)
    cases = {
        "GIT_CONFIG_PARAMETERS=\"'core.hooksPath'='/dev/null'\" git commit -m x": "GIT_CONFIG_PARAMETERS",
        "env GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.hooksPath GIT_CONFIG_VALUE_0=/dev/null git commit -m x": "GIT_CONFIG_COUNT",
        "export GIT_CONFIG_COUNT=1; git status": "GIT_CONFIG_COUNT",
    }
    for command, subject in cases.items():
        assert_refused_with(judge(sandbox, command, folder), "HOOKS_PATH_ENV", subject)
    result = judge(sandbox, "$env:GIT_CONFIG_PARAMETERS = \"'core.hooksPath'='/dev/null'\"; git commit -m x", folder, "PowerShell")
    assert_refused_with(result, "HOOKS_PATH_ENV", "GIT_CONFIG_PARAMETERS")


def test_a_write_of_the_hooks_path_by_git_config_is_refused(tmp_path: Path) -> None:
    sandbox, folder = project(tmp_path)
    cases = {
        "git config core.hooksPath /dev/null": "core.hooksPath",
        "git config --unset core.hooksPath": "core.hooksPath",
        "git config --local --replace-all core.hookspath x": "core.hookspath",
        "git config set core.hooksPath x": "core.hooksPath",
        "git config unset core.hooksPath": "core.hooksPath",
        "git config core.hooksPath": "core.hooksPath",
        "git config --remove-section core": "--remove-section",
        "git config --edit": "--edit",
    }
    for command, subject in cases.items():
        result = judge(sandbox, command, folder)
        assert_refused_with(result, "HOOKS_PATH_CONFIG", subject)
        assert FIX_HOOKS_PATH in result.lines, result.text()


def test_a_read_of_the_hooks_path_runs(tmp_path: Path) -> None:
    sandbox, folder = project(tmp_path)
    for command in (
        "git config --get core.hooksPath",
        "git config --get-all core.hooksPath",
        "git config get core.hooksPath",
        "git config --list",
        "git config user.name someone",
    ):
        allowed(judge(sandbox, command, folder))


def test_git_is_found_in_every_shape_of_a_command_line(tmp_path: Path) -> None:
    sandbox, folder = project(tmp_path)
    for command in (
        "cd sub && git commit -n -m x",
        "true; git commit -n -m x",
        "echo a | git commit -n -F -",
        "git status || git commit -n -m x",
        "(git commit -n -m x)",
        "env A=1 git commit -n -m x",
        "A=1 git commit -n -m x",
        "/usr/bin/git commit -n -m x",
        "'C:/Program Files/Git/cmd/git.exe' commit -n -m x",
        "GIT.EXE commit -n -m x",
        "git -C sub commit -n -m x",
        "git -c user.name=x commit -n -m x",
        "git --no-pager commit -n -m x",
        "sh -c 'git commit -n -m x'",
        "bash -lc \"git commit -n -m x\"",
        "echo $(git commit -n -m x)",
        "echo `git commit -n -m x`",
        "if true; then git commit -n -m x; fi",
        "xargs git commit -n -m x",
        "eval \"git commit -n -m x\"",
        "cmd /c \"git commit -n -m x\"",
        "powershell -Command \"git commit -n -m x\"",
        "git commit \\\n  -n -m x",
        nested_shell(8),
    ):
        assert_refused_with(judge(sandbox, command, folder), "NO_VERIFY", "-n")


def test_the_windows_shell_tool_is_read_with_its_own_syntax(tmp_path: Path) -> None:
    sandbox, folder = project(tmp_path)
    encoded = base64.b64encode("git commit -n -m x".encode("utf-16-le")).decode("ascii")
    for command in (
        "& git commit -n -m x",
        "& 'C:\\Program Files\\Git\\cmd\\git.exe' commit -n -m x",
        "Set-Location sub; git commit -n -m x",
        "git commit `-n -m x",
        "git commit \"-n\" -m x",
        "if ($true) { git commit -n -m x }",
        "pwsh -c \"git commit -n -m x\"",
        f"powershell -EncodedCommand {encoded}",
        "git --% commit -n -m x",
    ):
        assert_refused_with(judge(sandbox, command, folder, "PowerShell"), "NO_VERIFY", "-n")


def test_quoted_text_heredocs_and_comments_are_not_commands(tmp_path: Path) -> None:
    sandbox, folder = project(tmp_path)
    for command in (
        "echo \"git commit --no-verify\"",
        "printf '%s\\n' 'git push --no-verify'",
        "git commit -F - <<'EOF'\ngit commit --no-verify\nEOF",
        "git commit -m \"$(cat <<'EOF'\nRefuse git commit --no-verify\nEOF\n)\"",
        "echo $(cat <<'EOF'\na) git commit --no-verify\nEOF\n)",
        "cat > notes.txt <<EOF\ngit push --no-verify\nEOF\nls",
        "cat <<-EOF\n\tgit push --no-verify\n\tEOF",
        "ls # git commit --no-verify",
    ):
        allowed(judge(sandbox, command, folder))
    for command in (
        "Write-Output 'git commit --no-verify'",
        "@'\ngit commit -n -m x\n'@ | Set-Content notes.txt",
        "Get-ChildItem # git commit -n",
        "<# git commit -n #> Get-ChildItem",
    ):
        allowed(judge(sandbox, command, folder, "PowerShell"))


def test_what_the_program_does_not_see_runs(tmp_path: Path) -> None:
    sandbox, folder = project(tmp_path)
    for command in (
        "git ci -n -m x",
        "sh ./commit.sh",
        "$GIT commit -n -m x",
        "git $(echo commit) -n -m x",
        "GIT_CONFIG_GLOBAL=/tmp/other.cfg git commit -m x",
    ):
        allowed(judge(sandbox, command, folder))


def test_every_finding_is_listed_in_order_with_one_fix_line_per_rule(tmp_path: Path) -> None:
    sandbox, folder = project(tmp_path)
    command = "GIT_CONFIG_COUNT=1 git -c core.hooksPath=x commit --no-verify -m x; git config --unset core.hooksPath"
    result = judge(sandbox, command, folder)
    assert refused(result) == [
        "git command refused (4)",
        "HOOKS_PATH_ENV GIT_CONFIG_COUNT",
        "HOOKS_PATH_OPTION core.hooksPath=x",
        "NO_VERIFY --no-verify",
        "HOOKS_PATH_CONFIG core.hooksPath",
        FIX_NO_VERIFY,
        FIX_HOOKS_PATH,
        INSIST,
    ], result.text()


def test_an_input_that_cannot_be_read_is_refused_as_a_fault(tmp_path: Path) -> None:
    sandbox, folder = project(tmp_path)
    argv = [sys.executable, "-I", "-X", "utf8", str(sandbox.guard)]
    for stdin in (b"not json", b"[]", b'{"tool_name": "Bash", "cwd": "."}', b"\xff\xfe"):
        result = run(argv, folder, sandbox.env, stdin)
        lines = refused(result)
        assert len(lines) == 4 and lines[0] == "git command refused (1)", result.text()
        assert lines[1].startswith("CHECK_FAULT INPUT_UNREADABLE "), result.text()
        assert lines[2] == FIX_FAULT, result.text()
    for command in (nested_shell(9), "(" * 65 + "git status" + ")" * 65):
        result = judge(sandbox, command, folder)
        lines = refused(result)
        assert len(lines) == 4 and lines[1].startswith("CHECK_FAULT INPUT_UNREADABLE "), result.text()
        assert lines[2] == FIX_FAULT, result.text()


def test_an_argument_is_a_usage_error_and_nothing_is_judged(tmp_path: Path) -> None:
    sandbox, folder = project(tmp_path)
    argv = [sys.executable, "-I", "-X", "utf8", str(sandbox.guard), "--help"]
    result = run(argv, folder, sandbox.env, hook_input("git commit --no-verify -m x", folder))
    assert result.code == 3, result.text()
    assert result.stdout == "", result.text()
    assert "git command refused" not in result.stderr, result.text()
