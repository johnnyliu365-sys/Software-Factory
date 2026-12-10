"""Ticket ownership: the map from feature to owning ticket, the lookup, the refusing gate and the pre-push check.

usage:
  python ticket_ownership.py map      --repo DIR (--write | --check)
  python ticket_ownership.py lookup   --repo DIR --leaf PATH
  python ticket_ownership.py gate     --repo DIR --base REV --candidate REV
  python ticket_ownership.py pre-push --repo DIR

The one home of the grammar, the map, the lines and the exit codes is references/ticket-ownership.md.
The boundary block is read by the reading in spec_bundle_runner.py beside this file, so the boundary
grammar keeps one home. Exit codes: 0 pass, 1 red, 2 tool fault, 3 usage error. Standard library only.
"""

from __future__ import annotations

import fnmatch
import importlib
import json
import os
import re
import subprocess
import sys
import traceback
import unicodedata
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING, Final

if TYPE_CHECKING:
    import spec_bundle_runner as runner

MAP_PATH: Final[str] = "modules/tickets/ownership-map.json"
TICKET_TREE: Final[str] = "modules/tickets"
CONTENT_MODES: Final[frozenset[str]] = frozenset({"100644", "100755"})
OWNERSHIP_BLOCK: Final[re.Pattern[str]] = re.compile(r"```johnny-ownership\r?\n(.*?)```", re.DOTALL)
LOOKUP_BLOCK: Final[re.Pattern[str]] = re.compile(r"```johnny-ownership-lookup\r?\n(.*?)```", re.DOTALL)
OBJECT_ID: Final[re.Pattern[str]] = re.compile(r"[0-9a-f]{40}|[0-9a-f]{64}")
OBJECT_HEADER: Final[re.Pattern[str]] = re.compile(r"([0-9a-f]{40}|[0-9a-f]{64}) ([a-z]+) ([0-9]+)")
DECLARED: Final[str] = "DECLARED"
UNDECLARED: Final[str] = "UNDECLARED"
UNPARSABLE: Final[str] = "UNPARSABLE"
REFS_HEADS: Final[str] = "refs/heads/"
HOST_GIT_VARIABLES: Final[frozenset[str]] = frozenset(
    {
        "GIT_DIR",
        "GIT_WORK_TREE",
        "GIT_INDEX_FILE",
        "GIT_COMMON_DIR",
        "GIT_PREFIX",
        "GIT_OBJECT_DIRECTORY",
        "GIT_ALTERNATE_OBJECT_DIRECTORIES",
    }
)

# command -> (options that take a value, options that are flags)
COMMANDS: Final[dict[str, tuple[frozenset[str], frozenset[str]]]] = {
    "map": (frozenset({"--repo"}), frozenset({"--write", "--check"})),
    "lookup": (frozenset({"--repo", "--leaf"}), frozenset()),
    "gate": (frozenset({"--repo", "--base", "--candidate"}), frozenset()),
    "pre-push": (frozenset({"--repo"}), frozenset()),
}


class ToolFault(Exception):
    """git cannot be run, a query fails, a file cannot be read or written: exit 2, never a red."""


class UsageError(Exception):
    """A command line that is not of the form in the docstring: exit 3."""


class BlockUnparsable(ValueError):
    """An ownership or ownership-lookup block that is there but does not parse."""


def load_runner() -> None:
    """Import the boundary reading that sits beside this file as `runner`; a runner that cannot be imported is a fault.

    With -I the script's own folder is not on sys.path, so it is put there. This runs inside main's handlers,
    so an absent or broken sibling exits 2 with the reason on standard error, never a traceback that exits 1.
    """
    folder = str(Path(__file__).resolve().parent)
    if folder not in sys.path:
        sys.path.insert(0, folder)
    try:
        module = importlib.import_module("spec_bundle_runner")
    except (Exception, SystemExit) as error:  # a runner that raises, or exits, at import is not a runner
        raise ToolFault(f"spec_bundle_runner.py beside this script cannot be imported: {error!r}") from error
    globals()["runner"] = module


# ------------------------------------------------------------------------------------- small helpers


def escape(text: str) -> str:
    """A subject on one line: each character that is not printable in its unicode_escape form."""
    return "".join(
        character if character.isprintable() else character.encode("unicode_escape").decode("ascii")
        for character in text
    )


def decode(data: bytes) -> str:
    return data.decode("utf-8", errors="replace")


def is_leaf_path(path: str) -> bool:
    parts = path.split("/")
    return (
        len(parts) >= 4
        and parts[0] == "modules"
        and parts[1] == "tickets"
        and all(parts)
        and parts[-1].endswith(".md")
        and parts[-1] != "README.md"
    )


def normal_form(name: str) -> str:
    folded = unicodedata.normalize("NFKC", name).casefold()
    kept: list[str] = []
    separator = False
    for character in folded:
        if character.isalnum():
            if separator and kept:
                kept.append("-")
            separator = False
            kept.append(character)
        else:
            separator = True
    return "".join(kept)


def emit(lines: Sequence[str]) -> None:
    """Write the report in one piece; a report that cannot be written is a fault, never a red."""
    data = "".join(line + "\n" for line in lines).encode("utf-8", errors="replace")
    try:
        descriptor = sys.stdout.fileno()
        view = memoryview(data)
        while len(view) > 0:
            written = os.write(descriptor, view)
            view = view[written:]
    except (OSError, ValueError) as error:
        raise ToolFault(f"standard output cannot be written: {error}") from error


# ---------------------------------------------------------------------------------------------- git


def git_environment() -> dict[str, str]:
    return {key: value for key, value in os.environ.items() if key not in HOST_GIT_VARIABLES}


def git(repo: Path, *args: str, stdin: bytes | None = None) -> bytes:
    try:
        completed = subprocess.run(
            ["git", "-C", str(repo), *args],
            input=stdin if stdin is not None else b"",
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            env=git_environment(),
            check=False,
        )
    except OSError as error:
        raise ToolFault(f"git cannot be started: {error}") from error
    if completed.returncode != 0:
        detail = decode(completed.stderr).strip().splitlines()
        raise ToolFault(f"git {' '.join(args[:2])} failed ({completed.returncode}): {detail[-1] if detail else ''}")
    return completed.stdout


def resolve_commit(repo: Path, revision: str) -> str:
    if revision.startswith("-"):
        raise ToolFault(f"a revision cannot start with a dash, so it names no commit: {revision!r}")
    return decode(git(repo, "rev-parse", "--verify", "--quiet", f"{revision}^{{commit}}")).strip()


def read_blobs(repo: Path, object_ids: Sequence[str]) -> dict[str, bytes]:
    """The bytes of each blob, in one git process; a blob that is missing is a fault."""
    wanted = sorted(set(object_ids))
    if not wanted:
        return {}
    output = git(repo, "cat-file", "--batch", stdin="".join(f"{item}\n" for item in wanted).encode("ascii"))
    blobs: dict[str, bytes] = {}
    position = 0
    for requested in wanted:
        end = output.find(b"\n", position)
        if end < 0:
            raise ToolFault(f"git cat-file ended before {requested}")
        header = output[position:end].decode("ascii", errors="replace")
        position = end + 1
        found = OBJECT_HEADER.fullmatch(header)
        if found is None or found.group(2) != "blob":
            raise ToolFault(f"the blob {requested} cannot be read: {header}")
        size = int(found.group(3))
        blobs[requested] = output[position : position + size]
        position += size + 1
    return blobs


def tree_entries(repo: Path, commit: str) -> dict[str, tuple[str, str]]:
    """Every entry under modules/tickets at a commit: path -> (mode, object id)."""
    output = git(repo, "ls-tree", "-r", "-z", "--full-tree", commit, "--", TICKET_TREE)
    entries: dict[str, tuple[str, str]] = {}
    for record in output.split(b"\0"):
        if not record:
            continue
        meta, separator, raw_path = record.partition(b"\t")
        fields = meta.decode("ascii", errors="replace").split(" ")
        if not separator or len(fields) != 3:
            raise ToolFault(f"git ls-tree gave a record that is not <mode> <type> <id> TAB <path>: {record!r}")
        entries[decode(raw_path)] = (fields[0], fields[2])
    return entries


def index_entries(repo: Path) -> dict[str, tuple[str, str]]:
    """Every entry under modules/tickets in the index: path -> (mode, object id)."""
    output = git(repo, "ls-files", "-z", "-s", "--", TICKET_TREE)
    entries: dict[str, tuple[str, str]] = {}
    for record in output.split(b"\0"):
        if not record:
            continue
        meta, separator, raw_path = record.partition(b"\t")
        fields = meta.decode("ascii", errors="replace").split(" ")
        if not separator or len(fields) != 3:
            raise ToolFault(f"git ls-files gave a record that is not <mode> <id> <stage> TAB <path>: {record!r}")
        if fields[2] != "0":
            raise ToolFault(f"the path {escape(decode(raw_path))} is unmerged")
        entries[decode(raw_path)] = (fields[0], fields[1])
    return entries


@dataclass(frozen=True)
class DiffEntry:
    status: str
    old_mode: str
    new_mode: str
    old_id: str
    new_id: str
    path: str


def diff_entries(repo: Path, base: str, candidate: str) -> list[DiffEntry]:
    output = git(
        repo,
        "diff",
        "--raw",
        "-z",
        "--no-renames",
        "--no-abbrev",
        "--ignore-submodules=none",
        base,
        candidate,
        "--",
        TICKET_TREE,
    )
    parts = output.split(b"\0")
    entries: list[DiffEntry] = []
    index = 0
    while index < len(parts):
        head = parts[index]
        index += 1
        if not head:
            continue
        fields = head.decode("ascii", errors="replace").lstrip(":").split(" ")
        if not head.startswith(b":") or len(fields) != 5 or index >= len(parts):
            raise ToolFault(f"git diff gave a record that is not a raw entry: {head!r}")
        status = fields[4]
        if status not in ("A", "M", "D", "T"):
            raise ToolFault(f"git diff gave the status {status!r}")
        entries.append(DiffEntry(status, fields[0], fields[1], fields[2], fields[3], decode(parts[index])))
        index += 1
    return entries


# ------------------------------------------------------------------------------------ the blocks


@dataclass(frozen=True)
class Leaf:
    path: str
    boundary_status: str
    paths: tuple[str, ...]
    ownership_status: str
    ownership_detail: str
    features: tuple[str, ...]


def parse_ownership(body: str) -> tuple[str, ...]:
    forms: list[str] = []
    for raw in body.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            raise BlockUnparsable(f"a line is not key = value: {line!r}")
        key, value = (part.strip() for part in line.split("=", 1))
        if key != "feature":
            raise BlockUnparsable(f"unknown key {key!r}")
        if not value:
            raise BlockUnparsable("a feature name is blank")
        form = normal_form(value)
        if not form:
            raise BlockUnparsable(f"the feature name {value!r} is blank after normalisation")
        if form in forms:
            raise BlockUnparsable(f"the feature {form!r} is named twice")
        forms.append(form)
    if not forms:
        raise BlockUnparsable("no feature name")
    return tuple(sorted(forms))


def parse_lookup(body: str) -> list[tuple[str, str]]:
    listed: list[tuple[str, str]] = []
    for raw in body.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            raise BlockUnparsable(f"a line is not key = value: {line!r}")
        key, value = (part.strip() for part in line.split("=", 1))
        if key != "candidate":
            raise BlockUnparsable(f"unknown key {key!r}")
        leaf_path, _, reason = value.partition("|")
        leaf_path = leaf_path.strip()
        if not leaf_path:
            raise BlockUnparsable("a candidate has an empty leaf path")
        if any(leaf_path == earlier for earlier, _ in listed):
            raise BlockUnparsable(f"the candidate {leaf_path!r} is given twice")
        listed.append((leaf_path, reason.strip()))
    return listed


def block_body(pattern: re.Pattern[str], text: str) -> str | None:
    found = pattern.search(text)
    return None if found is None else found.group(1)


def read_leaf(path: str, text: str) -> Leaf:
    boundary_body = block_body(runner.BLOCK, text)
    boundary_status = UNDECLARED
    paths: tuple[str, ...] = ()
    if boundary_body is not None:
        try:
            boundary = runner.parse_block(boundary_body)
            boundary_status = DECLARED
            paths = tuple(sorted(set(boundary.modify + boundary.create + boundary.delete)))
        except runner.BoundaryUnparsable:
            boundary_status = UNPARSABLE
    ownership_body = block_body(OWNERSHIP_BLOCK, text)
    ownership_status = UNDECLARED
    ownership_detail = ""
    features: tuple[str, ...] = ()
    if ownership_body is not None:
        try:
            features = parse_ownership(ownership_body)
            ownership_status = DECLARED
        except BlockUnparsable as error:
            ownership_status = UNPARSABLE
            ownership_detail = str(error)
    return Leaf(path, boundary_status, paths, ownership_status, ownership_detail, features)


def blocks_changed(old_text: str, new_text: str) -> bool:
    for pattern in (runner.BLOCK, OWNERSHIP_BLOCK):
        if block_body(pattern, old_text) != block_body(pattern, new_text):
            return True
    return False


# ------------------------------------------------------------------------------------- the overlap


def has_wildcard(component: str) -> bool:
    return any(character in component for character in runner.WILDCARDS)


def components_compatible(left: str, right: str) -> bool:
    left = left.casefold()
    right = right.casefold()
    wild_left = has_wildcard(left)
    wild_right = has_wildcard(right)
    if wild_left and wild_right:
        return True
    if wild_left:
        return fnmatch.fnmatchcase(right, left)
    if wild_right:
        return fnmatch.fnmatchcase(left, right)
    return left == right


def entries_overlap(left: str, right: str) -> bool:
    first = runner.pattern_components(left)
    second = runner.pattern_components(right)
    if first is None or second is None:
        return False
    for index in range(max(len(first), len(second)) + 1):
        reached_first = index < len(first) and first[index] == runner.RECURSIVE
        reached_second = index < len(second) and second[index] == runner.RECURSIVE
        if reached_first or reached_second:
            return True
        if index >= len(first) or index >= len(second):
            return index >= len(first) and index >= len(second)
        if not components_compatible(first[index], second[index]):
            return False
    return True


def paths_overlap(ours: Sequence[str], theirs: Sequence[str]) -> bool:
    return any(entries_overlap(mine, other) for mine in ours for other in theirs)


def candidates_of(leaf: Leaf, others: Sequence[Leaf]) -> list[str]:
    found: list[str] = []
    for other in sorted(others, key=lambda item: item.path):
        shared = other.ownership_status == DECLARED and bool(set(other.features) & set(leaf.features))
        by_path = (
            other.boundary_status == DECLARED
            and leaf.boundary_status == DECLARED
            and paths_overlap(leaf.paths, other.paths)
        )
        if shared or by_path:
            found.append(other.path)
    return found


# ------------------------------------------------------------------------------------------ judging


@dataclass(frozen=True)
class Verdict:
    candidates: list[str]
    reds: list[str]


def judge_leaf(path: str, text: str, others: Sequence[Leaf]) -> Verdict:
    """Reference section 6.3 item 2 for one leaf, against the other ticket leaves."""
    leaf = read_leaf(path, text)
    subject = escape(path)
    reds: list[str] = []
    if leaf.boundary_status != DECLARED:
        reds.append(f"BOUNDARY_UNREADABLE {subject}: {leaf.boundary_status}")
    if leaf.ownership_status == UNDECLARED:
        reds.append(f"OWNERSHIP_MISSING {subject}: no johnny-ownership block")
    elif leaf.ownership_status == UNPARSABLE:
        reds.append(f"OWNERSHIP_UNPARSABLE {subject}: {escape(leaf.ownership_detail)}")
    listed: list[tuple[str, str]] = []
    lookup_body = block_body(LOOKUP_BLOCK, text)
    if lookup_body is None:
        reds.append(f"LOOKUP_MISSING {subject}: no johnny-ownership-lookup block")
    else:
        try:
            listed = parse_lookup(lookup_body)
        except BlockUnparsable as error:
            reds.append(f"LOOKUP_UNPARSABLE {subject}: {escape(str(error))}")
    candidates: list[str] = []
    if leaf.boundary_status == DECLARED and leaf.ownership_status != UNPARSABLE:
        candidates = candidates_of(leaf, others)
    if not reds:
        reasons = dict(listed)
        for candidate in candidates:
            if candidate not in reasons:
                reds.append(f"CANDIDATE_MISSING {subject}: {escape(candidate)}")
            elif not reasons[candidate]:
                reds.append(f"REASON_MISSING {subject}: {escape(candidate)}")
        for name, _ in listed:
            if name not in candidates:
                reds.append(f"CANDIDATE_EXTRA {subject}: {escape(name)}")
    return Verdict(candidates, reds)


# ---------------------------------------------------------------------------------------- the map


def build_map(leaves: Sequence[Leaf]) -> bytes:
    ordered = sorted(leaves, key=lambda item: item.path)
    tickets: list[dict[str, object]] = []
    features: dict[str, list[str]] = {}
    for leaf in ordered:
        tickets.append(
            {
                "leaf": leaf.path,
                "boundary": leaf.boundary_status,
                "paths": list(leaf.paths) if leaf.boundary_status == DECLARED else [],
                "ownership": leaf.ownership_status,
                "features": list(leaf.features) if leaf.ownership_status == DECLARED else [],
            }
        )
        if leaf.ownership_status == DECLARED:
            for form in leaf.features:
                features.setdefault(form, []).append(leaf.path)
    document: dict[str, object] = {
        "schema": 1,
        "tickets": tickets,
        "features": {form: sorted(paths) for form, paths in features.items()},
    }
    return (json.dumps(document, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")


def leaves_from(entries: dict[str, tuple[str, str]], blobs: dict[str, bytes]) -> list[Leaf]:
    return [
        read_leaf(path, decode(blobs[object_id]))
        for path, (mode, object_id) in sorted(entries.items())
        if is_leaf_path(path) and mode in CONTENT_MODES
    ]


def work_tree_leaves(repo: Path) -> list[Leaf]:
    """The leaves of the index, read from the files of the work tree."""
    leaves: list[Leaf] = []
    for path, (mode, _) in sorted(index_entries(repo).items()):
        if not is_leaf_path(path) or mode not in CONTENT_MODES:
            continue
        try:
            data = (repo / path).read_bytes()
        except OSError as error:
            raise ToolFault(f"the file {escape(path)} cannot be read: {error}") from error
        leaves.append(read_leaf(path, decode(data)))
    return leaves


def map_of_work_tree(repo: Path) -> tuple[bytes, int]:
    leaves = work_tree_leaves(repo)
    return build_map(leaves), len(leaves)


def command_map(repo: Path, write: bool) -> int:
    built, count = map_of_work_tree(repo)
    target = repo / MAP_PATH
    if write:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(built)
        except OSError as error:
            raise ToolFault(f"the map cannot be written: {error}") from error
        emit([f"MAP WRITTEN {count}"])
        return 0
    try:
        current = target.read_bytes().replace(b"\r\n", b"\n") if target.is_file() else None
    except OSError as error:
        raise ToolFault(f"the map cannot be read: {error}") from error
    if current == built:
        emit([f"MAP OK {count}"])
        return 0
    emit([f"MAP_STALE {MAP_PATH}: differs from the map built from the leaves"])
    return 1


# ------------------------------------------------------------------------------------- the lookup


def command_lookup(repo: Path, leaf_path: str) -> int:
    try:
        text = decode((repo / leaf_path).read_bytes())
    except OSError as error:
        raise ToolFault(f"the file {escape(leaf_path)} cannot be read: {error}") from error
    others = [leaf for leaf in work_tree_leaves(repo) if leaf.path != leaf_path]
    verdict = judge_leaf(leaf_path, text, others)
    lines = [f"CANDIDATE {escape(candidate)}" for candidate in verdict.candidates]
    lines.extend(verdict.reds)
    if verdict.reds:
        lines.append(f"LOOKUP FAIL ({len(verdict.reds)})")
        emit(lines)
        return 1
    lines.append(f"LOOKUP PASS {len(verdict.candidates)}")
    emit(lines)
    return 0


# --------------------------------------------------------------------------------------- the gate


def gate_lines(repo: Path, base_revision: str, candidate_revision: str) -> list[str]:
    """Reference section 6.3; the last line is OWNERSHIP PASS or OWNERSHIP FAIL (<n>)."""
    base = resolve_commit(repo, base_revision)
    candidate = resolve_commit(repo, candidate_revision)
    entries = diff_entries(repo, base, candidate)
    candidate_tree = tree_entries(repo, candidate)
    wanted: list[str] = [object_id for path, (mode, object_id) in candidate_tree.items() if is_leaf_path(path) and mode in CONTENT_MODES]
    map_entry = candidate_tree.get(MAP_PATH)
    if map_entry is not None and map_entry[0] in CONTENT_MODES:
        wanted.append(map_entry[1])
    for entry in entries:
        if is_leaf_path(entry.path) and entry.status != "D" and entry.new_mode in CONTENT_MODES:
            wanted.append(entry.new_id)
            if entry.status in ("M", "T") and entry.old_mode in CONTENT_MODES:
                wanted.append(entry.old_id)
    blobs = read_blobs(repo, wanted)
    base_leaves: list[Leaf] | None = None
    reds: list[str] = []
    for entry in entries:
        if not is_leaf_path(entry.path) or entry.status == "D":
            continue
        if entry.new_mode not in CONTENT_MODES:
            reds.append(f"LEAF_NOT_A_FILE {escape(entry.path)}: mode {escape(entry.new_mode)}")
            continue
        text = decode(blobs[entry.new_id])
        if (
            entry.status in ("M", "T")
            and entry.old_mode in CONTENT_MODES
            and not blocks_changed(decode(blobs[entry.old_id]), text)
        ):
            continue
        if base_leaves is None:
            base_tree = tree_entries(repo, base)
            base_blobs = read_blobs(
                repo, [object_id for path, (mode, object_id) in base_tree.items() if is_leaf_path(path) and mode in CONTENT_MODES]
            )
            base_leaves = leaves_from(base_tree, base_blobs)
        others = [leaf for leaf in base_leaves if leaf.path != entry.path]
        reds.extend(judge_leaf(entry.path, text, others).reds)
    built = build_map(leaves_from(candidate_tree, blobs))
    held = blobs[map_entry[1]] if map_entry is not None and map_entry[0] in CONTENT_MODES else None
    if held is None or held.replace(b"\r\n", b"\n") != built:
        reds.append(f"MAP_STALE {MAP_PATH}: differs from the map built from the leaves at the candidate")
    if reds:
        return [*reds, f"OWNERSHIP FAIL ({len(reds)})"]
    return ["OWNERSHIP PASS"]


def command_gate(repo: Path, base: str, candidate: str) -> int:
    lines = gate_lines(repo, base, candidate)
    emit(lines)
    return 0 if lines[-1] == "OWNERSHIP PASS" else 1


# ------------------------------------------------------------------------------------- pre-push


@dataclass(frozen=True)
class PushLine:
    local_ref: str
    local_id: str
    remote_ref: str
    remote_id: str


def parse_push_input(data: bytes) -> list[PushLine]:
    pieces = decode(data).split("\n")
    if pieces and pieces[-1] == "":
        pieces.pop()
    lines: list[PushLine] = []
    for piece in pieces:
        text = piece[:-1] if piece.endswith("\r") else piece
        fields = text.split(" ")
        if len(fields) != 4 or not all(fields):
            raise ToolFault(f"a line of the push is not four fields separated by single spaces: {escape(text)!r}")
        local_ref, local_id, remote_ref, remote_id = fields
        if (
            OBJECT_ID.fullmatch(local_id) is None
            or OBJECT_ID.fullmatch(remote_id) is None
            or len(local_id) != len(remote_id)
        ):
            raise ToolFault(f"a line of the push has an object id that is not 40 or 64 lower-case hex digits of one length: {escape(text)!r}")
        lines.append(PushLine(local_ref, local_id, remote_ref, remote_id))
    return lines


def first_parent(repo: Path, commit: str) -> str | None:
    tokens = decode(git(repo, "rev-list", "--parents", "-n", "1", commit)).split()
    return tokens[1] if len(tokens) > 1 else None


def command_pre_push(repo: Path, data: bytes) -> int:
    pushed = parse_push_input(data)
    lines: list[str] = []
    failed = 0
    judged = 0
    for item in pushed:
        subject = escape(item.remote_ref)
        if not item.remote_ref.startswith(REFS_HEADS):
            lines.append(f"SKIP {subject}: not a branch")
            continue
        if set(item.local_id) == {"0"}:
            lines.append(f"SKIP {subject}: deletion")
            continue
        candidate = resolve_commit(repo, item.local_id)
        if set(item.remote_id) == {"0"}:
            parent = first_parent(repo, candidate)
            has_tickets = bool(decode(git(repo, "ls-tree", candidate, "--", TICKET_TREE)).strip())
            if parent is None:
                if not has_tickets:
                    lines.append(f"SKIP {subject}: no ticket tree")
                    continue
                raise ToolFault(f"the new branch {subject} is a commit without a parent whose tree holds {TICKET_TREE}")
            base = parent
        else:
            base = item.remote_id
        resolve_commit(repo, base)
        gate = gate_lines(repo, base, item.local_id)
        judged += 1
        lines.append(f"REF {subject} {base} {item.local_id}")
        lines.extend(gate)
        if gate[-1] != "OWNERSHIP PASS":
            failed += 1
    if failed:
        lines.append(f"PUSH FAIL ({failed})")
        emit(lines)
        return 1
    lines.append(f"PUSH PASS {judged}")
    emit(lines)
    return 0


# ---------------------------------------------------------------------------------- command line


def parse_arguments(argv: Sequence[str]) -> tuple[str, dict[str, str], set[str]]:
    if not argv:
        raise UsageError("give a command")
    command = argv[0]
    if command not in COMMANDS:
        raise UsageError(f"unknown command {command!r}")
    valued, flags = COMMANDS[command]
    values: dict[str, str] = {}
    given: set[str] = set()
    index = 1
    while index < len(argv):
        token = argv[index]
        index += 1
        if token in valued:
            if token in values:
                raise UsageError(f"{token} is given twice")
            if index >= len(argv) or argv[index].startswith("--"):
                raise UsageError(f"{token} has no value")
            values[token] = argv[index]
            index += 1
        elif token in flags:
            if token in given:
                raise UsageError(f"{token} is given twice")
            given.add(token)
        elif token.startswith("--"):
            raise UsageError(f"{token} is not an option of {command}")
        else:
            raise UsageError(f"extra argument {token!r}")
    for option in sorted(valued):
        if option not in values:
            raise UsageError(f"{option} is missing")
    if command == "map" and len(given) != 1:
        raise UsageError("give exactly one of --write and --check")
    if not Path(values["--repo"]).is_dir():
        raise UsageError(f"--repo is not a directory: {values['--repo']!r}")
    return command, values, given


def require_top_of_work_tree(repo: Path) -> None:
    """The pathspecs of the git queries are relative to --repo, so a subdirectory would judge nothing and pass."""
    prefix = decode(git(repo, "rev-parse", "--show-prefix")).strip()
    if prefix:
        raise ToolFault(f"--repo is not the top of its work tree (it is {prefix!r} below it): {str(repo)!r}")


def run(argv: Sequence[str]) -> int:
    command, values, given = parse_arguments(argv)
    repo = Path(values["--repo"])
    require_top_of_work_tree(repo)
    if command == "map":
        return command_map(repo, "--write" in given)
    if command == "lookup":
        leaf_path = values["--leaf"]
        if not is_leaf_path(leaf_path) or not (repo / leaf_path).is_file():
            raise UsageError(f"--leaf is not a ticket leaf that is a file in the work tree: {leaf_path!r}")
        return command_lookup(repo, leaf_path)
    if command == "gate":
        return command_gate(repo, values["--base"], values["--candidate"])
    try:
        data = sys.stdin.buffer.read()
    except (OSError, ValueError) as error:
        raise ToolFault(f"standard input cannot be read: {error}") from error
    return command_pre_push(repo, data)


def main(argv: Sequence[str]) -> int:
    try:
        load_runner()
        return run(argv)
    except UsageError as error:
        print(__doc__.split("\n\n")[1] if __doc__ else "", file=sys.stderr)
        print(f"ticket_ownership.py: usage error: {error}", file=sys.stderr)
        return 3
    except ToolFault as error:
        print(f"ticket_ownership.py: tool fault: {error}", file=sys.stderr)
        return 2
    except Exception:  # an unexpected error is a tool fault, never a pass or a red
        traceback.print_exc()
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
