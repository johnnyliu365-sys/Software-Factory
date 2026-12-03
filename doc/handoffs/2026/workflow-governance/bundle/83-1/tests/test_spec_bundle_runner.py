"""Ticket 83 acceptance: spec_bundle_runner.py, each step green and red, on repositories built here.

The runner is called only as a command line. Every repository, bundle, lock and scratch directory
lives under the test's own temporary directory.
"""

from __future__ import annotations

import os
import time
from pathlib import Path

import pytest

from spec_bundle_support import (
    CONFIG_BASE,
    CONFIG_EDITED,
    EVIDENCE_GATE,
    FEATURE_TEST,
    NOTICE,
    P9_TOOLS,
    RECEIPT_CHECK,
    RUN_ID,
    Project,
    Result,
    Step,
    cell,
    commit_all,
    git,
    make_project,
    python_cell,
    run_script,
    runner,
    same_path,
    steps,
)

OWNER_LINE = (
    "import pathlib, sys; "
    "print(pathlib.Path(sys.argv[1]).read_text(encoding='utf-8').splitlines()[0])"
)
HEAD_LINE = (
    "import subprocess; "
    "print(subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip())"
)
STALE_SECONDS = 2700


def capture_lines(path: Path) -> list[str]:
    return path.read_bytes().decode("utf-8").split("\n")[:-1]


def only_step(result: Result, step_id: str, code: int, capture: Path) -> Step:
    found = steps(result)
    assert [step.id for step in found] == [step_id], result.stdout + result.stderr
    assert found[0].exit == code
    assert found[0].expected is None
    assert same_path(found[0].capture, capture)
    return found[0]


def run_group(project: Project, group: str, *extra: str) -> Result:
    return runner("run", *project.common(), *project.clones(), "--group", group, *extra)


def install(project: Project) -> None:
    result = runner("install", *project.common())
    assert result.code == 0, result.stdout + result.stderr


# ----------------------------------------------------------------------------- check


def test_check_passes_at_the_base(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    result = runner("check", *project.common())
    assert result.code == 0, result.stdout + result.stderr
    only_step(result, "CHECK", 0, project.out / "CHECK.txt")
    lines = capture_lines(project.out / "CHECK.txt")
    assert f"HEAD OK {project.base}" in lines
    assert "BRANCH OK work" in lines
    assert "STATUS CLEAN" in lines
    assert lines[-1] == "exit=0"


def test_check_refuses_a_dirty_worktree_and_a_moved_head(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    (project.repo / "stray.txt").write_bytes(b"untracked\n")
    dirty = runner("check", *project.common())
    assert dirty.code == 1
    only_step(dirty, "CHECK", 1, project.out / "CHECK.txt")
    lines = capture_lines(project.out / "CHECK.txt")
    assert "STATUS DIRTY 1" in lines
    assert lines[-1] == "exit=1"

    commit_all(project.repo, "moved")
    moved = runner("check", *project.common())
    assert moved.code == 1
    lines = capture_lines(project.out / "CHECK.txt")
    assert any(line.startswith("HEAD MISMATCH ") and line.endswith(f"base={project.base}") for line in lines)
    assert "STATUS CLEAN" in lines


def test_check_refuses_another_branch(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    git(project.repo, "checkout", "-q", "-b", "other")
    result = runner("check", *project.common())
    assert result.code == 1
    assert "BRANCH MISMATCH other expected=work" in capture_lines(project.out / "CHECK.txt")


def test_every_group_runs_the_lint_first(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    (project.bundle / "data" / "notice.md").write_bytes(b"changed after the digest\n")
    for group, extra in (("check", []), ("install", []), ("verify", ["--candidate", project.base])):
        result = runner(group, *project.common(), *extra)
        assert result.code == 1, (group, result.stdout, result.stderr)
        only_step(result, "LINT", 1, project.out / "LINT.txt")
    assert not (project.repo / "docs" / "notice.md").exists()


# ----------------------------------------------------------------------------- install


def test_install_writes_the_bundle_byte_for_byte_and_commits_nothing(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    result = runner("install", *project.common())
    assert result.code == 0, result.stdout + result.stderr
    only_step(result, "INSTALL", 0, project.out / "INSTALL.txt")
    assert (project.repo / "tests" / "test_feature.py").read_bytes() == FEATURE_TEST
    assert (project.repo / "docs" / "notice.md").read_bytes() == NOTICE
    assert (project.repo / "config.txt").read_bytes() == CONFIG_EDITED
    lines = capture_lines(project.out / "INSTALL.txt")
    for expected in ("TEST tests/test_feature.py", "DATA docs/notice.md", "EDIT OK config.txt", "exit=0"):
        assert expected in lines
    assert git(project.repo, "rev-parse", "HEAD") == project.base


def test_install_writes_nothing_when_an_old_text_is_not_found_exactly_once(tmp_path: Path) -> None:
    project = make_project(tmp_path, old=b"\n")
    result = runner("install", *project.common())
    assert result.code == 1
    only_step(result, "INSTALL", 1, project.out / "INSTALL.txt")
    assert "EDIT OLD_COUNT=3 config.txt" in capture_lines(project.out / "INSTALL.txt")
    assert not (project.repo / "tests" / "test_feature.py").exists()
    assert not (project.repo / "docs" / "notice.md").exists()
    assert (project.repo / "config.txt").read_bytes() == CONFIG_BASE


def test_install_writes_nothing_away_from_the_base(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    commit_all(project.repo, "moved")
    result = runner("install", *project.common())
    assert result.code == 1
    only_step(result, "INSTALL", 1, project.out / "INSTALL.txt")
    assert not (project.repo / "tests" / "test_feature.py").exists()


# ----------------------------------------------------------------------------- run


def test_run_executes_one_group_in_order_with_lf_captures(tmp_path: Path) -> None:
    cells = [
        python_cell("C1", "tests", "import sys; sys.stdout.buffer.write(b'one\\r\\ntwo\\rthree')"),
        python_cell("C2", "tests", "import sys; print(sys.argv[1])", "{base}"),
        python_cell("C3", "other", "print('not in this group')"),
    ]
    project = make_project(tmp_path, cells=cells)
    result = run_group(project, "tests")
    assert result.code == 0, result.stdout + result.stderr
    found = steps(result)
    assert [(step.id, step.exit, step.expected) for step in found] == [("C1", 0, None), ("C2", 0, None)]
    assert same_path(found[0].capture, project.out / "C1.txt")
    assert (project.out / "C1.txt").read_bytes() == b"one\ntwo\nthree\nexit=0\n"
    assert (project.out / "C2.txt").read_bytes() == f"{project.base}\nexit=0\n".encode("ascii")
    assert not (project.out / "C3.txt").exists()


def test_a_missed_exit_is_red_and_the_later_cells_still_run(tmp_path: Path) -> None:
    cells = [
        python_cell("C1", "tests", "import sys; sys.exit(3)"),
        cell("C2", "tests", ["no-such-program-for-ticket-83"], expect_exit=127),
        python_cell("C3", "tests", "print('after')", expect_exit=None),
    ]
    project = make_project(tmp_path, cells=cells)
    result = run_group(project, "tests")
    assert result.code == 1, result.stdout + result.stderr
    found = steps(result)
    assert [(step.id, step.exit, step.expected) for step in found] == [("C1", 3, 0), ("C2", 127, None), ("C3", 0, None)]
    assert (project.out / "C1.txt").read_bytes() == b"exit=3\n"
    not_started = capture_lines(project.out / "C2.txt")
    assert not_started[0].startswith("NOT_STARTED ")
    assert not_started[-1] == "exit=127"
    assert (project.out / "C3.txt").read_bytes() == b"after\nexit=0\n"


def test_a_capture_merges_both_streams_and_escapes_what_would_break_a_receipt(tmp_path: Path) -> None:
    cells = [
        python_cell("S1", "tests", "import sys; sys.stderr.write('warn\\n')"),
        python_cell("S2", "tests", "import sys; sys.stdout.buffer.write(b'a\\xffb\\n')"),
        python_cell("S3", "tests", "print('````'); print('exit=7')"),
    ]
    project = make_project(tmp_path, cells=cells)
    result = run_group(project, "tests")
    assert result.code == 0, result.stdout + result.stderr
    assert (project.out / "S1.txt").read_bytes() == b"warn\nexit=0\n"
    assert (project.out / "S2.txt").read_bytes() == b"a\\xffb\nexit=0\n"
    assert (project.out / "S3.txt").read_bytes() == b"\\````\n\\exit=7\nexit=0\n"


def test_a_base_clone_cell_runs_at_the_base_and_leaves_no_clone(tmp_path: Path) -> None:
    cells = [
        python_cell("B1", "base", HEAD_LINE, cwd="base_clone"),
        python_cell("W1", "base", HEAD_LINE),
        python_cell("H1", "base", "import sys; print(sys.argv[1])", "{head}"),
    ]
    project = make_project(tmp_path, cells=cells)
    (project.repo / "later.txt").write_bytes(b"later\n")
    head = commit_all(project.repo, "later")
    result = run_group(project, "base")
    assert result.code == 0, result.stdout + result.stderr
    assert (project.out / "B1.txt").read_bytes() == f"{project.base}\nexit=0\n".encode("ascii")
    assert (project.out / "W1.txt").read_bytes() == f"{head}\nexit=0\n".encode("ascii")
    assert (project.out / "H1.txt").read_bytes() == f"{head}\nexit=0\n".encode("ascii")
    assert list(project.scratch.iterdir()) == []


def test_a_scratch_entry_of_the_run_id_is_a_tool_fault(tmp_path: Path) -> None:
    project = make_project(tmp_path, cells=[python_cell("B1", "base", "print('ran')", cwd="base_clone")])
    assert run_group(project, "base").code == 0
    (project.out / "B1.txt").unlink()
    (project.scratch / f"{RUN_ID}-base").mkdir()
    result = run_group(project, "base")
    assert result.code == 2, result.stdout + result.stderr
    assert not (project.out / "B1.txt").exists()


def test_a_group_that_names_no_cell_is_a_usage_error(tmp_path: Path) -> None:
    project = make_project(tmp_path, cells=[python_cell("C1", "tests", "print(1)")])
    assert run_group(project, "nothing").code == 3


def test_a_host_lock_cell_without_a_lock_root_is_a_usage_error(tmp_path: Path) -> None:
    project = make_project(tmp_path, cells=[python_cell("F0", "full", "print('ran')", host_lock=True)])
    result = run_group(project, "full")
    assert result.code == 3, result.stdout + result.stderr
    assert not (project.out / "F0.txt").exists()


def test_a_host_lock_cell_holds_the_lock_under_its_run_id_and_releases_it(tmp_path: Path) -> None:
    locks = tmp_path / "locks"
    locks.mkdir()
    owner = locks / "jas-fullsuite.lock" / "owner.txt"
    project = make_project(tmp_path, cells=[python_cell("F0", "full", OWNER_LINE, str(owner), host_lock=True)])
    result = run_group(project, "full", "--lock-root", str(locks))
    assert result.code == 0, result.stdout + result.stderr
    assert (project.out / "F0.txt").read_bytes() == f"{RUN_ID}\nexit=0\n".encode("ascii")
    assert list(locks.iterdir()) == []


def test_a_lock_whose_owner_file_names_another_run_is_not_released(tmp_path: Path) -> None:
    locks = tmp_path / "locks"
    locks.mkdir()
    owner = locks / "jas-fullsuite.lock" / "owner.txt"
    takeover = "import pathlib, sys; pathlib.Path(sys.argv[1]).write_text('someone-else')"
    project = make_project(tmp_path, cells=[python_cell("F0", "full", takeover, str(owner), host_lock=True)])
    result = run_group(project, "full", "--lock-root", str(locks))
    assert result.code == 0, result.stdout + result.stderr
    assert owner.read_bytes() == b"someone-else"


def test_a_fresh_lock_of_another_run_times_out_and_no_cell_runs(tmp_path: Path) -> None:
    locks = tmp_path / "locks"
    held = locks / "jas-fullsuite.lock"
    held.mkdir(parents=True)
    (held / "owner.txt").write_bytes(b"other-run\n")
    cells = [
        python_cell("F0", "full", "print('ran')", host_lock=True),
        python_cell("F9", "full", "print('later')"),
    ]
    project = make_project(tmp_path, cells=cells)
    result = run_group(project, "full", "--lock-root", str(locks), "--lock-wait", "1")
    assert result.code == 2, result.stdout + result.stderr
    assert "F0 lock=timeout capture=-" in result.lines
    assert not (project.out / "F0.txt").exists()
    assert not (project.out / "F9.txt").exists()
    assert (held / "owner.txt").read_bytes() == b"other-run\n"


def test_a_stale_lock_is_broken_and_the_cell_runs(tmp_path: Path) -> None:
    locks = tmp_path / "locks"
    held = locks / "jas-fullsuite.lock"
    held.mkdir(parents=True)
    owner = held / "owner.txt"
    owner.write_bytes(b"ended-run\n")
    old = time.time() - STALE_SECONDS - 60
    os.utime(owner, (old, old))
    project = make_project(tmp_path, cells=[python_cell("F0", "full", "print('ran')", host_lock=True)])
    result = run_group(project, "full", "--lock-root", str(locks), "--lock-wait", "1")
    assert result.code == 0, result.stdout + result.stderr
    assert (project.out / "F0.txt").read_bytes() == b"ran\nexit=0\n"
    assert list(locks.iterdir()) == []


# ----------------------------------------------------------------------------- verify


def test_verify_accepts_a_candidate_that_is_the_bundle(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    install(project)
    candidate = commit_all(project.repo, "candidate")
    result = runner("verify", *project.common(), "--candidate", candidate)
    assert result.code == 0, result.stdout + result.stderr
    only_step(result, "VERIFY", 0, project.out / "VERIFY.txt")
    lines = capture_lines(project.out / "VERIFY.txt")
    for expected in (
        "BOUNDARY OK A docs/notice.md",
        "BOUNDARY OK M config.txt",
        "BOUNDARY OK A tests/test_feature.py",
        "INSTALLED OK tests/test_feature.py",
        "INSTALLED OK docs/notice.md",
        "EDIT OK config.txt",
    ):
        assert expected in lines
    assert lines[-1] == "exit=0"


@pytest.mark.parametrize(
    "case",
    ["forbidden", "not-authorised", "test-changed", "data-missing", "edit-differs", "type-change"],
)
def test_verify_refuses(tmp_path: Path, case: str) -> None:
    project = make_project(tmp_path)
    install(project)
    repo = project.repo
    candidate: str | None = None
    if case == "forbidden":
        (repo / "secret").mkdir()
        (repo / "secret" / "key.txt").write_bytes(b"k\n")
        expected = "BOUNDARY PATH_FORBIDDEN A secret/key.txt"
    elif case == "not-authorised":
        (repo / "其他.txt").write_bytes(b"o\n")
        expected = "BOUNDARY CREATION_NOT_AUTHORIZED A 其他.txt"
    elif case == "test-changed":
        (repo / "tests" / "test_feature.py").write_bytes(FEATURE_TEST + b"\n\ndef test_more() -> None:\n    pass\n")
        expected = "INSTALLED DIFFERS tests/test_feature.py"
    elif case == "data-missing":
        (repo / "docs" / "notice.md").unlink()
        expected = "INSTALLED MISSING docs/notice.md"
    elif case == "edit-differs":
        (repo / "config.txt").write_bytes(CONFIG_EDITED + b"delta\n")
        expected = "EDIT DIFFERS config.txt"
    else:  # config.txt becomes a symbolic link in the commit: a type change, judged as M with the new mode
        link_target = tmp_path / "link-target"
        link_target.write_bytes(b"feature.txt")
        blob = git(repo, "hash-object", "-w", str(link_target))
        git(repo, "add", "-A")
        git(repo, "update-index", "--cacheinfo", f"120000,{blob},config.txt")
        git(repo, "commit", "-q", "-m", "candidate")
        candidate = git(repo, "rev-parse", "HEAD")
        expected = "BOUNDARY REDIRECTION_ENTRY_NOT_ADMISSIBLE M config.txt"
    if candidate is None:
        candidate = commit_all(repo, "candidate")
    result = runner("verify", *project.common(), "--candidate", candidate)
    assert result.code == 1, result.stdout + result.stderr
    only_step(result, "VERIFY", 1, project.out / "VERIFY.txt")
    lines = capture_lines(project.out / "VERIFY.txt")
    assert expected in lines
    assert lines[-1] == "exit=1"


# ----------------------------------------------------------------------------- receipt


def tool_arguments() -> list[str]:
    return [argument for tool in P9_TOOLS for argument in ("--tool", tool)]


def test_a_built_receipt_passes_the_evidence_gate_and_the_ticket_48_checker(tmp_path: Path) -> None:
    cells = [
        python_cell("P1", "tests", "print('p1')"),
        python_cell("F1", "final", "print('f1')", expect_exit=None),
    ]
    project = make_project(tmp_path, cells=cells, extra_files={tool: b"# tool\n" for tool in P9_TOOLS})
    assert runner("check", *project.common()).code == 0
    install(project)
    candidate = commit_all(project.repo, "candidate")
    assert run_group(project, "tests").code == 0
    assert run_group(project, "final").code == 0
    assert runner("verify", *project.common(), "--candidate", candidate).code == 0
    statement = tmp_path / "statement.txt"
    statement.write_bytes(b"return: COMPLETED\nitems: 0\n")
    (project.out / "C1.txt").write_bytes(b"read back by hand\nexit=0\n")

    result = runner(
        "receipt",
        *project.common(),
        "--candidate",
        candidate,
        *tool_arguments(),
        "--extra-cell",
        "C1",
        "--statement",
        str(statement),
    )
    assert result.code == 0, result.stdout + result.stderr
    receipt = project.out / "RETURN.md"
    only_step(result, "RECEIPT", 0, receipt)
    headings = [line[3:] for line in capture_lines(receipt) if line.startswith("## ")]
    assert headings == ["STATEMENT", "CHECK", "INSTALL", "P1", "F1", "C1", "VERIFY"]
    assert b"\r" not in receipt.read_bytes()

    gate = run_script(
        EVIDENCE_GATE,
        str(receipt),
        "--repo",
        str(project.repo),
        "--candidate",
        candidate,
        *tool_arguments(),
        "--evidence-root",
        str(project.out),
        "--require-cell",
        "P1",
        "--require-cell",
        "F1",
        "--require-cell",
        "C1",
    )
    assert gate.code == 0, gate.stdout + gate.stderr
    assert gate.lines[-1] == "cells=6 defects=0"

    frozen = run_script(RECEIPT_CHECK, str(receipt), str(project.repo))
    assert frozen.code == 0, frozen.stdout + frozen.stderr


def test_a_receipt_is_not_written_while_a_cell_has_no_capture(tmp_path: Path) -> None:
    cells = [python_cell("P1", "tests", "print('p1')"), python_cell("F1", "final", "print('f1')")]
    project = make_project(tmp_path, cells=cells, extra_files={tool: b"# tool\n" for tool in P9_TOOLS})
    assert run_group(project, "tests").code == 0
    result = runner(
        "receipt", *project.common(), "--candidate", project.base, *tool_arguments(), "--extra-cell", "C1"
    )
    assert result.code == 1, result.stdout + result.stderr
    only_step(result, "RECEIPT", 1, project.out / "RECEIPT.txt")
    lines = capture_lines(project.out / "RECEIPT.txt")
    assert "CELL_NOT_RUN F1" in lines
    assert "CELL_NOT_RUN C1" in lines
    assert not (project.out / "RETURN.md").exists()


@pytest.mark.parametrize(
    "case",
    [
        "extra-repeats-a-cell",
        "capture-fence",
        "capture-cr",
        "capture-no-exit",
        "tool-missing",
        "statement-heading",
        "statement-field",
    ],
)
def test_a_receipt_is_not_written_when_an_input_is_invalid(tmp_path: Path, case: str) -> None:
    cells = [python_cell("P1", "tests", "print('p1')"), python_cell("F1", "final", "print('f1')")]
    project = make_project(tmp_path, cells=cells, extra_files={tool: b"# tool\n" for tool in P9_TOOLS})
    assert run_group(project, "tests").code == 0
    assert run_group(project, "final").code == 0
    capture = b"read back by hand\nexit=0\n"
    extra = ["--extra-cell", "C1"]
    tools = tool_arguments()
    statement_text = b"return: COMPLETED\n"
    if case == "extra-repeats-a-cell":
        extra = ["--extra-cell", "P1"]
        expected = "EXTRA_CELL_INVALID P1"
    elif case == "capture-fence":
        capture = b"````\nexit=0\n"
        expected = "CAPTURE_INVALID C1"
    elif case == "capture-cr":
        capture = b"read back by hand\r\nexit=0\n"
        expected = "CAPTURE_INVALID C1"
    elif case == "capture-no-exit":
        capture = b"read back by hand\n"
        expected = "CAPTURE_INVALID C1"
    elif case == "tool-missing":
        tools = [*tools, "--tool", "skills/absent_tool.py"]
        expected = "TOOL_MISSING skills/absent_tool.py"
    elif case == "statement-heading":
        statement_text += b"## P1\n"
        expected = "STATEMENT_INVALID 2"
    else:
        statement_text += b"exit: 0\n"
        expected = "STATEMENT_INVALID 2"
    (project.out / "C1.txt").write_bytes(capture)
    statement = tmp_path / "statement.txt"
    statement.write_bytes(statement_text)
    result = runner(
        "receipt", *project.common(), "--candidate", project.base, *tools, *extra, "--statement", str(statement)
    )
    assert result.code == 1, result.stdout + result.stderr
    only_step(result, "RECEIPT", 1, project.out / "RECEIPT.txt")
    assert expected in capture_lines(project.out / "RECEIPT.txt")
    assert not (project.out / "RETURN.md").exists()
