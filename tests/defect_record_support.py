"""Shared helpers of the defect-record acceptance tests (ticket 87).

The tests run defect_record.py only as a command line; nothing here imports it. A record is written as
the reference writes it: one JSON object, UTF-8, LF. A ticket repository for `count` is a git repository
whose index holds ticket leaves with a 狀態 row. A file or folder that cannot be read is made so only while
the script runs, and the test skips on a host where that cannot be made.
"""

from __future__ import annotations

import json
import os
import stat
import subprocess
import sys
from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from typing import Final

import pytest

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
# The one place that names where the script stands until the release of the next version, which moves it
# to skills/johnny-project-takeover/scripts/ and changes this constant.
SCRIPT: Final[Path] = (
    REPO_ROOT / "doc" / "handoffs" / "2026" / "workflow-governance" / "release-edits" / "87" / "defect_record.py"
)

GATES: Final[tuple[str, ...]] = (
    "ACCEPTANCE_TESTS",
    "RULE_ONLY_REVIEW",
    "CODE_REVIEW",
    "FLOOR",
    "READ_BACK",
    "NO_GATE",
)
KINDS: Final[tuple[str, ...]] = (
    "PATH_IDENTITY",
    "MISSING_VALUES",
    "AUTHORIZATION_BYPASS",
    "TOKEN_PARSING",
    "ERROR_CODE_CONSISTENCY",
    "EXCEPTION_BEHAVIOR",
    "TEST_TRUTHFULNESS",
    "XSS_PRIVILEGED_JS",
    "UI_CRAFT",
    "TASK_WORKTREE_BINDING",
    "ADAPTIVE_PROFILE",
    "POC_STAGING_ANCESTRY",
    "UNLISTED",
)
FOUND: Final[tuple[str, ...]] = ("IN_USE", "AFTER_DEPLOYMENT", "LATER_TICKET")

LEAF_CART: Final[str] = "modules/tickets/shop/12-cart-total.md"
LEAF_FIX: Final[str] = "modules/tickets/shop/12-cart-total-fix.md"
DAY: Final[str] = "20261221"


def record_id(number: int, day: str = DAY) -> str:
    return f"DEF-{day}-{number:03d}"


def record(number: int = 1, **changes: object) -> dict[str, object]:
    """A record of the fixed form; `changes` replace or add keys."""
    fields: dict[str, object] = {
        "schema": 1,
        "id": record_id(number),
        "seen_on": "2026-12-20",
        "found": "IN_USE",
        "where": "上線版本的購物車頁",
        "what": "購物車裡沒有商品時，總金額那一格是空白，沒有寫 0",
        "introduced_by": LEAF_CART,
        "gate": "ACCEPTANCE_TESTS",
        "kind": "MISSING_VALUES",
        "missed_because": "驗收測試只放了有商品的購物車",
        "fixed_by": None,
    }
    fields.update(changes)
    return fields


def without(fields: dict[str, object], key: str) -> dict[str, object]:
    return {name: value for name, value in fields.items() if name != key}


def write_record(directory: Path, fields: dict[str, object], name: str | None = None) -> Path:
    """Write `fields` as a record file; its name is the id followed by .json unless `name` is given."""
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / (name if name is not None else f"{fields['id']}.json")
    path.write_bytes((json.dumps(fields, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    return path


@dataclass(frozen=True)
class Result:
    code: int
    stdout: str
    stderr: str

    @property
    def lines(self) -> list[str]:
        return self.stdout.splitlines()


def run(
    arguments: list[str], cwd: Path, ceiling: Path | None = None, added: dict[str, str] | None = None
) -> Result:
    """Run the script with `arguments` in `cwd`, with `added` set in the script's environment. `ceiling` sets
    GIT_CEILING_DIRECTORIES, which the script removes with every other GIT_ variable before it runs git
    (reference section 6), so a case that needs a folder outside every repository relies on the temporary
    folder of the test being outside one."""
    assert SCRIPT.is_file(), "the script does not exist"
    environment = {name: value for name, value in os.environ.items() if not name.startswith("GIT_")}
    if ceiling is not None:
        environment["GIT_CEILING_DIRECTORIES"] = str(ceiling)
    environment.update(added or {})
    completed = subprocess.run(
        [sys.executable, "-I", "-X", "utf8", str(SCRIPT), *arguments],
        cwd=cwd,
        env=environment,
        capture_output=True,
        timeout=300,
        check=False,
    )
    return Result(
        completed.returncode,
        completed.stdout.decode("utf-8", errors="backslashreplace").replace("\r\n", "\n"),
        completed.stderr.decode("utf-8", errors="backslashreplace").replace("\r\n", "\n"),
    )


def heads(lines: list[str]) -> list[str]:
    """Each red line without the reason that the reference leaves to the script."""
    cut: list[str] = []
    for line in lines:
        parts = line.split(": ")
        if line.startswith("VALUE_INVALID "):
            cut.append(": ".join(parts[:2]))
        elif line.startswith("RECORD_INVALID "):
            cut.append(parts[0])
        else:
            cut.append(line)
    return cut


def git(repository: Path, *arguments: str) -> None:
    environment = {name: value for name, value in os.environ.items() if not name.startswith("GIT_")}
    subprocess.run(
        ["git", "-c", "core.autocrlf=false", *arguments],
        cwd=repository,
        env=environment,
        capture_output=True,
        timeout=120,
        check=True,
    )


def leaf_text(state: str) -> str:
    return f"# a ticket\n\n| 欄位 | 內容 |\n| --- | --- |\n| 狀態 | {state} |\n| 環境 | `LOCAL` |\n"


def ticket_repository(root: Path, leaves: dict[str, str], untracked: dict[str, str] | None = None) -> Path:
    """A git repository whose index holds each of `leaves` (path to 狀態 cell); `untracked` are files only."""
    root.mkdir(parents=True, exist_ok=True)
    git(root, "init", "-q")
    for path, state in leaves.items():
        target = root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(leaf_text(state).encode("utf-8"))
        git(root, "add", "--", path)
    for path, state in (untracked or {}).items():
        target = root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(leaf_text(state).encode("utf-8"))
    return root


def count_lines(gates: dict[str, int], kinds: dict[str, int]) -> list[str]:
    """The GATE and KIND lines of `count` for the counts given; every other count is 0."""
    return [f"GATE {gate} records={gates.get(gate, 0)}" for gate in GATES] + [
        f"KIND {kind} records={kinds.get(kind, 0)}" for kind in KINDS
    ]


def can_read(path: Path) -> bool:
    """Whether this process can list the folder or read the file at `path`."""
    try:
        if path.is_dir():
            os.listdir(path)
        else:
            with open(path, "rb") as handle:
                handle.read(1)
    except OSError:
        return False
    return True


@contextmanager
def unreadable(path: Path) -> Iterator[None]:
    """Keep the file or folder at `path` from being read or listed while the block runs.

    On Windows this process holds the path open and shares it with no other reader; elsewhere its mode is
    000, which a superuser still reads. Where the path stays readable, the test skips with the reason.
    """
    if sys.platform == "win32":
        import _winapi

        folder = 0x02000000 if path.is_dir() else 0  # FILE_FLAG_BACKUP_SEMANTICS opens a folder
        try:
            handle = _winapi.CreateFile(str(path), _winapi.GENERIC_READ, 0, 0, _winapi.OPEN_EXISTING, folder, 0)
        except OSError:
            pytest.skip("this host cannot keep a file or folder from being read here")
        try:
            if can_read(path):
                pytest.skip("this host cannot keep a file or folder from being read here")
            yield
        finally:
            _winapi.CloseHandle(handle)
    else:
        mode = stat.S_IMODE(path.stat().st_mode)
        path.chmod(0)
        try:
            if can_read(path):
                pytest.skip("this host cannot keep a file or folder from being read here")
            yield
        finally:
            path.chmod(mode)
