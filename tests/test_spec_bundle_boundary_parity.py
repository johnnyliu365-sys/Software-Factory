"""Ticket 83 acceptance: the runner reads a `johnny-boundary` block exactly as the boundary gate does.

The grammar has two homes: the gate in `library/local_orchestration` (pydantic, not published) and
the runner (standard library only). This table holds them together: every block and every change is
judged by the gate's own functions and by the runner's `boundary` command, and the two must agree.
"""

from __future__ import annotations

from pathlib import Path
from typing import Final

import pytest

from library.local_orchestration.document_mutation_gate import (
    BoundaryReadStatus,
    ChangeKind,
    DocumentChange,
    DocumentMutationFailure,
    evaluate_change,
    read_boundary,
)
from spec_bundle_support import runner

FENCE: Final[str] = "```"

MAIN_BLOCK: Final[str] = (
    f"# T\n\n{FENCE}johnny-boundary\n"
    "# a comment line\n"
    "modify = docs/\n"
    "modify = src/app.py\n"
    "modify = notes/*.md\n"
    "create = src/new_*.py\n"
    "create = docs/\n"
    "delete = old/gone.py\n"
    "forbid = docs/secret/\n"
    "forbid = SRC/Locked.py\n"
    f"{FENCE}\n"
)

CHANGES: Final[tuple[tuple[str, str, str], ...]] = (
    ("M", "100644", "src/app.py"),
    ("M", "100644", "src/app.pyx"),
    ("M", "100644", "src/app.py/"),
    ("M", "100644", "SRC/app.py"),
    ("M", "100644", "src/locked.py"),
    ("M", "100644", "docs%2Fa.md"),
    ("M", "100644", "docs/../src/app.py"),
    ("M", "100644", "docs/../../x.md"),
    ("M", "100644", ""),
    ("M", "100644", "docs\\a.md"),
    ("M", "100644", "/docs/a.md"),
    ("M", "100644", "C:/docs/a.md"),
    ("M", "100644", "./docs/a.md"),
    ("M", "100644", "docs//a.md"),
    ("M", "100644", "docs/sub/deep.md"),
    ("M", "100644", "docs/說明.md"),
    ("M", "100644", "docs/secret/k.md"),
    ("M", "100644", "DOCS/Secret/k.md"),
    ("M", "100644", "notes/a.md"),
    ("M", "100644", "notes/sub/a.md"),
    ("M", "100644", "docs"),
    ("M", "120000", "docs/link.md"),
    ("A", "160000", "docs/module"),
    ("A", "100755", "src/new_tool.py"),
    ("A", "100644", "src/new_dir/x.py"),
    ("A", "100644", "src/app.py"),
    ("A", "100644", "docs/new.md"),
    ("D", "100644", "old/gone.py"),
    ("D", "120000", "old/gone.py"),
    ("D", "100644", "old/other.py"),
    ("D", "100644", "docs/a.md"),
    ("D", "100644", "Old/gone.py"),
)

UNREADABLE_BLOCKS: Final[tuple[str, ...]] = (
    "# no block at all\n",
    f"# T\n\n{FENCE}johnny-boundary\nmodify = docs/\n",
    f"{FENCE}johnny-boundary\nmodify = docs/\nunknown = x\n{FENCE}\n",
    f"{FENCE}johnny-boundary\ncreate = docs/\n{FENCE}\n",
    f"{FENCE}johnny-boundary\nmodify = a/**/b\n{FENCE}\n",
    f"{FENCE}johnny-boundary\nmodify = a\ndelete = old/*.py\n{FENCE}\n",
    f"{FENCE}johnny-boundary\nmodify = a\ndelete = old/\n{FENCE}\n",
    f"{FENCE}johnny-boundary\nmodify = a\nmodify = a\n{FENCE}\n",
    f"{FENCE}johnny-boundary\nmodify =\n{FENCE}\n",
    f"{FENCE}johnny-boundary\nmodify a\n{FENCE}\n",
    f"{FENCE}johnny-boundary\nmodify = ../x\n{FENCE}\n",
    f"{FENCE}johnny-boundary\nmodify = /x\n{FENCE}\n",
)

ALL_VERDICTS: Final[frozenset[str]] = frozenset(
    {
        "OK",
        "PATH_NOT_REPOSITORY_RELATIVE",
        "REDIRECTION_ENTRY_NOT_ADMISSIBLE",
        "PATH_FORBIDDEN",
        "MODIFICATION_OUTSIDE_BOUNDARY",
        "CREATION_NOT_AUTHORIZED",
        "DELETION_NOT_AUTHORIZED",
    }
)

# The gate's refusals that judge a request, a repository or a block, never one change.
NOT_PER_CHANGE: Final[frozenset[str]] = frozenset(
    {
        "REQUEST_INVALID",
        "REPOSITORY_UNREADABLE",
        "TICKET_UNREADABLE",
        "BOUNDARY_UNDECLARED",
        "BOUNDARY_UNPARSABLE",
        "INTEGRATION_FAILED",
    }
)

# Where the block sits and how it is written, each read by the gate's own `read_boundary`.
FOUND_BLOCKS: Final[tuple[str, ...]] = (
    f"text {FENCE}johnny-boundary\nmodify = docs/\n{FENCE}\n",
    f"{FENCE}johnny-boundary\r\nmodify = docs/\r\n{FENCE}\r\n",
    f"{FENCE}johnny-boundary\nmodify = docs/\n{FENCE}\n\n{FENCE}johnny-boundary\nmodify = src/\n{FENCE}\n",
    f"{FENCE}johnny-boundary\nmodify = docs/a.md{FENCE}\n",
    f"{FENCE}johnny-boundary \nmodify = docs/\n{FENCE}\n",
    f"{FENCE}johnny-boundary\n  modify  =  docs/  \n\t# an indented comment\n{FENCE}\n",
)

KINDS: Final[dict[str, ChangeKind]] = {"A": ChangeKind.CREATE, "M": ChangeKind.MODIFY, "D": ChangeKind.DELETE}


def gate_verdict(text: str, letter: str, mode: str, path: str) -> str:
    status, boundary, _ = read_boundary(text)
    assert status is BoundaryReadStatus.DECLARED and boundary is not None
    failure = evaluate_change(boundary, DocumentChange(path=path, kind=KINDS[letter], entry_mode=mode))
    return "OK" if failure is None else failure.value


def judged(output: list[str]) -> list[tuple[str, str, str]]:
    rows: list[tuple[str, str, str]] = []
    for line in output:
        parts = line.split(" ", 2)
        rows.append((parts[0], parts[1] if len(parts) > 1 else "", parts[2] if len(parts) > 2 else ""))
    return rows


def test_every_change_is_judged_as_the_gate_judges_it(tmp_path: Path) -> None:
    leaf = tmp_path / "leaf.md"
    leaf.write_bytes(MAIN_BLOCK.encode("utf-8"))
    arguments = [f"{letter}:{mode}:{path}" for letter, mode, path in CHANGES]
    result = runner("boundary", "--ticket", str(leaf), *arguments)
    expected = [(gate_verdict(MAIN_BLOCK, letter, mode, path), letter, path) for letter, mode, path in CHANGES]
    assert {verdict for verdict, _, _ in expected} == ALL_VERDICTS  # the table is not vacuous
    # the list is the gate's own: a refusal added to the gate turns this red until the table reaches it
    assert {failure.value for failure in DocumentMutationFailure} == (ALL_VERDICTS - {"OK"}) | NOT_PER_CHANGE
    assert judged(result.lines) == expected, result.stdout + result.stderr
    assert result.code == (0 if all(verdict == "OK" for verdict, _, _ in expected) else 1)


@pytest.mark.parametrize(
    "text",
    FOUND_BLOCKS,
    ids=["opens-mid-line", "crlf", "first-of-two", "closes-mid-line", "space-after-name", "indented"],
)
def test_the_block_is_found_and_read_as_the_gate_does(tmp_path: Path, text: str) -> None:
    leaf = tmp_path / "leaf.md"
    leaf.write_bytes(text.encode("utf-8"))
    changes = (("M", "100644", "docs/a.md"), ("M", "100644", "src/app.py"))
    result = runner("boundary", "--ticket", str(leaf), *[f"{letter}:{mode}:{path}" for letter, mode, path in changes])
    status, _, _ = read_boundary(text)
    if status is BoundaryReadStatus.DECLARED:
        expected = [(gate_verdict(text, letter, mode, path), letter, path) for letter, mode, path in changes]
        assert judged(result.lines) == expected, result.stdout + result.stderr
        assert result.code == (0 if all(verdict == "OK" for verdict, _, _ in expected) else 1)
    else:
        word = "BOUNDARY_UNDECLARED" if status is BoundaryReadStatus.UNDECLARED else "BOUNDARY_UNPARSABLE"
        assert result.code == 1, result.stdout + result.stderr
        assert len(result.lines) == 1
        assert result.lines[0] == word or result.lines[0].startswith(word + " ")


def test_all_ok_exits_0(tmp_path: Path) -> None:
    leaf = tmp_path / "leaf.md"
    leaf.write_bytes(MAIN_BLOCK.encode("utf-8"))
    result = runner("boundary", "--ticket", str(leaf), "M:100644:src/app.py", "D:100644:old/gone.py")
    assert result.code == 0, result.stdout + result.stderr
    assert result.lines == ["OK M src/app.py", "OK D old/gone.py"]


@pytest.mark.parametrize("text", UNREADABLE_BLOCKS, ids=[f"block-{index}" for index in range(len(UNREADABLE_BLOCKS))])
def test_a_block_the_gate_cannot_read_is_refused_the_same_way(tmp_path: Path, text: str) -> None:
    status, _, _ = read_boundary(text)
    assert status in (BoundaryReadStatus.UNDECLARED, BoundaryReadStatus.UNPARSABLE)
    leaf = tmp_path / "leaf.md"
    leaf.write_bytes(text.encode("utf-8"))
    result = runner("boundary", "--ticket", str(leaf), "M:100644:docs/a.md")
    assert result.code == 1, result.stdout + result.stderr
    assert len(result.lines) == 1
    word = "BOUNDARY_UNDECLARED" if status is BoundaryReadStatus.UNDECLARED else "BOUNDARY_UNPARSABLE"
    assert result.lines[0] == word or result.lines[0].startswith(word + " ")


@pytest.mark.parametrize(
    "change",
    ["X:100644:docs/a.md", "M:644:docs/a.md", "M:100644", "docs/a.md"],
    ids=["unknown-letter", "short-mode", "no-path", "no-letter"],
)
def test_a_malformed_change_is_a_usage_error(tmp_path: Path, change: str) -> None:
    leaf = tmp_path / "leaf.md"
    leaf.write_bytes(MAIN_BLOCK.encode("utf-8"))
    assert runner("boundary", "--ticket", str(leaf), change).code == 3
