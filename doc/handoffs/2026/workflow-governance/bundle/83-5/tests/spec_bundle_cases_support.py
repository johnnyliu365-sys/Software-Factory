"""Ticket 83 revision11 acceptance helper: the project's list of cases to test and a bundle's answers to it.

The contract is section 7 of the reference, installed whole from the bundle to
doc/handoffs/2026/workflow-governance/release-edits/83/spec-bundle.md. Until the next release the new lint
waits beside it, outside the plugin's payload, and every test reaches it through the one constant NEW_LINT.
The lint is run as a command line on bundles and git repositories that the tests write; nothing of it is
imported. The bundles are built with the helper of ticket 83's other acceptance tests.
"""

from __future__ import annotations

import json
import shutil
from pathlib import Path
from typing import Final

from spec_bundle_support import (
    BRANCH,
    FEATURE_TEST,
    Result,
    build_bundle,
    cell,
    commit_all,
    git,
    obj,
    read_manifest,
    run_script,
    sha256_bytes,
    write_manifest,
)

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
RELEASE_EDITS: Final[Path] = REPO_ROOT / "doc" / "handoffs" / "2026" / "workflow-governance" / "release-edits" / "83"
NEW_LINT: Final[Path] = RELEASE_EDITS / "spec_bundle_lint.py"
PUBLISHED_LINT: Final[Path] = REPO_ROOT / "skills" / "johnny-project-takeover" / "scripts" / "spec_bundle_lint.py"
COMMITTED_BUNDLES: Final[Path] = REPO_ROOT / "doc" / "handoffs"

LIST_PATH: Final[str] = "modules/tickets/CASES.md"
BUNDLE_PLACE: Final[str] = "doc/handoffs/2026/feature/bundle/7-1"
HEADER: Final[str] = "| id | state | case | closed because |\n| --- | --- | --- | --- |\n"

NEW_CASE: Final[str] = "tests/test_feature.py::test_feature_exists"
KEPT_CASE: Final[str] = "tests/test_feature.py::test_config_is_kept"
TWO_CASES: Final[bytes] = FEATURE_TEST + (
    b"\n\n"
    b"def test_config_is_kept() -> None:\n"
    b"    assert (Path(__file__).resolve().parents[1] / \"config.txt\").exists()\n"
)
SENTENCE: Final[str] = "做好之後，專案裡會有 feature.txt 這個檔案。"
NOT_BUILT: Final[str] = "這次不做讀回。"
REASON: Final[str] = "這張票沒有畫面，所以不會有超過一個畫面的筆數。"

Row = tuple[str, str, str, str]


def new_lint(bundle: Path, *extra: str) -> Result:
    """The new lint as a command line; every case fails at the base, where it does not exist yet."""
    assert NEW_LINT.is_file(), f"the new lint does not exist: {NEW_LINT}"
    return run_script(NEW_LINT, str(bundle), *extra)


def published_lint(bundle: Path, *extra: str) -> Result:
    return run_script(PUBLISHED_LINT, str(bundle), *extra)


def list_bytes(*rows: Row, header: str = HEADER, prose: str = "# 要測的情況\n\n") -> bytes:
    """A list in the form of reference section 7.1: free text, the header, the rule and one line per row."""
    lines = [prose, header]
    for row in rows:
        lines.append("| " + " | ".join(row) + " |\n")
    return "".join(lines).encode("utf-8")


def open_row(number: int, case: str = "數量超過一個畫面能顯示的筆數") -> Row:
    return (f"C{number}", "open", case, "")


def closed_row(number: int, case: str = "同一個動作連做兩次", reason: str = "這個專案已沒有可重複送出的動作") -> Row:
    return (f"C{number}", "closed", case, reason)


def make_repo(root: Path, listed: bytes | None) -> tuple[Path, str]:
    """A git repository whose base commit holds the list `listed` at its place, or no list for None."""
    repo = root / "project"
    repo.mkdir(parents=True)
    git(repo, "init", "-q")
    git(repo, "checkout", "-q", "-b", BRANCH)
    (repo / "README.md").write_bytes(b"project\n")
    if listed is not None:
        target = repo / LIST_PATH
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(listed)
    return repo, commit_all(repo, "base")


def commit_list(repo: Path, listed: bytes) -> str:
    """A later commit whose list is `listed`."""
    target = repo / LIST_PATH
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(listed)
    return commit_all(repo, "list")


def answer(row: str, *covering: str, reason: str | None = None) -> dict[str, object]:
    if reason is not None:
        return {"row": row, "does_not_apply": reason}
    return {"row": row, "covered_by": list(covering)}


def cases_key(listed: bytes, *answers: dict[str, object]) -> dict[str, object]:
    return {"list_sha256": sha256_bytes(listed), "answers": list(answers)}


def make_bundle(
    directory: Path,
    base: str,
    cases: dict[str, object] | None = None,
    *,
    schema: int = 3,
) -> dict[str, object]:
    """A bundle that passes the lint of the published version: one new case with its sentence and one kept case.

    Schema 3 is written with the key `cases` when `cases` is given; schema 2 and 1 hold no sentence.
    """
    directory.mkdir(parents=True, exist_ok=True)
    cells = [cell("P1", "tests", ["{python}", "-m", "pytest", "tests/test_feature.py", "-q"])]
    manifest = build_bundle(
        directory,
        base=base,
        cells=cells,
        test_body=TWO_CASES,
        schema=2 if schema == 3 else schema,
        pass_at_base=[KEPT_CASE] if schema != 1 else None,
    )
    if schema == 3:
        manifest["schema_version"] = 3
        obj(manifest["seat"])["effort_variable"] = None
        manifest["sentences"] = [{"case": NEW_CASE, "text": SENTENCE}]
        manifest["not_built"] = [NOT_BUILT]
        manifest["sentence_language"] = "zh-Hant"
        if cases is not None:
            manifest["cases"] = cases
    write_manifest(directory, manifest)
    return manifest


def bundle_in(repo: Path) -> Path:
    return repo / BUNDLE_PLACE


def rewrite(bundle: Path, **values: object) -> dict[str, object]:
    """The bundle's manifest with each top-level key of `values` set, written back."""
    manifest = read_manifest(bundle)
    manifest.update(values)
    write_manifest(bundle, manifest)
    return manifest


def defect_lines(result: Result) -> list[str]:
    return [line for line in result.lines if line != "LINT PASS" and not line.startswith("LINT FAIL (")]


def assert_pass(result: Result) -> None:
    assert result.code == 0, result.stdout + result.stderr
    assert result.lines == ["LINT PASS"], result.stdout


def assert_only(result: Result, *lines: str) -> None:
    """Exactly these defect lines, in this order, then `LINT FAIL (<n>)` and exit 1."""
    assert result.code == 1, result.stdout + result.stderr
    assert result.lines == [*lines, f"LINT FAIL ({len(lines)})"], result.stdout


def assert_one(result: Result, code: str, where: str) -> str:
    """Exactly one defect line, of `code` at `where`; its detail is returned."""
    assert result.code == 1, result.stdout + result.stderr
    found = defect_lines(result)
    assert len(found) == 1, result.stdout
    assert result.lines[-1] == "LINT FAIL (1)", result.stdout
    head = f"{code} {where}: "
    assert found[0].startswith(head), result.stdout
    return found[0][len(head) :]


def unanswered(row: str) -> str:
    return (
        f"CASES_UNANSWERED {row}: the open row {row} of the list at the base has no answer; to fix: answer it in"
        " cases.answers with covered_by, the cases that test it, or with does_not_apply, why it does not apply"
    )


def committed_bundles() -> list[Path]:
    """Every bundle directory committed under doc/handoffs of this repository without the key `cases`, in path order.

    A bundle with the key answers this repository's own list by that list's sha256, so it is not a bundle of a
    project without a list, and its answers do not answer the list that a test turns on.
    """
    found: list[Path] = []
    for manifest in sorted(COMMITTED_BUNDLES.glob("*/*/bundle/*/manifest.json")):
        if "cases" not in obj(json.loads(manifest.read_bytes().decode("utf-8"))):
            found.append(manifest.parent)
    return found


def copy_filled(source: Path, target: Path, base: str) -> None:
    """A copy of a committed bundle whose `base` and `branch` are filled, every other byte kept."""
    shutil.copytree(source, target)
    manifest = obj(json.loads((target / "manifest.json").read_bytes().decode("utf-8")))
    manifest["base"] = base
    manifest["branch"] = BRANCH
    write_manifest(target, manifest)
