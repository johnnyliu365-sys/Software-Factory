"""Unit tests of the correction round of ticket 84 (code review round 1, findings S84-01 to S84-05).

Each case goes through the script's command line, except the one that needs an error nobody can cause from outside.
The acceptance tests of the bundle stay as they are; this file only adds what they do not pin.
"""

from __future__ import annotations

import importlib.util
import shutil
import subprocess
import sys
from collections.abc import Sequence
from pathlib import Path
from types import ModuleType

import pytest

from ticket_ownership_support import (
    ALPHA,
    BETA,
    DELTA,
    TOOL,
    Result,
    add_and_map,
    base_repo,
    boundary,
    commit_all,
    delta_text,
    gate,
    git,
    git_env,
    leaf,
    lookup,
    ownership,
    run_tool,
    write,
    write_map,
)

EPSILON = "modules/tickets/feat/05-epsilon.md"
ZETA = "modules/tickets/feat/06-zeta.md"
HIDDEN = "modules/tickets/feat/07-hidden.md"
REASON_ALPHA = f"candidate = {ALPHA} | it owns the parser, not the delta report"
REASON_BETA = f"candidate = {BETA} | it owns the documents tree, not this guide"


def run_script(script: Path, *args: str, stdin: bytes = b"") -> Result:
    """Run one copy of the script, the way the acceptance tests do, with standard input given."""
    completed = subprocess.run(
        [sys.executable, "-I", "-X", "utf8", str(script), *args],
        input=stdin,
        capture_output=True,
        env=git_env(),
        check=False,
    )
    return Result(
        completed.returncode,
        completed.stdout.decode("utf-8", errors="backslashreplace").replace("\r\n", "\n"),
        completed.stderr.decode("utf-8", errors="backslashreplace").replace("\r\n", "\n"),
    )


def load_script(monkeypatch: pytest.MonkeyPatch) -> ModuleType:
    """The script as a module of this process; it imports nothing of its sibling until `main` asks for it."""
    name = "ticket_ownership_under_test"
    spec = importlib.util.spec_from_file_location(name, TOOL)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    monkeypatch.setitem(sys.modules, name, module)
    spec.loader.exec_module(module)
    return module


def call_main(module: ModuleType, argv: Sequence[str]) -> int:
    entry = getattr(module, "main")
    assert callable(entry)
    code = entry(list(argv))
    assert isinstance(code, int)
    return code


# --- S84-01: a sibling that cannot be imported is a fault, not a red ----------------------------------


@pytest.mark.parametrize("sibling", ["absent", "raises-at-import"])
def test_a_runner_that_cannot_be_imported_exits_2_with_nothing_on_standard_output(tmp_path: Path, sibling: str) -> None:
    repo, base = base_repo(tmp_path / "r")
    alone = tmp_path / "alone"
    alone.mkdir()
    shutil.copyfile(TOOL, alone / "ticket_ownership.py")
    if sibling == "raises-at-import":
        (alone / "spec_bundle_runner.py").write_bytes(b'raise RuntimeError("a runner that is broken")\n')
    result = run_script(alone / "ticket_ownership.py", "gate", "--repo", str(repo), "--base", base, "--candidate", base)
    assert result.code == 2, result.stdout + result.stderr
    assert result.stdout == ""
    assert "spec_bundle_runner" in result.stderr


# --- S84-02: a --repo below the top of its work tree is refused for every command ---------------------


@pytest.mark.parametrize(
    "command",
    [
        pytest.param(("gate",), id="gate"),
        pytest.param(("map", "--check"), id="map-check"),
        pytest.param(("map", "--write"), id="map-write"),
        pytest.param(("lookup", "--leaf", ALPHA), id="lookup"),
        pytest.param(("pre-push",), id="pre-push"),
    ],
)
def test_a_repo_below_the_top_of_its_work_tree_is_a_fault(tmp_path: Path, command: tuple[str, ...]) -> None:
    repo, base = base_repo(tmp_path / "r")
    candidate = add_and_map(repo, DELTA, delta_text(REASON_ALPHA), "a leaf that lacks one candidate")
    below = repo / "docs"
    args = [*command, "--repo", str(below)]
    if command == ("gate",):
        args += ["--base", base, "--candidate", candidate]
    result = run_script(TOOL, *args)
    assert result.code == 2, result.stdout + result.stderr
    assert result.stdout == ""
    assert "top of its work tree" in result.stderr


def test_the_gate_judges_the_same_range_from_the_top(tmp_path: Path) -> None:
    """The control for the refusal above: from the top the same range is a red, so a pass below would be false."""
    repo, base = base_repo(tmp_path / "r")
    candidate = add_and_map(repo, DELTA, delta_text(REASON_ALPHA), "a leaf that lacks one candidate")
    result = gate(repo, base, candidate)
    assert result.code == 1, result.stdout + result.stderr
    assert result.lines[-1] == "OWNERSHIP FAIL (1)"


def test_a_map_write_from_a_subdirectory_writes_no_file(tmp_path: Path) -> None:
    repo, _ = base_repo(tmp_path / "r")
    below = repo / "docs"
    before = sorted(path.relative_to(below).as_posix() for path in below.rglob("*"))
    result = run_tool("map", "--repo", str(below), "--write")
    after = sorted(path.relative_to(below).as_posix() for path in below.rglob("*"))
    assert result.code == 2, result.stdout + result.stderr
    assert result.stdout == ""
    assert after == before
    assert not (below / "modules").exists()


# --- S84-03: a gitlink in place of a leaf is seen whatever the submodule settings say -----------------


def test_a_gitlink_at_a_leaf_path_is_refused_although_the_commit_says_ignore_all(tmp_path: Path) -> None:
    repo, base = base_repo(tmp_path / "r")
    write(
        repo,
        ".gitmodules",
        f'[submodule "hidden"]\n\tpath = {HIDDEN}\n\turl = ./hidden\n\tignore = all\n',
    )
    git(repo, "add", ".gitmodules")
    git(repo, "update-index", "--add", "--cacheinfo", f"160000,{'1' * 40},{HIDDEN}")
    git(repo, "commit", "-q", "-m", "a gitlink in place of a leaf")
    candidate = git(repo, "rev-parse", "HEAD")
    result = gate(repo, base, candidate)
    assert result.code == 1, result.stdout + result.stderr
    assert result.lines == [f"LEAF_NOT_A_FILE {HIDDEN}: mode 160000", "OWNERSHIP FAIL (1)"]


# --- S84-04: a revision that starts with a dash is a fault and never reaches git as an option ---------


@pytest.mark.parametrize("option", ["--base", "--candidate"])
def test_a_revision_that_starts_with_a_dash_is_a_fault(tmp_path: Path, option: str) -> None:
    repo, base = base_repo(tmp_path / "r")
    args = ["gate", "--repo", str(repo), "--base", base, "--candidate", base]
    args[args.index(option) + 1] = "-x"
    result = run_tool(*args)
    assert result.code == 2, result.stdout + result.stderr
    assert result.stdout == ""
    assert "cannot start with a dash" in result.stderr


# --- S84-05: four properties that the code has and no acceptance test pinned ---------------------------


def test_a_push_whose_first_line_fails_and_whose_last_line_passes_is_refused(tmp_path: Path) -> None:
    repo, base = base_repo(tmp_path / "r")
    text = leaf("05 epsilon", boundary("modify = lib/epsilon.py"), ownership("epsilon"))
    bad = add_and_map(repo, EPSILON, text, "a leaf without its lookup block")
    git(repo, "checkout", "-q", "--detach", base)
    good = add_and_map(repo, DELTA, delta_text(REASON_ALPHA, REASON_BETA), "a clean change")
    pushed = f"refs/heads/x {bad} refs/heads/x {base}\nrefs/heads/y {good} refs/heads/y {base}\n"
    result = run_script(TOOL, "pre-push", "--repo", str(repo), stdin=pushed.encode("utf-8"))
    assert result.code == 1, result.stdout + result.stderr
    assert result.lines == [
        f"REF refs/heads/x {base} {bad}",
        f"LOOKUP_MISSING {EPSILON}: no johnny-ownership-lookup block",
        "OWNERSHIP FAIL (1)",
        f"REF refs/heads/y {base} {good}",
        "OWNERSHIP PASS",
        "PUSH FAIL (1)",
    ]


def test_a_shared_feature_makes_a_candidate_whether_or_not_the_other_boundary_is_readable(tmp_path: Path) -> None:
    repo, _ = base_repo(tmp_path / "r")
    write(repo, EPSILON, leaf("05 epsilon", ownership("Shared Thing")))
    git(repo, "add", "-A")
    write_map(repo)
    base = commit_all(repo, "a ticket that owns a feature and has no boundary block")
    new = leaf("06 zeta", boundary("modify = lib/zeta.py"), ownership("shared thing"), lookup())
    candidate = add_and_map(repo, ZETA, new, "a leaf that names the same feature")
    result = gate(repo, base, candidate)
    assert result.code == 1, result.stdout + result.stderr
    assert result.lines == [f"CANDIDATE_MISSING {ZETA}: {EPSILON}", "OWNERSHIP FAIL (1)"]


def test_an_unexpected_error_that_is_not_a_failed_write_exits_2(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    module = load_script(monkeypatch)

    def explode(argv: Sequence[str]) -> int:
        raise RuntimeError("an error nobody foresaw")

    monkeypatch.setattr(module, "load_runner", lambda: None)
    monkeypatch.setattr(module, "run", explode)
    code = call_main(module, ["gate", "--repo", ".", "--base", "HEAD", "--candidate", "HEAD"])
    captured = capsys.readouterr()
    assert code == 2, captured.err
    assert captured.out == ""
    assert "an error nobody foresaw" in captured.err


def test_a_revised_leaf_is_not_its_own_candidate_when_its_boundary_grows(tmp_path: Path) -> None:
    repo, base = base_repo(tmp_path / "r")
    grown = leaf(
        "01 alpha",
        boundary("modify = src/alpha.py", "create = src/alpha_test.py", "modify = docs/guide.md"),
        ownership("Alpha Parser"),
        lookup(REASON_BETA),
    )
    write(repo, ALPHA, grown)
    git(repo, "add", "-A")
    write_map(repo)
    candidate = commit_all(repo, "alpha grows into the documents tree")
    result = gate(repo, base, candidate)
    assert result.code == 0, result.stdout + result.stderr
    assert result.lines == ["OWNERSHIP PASS"]
