#!/usr/bin/env python3
"""Make the read-back of a spec bundle and write its confirmation record (ticket 85).

    python spec_bundle_readback.py show   --bundle DIR --repo DIR --out FILE
    python spec_bundle_readback.py record --bundle DIR --repo DIR --read-back FILE --answer FILE
                                          --date DATE --source PATH --row TEXT

`show` writes the read-back of the bundle's manifest: the owner's words, one sentence for each acceptance test case
and what is not built, in three columns, one entry to a row, in the order of the manifest. `record` writes the
confirmation record of spec-bundle.md section 6 from the owner's answer. The reference is
spec-bundle-readback.md, beside spec_bundle_lint.py and spec_bundle_runner.py: this script follows it word for word.
Python 3.11, standard library only, no model call: the same input gives the same bytes.

Exit codes: 0 pass, 1 red, 2 tool fault, 3 usage error.
"""

from __future__ import annotations

import datetime
import hashlib
import json
import os
import re
import subprocess
import sys
import traceback
import unicodedata
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Final, Sequence

USAGE: Final[str] = (
    "usage: spec_bundle_readback.py show --bundle DIR --repo DIR --out FILE\n"
    "       spec_bundle_readback.py record --bundle DIR --repo DIR --read-back FILE --answer FILE"
    " --date DATE --source PATH --row TEXT"
)
SHOW_OPTIONS: Final[tuple[str, ...]] = ("--bundle", "--repo", "--out")
RECORD_OPTIONS: Final[tuple[str, ...]] = (
    "--bundle",
    "--repo",
    "--read-back",
    "--answer",
    "--date",
    "--source",
    "--row",
)
ALL_OPTIONS: Final[frozenset[str]] = frozenset(SHOW_OPTIONS) | frozenset(RECORD_OPTIONS)

MANIFEST_NAME: Final[str] = "manifest.json"
LINT_NAME: Final[str] = "spec_bundle_lint.py"
BOM: Final[bytes] = b"\xef\xbb\xbf"
LF: Final[str] = "\n"
SCHEMA: Final[int] = 3
STATE_CELL: Final[str] = "狀態"
STATE_WORD: Final[re.Pattern[str]] = re.compile(r"`([A-Z_]+)`")
NOTE_MARK: Final[str] = "reopened from"
NOTE: Final[re.Pattern[str]] = re.compile(
    r"reopened from `INTEGRATED` at `([0-9a-f]{40})`; reason:(\s.*)?", re.DOTALL
)
DATE: Final[re.Pattern[str]] = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
DRIVE: Final[re.Pattern[str]] = re.compile(r"[A-Za-z]:")
SHORT_NAME: Final[re.Pattern[str]] = re.compile(r"[^/]*~[0-9]")
SEGMENT_FORBIDDEN: Final[str] = '<>:"|?*'
RESERVED_NAMES: Final[frozenset[str]] = frozenset(
    {"con", "prn", "aux", "nul"} | {f"com{n}" for n in range(1, 10)} | {f"lpt{n}" for n in range(1, 10)}
)
UNSEEN_CATEGORIES: Final[frozenset[str]] = frozenset({"Cc", "Cf", "Co", "Cs", "Cn", "Zl", "Zp"})
MARKUP: Final[frozenset[str]] = frozenset("|`*_<>[]\\~&")
RECORD_SUFFIX: Final[str] = ".confirmation.json"
FILE_MODES: Final[frozenset[str]] = frozenset({"100644", "100755"})


class TicketState(Enum):
    """The eight states of the ticket template; the value is the word the leaf writes."""

    PLANNED = "PLANNED"
    IN_PROGRESS = "IN_PROGRESS"
    BLOCKED = "BLOCKED"
    DONE = "DONE"
    SUPERSEDED = "SUPERSEDED"
    REVIEW_APPROVED = "REVIEW_APPROVED"
    INTEGRATED = "INTEGRATED"
    CONVERGENCE_REPLANNED = "CONVERGENCE_REPLANNED"


class Kind(Enum):
    """What the state row at the base says about the revision (reference section 2)."""

    REOPENED = "reopened"
    NEW = "new"
    REPLANNED = "replanned"


class UsageError(Exception):
    """A command line the script cannot work on: exit 3."""


class Fault(Exception):
    """A tool fault: exit 2, with the reason on standard error."""


@dataclass(frozen=True)
class Words:
    """The fixed words of one language (reference section 3, "The fixed words", and section 2)."""

    title: str
    label_ticket: str
    ticket_value: str
    label_ownership: str
    label_sha: str
    label_base: str
    label_seat: str
    seat_value: str
    label_effort: str
    effort_variable: str
    effort_none: str
    label_language: str
    label_rows: str
    rows_value: str
    headers: tuple[str, str, str, str]
    closing: str
    heading: str
    replies: str
    reopened: str
    new_ticket: str
    replanned: str


ZH_HANT: Final[Words] = Words(
    title="票 {id} 第 {revision} 版的讀回",
    label_ticket="票",
    ticket_value="{leaf}，第 {revision} 版",
    label_ownership="是新票還是舊票",
    label_sha="規格包清單的指紋（sha256）",
    label_base="基準提交",
    label_seat="席位",
    seat_value="角色 {profile}，模型 {model}，強度 {effort}",
    label_effort="強度檢查",
    effort_variable="席位的第一步會看環境變數 {variable}，不是 {effort} 就停下",
    effort_none="沒有：沒有程式檢查席位實際用的強度",
    label_language="句子的語言",
    label_rows="列數",
    rows_value="你的原話 {a} 列（W），會做的事 {b} 列（S），不做的事 {c} 列（N），各照規格包清單裡的順序",
    headers=("#", "你的原話", "會做的事", "不做的事"),
    closing="每一列只放一項：列的位置不表示哪一句對應你的哪一句原話。",
    heading="每一列的出處",
    replies="你對這份讀回的任何回覆，都會一字不改地記成你的確認。",
    reopened="重開票 {id}：它已在提交 {commit} 整合（INTEGRATED）；重開的理由：{reason}",
    new_ticket="新票（基準提交裡票的狀態列寫 PLANNED，沒有重開註記）",
    replanned="重新規劃票 {id}：這張票還沒整合過（基準提交裡票的狀態列寫 {state}，沒有重開註記）",
)

EN: Final[Words] = Words(
    title="Read-back of ticket {id}, revision {revision}",
    label_ticket="ticket",
    ticket_value="{leaf}, revision {revision}",
    label_ownership="ownership",
    label_sha="manifest sha256",
    label_base="base",
    label_seat="seat",
    seat_value="profile {profile}, model {model}, effort {effort}",
    label_effort="effort check",
    effort_variable="the seat's first step stops unless the variable {variable} is {effort}",
    effort_none="none: no program checks the effort the seat runs on",
    label_language="sentence language",
    label_rows="rows",
    rows_value=(
        "{a} of the owner's words (W), {b} of what will be built (S), {c} of what will not be built (N), "
        "each list in the order of the manifest"
    ),
    headers=("#", "The owner's words", "What will be built", "What will not be built"),
    closing="Each row holds one entry: the place of a row does not pair a sentence with any of the owner's words.",
    heading="Where each row comes from",
    replies="Any reply you give to this read-back will be recorded word for word as your confirmation.",
    reopened="reopens ticket {id}, INTEGRATED at {commit}; reason: {reason}",
    new_ticket="a new ticket (the 狀態 row at the base: PLANNED, no reopening)",
    replanned=(
        "replans ticket {id}, which is not INTEGRATED "
        "(the 狀態 row at the base: {state}, no reopening)"
    ),
)

LANGUAGES: Final[dict[str, Words]] = {"zh-Hant": ZH_HANT, "en": EN}


# ----------------------------------------------------------------------------- small helpers


def printable(text: str) -> str:
    """One ASCII line whatever the text holds: control characters and other characters are written as escapes."""
    plain = "".join(
        character if (character.isprintable() or character == " ") else character.encode("unicode_escape").decode("ascii")
        for character in text
    )
    return plain.encode("ascii", "backslashreplace").decode("ascii")


def emit(lines: Sequence[str]) -> None:
    """Write the lines to standard output as ASCII bytes with LF, whatever the code page of the console."""
    data = "".join(printable(line) + "\n" for line in lines).encode("ascii")
    sys.stdout.buffer.write(data)
    sys.stdout.buffer.flush()


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def first_unseen(text: str, *, allow_line_break: bool) -> str | None:
    """`U+<hex>` of the first character of `text` that has no printed form, or None."""
    for character in text:
        if allow_line_break and character == "\n":
            continue
        if unicodedata.category(character) in UNSEEN_CATEGORIES:
            return f"U+{ord(character):04X}"
    return None


def escaped(text: str) -> str:
    """A text as a value of the read-back: a line break as <br>, each markup character after a backslash."""
    pieces: list[str] = []
    for character in text:
        if character == "\n":
            pieces.append("<br>")
        elif character in MARKUP:
            pieces.append("\\" + character)
        else:
            pieces.append(character)
    return "".join(pieces)


def repository_path_problem(path: str) -> str | None:
    """Rule V1 of spec-bundle.md: None when `path` is a repository path, else the reason it is not."""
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
            return f"the segment {json.dumps(segment, ensure_ascii=False)}"
        if segment.casefold() == ".git":
            return "a .git segment"
        if segment.startswith("-"):
            return f"the segment {json.dumps(segment, ensure_ascii=False)} starts with a dash"
        if any(character in SEGMENT_FORBIDDEN for character in segment):
            return f"the segment {json.dumps(segment, ensure_ascii=False)} holds one of {SEGMENT_FORBIDDEN}"
        if segment.endswith((".", " ")):
            return f"the segment {json.dumps(segment, ensure_ascii=False)} ends in a dot or a space"
        if segment.split(".", 1)[0].casefold() in RESERVED_NAMES:
            return f"the segment {json.dumps(segment, ensure_ascii=False)} is a reserved device name"
        if SHORT_NAME.fullmatch(segment) is not None:
            return f"the segment {json.dumps(segment, ensure_ascii=False)} may be a short name"
    return None


def date_valid(text: str) -> bool:
    if DATE.fullmatch(text) is None:
        return False
    try:
        datetime.date.fromisoformat(text)
    except ValueError:
        return False
    return True


def table_first_cells(text: str) -> list[str]:
    """The first cell, stripped, of each table row of `text` (the reading of dispatch lint rule R7)."""
    cells: list[str] = []
    for line in text.splitlines():
        row = line.strip()
        if not row.startswith("|"):
            continue
        first, separator, _rest = row[1:].partition("|")
        if separator:
            cells.append(first.strip())
    return cells


def state_cell(leaf_text: str) -> str | None:
    """The cell of the first table row whose first cell is exactly `狀態`, stripped (dispatch lint rule R7)."""
    # Split on LF only: a character that str.splitlines() takes for a line end (U+2028 and the like) stays in the row,
    # so that a reopening reason is copied whole or refused by first_unseen, never cut off. A CR before the LF is
    # removed by the strip.
    for line in leaf_text.split(LF):
        row = line.strip()
        if not row.startswith("|"):
            continue
        first, separator, rest = row[1:].partition("|")
        if separator and first.strip() == STATE_CELL:
            rest = rest.rstrip()
            return (rest[:-1] if rest.endswith("|") else rest).strip()
    return None


# ----------------------------------------------------------------------------- processes and git


def clean_environment() -> dict[str, str]:
    """The environment less the variables that point git at another repository."""
    environment = dict(os.environ)
    for name in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY", "GIT_COMMON_DIR"):
        environment.pop(name, None)
    return environment


def run_process(argv: Sequence[str]) -> tuple[int, bytes, bytes]:
    try:
        completed = subprocess.run(list(argv), capture_output=True, check=False, env=clean_environment())
    except OSError as error:
        raise Fault(f"cannot start {argv[0]}: {error}") from error
    return completed.returncode, completed.stdout, completed.stderr


def git(repo: str, *args: str) -> bytes:
    code, out, err = run_process(["git", "-c", "core.quotepath=false", "--literal-pathspecs", "-C", repo, *args])
    if code != 0:
        reason = err.decode("utf-8", errors="backslashreplace").strip()
        raise Fault(f"git {' '.join(args)} exited {code}: {reason}")
    return out


# ----------------------------------------------------------------------------- the manifest


@dataclass(frozen=True)
class OwnerWord:
    date: str
    source: str
    row: str
    quote: str


@dataclass(frozen=True)
class Sentence:
    case: str
    text: str


@dataclass(frozen=True)
class Manifest:
    digest: str
    leaf: str
    revision: int
    base: str
    profile: str
    model: str
    effort: str
    variable: str | None
    words: tuple[OwnerWord, ...]
    sentences: tuple[Sentence, ...]
    not_built: tuple[str, ...]
    language: str


def as_dict(value: object, where: str) -> dict[str, object]:
    if not isinstance(value, dict):
        raise Fault(f"manifest.json: {where} is not an object")
    result: dict[str, object] = {}
    for key, item in value.items():
        if not isinstance(key, str):
            raise Fault(f"manifest.json: {where} has a key that is not a string")
        result[key] = item
    return result


def as_list(value: object, where: str) -> list[object]:
    if not isinstance(value, list):
        raise Fault(f"manifest.json: {where} is not a list")
    return list(value)


def as_text(value: object, where: str) -> str:
    if not isinstance(value, str):
        raise Fault(f"manifest.json: {where} is not a string")
    return value


def as_int(value: object, where: str) -> int:
    if not isinstance(value, int) or isinstance(value, bool):
        raise Fault(f"manifest.json: {where} is not an integer")
    return value


def key_of(data: dict[str, object], key: str, where: str) -> object:
    if key not in data:
        raise Fault(f"manifest.json: {where} has no key {key}")
    return data[key]


def load_object(raw: bytes) -> dict[str, object]:
    try:
        loaded: object = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, ValueError) as error:
        raise Fault(f"manifest.json cannot be read: {error}") from error
    return as_dict(loaded, "the manifest")


def parse_manifest(raw: bytes, data: dict[str, object]) -> Manifest:
    ticket = as_dict(key_of(data, "ticket", "the manifest"), "ticket")
    seat = as_dict(key_of(data, "seat", "the manifest"), "seat")
    variable_value = key_of(seat, "effort_variable", "seat")
    variable = None if variable_value is None else as_text(variable_value, "seat.effort_variable")
    words: list[OwnerWord] = []
    for index, item in enumerate(as_list(key_of(data, "owner_words", "the manifest"), "owner_words")):
        entry = as_dict(item, f"owner_words[{index}]")
        words.append(
            OwnerWord(
                as_text(key_of(entry, "date", "owner_words"), "date"),
                as_text(key_of(entry, "source", "owner_words"), "source"),
                as_text(key_of(entry, "row", "owner_words"), "row"),
                as_text(key_of(entry, "quote", "owner_words"), "quote"),
            )
        )
    sentences: list[Sentence] = []
    for index, item in enumerate(as_list(key_of(data, "sentences", "the manifest"), "sentences")):
        entry = as_dict(item, f"sentences[{index}]")
        sentences.append(
            Sentence(
                as_text(key_of(entry, "case", "sentences"), "case"),
                as_text(key_of(entry, "text", "sentences"), "text"),
            )
        )
    not_built = [
        as_text(item, f"not_built[{index}]")
        for index, item in enumerate(as_list(key_of(data, "not_built", "the manifest"), "not_built"))
    ]
    return Manifest(
        digest=sha256_hex(raw),
        leaf=as_text(key_of(ticket, "leaf", "ticket"), "ticket.leaf"),
        revision=as_int(key_of(ticket, "revision", "ticket"), "ticket.revision"),
        base=as_text(key_of(data, "base", "the manifest"), "base"),
        profile=as_text(key_of(seat, "profile", "seat"), "seat.profile"),
        model=as_text(key_of(seat, "model", "seat"), "seat.model"),
        effort=as_text(key_of(seat, "effort", "seat"), "seat.effort"),
        variable=variable,
        words=tuple(words),
        sentences=tuple(sentences),
        not_built=tuple(not_built),
        language=as_text(key_of(data, "sentence_language", "the manifest"), "sentence_language"),
    )


# ----------------------------------------------------------------------------- the line on ownership


@dataclass(frozen=True)
class Ownership:
    kind: Kind
    ticket_id: str
    state: TicketState
    commit: str
    reason: str


def ticket_id_of(leaf: str) -> str:
    name = leaf.rsplit("/", 1)[-1]
    if name.endswith(".md"):
        name = name[: -len(".md")]
    return name.split("-", 1)[0]


def leaf_at_base(repo: str, base: str, leaf: str) -> tuple[str | None, str | None]:
    """(text, None) when the leaf is a regular file at `base`, else (None, detail)."""
    object_type = git(repo, "cat-file", "-t", base).decode("ascii", errors="replace").strip()
    if object_type != "commit":
        raise Fault(f"the base {base} is a {object_type}, not a commit")
    listing = git(repo, "ls-tree", "-z", "--full-tree", base, "--", leaf)
    entry: tuple[str, str, str] | None = None
    for item in listing.split(b"\0"):
        if not item:
            continue
        meta, _tab, name = item.partition(b"\t")
        if name.decode("utf-8", errors="replace") != leaf:
            continue
        parts = meta.decode("ascii", errors="replace").split(" ")
        if len(parts) == 3:
            entry = (parts[0], parts[1], parts[2])
    if entry is None:
        return None, "absent at the base"
    mode, kind, object_id = entry
    if kind != "blob" or mode not in FILE_MODES:
        return None, "not a file at the base"
    content = git(repo, "cat-file", "blob", object_id)
    try:
        return content.decode("utf-8"), None
    except UnicodeDecodeError:
        return None, "not UTF-8 at the base"


def read_ownership(repo: str, manifest: Manifest) -> Ownership | str:
    """The ownership of the revision, or the refusal line `OWNERSHIP_UNREADABLE` or `OWNERSHIP_UNSAID`."""
    leaf = manifest.leaf
    text, detail = leaf_at_base(repo, manifest.base, leaf)
    if text is None:
        return f"OWNERSHIP_UNREADABLE {leaf}: {detail}"
    cell = state_cell(text)
    if cell is None:
        return f"OWNERSHIP_UNREADABLE {leaf}: no state row at the base"
    matched = STATE_WORD.match(cell)
    state: TicketState | None = None
    if matched is not None:
        try:
            state = TicketState(matched.group(1))
        except ValueError:
            state = None
    if state is None:
        return f"OWNERSHIP_UNSAID {leaf}: the state cell names no state"
    ticket_id = ticket_id_of(leaf)
    commit = ""
    reason = ""
    reopened = False
    if NOTE_MARK in cell:
        if cell.count(NOTE_MARK) != 1:
            return f"OWNERSHIP_UNSAID {leaf}: the reopening note is not of its form"
        note = NOTE.fullmatch(cell[cell.index(NOTE_MARK) :])
        if note is None or not (note.group(2) or "").strip():
            return f"OWNERSHIP_UNSAID {leaf}: the reopening note is not of its form"
        commit = note.group(1)
        reason = (note.group(2) or "").strip()
        reopened = True
    if state not in (TicketState.PLANNED, TicketState.CONVERGENCE_REPLANNED):
        return f"OWNERSHIP_UNSAID {leaf}: the state is {state.value}"
    if reopened:
        return Ownership(Kind.REOPENED, ticket_id, state, commit, reason)
    if state is TicketState.PLANNED:
        return Ownership(Kind.NEW, ticket_id, state, "", "")
    return Ownership(Kind.REPLANNED, ticket_id, state, "", "")


def ownership_line(words: Words, ownership: Ownership) -> str:
    if ownership.kind is Kind.REOPENED:
        return words.reopened.format(
            id=escaped(ownership.ticket_id), commit=escaped(ownership.commit), reason=escaped(ownership.reason)
        )
    if ownership.kind is Kind.NEW:
        return words.new_ticket
    return words.replanned.format(id=escaped(ownership.ticket_id), state=escaped(ownership.state.value))


# ----------------------------------------------------------------------------- the read-back


@dataclass
class Made:
    """The result of making the read-back: refusal lines, or the bytes and the manifest's digest."""

    refusals: list[str] = field(default_factory=list)
    readback: bytes | None = None
    digest: str | None = None


def run_lint(bundle: str) -> int:
    lint = Path(__file__).resolve().parent / LINT_NAME
    code, _out, _err = run_process([sys.executable, "-I", "-X", "utf8", str(lint), bundle])
    return code


def render(manifest: Manifest, words: Words, ownership: Ownership) -> bytes:
    sources: list[str] = []
    for index, word in enumerate(manifest.words, 1):
        sources.append(f"W{index} {word.date} {word.source} {word.row}")
    for index, sentence in enumerate(manifest.sentences, 1):
        sources.append(f"S{index} {sentence.case}")
    longest = 0
    for source_line in sources:
        for run in re.findall(r"`+", source_line):
            longest = max(longest, len(run))
    fence = "`" * max(3, longest + 1)

    effort_line = (
        words.effort_none
        if manifest.variable is None
        else words.effort_variable.format(variable=escaped(manifest.variable), effort=escaped(manifest.effort))
    )
    lines: list[str] = [
        "# " + words.title.format(id=escaped(ticket_id_of(manifest.leaf)), revision=escaped(str(manifest.revision))),
        "",
        f"- {words.label_ticket}: "
        + words.ticket_value.format(leaf=escaped(manifest.leaf), revision=escaped(str(manifest.revision))),
        f"- {words.label_ownership}: {ownership_line(words, ownership)}",
        f"- {words.label_sha}: {escaped(manifest.digest)}",
        f"- {words.label_base}: {escaped(manifest.base)}",
        f"- {words.label_seat}: "
        + words.seat_value.format(
            profile=escaped(manifest.profile), model=escaped(manifest.model), effort=escaped(manifest.effort)
        ),
        f"- {words.label_effort}: {effort_line}",
        f"- {words.label_language}: {escaped(manifest.language)}",
        f"- {words.label_rows}: "
        + words.rows_value.format(a=len(manifest.words), b=len(manifest.sentences), c=len(manifest.not_built)),
        "",
        "| " + " | ".join(words.headers) + " |",
        "| --- | --- | --- | --- |",
    ]
    for index, word in enumerate(manifest.words, 1):
        lines.append(f"| W{index} | {escaped(word.quote)} |  |  |")
    for index, sentence in enumerate(manifest.sentences, 1):
        lines.append(f"| S{index} |  | {escaped(sentence.text)} |  |")
    for index, entry in enumerate(manifest.not_built, 1):
        lines.append(f"| N{index} |  |  | {escaped(entry)} |")
    lines += ["", words.closing, "", f"## {words.heading}", "", f"{fence}text"]
    lines += sources
    lines += [fence, "", words.replies]
    return ("\n".join(lines) + "\n").encode("utf-8")


def make_readback(bundle: str, repo: str) -> Made:
    """Run the lint, read the manifest once and make the read-back (reference sections 1 to 3)."""
    code = run_lint(bundle)
    if code in (1, 3):
        return Made(refusals=[f"LINT exit={code}"])
    if code != 0:
        raise Fault(f"{LINT_NAME} exited {code}")
    try:
        raw = (Path(bundle) / MANIFEST_NAME).read_bytes()
    except OSError as error:
        raise Fault(f"cannot read {MANIFEST_NAME}: {error}") from error
    data = load_object(raw)
    schema = data.get("schema_version")
    if not isinstance(schema, int) or isinstance(schema, bool) or schema != SCHEMA:
        return Made(refusals=[f"SCHEMA {schema}"])
    language = as_text(key_of(data, "sentence_language", "the manifest"), "sentence_language")
    words = LANGUAGES.get(language)
    if words is None:
        return Made(refusals=[f"LANGUAGE_UNSUPPORTED {language}"])
    manifest = parse_manifest(raw, data)
    refusals: list[str] = []
    ownership = read_ownership(repo, manifest)
    if isinstance(ownership, str):
        refusals.append(ownership)
    elif ownership.kind is Kind.REOPENED:
        unseen = first_unseen(ownership.reason, allow_line_break=False)
        if unseen is not None:
            refusals.append(f"UNSHOWABLE state: {unseen}")
    for index, word in enumerate(manifest.words):
        unseen = first_unseen(word.quote, allow_line_break=True)
        if unseen is not None:
            refusals.append(f"UNSHOWABLE owner_words[{index}].quote: {unseen}")
        unseen = first_unseen(word.row, allow_line_break=False)
        if unseen is not None:
            refusals.append(f"UNSHOWABLE owner_words[{index}].row: {unseen}")
    if refusals or isinstance(ownership, str):
        return Made(refusals=refusals, digest=manifest.digest)
    return Made(readback=render(manifest, words, ownership), digest=manifest.digest)


# ----------------------------------------------------------------------------- command line


@dataclass(frozen=True)
class ShowArgs:
    """The options of `show`, checked."""

    bundle: str
    repo: str
    out: str


@dataclass(frozen=True)
class RecordArgs:
    """The options of `record`, checked."""

    bundle: str
    repo: str
    read_back: str
    answer: str
    date: str
    source: str
    row: str


def collect_options(argv: Sequence[str], allowed: tuple[str, ...]) -> dict[str, str]:
    """The value of each option of `argv` (after the command): every option of `allowed`, once, with its value."""
    values: dict[str, str] = {}
    position = 1
    while position < len(argv):
        option = argv[position]
        if option not in allowed:
            raise UsageError(f"unknown option or extra argument {option!r}")
        if option in values:
            raise UsageError(f"{option} is given twice")
        if position + 1 >= len(argv) or argv[position + 1] in ALL_OPTIONS:
            raise UsageError(f"{option} has no value")
        values[option] = argv[position + 1]
        position += 2
    for option in allowed:
        if option not in values:
            raise UsageError(f"{option} is missing")
    return values


def check_directories(bundle: str, repo: str) -> None:
    if not os.path.isdir(bundle):
        raise UsageError("--bundle is not a directory")
    if not os.path.isdir(repo):
        raise UsageError("--repo is not a directory")


def parse_command(argv: Sequence[str]) -> ShowArgs | RecordArgs:
    if not argv:
        raise UsageError("no command")
    command = argv[0]
    if command == "show":
        shown = collect_options(argv, SHOW_OPTIONS)
        show = ShowArgs(bundle=shown["--bundle"], repo=shown["--repo"], out=shown["--out"])
        check_directories(show.bundle, show.repo)
        if os.path.isdir(show.out):
            raise UsageError("--out is a directory")
        parent = os.path.dirname(show.out) or "."
        if not os.path.isdir(parent):
            raise UsageError("the parent of --out is not a directory")
        return show
    if command == "record":
        recorded = collect_options(argv, RECORD_OPTIONS)
        record = RecordArgs(
            bundle=recorded["--bundle"],
            repo=recorded["--repo"],
            read_back=recorded["--read-back"],
            answer=recorded["--answer"],
            date=recorded["--date"],
            source=recorded["--source"],
            row=recorded["--row"],
        )
        check_directories(record.bundle, record.repo)
        return record
    raise UsageError(f"unknown command {command!r}")


def remove_quietly(path: str) -> None:
    try:
        os.remove(path)
    except OSError:
        pass


def command_show(args: ShowArgs) -> int:
    made = make_readback(args.bundle, args.repo)
    if made.readback is None:
        emit([*made.refusals, f"READBACK REFUSED ({len(made.refusals)})"])
        return 1
    out = args.out
    try:
        with open(out, "wb") as handle:
            handle.write(made.readback)
    except OSError as error:
        remove_quietly(out)
        raise Fault(f"cannot write {out}: {error}") from error
    emit([f"READBACK WRITTEN sha256={sha256_hex(made.readback)}"])
    return 0


def answer_problem(path: str) -> tuple[str | None, str | None]:
    """(quotation, None) for an answer file that is quoted as it is, else (None, reason)."""
    try:
        data = Path(path).read_bytes()
    except OSError:
        return None, "cannot be read"
    if data.startswith(BOM):
        return None, "a byte-order mark"
    try:
        quote = data.decode("utf-8")
    except UnicodeDecodeError:
        return None, "not UTF-8"
    if "\r" in quote:
        return None, "a carriage return"
    if quote.endswith("\n"):
        return None, "it ends with a line break"
    if not quote.strip():
        return None, "blank"
    return quote, None


def record_path_of(bundle: str) -> Path:
    real = Path(os.path.realpath(bundle))
    return real.parent / (real.name + RECORD_SUFFIX)


def command_record(args: RecordArgs) -> int:
    bundle, repo = args.bundle, args.repo
    read_back_arg, answer_arg = args.read_back, args.answer
    date, source, row = args.date, args.source, args.row
    made = make_readback(bundle, repo)
    lines: list[str] = list(made.refusals)
    if made.readback is not None:
        read_back_path = Path(read_back_arg)
        if not read_back_path.is_file():
            lines.append(f"READBACK_MISSING {read_back_arg}")
        else:
            try:
                given = read_back_path.read_bytes()
            except OSError:
                lines.append(f"READBACK_MISSING {read_back_arg}")
            else:
                if given != made.readback:
                    lines.append(f"READBACK_DIFFERS {read_back_arg}: not the read-back of this manifest")
    quote, reason = answer_problem(answer_arg)
    if reason is not None:
        lines.append(f"ANSWER_INVALID {answer_arg}: {reason}")
    if not date_valid(date):
        lines.append(f"DATE_INVALID {date}")
    source_text: str | None = None
    problem = repository_path_problem(source)
    if problem is not None:
        lines.append(f"SOURCE_INVALID {source}: {problem}")
    else:
        source_file = Path(repo) / source
        inside = os.path.realpath(source_file).startswith(os.path.realpath(repo).rstrip("\\/") + os.sep)
        if source_file.is_symlink() or not source_file.is_file() or not inside:
            lines.append(f"SOURCE_MISSING {source}")
        else:
            try:
                source_text = source_file.read_bytes().decode("utf-8")
            except UnicodeDecodeError:
                lines.append(f"SOURCE_INVALID {source}: not UTF-8")
            except OSError:
                lines.append(f"SOURCE_MISSING {source}")
    if not row.strip():
        lines.append("ROW_INVALID: blank")
    elif source_text is not None and row not in table_first_cells(source_text):
        lines.append(f"ROW_NOT_FOUND {source}")
    path = record_path_of(bundle)
    if os.path.lexists(path):
        lines.append(f"RECORD_EXISTS {path}")
    if lines or quote is None or made.digest is None:
        emit([*lines, f"RECORD REFUSED ({len(lines)})"])
        return 1
    record: dict[str, object] = {
        "schema_version": 1,
        "manifest_sha256": made.digest,
        "owner_answer": {"date": date, "source": source, "row": row, "quote": quote},
    }
    data = (json.dumps(record, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    try:
        with open(path, "xb") as handle:
            try:
                handle.write(data)
            except OSError:
                handle.close()
                remove_quietly(str(path))
                raise
    except FileExistsError:
        emit([f"RECORD_EXISTS {path}", "RECORD REFUSED (1)"])
        return 1
    except OSError as error:
        raise Fault(f"cannot write {path}: {error}") from error
    emit([f"RECORD WRITTEN sha256={made.digest}"])
    return 0


def emit_error(text: str) -> None:
    """Write `text` to standard error as ASCII bytes with LF, one line to a line, whatever the console's encoding."""
    lines = text.splitlines() or [""]
    data = "".join(printable(line) + LF for line in lines).encode("ascii")
    try:
        sys.stderr.buffer.write(data)
        sys.stderr.buffer.flush()
    except (OSError, ValueError):
        pass


def main(argv: Sequence[str]) -> int:
    try:
        args = parse_command(argv)
        return command_show(args) if isinstance(args, ShowArgs) else command_record(args)
    except UsageError as error:
        emit_error(USAGE)
        emit_error(f"spec_bundle_readback.py: error: {error}")
        return 3
    except Fault as error:
        emit_error(f"spec_bundle_readback.py: tool fault: {error}")
        return 2
    except Exception:  # an unexpected error is a tool fault, never a pass or a red
        emit_error(traceback.format_exc())
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
