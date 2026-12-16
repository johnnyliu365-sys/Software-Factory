"""Spec bundle lint: a bundle directory checked against the format of references/spec-bundle.md.

usage: python spec_bundle_lint.py <bundle-directory> [--ticket <ticket-leaf>]

The format's one home is the reference, section 1 to 4; this script is its section 4. One line
per defect, `<CODE> <where>: <detail>`, then `LINT PASS` (exit 0) or `LINT FAIL (<n>)` (exit 1).
Exit 2 is an unexpected error (a tool fault). Exit 3 is a usage error: no bundle directory, an
extra argument, an unknown option, a directory without a readable manifest.json, `--ticket`
without a value or given twice, or a leaf that cannot be read as UTF-8. Standard library only.
"""

from __future__ import annotations

import datetime
import hashlib
import io
import json
import os
import re
import sys
import traceback
import unicodedata
from collections.abc import Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import Final

USAGE: Final[str] = "usage: spec_bundle_lint.py <bundle-directory> [--ticket <ticket-leaf>]"
MANIFEST_NAME: Final[str] = "manifest.json"
BOM: Final[bytes] = b"\xef\xbb\xbf"

TOP_KEYS: Final[tuple[str, ...]] = (
    "schema_version",
    "ticket",
    "base",
    "branch",
    "seat",
    "owner_words",
    "tests",
    "data",
    "edits",
    "cells",
)
TICKET_KEYS: Final[tuple[str, ...]] = ("leaf", "revision")
SEAT_KEYS: Final[tuple[str, ...]] = ("profile", "model", "effort")
SCHEMA_THREE_SEAT_KEY: Final[str] = "effort_variable"
OWNER_KEYS: Final[tuple[str, ...]] = ("date", "source", "row", "quote")
FILE_KEYS: Final[tuple[str, ...]] = ("file", "sha256", "install_to")
EDIT_KEYS: Final[tuple[str, ...]] = ("target", "old", "old_sha256", "new", "new_sha256")
CELL_KEYS: Final[tuple[str, ...]] = ("id", "group", "argv", "cwd", "expect_exit", "capture", "host_lock")
SCHEMA_TWO_KEYS: Final[tuple[str, ...]] = ("pass_at_base", "mutations")
SCHEMA_THREE_KEYS: Final[tuple[str, ...]] = ("sentences", "not_built", "sentence_language")
SENTENCE_KEYS: Final[tuple[str, ...]] = ("case", "text")
MUTATION_KEYS: Final[tuple[str, ...]] = ("id", "test_file", "test", "change")
CELL_OPTIONAL: Final[tuple[str, ...]] = ("input_digest",)

FULL_SHA: Final[re.Pattern[str]] = re.compile(r"[0-9a-f]{40}")
DIGEST: Final[re.Pattern[str]] = re.compile(r"[0-9a-f]{64}")
INPUT_DIGEST: Final[re.Pattern[str]] = re.compile(r"sha256:[0-9a-f]{64}")
BRANCH: Final[re.Pattern[str]] = re.compile(r"[A-Za-z0-9][A-Za-z0-9._/-]*")
DATE: Final[re.Pattern[str]] = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
SEAT_VALUE: Final[re.Pattern[str]] = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")
CELL_ID: Final[re.Pattern[str]] = re.compile(r"[A-Z][A-Z0-9]{0,15}")
GROUP: Final[re.Pattern[str]] = re.compile(r"[a-z][a-z0-9-]{0,31}")
CAPTURE: Final[re.Pattern[str]] = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*\.txt")
PLACEHOLDER: Final[re.Pattern[str]] = re.compile(r"\{([a-z_]+)\}")
DRIVE: Final[re.Pattern[str]] = re.compile(r"[A-Za-z]:")
SHORT_NAME: Final[re.Pattern[str]] = re.compile(r"[^/]*~[0-9]")
ACCEPTANCE_FILE: Final[re.Pattern[str]] = re.compile(r"test_.*\.py")
LANGUAGE_TAG: Final[re.Pattern[str]] = re.compile(r"[a-z]{2,3}(-[A-Za-z0-9]{1,8})*")
EFFORT_VARIABLE_NAME: Final[re.Pattern[str]] = re.compile(r"[A-Z][A-Z0-9_]{0,63}")

STEP_NAMES: Final[frozenset[str]] = frozenset(
    {"CHECK", "INSTALL", "LINT", "RED", "VERIFY", "RECEIPT", "STATEMENT", "USAGE"}
)
STEP_CAPTURES: Final[frozenset[str]] = frozenset(
    name.casefold() for name in ("CHECK.txt", "INSTALL.txt", "LINT.txt", "RED.txt", "VERIFY.txt", "RECEIPT.txt")
)
PLACEHOLDERS: Final[frozenset[str]] = frozenset({"python", "base", "head"})
SCHEMA_TWO_PLACEHOLDERS: Final[frozenset[str]] = PLACEHOLDERS | {"tmp"}
SENTENCE_LIMIT: Final[int] = 200
SENTENCE_CATEGORIES: Final[frozenset[str]] = frozenset({"Cc", "Cf", "Co", "Cs", "Cn", "Zl", "Zp"})
SENTENCE_CHARACTERS: Final[str] = "|`*_<>[]\\~&"
CWD_VALUES: Final[frozenset[str]] = frozenset({"worktree", "base_clone"})
SHELLS: Final[frozenset[str]] = frozenset(
    {
        "sh",
        "bash",
        "zsh",
        "dash",
        "ksh",
        "csh",
        "tcsh",
        "ash",
        "fish",
        "cmd",
        "powershell",
        "pwsh",
        "env",
        "busybox",
        "wsl",
    }
)
SEGMENT_FORBIDDEN: Final[str] = '<>:"|?*'
RESERVED_NAMES: Final[frozenset[str]] = frozenset(
    {"con", "prn", "aux", "nul"} | {f"com{n}" for n in range(1, 10)} | {f"lpt{n}" for n in range(1, 10)}
)
STATE_CELL: Final[str] = "狀態"
DIGEST_TOKEN: Final[str] = "dispatch=sha256:"
DIGEST_RUN: Final[re.Pattern[str]] = re.compile(r"[0-9A-Za-z]*")


class UsageError(Exception):
    """A command line or an input file the lint cannot work on: exit 3."""


class ManifestInvalid(ValueError):
    """The manifest bytes are not one JSON object of the format's grammar."""


@dataclass
class Defects:
    lines: list[str] = field(default_factory=list)

    def add(self, code: str, where: str, detail: str) -> None:
        self.lines.append(f"{code} {printable(where)}: {printable(detail)}")


def printable(text: str) -> str:
    """One line whatever the text holds: control characters are written as escapes."""
    return "".join(
        character if (character.isprintable() or character == " ") else character.encode("unicode_escape").decode("ascii")
        for character in text
    )


def shown(value: object) -> str:
    return json.dumps(value, ensure_ascii=False)


# ----------------------------------------------------------------------------- value rules


def repository_path_problem(path: str) -> str | None:
    """V1: None when `path` is a repository path, else the reason it is not."""
    if not path:
        return "empty"
    if "\\" in path:
        return "a backslash"
    if any(ord(character) < 32 or ord(character) == 127 for character in path):
        return "a control character"
    if path.startswith("/"):
        return "a leading slash"
    if DRIVE.match(path):
        return "a drive letter"
    for segment in path.split("/"):
        if segment in ("", ".", ".."):
            return f"the segment {shown(segment)}"
        if segment.casefold() == ".git":
            return "a .git segment"
        if segment.startswith("-"):
            return f"the segment {shown(segment)} starts with a dash"
        if any(character in SEGMENT_FORBIDDEN for character in segment):
            return f"the segment {shown(segment)} holds one of {SEGMENT_FORBIDDEN}"
        if segment.endswith((".", " ")):
            return f"the segment {shown(segment)} ends in a dot or a space"
        if segment.split(".", 1)[0].casefold() in RESERVED_NAMES:
            return f"the segment {shown(segment)} is a reserved device name"
        if SHORT_NAME.fullmatch(segment) is not None:
            return f"the segment {shown(segment)} may be a short name"
    return None


def branch_valid(name: str) -> bool:
    return (
        BRANCH.fullmatch(name) is not None
        and ".." not in name
        and "//" not in name
        and not name.endswith(("/", ".", ".lock"))
    )


def date_valid(text: str) -> bool:
    if DATE.fullmatch(text) is None:
        return False
    try:
        datetime.date.fromisoformat(text)
    except ValueError:
        return False
    return True


def inside(real: str, root_real: str) -> bool:
    """Whether the resolved path `real` lies below the resolved directory `root_real`."""
    target = os.path.normcase(real)
    root = os.path.normcase(root_real)
    try:
        return target != root and os.path.commonpath([target, root]) == root
    except ValueError:  # another drive
        return False


def is_integer(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def is_blank(text: str) -> bool:
    return not text.strip()


def case_name_problem(name: str) -> str | None:
    """V11: None when `name` can follow `<test_file>::`, else the reason it cannot."""
    if not name:
        return "the name is empty"
    if any(ord(character) < 32 or ord(character) == 127 for character in name):
        return "the name holds a control character"
    if name != name.strip():
        return "the name has white space at one end"
    return None


def sentence_problem(text: str) -> str | None:
    """V13: None when `text` is a plain sentence a program can set into a table cell, else the reason it is not."""
    if not text.strip():
        return "the text is blank"
    if text != text.strip():
        return "the text has white space at one end"
    if len(text) > SENTENCE_LIMIT:
        return f"the text has {len(text)} characters, more than {SENTENCE_LIMIT}"
    for character in text:
        if unicodedata.category(character) in SENTENCE_CATEGORIES:
            return f"the text holds the character U+{ord(character):04X}, which has no printed form"
        if character in SENTENCE_CHARACTERS:
            return f"the text holds the character {shown(character)}, which a table or its markup reads"
    return None


def shell_program(first: str) -> bool:
    """V7: the first argv item names a shell or a program that starts another."""
    last = re.split(r"[/\\]", first)[-1].rstrip(". ").casefold()
    if last.endswith((".bat", ".cmd")):
        return True
    if last.endswith(".exe"):
        last = last[: -len(".exe")]
    return last in SHELLS


# ----------------------------------------------------------------------------- manifest reading


def _pairs(pairs: list[tuple[str, object]]) -> dict[str, object]:
    built: dict[str, object] = {}
    for key, value in pairs:
        if key in built:
            raise ManifestInvalid(f"the key {shown(key)} is given twice in one object")
        built[key] = value
    return built


def _constant(name: str) -> object:
    raise ManifestInvalid(f"the constant {name} is not finite JSON")


def load_manifest(raw: bytes) -> dict[str, object]:
    """The manifest as one object, or ManifestInvalid with the reason."""
    if raw.startswith(BOM):
        raise ManifestInvalid("a byte-order mark")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as error:
        raise ManifestInvalid(f"not UTF-8 ({error.reason} at byte {error.start})") from error
    try:
        value: object = json.loads(text, object_pairs_hook=_pairs, parse_constant=_constant)
    except json.JSONDecodeError as error:
        raise ManifestInvalid(f"not JSON ({error.msg} at line {error.lineno} column {error.colno})") from error
    except ManifestInvalid:
        raise
    except (ValueError, RecursionError) as error:  # an integer past the digit limit, or nesting past the stack
        raise ManifestInvalid(f"not JSON the standard library can read ({type(error).__name__}: {error})") from error
    if not isinstance(value, dict):
        raise ManifestInvalid("not an object")
    return {str(key): item for key, item in value.items()}


# ----------------------------------------------------------------------------- the checker


@dataclass
class Listed:
    """A bundle path of one entry, with the digest the manifest gives for it."""

    where: str
    path: str
    digest: str | None


class Checker:
    def __init__(self, bundle: Path, manifest: dict[str, object]) -> None:
        self.bundle = bundle
        self.bundle_real = os.path.realpath(bundle)
        self.manifest = manifest
        self.defects = Defects()
        self.listed: list[Listed] = []
        self.listed_real: set[str] = set()
        self.install_targets: list[tuple[str, str]] = []
        self.edit_targets: list[tuple[str, str]] = []
        schema = manifest.get("schema_version")
        self.schema_two = is_integer(schema) and schema == 2
        self.schema_three = is_integer(schema) and schema == 3
        self.cases_listed: set[str] = set()
        self.acceptance: set[str] = set()
        self.used_ids: set[str] = set()
        self.used_captures: set[str] = set()

    # -- shared shapes

    def keys(self, value: dict[str, object], where: str, required: Sequence[str], optional: Sequence[str] = ()) -> None:
        for key in value:
            if key not in required and key not in optional:
                self.defects.add("UNKNOWN_KEY", where, f"the key {shown(key)} is not defined")
        for key in required:
            if key not in value:
                self.defects.add("MISSING_KEY", where, f"the key {shown(key)} is required")

    def string(self, value: dict[str, object], key: str, where: str) -> str | None:
        if key not in value:
            return None
        item = value[key]
        if not isinstance(item, str):
            self.defects.add("WRONG_TYPE", f"{where}.{key}", f"{shown(item)} is not a string")
            return None
        return item

    def obj(self, value: object, where: str) -> dict[str, object] | None:
        if not isinstance(value, dict):
            self.defects.add("WRONG_TYPE", where, f"{shown(value)} is not an object")
            return None
        return {str(key): item for key, item in value.items()}

    def array(self, key: str) -> list[object] | None:
        if key not in self.manifest:
            return None
        value = self.manifest[key]
        if not isinstance(value, list):
            self.defects.add("WRONG_TYPE", key, f"{shown(value)} is not a list")
            return None
        return list(value)

    def repository_path(self, value: str, where: str) -> bool:
        problem = repository_path_problem(value)
        if problem is not None:
            self.defects.add("PATH_ESCAPES", where, f"{shown(value)} is not a repository path: {problem}")
            return False
        return True

    def digest(self, value: dict[str, object], key: str, where: str) -> str | None:
        text = self.string(value, key, where)
        if text is None:
            return None
        if DIGEST.fullmatch(text) is None:
            self.defects.add("BAD_VALUE", f"{where}.{key}", f"{shown(text)} is not 64 lower-case hex digits")
            return None
        return text

    def bundle_path(self, value: dict[str, object], key: str, digest_key: str, where: str) -> None:
        text = self.string(value, key, where)
        digest = self.digest(value, digest_key, where)
        if text is None:
            return
        place = f"{where}.{key}"
        problem = repository_path_problem(text)
        if problem is None and text.casefold() == MANIFEST_NAME:
            problem = "it names the manifest"
        real = os.path.realpath(self.bundle / text) if problem is None else ""
        if problem is None and not inside(real, self.bundle_real):
            problem = "it resolves outside the bundle directory"
        if problem is not None:
            self.defects.add("PATH_ESCAPES", place, f"{shown(text)} is not a bundle path: {problem}")
            return
        self.listed.append(Listed(place, text, digest))
        self.listed_real.add(os.path.normcase(real))

    # -- sections

    def check(self) -> list[str]:
        manifest = self.manifest
        self.keys(manifest, "manifest", self.top_keys())
        self.check_schema()
        self.check_ticket()
        self.check_base_and_branch()
        self.check_seat()
        self.check_owner_words()
        self.check_files("tests")
        self.check_files("data")
        self.check_edits()
        self.check_cells()
        if self.schema_two or self.schema_three:
            self.check_pass_at_base()
            self.check_mutations()
        if self.schema_three:
            self.check_sentences()
            self.check_not_built()
            self.check_language()
        self.check_targets()
        self.check_listed_files()
        return self.defects.lines

    def top_keys(self) -> tuple[str, ...]:
        if self.schema_three:
            return (*TOP_KEYS, *SCHEMA_TWO_KEYS, *SCHEMA_THREE_KEYS)
        return (*TOP_KEYS, *SCHEMA_TWO_KEYS) if self.schema_two else TOP_KEYS

    def check_schema(self) -> None:
        if "schema_version" not in self.manifest:
            return
        value = self.manifest["schema_version"]
        if not is_integer(value):
            self.defects.add("WRONG_TYPE", "schema_version", f"{shown(value)} is not an integer")
        elif value not in (1, 2, 3):
            self.defects.add("BAD_VALUE", "schema_version", f"{shown(value)} is none of 1, 2 and 3")

    def check_ticket(self) -> None:
        if "ticket" not in self.manifest:
            return
        ticket = self.obj(self.manifest["ticket"], "ticket")
        if ticket is None:
            return
        self.keys(ticket, "ticket", TICKET_KEYS)
        leaf = self.string(ticket, "leaf", "ticket")
        if leaf is not None:
            self.repository_path(leaf, "ticket.leaf")
        if "revision" in ticket:
            revision = ticket["revision"]
            if not is_integer(revision):
                self.defects.add("WRONG_TYPE", "ticket.revision", f"{shown(revision)} is not an integer")
            elif isinstance(revision, int) and revision < 1:
                self.defects.add("BAD_VALUE", "ticket.revision", f"{shown(revision)} is less than 1")

    def check_base_and_branch(self) -> None:
        base = self.string(self.manifest, "base", "manifest")
        if base is not None and FULL_SHA.fullmatch(base) is None:
            self.defects.add("BAD_VALUE", "base", f"{shown(base)} is not 40 lower-case hex digits")
        branch = self.string(self.manifest, "branch", "manifest")
        if branch is not None and not branch_valid(branch):
            self.defects.add("BAD_VALUE", "branch", f"{shown(branch)} is not a branch name of the format")

    def check_seat(self) -> None:
        if "seat" not in self.manifest:
            return
        seat = self.obj(self.manifest["seat"], "seat")
        if seat is None:
            return
        self.keys(seat, "seat", (*SEAT_KEYS, SCHEMA_THREE_SEAT_KEY) if self.schema_three else SEAT_KEYS)
        for key in SEAT_KEYS:
            value = self.string(seat, key, "seat")
            if value is not None and SEAT_VALUE.fullmatch(value) is None:
                self.defects.add("SEAT_VALUE", f"seat.{key}", f"{shown(value)} is not one item of V4")
        if self.schema_three and SCHEMA_THREE_SEAT_KEY in seat:
            variable = seat[SCHEMA_THREE_SEAT_KEY]
            where = f"seat.{SCHEMA_THREE_SEAT_KEY}"
            if variable is not None and not isinstance(variable, str):
                self.defects.add("WRONG_TYPE", where, f"{shown(variable)} is neither a string nor null")
            elif isinstance(variable, str) and EFFORT_VARIABLE_NAME.fullmatch(variable) is None:
                self.defects.add("BAD_VALUE", where, f"{shown(variable)} is not a variable name [A-Z][A-Z0-9_]{{0,63}}")

    def check_owner_words(self) -> None:
        words = self.array("owner_words")
        if words is None:
            return
        if not words:
            self.defects.add("OWNER_QUOTE_EMPTY", "owner_words", "no owner quotation")
        for index, item in enumerate(words):
            where = f"owner_words[{index}]"
            entry = self.obj(item, where)
            if entry is None:
                continue
            self.keys(entry, where, OWNER_KEYS)
            date = self.string(entry, "date", where)
            if date is not None and not date_valid(date):
                self.defects.add("BAD_VALUE", f"{where}.date", f"{shown(date)} is not a date YYYY-MM-DD")
            source = self.string(entry, "source", where)
            if source is not None:
                self.repository_path(source, f"{where}.source")
            row = self.string(entry, "row", where)
            if row is not None and is_blank(row):
                self.defects.add("BAD_VALUE", f"{where}.row", "the row is blank")
            quote = self.string(entry, "quote", where)
            if quote is not None and is_blank(quote):
                self.defects.add("OWNER_QUOTE_EMPTY", f"{where}.quote", "the quotation is blank")

    def check_files(self, key: str) -> None:
        entries = self.array(key)
        if entries is None:
            return
        for index, item in enumerate(entries):
            where = f"{key}[{index}]"
            entry = self.obj(item, where)
            if entry is None:
                continue
            self.keys(entry, where, FILE_KEYS)
            self.bundle_path(entry, "file", "sha256", where)
            target = self.string(entry, "install_to", where)
            if target is not None and self.repository_path(target, f"{where}.install_to"):
                self.install_targets.append((f"{where}.install_to", target))
                if key == "tests" and ACCEPTANCE_FILE.fullmatch(target.rsplit("/", 1)[-1]) is not None:
                    self.acceptance.add(target)

    def check_edits(self) -> None:
        entries = self.array("edits")
        if entries is None:
            return
        for index, item in enumerate(entries):
            where = f"edits[{index}]"
            entry = self.obj(item, where)
            if entry is None:
                continue
            self.keys(entry, where, EDIT_KEYS)
            target = self.string(entry, "target", where)
            if target is not None and self.repository_path(target, f"{where}.target"):
                self.edit_targets.append((f"{where}.target", target))
            self.bundle_path(entry, "old", "old_sha256", where)
            self.bundle_path(entry, "new", "new_sha256", where)

    def check_cells(self) -> None:
        entries = self.array("cells")
        if entries is None:
            return
        ids = self.used_ids
        captures = self.used_captures
        for index, item in enumerate(entries):
            where = f"cells[{index}]"
            entry = self.obj(item, where)
            if entry is None:
                continue
            self.keys(entry, where, CELL_KEYS, CELL_OPTIONAL)
            cell_id = self.string(entry, "id", where)
            if cell_id is not None:
                if CELL_ID.fullmatch(cell_id) is None:
                    self.defects.add("BAD_VALUE", f"{where}.id", f"{shown(cell_id)} is not a cell id of V5")
                elif cell_id in STEP_NAMES:
                    self.defects.add("DUPLICATE_ID", f"{where}.id", f"{shown(cell_id)} is a step name")
                elif cell_id in ids:
                    self.defects.add("DUPLICATE_ID", f"{where}.id", f"{shown(cell_id)} is used twice")
                ids.add(cell_id)
            group = self.string(entry, "group", where)
            if group is not None and GROUP.fullmatch(group) is None:
                self.defects.add("BAD_VALUE", f"{where}.group", f"{shown(group)} is not a group of V6")
            self.check_argv(entry, where)
            cwd = self.string(entry, "cwd", where)
            if cwd is not None and cwd not in CWD_VALUES:
                self.defects.add("BAD_VALUE", f"{where}.cwd", f"{shown(cwd)} is neither worktree nor base_clone")
            if "expect_exit" in entry:
                expect = entry["expect_exit"]
                if expect is not None and not is_integer(expect):
                    self.defects.add("WRONG_TYPE", f"{where}.expect_exit", f"{shown(expect)} is neither an integer nor null")
                elif isinstance(expect, int) and not 0 <= expect <= 255:
                    self.defects.add("BAD_VALUE", f"{where}.expect_exit", f"{shown(expect)} is not 0 to 255")
            capture = self.string(entry, "capture", where)
            if capture is not None:
                folded = capture.casefold()
                if CAPTURE.fullmatch(capture) is None:
                    self.defects.add("BAD_VALUE", f"{where}.capture", f"{shown(capture)} is not a capture of V8")
                elif folded in STEP_CAPTURES:
                    self.defects.add("DUPLICATE_CAPTURE", f"{where}.capture", f"{shown(capture)} is a step capture")
                elif folded in captures:
                    self.defects.add("DUPLICATE_CAPTURE", f"{where}.capture", f"{shown(capture)} is used twice")
                captures.add(folded)
            if "host_lock" in entry and not isinstance(entry["host_lock"], bool):
                self.defects.add("WRONG_TYPE", f"{where}.host_lock", f"{shown(entry['host_lock'])} is not a boolean")
            if "input_digest" in entry:
                digest = entry["input_digest"]
                if digest is not None and not isinstance(digest, str):
                    self.defects.add("WRONG_TYPE", f"{where}.input_digest", f"{shown(digest)} is neither a string nor null")
                elif isinstance(digest, str) and INPUT_DIGEST.fullmatch(digest) is None:
                    self.defects.add("BAD_VALUE", f"{where}.input_digest", f"{shown(digest)} is not sha256:<64 hex>")

    def check_argv(self, entry: dict[str, object], where: str) -> None:
        if "argv" not in entry:
            return
        place = f"{where}.argv"
        argv = entry["argv"]
        if isinstance(argv, str):
            self.defects.add("SHELL_STRING", place, f"{shown(argv)} is a shell string, not a list")
            return
        if not isinstance(argv, list):
            self.defects.add("WRONG_TYPE", place, f"{shown(argv)} is not a list of strings")
            return
        items: list[str] = []
        for item in argv:
            if not isinstance(item, str):
                self.defects.add("WRONG_TYPE", place, f"the item {shown(item)} is not a string")
                return
            items.append(item)
        if not items:
            self.defects.add("BAD_VALUE", place, "the list is empty")
            return
        if not items[0]:
            self.defects.add("BAD_VALUE", place, "the first item is empty")
            return
        if ":" in items[0]:
            self.defects.add("SHELL_STRING", place, f"the program {shown(items[0])} holds a colon")
            return
        if shell_program(items[0]):
            self.defects.add("SHELL_STRING", place, f"the program {shown(items[0])} is a shell or starts another")
            return
        allowed = SCHEMA_TWO_PLACEHOLDERS if self.schema_two or self.schema_three else PLACEHOLDERS
        for item in items:
            for name in PLACEHOLDER.findall(item):
                if name not in allowed:
                    self.defects.add("BAD_VALUE", place, f"the placeholder {{{name}}} is not defined")

    def check_pass_at_base(self) -> None:
        cases = self.array("pass_at_base")
        if cases is None:
            return
        seen: set[str] = set()
        for index, item in enumerate(cases):
            where = f"pass_at_base[{index}]"
            if not isinstance(item, str):
                self.defects.add("WRONG_TYPE", where, f"{shown(item)} is not a string")
                continue
            test_file, separator, name = item.partition("::")
            if not separator:
                self.defects.add("BAD_VALUE", where, f"{shown(item)} is not written <test_file>::<name>")
                continue
            if test_file not in self.acceptance:
                self.defects.add("BAD_VALUE", where, f"{shown(test_file)} is not the install_to of an acceptance test")
            problem = case_name_problem(name)
            if problem is not None:
                self.defects.add("BAD_VALUE", where, f"{shown(item)}: {problem}")
            elif item in seen:
                self.defects.add("BAD_VALUE", where, f"{shown(item)} is given twice")
            seen.add(item)
        self.cases_listed = seen

    def check_mutations(self) -> None:
        entries = self.array("mutations")
        if entries is None:
            return
        for index, item in enumerate(entries):
            where = f"mutations[{index}]"
            entry = self.obj(item, where)
            if entry is None:
                continue
            self.keys(entry, where, MUTATION_KEYS)
            mutation_id = self.string(entry, "id", where)
            if mutation_id is not None:
                self.check_mutation_id(mutation_id, f"{where}.id")
            test_file = self.string(entry, "test_file", where)
            if test_file is not None and test_file not in self.acceptance:
                self.defects.add("BAD_VALUE", f"{where}.test_file", f"{shown(test_file)} is not the install_to of an acceptance test")
            test = self.string(entry, "test", where)
            problem = None if test is None else case_name_problem(test)
            if problem is not None:
                self.defects.add("BAD_VALUE", f"{where}.test", f"{shown(test)}: {problem}")
            change = self.string(entry, "change", where)
            if change is not None and is_blank(change):
                self.defects.add("BAD_VALUE", f"{where}.change", "the change is blank")

    def check_sentences(self) -> None:
        entries = self.array("sentences")
        if entries is None:
            return
        seen: set[str] = set()
        for index, item in enumerate(entries):
            where = f"sentences[{index}]"
            entry = self.obj(item, where)
            if entry is None:
                continue
            self.keys(entry, where, SENTENCE_KEYS)
            case = self.string(entry, "case", where)
            if case is not None:
                self.check_sentence_case(case, f"{where}.case", seen)
            text = self.string(entry, "text", where)
            problem = None if text is None else sentence_problem(text)
            if problem is not None:
                self.defects.add("BAD_VALUE", f"{where}.text", problem)

    def check_sentence_case(self, case: str, where: str, seen: set[str]) -> None:
        test_file, separator, name = case.partition("::")
        if not separator:
            self.defects.add("BAD_VALUE", where, f"{shown(case)} is not written <test_file>::<name>")
            return
        if test_file not in self.acceptance:
            self.defects.add("BAD_VALUE", where, f"{shown(test_file)} is not the install_to of an acceptance test")
            return
        problem = case_name_problem(name)
        if problem is not None:
            self.defects.add("BAD_VALUE", where, f"{shown(case)}: {problem}")
        elif case in self.cases_listed:
            self.defects.add("BAD_VALUE", where, f"{shown(case)} is in pass_at_base, so it has no sentence")
        elif case in seen:
            self.defects.add("BAD_VALUE", where, f"{shown(case)} has two sentences")
        seen.add(case)

    def check_not_built(self) -> None:
        entries = self.array("not_built")
        if entries is None:
            return
        if not entries:
            self.defects.add("BAD_VALUE", "not_built", "the list is empty: say what the revision does not build")
        for index, item in enumerate(entries):
            where = f"not_built[{index}]"
            if not isinstance(item, str):
                self.defects.add("WRONG_TYPE", where, f"{shown(item)} is not a string")
                continue
            problem = sentence_problem(item)
            if problem is not None:
                self.defects.add("BAD_VALUE", where, problem)

    def check_language(self) -> None:
        language = self.string(self.manifest, "sentence_language", "manifest")
        if language is not None and LANGUAGE_TAG.fullmatch(language) is None:
            self.defects.add("BAD_VALUE", "sentence_language", f"{shown(language)} is not a language tag")

    def check_mutation_id(self, mutation_id: str, where: str) -> None:
        if CELL_ID.fullmatch(mutation_id) is None:
            self.defects.add("BAD_VALUE", where, f"{shown(mutation_id)} is not an id of V5")
            return
        if mutation_id in STEP_NAMES or mutation_id in self.used_ids:
            self.defects.add("DUPLICATE_ID", where, f"{shown(mutation_id)} is a step name or used twice")
            return
        self.used_ids.add(mutation_id)
        capture = f"{mutation_id}.txt".casefold()
        if capture in STEP_CAPTURES or capture in self.used_captures:
            self.defects.add("DUPLICATE_CAPTURE", where, f"the capture {shown(capture)} of the mutation is used twice")
        self.used_captures.add(capture)

    def check_targets(self) -> None:
        seen: dict[str, str] = {}
        for where, target in self.install_targets:
            folded = target.casefold()
            if folded in seen:
                self.defects.add("DUPLICATE_PATH", where, f"{shown(target)} is installed twice")
            else:
                seen[folded] = where
        edited = {target.casefold() for _, target in self.edit_targets}
        for where, target in self.install_targets:
            if target.casefold() in edited:
                self.defects.add("DUPLICATE_PATH", where, f"{shown(target)} is both installed and edited")

    def check_listed_files(self) -> None:
        for listed in self.listed:
            path = self.bundle / listed.path
            if not path.is_file():
                self.defects.add("FILE_MISSING", listed.where, f"{shown(listed.path)} names no regular file")
                continue
            if listed.digest is None:
                continue
            try:
                actual = hashlib.sha256(path.read_bytes()).hexdigest()
            except OSError as error:
                self.defects.add("FILE_MISSING", listed.where, f"{shown(listed.path)} cannot be read: {error}")
                continue
            if actual != listed.digest:
                self.defects.add("DIGEST_MISMATCH", listed.where, f"{shown(listed.path)} has sha256 {actual}")
        manifest_real = os.path.normcase(os.path.realpath(self.bundle / MANIFEST_NAME))
        for folder, directories, files in os.walk(self.bundle):
            directories.sort()
            for name in sorted(files):
                path = Path(folder) / name
                if not path.is_file():
                    continue
                real = os.path.normcase(os.path.realpath(path))
                if real == manifest_real or real in self.listed_real:
                    continue
                relative = path.relative_to(self.bundle).as_posix()
                self.defects.add("FILE_UNLISTED", relative, "no entry of the manifest lists this file")


# ----------------------------------------------------------------------------- the state row


def state_cell(ticket_text: str) -> str | None:
    """The 狀態 cell of the first table row whose first cell is exactly `狀態` (dispatch lint R7)."""
    for line in ticket_text.splitlines():
        row = line.strip()
        if not row.startswith("|"):
            continue
        first, separator, rest = row[1:].partition("|")
        if separator and first.strip() == STATE_CELL:
            rest = rest.rstrip()
            return (rest[:-1] if rest.endswith("|") else rest).strip()
    return None


def state_digest_problem(ticket_text: str, manifest_bytes: bytes) -> str | None:
    expected = hashlib.sha256(manifest_bytes).hexdigest()
    head = f"expected {DIGEST_TOKEN}{expected}, found"
    cell = state_cell(ticket_text)
    if cell is None:
        return f"{head} no state row"
    count = cell.count(DIGEST_TOKEN)
    if count != 1:
        return f"{head} {count} {DIGEST_TOKEN} in the state cell"
    matched = DIGEST_RUN.match(cell.partition(DIGEST_TOKEN)[2])
    found = matched.group(0) if matched else ""
    if len(found) != 64:
        return f"{head} {found or 'nothing'} ({len(found)} characters, not 64)"
    if DIGEST.fullmatch(found) is None:
        return f"{head} {found} (not 64 lower-case hex digits)"
    if found != expected:
        return f"{head} {found} (a different digest)"
    return None


# ----------------------------------------------------------------------------- command line


@dataclass(frozen=True)
class Arguments:
    bundle: Path
    ticket: Path | None


def parse_arguments(argv: Sequence[str]) -> Arguments:
    positional: list[str] = []
    ticket: str | None = None
    index = 0
    while index < len(argv):
        argument = argv[index]
        if argument == "--ticket":
            if index + 1 >= len(argv):
                raise UsageError("--ticket needs a value")
            if ticket is not None:
                raise UsageError("--ticket is given twice")
            ticket = argv[index + 1]
            index += 2
            continue
        if argument.startswith("-") and argument != "-":
            raise UsageError(f"unknown option {argument}")
        positional.append(argument)
        index += 1
    if len(positional) != 1:
        raise UsageError("give exactly one bundle directory")
    return Arguments(Path(positional[0]), None if ticket is None else Path(ticket))


def lint(arguments: Arguments) -> int:
    bundle = arguments.bundle
    if not bundle.is_dir():
        raise UsageError(f"{bundle} is not a directory")
    try:
        raw = (bundle / MANIFEST_NAME).read_bytes()
    except OSError as error:
        raise UsageError(f"cannot read {bundle / MANIFEST_NAME}: {error}") from error
    ticket_text: str | None = None
    if arguments.ticket is not None:
        try:
            ticket_text = arguments.ticket.read_bytes().decode("utf-8")
        except (OSError, UnicodeDecodeError) as error:
            raise UsageError(f"cannot read {arguments.ticket} as UTF-8: {error}") from error
    lines: list[str]
    try:
        manifest = load_manifest(raw)
    except ManifestInvalid as error:
        lines = [f"MANIFEST_INVALID {MANIFEST_NAME}: {printable(str(error))}"]
    else:
        lines = Checker(bundle, manifest).check()
        if ticket_text is not None:
            problem = state_digest_problem(ticket_text, raw)
            if problem is not None:
                lines.append(f"STATE_DIGEST {printable(str(arguments.ticket))}: {printable(problem)}")
    for line in lines:
        print(line)
    print("LINT PASS" if not lines else f"LINT FAIL ({len(lines)})")
    return 0 if not lines else 1


def configure_streams() -> None:
    """Never let an unencodable character raise on output."""
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            try:
                stream.reconfigure(errors="backslashreplace")
            except (OSError, ValueError):
                pass


def main(argv: Sequence[str]) -> int:
    configure_streams()
    try:
        return lint(parse_arguments(argv))
    except UsageError as error:
        print(USAGE, file=sys.stderr)
        print(f"spec_bundle_lint.py: error: {error}", file=sys.stderr)
        return 3
    except Exception:  # an unexpected error is a tool fault, never a pass or a red
        traceback.print_exc()
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
