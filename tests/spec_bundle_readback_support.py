"""Shared helpers of the read-back acceptance tests (ticket 85).

The tests call the read-back script, the lint and the runner only as command lines; nothing here imports them.
A test project is a git repository on branch `work` whose base commit holds one ticket leaf, and a bundle
of schema 3 outside it, so that the confirmation record beside the bundle is outside the repository too.
"""

from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Final

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
# The one place that names where the scripts live; the next release moves them.
SCRIPTS: Final[Path] = REPO_ROOT / "unreleased" / "skills" / "johnny-project-takeover" / "scripts"
READBACK: Final[Path] = SCRIPTS / "spec_bundle_readback.py"
LINT: Final[Path] = SCRIPTS / "spec_bundle_lint.py"
RUNNER: Final[Path] = SCRIPTS / "spec_bundle_runner.py"

BRANCH: Final[str] = "work"
LEAF: Final[str] = "tickets/85-sample.md"
TEST_FILE: Final[str] = "tests/test_feature.py"
CASE_ONE: Final[str] = "tests/test_feature.py::test_one"
CASE_TWO: Final[str] = "tests/test_feature.py::test_two"
CASE_THREE: Final[str] = "tests/test_feature.py::test_three"
FEATURE_TEST: Final[bytes] = (
    b"def test_one() -> None:\n    assert False\n\n\n"
    b"def test_two() -> None:\n    assert False\n\n\n"
    b"def test_three() -> None:\n    assert False\n"
)
SOURCE: Final[str] = "doc/requirement.md"
EFFORT_VARIABLE: Final[str] = "T85_SEAT_EFFORT"

PLANNED: Final[str] = "`PLANNED`"
INTEGRATION: Final[str] = "0123456789abcdef0123456789abcdef01234567"
REASON: Final[str] = "the sample gains a second line, as the owner asked on 2026-12-16"
REOPENED: Final[str] = f"`PLANNED`; reopened from `INTEGRATED` at `{INTEGRATION}`; reason: {REASON}"

# The bundle of the second reopening of ticket 83: frozen, schema 3, with its confirmation record beside it.
BUNDLE_83_4: Final[Path] = REPO_ROOT / "doc" / "handoffs" / "2026" / "workflow-governance" / "bundle" / "83-4"
RECORD_83_4: Final[Path] = BUNDLE_83_4.parent / "83-4.confirmation.json"


@dataclass(frozen=True)
class Result:
    code: int
    raw: bytes
    stderr: str

    @property
    def stdout(self) -> str:
        return self.raw.decode("utf-8", errors="backslashreplace").replace("\r\n", "\n")

    @property
    def lines(self) -> list[str]:
        return self.stdout.splitlines()

    def explain(self) -> str:
        return self.stdout + self.stderr


def run(argv: list[str], env: dict[str, str] | None = None) -> Result:
    completed = subprocess.run(argv, capture_output=True, check=False, env=env)
    return Result(
        completed.returncode,
        completed.stdout,
        completed.stderr.decode("utf-8", errors="backslashreplace").replace("\r\n", "\n"),
    )


def readback(*args: str) -> Result:
    """The read-back script as a command line, isolated and in UTF-8 mode, as the runner starts a script."""
    assert READBACK.is_file(), "the script does not exist"
    return run([sys.executable, "-I", "-X", "utf8", str(READBACK), *args])


def readback_on_a_legacy_console(*args: str) -> Result:
    """The script started without -I and -X utf8, with an ASCII standard output and UTF-8 mode off."""
    assert READBACK.is_file(), "the script does not exist"
    env = dict(os.environ)
    env["PYTHONIOENCODING"] = "ascii"
    env["PYTHONUTF8"] = "0"
    return run([sys.executable, str(READBACK), *args], env)


def runner(*args: str) -> Result:
    return run([sys.executable, "-I", "-X", "utf8", str(RUNNER), *args])


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git_env() -> dict[str, str]:
    env = dict(os.environ)
    env.update(
        {
            "GIT_AUTHOR_NAME": "read-back-test",
            "GIT_AUTHOR_EMAIL": "",
            "GIT_COMMITTER_NAME": "read-back-test",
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


def text(value: object) -> str:
    assert isinstance(value, str)
    return value


def leaf_text(state_cell: str) -> str:
    """A ticket leaf whose 狀態 row holds `state_cell`."""
    return (
        "# 85 sample ticket\n\n"
        "| 欄位 | 內容 |\n"
        "| --- | --- |\n"
        "| 對應規格 ID | sample |\n"
        f"| 狀態 | {state_cell} |\n"
        "| 環境 | `LOCAL` |\n"
    )


def requirement_text() -> str:
    """The source file that records the owner's answers, with two rows."""
    return (
        "# Sample requirement\n\n"
        "| Decision | Content |\n"
        "| --- | --- |\n"
        '| Owner decisions 2026-12-11 ("AAA") | The owner answered "AAA". |\n'
        '| Owner decisions 2026-12-16 (the read-back of the sample, "1A") | The owner answered "1A". |\n'
    )


ROW_ANSWER: Final[str] = 'Owner decisions 2026-12-16 (the read-back of the sample, "1A")'


def owner_word(date: str, row: str, quote: str) -> dict[str, object]:
    return {"date": date, "source": SOURCE, "row": row, "quote": quote}


def default_words() -> list[dict[str, object]]:
    return [
        owner_word("2026-12-11", 'Owner decisions 2026-12-11 ("AAA")', "AAA"),
        owner_word("2026-12-16", ROW_ANSWER, "1A"),
    ]


def default_sentences() -> list[dict[str, object]]:
    """One sentence per case, in an order that is not the order of the cases' names."""
    return [
        {"case": CASE_TWO, "text": "第二個測試通過時，你會看到第二件事做好了。"},
        {"case": CASE_ONE, "text": "第一個測試通過時，你會看到第一件事做好了。"},
        {"case": CASE_THREE, "text": "第三個測試通過時，你會看到第三件事做好了。"},
    ]


def default_not_built() -> list[str]:
    return ["這次不做第四件事。", "這次不發布新版本。"]


def english_sentences() -> list[dict[str, object]]:
    """The sentences of a bundle whose sentence_language is en, in the same order as the default ones."""
    return [
        {"case": CASE_TWO, "text": "When the second test passes, you see that the second thing is done."},
        {"case": CASE_ONE, "text": "When the first test passes, you see that the first thing is done."},
        {"case": CASE_THREE, "text": "When the third test passes, you see that the third thing is done."},
    ]


def english_not_built() -> list[str]:
    return ["The fourth thing is not done.", "No new version is published."]


@dataclass(frozen=True)
class Project:
    tmp: Path
    repo: Path
    bundle: Path
    base: str

    @property
    def manifest_path(self) -> Path:
        return self.bundle / "manifest.json"

    @property
    def record_path(self) -> Path:
        return self.bundle.parent / (self.bundle.name + ".confirmation.json")

    def digest(self) -> str:
        return sha256_bytes(self.manifest_path.read_bytes())

    def show_args(self, out: Path) -> list[str]:
        return ["show", "--bundle", str(self.bundle), "--repo", str(self.repo), "--out", str(out)]


def write_manifest(bundle: Path, manifest: dict[str, object]) -> bytes:
    data = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    (bundle / "manifest.json").write_bytes(data)
    return data


def read_manifest(bundle: Path) -> dict[str, object]:
    loaded: object = json.loads((bundle / "manifest.json").read_bytes().decode("utf-8"))
    return obj(loaded)


def manifest_for(
    base: str,
    *,
    words: list[dict[str, object]] | None = None,
    sentences: list[dict[str, object]] | None = None,
    not_built: list[str] | None = None,
    effort_variable: str | None = None,
    revision: int = 2,
    language: str = "zh-Hant",
) -> dict[str, object]:
    """A schema 3 manifest that the lint passes: one acceptance test file, no data, no edit and no cell."""
    return {
        "schema_version": 3,
        "ticket": {"leaf": LEAF, "revision": revision},
        "base": base,
        "branch": BRANCH,
        "seat": {
            "profile": "implementation-standard",
            "model": "model-a",
            "effort": "high",
            "effort_variable": effort_variable,
        },
        "owner_words": list(words if words is not None else default_words()),
        "tests": [{"file": TEST_FILE, "sha256": sha256_bytes(FEATURE_TEST), "install_to": TEST_FILE}],
        "data": [],
        "edits": [],
        "cells": [],
        "pass_at_base": [],
        "mutations": [],
        "sentences": list(sentences if sentences is not None else default_sentences()),
        "not_built": list(not_built if not_built is not None else default_not_built()),
        "sentence_language": language,
    }


def make_project(
    tmp_path: Path,
    *,
    state_cell: str = PLANNED,
    words: list[dict[str, object]] | None = None,
    sentences: list[dict[str, object]] | None = None,
    not_built: list[str] | None = None,
    effort_variable: str | None = None,
    language: str = "zh-Hant",
) -> Project:
    """A repository at its base commit (the leaf and the requirement file), and a schema 3 bundle beside it.

    With `language` "en" and no sentences or entries given, the bundle's texts are the English ones.
    """
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-q")
    git(repo, "checkout", "-q", "-b", BRANCH)
    (repo / "tickets").mkdir()
    (repo / LEAF).write_bytes(leaf_text(state_cell).encode("utf-8"))
    (repo / "doc").mkdir()
    (repo / SOURCE).write_bytes(requirement_text().encode("utf-8"))
    base = commit_all(repo, "base")
    bundle = tmp_path / "bundle"
    (bundle / "tests").mkdir(parents=True)
    (bundle / TEST_FILE).write_bytes(FEATURE_TEST)
    if language == "en":
        sentences = sentences if sentences is not None else english_sentences()
        not_built = not_built if not_built is not None else english_not_built()
    write_manifest(
        bundle,
        manifest_for(
            base,
            words=words,
            sentences=sentences,
            not_built=not_built,
            effort_variable=effort_variable,
            language=language,
        ),
    )
    return Project(tmp_path, repo, bundle, base)


def write_answer(path: Path, quote: str) -> Path:
    path.write_bytes(quote.encode("utf-8"))
    return path


def record_args(
    project: Project,
    read_back: Path,
    answer: Path,
    *,
    date: str = "2026-12-16",
    source: str = SOURCE,
    row: str = ROW_ANSWER,
) -> list[str]:
    return [
        "record",
        "--bundle",
        str(project.bundle),
        "--repo",
        str(project.repo),
        "--read-back",
        str(read_back),
        "--answer",
        str(answer),
        "--date",
        date,
        "--source",
        source,
        "--row",
        row,
    ]


def show_ok(project: Project, out: Path) -> bytes:
    """Make the read-back of the project's bundle; it must be written."""
    result = readback(*project.show_args(out))
    assert result.code == 0, result.explain()
    return out.read_bytes()


def table_rows(read_back: bytes, prefix: str) -> list[list[str]]:
    """The cells of each table row of the read-back whose first cell starts with `prefix` (W, S or N)."""
    rows: list[list[str]] = []
    for line in read_back.decode("utf-8").split("\n"):
        if line.startswith(f"| {prefix}") and line.endswith(" |"):
            rows.append(line[2:-2].split(" | "))
    return rows


def header_value(read_back: bytes, label: str) -> str:
    """The value of the header line `- <label>: <value>` of the read-back."""
    head = f"- {label}: "
    for line in read_back.decode("utf-8").split("\n"):
        if line.startswith(head):
            return line[len(head) :]
    raise AssertionError(f"the read-back has no line {head!r}")
