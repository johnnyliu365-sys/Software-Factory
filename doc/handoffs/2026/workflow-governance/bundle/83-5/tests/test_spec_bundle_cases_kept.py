"""Ticket 83 revision11 acceptance: what the list of cases leaves as it was (reference sections 7.3 and 7.5).

A project without a list is refused nothing new: the new lint gives the lines of the published lint, the
lint cases of ticket 83 pass against it, and every bundle committed in this repository without the key `cases`
passes it once its `base` and `branch` are filled. The kept edits that the next release applies still find their old texts.
"""

from __future__ import annotations

import subprocess
import sys
from collections.abc import Callable
from pathlib import Path

import pytest

from spec_bundle_cases_support import (
    NEW_LINT,
    REPO_ROOT,
    RELEASE_EDITS,
    assert_only,
    bundle_in,
    committed_bundles,
    copy_filled,
    list_bytes,
    make_bundle,
    make_repo,
    new_lint,
    open_row,
    published_lint,
    unanswered,
)
from spec_bundle_support import entry, read_manifest, write_manifest

PATCHED_RUN = (
    "import pathlib, sys\n"
    "sys.path.insert(0, 'tests')\n"
    "import spec_bundle_support\n"
    "spec_bundle_support.LINT = pathlib.Path(sys.argv[1])\n"
    "import pytest\n"
    "raise SystemExit(pytest.main(['-q', '-p', 'no:cacheprovider', '--color=no', *sys.argv[2:]]))\n"
)


def test_the_lint_cases_of_ticket_83_pass_against_the_new_lint() -> None:
    assert NEW_LINT.is_file(), f"the new lint does not exist: {NEW_LINT}"
    completed = subprocess.run(
        [
            sys.executable,
            "-X",
            "utf8",
            "-c",
            PATCHED_RUN,
            str(NEW_LINT),
            "tests/test_spec_bundle_lint.py",
            "tests/test_spec_bundle_sentences.py",
        ],
        cwd=REPO_ROOT,
        capture_output=True,
        check=False,
    )
    output = completed.stdout.decode("utf-8", errors="backslashreplace")
    assert completed.returncode == 0, output
    assert " passed" in output and " failed" not in output, output


def _schema_three(bundle: Path, base: str) -> None:
    make_bundle(bundle, base)


def _schema_two(bundle: Path, base: str) -> None:
    make_bundle(bundle, base, schema=2)


def _schema_one(bundle: Path, base: str) -> None:
    make_bundle(bundle, base, schema=1)


def _defects(bundle: Path, base: str) -> None:
    make_bundle(bundle, base)
    manifest = read_manifest(bundle)
    entry(manifest, "sentences", 0)["text"] = "一 | 二"
    manifest["branch"] = "work/"
    write_manifest(bundle, manifest)


BUNDLES: list[tuple[str, Callable[[Path, str], None]]] = [
    ("schema-3", _schema_three),
    ("schema-2", _schema_two),
    ("schema-1", _schema_one),
    ("defects", _defects),
]


@pytest.mark.parametrize("build", [build for _, build in BUNDLES], ids=[name for name, _ in BUNDLES])
def test_a_bundle_in_a_project_without_a_list_gets_the_lines_of_the_published_lint(
    tmp_path: Path, build: Callable[[Path, str], None]
) -> None:
    repo, base = make_repo(tmp_path, None)
    bundle = bundle_in(repo)
    build(bundle, base)
    new = new_lint(bundle)
    published = published_lint(bundle)
    assert (new.code, new.stdout) == (published.code, published.stdout), new.stdout + new.stderr


def test_every_committed_bundle_passes_once_filled_in_a_project_without_a_list(tmp_path: Path) -> None:
    assert NEW_LINT.is_file(), f"the new lint does not exist: {NEW_LINT}"
    found = committed_bundles()
    assert found, "no committed bundle was found"
    repo, base = make_repo(tmp_path, None)
    for source in found:
        target = repo / "doc" / "handoffs" / "2026" / "workflow-governance" / "bundle" / source.name
        copy_filled(source, target, base)
        result = new_lint(target)
        assert result.lines == ["LINT PASS"], f"{source.name}: {result.stdout}{result.stderr}"


def test_every_committed_bundle_is_asked_the_open_row_of_a_list_that_the_project_turns_on(tmp_path: Path) -> None:
    assert NEW_LINT.is_file(), f"the new lint does not exist: {NEW_LINT}"
    repo, base = make_repo(tmp_path, list_bytes(open_row(1)))
    for source in committed_bundles():
        target = repo / "doc" / "handoffs" / "2026" / "workflow-governance" / "bundle" / source.name
        copy_filled(source, target, base)
        assert_only(new_lint(target), unanswered("C1"))


KEPT_EDITS: list[tuple[str, str]] = [
    ("agents-sources", "AGENTS.md"),
    ("scripts-readme-lint", "skills/johnny-project-takeover/scripts/README.md"),
]


@pytest.mark.parametrize(("name", "target"), KEPT_EDITS, ids=[name for name, _ in KEPT_EDITS])
def test_each_kept_edit_finds_its_old_text_once_in_its_published_target(name: str, target: str) -> None:
    old = (RELEASE_EDITS / f"{name}.old").read_bytes()
    new = (RELEASE_EDITS / f"{name}.new").read_bytes()
    assert old != new
    assert (REPO_ROOT / target).read_bytes().count(old) == 1, target


def test_the_new_reference_states_the_list_its_header_and_every_new_line() -> None:
    reference = (RELEASE_EDITS / "spec-bundle.md").read_text(encoding="utf-8")
    assert "modules/tickets/CASES.md" in reference
    assert "| id | state | case | closed because |" in reference
    for code in (
        "CASES_LIST_UNREADABLE",
        "CASES_LIST_MISMATCH",
        "CASES_UNANSWERED",
        "CASES_ROW_UNKNOWN",
        "CASES_REASON_MISSING",
        "CASES_CASE_UNKNOWN",
    ):
        assert f"`{code}`" in reference, code
