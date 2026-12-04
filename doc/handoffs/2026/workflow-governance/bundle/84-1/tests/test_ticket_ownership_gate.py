"""Acceptance tests of the refusing ownership gate (ticket 84; reference ticket-ownership.md sections 3, 6 and 7)."""

from __future__ import annotations

from pathlib import Path

import pytest

from ticket_ownership_support import (
    ALPHA,
    BETA,
    DELTA,
    GAMMA,
    MAP_PATH,
    add_and_map,
    base_repo,
    boundary,
    commit_all,
    delta_text,
    gate,
    git,
    leaf,
    lookup,
    ownership,
    run_tool,
    write,
    write_map,
)

REASON_ALPHA = f"candidate = {ALPHA} | it owns the parser, not the delta report"
REASON_BETA = f"candidate = {BETA} | it owns the documents tree, not this guide"


def assert_red(result_lines: list[str], code: int, expected: str) -> None:
    assert code == 1, "\n".join(result_lines)
    assert expected in result_lines, "\n".join(result_lines)
    reds = [line for line in result_lines if line.split(" ", 1)[0].isupper() and not line.startswith("OWNERSHIP ")]
    assert result_lines[-1] == f"OWNERSHIP FAIL ({len(reds)})", "\n".join(result_lines)


# --- green -------------------------------------------------------------------------------------


def test_a_new_leaf_whose_lookup_names_every_candidate_passes(tmp_path: Path) -> None:
    repo, base = base_repo(tmp_path / "r")
    candidate = add_and_map(repo, DELTA, delta_text(REASON_ALPHA, REASON_BETA), "add delta")
    result = gate(repo, base, candidate)
    assert result.code == 0, result.stdout + result.stderr
    assert result.lines == ["OWNERSHIP PASS"]


def test_a_new_leaf_without_candidates_passes_with_an_empty_lookup_block(tmp_path: Path) -> None:
    repo, base = base_repo(tmp_path / "r")
    text = leaf("05 epsilon", boundary("modify = lib/epsilon.py"), ownership("epsilon"), lookup())
    candidate = add_and_map(repo, "modules/tickets/feat/05-epsilon.md", text, "add epsilon")
    result = gate(repo, base, candidate)
    assert result.code == 0, result.stdout + result.stderr
    assert result.lines == ["OWNERSHIP PASS"]


def test_a_diff_that_touches_no_ticket_leaf_passes(tmp_path: Path) -> None:
    repo, base = base_repo(tmp_path / "r")
    write(repo, "src/alpha.py", "print('alpha two')\n")
    candidate = commit_all(repo, "code only")
    result = gate(repo, base, candidate)
    assert result.code == 0, result.stdout + result.stderr
    assert result.lines == ["OWNERSHIP PASS"]


def test_a_revised_leaf_whose_blocks_did_not_change_needs_no_lookup_block(tmp_path: Path) -> None:
    repo, base = base_repo(tmp_path / "r")
    revised = leaf("02 beta", boundary("modify = docs/", "forbid = src/")).replace("`PLANNED`", "`INTEGRATED`")
    candidate = add_and_map(repo, BETA, revised, "state row only")
    result = gate(repo, base, candidate)
    assert result.code == 0, result.stdout + result.stderr
    assert result.lines == ["OWNERSHIP PASS"]


def test_a_mode_change_to_an_executable_leaf_is_judged_like_any_change(tmp_path: Path) -> None:
    repo, base = base_repo(tmp_path / "r")
    git(repo, "update-index", "--chmod=+x", BETA)
    git(repo, "commit", "-q", "-m", "executable leaf")
    candidate = git(repo, "rev-parse", "HEAD")
    result = gate(repo, base, candidate)
    assert result.code == 0, result.stdout + result.stderr
    assert result.lines == ["OWNERSHIP PASS"]


# --- one red case per refusal ------------------------------------------------------------------


def test_a_new_leaf_without_a_lookup_block_is_refused(tmp_path: Path) -> None:
    repo, base = base_repo(tmp_path / "r")
    text = leaf("04 delta", boundary("modify = src/alpha.py"), ownership("delta report"))
    candidate = add_and_map(repo, DELTA, text, "no lookup")
    result = gate(repo, base, candidate)
    assert_red(result.lines, result.code, f"LOOKUP_MISSING {DELTA}: no johnny-ownership-lookup block")


def test_a_new_leaf_without_an_ownership_block_is_refused(tmp_path: Path) -> None:
    repo, base = base_repo(tmp_path / "r")
    text = leaf("04 delta", boundary("modify = src/alpha.py"), lookup(REASON_ALPHA))
    candidate = add_and_map(repo, DELTA, text, "no ownership")
    result = gate(repo, base, candidate)
    assert_red(result.lines, result.code, f"OWNERSHIP_MISSING {DELTA}: no johnny-ownership block")


@pytest.mark.parametrize(
    "body",
    [
        pytest.param("name = delta report", id="unknown-key"),
        pytest.param("feature =", id="empty-value"),
        pytest.param("feature = ---", id="empty-after-normalisation"),
        pytest.param("feature = Delta Report\nfeature = delta-report", id="same-feature-twice"),
        pytest.param("# only a comment", id="no-feature"),
        pytest.param("delta report", id="not-key-value"),
    ],
)
def test_an_ownership_block_that_does_not_parse_is_refused(tmp_path: Path, body: str) -> None:
    repo, base = base_repo(tmp_path / "r")
    block = "```johnny-ownership\n" + body + "\n```\n"
    text = leaf("04 delta", boundary("modify = src/alpha.py"), block, lookup(REASON_ALPHA))
    candidate = add_and_map(repo, DELTA, text, "bad ownership")
    result = gate(repo, base, candidate)
    assert result.code == 1, result.stdout + result.stderr
    assert any(line.startswith(f"OWNERSHIP_UNPARSABLE {DELTA}: ") for line in result.lines), result.stdout


@pytest.mark.parametrize(
    "line",
    [
        pytest.param(f"{ALPHA} | reason", id="not-key-value"),
        pytest.param(f"owner = {ALPHA} | reason", id="unknown-key"),
        pytest.param("candidate = | reason", id="empty-leaf"),
        pytest.param(f"{REASON_ALPHA}\n{REASON_ALPHA}", id="same-candidate-twice"),
    ],
)
def test_a_lookup_block_that_does_not_parse_is_refused(tmp_path: Path, line: str) -> None:
    repo, base = base_repo(tmp_path / "r")
    candidate = add_and_map(repo, DELTA, delta_text(line, REASON_BETA), "bad lookup")
    result = gate(repo, base, candidate)
    assert result.code == 1, result.stdout + result.stderr
    assert any(line.startswith(f"LOOKUP_UNPARSABLE {DELTA}: ") for line in result.lines), result.stdout


@pytest.mark.parametrize(
    "line",
    [
        pytest.param(f"candidate = {ALPHA}", id="no-bar"),
        pytest.param(f"candidate = {ALPHA} |", id="blank-after-bar"),
        pytest.param(f"candidate = {ALPHA} |    ", id="white-space-only"),
    ],
)
def test_a_candidate_without_a_reason_is_refused(tmp_path: Path, line: str) -> None:
    repo, base = base_repo(tmp_path / "r")
    candidate = add_and_map(repo, DELTA, delta_text(line, REASON_BETA), "no reason")
    result = gate(repo, base, candidate)
    assert_red(result.lines, result.code, f"REASON_MISSING {DELTA}: {ALPHA}")


def test_a_computed_candidate_left_out_is_refused(tmp_path: Path) -> None:
    repo, base = base_repo(tmp_path / "r")
    candidate = add_and_map(repo, DELTA, delta_text(REASON_ALPHA), "beta left out")
    result = gate(repo, base, candidate)
    assert_red(result.lines, result.code, f"CANDIDATE_MISSING {DELTA}: {BETA}")


def test_a_listed_leaf_that_is_not_a_candidate_is_refused(tmp_path: Path) -> None:
    repo, base = base_repo(tmp_path / "r")
    extra = f"candidate = {GAMMA} | written from memory"
    candidate = add_and_map(repo, DELTA, delta_text(REASON_ALPHA, REASON_BETA, extra), "gamma added")
    result = gate(repo, base, candidate)
    assert_red(result.lines, result.code, f"CANDIDATE_EXTRA {DELTA}: {GAMMA}")


@pytest.mark.parametrize("spelling", ["alpha parser", "ALPHA-PARSER", "Alpha  _  Parser", "ＡＬＰＨＡ　Ｐａｒｓｅｒ"])
def test_a_ticket_that_shares_a_feature_name_is_a_candidate_whatever_the_paths(tmp_path: Path, spelling: str) -> None:
    repo, base = base_repo(tmp_path / "r")
    text = leaf("05 epsilon", boundary("modify = lib/epsilon.py"), ownership(spelling), lookup())
    path = "modules/tickets/feat/05-epsilon.md"
    candidate = add_and_map(repo, path, text, "same feature")
    result = gate(repo, base, candidate)
    assert_red(result.lines, result.code, f"CANDIDATE_MISSING {path}: {ALPHA}")


@pytest.mark.parametrize(
    "lines",
    [
        pytest.param(("create = notes.txt",), id="no-modify"),
        pytest.param(("modify = /abs/path",), id="malformed-path"),
    ],
)
def test_a_new_leaf_whose_boundary_cannot_be_read_is_refused(tmp_path: Path, lines: tuple[str, ...]) -> None:
    repo, base = base_repo(tmp_path / "r")
    text = leaf("04 delta", boundary(*lines), ownership("delta report"), lookup())
    candidate = add_and_map(repo, DELTA, text, "bad boundary")
    result = gate(repo, base, candidate)
    assert_red(result.lines, result.code, f"BOUNDARY_UNREADABLE {DELTA}: UNPARSABLE")


def test_a_new_leaf_without_a_boundary_block_is_refused(tmp_path: Path) -> None:
    repo, base = base_repo(tmp_path / "r")
    text = leaf("04 delta", ownership("delta report"), lookup())
    candidate = add_and_map(repo, DELTA, text, "no boundary")
    result = gate(repo, base, candidate)
    assert_red(result.lines, result.code, f"BOUNDARY_UNREADABLE {DELTA}: UNDECLARED")


def test_a_revised_leaf_whose_boundary_grows_needs_its_own_lookup(tmp_path: Path) -> None:
    repo, base = base_repo(tmp_path / "r")
    grown = leaf("02 beta", boundary("modify = docs/", "modify = src/alpha.py"))
    candidate = add_and_map(repo, BETA, grown, "beta grows into alpha's path")
    result = gate(repo, base, candidate)
    assert result.code == 1, result.stdout + result.stderr
    assert f"LOOKUP_MISSING {BETA}: no johnny-ownership-lookup block" in result.lines
    assert f"OWNERSHIP_MISSING {BETA}: no johnny-ownership block" in result.lines


def test_a_revised_leaf_with_a_new_feature_needs_its_lookup_to_match(tmp_path: Path) -> None:
    repo, base = base_repo(tmp_path / "r")
    revised = leaf("02 beta", boundary("modify = docs/", "forbid = src/"), ownership("alpha parser"), lookup())
    candidate = add_and_map(repo, BETA, revised, "beta claims alpha's feature")
    result = gate(repo, base, candidate)
    assert_red(result.lines, result.code, f"CANDIDATE_MISSING {BETA}: {ALPHA}")


# --- properties whose loss would let a change through ----------------------------------------


def test_the_candidates_are_recomputed_and_not_taken_from_the_block(tmp_path: Path) -> None:
    """A block written against an older set of tickets is refused: the gate computes the list again."""
    repo, base = base_repo(tmp_path / "r")
    text = leaf("06 zeta", boundary("modify = docs/guide.md"), ownership("zeta"), lookup(REASON_BETA))
    newer = add_and_map(repo, "modules/tickets/feat/06-zeta.md", text, "zeta")
    candidate = add_and_map(repo, DELTA, delta_text(REASON_ALPHA, REASON_BETA), "delta after zeta")
    assert gate(repo, base, newer).code == 0
    result = gate(repo, newer, candidate)
    assert_red(result.lines, result.code, f"CANDIDATE_MISSING {DELTA}: modules/tickets/feat/06-zeta.md")


def test_a_leaf_added_before_the_last_commit_of_the_range_is_judged(tmp_path: Path) -> None:
    """The whole range from the base is judged, not only the candidate's last commit."""
    repo, base = base_repo(tmp_path / "r")
    text = leaf("04 delta", boundary("modify = src/alpha.py"), ownership("delta report"))
    add_and_map(repo, DELTA, text, "no lookup")
    write(repo, "src/alpha.py", "print('alpha two')\n")
    candidate = commit_all(repo, "code only")
    result = gate(repo, base, candidate)
    assert_red(result.lines, result.code, f"LOOKUP_MISSING {DELTA}: no johnny-ownership-lookup block")


def test_the_candidates_come_from_the_leaves_and_not_from_a_stale_map(tmp_path: Path) -> None:
    """A base whose map was not rebuilt still gives every overlapping leaf as a candidate."""
    repo, _ = base_repo(tmp_path / "r")
    zeta = "modules/tickets/feat/06-zeta.md"
    write(repo, zeta, leaf("06 zeta", boundary("modify = docs/guide.md"), ownership("zeta"), lookup(REASON_BETA)))
    stale_base = commit_all(repo, "zeta without the map")
    candidate = add_and_map(repo, DELTA, delta_text(REASON_ALPHA, REASON_BETA), "delta, map rebuilt")
    result = gate(repo, stale_base, candidate)
    assert_red(result.lines, result.code, f"CANDIDATE_MISSING {DELTA}: {zeta}")


def test_the_other_tickets_are_read_at_the_base_and_not_at_the_candidate(tmp_path: Path) -> None:
    """Narrowing an owner's boundary in the same diff does not remove it from the candidates."""
    repo, base = base_repo(tmp_path / "r")
    write(
        repo,
        ALPHA,
        leaf("01 alpha", boundary("modify = src/other.py"), ownership("Alpha Parser")),
    )
    candidate = add_and_map(repo, DELTA, delta_text(REASON_BETA), "alpha narrowed, delta added")
    result = gate(repo, base, candidate)
    assert result.code == 1, result.stdout + result.stderr
    assert f"CANDIDATE_MISSING {DELTA}: {ALPHA}" in result.lines


def test_a_deleted_leaf_is_not_judged(tmp_path: Path) -> None:
    """Whether a leaf may be deleted is the boundary gate's question (its `delete` entries), not this gate's."""
    repo, base = base_repo(tmp_path / "r")
    git(repo, "rm", "-q", GAMMA)
    write_map(repo)
    candidate = commit_all(repo, "gamma deleted")
    result = gate(repo, base, candidate)
    assert result.code == 0, result.stdout + result.stderr
    assert result.lines == ["OWNERSHIP PASS"]


def test_a_renamed_leaf_is_a_deletion_and_a_new_leaf(tmp_path: Path) -> None:
    repo, base = base_repo(tmp_path / "r")
    renamed = "modules/tickets/feat/05-beta.md"
    git(repo, "mv", BETA, renamed)
    write_map(repo)
    candidate = commit_all(repo, "beta renamed")
    result = gate(repo, base, candidate)
    assert result.code == 1, result.stdout + result.stderr
    assert result.lines == [
        f"OWNERSHIP_MISSING {renamed}: no johnny-ownership block",
        f"LOOKUP_MISSING {renamed}: no johnny-ownership-lookup block",
        "OWNERSHIP FAIL (2)",
    ]


def test_a_leaf_turned_into_a_symbolic_link_is_refused(tmp_path: Path) -> None:
    repo, base = base_repo(tmp_path / "r")
    target = git(repo, "hash-object", "-w", "--stdin", stdin=ALPHA.encode("utf-8"))
    git(repo, "update-index", "--cacheinfo", f"120000,{target},{BETA}")
    write_map(repo)
    git(repo, "add", MAP_PATH)
    git(repo, "commit", "-q", "-m", "beta becomes a link")
    candidate = git(repo, "rev-parse", "HEAD")
    assert git(repo, "ls-tree", candidate, "--", BETA).startswith("120000 ")
    result = gate(repo, base, candidate)
    assert_red(result.lines, result.code, f"LEAF_NOT_A_FILE {BETA}: mode 120000")


def test_a_stale_map_is_refused(tmp_path: Path) -> None:
    repo, base = base_repo(tmp_path / "r")
    write(repo, DELTA, delta_text(REASON_ALPHA, REASON_BETA))
    candidate = commit_all(repo, "delta without the map")
    result = gate(repo, base, candidate)
    assert_red(
        result.lines,
        result.code,
        f"MAP_STALE {MAP_PATH}: differs from the map built from the leaves at the candidate",
    )


def test_a_missing_map_is_refused(tmp_path: Path) -> None:
    repo, base = base_repo(tmp_path / "r")
    git(repo, "rm", "-q", MAP_PATH)
    candidate = commit_all(repo, "map removed")
    result = gate(repo, base, candidate)
    assert_red(
        result.lines,
        result.code,
        f"MAP_STALE {MAP_PATH}: differs from the map built from the leaves at the candidate",
    )


# --- faults and usage --------------------------------------------------------------------------


def test_a_repository_git_cannot_read_is_a_tool_fault(tmp_path: Path) -> None:
    plain = tmp_path / "plain"
    plain.mkdir()
    result = gate(plain, "HEAD", "HEAD")
    assert result.code == 2, result.stdout + result.stderr
    assert not any(line.startswith("OWNERSHIP ") for line in result.lines)


def test_a_base_that_names_no_commit_is_a_tool_fault(tmp_path: Path) -> None:
    repo, base = base_repo(tmp_path / "r")
    result = gate(repo, "0" * 40, base)
    assert result.code == 2, result.stdout + result.stderr
    assert not any(line.startswith("OWNERSHIP ") for line in result.lines)


def test_a_leaf_whose_blob_is_missing_is_a_tool_fault_not_a_red(tmp_path: Path) -> None:
    repo, base = base_repo(tmp_path / "r")
    git(repo, "update-index", "--add", "--cacheinfo", f"100644,{'1' * 40},{DELTA}")
    broken = git(repo, "write-tree", "--missing-ok")
    candidate = git(repo, "commit-tree", broken, "-p", base, "-m", "a leaf whose blob is missing")
    result = gate(repo, base, candidate)
    assert result.code == 2, result.stdout + result.stderr
    assert not any(line.startswith("OWNERSHIP ") for line in result.lines)


def test_an_unexpected_error_exits_2_and_never_1(tmp_path: Path) -> None:
    """A red whose report cannot be written is a fault: an uncaught exception would exit 1 and read as a red."""
    repo, base = base_repo(tmp_path / "r")
    write(repo, DELTA, delta_text(REASON_ALPHA))
    candidate = commit_all(repo, "a red to report")
    closed = tmp_path / "unwritable.txt"
    closed.write_bytes(b"")
    with closed.open("r", encoding="utf-8") as read_only:
        result = run_tool("gate", "--repo", str(repo), "--base", base, "--candidate", candidate, stdout=read_only)
    assert result.code == 2, result.stderr


@pytest.mark.parametrize(
    "args",
    [
        pytest.param((), id="no-command"),
        pytest.param(("judge", "--repo", "."), id="unknown-command"),
        pytest.param(("gate", "--repo", ".", "--base", "HEAD"), id="no-candidate"),
        pytest.param(("gate", "--repo", ".", "--candidate", "HEAD"), id="no-base"),
        pytest.param(("gate", "--base", "HEAD", "--candidate", "HEAD"), id="no-repo"),
        pytest.param(("gate", "--repo", ".", "--base", "HEAD", "--candidate", "HEAD", "extra"), id="extra-argument"),
        pytest.param(("gate", "--repo", ".", "--repo", ".", "--base", "HEAD", "--candidate", "HEAD"), id="repeated"),
        pytest.param(("gate", "--repo", ".", "--base", "HEAD", "--candidate"), id="option-without-value"),
        pytest.param(("gate", "--repo", ".", "--base", "HEAD", "--candidate", "HEAD", "--write"), id="map-option"),
    ],
)
def test_a_usage_error_exits_3(tmp_path: Path, args: tuple[str, ...]) -> None:
    repo, _ = base_repo(tmp_path / "r")
    fixed = tuple(str(repo) if item == "." else item for item in args)
    result = run_tool(*fixed)
    assert result.code == 3, result.stdout + result.stderr
    assert result.stdout == ""
