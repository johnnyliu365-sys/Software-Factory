"""Ticket 83, the implementer's own cases beside the acceptance tests: edges the reference states
and the acceptance tests do not reach. The scripts are called as command lines; where a case needs a
fault no command line can make, a child interpreter loads the script and patches one function.
"""

from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

from spec_bundle_support import (
    BOUNDARY_BLOCK,
    LEAF,
    LEAF_TEXT,
    LINT,
    P9_TOOLS,
    RUN_ID,
    RUNNER,
    Project,
    Result,
    assert_lint_red,
    git,
    lint,
    make_project,
    obj,
    python_cell,
    runner,
    same_path,
    steps,
    write_manifest,
)

STALE_SECONDS = 2700


def capture_lines(path: Path) -> list[str]:
    return path.read_bytes().decode("utf-8").split("\n")[:-1]


def run_group(project: Project, group: str, *extra: str) -> Result:
    return runner("run", *project.common(), *project.clones(), "--group", group, *extra)


def manifest_of(project: Project) -> dict[str, object]:
    return obj(json.loads((project.bundle / "manifest.json").read_bytes().decode("utf-8")))


# A child interpreter that loads one script as a module (writing no bytecode beside it), so that a case
# can patch one function.
LOAD_SCRIPT = (
    "import importlib.util, os, sys\n"
    "from pathlib import Path\n"
    "sys.dont_write_bytecode = True\n"
    "spec = importlib.util.spec_from_file_location(Path(sys.argv[1]).stem, sys.argv[1])\n"
    "assert spec is not None and spec.loader is not None\n"
    "module = importlib.util.module_from_spec(spec)\n"
    "sys.modules[spec.name] = module\n"
    "spec.loader.exec_module(module)\n"
)


def in_child(script: Path, body: str, *args: str) -> Result:
    completed = subprocess.run(
        [sys.executable, "-I", "-X", "utf8", "-c", LOAD_SCRIPT + body, str(script), *args],
        capture_output=True,
        stdin=subprocess.DEVNULL,
        check=False,
    )
    return Result(
        completed.returncode,
        completed.stdout.decode("utf-8", errors="backslashreplace").replace("\r\n", "\n"),
        completed.stderr.decode("utf-8", errors="backslashreplace").replace("\r\n", "\n"),
    )


def installed_candidate(project: Project, *commands: tuple[str, ...], files: dict[str, bytes | None] | None = None) -> str:
    """The bundle installed, each file written (None: deleted), every file added, each git command, one commit."""
    assert runner("install", *project.common()).code == 0
    for relative, data in (files or {}).items():
        if data is None:
            (project.repo / relative).unlink()
        else:
            (project.repo / relative).write_bytes(data)
    git(project.repo, "add", "-A")
    for command in commands:
        git(project.repo, *command)
    git(project.repo, "commit", "-q", "-m", "candidate")
    return git(project.repo, "rev-parse", "HEAD")


def verify_lines(project: Project, candidate: str) -> list[str]:
    result = runner("verify", *project.common(), "--candidate", candidate)
    assert result.code == 1, result.stdout + result.stderr
    return capture_lines(project.out / "VERIFY.txt")


def test_a_lock_without_an_owner_file_is_judged_by_the_directory_time(tmp_path: Path) -> None:
    locks = tmp_path / "locks"
    held = locks / "jas-fullsuite.lock"
    held.mkdir(parents=True)
    old = time.time() - STALE_SECONDS - 60
    os.utime(held, (old, old))
    project = make_project(tmp_path, cells=[python_cell("F0", "full", "print('ran')", host_lock=True)])
    result = run_group(project, "full", "--lock-root", str(locks), "--lock-wait", "1")
    assert result.code == 0, result.stdout + result.stderr
    assert list(locks.iterdir()) == []


def test_a_fresh_lock_without_an_owner_file_is_waited_for(tmp_path: Path) -> None:
    locks = tmp_path / "locks"
    held = locks / "jas-fullsuite.lock"
    held.mkdir(parents=True)
    project = make_project(tmp_path, cells=[python_cell("F0", "full", "print('ran')", host_lock=True)])
    result = run_group(project, "full", "--lock-root", str(locks), "--lock-wait", "0")
    assert result.code == 2, result.stdout + result.stderr
    assert result.lines == ["F0 lock=timeout capture=-"]
    assert held.is_dir()


def test_an_indented_fence_and_a_negative_exit_line_are_escaped(tmp_path: Path) -> None:
    project = make_project(tmp_path, cells=[python_cell("S1", "tests", "print('  ````  '); print(' exit=-1')")])
    assert run_group(project, "tests").code == 0
    assert (project.out / "S1.txt").read_bytes() == b"\\  ````  \n\\ exit=-1\nexit=0\n"


def test_an_empty_output_is_the_exit_line_only(tmp_path: Path) -> None:
    project = make_project(tmp_path, cells=[python_cell("S1", "tests", "pass", expect_exit=None)])
    result = run_group(project, "tests")
    assert result.code == 0, result.stdout + result.stderr
    assert (project.out / "S1.txt").read_bytes() == b"exit=0\n"


def test_a_lint_usage_error_is_passed_on(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    (project.bundle / "manifest.json").unlink()
    result = runner("check", *project.common())
    assert result.code == 3, result.stdout + result.stderr
    found = steps(result)
    assert [(step.id, step.exit) for step in found] == [("LINT", 3)]
    assert same_path(found[0].capture, project.out / "LINT.txt")


def test_usage_errors_of_the_runner_exit_3(tmp_path: Path) -> None:
    project = make_project(tmp_path, cells=[python_cell("C1", "tests", "print(1)")])
    for args in (
        [],
        ["unknown", *project.common()],
        ["check", "--bundle", str(project.bundle), "--worktree", str(project.repo)],
        ["check", *project.common(), "--group", "tests"],
        ["verify", *project.common(), "--candidate", project.base.upper()],
        ["verify", *project.common(), "--candidate", project.base[:39]],
        ["receipt", *project.common(), "--candidate", project.base],
        ["run", *project.common(), "--scratch", str(project.scratch), "--run-id", "bad id", "--group", "tests"],
        ["run", *project.common(), *project.clones(), "--group", "tests", "--lock-wait", "soon"],
        ["boundary", "--ticket", str(project.repo / "tickets" / "83.md")],
        ["boundary", "M:100644:a.md"],
        ["boundary", "--ticket", str(tmp_path / "absent.md"), "M:100644:a.md"],
    ):
        result = runner(*args)
        assert result.code == 3, (args, result.stdout, result.stderr)


def test_install_names_a_target_absent_at_the_base(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    manifest = manifest_of(project)
    edits = manifest["edits"]
    assert isinstance(edits, list)
    obj(edits[0])["target"] = "absent.txt"
    write_manifest(project.bundle, manifest)
    result = runner("install", *project.common())
    assert result.code == 1, result.stdout + result.stderr
    assert "EDIT MISSING absent.txt" in capture_lines(project.out / "INSTALL.txt")
    assert not (project.repo / "docs" / "notice.md").exists()


def test_verify_judges_a_non_ascii_path_and_an_executable_mode(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    assert runner("install", *project.common()).code == 0
    (project.repo / "docs" / "說明.md").write_bytes(b"x\n")
    git(project.repo, "add", "-A")
    git(project.repo, "update-index", "--chmod=+x", "tests/test_feature.py")
    git(project.repo, "commit", "-q", "-m", "candidate")
    candidate = git(project.repo, "rev-parse", "HEAD")
    result = runner("verify", *project.common(), "--candidate", candidate)
    assert result.code == 1, result.stdout + result.stderr
    lines = capture_lines(project.out / "VERIFY.txt")
    assert "BOUNDARY CREATION_NOT_AUTHORIZED A docs/說明.md" in lines
    assert "BOUNDARY OK A tests/test_feature.py" in lines
    assert "INSTALLED OK tests/test_feature.py" in lines


def test_verify_names_a_leaf_absent_at_the_base(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    manifest = manifest_of(project)
    obj(manifest["ticket"])["leaf"] = "tickets/absent.md"
    write_manifest(project.bundle, manifest)
    result = runner("verify", *project.common(), "--candidate", project.base)
    assert result.code == 1, result.stdout + result.stderr
    assert "BOUNDARY TICKET_UNREADABLE tickets/absent.md" in capture_lines(project.out / "VERIFY.txt")


def test_a_receipt_takes_the_red_capture_and_refuses_a_fence_in_the_statement(tmp_path: Path) -> None:
    cells = [python_cell("P1", "tests", "print('p1')"), python_cell("F1", "final", "print('f1')", expect_exit=None)]
    project = make_project(tmp_path, cells=cells, extra_files={tool: b"# tool\n" for tool in P9_TOOLS})
    assert run_group(project, "tests").code == 0
    assert run_group(project, "final").code == 0
    (project.out / "RED.txt").write_bytes(b"1 failed\nexit=1\n")
    tools = [argument for tool in P9_TOOLS for argument in ("--tool", tool)]
    statement = tmp_path / "statement.txt"
    statement.write_bytes(b"return: COMPLETED\n  ````\n")
    refused = runner("receipt", *project.common(), "--candidate", project.base, *tools, "--statement", str(statement))
    assert refused.code == 1, refused.stdout + refused.stderr
    assert "STATEMENT_INVALID 2" in capture_lines(project.out / "RECEIPT.txt")
    statement.write_bytes(b"return: COMPLETED\n")
    built = runner("receipt", *project.common(), "--candidate", project.base, *tools, "--statement", str(statement))
    assert built.code == 0, built.stdout + built.stderr
    receipt = capture_lines(project.out / "RETURN.md")
    assert [line[3:] for line in receipt if line.startswith("## ")] == ["STATEMENT", "RED", "P1", "F1"]
    assert "exit: 1" in receipt


def test_the_scratch_check_names_only_this_run(tmp_path: Path) -> None:
    project = make_project(tmp_path, cells=[python_cell("B1", "base", "print('ran')", cwd="base_clone")])
    (project.scratch / "other-run-base").mkdir()
    (project.scratch / f"{RUN_ID}x-base").mkdir()
    result = run_group(project, "base")
    assert result.code == 0, result.stdout + result.stderr
    assert sorted(entry.name for entry in project.scratch.iterdir()) == ["other-run-base", f"{RUN_ID}x-base"]


def test_the_lint_refuses_a_bundle_path_that_names_the_manifest(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    manifest = manifest_of(project)
    data = manifest["data"]
    assert isinstance(data, list)
    (project.bundle / "data" / "notice.md").unlink()
    obj(data[0])["file"] = "MANIFEST.json"
    write_manifest(project.bundle, manifest)
    result = lint(project.bundle)
    assert result.code == 1
    assert [line.split(" ", 1)[0] for line in result.lines] == ["PATH_ESCAPES", "LINT"]


# ----------------------------------------------------------------------------- correction round (S83-01 to S83-03)


def test_a_manifest_the_standard_library_cannot_read_is_manifest_invalid(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    for raw in (
        b'{"schema_version": 1' + b"0" * 5000 + b"}",
        b'{"schema_version": ' + b"[" * 100000 + b"]" * 100000 + b"}",
    ):
        (project.bundle / "manifest.json").write_bytes(raw)
        result = lint(project.bundle)
        assert result.code == 1, result.stdout + result.stderr
        assert result.lines[-1:] == ["LINT FAIL (1)"], result.stdout + result.stderr
        assert_lint_red(result, "MANIFEST_INVALID")


def test_an_unexpected_error_in_the_lint_is_a_tool_fault(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    body = (
        "def fail(arguments: object) -> int:\n"
        "    raise RuntimeError('an unexpected error')\n"
        "module.lint = fail\n"
        "raise SystemExit(module.main(sys.argv[2:]))\n"
    )
    result = in_child(LINT, body, str(project.bundle))
    assert result.code == 2, result.stdout + result.stderr
    assert "RuntimeError: an unexpected error" in result.stderr
    assert "LINT" not in result.stdout


def release_in_child(lock: Path, run_id: str, *, lose_owner_file: bool) -> Result:
    body = (
        "rename = os.rename\n"
        "def moved_without_owner(source: str, target: str) -> None:\n"
        "    rename(source, target)\n"
        "    if '-released-' in Path(target).name:\n"
        "        (Path(target) / 'owner.txt').unlink()\n"
        "if sys.argv[4] == 'lose':\n"
        "    os.rename = moved_without_owner\n"
        "print(module.release_lock(Path(sys.argv[2]), sys.argv[3]))\n"
    )
    return in_child(RUNNER, body, str(lock), run_id, "lose" if lose_owner_file else "keep")


def test_a_lock_without_its_owner_file_after_the_rename_is_given_back(tmp_path: Path) -> None:
    lock = tmp_path / "locks" / "jas-fullsuite.lock"
    lock.mkdir(parents=True)
    (lock / "owner.txt").write_bytes(f"{RUN_ID}\n".encode("utf-8"))
    result = release_in_child(lock, RUN_ID, lose_owner_file=True)
    assert result.code == 0, result.stdout + result.stderr
    assert result.lines == ["True"]
    assert [entry.name for entry in lock.parent.iterdir()] == ["jas-fullsuite.lock"]
    assert list(lock.iterdir()) == []


def test_a_run_id_that_only_starts_with_this_one_is_not_this_run(tmp_path: Path) -> None:
    lock = tmp_path / "locks" / "jas-fullsuite.lock"
    lock.mkdir(parents=True)
    (lock / "owner.txt").write_bytes(f"{RUN_ID}0\n".encode("utf-8"))
    result = release_in_child(lock, RUN_ID, lose_owner_file=False)
    assert result.code == 0, result.stdout + result.stderr
    assert result.lines == ["True"]
    assert (lock / "owner.txt").read_bytes() == f"{RUN_ID}0\n".encode("utf-8")


def test_verify_reads_the_boundary_at_the_base_not_at_the_candidate(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    widened = BOUNDARY_BLOCK.replace("forbid = ", "create = other.txt\nmodify = tickets/83.md\nforbid = ")
    assert widened != BOUNDARY_BLOCK
    files: dict[str, bytes | None] = {
        LEAF: LEAF_TEXT.replace(BOUNDARY_BLOCK, widened).encode("utf-8"),
        "other.txt": b"other\n",
    }
    lines = verify_lines(project, installed_candidate(project, files=files))
    assert "BOUNDARY CREATION_NOT_AUTHORIZED A other.txt" in lines
    assert f"BOUNDARY MODIFICATION_OUTSIDE_BOUNDARY M {LEAF}" in lines


def test_verify_refuses_a_deleted_file_under_a_forbidden_path(tmp_path: Path) -> None:
    project = make_project(tmp_path, extra_files={"secret/old.txt": b"old\n"})
    lines = verify_lines(project, installed_candidate(project, files={"secret/old.txt": None}))
    assert "BOUNDARY PATH_FORBIDDEN D secret/old.txt" in lines


def test_verify_refuses_a_change_of_mode_only_outside_the_boundary(tmp_path: Path) -> None:
    project = make_project(tmp_path, extra_files={"readme.txt": b"readme\n"})
    candidate = installed_candidate(project, ("update-index", "--chmod=+x", "readme.txt"))
    assert git(project.repo, "diff", "--raw", "--no-renames", project.base, candidate, "--", "readme.txt").startswith(
        ":100644 100755 "
    )
    lines = verify_lines(project, candidate)
    assert "BOUNDARY MODIFICATION_OUTSIDE_BOUNDARY M readme.txt" in lines


def test_verify_refuses_an_added_symbolic_link_inside_the_boundary(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    target = git(project.repo, "rev-parse", f"{project.base}:config.txt")
    lines = verify_lines(
        project, installed_candidate(project, ("update-index", "--add", "--cacheinfo", f"120000,{target},feature.txt"))
    )
    assert "BOUNDARY REDIRECTION_ENTRY_NOT_ADMISSIBLE A feature.txt" in lines


def test_the_state_cell_holds_exactly_one_digest(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    digest = hashlib.sha256((project.bundle / "manifest.json").read_bytes()).hexdigest()
    leaf = tmp_path / "leaf.md"
    token = f"dispatch=sha256:{digest}"
    leaf.write_bytes(f"| 欄位 | 內容 |\n| --- | --- |\n| 狀態 | `IN_PROGRESS` {token} |\n".encode("utf-8"))
    assert lint(project.bundle, "--ticket", str(leaf)).lines == ["LINT PASS"]
    for cell in (f"{token} {token}", f"{token} dispatch=sha256:{'0' * 64}"):
        leaf.write_bytes(f"| 欄位 | 內容 |\n| --- | --- |\n| 狀態 | `IN_PROGRESS` {cell} |\n".encode("utf-8"))
        assert_lint_red(lint(project.bundle, "--ticket", str(leaf)), "STATE_DIGEST")
