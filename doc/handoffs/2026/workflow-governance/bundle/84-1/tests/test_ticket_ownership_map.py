"""Acceptance tests of the ownership map and the lookup (ticket 84; reference ticket-ownership.md sections 1 to 4 and 6)."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from library.local_orchestration.document_mutation_gate import read_boundary
from ticket_ownership_support import (
    ALPHA,
    BETA,
    GAMMA,
    MAP_PATH,
    REPO_ROOT,
    base_repo,
    boundary,
    commit_all,
    git,
    leaf,
    lookup,
    new_repo,
    ownership,
    run_tool,
    write,
    write_map,
)

JsonValue = str | int | list["JsonValue"] | dict[str, "JsonValue"]


def map_bytes(document: dict[str, JsonValue]) -> bytes:
    return (json.dumps(document, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")


def entry(leaf_path: str, status: str, paths: list[JsonValue], owned: str, features: list[JsonValue]) -> JsonValue:
    return {"leaf": leaf_path, "boundary": status, "paths": paths, "ownership": owned, "features": features}


# --- the map ------------------------------------------------------------------------------------


def test_the_map_lists_every_ticket_leaf_with_its_paths_and_features_byte_for_byte(tmp_path: Path) -> None:
    repo, _ = base_repo(tmp_path / "r")
    broken = "modules/tickets/other/09-broken.md"
    nested = "modules/tickets/other/sub/10-nested.md"
    write(repo, broken, leaf("09", boundary("create = x.txt"), "```johnny-ownership\nname = x\n```\n"))
    write(
        repo,
        nested,
        leaf("10", boundary("modify = b/", "modify = a.txt", "delete = c.txt", "forbid = d/"), ownership("ＮＥＳＴＥＤ  thing", "Zed")),
    )
    write(repo, "modules/tickets/other/notes.json", "{}\n")
    write(repo, "modules/tickets/other/11-untracked.md", leaf("11", boundary("modify = u.txt")))
    git(repo, "add", broken, nested, "modules/tickets/other/notes.json")
    result = run_tool("map", "--repo", str(repo), "--write")
    assert result.code == 0, result.stdout + result.stderr
    assert result.lines == ["MAP WRITTEN 5"]
    expected: dict[str, JsonValue] = {
        "schema": 1,
        "tickets": [
            entry(ALPHA, "DECLARED", ["src/alpha.py", "src/alpha_test.py"], "DECLARED", ["alpha-parser"]),
            entry(BETA, "DECLARED", ["docs/"], "UNDECLARED", []),
            entry(GAMMA, "UNDECLARED", [], "UNDECLARED", []),
            entry(broken, "UNPARSABLE", [], "UNPARSABLE", []),
            entry(nested, "DECLARED", ["a.txt", "b/", "c.txt"], "DECLARED", ["nested-thing", "zed"]),
        ],
        "features": {"alpha-parser": [ALPHA], "nested-thing": [nested], "zed": [nested]},
    }
    assert (repo / MAP_PATH).read_bytes() == map_bytes(expected)


def test_two_tickets_that_claim_one_feature_are_both_listed_under_it(tmp_path: Path) -> None:
    repo, _ = base_repo(tmp_path / "r")
    second = "modules/tickets/feat/05-second.md"
    write(repo, second, leaf("05", boundary("modify = lib/x.py"), ownership("alpha_parser")))
    git(repo, "add", second)
    write_map(repo)
    document = json.loads((repo / MAP_PATH).read_text(encoding="utf-8"))
    assert document["features"]["alpha-parser"] == [ALPHA, second]


def test_a_fresh_map_passes_the_check(tmp_path: Path) -> None:
    repo, _ = base_repo(tmp_path / "r")
    result = run_tool("map", "--repo", str(repo), "--check")
    assert result.code == 0, result.stdout + result.stderr
    assert result.lines == ["MAP OK 3"]


def test_a_map_checked_out_with_crlf_line_ends_is_not_stale(tmp_path: Path) -> None:
    repo, _ = base_repo(tmp_path / "r")
    path = repo / MAP_PATH
    path.write_bytes(path.read_bytes().replace(b"\n", b"\r\n"))
    result = run_tool("map", "--repo", str(repo), "--check")
    assert result.code == 0, result.stdout + result.stderr
    assert result.lines == ["MAP OK 3"]


@pytest.mark.parametrize("change", ["boundary-changed", "feature-added", "map-absent", "hand-edited", "leaf-added"])
def test_a_stale_map_is_refused_by_the_check(tmp_path: Path, change: str) -> None:
    repo, _ = base_repo(tmp_path / "r")
    path = repo / MAP_PATH
    if change == "boundary-changed":
        write(repo, BETA, leaf("02 beta", boundary("modify = docs/", "modify = more/")))
    elif change == "feature-added":
        write(repo, BETA, leaf("02 beta", boundary("modify = docs/", "forbid = src/"), ownership("beta")))
    elif change == "map-absent":
        path.unlink()
    elif change == "hand-edited":
        document = json.loads(path.read_text(encoding="utf-8"))
        path.write_bytes((json.dumps(document, ensure_ascii=False, indent=4, sort_keys=True) + "\n").encode("utf-8"))
    else:
        write(repo, "modules/tickets/feat/05-new.md", leaf("05", boundary("modify = n.txt")))
        git(repo, "add", "-A")
    result = run_tool("map", "--repo", str(repo), "--check")
    assert result.code == 1, result.stdout + result.stderr
    assert result.lines == [f"MAP_STALE {MAP_PATH}: differs from the map built from the leaves"]


def test_the_repository_map_is_fresh() -> None:
    """The repository's own map is rebuilt whenever a ticket's blocks change; a stale map turns this test red."""
    result = run_tool("map", "--repo", str(REPO_ROOT), "--check")
    assert result.code == 0, result.stdout + result.stderr
    assert len(result.lines) == 1 and result.lines[0].startswith("MAP OK "), result.stdout


# --- one grammar: the boundary is read as the gate reads it ------------------------------------

PARITY_LEAVES: list[tuple[str, str]] = [
    ("declared", boundary("modify = a/", "create = b.txt", "delete = c.txt", "forbid = d/")),
    ("absent", "no block here\n"),
    ("unknown-key", boundary("modify = a/", "change = b.txt")),
    ("empty-value", boundary("modify = a/", "create =")),
    ("delete-wildcard", boundary("modify = a/", "delete = c*.txt")),
    ("no-modify", boundary("create = b.txt")),
    ("crlf", boundary("modify = a/", "create = b.txt").replace("\n", "\r\n")),
    ("mid-line", "text before ```johnny-boundary\nmodify = a/\n```\n"),
    ("first-of-two", boundary("modify = first.txt") + "\n" + boundary("modify = second.txt")),
    ("space-after-name", "```johnny-boundary \nmodify = a/\n```\n"),
    ("twice-declared", boundary("modify = a/", "modify = a/")),
]


@pytest.mark.parametrize("text", [pytest.param(text, id=name) for name, text in PARITY_LEAVES])
def test_the_map_reads_a_boundary_block_as_the_boundary_gate_reads_it(tmp_path: Path, text: str) -> None:
    repo = new_repo(tmp_path / "r")
    path = "modules/tickets/feat/01-one.md"
    (repo / path).parent.mkdir(parents=True)
    (repo / path).write_bytes(("# one\n\n" + text).encode("utf-8"))
    git(repo, "add", "-A")
    write_map(repo)
    document = json.loads((repo / MAP_PATH).read_text(encoding="utf-8"))
    status, declared, _ = read_boundary(("# one\n\n" + text))
    expected_paths: list[str] = []
    if declared is not None:
        expected_paths = sorted(set(declared.modify + declared.create + declared.delete))
    assert document["tickets"][0]["boundary"] == status.value
    assert document["tickets"][0]["paths"] == expected_paths


# --- the lookup ---------------------------------------------------------------------------------

NEW = "modules/tickets/feat/04-new.md"


def lookup_run(repo: Path) -> list[str]:
    result = run_tool("lookup", "--repo", str(repo), "--leaf", NEW)
    assert result.code in (0, 1), result.stdout + result.stderr
    return [line.removeprefix("CANDIDATE ") for line in result.lines if line.startswith("CANDIDATE ")]


def test_the_lookup_prints_the_candidates_in_path_order_and_passes_a_matching_block(tmp_path: Path) -> None:
    repo, _ = base_repo(tmp_path / "r")
    reasons = (f"candidate = {ALPHA} | owns the parser", f"candidate = {BETA} | owns the documents tree")
    write(repo, NEW, leaf("04", boundary("create = docs/new.md", "modify = src/alpha.py"), ownership("new"), lookup(*reasons)))
    result = run_tool("lookup", "--repo", str(repo), "--leaf", NEW)
    assert result.code == 0, result.stdout + result.stderr
    assert result.lines == [f"CANDIDATE {ALPHA}", f"CANDIDATE {BETA}", "LOOKUP PASS 2"]


def test_the_lookup_prints_the_candidates_even_when_the_block_is_missing(tmp_path: Path) -> None:
    repo, _ = base_repo(tmp_path / "r")
    write(repo, NEW, leaf("04", boundary("modify = src/alpha.py"), ownership("new")))
    result = run_tool("lookup", "--repo", str(repo), "--leaf", NEW)
    assert result.code == 1, result.stdout + result.stderr
    assert result.lines == [
        f"CANDIDATE {ALPHA}",
        f"LOOKUP_MISSING {NEW}: no johnny-ownership-lookup block",
        "LOOKUP FAIL (1)",
    ]


def test_the_lookup_does_not_list_the_leaf_itself(tmp_path: Path) -> None:
    repo, _ = base_repo(tmp_path / "r")
    write(repo, NEW, leaf("04", boundary("modify = lib/only.py"), ownership("new"), lookup()))
    commit_all(repo, "new is tracked")
    result = run_tool("lookup", "--repo", str(repo), "--leaf", NEW)
    assert result.code == 0, result.stdout + result.stderr
    assert result.lines == ["LOOKUP PASS 0"]


OVERLAP_CASES: list[tuple[str, tuple[str, ...], tuple[str, ...], bool]] = [
    ("equal", ("modify = src/a.py",), ("modify = src/a.py",), True),
    ("directory-covers-file", ("modify = src/",), ("modify = src/a.py",), True),
    ("no-trailing-slash-is-exact", ("modify = src",), ("modify = src/a.py",), False),
    ("one-character-more", ("modify = src/a.py",), ("modify = src/a.pyc",), False),
    ("case-ignored", ("modify = Src/A.py",), ("modify = src/a.py",), True),
    ("wildcard-matches", ("modify = src/*.py",), ("modify = src/a.py",), True),
    ("wildcard-does-not-match", ("modify = src/*.py",), ("modify = src/a.md",), False),
    ("wildcard-does-not-cross-a-slash", ("modify = src/*.py",), ("modify = src/sub/a.py",), False),
    ("two-wildcards", ("modify = src/*.py",), ("modify = zz.txt", "create = src/x*"), True),
    ("nested-directories", ("modify = src/a/",), ("modify = zz.txt", "create = src/a/b/"), True),
    ("sibling-directories", ("modify = src/a/",), ("modify = zz.txt", "create = src/b/"), False),
    ("their-create-counts", ("modify = x.txt", "create = src/a.py"), ("modify = src/a.py",), True),
    ("their-delete-counts", ("modify = x.txt", "delete = src/a.py"), ("modify = src/a.py",), True),
    ("our-delete-counts", ("modify = src/a.py",), ("modify = y.txt", "delete = src/a.py"), True),
    ("forbid-is-not-ownership", ("modify = x.txt", "forbid = src/a.py"), ("modify = src/a.py",), False),
    ("our-forbid-is-not-ownership", ("modify = src/a.py",), ("modify = y.txt", "forbid = src/"), False),
]


@pytest.mark.parametrize(
    ("theirs", "ours", "overlaps"),
    [pytest.param(theirs, ours, overlaps, id=name) for name, theirs, ours, overlaps in OVERLAP_CASES],
)
def test_overlap_of_boundary_entries(tmp_path: Path, theirs: tuple[str, ...], ours: tuple[str, ...], overlaps: bool) -> None:
    repo = new_repo(tmp_path / "r")
    owner = "modules/tickets/feat/01-owner.md"
    write(repo, owner, leaf("01", boundary(*theirs)))
    git(repo, "add", "-A")
    write_map(repo)
    commit_all(repo, "owner")
    write(repo, NEW, leaf("04", boundary(*ours), ownership("new"), lookup()))
    assert lookup_run(repo) == ([owner] if overlaps else [])


def test_a_ticket_without_a_readable_boundary_is_never_a_candidate_by_path(tmp_path: Path) -> None:
    repo, _ = base_repo(tmp_path / "r")
    write(repo, NEW, leaf("04", boundary("modify = docs/x.md", "modify = src/alpha.py"), ownership("new")))
    assert lookup_run(repo) == [ALPHA, BETA]


@pytest.mark.parametrize(
    "args",
    [
        pytest.param(("lookup", "--repo", "."), id="no-leaf"),
        pytest.param(("lookup", "--repo", ".", "--leaf", "docs/index.md"), id="not-a-ticket-leaf"),
        pytest.param(("lookup", "--repo", ".", "--leaf", "modules/tickets/feat/README.md"), id="an-index"),
        pytest.param(("lookup", "--repo", ".", "--leaf", "modules/tickets/feat/99-absent.md"), id="absent"),
        pytest.param(("map", "--repo", "."), id="map-without-mode"),
        pytest.param(("map", "--repo", ".", "--write", "--check"), id="map-two-modes"),
        pytest.param(("map", "--write"), id="map-without-repo"),
        pytest.param(("map", "--repo", ".", "--check", "--leaf", "x"), id="map-with-leaf"),
    ],
)
def test_a_usage_error_of_map_or_lookup_exits_3(tmp_path: Path, args: tuple[str, ...]) -> None:
    repo, _ = base_repo(tmp_path / "r")
    fixed = tuple(str(repo) if item == "." else item for item in args)
    result = run_tool(*fixed)
    assert result.code == 3, result.stdout + result.stderr
    assert result.stdout == ""
