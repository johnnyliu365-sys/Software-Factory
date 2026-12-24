"""Ticket 83 revision13 acceptance: what the walked path leaves as it was (reference sections 8.2 and 8.7).

The new runner keeps every behaviour of the published one, a bundle that names no walk is told so and passes,
the kept edit of the runner's section of the scripts README finds its old text, and the new reference states the
key, the record and every new line.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from spec_bundle_cases_support import NEW_LINT, RELEASE_EDITS, REPO_ROOT, committed_bundles, copy_filled, make_repo
from spec_bundle_support import RUN_ID
from spec_bundle_walk_support import NEW_RUNNER, new_runner, walk_lines

PATCHED_RUN = (
    "import pathlib, sys\n"
    "sys.path.insert(0, 'tests')\n"
    "import spec_bundle_support\n"
    "spec_bundle_support.RUNNER = pathlib.Path(sys.argv[1])\n"
    "spec_bundle_support.LINT = pathlib.Path(sys.argv[2])\n"
    "import pytest\n"
    "raise SystemExit(pytest.main(['-q', '-p', 'no:cacheprovider', '--color=no', *sys.argv[3:]]))\n"
)
RUNNER_TESTS = (
    "tests/test_spec_bundle_runner.py",
    "tests/test_spec_bundle_red.py",
    "tests/test_spec_bundle_mutate.py",
    "tests/test_spec_bundle_receipt.py",
    "tests/test_spec_bundle_confirmation.py",
    "tests/test_spec_bundle_seat.py",
    "tests/test_spec_bundle_contract.py",
    "tests/test_spec_bundle_notes.py",
    "tests/test_spec_bundle_reading.py",
    "tests/test_spec_bundle_written_in.py",
)


def test_the_runner_cases_of_ticket_83_pass_against_the_new_runner() -> None:
    assert NEW_RUNNER.is_file(), f"the new runner does not exist: {NEW_RUNNER}"
    completed = subprocess.run(
        [sys.executable, "-X", "utf8", "-c", PATCHED_RUN, str(NEW_RUNNER), str(NEW_LINT), *RUNNER_TESTS],
        cwd=REPO_ROOT,
        capture_output=True,
        check=False,
    )
    output = completed.stdout.decode("utf-8", errors="backslashreplace")
    assert completed.returncode == 0, output
    assert " passed" in output and " failed" not in output, output


def test_every_committed_bundle_names_no_walk_and_the_walk_says_so(tmp_path: Path) -> None:
    found = committed_bundles()
    assert found, "no committed bundle was found"
    repo, base = make_repo(tmp_path, None)
    scratch = tmp_path / "scratch"
    for source in found:
        target = repo / "doc" / "handoffs" / "2026" / "workflow-governance" / "bundle" / source.name
        copy_filled(source, target, base)
        result = new_runner(
            "walk",
            "--bundle",
            str(target),
            "--worktree",
            str(repo),
            "--out",
            str(tmp_path / "out" / source.name),
            "--scratch",
            str(scratch),
            "--run-id",
            RUN_ID,
            "--candidate",
            base,
            "--record",
            str(tmp_path / "none.json"),
            "--evidence",
            str(tmp_path / "evidence"),
        )
        assert result.code == 0, f"{source.name}: {result.stdout}{result.stderr}"
        assert walk_lines(result) == ["WALK NOT_NAMED"], source.name


RUNNER_README = "skills/johnny-project-takeover/scripts/README.md"


def test_the_kept_edit_of_the_runner_section_finds_its_old_text_once() -> None:
    old = (RELEASE_EDITS / "scripts-readme-runner.old").read_bytes()
    new = (RELEASE_EDITS / "scripts-readme-runner.new").read_bytes()
    assert old != new
    assert (REPO_ROOT / RUNNER_README).read_bytes().count(old) == 1


def test_the_new_reference_states_the_walk_its_record_and_every_new_line() -> None:
    reference = (RELEASE_EDITS / "spec-bundle.md").read_text(encoding="utf-8")
    assert "## 8. The walked acceptance path" in reference
    for word in ("`walk`", "`documents_only`", "`owner_because`", "walk-record", ".walk-<candidate>.json"):
        assert word in reference, word
    for code in (
        "WALK_CHOICE",
        "WALK_STEP_COUNT",
        "WALK_STEP_ID",
        "WALK_OWNER_REASON",
        "WALK_NOT_SEEN",
        "WALK_TOO_SLOW",
        "WALK_RECORD_MISSING",
        "WALK_RECORD_INVALID",
        "WALK_RECORD_OTHER",
        "WALK_STEP_MISSING",
        "WALK_WALKER",
        "WALK_PICTURE_MISSING",
        "WALK_STEP_UNKNOWN",
        "WALK_STEP_RECORDED",
    ):
        assert f"`{code}`" in reference, code
