#!/usr/bin/env python3
"""Recompute and check the (revision, digest) pins of Markdown index tables.

Usage: index_pins.py (--check | --write) [--root DIR] [--json PATH]
                     [--sealed-state WORD] [--tree REV [--moved-from OLD]] [<index.md> ...]

An index row pins a leaf file with two cells that carry no human judgement:

    revision = the commit that last changed the leaf   (git log -1 -- <leaf>)
    digest   = sha256 of the leaf bytes at that commit (git show <revision>:<leaf>)

Row format (header cell names are case-insensitive; a prefix before `revision`,
`digest` and `leaf` groups several pins in one row):

    | id | kind | state | revision    | digest        | leaf      |
    | -- | ---- | ----- | ----------- | ------------- | --------- |
    | a1 | spec | open  | git:<40hex> | sha256:<64hex> | path.md  |

Behaviour:
  --check  report only; exit 1 when any row drifted or is defective
  --write  recompute the two cells in place; exit 1 when defective rows remain

Only the two pin cells of existing rows are rewritten. Rows are never added or
removed, other cells, other lines and the line endings are left untouched, and the
existing `git:` / `sha256:` prefix and backtick spelling of each cell is kept. Rows
whose whole state cell (stripped, case-insensitive) equals the sealed word (default
SEALED) are never repinned; their digest must verify under the recorded revision or the
row is a defect. The sealed word must not be empty or blank.

The content pin (ticket 88, reference project-hooks.md): a row whose revision cell is the word `same-commit` pins
the leaf's bytes as they are staged (the blob of `git ls-files -s` at stage 0), so a leaf and its row are written in
one commit. Its digest cell keeps `sha256:<64 hex>`. `--check` and `--write` judge such a row with the existing
codes and lines and never ask git for the leaf's history; a row of the commit kind is read and judged as before.

`--check --tree REV [--moved-from OLD]` is the check of a commit: it reads only the tree of REV (not the work tree
and not the index), judges the content rows of the ticket index files `modules/tickets/<folder>/README.md`, and
prints `COMMIT PASS <n>` (exit 0) or `COMMIT REFUSED (<k>)`, a `why:` line, one line per red row and one `fix:`
line per code present (exit 1). `--moved-from OLD` leaves out a red row that came in from a remote unchanged.
A revision that names nothing is a tool fault (exit 2) that prints nothing on standard output.

Defects (exit 1): ROW_SHAPE_MISMATCH, ORPHAN_PINNED_ROW, SEALED_PIN_INVALID,
SEALED_REV_NOT_COMMIT, SEALED_PIN_MISSING, SKIP_UNRESOLVED, SKIP_UNTRACKED,
SKIP_NO_PATH_IN_CELL, SKIP_NO_HASH_IN_CELL, SKIP_NO_BLOB.

SEALED_REV_NOT_COMMIT: the revision cell of a sealed row names a tag object (git peels an
annotated tag to the commit it points at, so the digest could still verify); a pin records the
commit itself, so the row is a red, found with `git cat-file -t` before any blob is read. A
revision that names a blob or a tree, or no object at all, stays SEALED_PIN_INVALID.

An unborn `HEAD` (a repository with no commit) is a tool fault, exit 2, never a red: git cannot
serve a history that does not exist, so `git log -1 -- <leaf>` fails and its message is printed.

Every git child runs with `--no-replace-objects`, `-c core.quotepath=false`,
`GIT_NO_REPLACE_OBJECTS=1` and `GIT_NO_LAZY_FETCH=1`, without the thirteen
repository-selecting `GIT_*` variables of the wave-2 gates (`GIT_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE`,
`GIT_OBJECT_DIRECTORY`, `GIT_ALTERNATE_OBJECT_DIRECTORIES`, `GIT_NAMESPACE`, `GIT_CEILING_DIRECTORIES`,
`GIT_COMMON_DIR`, `GIT_PREFIX`, `GIT_QUARANTINE_PATH`, `GIT_REPLACE_REF_BASE`, `GIT_GRAFT_FILE`,
`GIT_SHALLOW_FILE`) and without the `GIT_CONFIG*` and `GIT_TEST_*` variables. `git ls-files` runs with `-z`, so a tracked
leaf whose name is not ASCII resolves. Every printed subject is escaped to one line.

Fault versus red: a git failure that stems from the environment (git cannot run, the
object store or the index is unreadable, `git log`, `git ls-files`, the shallow-boundary
query or a blob read that fails although its revision and tree check out) is a tool fault,
exit 2 with git's own stderr. A failure that stems from an index row or the work tree is a
red, exit 1: the script checks that the recorded revision is a commit and that its tree
lists the leaf before it reads the blob, so a sealed row failing either check is
SEALED_PIN_INVALID and an open row whose tracked leaf is absent from the tree of its last
commit is SKIP_NO_BLOB.

The revision recorded in a sealed row that is missing from the object store of a shallow
repository is SHALLOW_HISTORY (exit 2), not a red, because it may be a real commit beyond the
boundary; in a complete repository the same missing revision stays SEALED_PIN_INVALID. An open
row never needs its recorded revision object: its drift decision uses the recorded digest and
the leaf's current revision, so a stale open row whose recorded revision predates the boundary
stays STALE (exit 1) and --write repairs it; only an open row whose leaf's current revision
lies beyond the boundary is SHALLOW_HISTORY. The boundary file is read through
`git rev-parse --git-common-dir`, so a linked work tree of a shallow clone raises it too, and
git reporting a shallow repository without that file is a tool fault.

Exit codes: 0 all pins current, 1 drift or defect, 2 tool fault (SHALLOW_HISTORY: a
shallow clone whose history would pin the boundary commit; git cannot be started; not
inside a git repository; --root missing or not a directory; an environment git query
fails and exits 2 with git's message (`git log -1 -- <leaf>`, `git ls-files`, the single
shallow-boundary `git rev-parse`, `git show <revision>:<leaf>` after the revision and
tree checks passed, an unborn HEAD), never a defect such as SKIP_UNTRACKED; the --json path cannot be
written; any other unexpected error), 3 usage error (bad option, missing mode, empty
--sealed-state, index argument that is not a file, index file that is not UTF-8). The
console encoding never changes an exit code: stdout and stderr keep the host encoding
but escape what it cannot encode.
"""
from __future__ import annotations

import hashlib
import io
import json
import os
import posixpath
import re
import subprocess
import sys
from collections.abc import Sequence
from dataclasses import asdict, dataclass, field
from enum import Enum
from pathlib import Path
from typing import NewType

USAGE = (
    "usage: index_pins.py (--check | --write) [--root DIR] [--json PATH] [--sealed-state WORD] "
    "[--tree REV [--moved-from OLD]] [<index.md> ...]"
)

LEAF_COLUMN_SUFFIXES = ("leaf",)
DEFAULT_SEALED_STATE = "SEALED"

_SHA40 = re.compile(r"(?<![0-9a-f])[0-9a-f]{40}(?![0-9a-f])")
_HEX64 = re.compile(r"(?<![0-9a-f])[0-9a-f]{64}(?![0-9a-f])")
# Loose match so a hash of the wrong length is still found and replaced in place
# instead of falling back to a whole-cell rewrite that would lose its prefix.
_LOOSE_HEX = re.compile(r"(?<![0-9a-fA-F])[0-9a-fA-F]{20,}(?![0-9a-fA-F])")
# A cell counts as a pin only with a prefix and a fixed-length hex; bare hex,
# `sha256=` and commit ids mentioned in prose are text, not pins.
_PIN_GIT = re.compile(r"git:[0-9a-f]{40}(?![0-9a-fA-F])")
_PIN_SHA256 = re.compile(r"sha256:[0-9a-f]{64}(?![0-9a-fA-F])")
_PIN_PREFIX_HEX = re.compile(r"(git:|sha256:)([0-9a-fA-F]+)")
_SAME_COMMIT = "same-commit"
_INDEX_FILE = re.compile(r"modules/tickets/[^/]+/README\.md")
_BLOB_MODES = ("100644", "100755")
# The modes of a stage-0 entry that holds a blob (a symbolic link is a blob of its link text).
_STAGED_BLOB_MODES = ("100644", "100755", "120000")
WHY_LINE = (
    "why: this check keeps the ticket index and the tickets saying the same thing, so that no one who reads the index "
    "is misled"
)


class RedCode(Enum):
    """The three codes of a red row of the check of a commit, in the order of the reference's table."""

    MISMATCH = "INDEX_PIN_MISMATCH"
    NO_LEAF = "INDEX_PIN_NO_LEAF"
    SEALED = "INDEX_PIN_SEALED"


TREE_FIXES: tuple[tuple[RedCode, str], ...] = (
    (RedCode.MISMATCH,
     "fix: in the project's top folder, git add the ticket files you changed, run py -3 .githooks/index_pins.py --write "
     "(if py is not found, python3 or python in place of py -3), then git add each index file named above and commit "
     "again; a digest cell that has no hash first needs sha256: and 64 zeros"),
    (RedCode.NO_LEAF, "fix: stage the leaf or correct the leaf cell of the row, commit again"),
    (RedCode.SEALED, "fix: a sealed row's leaf does not change; restore the leaf, stage it, commit again"),
)

# What git printed for a revision, as an object id: the check of a commit passes only these inward.
ObjectId = NewType("ObjectId", str)
_MD_LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
_BACKTICKED = re.compile(r"`([^`]+)`")

DEFECTS = (
    "ROW_SHAPE_MISMATCH", "ORPHAN_PINNED_ROW", "SEALED_PIN_INVALID", "SEALED_REV_NOT_COMMIT",
    "SEALED_PIN_MISSING", "SKIP_UNRESOLVED", "SKIP_UNTRACKED", "SKIP_NO_PATH_IN_CELL",
    "SKIP_NO_HASH_IN_CELL", "SKIP_NO_BLOB",
)

# The list of the wave-2 gates (ticket 58 revision02): the thirteen names `evidence_gate.py` removes,
# every GIT_CONFIG* name (GIT_CONFIG, GIT_CONFIG_GLOBAL, GIT_CONFIG_COUNT and the like) and every
# GIT_TEST_* name. An inherited variable is an environment input and never changes a verdict.
GIT_SELECTING_VARIABLES = (
    "GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY",
    "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_NAMESPACE", "GIT_CEILING_DIRECTORIES",
    "GIT_COMMON_DIR", "GIT_PREFIX", "GIT_QUARANTINE_PATH", "GIT_REPLACE_REF_BASE",
    "GIT_GRAFT_FILE", "GIT_SHALLOW_FILE",
)
GIT_REMOVED_PREFIXES = ("GIT_CONFIG", "GIT_TEST_")
GIT_PREFIX_ARGS = ("--no-replace-objects", "-c", "core.quotepath=false")
_UNPRINTABLE = re.compile(r"[\x00-\x1f\x7f-\x9f  ]")


def git_environment() -> dict[str, str]:
    """The environment of every git child: no repository-selecting or configuration variable,
    replace refs ignored, no lazy fetch over the network."""
    selecting = set(GIT_SELECTING_VARIABLES)
    environment = {
        name: value for name, value in os.environ.items()
        if name.upper() not in selecting and not name.upper().startswith(GIT_REMOVED_PREFIXES)
    }
    environment["GIT_NO_REPLACE_OBJECTS"] = "1"
    environment["GIT_NO_LAZY_FETCH"] = "1"
    return environment


def one_line(text: str) -> str:
    """`text` with every control character and line separator written as an escape: one printed line."""
    return _UNPRINTABLE.sub(
        lambda match: f"\\x{ord(match.group()):02x}" if ord(match.group()) < 256 else f"\\u{ord(match.group()):04x}",
        text,
    )


class GitFault(Exception):
    """git cannot be started, or any git query the pins depend on failed: a tool fault."""


class ShallowHistory(Exception):
    """The recorded revision of a sealed row is missing from the object store of a shallow repository.

    The revision may be a real commit beyond the shallow boundary, so the row cannot be
    judged: SHALLOW_HISTORY, exit 2, never a red. Open rows never raise this: their drift
    decision does not need the recorded revision object.
    """

    def __init__(self, revision: str, leaf: str) -> None:
        super().__init__(revision)
        self.revision = revision
        self.leaf = leaf


class IndexUnreadable(Exception):
    """An index file cannot be read as UTF-8 text: a usage error."""


class StagedKind(Enum):
    """What the index holds at stage 0 for a path."""

    NO_ENTRY = "no entry"
    NOT_A_BLOB = "not a blob"
    BLOB = "blob"


@dataclass(frozen=True)
class StagedLeaf:
    """The answer of `Repo.staged_leaf`: the kind of the entry, its mode, and the sha256 of the blob when it is one."""

    kind: StagedKind
    mode: str | None = None
    digest: str | None = None


@dataclass
class Finding:
    index: str
    line: int
    prefix: str
    status: str
    leaf_raw: str | None = None
    leaf: str | None = None
    old_rev: str | None = None
    old_digest: str | None = None
    new_rev: str | None = None
    new_digest: str | None = None
    detail: str | None = None
    malformed: list[str] = field(default_factory=list)


class Repo:
    """A git work tree and the cached git queries the pins are computed from."""

    def __init__(self, root: Path) -> None:
        self.root = root.resolve()
        self._commits: dict[str, str | None] = {}
        self._digests: dict[tuple[str, str], str | None] = {}
        self.last_stderr = ""
        self._reasons: dict[tuple[str, str], str] = {}
        self._shallow: tuple[bool, set[str]] | None = None
        self._wrong_type: dict[str, str] = {}
        self._staged: dict[str, tuple[str, str]] | None = None
        self._staged_digests: dict[str, str] = {}

    def git_text(self, *args: str, stdin: str | None = None) -> tuple[int, str]:
        try:
            done = subprocess.run(
                ["git", *GIT_PREFIX_ARGS, *args], cwd=self.root, capture_output=True, text=True,
                encoding="utf-8", errors="replace", input=stdin, env=git_environment(),
            )
        except OSError as exc:
            raise GitFault(f"git cannot be started: {exc}") from exc
        self.last_stderr = (done.stderr or "").strip()
        return done.returncode, done.stdout or ""

    def current_commit_for(self, leaf: str) -> str | None:
        """The commit that last changed the leaf; None when git reports no history for it.

        A failing query (non-zero exit) is a tool fault, never an absent history.
        """
        if leaf not in self._commits:
            code, out = self.git_text("log", "-1", "--format=%H", "--", leaf)
            if code != 0:
                raise GitFault(f"git log -1 -- {leaf} failed with exit {code}: {self.last_stderr}")
            sha = out.strip()
            self._commits[leaf] = sha if len(sha) == 40 else None
        return self._commits[leaf]

    def is_commit(self, rev: str) -> bool:
        """True when `rev` resolves to a commit of this repository; False when it names no commit.

        A missing object or a non-commit object is an index-row fact (False); any other
        failure of the object store is a tool fault carrying git's message.
        """
        first_code, _ = self.git_text("cat-file", "-e", f"{rev}^{{commit}}")
        if first_code == 0:
            # `^{commit}` peels an annotated tag to its commit: the object itself must be the commit.
            code, out = self.git_text("cat-file", "-t", rev)
            if code != 0:
                raise GitFault(f"git cat-file -t {rev} failed with exit {code}: {self.last_stderr}")
            kind = out.strip()
            if kind != "commit":
                self._wrong_type[rev] = kind
                return False
            return True
        first = self.last_stderr
        code, out = self.git_text("cat-file", "--batch-check", stdin=rev + "\n")
        if code != 0:
            raise GitFault(f"git cat-file --batch-check {rev} failed with exit {code}: {self.last_stderr}")
        fields = out.split()
        if len(fields) >= 2 and fields[1] != "commit":
            return False
        raise GitFault(f"git cat-file -e {rev}^{{commit}} failed with exit {first_code}: {first}")

    def wrong_object_type(self, rev: str) -> str | None:
        """The type (`tag`) of a present object that peels to a commit but is not one; None otherwise."""
        return self._wrong_type.get(rev)

    def object_missing(self, rev: str) -> bool:
        """True when the object store holds no object named `rev`; a failing query is a tool fault."""
        code, out = self.git_text("cat-file", "--batch-check", stdin=rev + "\n")
        if code != 0:
            raise GitFault(f"git cat-file --batch-check {rev} failed with exit {code}: {self.last_stderr}")
        fields = out.split()
        return len(fields) >= 2 and fields[1] == "missing"

    def require_available(self, rev: str, leaf: str) -> None:
        """Raise ShallowHistory when the repository is shallow and `rev` is missing from its object store.

        In a complete repository a missing revision is an index-row fact, so nothing is raised.
        """
        if self.is_shallow() and self.object_missing(rev):
            raise ShallowHistory(rev, leaf)

    def tree_lists(self, rev: str, leaf: str) -> bool:
        """True when the tree of commit `rev` lists `leaf` as a file. `rev` must be a commit.

        An empty listing is the not-in-tree answer; a non-zero exit means the tree
        cannot be read, which is a tool fault carrying git's message.
        """
        code, out = self.git_text("ls-tree", rev, "--", leaf)
        if code != 0:
            raise GitFault(f"git ls-tree {rev} -- {leaf} failed with exit {code}: {self.last_stderr}")
        fields = out.split(None, 3)
        return len(fields) >= 2 and fields[1] == "blob"

    def blob_sha256_at(self, commit: str, leaf: str) -> str | None:
        """sha256 of `git show <commit>:<leaf>` (repository bytes, not a git blob hash).

        Computed on raw bytes so a working-tree CRLF conversion can never change it.
        The revision and the tree are checked before the blob is read: None (a red for
        the caller, reason in `missing_reason`) when `commit` is not a commit of this
        repository or its tree does not list `leaf`. A `git show` that fails although
        both checks passed is a tool fault carrying git's message.
        """
        key = (commit, leaf)
        if key not in self._digests:
            if not self.is_commit(commit):
                self.require_available(commit, leaf)
                self._digests[key] = None
                kind = self._wrong_type.get(commit)
                self._reasons[key] = (
                    f"{commit[:12]} is a {kind} object, not a commit" if kind
                    else f"{commit[:12]} is not a commit of this repository"
                )
            elif not self.tree_lists(commit, leaf):
                self._digests[key] = None
                self._reasons[key] = f"the tree of {commit[:12]} does not list {leaf}"
            else:
                try:
                    done = subprocess.run(
                        ["git", *GIT_PREFIX_ARGS, "show", f"{commit}:{leaf}"], cwd=self.root,
                        capture_output=True, env=git_environment(),
                    )
                except OSError as exc:
                    raise GitFault(f"git cannot be started: {exc}") from exc
                if done.returncode != 0:
                    stderr = (done.stderr or b"").decode("utf-8", errors="replace").strip()
                    raise GitFault(f"git show {commit}:{leaf} failed with exit {done.returncode}: {stderr}")
                self._digests[key] = hashlib.sha256(done.stdout).hexdigest()
        return self._digests[key]

    def missing_reason(self, commit: str, leaf: str) -> str:
        """Why `blob_sha256_at` returned None for this pin."""
        return self._reasons.get((commit, leaf), "no blob")

    def tracked_files(self) -> set[str]:
        code, out = self.git_text("ls-files", "-z")
        if code != 0:
            raise GitFault(f"git ls-files failed with exit {code}: {self.last_stderr}")
        return {name for name in out.split("\0") if name}

    def staged_leaf(self, leaf: str) -> StagedLeaf:
        """What `git ls-files -s` lists for `leaf` at stage 0, and the sha256 of its blob when it is one.

        The work tree is never read, and the history is never asked: a repository without a commit works.
        An entry that is not a blob (a gitlink) is `NOT_A_BLOB`, a red of the row and never a tool fault.
        """
        if self._staged is None:
            code, out = self.git_text("ls-files", "-s", "-z")
            if code != 0:
                raise GitFault(f"git ls-files -s failed with exit {code}: {self.last_stderr}")
            staged: dict[str, tuple[str, str]] = {}
            for entry in out.split("\0"):
                if not entry:
                    continue
                meta, separator, name = entry.partition("\t")
                fields = meta.split()
                if separator and len(fields) == 3 and fields[2] == "0":
                    staged[name] = (fields[0], fields[1])
            self._staged = staged
        found = self._staged.get(leaf)
        if found is None:
            return StagedLeaf(StagedKind.NO_ENTRY)
        mode, blob = found
        if mode not in _STAGED_BLOB_MODES:
            return StagedLeaf(StagedKind.NOT_A_BLOB, mode)
        if blob not in self._staged_digests:
            try:
                done = subprocess.run(
                    ["git", *GIT_PREFIX_ARGS, "cat-file", "blob", blob], cwd=self.root,
                    capture_output=True, env=git_environment(),
                )
            except OSError as exc:
                raise GitFault(f"git cannot be started: {exc}") from exc
            if done.returncode != 0:
                stderr = (done.stderr or b"").decode("utf-8", errors="replace").strip()
                raise GitFault(f"git cat-file blob {blob} failed with exit {done.returncode}: {stderr}")
            self._staged_digests[blob] = hashlib.sha256(done.stdout).hexdigest()
        return StagedLeaf(StagedKind.BLOB, mode, self._staged_digests[blob])

    def _shallow_state(self) -> tuple[bool, set[str]]:
        """(is the repository shallow, boundary commits) from one `git rev-parse` invocation.

        The boundary file lives in the common git directory, which is not the git directory
        of a linked work tree; both facts come from the same combined query.
        """
        if self._shallow is None:
            code, out = self.git_text("rev-parse", "--is-shallow-repository", "--git-common-dir")
            if code != 0:
                raise GitFault(
                    f"git rev-parse --is-shallow-repository --git-common-dir failed with exit {code}: {self.last_stderr}"
                )
            answers = out.splitlines()
            if len(answers) != 2:
                raise GitFault(
                    f"git rev-parse --is-shallow-repository --git-common-dir printed an unexpected answer: {out.strip()!r}"
                )
            if answers[0].strip() != "true":
                self._shallow = (False, set())
            else:
                shallow_file = self.root / answers[1].strip() / "shallow"
                if not shallow_file.is_file():
                    raise GitFault(
                        f"git reports a shallow repository but no shallow file was found at {shallow_file}"
                    )
                with io.open(shallow_file, encoding="utf-8") as handle:
                    self._shallow = (True, {line.strip() for line in handle if line.strip()})
        return self._shallow

    def is_shallow(self) -> bool:
        """True when git reports the repository as shallow."""
        return self._shallow_state()[0]

    def shallow_boundary(self) -> set[str]:
        """Boundary commits of a shallow clone (their parents are not available locally).

        For every leaf last changed at or before the boundary, `git log -1` reports the
        boundary commit: right content, wrong revision. Such pins must not be produced.
        """
        return self._shallow_state()[1]


# ------------------------------------------------------------- table parsing


def split_row(line: str) -> list[str]:
    """Split `| a | b |` into cells, keeping each cell's raw text including padding."""
    stripped = line.rstrip("\r\n")
    if not stripped.lstrip().startswith("|"):
        return []
    body = stripped.strip()
    if body.endswith("|"):
        body = body[:-1]
    return body[1:].split("|")


def is_separator(line: str) -> bool:
    cells = split_row(line)
    return bool(cells) and all(re.fullmatch(r"\s*:?-{2,}:?\s*", cell) for cell in cells)


def classify_columns(header_cells: list[str]) -> dict[str, dict[str, int]]:
    """Group header cells into {prefix: {"rev": i, "digest": j, "leaf": k}}.

    The state column (`state`, also `lifecycle`) belongs to the empty prefix. A group
    without all three of revision, digest and leaf is dropped.
    """
    groups: dict[str, dict[str, int]] = {}
    for position, raw in enumerate(header_cells):
        name = raw.strip().strip("`").lower()
        role: str | None = None
        prefix = ""
        if name.endswith("revision"):
            role, prefix = "rev", name[: -len("revision")].strip()
        elif name.endswith("digest"):
            role, prefix = "digest", name[: -len("digest")].strip()
        elif name in ("state", "lifecycle"):
            role, prefix = "state", ""
        else:
            for suffix in LEAF_COLUMN_SUFFIXES:
                if name == suffix or name.endswith(" " + suffix):
                    role, prefix = "leaf", name[: -len(suffix)].strip()
                    break
        if role:
            groups.setdefault(prefix, {})[role] = position
    return {prefix: group for prefix, group in groups.items() if {"rev", "digest", "leaf"} <= group.keys()}


def extract_path(cell: str) -> str | None:
    """Take a Markdown or JSON path from a leaf cell: link, backticks, then bare text."""
    suffixes = (".md", ".json")
    for pattern in (_MD_LINK, _BACKTICKED):
        match = pattern.search(cell)
        if match:
            candidate = match.group(1).strip()
            if candidate.lower().endswith(suffixes):
                return candidate
    match = re.search(r"(?:^|\s)([A-Za-z0-9_./-]+\.(?:md|json))(?:\s|$)", cell.strip(), re.IGNORECASE)
    return match.group(1) if match else None


def resolve_leaf(root: Path, index_file: Path, raw_path: str, tracked: set[str]) -> str | None:
    """Resolve a cell path to a tracked repo-relative path, repo-relative or index-relative."""
    # Strip `./` one prefix at a time: a character-set strip would turn `../x.md` into `x.md`.
    while raw_path.startswith("./"):
        raw_path = raw_path[2:]
    if raw_path.startswith(".."):
        relative = (index_file.parent / raw_path).resolve()
        try:
            posix = relative.relative_to(root).as_posix()
        except ValueError:
            return None
        return posix if posix in tracked else None
    if raw_path in tracked:
        return raw_path
    relative = (index_file.parent / raw_path).resolve()
    try:
        posix = relative.relative_to(root).as_posix()
    except ValueError:
        return None
    return posix if posix in tracked else None


def rewrite_cell(cell: str, strict: re.Pattern[str], new_value: str) -> str | None:
    """Replace only the hash inside a cell; None when the cell holds no hash at all."""
    match = strict.search(cell) or _LOOSE_HEX.search(cell)
    if match is None:
        return None
    return cell[: match.start()] + new_value + cell[match.end():]


# ------------------------------------------------------------------- scanning


def is_content_cell(cell: str) -> bool:
    """True when a revision cell, with white space and then backticks removed at both ends, is `same-commit`."""
    return cell.strip().strip("`") == _SAME_COMMIT


def _looks_pinned(cells: list[str]) -> bool:
    return any(_PIN_GIT.search(cell) for cell in cells) and any(_PIN_SHA256.search(cell) for cell in cells)


def _is_table_row(cells: list[str], groups: dict[str, dict[str, int]]) -> bool:
    """True when a row under the open header is a row of that table and never a header: it holds a commit pin, or its
    revision cell of some pin group is a content cell. A separator line under such a row hides no row."""
    return _looks_pinned(cells) or any(
        group["rev"] < len(cells) and is_content_cell(cells[group["rev"]]) for group in groups.values()
    )


def _malformed_pin_cells(cells: list[str]) -> list[str]:
    """Prefixed hex cells whose length or letter case is wrong for their prefix."""
    malformed: list[str] = []
    for number, cell in enumerate(cells, 1):
        for match in _PIN_PREFIX_HEX.finditer(cell):
            prefix, value = match.groups()
            expected = 40 if prefix == "git:" else 64
            if len(value) != expected or value != value.lower():
                malformed.append(f"cell {number} {prefix}{value}")
    return malformed


def scan(repo: Repo, index_file: Path, tracked: set[str], sealed_state: str = DEFAULT_SEALED_STATE) -> tuple[list[str], list[Finding]]:
    """Return (corrected lines, findings). Line endings and non-table text are untouched."""
    try:
        with io.open(index_file, encoding="utf-8", newline="") as handle:
            text = handle.read()
    except (OSError, UnicodeDecodeError) as exc:
        raise IndexUnreadable(f"cannot read {index_file.name} as UTF-8 text: {exc}") from exc
    lines = text.splitlines(keepends=True)
    root = repo.root
    rel_index = index_file.resolve().relative_to(root).as_posix()

    out = list(lines)
    findings: list[Finding] = []
    table_valid = False
    header_needs_separator = False
    groups: dict[str, dict[str, int]] = {}
    ncols = 0

    def add(
        lineno: int, status: str, prefix: str = "-", *,
        leaf_raw: str | None = None, leaf: str | None = None,
        old_rev: str | None = None, old_digest: str | None = None,
        new_rev: str | None = None, new_digest: str | None = None,
        detail: str | None = None,
    ) -> Finding:
        finding = Finding(
            index=rel_index, line=lineno + 1, prefix=prefix or "-", status=status,
            leaf_raw=leaf_raw, leaf=leaf, old_rev=old_rev, old_digest=old_digest,
            new_rev=new_rev, new_digest=new_digest, detail=detail,
        )
        findings.append(finding)
        return finding

    for lineno, line in enumerate(lines):
        cells = split_row(line)
        if not cells:
            groups, ncols = {}, 0
            table_valid, header_needs_separator = False, False
            continue
        if is_separator(line):
            if header_needs_separator:
                table_valid, header_needs_separator = True, False
            elif table_valid and groups:
                add(lineno, "ROW_SHAPE_MISMATCH",
                    detail=f"stray separator inside an index table body (header {ncols} columns, row {len(cells)})")
            continue
        next_is_separator = lineno + 1 < len(lines) and is_separator(lines[lineno + 1])
        if next_is_separator and (not groups or (not _is_table_row(cells, groups) and not _malformed_pin_cells(cells))):
            # A valid table starts at a header row, also when adjacent to another table.
            table_valid = False
            groups, ncols = classify_columns(cells), len(cells)
            header_needs_separator = True
            continue
        if not table_valid:
            if _looks_pinned(cells):
                add(lineno, "ORPHAN_PINNED_ROW", detail="pinned row outside a valid table")
            malformed = _malformed_pin_cells(cells)
            if malformed:
                add(lineno, "ORPHAN_PINNED_ROW", detail="MALFORMED_PIN: " + "; ".join(malformed))
            continue
        if not groups:
            continue
        if len(cells) != ncols:
            # Never skip silently: re-pinning a misplaced row would only lock the misplacement in.
            add(lineno, "ROW_SHAPE_MISMATCH", detail=f"header {ncols} columns, row {len(cells)}")
            continue

        state_col = groups.get("", {}).get("state")
        sealed_row = (
            state_col is not None and state_col < len(cells)
            and cells[state_col].strip().upper() == sealed_state.strip().upper()
        )

        for prefix, group in groups.items():
            if max(group.values()) >= len(cells):
                continue
            leaf_raw = extract_path(cells[group["leaf"]])
            if not leaf_raw:
                cell = cells[group["leaf"]].strip()
                if cell and cell not in {"-", "—", "–", "N/A", "n/a", "TBD"}:
                    add(lineno, "SKIP_NO_PATH_IN_CELL", prefix, leaf_raw=cell[:80])
                continue
            leaf = resolve_leaf(root, index_file, leaf_raw, tracked)
            match_rev = _SHA40.search(cells[group["rev"]])
            match_dig = _HEX64.search(cells[group["digest"]])
            old_rev = match_rev.group(0) if match_rev else None
            old_digest = match_dig.group(0) if match_dig else None
            if leaf is None:
                add(lineno, "SKIP_UNRESOLVED", prefix, leaf_raw=leaf_raw, old_rev=old_rev, old_digest=old_digest)
                continue
            if is_content_cell(cells[group["rev"]]):
                # The content kind pins the leaf as staged; the leaf's history is never asked.
                found = repo.staged_leaf(leaf)
                staged = found.digest
                if found.kind is StagedKind.NO_ENTRY:
                    add(lineno, "SKIP_UNTRACKED", prefix, leaf_raw=leaf_raw, leaf=leaf, old_digest=old_digest)
                elif staged is None:
                    add(lineno, "SKIP_NO_BLOB", prefix, leaf_raw=leaf_raw, leaf=leaf, old_digest=old_digest,
                        detail=f"the entry of {leaf} at stage 0 has mode {found.mode}, not a blob")
                elif sealed_row:
                    if old_digest is None:
                        add(lineno, "SEALED_PIN_MISSING", prefix, leaf_raw=leaf_raw, leaf=leaf)
                    elif staged != old_digest:
                        add(lineno, "SEALED_PIN_INVALID", prefix, leaf_raw=leaf_raw, leaf=leaf, old_digest=old_digest,
                            detail=f"sha256(staged {leaf}) = {staged[:12]} differs from the recorded value")
                elif old_digest != staged:
                    content_drift = add(lineno, "DRIFT", prefix, leaf_raw=leaf_raw, leaf=leaf,
                                        old_digest=old_digest, new_digest=staged)
                    raw_digest = cells[group["digest"]]
                    loose = _LOOSE_HEX.search(raw_digest)
                    if _HEX64.search(raw_digest) is None and loose is not None:
                        content_drift.malformed.append(f"sha256 cell has an invalid length: {loose.group(0)[:70]}")
                    rewritten_content = rewrite_cell(raw_digest, _HEX64, staged)
                    if rewritten_content is None:
                        add(lineno, "SKIP_NO_HASH_IN_CELL", prefix, leaf_raw=leaf_raw, leaf=leaf, old_digest=old_digest)
                    else:
                        cells[group["digest"]] = rewritten_content
                continue
            if sealed_row:
                # A sealed pin stays at the sealing point: only verify, never rewrite.
                if old_rev is None or old_digest is None:
                    add(lineno, "SEALED_PIN_MISSING", prefix, leaf_raw=leaf_raw, leaf=leaf,
                        old_rev=old_rev, old_digest=old_digest)
                    continue
                actual = repo.blob_sha256_at(old_rev, leaf)
                if actual is None and repo.wrong_object_type(old_rev):
                    add(lineno, "SEALED_REV_NOT_COMMIT", prefix, leaf_raw=leaf_raw, leaf=leaf,
                        old_rev=old_rev, old_digest=old_digest,
                        detail=f"the recorded revision is not a commit: {repo.missing_reason(old_rev, leaf)}")
                elif actual is None:
                    add(lineno, "SEALED_PIN_INVALID", prefix, leaf_raw=leaf_raw, leaf=leaf,
                        old_rev=old_rev, old_digest=old_digest,
                        detail=f"the recorded revision cannot verify the leaf: {repo.missing_reason(old_rev, leaf)}")
                elif actual != old_digest:
                    add(lineno, "SEALED_PIN_INVALID", prefix, leaf_raw=leaf_raw, leaf=leaf,
                        old_rev=old_rev, old_digest=old_digest,
                        detail=f"sha256(git show {old_rev[:12]}:{leaf}) = {actual[:12]} differs from the recorded value")
                continue

            new_rev = repo.current_commit_for(leaf)
            if new_rev is None:
                add(lineno, "SKIP_UNTRACKED", prefix, leaf_raw=leaf_raw, leaf=leaf, old_rev=old_rev, old_digest=old_digest)
                continue
            new_digest = repo.blob_sha256_at(new_rev, leaf)
            if new_digest is None:
                add(lineno, "SKIP_NO_BLOB", prefix, leaf_raw=leaf_raw, leaf=leaf, old_rev=old_rev,
                    old_digest=old_digest, detail=repo.missing_reason(new_rev, leaf))
                continue
            if old_rev == new_rev and old_digest == new_digest:
                continue
            drift = add(lineno, "DRIFT", prefix, leaf_raw=leaf_raw, leaf=leaf, old_rev=old_rev,
                        old_digest=old_digest, new_rev=new_rev, new_digest=new_digest)

            for role, strict, label in (("rev", _SHA40, "git"), ("digest", _HEX64, "sha256")):
                raw = cells[group[role]]
                loose = _LOOSE_HEX.search(raw)
                if strict.search(raw) is None and loose is not None:
                    drift.malformed.append(f"{label} cell has an invalid length: {loose.group(0)[:70]}")

            rewritten_rev = rewrite_cell(cells[group["rev"]], _SHA40, new_rev)
            rewritten_digest = rewrite_cell(cells[group["digest"]], _HEX64, new_digest)
            if rewritten_rev is None or rewritten_digest is None:
                # The drift stays reported; the cell defect is a separate finding.
                add(lineno, "SKIP_NO_HASH_IN_CELL", prefix, leaf_raw=leaf_raw, leaf=leaf,
                    old_rev=old_rev, old_digest=old_digest)
                continue
            cells[group["rev"]], cells[group["digest"]] = rewritten_rev, rewritten_digest

        eol = "\r\n" if line.endswith("\r\n") else ("\n" if line.endswith("\n") else "")
        out[lineno] = "|" + "|".join(cells) + "|" + eol

    return out, findings


def index_candidates(root: Path, tracked: set[str]) -> list[Path]:
    """Tracked Markdown files with a header row that has revision and digest cells."""
    found: list[Path] = []
    for rel in sorted(tracked):
        if not rel.endswith(".md"):
            continue
        path = root / rel
        try:
            with io.open(path, encoding="utf-8", errors="replace") as handle:
                lines = handle.read().splitlines()
        except OSError:
            continue
        for position, line in enumerate(lines[:-1]):
            header = split_row(line)
            if not header or not is_separator(lines[position + 1]):
                continue
            names = {cell.strip().strip("`").strip().lower() for cell in header}
            if "revision" in names and "digest" in names:
                found.append(path)
                break
    return found


# ------------------------------------------------------------ the check of a commit


@dataclass(frozen=True)
class RedRow:
    """A content row of a tree that disagrees with its leaf: the code, the index file, the line and what identifies it."""

    code: RedCode
    index: str
    line: int
    text: str
    leaf_blob: str | None


class BlobReader:
    """One `git cat-file --batch` process that serves every blob the check reads."""

    def __init__(self, repo: Repo) -> None:
        self._repo = repo
        try:
            self._process = subprocess.Popen(
                ["git", *GIT_PREFIX_ARGS, "cat-file", "--batch"], cwd=repo.root, env=git_environment(),
                stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
            )
        except OSError as exc:
            raise GitFault(f"git cannot be started: {exc}") from exc
        self._cache: dict[str, bytes] = {}

    def __enter__(self) -> BlobReader:
        return self

    def __exit__(self, *exc_info: object) -> None:
        self.close()

    def close(self) -> None:
        stdin, stdout = self._process.stdin, self._process.stdout
        if stdin is not None:
            stdin.close()
        if stdout is not None:
            stdout.close()
        self._process.wait()

    def read(self, blob: str) -> bytes:
        if blob not in self._cache:
            stdin, stdout = self._process.stdin, self._process.stdout
            if stdin is None or stdout is None:
                raise GitFault("git cat-file --batch has no pipe")
            try:
                stdin.write(blob.encode("ascii") + b"\n")
                stdin.flush()
                header = stdout.readline().split()
                if len(header) != 3 or header[1] != b"blob":
                    raise GitFault(f"git cat-file --batch cannot read the blob {blob}: {b' '.join(header).decode('ascii', 'replace')}")
                size = int(header[2])
                data = stdout.read(size)
                stdout.read(1)
            except (OSError, ValueError) as exc:
                raise GitFault(f"git cat-file --batch failed for the blob {blob}: {exc}") from exc
            if len(data) != size:
                raise GitFault(f"git cat-file --batch returned a short blob for {blob}")
            self._cache[blob] = data
        return self._cache[blob]


def tree_blobs(repo: Repo, rev: ObjectId) -> dict[str, tuple[str, str]]:
    """Every blob of the tree of `rev` as {path: (mode, blob id)}, from one `git ls-tree -r -z --full-tree`."""
    code, out = repo.git_text("ls-tree", "-r", "-z", "--full-tree", rev)
    if code != 0:
        raise GitFault(f"git ls-tree {rev} failed with exit {code}: {repo.last_stderr}")
    blobs: dict[str, tuple[str, str]] = {}
    for entry in out.split("\0"):
        if not entry:
            continue
        meta, separator, name = entry.partition("\t")
        fields = meta.split()
        if separator and len(fields) == 3 and fields[1] == "blob":
            blobs[name] = (fields[0], fields[2])
    return blobs


def resolve_in_tree(blobs: dict[str, tuple[str, str]], index_path: str, raw_path: str) -> str | None:
    """A leaf cell's path as a blob of the tree: a repository path, else relative to the folder of the index file."""
    while raw_path.startswith("./"):
        raw_path = raw_path[2:]
    if not raw_path.startswith("..") and raw_path in blobs:
        return raw_path
    joined = posixpath.normpath(posixpath.join(posixpath.dirname(index_path), raw_path))
    if joined == ".." or joined.startswith("../"):
        return None
    return joined if joined in blobs else None


def judge_tree(repo: Repo, reader: BlobReader, rev: ObjectId, sealed_state: str) -> tuple[int, list[RedRow]]:
    """(the number of content rows judged, the red rows) of the tree of `rev`; rows of the commit kind are not judged."""
    blobs = tree_blobs(repo, rev)
    judged = 0
    reds: list[RedRow] = []
    for index_path in sorted(path for path, (mode, _) in blobs.items() if mode in _BLOB_MODES and _INDEX_FILE.fullmatch(path)):
        try:
            text = reader.read(blobs[index_path][1]).decode("utf-8")
        except UnicodeDecodeError as exc:
            raise GitFault(f"{one_line(index_path)} is not UTF-8 text: {exc}") from exc
        lines = text.splitlines(keepends=True)
        groups: dict[str, dict[str, int]] = {}
        ncols = 0
        table_valid = False
        header_needs_separator = False
        for lineno, line in enumerate(lines):
            cells = split_row(line)
            if not cells:
                groups, ncols, table_valid, header_needs_separator = {}, 0, False, False
                continue
            if is_separator(line):
                if header_needs_separator:
                    table_valid, header_needs_separator = True, False
                continue
            if lineno + 1 < len(lines) and is_separator(lines[lineno + 1]) and (not groups or not _is_table_row(cells, groups)):
                groups, ncols = classify_columns(cells), len(cells)
                table_valid, header_needs_separator = False, True
                continue
            if not table_valid or not groups or len(cells) != ncols:
                continue
            state_col = groups.get("", {}).get("state")
            sealed_row = state_col is not None and cells[state_col].strip().upper() == sealed_state.strip().upper()
            for group in groups.values():
                if not is_content_cell(cells[group["rev"]]):
                    continue
                judged += 1
                row_text = line.rstrip("\r\n")
                leaf_raw = extract_path(cells[group["leaf"]])
                leaf = resolve_in_tree(blobs, index_path, leaf_raw) if leaf_raw else None
                if leaf is None:
                    reds.append(RedRow(RedCode.NO_LEAF, index_path, lineno + 1, row_text, None))
                    continue
                blob = blobs[leaf][1]
                recorded = _PIN_SHA256.search(cells[group["digest"]])
                actual = hashlib.sha256(reader.read(blob)).hexdigest()
                if recorded is None or recorded.group(0)[len("sha256:"):] != actual:
                    code = RedCode.SEALED if sealed_row else RedCode.MISMATCH
                    reds.append(RedRow(code, index_path, lineno + 1, row_text, blob))
    return judged, reds


def _all_zeros(value: str) -> bool:
    return bool(value) and set(value) == {"0"}


def resolve_revisions(repo: Repo, rev: str, moved_from: str | None) -> tuple[ObjectId, ObjectId | None]:
    """The boundary of the check of a commit: REV as the object id it names (a tag is peeled to what it points at) and
    OLD as the id of the commit it names, or None for a new branch (all zeros) or no `--moved-from`.

    Only these two travel inward. A name that names nothing, or an OLD that is not a commit, is a tool fault.
    """
    names = [f"{rev}^{{}}"]
    if moved_from is not None and not _all_zeros(moved_from):
        names.append(f"{moved_from}^{{commit}}")
    code, out = repo.git_text("rev-parse", *names)
    answers = out.split()
    if code != 0 or len(answers) != len(names) or not all(re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", answer) for answer in answers):
        raise GitFault(f"git rev-parse {' '.join(names)} names no commit or tree (exit {code}): {repo.last_stderr}")
    return ObjectId(answers[0]), (ObjectId(answers[1]) if len(answers) == 2 else None)


def leave_out_remote_rows(
    repo: Repo, reader: BlobReader, rev: ObjectId, old: ObjectId | None, sealed_state: str, reds: list[RedRow],
) -> list[RedRow]:
    """The red rows of `rev` that did not come in from a remote unchanged (the reference, section 2)."""
    code, out = repo.git_text("for-each-ref", "--count=1", "--format=%(refname)", "refs/remotes/")
    if code != 0:
        raise GitFault(f"git for-each-ref failed with exit {code}: {repo.last_stderr}")
    if not out.strip():
        return reds
    arguments = ["rev-list", "--boundary", rev, "--not", "--remotes"]
    if old is not None:
        arguments.append(old)
    code, out = repo.git_text(*arguments, "--")
    if code != 0:
        raise GitFault(f"git rev-list --boundary {rev} failed with exit {code}: {repo.last_stderr}")
    remote_rows: set[tuple[RedCode, str, str, str | None]] = set()
    for boundary in (ObjectId(line[1:]) for line in out.splitlines() if line.startswith("-")):
        if old is not None:
            code, _ = repo.git_text("merge-base", "--is-ancestor", boundary, old)
            if code == 0:
                continue
            if code != 1:
                raise GitFault(f"git merge-base --is-ancestor {boundary} {old} failed with exit {code}: {repo.last_stderr}")
        _, brought = judge_tree(repo, reader, boundary, sealed_state)
        remote_rows.update((red.code, red.index, red.text, red.leaf_blob) for red in brought)
    return [red for red in reds if (red.code, red.index, red.text, red.leaf_blob) not in remote_rows]


def check_tree(root: Path, rev: str, moved_from: str | None, sealed_state: str) -> int:
    """The check of a commit: nothing is printed unless the whole check ran."""
    repo = Repo(root)
    tree, old = resolve_revisions(repo, rev, moved_from)
    with BlobReader(repo) as reader:
        judged, reds = judge_tree(repo, reader, tree, sealed_state)
        if reds and moved_from is not None:
            reds = leave_out_remote_rows(repo, reader, tree, old, sealed_state, reds)
    if not reds:
        print(f"COMMIT PASS {judged}")
        return 0
    print(f"COMMIT REFUSED ({len(reds)})")
    print(WHY_LINE)
    for red in reds:
        print(f"{red.code.value} {one_line(red.index)} row {red.line}")
    present = {red.code for red in reds}
    for name, fix in TREE_FIXES:
        if name in present:
            print(fix)
    return 1


# ------------------------------------------------------------------------ CLI


def _harden_streams() -> None:
    """Keep the host's encoding but never let an unencodable character raise on output."""
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            try:
                stream.reconfigure(errors="backslashreplace")
            except (OSError, ValueError):
                pass


def _usage_error(message: str | None = None) -> int:
    print(USAGE, file=sys.stderr)
    if message:
        print(f"index_pins.py: error: {one_line(message)}", file=sys.stderr)
    return 3


def _toplevel(cwd: Path) -> Path | None:
    """The work tree root; None when git reports no work tree; GitFault when git cannot start or fails."""
    try:
        done = subprocess.run(
            ["git", *GIT_PREFIX_ARGS, "rev-parse", "--show-toplevel"], cwd=cwd, capture_output=True, text=True,
            encoding="utf-8", errors="replace", env=git_environment(),
        )
    except OSError as exc:
        raise GitFault(f"git cannot be started: {exc}") from exc
    if done.returncode != 0:
        raise GitFault(
            f"not inside a git repository (git rev-parse --show-toplevel failed with exit {done.returncode}: "
            f"{(done.stderr or '').strip()})"
        )
    top = done.stdout.strip()
    return Path(top) if top else None


def _tool_fault(message: str) -> int:
    print(f"index_pins.py: tool fault: {one_line(message)}", file=sys.stderr)
    return 2


def main(argv: Sequence[str] | None = None) -> int:
    """Run the gate; every unexpected error is a tool fault (exit 2), never a red (exit 1)."""
    _harden_streams()
    try:
        return _run(argv)
    except GitFault as exc:
        return _tool_fault(str(exc))
    except Exception as exc:  # noqa: BLE001 - an uncaught error must never reach the caller as exit 1
        return _tool_fault(f"{type(exc).__name__}: {exc}")


def _run(argv: Sequence[str] | None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if not args:
        return _usage_error()
    mode: str | None = None
    root_arg: str | None = None
    json_path: str | None = None
    sealed_state = DEFAULT_SEALED_STATE
    tree_rev: str | None = None
    moved_from: str | None = None
    positional: list[str] = []
    index = 0
    while index < len(args):
        arg = args[index]
        if arg in ("--check", "--write"):
            if mode is not None and mode != arg:
                return _usage_error("--check and --write are mutually exclusive")
            mode = arg
            index += 1
        elif arg in ("--root", "--json", "--sealed-state", "--tree", "--moved-from"):
            if index + 1 >= len(args):
                return _usage_error(f"{arg} needs a value")
            if arg in ("--tree", "--moved-from"):
                if args[index + 1].startswith("-"):
                    return _usage_error(f"{arg} needs a revision, not {args[index + 1]}")
                if (tree_rev if arg == "--tree" else moved_from) is not None:
                    return _usage_error(f"{arg} is given twice")
                if arg == "--tree":
                    tree_rev = args[index + 1]
                else:
                    moved_from = args[index + 1]
            elif arg == "--root":
                root_arg = args[index + 1]
            elif arg == "--json":
                json_path = args[index + 1]
            else:
                sealed_state = args[index + 1]
                if not sealed_state.strip():
                    return _usage_error("--sealed-state must not be empty or blank")
            index += 2
        elif arg.startswith("-"):
            return _usage_error(f"unknown option {arg}")
        else:
            positional.append(arg)
            index += 1
    if mode is None:
        return _usage_error("one of --check or --write is required")
    if moved_from is not None and tree_rev is None:
        return _usage_error("--moved-from needs --tree")
    if tree_rev is not None:
        if mode != "--check":
            return _usage_error("--tree is a check: it cannot be used with --write")
        if json_path is not None:
            return _usage_error("--tree cannot be used with --json")
        if positional:
            return _usage_error("--tree reads the ticket indexes of the tree and takes no index argument")
    if root_arg is not None and not Path(root_arg).is_dir():
        return _tool_fault(f"--root {root_arg} is not a readable directory")
    if tree_rev is not None:
        return check_tree(Path(root_arg) if root_arg else Path.cwd(), tree_rev, moved_from, sealed_state)
    root = _toplevel(Path(root_arg) if root_arg else Path.cwd())
    if root is None:
        return _tool_fault("not inside a git repository")
    repo = Repo(root)
    tracked = repo.tracked_files()
    if not tracked:
        return _usage_error("git ls-files is empty: nothing is tracked")

    candidates: list[Path] = []
    for name in positional:
        path = Path(name).resolve()
        try:
            path.relative_to(repo.root)
        except ValueError:
            return _usage_error(f"{name} is outside the repository root")
        if not path.is_file():
            return _usage_error(f"{name} is not a file")
        candidates.append(path)
    if not positional:
        candidates = index_candidates(repo.root, tracked)

    all_findings: list[Finding] = []
    pending: list[tuple[Path, str]] = []
    for candidate in candidates:
        try:
            out, findings = scan(repo, candidate, tracked, sealed_state)
        except IndexUnreadable as exc:
            return _usage_error(str(exc))
        except ShallowHistory as exc:
            print(f"SHALLOW_HISTORY: the recorded revision {one_line(exc.revision)} of {one_line(exc.leaf)} is missing from this "
                  "shallow repository; fetch the full history and run again")
            return 2
        all_findings.extend(findings)
        if any(finding.status == "DRIFT" for finding in findings):
            pending.append((candidate, "".join(out)))

    boundary = repo.shallow_boundary()
    grafted = sorted({
        finding.leaf for finding in all_findings
        if finding.new_rev in boundary and finding.leaf
    })
    if grafted:
        print("SHALLOW_HISTORY: these leaves would be pinned to the shallow boundary commit:")
        for leaf in grafted[:10]:
            print("    " + one_line(leaf))
        print(f"    ({len(grafted)} in total; fetch the full history and run again)")
        return 2

    if json_path:
        try:
            with io.open(json_path, "w", encoding="utf-8") as handle:
                handle.write(json.dumps([asdict(finding) for finding in all_findings], ensure_ascii=False, indent=2))
        except OSError as exc:
            return _tool_fault(f"cannot write {json_path}: {exc}")

    changed_files: list[str] = []
    if mode == "--write":
        for candidate, text in pending:
            with io.open(candidate, "w", encoding="utf-8", newline="") as handle:
                handle.write(text)
            changed_files.append(candidate.relative_to(repo.root).as_posix())

    drift = [finding for finding in all_findings if finding.status == "DRIFT"]
    defects = [finding for finding in all_findings if finding.status in DEFECTS]

    by_file: dict[str, int] = {}
    for finding in drift:
        by_file[finding.index] = by_file.get(finding.index, 0) + 1
    for name, count in sorted(by_file.items(), key=lambda item: (-item[1], item[0])):
        print(f"  {count:3d}  {one_line(name)}")
    for finding in drift:
        print(f"STALE {one_line(finding.index)}:{finding.line} {one_line(finding.leaf or '')}")
    print(f"drift={len(drift)} files={len(by_file)} defects={len(defects)} indexes={len(candidates)}")

    if defects:
        print(f"defects need manual repair ({len(defects)} rows):")
        for finding in defects[:40]:
            print(f"    {one_line(finding.index)}:{finding.line}  {finding.status}  {one_line(finding.detail or finding.leaf_raw or '')}")
        if any(finding.status == "ROW_SHAPE_MISMATCH" for finding in defects):
            print("   Rows with a broken shape must be fixed first: re-pinning would lock the misplacement in.")

    if mode == "--write":
        print(f"rewrote={len(changed_files)}")
        return 1 if defects else 0
    return 1 if (defects or drift) else 0


if __name__ == "__main__":
    sys.exit(main())
