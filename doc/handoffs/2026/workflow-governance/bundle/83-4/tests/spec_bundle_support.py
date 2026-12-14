"""Shared helpers of the spec bundle acceptance tests (ticket 83).

The tests call the two scripts only as command lines; nothing here imports them.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Final

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
# The one place that names where the scripts live; the next release moves them.
SCRIPTS: Final[Path] = REPO_ROOT / "unreleased" / "skills" / "johnny-project-takeover" / "scripts"
LINT: Final[Path] = SCRIPTS / "spec_bundle_lint.py"
RUNNER: Final[Path] = SCRIPTS / "spec_bundle_runner.py"
EVIDENCE_GATE: Final[Path] = REPO_ROOT / "skills" / "johnny-project-takeover" / "scripts" / "evidence_gate.py"
RECEIPT_CHECK: Final[Path] = REPO_ROOT / "doc" / "reviews" / "workflow-governance" / "evidence" / "48" / "receipt_check.py"
P9_TOOLS: Final[tuple[str, ...]] = (
    "skills/johnny-project-takeover/scripts/dispatch_lint.py",
    "skills/johnny-project-takeover/scripts/receipt_fence_check.py",
    "skills/johnny-project-takeover/scripts/index_pins.py",
)

RUN_ID: Final[str] = "t83"
BRANCH: Final[str] = "work"
LEAF: Final[str] = "tickets/83.md"
STEP_LINE: Final[re.Pattern[str]] = re.compile(
    r"(?P<id>[A-Z][A-Z0-9]*) exit=(?P<exit>[0-9]+)(?: expected=(?P<expected>[0-9]+))? capture=(?P<capture>.+)"
)
LINT_CODE: Final[re.Pattern[str]] = re.compile(r"([A-Z][A-Z_]+) ")
# The confirmation record of a bundle lies beside the bundle directory (reference section 6).
CONFIRMATION_SUFFIX: Final[str] = ".confirmation.json"

BOUNDARY_BLOCK: Final[str] = (
    "```johnny-boundary\n"
    "modify = config.txt\n"
    "create = tests/test_feature.py\n"
    "create = docs/notice.md\n"
    "create = feature.txt\n"
    "forbid = secret/\n"
    "```\n"
)
LEAF_TEXT: Final[str] = (
    "# 83 test ticket\n\n| 欄位 | 內容 |\n| --- | --- |\n| 狀態 | `PLANNED` |\n\n" + BOUNDARY_BLOCK
)
CONFIG_BASE: Final[bytes] = b"alpha\nbeta\ngamma\n"
CONFIG_EDITED: Final[bytes] = b"alpha\nbeta two\ngamma\n"
NOTICE: Final[bytes] = "Notice: 通知\n".encode("utf-8")
FEATURE_TEST: Final[bytes] = (
    b"from pathlib import Path\n\n\n"
    b"def test_feature_exists() -> None:\n"
    b"    assert (Path(__file__).resolve().parents[1] / \"feature.txt\").exists()\n"
)


@dataclass(frozen=True)
class Result:
    code: int
    stdout: str
    stderr: str

    @property
    def lines(self) -> list[str]:
        return self.stdout.splitlines()


@dataclass(frozen=True)
class Step:
    id: str
    exit: int
    expected: int | None
    capture: str


def run_script(script: Path, *args: str) -> Result:
    completed = subprocess.run(
        [sys.executable, "-I", "-X", "utf8", str(script), *args],
        capture_output=True,
        check=False,
    )
    return Result(
        completed.returncode,
        completed.stdout.decode("utf-8", errors="backslashreplace").replace("\r\n", "\n"),
        completed.stderr.decode("utf-8", errors="backslashreplace").replace("\r\n", "\n"),
    )


def lint(bundle: Path, *extra: str) -> Result:
    return run_script(LINT, str(bundle), *extra)


def runner(*args: str) -> Result:
    return run_script(RUNNER, *args)


def steps(result: Result) -> list[Step]:
    found: list[Step] = []
    for line in result.lines:
        matched = STEP_LINE.fullmatch(line)
        if matched is not None:
            expected = matched.group("expected")
            found.append(
                Step(
                    matched.group("id"),
                    int(matched.group("exit")),
                    None if expected is None else int(expected),
                    matched.group("capture"),
                )
            )
    return found


def lint_codes(result: Result) -> set[str]:
    codes: set[str] = set()
    for line in result.lines:
        if line in ("LINT PASS",) or line.startswith("LINT FAIL ("):
            continue
        matched = LINT_CODE.match(line)
        if matched is not None:
            codes.add(matched.group(1))
    return codes


def assert_lint_red(result: Result, code: str) -> None:
    assert result.code == 1, result.stdout + result.stderr
    assert lint_codes(result) == {code}, result.stdout
    defect_lines = [line for line in result.lines if LINT_CODE.match(line) and not line.startswith("LINT ")]
    assert result.lines[-1] == f"LINT FAIL ({len(defect_lines)})", result.stdout


def capture_lines(path: Path) -> list[str]:
    """The lines of a capture written by the runner, each without its line feed."""
    return path.read_bytes().decode("utf-8").split("\n")[:-1]


def same_path(printed: str, expected: Path) -> bool:
    return Path(printed).resolve() == expected.resolve()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git_env() -> dict[str, str]:
    env = dict(os.environ)
    env.update(
        {
            "GIT_AUTHOR_NAME": "spec-bundle-test",
            "GIT_AUTHOR_EMAIL": "",
            "GIT_COMMITTER_NAME": "spec-bundle-test",
            "GIT_COMMITTER_EMAIL": "",
        }
    )
    return env


def git(repo: Path, *args: str) -> str:
    completed = subprocess.run(
        ["git", "-c", "core.autocrlf=false", "-c", "user.useConfigOnly=false", "-c", "commit.gpgsign=false", *args],
        cwd=repo,
        env=git_env(),
        capture_output=True,
        check=True,
    )
    return completed.stdout.decode("utf-8").strip()


def commit_all(repo: Path, message: str) -> str:
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "--allow-empty", "-m", message)
    return git(repo, "rev-parse", "HEAD")


def obj(value: object) -> dict[str, object]:
    assert isinstance(value, dict)
    return value


def items(value: object) -> list[object]:
    assert isinstance(value, list)
    return value


def entry(manifest: dict[str, object], key: str, index: int) -> dict[str, object]:
    return obj(items(manifest[key])[index])


def write_manifest(bundle: Path, manifest: dict[str, object]) -> bytes:
    data = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    (bundle / "manifest.json").write_bytes(data)
    return data


def cell(
    cell_id: str,
    group: str,
    argv: list[str],
    *,
    cwd: str = "worktree",
    expect_exit: int | None = 0,
    host_lock: bool = False,
) -> dict[str, object]:
    return {
        "id": cell_id,
        "group": group,
        "argv": list(argv),
        "cwd": cwd,
        "expect_exit": expect_exit,
        "capture": f"{cell_id}.txt",
        "host_lock": host_lock,
    }


def build_bundle(
    bundle: Path,
    *,
    base: str,
    cells: list[dict[str, object]],
    test_body: bytes = FEATURE_TEST,
    old: bytes = b"beta\n",
    new: bytes = b"beta two\n",
    schema: int = 1,
    pass_at_base: list[str] | None = None,
    mutations: list[dict[str, object]] | None = None,
    extra_tests: dict[str, bytes] | None = None,
) -> dict[str, object]:
    """A bundle with one acceptance test, one whole-file data file and one exact edit.

    Schema 2 adds the keys `pass_at_base` and `mutations`; `extra_tests` adds test files, each installed
    at the path it has in the bundle.
    """
    files = {
        "tests/test_feature.py": test_body,
        "data/notice.md": NOTICE,
        "data/config.old": old,
        "data/config.new": new,
        **(extra_tests or {}),
    }
    for relative, data in files.items():
        target = bundle / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    manifest: dict[str, object] = {
        "schema_version": 1,
        "ticket": {"leaf": LEAF, "revision": 1},
        "base": base,
        "branch": BRANCH,
        "seat": {"profile": "implementation-standard", "model": "model-a", "effort": "high"},
        "owner_words": [
            {"date": "2026-12-03", "source": "doc/requirement.md", "row": "Owner decision 2026-12-03", "quote": "1B"}
        ],
        "tests": [
            {
                "file": "tests/test_feature.py",
                "sha256": sha256_bytes(test_body),
                "install_to": "tests/test_feature.py",
            }
        ],
        "data": [{"file": "data/notice.md", "sha256": sha256_bytes(NOTICE), "install_to": "docs/notice.md"}],
        "edits": [
            {
                "target": "config.txt",
                "old": "data/config.old",
                "old_sha256": sha256_bytes(old),
                "new": "data/config.new",
                "new_sha256": sha256_bytes(new),
            }
        ],
        "cells": cells,
    }
    for relative, data in (extra_tests or {}).items():
        items(manifest["tests"]).append({"file": relative, "sha256": sha256_bytes(data), "install_to": relative})
    if schema != 1:
        manifest["schema_version"] = schema
        manifest["pass_at_base"] = list(pass_at_base or [])
        manifest["mutations"] = list(mutations or [])
    write_manifest(bundle, manifest)
    return manifest


def confirmation_path(bundle: Path) -> Path:
    return bundle.parent / (bundle.name + CONFIRMATION_SUFFIX)


def confirmation(digest: str) -> dict[str, object]:
    """A valid confirmation record naming the manifest digest `digest`."""
    return {
        "schema_version": 1,
        "manifest_sha256": digest,
        "owner_answer": {
            "date": "2026-12-11",
            "source": "doc/requirement.md",
            "row": "Owner decision 2026-12-11 (read-back)",
            "quote": "派",
        },
    }


def write_confirmation(bundle: Path, record: dict[str, object] | None = None) -> Path:
    """Write the record beside the bundle; by default one that matches the manifest as it is now."""
    if record is None:
        record = confirmation(sha256_bytes((bundle / "manifest.json").read_bytes()))
    path = confirmation_path(bundle)
    path.write_bytes((json.dumps(record, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    return path


def mutation(mutation_id: str, test: str, change: str, *, test_file: str = "tests/test_feature.py") -> dict[str, object]:
    return {"id": mutation_id, "test_file": test_file, "test": test, "change": change}


@dataclass(frozen=True)
class Project:
    repo: Path
    bundle: Path
    out: Path
    scratch: Path
    base: str

    def common(self) -> list[str]:
        return ["--bundle", str(self.bundle), "--worktree", str(self.repo), "--out", str(self.out)]

    def clones(self) -> list[str]:
        return ["--scratch", str(self.scratch), "--run-id", RUN_ID]


def make_project(
    tmp_path: Path,
    *,
    cells: list[dict[str, object]] | None = None,
    test_body: bytes = FEATURE_TEST,
    old: bytes = b"beta\n",
    extra_files: dict[str, bytes] | None = None,
    confirmed: bool = True,
    schema: int = 1,
    pass_at_base: list[str] | None = None,
    mutations: list[dict[str, object]] | None = None,
    extra_tests: dict[str, bytes] | None = None,
) -> Project:
    """A git repository on branch `work` at its base commit, and a bundle outside it.

    Unless `confirmed` is False, the bundle's confirmation record is written beside it.
    """
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-q")
    git(repo, "checkout", "-q", "-b", BRANCH)
    (repo / "tickets").mkdir()
    (repo / LEAF).write_bytes(LEAF_TEXT.encode("utf-8"))
    (repo / "config.txt").write_bytes(CONFIG_BASE)
    for relative, data in (extra_files or {}).items():
        target = repo / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    base = commit_all(repo, "base")
    bundle = tmp_path / "bundle"
    bundle.mkdir()
    build_bundle(
        bundle,
        base=base,
        cells=cells if cells is not None else [],
        test_body=test_body,
        old=old,
        schema=schema,
        pass_at_base=pass_at_base,
        mutations=mutations,
        extra_tests=extra_tests,
    )
    if confirmed:
        write_confirmation(bundle)
    out = tmp_path / "out"
    scratch = tmp_path / "scratch"
    scratch.mkdir()
    return Project(repo, bundle, out, scratch, base)


def python_cell(cell_id: str, group: str, code: str, *args: str, **options: object) -> dict[str, object]:
    built = cell(cell_id, group, ["{python}", "-c", code, *args])
    for key, value in options.items():
        built[key] = value
    return built


# ----------------------------------------------------------------------------- revision09: schema 3 and a chosen environment

# The variable a test bundle of schema 3 names for the seat's effort; no host sets it.
EFFORT_VARIABLE: Final[str] = "T83_SEAT_EFFORT"
NOT_BUILT: Final[str] = "這次不做讀回產生器。"


def runner_environment(changes: dict[str, str | None]) -> dict[str, str]:
    """This process's environment with each name of `changes` set to its value, or removed for None."""
    env = dict(os.environ)
    for name, value in changes.items():
        if value is None:
            env.pop(name, None)
        else:
            env[name] = value
    return env


def runner_with(changes: dict[str, str | None], *args: str) -> Result:
    """The runner as a command line, in this process's environment with `changes` applied."""
    completed = subprocess.run(
        [sys.executable, "-I", "-X", "utf8", str(RUNNER), *args],
        capture_output=True,
        check=False,
        env=runner_environment(changes),
    )
    return Result(
        completed.returncode,
        completed.stdout.decode("utf-8", errors="backslashreplace").replace("\r\n", "\n"),
        completed.stderr.decode("utf-8", errors="backslashreplace").replace("\r\n", "\n"),
    )


def read_manifest(bundle: Path) -> dict[str, object]:
    loaded: object = json.loads((bundle / "manifest.json").read_bytes().decode("utf-8"))
    return obj(loaded)


def to_schema_three(
    project: Project,
    sentences: dict[str, str],
    *,
    not_built: list[str] | None = None,
    language: str = "zh-Hant",
    effort_variable: str | None = None,
    confirmed: bool = True,
) -> dict[str, object]:
    """Turn the project's schema 2 bundle into schema 3, with one sentence per case of `sentences`.

    The confirmation record is written again for the new manifest unless `confirmed` is False.
    """
    manifest = read_manifest(project.bundle)
    manifest["schema_version"] = 3
    obj(manifest["seat"])["effort_variable"] = effort_variable
    manifest["sentences"] = [{"case": case, "text": text} for case, text in sentences.items()]
    manifest["not_built"] = list(not_built if not_built is not None else [NOT_BUILT])
    manifest["sentence_language"] = language
    write_manifest(project.bundle, manifest)
    if confirmed:
        write_confirmation(project.bundle)
    return manifest
