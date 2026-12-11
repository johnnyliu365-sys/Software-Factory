"""Ticket 83 revision04 acceptance: the receipt names the exit each run cell must have, takes the red step
and the mutations as run cells, and still passes the evidence gate and the ticket 48 checker
(reference section 5.7).
"""

from __future__ import annotations

from pathlib import Path

from spec_bundle_support import (
    EVIDENCE_GATE,
    P9_TOOLS,
    RECEIPT_CHECK,
    Project,
    capture_lines,
    commit_all,
    make_project,
    mutation,
    python_cell,
    run_script,
    runner,
    steps,
)

DELETE_FEATURE = (
    b"diff --git a/feature.txt b/feature.txt\n"
    b"deleted file mode 100644\n"
    b"--- a/feature.txt\n"
    b"+++ /dev/null\n"
    b"@@ -1 +0,0 @@\n"
    b"-feature\n"
)


def tool_arguments() -> list[str]:
    return [argument for tool in P9_TOOLS for argument in ("--tool", tool)]


def run_group(project: Project, group: str) -> None:
    result = runner("run", *project.common(), *project.clones(), "--group", group)
    assert result.code == 0, result.stdout + result.stderr


def built_project(tmp_path: Path) -> tuple[Project, str]:
    """check, install, red, the candidate, both groups, mutate and verify: every step a seat runs."""
    cells = [
        python_cell("P1", "tests", "print('p1')"),
        python_cell("F1", "final", "print('f1')", expect_exit=None),
    ]
    project = make_project(
        tmp_path,
        cells=cells,
        schema=2,
        mutations=[mutation("M1", "test_feature_exists", "The patch removes feature.txt.")],
        extra_files={tool: b"# tool\n" for tool in P9_TOOLS},
    )
    assert runner("check", *project.common()).code == 0
    assert runner("install", *project.common()).code == 0
    assert runner("red", *project.common(), *project.clones()).code == 0
    (project.repo / "feature.txt").write_bytes(b"feature\n")
    candidate = commit_all(project.repo, "candidate")
    run_group(project, "tests")
    run_group(project, "final")
    (project.out / "M1.patch").write_bytes(DELETE_FEATURE)
    assert runner("mutate", *project.common(), *project.clones(), "--candidate", candidate).code == 0
    assert runner("verify", *project.common(), "--candidate", candidate).code == 0
    return project, candidate


def receipt_sections(receipt: Path) -> dict[str, list[str]]:
    """Each `## <name>` section's lines before its fence."""
    sections: dict[str, list[str]] = {}
    current: list[str] | None = None
    in_fence = False
    for line in capture_lines(receipt):
        if line == "````":
            in_fence = not in_fence
            current = None if in_fence else current
            continue
        if in_fence:
            continue
        if line.startswith("## "):
            current = []
            sections[line[3:]] = current
        elif current is not None:
            current.append(line)
    return sections


def test_each_run_cell_names_the_exit_it_must_have_and_both_checkers_pass(tmp_path: Path) -> None:
    project, candidate = built_project(tmp_path)
    (project.out / "C1.txt").write_bytes(b"read back by hand\nexit=0\n")
    statement = tmp_path / "statement.txt"
    statement.write_bytes(b"return: COMPLETED\n")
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
    sections = receipt_sections(receipt)
    assert list(sections) == ["STATEMENT", "CHECK", "INSTALL", "RED", "P1", "F1", "M1", "C1", "VERIFY"]
    expected = {"CHECK": "0", "INSTALL": "0", "RED": "0", "P1": "0", "F1": "null", "M1": "0", "C1": "null", "VERIFY": "0"}
    for name, value in expected.items():
        fields = [line for line in sections[name] if line]
        assert fields[-2].startswith("exit: "), (name, fields)
        assert fields[-1] == f"expect_exit: {value}", (name, fields)
    assert not any(line.startswith("expect_exit:") for line in sections["STATEMENT"])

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
        "M1",
        "--require-cell",
        "RED",
    )
    assert gate.code == 0, gate.stdout + gate.stderr
    assert gate.lines[-1] == "cells=8 defects=0"
    frozen = run_script(RECEIPT_CHECK, str(receipt), str(project.repo))
    assert frozen.code == 0, frozen.stdout + frozen.stderr


def test_a_receipt_is_not_written_while_a_mutation_has_no_capture(tmp_path: Path) -> None:
    project, candidate = built_project(tmp_path)
    (project.out / "M1.txt").unlink()
    result = runner("receipt", *project.common(), "--candidate", candidate, *tool_arguments())
    assert result.code == 1, result.stdout + result.stderr
    assert [step.id for step in steps(result)] == ["RECEIPT"]
    assert "CELL_NOT_RUN M1" in capture_lines(project.out / "RECEIPT.txt")
    assert not (project.out / "RETURN.md").exists()


def test_an_extra_cell_may_not_take_the_id_of_a_mutation(tmp_path: Path) -> None:
    project, candidate = built_project(tmp_path)
    result = runner("receipt", *project.common(), "--candidate", candidate, *tool_arguments(), "--extra-cell", "M1")
    assert result.code == 1, result.stdout + result.stderr
    assert "EXTRA_CELL_INVALID M1" in capture_lines(project.out / "RECEIPT.txt")
