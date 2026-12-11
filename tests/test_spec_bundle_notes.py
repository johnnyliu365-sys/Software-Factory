"""Ticket 83 revision04 acceptance: the choices of the first runner that the reference now writes in,
the directory `{tmp}` under the scratch directory, and a refused receipt build that removes an older
receipt (the carried row "ticket 83 code review (notes)").
"""

from __future__ import annotations

from pathlib import Path

from spec_bundle_support import (
    LEAF,
    P9_TOOLS,
    RUN_ID,
    Project,
    capture_lines,
    commit_all,
    make_project,
    python_cell,
    runner,
    same_path,
    sha256_bytes,
    steps,
)


def candidate_of(project: Project) -> str:
    assert runner("install", *project.common()).code == 0
    return commit_all(project.repo, "candidate")


def boundary_lines(project: Project) -> list[str]:
    result = runner("verify", *project.common(), "--candidate", candidate_of(project))
    assert result.code == 1, result.stdout + result.stderr
    lines = capture_lines(project.out / "VERIFY.txt")
    assert lines[-1] == "exit=1"
    return [line for line in lines if line.startswith("BOUNDARY ")]


def test_verify_names_a_leaf_without_a_boundary_block(tmp_path: Path) -> None:
    project = make_project(tmp_path, extra_files={LEAF: "# 83 test ticket\n".encode("utf-8")})
    assert boundary_lines(project) == [f"BOUNDARY BOUNDARY_UNDECLARED {LEAF}"]


def test_verify_names_a_boundary_block_that_does_not_parse(tmp_path: Path) -> None:
    block = "# 83 test ticket\n\n```johnny-boundary\ncreate = feature.txt\n```\n"
    project = make_project(tmp_path, extra_files={LEAF: block.encode("utf-8")})
    assert boundary_lines(project) == [f"BOUNDARY BOUNDARY_UNPARSABLE {LEAF}"]


def test_a_lint_usage_error_is_passed_on_as_exit_3(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    (project.bundle / "manifest.json").unlink()
    result = runner("check", *project.common())
    assert result.code == 3, result.stdout + result.stderr
    assert [(step.id, step.exit) for step in steps(result)] == [("LINT", 3)]


def test_the_lint_capture_is_written_when_the_lint_passes_and_has_no_step_line(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    result = runner("check", *project.common())
    assert result.code == 0, result.stdout + result.stderr
    assert [step.id for step in steps(result)] == ["CHECK"]
    assert capture_lines(project.out / "LINT.txt") == ["LINT PASS", "exit=0"]


def test_install_writes_the_check_lines_first_on_success(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    assert runner("install", *project.common()).code == 0
    digest = sha256_bytes((project.bundle / "manifest.json").read_bytes())
    lines = capture_lines(project.out / "INSTALL.txt")
    assert lines[:4] == [f"HEAD OK {project.base}", "BRANCH OK work", "STATUS CLEAN", f"CONFIRMATION OK {digest}"]
    assert lines[4:] == ["TEST tests/test_feature.py", "DATA docs/notice.md", "EDIT OK config.txt", "exit=0"]


def test_a_refused_receipt_build_removes_an_older_receipt(tmp_path: Path) -> None:
    cells = [python_cell("P1", "tests", "print('p1')"), python_cell("F1", "final", "print('f1')", expect_exit=None)]
    project = make_project(tmp_path, cells=cells, extra_files={tool: b"# tool\n" for tool in P9_TOOLS})
    candidate = candidate_of(project)
    for group in ("tests", "final"):
        assert runner("run", *project.common(), *project.clones(), "--group", group).code == 0
    tools = [argument for tool in P9_TOOLS for argument in ("--tool", tool)]
    assert runner("receipt", *project.common(), "--candidate", candidate, *tools).code == 0
    assert (project.out / "RETURN.md").is_file()
    refused = runner("receipt", *project.common(), "--candidate", candidate, *tools, "--extra-cell", "C9")
    assert refused.code == 1, refused.stdout + refused.stderr
    assert "CELL_NOT_RUN C9" in capture_lines(project.out / "RECEIPT.txt")
    assert not (project.out / "RETURN.md").exists()


def test_a_cell_names_a_directory_of_its_own_under_the_scratch_directory(tmp_path: Path) -> None:
    write = (
        "import pathlib, sys; folder = pathlib.Path(sys.argv[1]); folder.mkdir(); "
        "(folder / 'cache.txt').write_text('x'); print(folder.parent)"
    )
    read = "import pathlib, sys; print((pathlib.Path(sys.argv[1]) / 'cache.txt').read_text())"
    cells = [python_cell("T1", "tests", write, "{tmp}/mypy"), python_cell("T2", "tests", read, "{tmp}/mypy")]
    project = make_project(tmp_path, cells=cells, schema=2)
    result = runner("run", *project.common(), *project.clones(), "--group", "tests")
    assert result.code == 0, result.stdout + result.stderr
    printed = capture_lines(project.out / "T1.txt")
    assert len(printed) == 2 and printed[1] == "exit=0", printed
    assert same_path(printed[0], project.scratch / f"{RUN_ID}-tmp")
    assert capture_lines(project.out / "T2.txt") == ["x", "exit=0"]
    assert list(project.scratch.iterdir()) == []
