"""Ticket 83 revision09 acceptance: what the code reviews of closure revisions 06 and 08 asked to have written in
or decided, and the two changes of the runner they carried (reference sections 3, 5.2, 5.3, 5.5, 5.7 and 6).

The runner is called only as a command line. Where a test must act while one command runs, it starts the
runner through a small wrapper or a cell of its own, never by importing it.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest

from spec_bundle_support import (
    P9_TOOLS,
    RUNNER,
    Project,
    capture_lines,
    commit_all,
    confirmation,
    confirmation_path,
    entry,
    make_project,
    obj,
    python_cell,
    read_manifest,
    runner,
    same_path,
    sha256_bytes,
    write_confirmation,
    write_manifest,
)


def directory_link(target: Path, link: Path) -> None:
    """A link to a directory that this host can make without a privilege: a junction on Windows."""
    if sys.platform == "win32":
        import _winapi

        _winapi.CreateJunction(str(target), str(link))
    else:
        os.symlink(target, link, target_is_directory=True)


def remove_directory_link(link: Path) -> None:
    if sys.platform == "win32":
        os.rmdir(link)
    else:
        os.unlink(link)


def candidate_of(project: Project) -> str:
    assert runner("install", *project.common()).code == 0
    return commit_all(project.repo, "candidate")


# ----------------------------------------------------------------------------- written in


def test_the_record_is_looked_for_beside_the_directory_that_a_linked_bundle_path_names(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    link = elsewhere / "linked"
    directory_link(project.bundle, link)
    try:
        arguments = ["--bundle", str(link), "--worktree", str(project.repo), "--out", str(project.out)]
        digest = sha256_bytes((project.bundle / "manifest.json").read_bytes())
        found = runner("check", *arguments)
        assert found.code == 0, found.stdout + found.stderr
        assert capture_lines(project.out / "CHECK.txt")[3] == f"CONFIRMATION OK {digest}"
        record = confirmation_path(project.bundle)
        record.rename(elsewhere / f"linked{record.name[len(project.bundle.name):]}")
        missing = runner("check", *arguments)
        assert missing.code == 1, missing.stdout + missing.stderr
        line = capture_lines(project.out / "CHECK.txt")[3]
        assert line.startswith("CONFIRMATION MISSING ")
        assert same_path(line[len("CONFIRMATION MISSING ") :], record)
    finally:
        remove_directory_link(link)


def test_a_receipt_refused_by_a_usage_error_or_by_the_lint_leaves_an_older_receipt_in_place(tmp_path: Path) -> None:
    cells = [python_cell("P1", "tests", "print('p1')"), python_cell("F1", "final", "print('f1')", expect_exit=None)]
    project = make_project(tmp_path, cells=cells, extra_files={tool: b"# tool\n" for tool in P9_TOOLS})
    candidate = candidate_of(project)
    for group in ("tests", "final"):
        assert runner("run", *project.common(), *project.clones(), "--group", group).code == 0
    tools = [argument for tool in P9_TOOLS for argument in ("--tool", tool)]
    assert runner("receipt", *project.common(), "--candidate", candidate, *tools).code == 0
    built = (project.out / "RETURN.md").read_bytes()
    usage = runner("receipt", *project.common(), "--candidate", candidate)
    assert usage.code == 3, usage.stdout + usage.stderr
    assert (project.out / "RETURN.md").read_bytes() == built
    (project.bundle / "unlisted.txt").write_bytes(b"x\n")
    linted = runner("receipt", *project.common(), "--candidate", candidate, *tools)
    assert linted.code == 1, linted.stdout + linted.stderr
    assert (project.out / "RETURN.md").read_bytes() == built


def test_a_record_whose_source_has_a_segment_that_starts_with_a_dash_is_invalid(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    record = confirmation(sha256_bytes((project.bundle / "manifest.json").read_bytes()))
    obj(record["owner_answer"])["source"] = "doc/-requirement.md"
    write_confirmation(project.bundle, record)
    result = runner("check", *project.common())
    assert result.code == 1, result.stdout + result.stderr
    assert capture_lines(project.out / "CHECK.txt")[3].startswith("CONFIRMATION INVALID ")


# ----------------------------------------------------------------------------- install reads the manifest once

# Runs the runner as its own program, and changes manifest.json each time the runner's process opens it:
# the first open finds the bytes of the file `first`, the second those of the file `second`.
SWAP_ON_OPEN = r"""
import os, runpy, sys
manifest, first, second, runner = sys.argv[1:5]
swaps = [open(first, 'rb').read(), open(second, 'rb').read()]
busy = []
def hook(event, args):
    if event != 'open' or busy or not swaps or not args or not isinstance(args[0], (str, bytes, os.PathLike)):
        return
    if os.path.realpath(os.fsdecode(args[0])) != os.path.realpath(manifest):
        return
    busy.append(1)
    try:
        with open(manifest, 'wb') as handle:
            handle.write(swaps.pop(0))
    finally:
        busy.pop()
sys.addaudithook(hook)
sys.argv = [runner, *sys.argv[5:]]
runpy.run_path(runner, run_name='__main__')
"""


@pytest.mark.parametrize("confirmed_first", [False, True], ids=["changed-first", "confirmed-first"])
def test_install_takes_the_entries_and_the_digest_from_one_read_of_the_manifest(
    tmp_path: Path, confirmed_first: bool
) -> None:
    project = make_project(tmp_path)
    confirmed = (project.bundle / "manifest.json").read_bytes()
    other = read_manifest(project.bundle)
    entry(other, "data", 0)["install_to"] = "docs/other.md"
    changed = write_manifest(project.bundle, other)
    (project.bundle / "manifest.json").write_bytes(confirmed)
    (tmp_path / "changed.json").write_bytes(changed)
    (tmp_path / "confirmed.json").write_bytes(confirmed)
    first, second = ("confirmed.json", "changed.json") if confirmed_first else ("changed.json", "confirmed.json")
    completed = subprocess.run(
        [
            sys.executable,
            "-I",
            "-X",
            "utf8",
            "-c",
            SWAP_ON_OPEN,
            str(project.bundle / "manifest.json"),
            str(tmp_path / first),
            str(tmp_path / second),
            str(RUNNER),
            "install",
            *project.common(),
        ],
        capture_output=True,
        check=False,
    )
    shown = (completed.stdout + completed.stderr).decode("utf-8", errors="backslashreplace")
    lines = capture_lines(project.out / "INSTALL.txt")
    assert not (project.repo / "docs" / "other.md").exists()
    if confirmed_first:
        assert completed.returncode == 0, shown
        assert f"CONFIRMATION OK {sha256_bytes(confirmed)}" in lines
        assert (project.repo / "tests" / "test_feature.py").is_file()
    else:
        assert completed.returncode == 1, shown
        assert f"CONFIRMATION MISMATCH {sha256_bytes(confirmed)} manifest={sha256_bytes(changed)}" in lines
        assert not (project.repo / "docs").exists()
        assert not (project.repo / "tests" / "test_feature.py").exists()


# ----------------------------------------------------------------------------- the host lock is renewed while a cell runs

# A cell held under the host lock: twice, it makes the lock look three hours old, waits, and reads whether the
# lock was renewed; then it starts a second run that asks for the same lock and does not wait.
HELD = (
    "import os, subprocess, sys, time\n"
    "owner, runner, bundle, worktree, out, scratch, root = sys.argv[1:8]\n"
    "for _ in range(2):\n"
    "    past = time.time() - 3 * 3600\n"
    "    os.utime(owner, (past, past))\n"
    "    time.sleep(4)\n"
    "    print('renewed' if time.time() - os.stat(owner).st_mtime < 60 else 'not renewed')\n"
    "second = subprocess.run([sys.executable, '-I', '-X', 'utf8', runner, 'run', '--bundle', bundle,"
    " '--worktree', worktree, '--out', out, '--scratch', scratch, '--run-id', 't83b', '--group', 'second',"
    " '--lock-root', root, '--lock-wait', '0'], capture_output=True, stdin=subprocess.DEVNULL)\n"
    "print('second run ' + str(second.returncode))\n"
    "print(second.stdout.decode('utf-8').strip())\n"
)


def test_the_host_lock_is_renewed_while_a_cell_runs(tmp_path: Path) -> None:
    root = tmp_path / "locks"
    held = python_cell(
        "H1",
        "held",
        HELD,
        str(root / "jas-fullsuite.lock" / "owner.txt"),
        str(RUNNER),
        str(tmp_path / "bundle"),
        str(tmp_path / "repo"),
        str(tmp_path / "out-second"),
        str(tmp_path / "scratch-second"),
        str(root),
        host_lock=True,
    )
    second = python_cell("S1", "second", "print('s1')", host_lock=True)
    project = make_project(tmp_path, cells=[held, second])
    result = runner("run", *project.common(), *project.clones(), "--group", "held", "--lock-root", str(root), "--lock-renew", "1")
    assert result.code == 0, result.stdout + result.stderr
    assert capture_lines(project.out / "H1.txt") == [
        "renewed",
        "renewed",
        "second run 2",
        "S1 lock=timeout capture=-",
        "exit=0",
    ]
    assert not (root / "jas-fullsuite.lock").exists()
    assert list(project.scratch.iterdir()) == []
