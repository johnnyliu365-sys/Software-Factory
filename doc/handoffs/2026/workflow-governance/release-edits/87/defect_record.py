"""Defect record: check the record of a defect found after integration, and count the records.

Usage:
  defect_record.py check RECORD...
  defect_record.py count --records DIR --repo DIR

A RECORD is one JSON file with the eleven keys of defect-record.md section 2. `check` prints one line
per red (RECORD_INVALID, KEY_UNKNOWN, KEY_MISSING, VALUE_INVALID, NAME_MISMATCH, ID_REPEATED) and then
`RECORDS PASS <n>`, `RECORDS FAIL (<k>)` or `RECORDS FAULT (<f>)`. `count` prints the records per gate and
per kind, the pairs that two records share, and the records per integrated ticket (section 6).

Exit codes: 0 pass, 1 a red (red before fault), 2 a fault (the reason on standard error), 3 usage error
(nothing on standard output). Every printed subject is escaped to one line. Standard library only.
Output uses LF.

Every finite set of this file (the gates, the kinds, the ways a defect was found, the keys, the codes of a
red line, the exits, the modes of an index entry) is a named type, and each value that comes from outside
(an argument, a line that git prints, a field of a record) is turned into one of these types, or into a
dataclass of them, where it enters.
"""
from __future__ import annotations

import json
import os
import re
import stat
import subprocess
import sys
import unicodedata
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from datetime import date
from enum import Enum, IntEnum, StrEnum
from typing import BinaryIO, Final, TypeVar

T = TypeVar("T")


class Exit(IntEnum):
    """The exit codes of every gate script."""

    PASS = 0
    RED = 1
    FAULT = 2
    USAGE = 3


class Gate(StrEnum):
    """The gate that should have refused a defect, in the order of the table of the reference."""

    ACCEPTANCE_TESTS = "ACCEPTANCE_TESTS"
    RULE_ONLY_REVIEW = "RULE_ONLY_REVIEW"
    CODE_REVIEW = "CODE_REVIEW"
    FLOOR = "FLOOR"
    READ_BACK = "READ_BACK"
    NO_GATE = "NO_GATE"


class Kind(StrEnum):
    """The kind of a defect, in the order of the list of the reference."""

    PATH_IDENTITY = "PATH_IDENTITY"
    MISSING_VALUES = "MISSING_VALUES"
    AUTHORIZATION_BYPASS = "AUTHORIZATION_BYPASS"
    TOKEN_PARSING = "TOKEN_PARSING"
    ERROR_CODE_CONSISTENCY = "ERROR_CODE_CONSISTENCY"
    EXCEPTION_BEHAVIOR = "EXCEPTION_BEHAVIOR"
    TEST_TRUTHFULNESS = "TEST_TRUTHFULNESS"
    XSS_PRIVILEGED_JS = "XSS_PRIVILEGED_JS"
    UI_CRAFT = "UI_CRAFT"
    TASK_WORKTREE_BINDING = "TASK_WORKTREE_BINDING"
    ADAPTIVE_PROFILE = "ADAPTIVE_PROFILE"
    POC_STAGING_ANCESTRY = "POC_STAGING_ANCESTRY"
    UNLISTED = "UNLISTED"


class Found(StrEnum):
    """How a defect was seen after the integration of the ticket that brought it in."""

    IN_USE = "IN_USE"
    AFTER_DEPLOYMENT = "AFTER_DEPLOYMENT"
    LATER_TICKET = "LATER_TICKET"


class Key(StrEnum):
    """The eleven keys of a record, in the order of the table of the reference."""

    SCHEMA = "schema"
    ID = "id"
    SEEN_ON = "seen_on"
    FOUND = "found"
    WHERE = "where"
    WHAT = "what"
    INTRODUCED_BY = "introduced_by"
    GATE = "gate"
    KIND = "kind"
    MISSED_BECAUSE = "missed_because"
    FIXED_BY = "fixed_by"


class Code(StrEnum):
    """The code that starts each red line."""

    RECORD_INVALID = "RECORD_INVALID"
    KEY_UNKNOWN = "KEY_UNKNOWN"
    KEY_MISSING = "KEY_MISSING"
    VALUE_INVALID = "VALUE_INVALID"
    NAME_MISMATCH = "NAME_MISMATCH"
    ID_REPEATED = "ID_REPEATED"


class FileMode(Enum):
    """The mode of an entry of the index: a regular file is a ticket leaf candidate, anything else is not."""

    REGULAR = b"100644"
    EXECUTABLE = b"100755"
    OTHER = b""


REGULAR_MODES: Final = frozenset({FileMode.REGULAR, FileMode.EXECUTABLE})

USAGE: Final = "usage: defect_record.py check RECORD... | count --records DIR --repo DIR"
SCHEMA: Final = 1
TEXT_LIMIT: Final = 500
TEXT_REFUSED_CATEGORIES: Final = frozenset({"Cc", "Cf", "Co", "Cs", "Cn", "Zl", "Zp"})
ID_FORM: Final = re.compile(r"DEF-([0-9]{4})([0-9]{2})([0-9]{2})-([0-9]{3})")
DAY_FORM: Final = re.compile(r"([0-9]{4})-([0-9]{2})-([0-9]{2})")
STATE_KEY: Final = "狀態"
INTEGRATED_PREFIX: Final = "`INTEGRATED`"
TICKET_ROOT: Final = "modules/tickets"
BYTE_ORDER_MARK: Final = b"\xef\xbb\xbf"


class Fault(Exception):
    """An input fault: reported on standard error, exit 2, never a red and never a pass."""


class Usage(Exception):
    """A usage error: exit 3 with nothing on standard output."""


@dataclass(frozen=True)
class Rejected:
    """A value from outside that breaks its rule, with the reason."""

    reason: str


@dataclass(frozen=True)
class RecordId:
    """A valid id `DEF-YYYYMMDD-NNN`: its text and the day it holds."""

    text: str
    day: date


@dataclass(frozen=True)
class TicketRef:
    """A ticket leaf, or None where the record says that the ticket is not known or not yet written."""

    leaf: str | None


@dataclass(frozen=True)
class DefectRecord:
    """A record without a red of its own."""

    id: RecordId
    seen_on: date
    found: Found
    where: str
    what: str
    introduced_by: TicketRef
    gate: Gate
    kind: Kind
    missed_because: str
    fixed_by: TicketRef


@dataclass(frozen=True)
class Judged:
    """What judging one record file gives: its red lines, its valid id and, when it has no red, the record."""

    name: str
    lines: tuple[str, ...]
    record_id: RecordId | None
    record: DefectRecord | None


@dataclass(frozen=True)
class Judgement:
    """The records judged, in order, and the faults of the records that could not be read."""

    judged: tuple[Judged, ...]
    faults: tuple[str, ...]


@dataclass(frozen=True)
class Reds:
    """Every red line of a run, and the positions of the records that have one."""

    lines: tuple[str, ...]
    red_positions: frozenset[int]


@dataclass(frozen=True)
class RecordFile:
    """A record file: the name it is shown by and the path it is read from."""

    shown: str
    path: str


@dataclass(frozen=True)
class RecordFiles:
    """The record files found below a directory, and the faults of the folders that could not be listed."""

    files: tuple[RecordFile, ...]
    faults: tuple[str, ...]


@dataclass(frozen=True)
class CheckCommand:
    records: tuple[str, ...]


@dataclass(frozen=True)
class CountCommand:
    records_dir: str
    repo: str


Command = CheckCommand | CountCommand


def escaped(text: str) -> str:
    """The text with each character that str.isprintable refuses written in its unicode_escape form."""
    return "".join(char if char.isprintable() else char.encode("unicode_escape").decode("ascii") for char in text)


def emit(stream: BinaryIO, lines: Sequence[str]) -> None:
    data = "".join(line + "\n" for line in lines).encode("utf-8", errors="backslashreplace")
    stream.flush()
    stream.write(data)
    stream.flush()


def fault_line(reason: str) -> str:
    return "input fault: " + escaped(reason)


def os_reason(error: OSError) -> str:
    return error.strerror or type(error).__name__


# ----------------------------------------------------------------------------------------------------
# The record


def day_of(year: str, month: str, day: str) -> date | None:
    try:
        return date(int(year), int(month), int(day))
    except ValueError:
        return None


def parse_id(value: object) -> RecordId | Rejected:
    if not isinstance(value, str):
        return Rejected("not a string")
    match = ID_FORM.fullmatch(value)
    day = None if match is None or match.group(4) == "000" else day_of(match.group(1), match.group(2), match.group(3))
    if day is None:
        return Rejected("not DEF-YYYYMMDD-NNN with a day of the calendar and a number from 001 to 999")
    return RecordId(value, day)


def parse_seen_on(value: object, record_day: date | None) -> date | Rejected:
    if not isinstance(value, str):
        return Rejected("not a string")
    match = DAY_FORM.fullmatch(value)
    seen = day_of(match.group(1), match.group(2), match.group(3)) if match is not None else None
    if seen is None:
        return Rejected("not a day YYYY-MM-DD of the calendar")
    if record_day is not None and seen > record_day:
        return Rejected("after the day of the id")
    return seen


def parse_schema(value: object) -> int | Rejected:
    if type(value) is int and value == SCHEMA:
        return value
    return Rejected(f"not the integer {SCHEMA}")


def parse_text(value: object) -> str | Rejected:
    if not isinstance(value, str):
        return Rejected("not a string")
    if not value.strip():
        return Rejected("blank")
    if value != value.strip():
        return Rejected("white space at an end")
    if len(value) > TEXT_LIMIT:
        return Rejected(f"longer than {TEXT_LIMIT} characters")
    for char in value:
        if unicodedata.category(char) in TEXT_REFUSED_CATEGORIES:
            return Rejected("holds a line break, a control or an invisible character")
    return value


def leaf_ok(value: str) -> bool:
    """A ticket leaf (defect-record.md section 2); the file is not looked for."""
    if not value or "\\" in value or ":" in value or value.startswith("/"):
        return False
    if any(unicodedata.category(char) == "Cc" for char in value):
        return False
    segments = value.split("/")
    if any(segment in ("", ".", "..") for segment in segments):
        return False
    if len(segments) < 4 or segments[0] != "modules" or segments[1] != "tickets":
        return False
    last = segments[-1]
    return last.endswith(".md") and last != "README.md"


def parse_ticket(value: object) -> TicketRef | Rejected:
    if value is None:
        return TicketRef(None)
    if not isinstance(value, str):
        return Rejected("not a string or null")
    if not leaf_ok(value):
        return Rejected("not a ticket leaf")
    return TicketRef(value)


def parse_found(value: object) -> Found | Rejected:
    if isinstance(value, str) and value in {member.value for member in Found}:
        return Found(value)
    return Rejected("not one of " + ", ".join(member.value for member in Found))


def parse_gate(value: object) -> Gate | Rejected:
    if isinstance(value, str) and value in {member.value for member in Gate}:
        return Gate(value)
    return Rejected("not one of " + ", ".join(member.value for member in Gate))


def parse_kind(value: object) -> Kind | Rejected:
    if isinstance(value, str) and value in {member.value for member in Kind}:
        return Kind(value)
    return Rejected("not one of " + ", ".join(member.value for member in Kind))


def reject_duplicates(pairs: list[tuple[str, object]]) -> dict[str, object]:
    result: dict[str, object] = {}
    for name, value in pairs:
        if name in result:
            raise ValueError("a key is given twice")
        result[name] = value
    return result


def reject_constant(name: str) -> object:
    raise ValueError(f"the constant {name} is not allowed")


def parse_object(data: bytes) -> dict[str, object] | Rejected:
    """The object of a record file, or the reason that the file is not one."""
    if data.startswith(BYTE_ORDER_MARK):
        return Rejected("starts with a byte-order mark")
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return Rejected("not UTF-8")
    try:
        loaded: object = json.loads(text, object_pairs_hook=reject_duplicates, parse_constant=reject_constant)
    except (ValueError, RecursionError):
        return Rejected("not JSON, or a key is given twice, or a non-finite constant, or nested too deep")
    if not isinstance(loaded, dict):
        return Rejected("not one object")
    return {str(name): value for name, value in loaded.items()}


def base_name(name: str) -> str:
    return name.replace("\\", "/").rsplit("/", 1)[-1]


def judge(name: str, data: bytes) -> Judged:
    """The red lines of one record file (without the check across records), and its record when it has none."""
    parsed = parse_object(data)
    if isinstance(parsed, Rejected):
        return Judged(name, (f"{Code.RECORD_INVALID} {name}: {parsed.reason}",), None, None)
    lines: list[str] = []
    for unknown in parsed:
        if unknown not in {key.value for key in Key}:
            lines.append(f"{Code.KEY_UNKNOWN} {name}: {unknown}")
    for key in Key:
        if key.value not in parsed:
            lines.append(f"{Code.KEY_MISSING} {name}: {key}")

    def take(key: Key, parser: Callable[[object], T | Rejected]) -> T | None:
        if key.value not in parsed:
            return None
        result = parser(parsed[key.value])
        if isinstance(result, Rejected):
            lines.append(f"{Code.VALUE_INVALID} {name}: {key}: {result.reason}")
            return None
        return result

    def parse_seen(value: object) -> date | Rejected:
        return parse_seen_on(value, None if record_id is None else record_id.day)

    taken_schema = take(Key.SCHEMA, parse_schema)
    record_id = take(Key.ID, parse_id)
    seen_on = take(Key.SEEN_ON, parse_seen)
    found = take(Key.FOUND, parse_found)
    where = take(Key.WHERE, parse_text)
    what = take(Key.WHAT, parse_text)
    introduced_by = take(Key.INTRODUCED_BY, parse_ticket)
    gate = take(Key.GATE, parse_gate)
    kind = take(Key.KIND, parse_kind)
    missed_because = take(Key.MISSED_BECAUSE, parse_text)
    fixed_by = take(Key.FIXED_BY, parse_ticket)
    if record_id is not None and base_name(name) != record_id.text + ".json":
        lines.append(f"{Code.NAME_MISMATCH} {name}: the file name is not {record_id.text}.json")
    record: DefectRecord | None = None
    if (
        not lines
        and taken_schema is not None
        and record_id is not None
        and seen_on is not None
        and found is not None
        and where is not None
        and what is not None
        and introduced_by is not None
        and gate is not None
        and kind is not None
        and missed_because is not None
        and fixed_by is not None
    ):
        record = DefectRecord(
            record_id, seen_on, found, where, what, introduced_by, gate, kind, missed_because, fixed_by
        )
    return Judged(name, tuple(lines), record_id, record)


def judge_all(files: Sequence[RecordFile]) -> Judgement:
    """Judge each record; the faults are those of the records that cannot be read."""
    judged: list[Judged] = []
    faults: list[str] = []
    for item in files:
        try:
            with open(item.path, "rb") as handle:
                data = handle.read()
        except OSError as error:
            faults.append(f"cannot read {item.shown}: {os_reason(error)}")
            continue
        judged.append(judge(item.shown, data))
    return Judgement(tuple(judged), tuple(faults))


def collect_reds(judged: Sequence[Judged]) -> Reds:
    """Every red line (those of each record in order, then ID_REPEATED in the order of the records) and the
    positions of the records that have one."""
    lines = [line for item in judged for line in item.lines]
    red_positions = {position for position, item in enumerate(judged) if item.lines}
    first: dict[str, str] = {}
    for position, item in enumerate(judged):
        if item.record_id is None:
            continue
        earlier = first.get(item.record_id.text)
        if earlier is None:
            first[item.record_id.text] = item.name
        else:
            lines.append(f"{Code.ID_REPEATED} {item.name}: {item.record_id.text} is also the id of {earlier}")
            red_positions.add(position)
    return Reds(tuple(escaped(line) for line in lines), frozenset(red_positions))


# ----------------------------------------------------------------------------------------------------
# check


def run_check(command: CheckCommand) -> Exit:
    judgement = judge_all([RecordFile(argument, argument) for argument in command.records])
    for reason in judgement.faults:
        emit(sys.stderr.buffer, [fault_line(reason)])
    reds = collect_reds(judgement.judged)
    if reds.lines:
        emit(sys.stdout.buffer, [*reds.lines, f"RECORDS FAIL ({len(reds.lines)})"])
        return Exit.RED
    if judgement.faults:
        emit(sys.stdout.buffer, [f"RECORDS FAULT ({len(judgement.faults)})"])
        return Exit.FAULT
    emit(sys.stdout.buffer, [f"RECORDS PASS {len(judgement.judged)}"])
    return Exit.PASS


# ----------------------------------------------------------------------------------------------------
# count


def find_records(directory: str) -> RecordFiles:
    """The files below the directory whose name ends in .json, shown by their path below it with forward
    slashes, in code-point order; a folder that cannot be listed, the directory itself among them, is a fault."""
    found: list[RecordFile] = []
    faults: list[str] = []

    def not_listed(error: OSError) -> None:
        place = error.filename if isinstance(error.filename, str) else directory
        shown = os.path.relpath(place, directory).replace(os.sep, "/")
        faults.append(f"cannot list {shown}: {os_reason(error)}")

    for current, _folders, names in os.walk(directory, onerror=not_listed):
        for name in names:
            if not name.endswith(".json"):
                continue
            full = os.path.join(current, name)
            shown = os.path.relpath(full, directory).replace(os.sep, "/")
            try:
                regular = stat.S_ISREG(os.stat(full).st_mode)
            except OSError as error:
                faults.append(f"cannot read {shown}: {os_reason(error)}")
                continue
            if not regular:
                continue
            found.append(RecordFile(shown, full))
    found.sort(key=lambda item: item.shown)
    return RecordFiles(tuple(found), tuple(faults))


def state_is_integrated(text: str) -> bool:
    """Whether the first table row of the text whose first cell is 狀態 has a second cell that starts with
    `INTEGRATED`; a later 狀態 row does not matter."""
    for line in text.split("\n"):
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = re.split(r"(?<!\\)\|", stripped)[1:]
        if cells and cells[0].strip() == STATE_KEY:
            return len(cells) > 1 and cells[1].strip().startswith(INTEGRATED_PREFIX)
    return False


def git_output(repository: str, arguments: Sequence[str]) -> bytes:
    """The standard output of one git query in the repository, run without the variables of the caller's
    environment whose names start with GIT_, so that only the argument --repo chooses the repository."""
    environment = {name: value for name, value in os.environ.items() if not name.startswith("GIT_")}
    try:
        completed = subprocess.run(
            ["git", *arguments], cwd=repository, env=environment, capture_output=True, check=False
        )
    except OSError as error:
        raise Fault(f"git cannot be run: {os_reason(error)}") from error
    if completed.returncode != 0:
        message = completed.stderr.decode("utf-8", errors="replace").strip().splitlines()
        raise Fault(f"git {arguments[0]} failed: " + (message[-1] if message else f"exit {completed.returncode}"))
    return completed.stdout


def file_mode(raw: bytes) -> FileMode:
    for mode in REGULAR_MODES:
        if mode.value == raw:
            return mode
    return FileMode.OTHER


def leaves_of_index(listing: bytes) -> list[str]:
    """The ticket leaves among the entries of `git ls-files -z -s`: regular files that are leaves."""
    leaves: set[str] = set()
    for entry in listing.split(b"\0"):
        if not entry:
            continue
        meta, separator, raw_path = entry.partition(b"\t")
        fields = meta.split(b" ")
        if not separator or len(fields) != 3 or file_mode(fields[0]) not in REGULAR_MODES:
            continue
        path = raw_path.decode("utf-8", errors="surrogateescape")
        if leaf_ok(path):
            leaves.add(path)
    return sorted(leaves)


def integrated_tickets(repository: str) -> int:
    """The number of integrated tickets of the work tree whose top is the repository."""
    answer = git_output(repository, ["rev-parse", "--is-inside-work-tree", "--show-prefix"])
    first, _newline, prefix = answer.decode("utf-8", errors="replace").partition("\n")
    if first.strip("\r") != "true" or prefix.strip("\r\n"):
        raise Fault("--repo is not the top of its work tree")
    listing = git_output(repository, ["ls-files", "-z", "-s", "--", TICKET_ROOT])
    total = 0
    for leaf in leaves_of_index(listing):
        try:
            with open(os.path.join(repository, leaf), "rb") as handle:
                text = handle.read().decode("utf-8", errors="replace")
        except (OSError, ValueError) as error:
            reason = os_reason(error) if isinstance(error, OSError) else type(error).__name__
            raise Fault(f"cannot read the leaf {leaf}: {reason}") from error
        if state_is_integrated(text):
            total += 1
    return total


def run_count(command: CountCommand) -> Exit:
    found = find_records(command.records_dir)
    judgement = judge_all(found.files)
    faults = [*found.faults, *judgement.faults]
    integrated = integrated_tickets(command.repo)
    reds = collect_reds(judgement.judged)
    counted = [
        item.record
        for position, item in enumerate(judgement.judged)
        if item.record is not None and position not in reds.red_positions
    ]
    gate_counts = {gate: 0 for gate in Gate}
    kind_counts = {kind: 0 for kind in Kind}
    pair_counts: dict[tuple[Gate, Kind], int] = {}
    for record in counted:
        gate_counts[record.gate] += 1
        kind_counts[record.kind] += 1
        pair_counts[(record.gate, record.kind)] = pair_counts.get((record.gate, record.kind), 0) + 1
    lines = [f"GATE {gate} records={gate_counts[gate]}" for gate in Gate]
    lines += [f"KIND {kind} records={kind_counts[kind]}" for kind in Kind]
    for gate in Gate:
        for kind in Kind:
            if pair_counts.get((gate, kind), 0) >= 2:
                lines.append(f"REPEAT {gate} {kind} records={pair_counts[(gate, kind)]}")
    ratio = format(len(counted) / integrated, ".3f") if integrated else "none"
    lines.append(f"TOTAL records={len(counted)} integrated={integrated} per_integrated={ratio}")
    lines += reds.lines
    for reason in faults:
        emit(sys.stderr.buffer, [fault_line(reason)])
    emit(sys.stdout.buffer, lines)
    if reds.lines:
        return Exit.RED
    return Exit.FAULT if faults else Exit.PASS


# ----------------------------------------------------------------------------------------------------
# The command line


def parse_count(arguments: Sequence[str]) -> CountCommand:
    options: dict[str, str] = {}
    index = 0
    while index < len(arguments):
        name = arguments[index]
        if name not in ("--records", "--repo"):
            raise Usage(f"unknown option or extra argument: {escaped(name)}")
        if name in options:
            raise Usage(f"{name} is given twice")
        if index + 1 >= len(arguments):
            raise Usage(f"{name} needs a value")
        options[name] = arguments[index + 1]
        index += 2
    for name in ("--records", "--repo"):
        if name not in options:
            raise Usage(f"{name} is missing")
        if not os.path.isdir(options[name]):
            raise Usage(f"{name} is not a directory")
    return CountCommand(options["--records"], options["--repo"])


def parse_check(arguments: Sequence[str]) -> CheckCommand:
    if not arguments:
        raise Usage("check needs at least one RECORD")
    for argument in arguments:
        if not argument.strip() or argument.startswith("-"):
            raise Usage("a RECORD is a path that does not start with '-' and is not blank")
    return CheckCommand(tuple(arguments))


def parse_command(argv: Sequence[str]) -> Command:
    if argv and argv[0] == "check":
        return parse_check(argv[1:])
    if argv and argv[0] == "count":
        return parse_count(argv[1:])
    raise Usage("no command or an unknown command")


def run(command: Command) -> Exit:
    if isinstance(command, CheckCommand):
        return run_check(command)
    return run_count(command)


def main(argv: Sequence[str]) -> int:
    try:
        return int(run(parse_command(argv)))
    except Usage:
        emit(sys.stderr.buffer, [USAGE])
        return int(Exit.USAGE)
    except Fault as error:
        emit(sys.stderr.buffer, [fault_line(str(error))])
        return int(Exit.FAULT)
    except Exception as error:  # noqa: BLE001 - any unexpected error is a fault, never a red
        emit(sys.stderr.buffer, [fault_line(f"unexpected error: {type(error).__name__}: {error}")])
        return int(Exit.FAULT)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
