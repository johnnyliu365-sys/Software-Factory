"""Acceptance tests of `defect_record.py check` (ticket 87, reference sections 2, 3 and 7)."""

from __future__ import annotations

from pathlib import Path

from defect_record_support import (
    FOUND,
    GATES,
    KINDS,
    LEAF_CART,
    LEAF_FIX,
    record,
    record_id,
    heads,
    run,
    without,
    write_record,
)


def test_a_record_of_the_fixed_form_passes(tmp_path: Path) -> None:
    path = write_record(tmp_path, record())
    result = run(["check", path.name], tmp_path)
    assert (result.code, result.stdout, result.stderr) == (0, "RECORDS PASS 1\n", "")


def test_every_value_of_each_closed_set_is_accepted(tmp_path: Path) -> None:
    names: list[str] = []
    number = 0
    for key, values in (("gate", GATES), ("kind", KINDS), ("found", FOUND)):
        for value in values:
            number += 1
            names.append(write_record(tmp_path, record(number, **{key: value})).name)
    number += 1
    names.append(write_record(tmp_path, record(number, introduced_by=None, fixed_by=LEAF_FIX)).name)
    number += 1
    names.append(write_record(tmp_path, record(number, what="字" * 500)).name)
    result = run(["check", *names], tmp_path)
    assert (result.code, result.stdout) == (0, f"RECORDS PASS {number}\n"), result.stdout


def test_a_value_outside_its_closed_set_is_refused(tmp_path: Path) -> None:
    names = [
        write_record(tmp_path, record(1, gate="REVIEW")).name,
        write_record(tmp_path, record(2, kind="missing_values")).name,
        write_record(tmp_path, record(3, found="REVIEW_NOTE")).name,
        write_record(tmp_path, record(4, schema=2)).name,
        write_record(tmp_path, record(5, found="CODE_REVIEW")).name,
        write_record(tmp_path, record(6, schema=True)).name,
    ]
    result = run(["check", *names], tmp_path)
    assert result.code == 1, result.stdout
    assert heads(result.lines) == [
        f"VALUE_INVALID {names[0]}: gate",
        f"VALUE_INVALID {names[1]}: kind",
        f"VALUE_INVALID {names[2]}: found",
        f"VALUE_INVALID {names[3]}: schema",
        f"VALUE_INVALID {names[4]}: found",
        f"VALUE_INVALID {names[5]}: schema",
        "RECORDS FAIL (6)",
    ]


def test_a_missing_or_an_unknown_key_is_refused(tmp_path: Path) -> None:
    fields = without(record(), "gate")
    fields["amount"] = 3
    path = write_record(tmp_path, fields)
    result = run(["check", path.name], tmp_path)
    assert result.code == 1, result.stdout
    assert result.lines == [
        f"KEY_UNKNOWN {path.name}: amount",
        f"KEY_MISSING {path.name}: gate",
        "RECORDS FAIL (2)",
    ]


def test_a_file_that_is_not_one_json_object_is_refused(tmp_path: Path) -> None:
    contents = [
        b'{"schema": 1, "id": "\xff"}\n',
        b'\xef\xbb\xbf{"schema": 1}\n',
        b"schema: 1\n",
        b'{"schema": 1, "schema": 1}\n',
        b'{"schema": NaN}\n',
        b"[]\n",
    ]
    names: list[str] = []
    for number, content in enumerate(contents, start=1):
        name = f"{record_id(number)}.json"
        (tmp_path / name).write_bytes(content)
        names.append(name)
    result = run(["check", *names], tmp_path)
    assert result.code == 1, result.stdout
    assert heads(result.lines) == [f"RECORD_INVALID {name}" for name in names] + ["RECORDS FAIL (6)"]


def test_the_file_name_must_be_the_id(tmp_path: Path) -> None:
    other = write_record(tmp_path, record(1), name=f"{record_id(2)}.json")
    plain = write_record(tmp_path, record(3), name="record.json")
    result = run(["check", other.name, plain.name], tmp_path)
    assert result.code == 1, result.stdout
    assert result.lines == [
        f"NAME_MISMATCH {other.name}: the file name is not {record_id(1)}.json",
        f"NAME_MISMATCH {plain.name}: the file name is not {record_id(3)}.json",
        "RECORDS FAIL (2)",
    ]


def test_a_day_that_is_not_a_day_of_the_calendar_is_refused(tmp_path: Path) -> None:
    names = [
        write_record(tmp_path, record(1, id="DEF-20261301-001")).name,
        write_record(tmp_path, record(2, id="DEF-20261221-000")).name,
        write_record(tmp_path, record(3, seen_on="2026-02-30")).name,
        write_record(tmp_path, record(4, seen_on="2026-12-22")).name,
        write_record(tmp_path, record(5, seen_on="20261220")).name,
        write_record(tmp_path, record(6, seen_on="2026-12-21")).name,
        write_record(tmp_path, record(7, id="DEF-20261221-0071")).name,
        write_record(tmp_path, record(8, seen_on="２０２６-12-20")).name,
    ]
    result = run(["check", *names], tmp_path)
    assert result.code == 1, result.stdout
    assert heads(result.lines) == [
        f"VALUE_INVALID {names[0]}: id",
        f"VALUE_INVALID {names[1]}: id",
        f"VALUE_INVALID {names[2]}: seen_on",
        f"VALUE_INVALID {names[3]}: seen_on",
        f"VALUE_INVALID {names[4]}: seen_on",
        f"VALUE_INVALID {names[6]}: id",
        f"VALUE_INVALID {names[7]}: seen_on",
        "RECORDS FAIL (7)",
    ]


def test_a_ticket_that_is_not_a_ticket_leaf_is_refused(tmp_path: Path) -> None:
    wrong: list[object] = [
        "modules/tickets/shop/README.md",
        "modules\\tickets\\shop\\12-cart-total.md",
        "modules/tickets/../shop/12-cart-total.md",
        "modules/tickets/12-cart-total.md",
        "/modules/tickets/shop/12-cart-total.md",
        "modules/tickets/shop/12-cart-total.txt",
        "doc/tickets/shop/12-cart-total.md",
        "C:modules/tickets/shop/12-cart-total.md",
        "",
        12,
    ]
    names: list[str] = []
    expected: list[str] = []
    for number, value in enumerate(wrong, start=1):
        key = "introduced_by" if number % 2 else "fixed_by"
        name = write_record(tmp_path, record(number, **{key: value})).name
        names.append(name)
        expected.append(f"VALUE_INVALID {name}: {key}")
    passing = write_record(tmp_path, record(len(wrong) + 1, introduced_by=LEAF_CART, fixed_by=LEAF_FIX)).name
    result = run(["check", *names, passing], tmp_path)
    assert result.code == 1, result.stdout
    assert heads(result.lines) == expected + [f"RECORDS FAIL ({len(wrong)})"]


def test_a_text_that_is_blank_or_not_one_line_is_refused(tmp_path: Path) -> None:
    wrong: list[tuple[str, object]] = [
        ("what", ""),
        ("where", "   "),
        ("missed_because", "第一行\n第二行"),
        ("what", " 前面有空白"),
        ("where", "看不見的字元‎在這裡"),
        ("what", "字" * 501),
        ("missed_because", None),
    ]
    names: list[str] = []
    expected: list[str] = []
    for number, (key, value) in enumerate(wrong, start=1):
        name = write_record(tmp_path, record(number, **{key: value})).name
        names.append(name)
        expected.append(f"VALUE_INVALID {name}: {key}")
    result = run(["check", *names], tmp_path)
    assert result.code == 1, result.stdout
    assert heads(result.lines) == expected + [f"RECORDS FAIL ({len(wrong)})"]


def test_two_records_with_one_id_are_refused(tmp_path: Path) -> None:
    write_record(tmp_path / "a", record(1))
    write_record(tmp_path / "b", record(1))
    first = f"a/{record_id(1)}.json"
    second = f"b/{record_id(1)}.json"
    result = run(["check", first, second], tmp_path)
    assert result.code == 1, result.stdout
    assert result.lines == [f"ID_REPEATED {second}: {record_id(1)} is also the id of {first}", "RECORDS FAIL (1)"]


def test_every_red_of_a_record_is_listed_in_order(tmp_path: Path) -> None:
    fields = without(record(1, gate="NONE"), "where")
    fields["note"] = "x"
    path = write_record(tmp_path, fields, name="other.json")
    result = run(["check", path.name], tmp_path)
    assert result.code == 1, result.stdout
    assert heads(result.lines) == [
        "KEY_UNKNOWN other.json: note",
        "KEY_MISSING other.json: where",
        "VALUE_INVALID other.json: gate",
        f"NAME_MISMATCH other.json: the file name is not {record_id(1)}.json",
        "RECORDS FAIL (4)",
    ]


def test_a_record_that_cannot_be_read_is_a_fault(tmp_path: Path) -> None:
    good = write_record(tmp_path, record(1)).name
    missing = f"{record_id(2)}.json"
    faulted = run(["check", good, missing], tmp_path)
    assert (faulted.code, faulted.stdout) == (2, "RECORDS FAULT (1)\n"), faulted.stdout
    assert faulted.stderr.startswith("input fault: ") and faulted.stderr.count("\n") == 1, faulted.stderr
    bad = write_record(tmp_path, record(3, gate="REVIEW")).name
    red = run(["check", missing, bad], tmp_path)
    assert red.code == 1, red.stdout
    assert heads(red.lines) == [f"VALUE_INVALID {bad}: gate", "RECORDS FAIL (1)"]


def test_a_usage_error_exits_3_and_prints_nothing(tmp_path: Path) -> None:
    good = write_record(tmp_path, record(1)).name
    folder = str(tmp_path)
    calls: list[list[str]] = [
        [],
        ["list", good],
        ["check"],
        ["check", "-x", good],
        ["check", " "],
        ["count", "--records", folder],
        ["count", "--repo", folder],
        ["count", "--records", folder, "--repo", folder, "--repo", folder],
        ["count", "--records", folder, "--repo"],
        ["count", "--records", str(tmp_path / "nowhere"), "--repo", folder],
        ["count", "--records", folder, "--repo", str(tmp_path / good)],
        ["count", "--records", folder, "--repo", folder, "extra"],
        ["count", "--records", folder, "--repo", folder, "--all"],
    ]
    for arguments in calls:
        result = run(arguments, tmp_path)
        assert (result.code, result.stdout) == (3, ""), (arguments, result.code, result.stdout)
        assert result.stderr.startswith("usage:"), (arguments, result.stderr)


def test_two_records_that_cannot_be_read_are_two_faults(tmp_path: Path) -> None:
    names = [f"{record_id(1)}.json", f"{record_id(2)}.json"]
    result = run(["check", *names], tmp_path)
    assert (result.code, result.stdout) == (2, "RECORDS FAULT (2)\n"), result.stdout
    faults = result.stderr.splitlines()
    assert len(faults) == 2 and all(line.startswith("input fault: ") for line in faults), result.stderr


def test_every_value_that_breaks_its_rule_is_listed(tmp_path: Path) -> None:
    path = write_record(tmp_path, record(1, seen_on="x", found="Z", gate="X", kind="Y"))
    result = run(["check", path.name], tmp_path)
    assert result.code == 1, result.stdout
    assert heads(result.lines) == [
        f"VALUE_INVALID {path.name}: seen_on",
        f"VALUE_INVALID {path.name}: found",
        f"VALUE_INVALID {path.name}: gate",
        f"VALUE_INVALID {path.name}: kind",
        "RECORDS FAIL (4)",
    ]


def test_a_red_line_stays_one_line(tmp_path: Path) -> None:
    fields = record(1)
    fields["a\nb\u200e\u3000c"] = 1
    path = write_record(tmp_path, fields)
    result = run(["check", path.name], tmp_path)
    assert result.code == 1, result.stdout
    assert result.lines == [f"KEY_UNKNOWN {path.name}: a\\nb\\u200e\\u3000c", "RECORDS FAIL (1)"]


def test_a_record_nested_too_deep_is_invalid(tmp_path: Path) -> None:
    name = f"{record_id(1)}.json"
    (tmp_path / name).write_bytes(b"[" * 100000 + b"]" * 100000 + b"\n")
    result = run(["check", name], tmp_path)
    assert (result.code, result.stderr) == (1, ""), (result.stdout, result.stderr)
    assert heads(result.lines) == [f"RECORD_INVALID {name}", "RECORDS FAIL (1)"]
