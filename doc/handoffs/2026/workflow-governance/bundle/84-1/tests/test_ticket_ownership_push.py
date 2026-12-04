"""Acceptance tests of the pre-push command and the repository's pre-push hook (ticket 84; reference ticket-ownership.md sections 6.5 and 7)."""

from __future__ import annotations

import os
import shutil
import stat
import subprocess
import sys
from pathlib import Path
from typing import Final

import pytest

from ticket_ownership_support import (
    ALPHA,
    BETA,
    DELTA,
    REPO_ROOT,
    TOOL,
    Result,
    add_and_map,
    base_repo,
    boundary,
    commit_all,
    delta_text,
    git,
    git_env,
    leaf,
    ownership,
    write,
)

HOOK: Final[str] = ".githooks/pre-push"
ZERO: Final[str] = "0" * 40
EPSILON: Final[str] = "modules/tickets/feat/05-epsilon.md"
REASON_ALPHA: Final[str] = f"candidate = {ALPHA} | it owns the parser, not the delta report"
REASON_BETA: Final[str] = f"candidate = {BETA} | it owns the documents tree, not this guide"
NO_PYTHON: Final[str] = "pre-push: no Python 3.11 or later (tried python3, python, py -3); the push is refused"


def pre_push(repo: Path, text: str, *args: str) -> Result:
    """Run `pre-push` with git's lines on standard input; fails, for the right reason, while the script does not exist."""
    assert TOOL.is_file(), f"the script does not exist: {TOOL}"
    options = args if args else ("--repo", str(repo))
    completed = subprocess.run(
        [sys.executable, "-I", "-X", "utf8", str(TOOL), "pre-push", *options],
        input=text.encode("utf-8"),
        capture_output=True,
        env=git_env(),
        check=False,
    )
    return Result(
        completed.returncode,
        completed.stdout.decode("utf-8", errors="backslashreplace").replace("\r\n", "\n"),
        completed.stderr.decode("utf-8", errors="backslashreplace").replace("\r\n", "\n"),
    )


def clean_change(repo: Path) -> str:
    """A new leaf whose lookup names both candidates: green at the gate."""
    return add_and_map(repo, DELTA, delta_text(REASON_ALPHA, REASON_BETA), "add delta")


def leaf_without_lookup(repo: Path, relative: str = DELTA) -> str:
    """A new leaf with no ownership-lookup block: exactly one red, LOOKUP_MISSING."""
    text = leaf("new ticket", boundary(f"modify = lib/{Path(relative).stem}.py"), ownership(Path(relative).stem))
    return add_and_map(repo, relative, text, "no lookup")


def lookup_missing(relative: str = DELTA) -> str:
    return f"LOOKUP_MISSING {relative}: no johnny-ownership-lookup block"


# --- (a) the pre-push command ------------------------------------------------------------------


def test_a_moved_branch_with_a_clean_change_passes(tmp_path: Path) -> None:
    repo, base = base_repo(tmp_path / "r")
    candidate = clean_change(repo)
    result = pre_push(repo, f"refs/heads/main {candidate} refs/heads/main {base}\n")
    assert result.code == 0, result.stdout + result.stderr
    assert result.lines == [f"REF refs/heads/main {base} {candidate}", "OWNERSHIP PASS", "PUSH PASS 1"]


def test_a_moved_branch_with_a_leaf_without_its_lookup_block_is_refused(tmp_path: Path) -> None:
    repo, base = base_repo(tmp_path / "r")
    candidate = leaf_without_lookup(repo)
    result = pre_push(repo, f"refs/heads/main {candidate} refs/heads/main {base}\n")
    assert result.code == 1, result.stdout + result.stderr
    assert result.lines == [
        f"REF refs/heads/main {base} {candidate}",
        lookup_missing(),
        "OWNERSHIP FAIL (1)",
        "PUSH FAIL (1)",
    ]


def test_a_moved_branch_is_judged_over_every_commit_since_the_remote_commit(tmp_path: Path) -> None:
    repo, base = base_repo(tmp_path / "r")
    leaf_without_lookup(repo)
    write(repo, "src/alpha.py", "print('alpha two')\n")
    candidate = commit_all(repo, "code only")
    result = pre_push(repo, f"refs/heads/main {candidate} refs/heads/main {base}\n")
    assert result.code == 1, result.stdout + result.stderr
    assert result.lines == [
        f"REF refs/heads/main {base} {candidate}",
        lookup_missing(),
        "OWNERSHIP FAIL (1)",
        "PUSH FAIL (1)",
    ]


def test_a_new_branch_is_judged_from_the_first_parent_of_its_commit(tmp_path: Path) -> None:
    repo, _ = base_repo(tmp_path / "r")
    parent = leaf_without_lookup(repo)
    write(repo, "src/alpha.py", "print('alpha two')\n")
    candidate = commit_all(repo, "code only")
    result = pre_push(repo, f"refs/heads/topic {candidate} refs/heads/topic {ZERO}\n")
    assert result.code == 0, result.stdout + result.stderr
    assert result.lines == [f"REF refs/heads/topic {parent} {candidate}", "OWNERSHIP PASS", "PUSH PASS 1"]


def test_a_new_branch_that_brings_a_leaf_without_its_lookup_block_is_refused(tmp_path: Path) -> None:
    repo, base = base_repo(tmp_path / "r")
    candidate = leaf_without_lookup(repo)
    result = pre_push(repo, f"refs/heads/topic {candidate} refs/heads/topic {ZERO}\n")
    assert result.code == 1, result.stdout + result.stderr
    assert result.lines == [
        f"REF refs/heads/topic {base} {candidate}",
        lookup_missing(),
        "OWNERSHIP FAIL (1)",
        "PUSH FAIL (1)",
    ]


def test_a_deletion_is_not_judged(tmp_path: Path) -> None:
    repo, base = base_repo(tmp_path / "r")
    result = pre_push(repo, f"(delete) {ZERO} refs/heads/old {base}\n")
    assert result.code == 0, result.stdout + result.stderr
    assert result.lines == ["SKIP refs/heads/old: deletion", "PUSH PASS 0"]


@pytest.mark.parametrize(
    "remote_ref",
    [
        pytest.param("refs/tags/v1", id="tag"),
        pytest.param("refs/heads-old/main", id="prefix-without-slash"),
    ],
)
def test_a_ref_outside_refs_heads_is_not_judged(tmp_path: Path, remote_ref: str) -> None:
    repo, _ = base_repo(tmp_path / "r")
    candidate = leaf_without_lookup(repo)
    result = pre_push(repo, f"{remote_ref} {candidate} {remote_ref} {ZERO}\n")
    assert result.code == 0, result.stdout + result.stderr
    assert result.lines == [f"SKIP {remote_ref}: not a branch", "PUSH PASS 0"]


def test_several_lines_are_judged_in_order(tmp_path: Path) -> None:
    repo, base = base_repo(tmp_path / "r")
    good = clean_change(repo)
    bad = leaf_without_lookup(repo, EPSILON)
    text = (
        f"refs/heads/a {good} refs/heads/a {base}\n"
        f"refs/heads/b {bad} refs/heads/b {good}\n"
        f"refs/tags/t {bad} refs/tags/t {ZERO}\n"
    )
    result = pre_push(repo, text)
    assert result.code == 1, result.stdout + result.stderr
    assert result.lines == [
        f"REF refs/heads/a {base} {good}",
        "OWNERSHIP PASS",
        f"REF refs/heads/b {good} {bad}",
        lookup_missing(EPSILON),
        "OWNERSHIP FAIL (1)",
        "SKIP refs/tags/t: not a branch",
        "PUSH FAIL (1)",
    ]


def test_empty_input_passes(tmp_path: Path) -> None:
    repo, _ = base_repo(tmp_path / "r")
    result = pre_push(repo, "")
    assert result.code == 0, result.stdout + result.stderr
    assert result.lines == ["PUSH PASS 0"]


@pytest.mark.parametrize(
    "template",
    [
        pytest.param("refs/heads/main {local} refs/heads/main\n", id="three-fields"),
        pytest.param("refs/heads/main {local} refs/heads/main {remote} extra\n", id="five-fields"),
        pytest.param("refs/heads/main  {local} refs/heads/main {remote}\n", id="two-spaces"),
        pytest.param("refs/heads/main {short} refs/heads/main {remote}\n", id="short-oid"),
        pytest.param("refs/heads/main {upper} refs/heads/main {remote}\n", id="upper-case-oid"),
        pytest.param("refs/heads/main {local} refs/heads/main {zero64}\n", id="oids-of-two-lengths"),
        pytest.param("\n", id="empty-line"),
    ],
)
def test_a_malformed_line_is_a_fault_and_nothing_is_printed(tmp_path: Path, template: str) -> None:
    repo, base = base_repo(tmp_path / "r")
    candidate = clean_change(repo)
    bad_line = template.format(
        local=candidate, remote=base, short=candidate[:12], upper=candidate.upper(), zero64="0" * 64
    )
    result = pre_push(repo, f"refs/heads/main {candidate} refs/heads/main {base}\n" + bad_line)
    assert result.code == 2, result.stdout + result.stderr
    assert result.stdout == ""
    assert result.stderr.strip() != ""


def test_a_remote_commit_unknown_here_is_a_fault_and_nothing_is_printed(tmp_path: Path) -> None:
    repo, base = base_repo(tmp_path / "r")
    candidate = clean_change(repo)
    unknown = "1" * 40
    text = f"refs/heads/main {candidate} refs/heads/main {base}\nrefs/heads/b {candidate} refs/heads/b {unknown}\n"
    result = pre_push(repo, text)
    assert result.code == 2, result.stdout + result.stderr
    assert result.stdout == ""
    assert result.stderr.strip() != ""


def test_a_new_branch_whose_commit_has_no_parent_and_no_ticket_tree_is_not_judged(tmp_path: Path) -> None:
    """A publication-like commit: no parent, and modules/ holds no tickets folder."""
    repo, _ = base_repo(tmp_path / "r")
    blob = git(repo, "hash-object", "-w", "--stdin", stdin=b"payload\n")
    modules = git(repo, "mktree", stdin=f"100644 blob {blob}\tREADME.md\n".encode("utf-8"))
    tree = git(repo, "mktree", stdin=f"100644 blob {blob}\tREADME.md\n040000 tree {modules}\tmodules\n".encode("utf-8"))
    orphan = git(repo, "commit-tree", tree, "-m", "publication")
    result = pre_push(repo, f"refs/heads/publication {orphan} refs/heads/publication {ZERO}\n")
    assert result.code == 0, result.stdout + result.stderr
    assert result.lines == ["SKIP refs/heads/publication: no ticket tree", "PUSH PASS 0"]


def test_a_new_branch_whose_commit_has_no_parent_and_holds_a_ticket_tree_is_a_fault(tmp_path: Path) -> None:
    repo, base = base_repo(tmp_path / "r")
    result = pre_push(repo, f"refs/heads/root {base} refs/heads/root {ZERO}\n")
    assert result.code == 2, result.stdout + result.stderr
    assert result.stdout == ""
    assert result.stderr.strip() != ""


@pytest.mark.parametrize(
    "arguments",
    [
        pytest.param((), id="no-repo"),
        pytest.param(("--repo",), id="repo-without-value"),
        pytest.param(("--repo", "{repo}", "--repo", "{repo}"), id="repo-twice"),
        pytest.param(("--repo", "{repo}", "extra"), id="extra-argument"),
        pytest.param(("--repo", "{repo}", "--base", "HEAD"), id="option-of-another-command"),
        pytest.param(("--repo", "{repo}/missing"), id="repo-not-a-directory"),
    ],
)
def test_pre_push_usage_errors_exit_3_with_nothing_on_standard_output(
    tmp_path: Path, arguments: tuple[str, ...]
) -> None:
    repo = tmp_path / "r"
    repo.mkdir()
    git(repo, "init", "-q")
    filled = tuple(argument.replace("{repo}", str(repo)) for argument in arguments)
    assert TOOL.is_file(), f"the script does not exist: {TOOL}"
    completed = subprocess.run(
        [sys.executable, "-I", "-X", "utf8", str(TOOL), "pre-push", *filled],
        input=b"",
        capture_output=True,
        env=git_env(),
        check=False,
    )
    assert completed.returncode == 3, completed.stdout + completed.stderr
    assert completed.stdout == b""


# --- (b) the hook, end to end ------------------------------------------------------------------


def git_program() -> str:
    found = shutil.which("git")
    assert found is not None, "git is not on PATH"
    return found


def make_executable(path: Path) -> None:
    path.chmod(path.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)


def hook_repo(root: Path) -> tuple[Path, Path, str]:
    """A repository with copies of this repository's hook and script folder, and a bare remote holding its tip."""
    hook = REPO_ROOT / HOOK
    assert hook.is_file(), f"the hook does not exist: {hook}"
    repo, _ = base_repo(root / "work")
    target = repo / HOOK
    target.parent.mkdir(parents=True)
    shutil.copyfile(hook, target)
    make_executable(target)
    scripts = repo / TOOL.parent.relative_to(REPO_ROOT)
    scripts.mkdir(parents=True)
    for source in sorted(TOOL.parent.glob("*.py")):
        shutil.copyfile(source, scripts / source.name)
    tip = commit_all(repo, "hook and scripts")
    remote = root / "remote.git"
    git(root, "init", "-q", "--bare", str(remote))
    git(repo, "push", "-q", str(remote), "HEAD:refs/heads/main")
    return repo, remote, tip


def host_path() -> list[Path]:
    return [Path(entry) for entry in os.environ.get("PATH", "").split(os.pathsep) if entry]


def python_first() -> list[Path]:
    """The folder of the running Python first, so that the hook finds a Python on any host."""
    return [Path(sys.executable).parent, *host_path()]


def stubs_first(stubs: Path) -> list[Path]:
    """The stubs, then every folder of the host's PATH that holds none of the names the hook tries.

    The folders git and its shell need stay, so that only the Python the hook finds is under the test's control.
    """
    names = ("python3", "python", "py")
    kept = [
        entry
        for entry in host_path()
        if not any((entry / name).exists() or shutil.which(name, path=str(entry)) for name in names)
    ]
    return [stubs, *kept]


def hook_push(repo: Path, remote: Path, path: list[Path]) -> Result:
    env = git_env()
    env["PATH"] = os.pathsep.join(str(entry) for entry in path)
    completed = subprocess.run(
        [git_program(), "-c", "core.hooksPath=.githooks", "push", str(remote), "HEAD:refs/heads/main"],
        cwd=repo,
        env=env,
        stdin=subprocess.DEVNULL,
        capture_output=True,
        check=False,
    )
    return Result(
        completed.returncode,
        completed.stdout.decode("utf-8", errors="backslashreplace").replace("\r\n", "\n"),
        completed.stderr.decode("utf-8", errors="backslashreplace").replace("\r\n", "\n"),
    )


def push_lines(result: Result) -> list[str]:
    """What the hook printed: git passes it on standard output or standard error, by version."""
    return (result.stdout + result.stderr).splitlines()


def remote_main(remote: Path) -> str:
    return git(remote, "rev-parse", "refs/heads/main")


def stub(folder: Path, name: str, body: str) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / name
    path.write_bytes(("#!/bin/sh\n" + body + "\n").encode("utf-8"))
    make_executable(path)


def test_the_hook_refuses_a_push_that_brings_a_leaf_without_its_lookup_block(tmp_path: Path) -> None:
    repo, remote, tip = hook_repo(tmp_path)
    leaf_without_lookup(repo)
    result = hook_push(repo, remote, python_first())
    assert result.code != 0, result.stdout + result.stderr
    assert lookup_missing() in push_lines(result), result.stdout + result.stderr
    assert "PUSH FAIL (1)" in push_lines(result), result.stdout + result.stderr
    assert remote_main(remote) == tip


def test_the_hook_lets_a_clean_change_through(tmp_path: Path) -> None:
    repo, remote, _ = hook_repo(tmp_path)
    candidate = clean_change(repo)
    result = hook_push(repo, remote, python_first())
    assert result.code == 0, result.stdout + result.stderr
    assert "PUSH PASS 1" in push_lines(result), result.stdout + result.stderr
    assert remote_main(remote) == candidate


def test_a_hook_that_finds_no_python_refuses_the_push(tmp_path: Path) -> None:
    repo, remote, tip = hook_repo(tmp_path)
    clean_change(repo)
    stubs = tmp_path / "stubs"
    for name in ("python3", "python", "py"):
        stub(stubs, name, "exit 9009")
    result = hook_push(repo, remote, stubs_first(stubs))
    assert result.code != 0, result.stdout + result.stderr
    assert NO_PYTHON in push_lines(result), result.stdout + result.stderr
    assert remote_main(remote) == tip


@pytest.mark.parametrize("working", ["python", "py"])
def test_the_hook_passes_over_a_python_that_fails_and_takes_the_next(tmp_path: Path, working: str) -> None:
    repo, remote, tip = hook_repo(tmp_path)
    leaf_without_lookup(repo)
    stubs = tmp_path / "stubs"
    real = Path(sys.executable).as_posix()
    stub(stubs, "python3", "exit 9009")
    if working == "python":
        stub(stubs, "python", f"exec '{real}' \"$@\"")
    else:
        stub(stubs, "python", "exit 9009")
        stub(stubs, "py", f"[ \"$1\" = -3 ] || exit 9\nshift\nexec '{real}' \"$@\"")
    result = hook_push(repo, remote, stubs_first(stubs))
    assert result.code != 0, result.stdout + result.stderr
    assert lookup_missing() in push_lines(result), result.stdout + result.stderr
    assert remote_main(remote) == tip


# --- (c) the hook in this repository -----------------------------------------------------------


def test_the_hook_is_in_the_index_as_an_executable_file_without_cr() -> None:
    listed = git(REPO_ROOT, "ls-files", "-s", "--", HOOK).split()
    assert listed, f"the hook is not in the index: {HOOK}"
    mode, oid = listed[0], listed[1]
    assert mode == "100755", f"{HOOK} has mode {mode}"
    blob = subprocess.run(
        ["git", "cat-file", "blob", oid], cwd=REPO_ROOT, env=git_env(), capture_output=True, check=True
    ).stdout
    assert blob.startswith(b"#!/bin/sh\n")
    assert b"\r" not in blob


def test_the_hook_is_checked_out_with_lf_line_ends() -> None:
    reported = git(REPO_ROOT, "check-attr", "--cached", "eol", "text", "--", HOOK).split("\n")
    assert sorted(line.strip() for line in reported) == sorted([f"{HOOK}: eol: lf", f"{HOOK}: text: set"])
