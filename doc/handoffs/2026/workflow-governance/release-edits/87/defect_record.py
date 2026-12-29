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
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import unicodedata
from collections.abc import Sequence
from dataclasses import dataclass
from datetime import date

EXIT_PASS = 0
EXIT_RED = 1
EXIT_FAULT = 2
EXIT_USAGE = 3

USAGE = "usage: defect_record.py check RECORD... | count --records DIR --repo DIR"

SCHEMA = 1
KEYS = (
    "schema",
    "id",
    "seen_on",
    "found",
    "where",
    "what",
    "introduced_by",
    "gate",
    "kind",
    "missed_because",
    "fixed_by",
)
GATES = ("ACCEPTANCE_TESTS", "RULE_ONLY_REVIEW", "CODE_REVIEW", "FLOOR", "READ_BACK", "NO_GATE")
KINDS = (
    "PATH_IDENTITY",
    "MISSING_VALUES",
    "AUTHORIZATION_BYPASS",
    "TOKEN_PARSING",
    "ERROR_CODE_CONSISTENCY",
    "EXCEPTION_BEHAVIOR",
    "TEST_TRUTHFULNESS",
    "XSS_PRIVILEGED_JS",
    "UI_CRAFT",
    "TASK_WORKTREE_BINDING",
    "ADAPTIVE_PROFILE",
    "POC_STAGING_ANCESTRY",
    "UNLISTED",
)
FOUND = ("IN_USE", "AFTER_DEPLOYMENT", "LATER_TICKET")
TEXT_LIMIT = 500
TEXT_REFUSED_CATEGORIES = frozenset({"Cc", "Cf", "Co", "Cs", "Cn", "Zl", "Zp"})
ID_FORM = re.compile(r"DEF-([0-9]{4})([0-9]{2})([0-9]{2})-([0-9]{3})")
DAY_FORM = re.compile(r"([0-9]{4})-([0-9]{2})-([0-9]{2})")
LEAF_MODES = (b"100644", b"100755")
STATE_KEY = "狀態"
INTEGRATED_PREFIX = "`INTEGRATED`"
TICKET_ROOT = "modules/tickets"


class Fault(Exception):
    """An input fault: reported on standard error, exit 2, never a red and never a pass."""


class Usage(Exception):
    """A usage error: exit 3 with nothing on standard output."""


def escaped(text: str) -> str:
    """The text with each character that str.isprintable refuses written in its unicode_escape form."""
    return "".join(char if char.isprintable() else char.encode("unicode_escape").decode("ascii") for char in text)


def emit(stream_name: str, lines: Sequence[str]) -> None:
    stream = sys.stdout if stream_name == "out" else sys.stderr
    data = "".join(line + "\n" for line in lines).encode("utf-8", errors="backslashreplace")
    stream.flush()
    stream.buffer.write(data)
    stream.buffer.flush()


def fault_line(reason: str) -> str:
    return "input fault: " + escaped(reason)


# ----------------------------------------------------------------------------------------------------
# The record


def day_of(year: str, month: str, day: str) -> date | None:
    try:
        return date(int(year), int(month), int(day))
    except ValueError:
        return None


def id_day(value: object) -> date | None:
    """The day of a valid id, or None when the value is not a valid id."""
    if not isinstance(value, str):
        return None
    match = ID_FORM.fullmatch(value)
    if match is None or match.group(4) == "000":
        return None
    return day_of(match.group(1), match.group(2), match.group(3))


def text_reason(value: object) -> str | None:
    """Why the value is not a text, or None when it is one."""
    if not isinstance(value, str):
        return "not a string"
    if not value.strip():
        return "blank"
    if value != value.strip():
        return "white space at an end"
    if len(value) > TEXT_LIMIT:
        return f"longer than {TEXT_LIMIT} characters"
    for char in value:
        if unicodedata.category(char) in TEXT_REFUSED_CATEGORIES:
            return "holds a line break, a control or an invisible character"
    return None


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


def leaf_reason(value: object) -> str | None:
    if value is None:
        return None
    if not isinstance(value, str):
        return "not a string or null"
    if not leaf_ok(value):
        return "not a ticket leaf"
    return None


def value_reason(key: str, value: object, record_day: date | None) -> str | None:
    """Why the value of the key breaks its rule, or None."""
    if key == "schema":
        if type(value) is int and value == SCHEMA:
            return None
        return f"not the integer {SCHEMA}"
    if key == "id":
        if id_day(value) is None:
            return "not DEF-YYYYMMDD-NNN with a day of the calendar and a number from 001 to 999"
        return None
    if key == "seen_on":
        if not isinstance(value, str):
            return "not a string"
        match = DAY_FORM.fullmatch(value)
        seen = day_of(match.group(1), match.group(2), match.group(3)) if match is not None else None
        if seen is None:
            return "not a day YYYY-MM-DD of the calendar"
        if record_day is not None and seen > record_day:
            return "after the day of the id"
        return None
    if key in ("found", "gate", "kind"):
        closed = {"found": FOUND, "gate": GATES, "kind": KINDS}[key]
        if isinstance(value, str) and value in closed:
            return None
        return "not one of " + ", ".join(closed)
    if key in ("introduced_by", "fixed_by"):
        return leaf_reason(value)
    return text_reason(value)


def reject_duplicates(pairs: list[tuple[str, object]]) -> dict[str, object]:
    result: dict[str, object] = {}
    for name, value in pairs:
        if name in result:
            raise ValueError("a key is given twice")
        result[name] = value
    return result


def reject_constant(name: str) -> object:
    raise ValueError(f"the constant {name} is not allowed")


def parse_record(data: bytes) -> dict[str, object] | str:
    """The object of a record file, or the reason that the file is not one."""
    if data.startswith(b"\xef\xbb\xbf"):
        return "starts with a byte-order mark"
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return "not UTF-8"
    try:
        loaded: object = json.loads(text, object_pairs_hook=reject_duplicates, parse_constant=reject_constant)
    except (ValueError, RecursionError):
        return "not JSON, or a key is given twice, or a non-finite constant"
    if not isinstance(loaded, dict):
        return "not one object"
    return {str(name): value for name, value in loaded.items()}


@dataclass
class Judged:
    name: str
    lines: list[str]
    record_id: str | None
    fields: dict[str, object] | None


def base_name(name: str) -> str:
    return name.replace("\\", "/").rsplit("/", 1)[-1]


def judge(name: str, data: bytes) -> Judged:
    """The red lines of one record file (without the checks across records)."""
    parsed = parse_record(data)
    if isinstance(parsed, str):
        return Judged(name, [f"RECORD_INVALID {name}: {parsed}"], None, None)
    lines: list[str] = []
    for key in parsed:
        if key not in KEYS:
            lines.append(f"KEY_UNKNOWN {name}: {key}")
    for key in KEYS:
        if key not in parsed:
            lines.append(f"KEY_MISSING {name}: {key}")
    record_day = id_day(parsed.get("id"))
    for key in KEYS:
        if key in parsed:
            reason = value_reason(key, parsed[key], record_day)
            if reason is not None:
                lines.append(f"VALUE_INVALID {name}: {key}: {reason}")
    valid_id: str | None = None
    if record_day is not None:
        identifier = parsed["id"]
        assert isinstance(identifier, str)
        valid_id = identifier
        if base_name(name) != identifier + ".json":
            lines.append(f"NAME_MISMATCH {name}: the file name is not {identifier}.json")
    return Judged(name, lines, valid_id, parsed)


def judge_all(items: Sequence[tuple[str, str]]) -> tuple[list[Judged], list[str]]:
    """Judge each record; the second value is the faults (one reason each) of the records not readable."""
    judged: list[Judged] = []
    faults: list[str] = []
    for shown, path in items:
        try:
            with open(path, "rb") as handle:
                data = handle.read()
        except OSError as error:
            faults.append(f"cannot read {shown}: {error.strerror or type(error).__name__}")
            continue
        judged.append(judge(shown, data))
    return judged, faults


def red_lines(judged: Sequence[Judged]) -> tuple[list[str], set[str]]:
    """Every red line (those of each record in order, then ID_REPEATED in the order of the records)
    and the names of the records that have one."""
    lines = [line for item in judged for line in item.lines]
    red_names = {item.name for item in judged if item.lines}
    first: dict[str, str] = {}
    for item in judged:
        if item.record_id is None:
            continue
        earlier = first.get(item.record_id)
        if earlier is None:
            first[item.record_id] = item.name
        else:
            lines.append(f"ID_REPEATED {item.name}: {item.record_id} is also the id of {earlier}")
            red_names.add(item.name)
    return [escaped(line) for line in lines], red_names


# ----------------------------------------------------------------------------------------------------
# check


def run_check(arguments: Sequence[str]) -> int:
    if not arguments:
        raise Usage("check needs at least one RECORD")
    for argument in arguments:
        if not argument.strip() or argument.startswith("-"):
            raise Usage("a RECORD is a path that does not start with '-' and is not blank")
    judged, faults = judge_all([(argument, argument) for argument in arguments])
    for reason in faults:
        emit("err", [fault_line(reason)])
    reds, _red_names = red_lines(judged)
    if reds:
        emit("out", [*reds, f"RECORDS FAIL ({len(reds)})"])
        return EXIT_RED
    if faults:
        emit("out", [f"RECORDS FAULT ({len(faults)})"])
        return EXIT_FAULT
    emit("out", [f"RECORDS PASS {len(judged)}"])
    return EXIT_PASS


# ----------------------------------------------------------------------------------------------------
# count


def find_records(directory: str) -> list[tuple[str, str]]:
    """(path below the directory with forward slashes, path to read) of every file whose name ends in .json."""
    found: list[tuple[str, str]] = []
    for current, _folders, names in os.walk(directory):
        for name in names:
            if not name.endswith(".json"):
                continue
            full = os.path.join(current, name)
            if not os.path.isfile(full):
                continue
            relative = os.path.relpath(full, directory).replace(os.sep, "/")
            found.append((relative, full))
    found.sort(key=lambda pair: pair[0])
    return found


def state_is_integrated(text: str) -> bool:
    for line in text.split("\n"):
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = re.split(r"(?<!\\)\|", stripped)[1:]
        if cells and cells[0].strip() == STATE_KEY:
            return len(cells) > 1 and cells[1].strip().startswith(INTEGRATED_PREFIX)
    return False


def integrated_tickets(repository: str) -> int:
    try:
        completed = subprocess.run(
            ["git", "-c", "core.quotepath=off", "ls-files", "-z", "-s", "--", TICKET_ROOT],
            cwd=repository,
            capture_output=True,
            check=False,
        )
    except OSError as error:
        raise Fault(f"git cannot be run: {error.strerror or type(error).__name__}") from error
    if completed.returncode != 0:
        message = completed.stderr.decode("utf-8", errors="replace").strip().splitlines()
        raise Fault("git ls-files failed: " + (message[-1] if message else f"exit {completed.returncode}"))
    leaves: set[str] = set()
    for entry in completed.stdout.split(b"\0"):
        if not entry:
            continue
        meta, separator, raw_path = entry.partition(b"\t")
        fields = meta.split(b" ")
        if not separator or len(fields) != 3 or fields[0] not in LEAF_MODES:
            continue
        path = raw_path.decode("utf-8", errors="surrogateescape")
        if leaf_ok(path):
            leaves.add(path)
    total = 0
    for leaf in sorted(leaves):
        try:
            with open(os.path.join(repository, leaf), "rb") as handle:
                text = handle.read().decode("utf-8", errors="replace")
        except OSError as error:
            raise Fault(f"cannot read the leaf {leaf}: {error.strerror or type(error).__name__}") from error
        if state_is_integrated(text):
            total += 1
    return total


def parse_count(arguments: Sequence[str]) -> tuple[str, str]:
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
    return options["--records"], options["--repo"]


def run_count(arguments: Sequence[str]) -> int:
    records_dir, repository = parse_count(arguments)
    judged, faults = judge_all(find_records(records_dir))
    integrated = integrated_tickets(repository)
    reds, red_names = red_lines(judged)
    counted = [item for item in judged if item.name not in red_names and item.fields is not None]
    gate_counts = {gate: 0 for gate in GATES}
    kind_counts = {kind: 0 for kind in KINDS}
    pair_counts: dict[tuple[str, str], int] = {}
    for item in counted:
        assert item.fields is not None
        gate = item.fields["gate"]
        kind = item.fields["kind"]
        assert isinstance(gate, str) and isinstance(kind, str)
        gate_counts[gate] += 1
        kind_counts[kind] += 1
        pair_counts[(gate, kind)] = pair_counts.get((gate, kind), 0) + 1
    lines = [f"GATE {gate} records={gate_counts[gate]}" for gate in GATES]
    lines += [f"KIND {kind} records={kind_counts[kind]}" for kind in KINDS]
    for gate in GATES:
        for kind in KINDS:
            if pair_counts.get((gate, kind), 0) >= 2:
                lines.append(f"REPEAT {gate} {kind} records={pair_counts[(gate, kind)]}")
    ratio = format(len(counted) / integrated, ".3f") if integrated else "none"
    lines.append(f"TOTAL records={len(counted)} integrated={integrated} per_integrated={ratio}")
    lines += reds
    for reason in faults:
        emit("err", [fault_line(reason)])
    emit("out", lines)
    if reds:
        return EXIT_RED
    return EXIT_FAULT if faults else EXIT_PASS


# ----------------------------------------------------------------------------------------------------


def main(argv: Sequence[str]) -> int:
    try:
        if not argv or argv[0] not in ("check", "count"):
            raise Usage("no command or an unknown command")
        if argv[0] == "check":
            return run_check(argv[1:])
        return run_count(argv[1:])
    except Usage:
        emit("err", [USAGE])
        return EXIT_USAGE
    except Fault as error:
        emit("err", [fault_line(str(error))])
        return EXIT_FAULT
    except Exception as error:  # noqa: BLE001 - any unexpected error is a fault, never a red
        emit("err", [fault_line(f"unexpected error: {type(error).__name__}: {error}")])
        return EXIT_FAULT


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
