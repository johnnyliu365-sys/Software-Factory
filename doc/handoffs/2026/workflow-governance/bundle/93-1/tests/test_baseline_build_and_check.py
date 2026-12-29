"""Acceptance tests of ticket 93: the baseline file, build and check (reference sections 1 to 6)."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

from baseline_support import (
    APP_TEXT,
    BASELINE,
    FIX,
    MARK_MISSING_LINE,
    PROGRAM,
    THREE_ROWS,
    Project,
    app_row,
    break_hello,
    built_project,
    make_project,
    python,
    require_program,
    row_digest,
    rows_text,
    run,
)


def test_build_writes_each_rows_value_and_digest_and_check_passes(tmp_path: Path) -> None:
    project = make_project(tmp_path, rows=THREE_ROWS)
    result = project.build()
    assert result.code == 0, result.text()
    assert result.lines == [
        "NEW hello",
        "  + exit=0",
        "  + hello, world",
        "NEW sum",
        "  + exit=0",
        "  + 5",
        "NEW missing",
        "  + exit=4",
        "  + no such invoice",
        f"WROTE {BASELINE}",
        f"next: read every NEW and CHANGED row above; commit {BASELINE} alone, in your own terminal",
        "BUILD DONE 3",
    ]
    assert project.expected_of("hello") == {"exit": 0, "lines": ["hello, world"], "sha256": row_digest(0, ["hello, world"])}
    assert project.expected_of("missing") == {"exit": 4, "lines": ["no such invoice"], "sha256": row_digest(4, ["no such invoice"])}
    assert project.git("status", "--porcelain").splitlines() == [f" M {BASELINE}"], "build stages and commits nothing"
    project.commit_all("baseline")
    checked = project.check()
    assert checked.code == 0, checked.text()
    assert checked.lines[0] == MARK_MISSING_LINE
    assert checked.lines[-1] == "BASELINE PASS 3"


def test_check_names_the_row_the_old_value_and_the_new_value_of_a_row_that_differs(tmp_path: Path) -> None:
    project = built_project(tmp_path)
    break_hello(project)
    result = project.check(agent=True)
    assert result.code == 1, result.text()
    start = result.lines.index("DIFFERS hello")
    assert result.lines[start:start + 5] == [
        "DIFFERS hello",
        "  - exit=0",
        "  - hello, world",
        "  + exit=0",
        "  + Hello, World!",
    ]
    assert "DIFFERS sum" not in result.lines and "DIFFERS missing" not in result.lines
    assert result.lines[-2:] == ["BASELINE FAIL (1 of 3)", FIX["DIFFERS"]]


def test_build_is_refused_in_an_agents_shell_and_writes_nothing(tmp_path: Path) -> None:
    project = make_project(tmp_path, rows=THREE_ROWS)
    before = project.read_text(BASELINE)
    result = project.build(agent=True)
    assert result.code == 1, result.text()
    assert result.lines == ["REFUSED AGENT_SHELL build: the owner's own command; run it in your own terminal"]
    assert project.read_text(BASELINE) == before


def test_build_refuses_a_work_tree_with_changes_other_than_the_baseline_file(tmp_path: Path) -> None:
    project = make_project(tmp_path, rows=THREE_ROWS)
    break_hello(project)
    before = project.read_text(BASELINE)
    result = project.build()
    assert result.code == 1, result.text()
    assert result.lines == [f"REFUSED DIRTY 1: commit or stash every change but {BASELINE} first"]
    assert project.read_text(BASELINE) == before
    project.write("notes.txt", "an untracked file does not count\n")
    project.git("checkout", "--", "app.py")
    project.write(BASELINE, rows_text([*THREE_ROWS, app_row("sum-two", "sum", "1", "1")]))
    allowed = project.build()
    assert allowed.code == 0, allowed.text()
    assert allowed.lines[-1] == "BUILD DONE 4"


def test_build_with_a_row_changes_only_that_row_and_prints_its_old_and_new_value(tmp_path: Path) -> None:
    project = built_project(tmp_path)
    old_sum = project.expected_of("sum")
    project.write("app.py", APP_TEXT.replace('print("hello, world")', 'print("hello, world!")').replace("sum(int", "1 + sum(int"))
    project.commit_all("a new greeting, meant; and a broken sum, not meant")
    result = project.build("hello")
    assert result.code == 0, result.text()
    assert result.lines == [
        "CHANGED hello",
        "  - exit=0",
        "  - hello, world",
        "  + exit=0",
        "  + hello, world!",
        f"WROTE {BASELINE}",
        f"next: read every NEW and CHANGED row above; commit {BASELINE} alone, in your own terminal",
        "BUILD DONE 1",
    ]
    assert project.expected_of("hello")["lines"] == ["hello, world!"]
    assert project.expected_of("sum") == old_sum, "a row not named keeps its value"
    unknown = project.build("nothing-like-it")
    assert unknown.code == 1, unknown.text()
    assert unknown.lines == ["REFUSED UNKNOWN_ROW nothing-like-it: no row of that id that is not retired"]


def test_a_row_whose_output_changes_from_run_to_run_is_refused_as_unstable(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    project.write("clock.py", "import time\nprint('now', time.perf_counter_ns())\n")
    project.write(BASELINE, rows_text([app_row("hello", "hello"), {"id": "clock", "argv": [python(), "clock.py"], "seconds": 5}]))
    project.commit_all("rows")
    before = project.read_text(BASELINE)
    result = project.build()
    assert result.code == 1, result.text()
    assert "NEW hello" in result.lines
    start = result.lines.index("UNSTABLE clock")
    assert result.lines[start + 1] == "  - exit=0" and result.lines[start + 2].startswith("  - now ")
    assert result.lines[start + 3] == "  + exit=0" and result.lines[start + 4].startswith("  + now ")
    assert result.lines[start + 2][4:] != result.lines[start + 4][4:]
    assert result.lines[-2:] == [
        "BUILD REFUSED (1)",
        "fix: make the command print the same on every run (a fixed time, a sorted order, a relative path), then build again",
    ]
    assert project.read_text(BASELINE) == before, "nothing is written"


def test_a_row_that_runs_past_its_seconds_is_ended_and_never_equals_its_value(tmp_path: Path) -> None:
    project = built_project(tmp_path, marked=False)
    project.write("app.py", APP_TEXT.replace('print("hello, world")', 'import time\n    time.sleep(60)'))
    result = project.check()
    assert result.code == 1, result.text()
    start = result.lines.index("DIFFERS hello")
    assert result.lines[start:start + 4] == ["DIFFERS hello", "  - exit=0", "  - hello, world", "  + TIMEOUT 1"]
    project.commit_all("slow")
    built = project.build("hello")
    assert built.code == 1, built.text()
    assert built.lines == [
        "TIMEOUT hello: TIMEOUT 1",
        "BUILD REFUSED (1)",
        "fix: raise the seconds of the row, or make its command end sooner",
    ]


def test_output_that_is_not_utf8_and_the_path_of_the_top_have_one_fixed_value(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    project.write(
        "odd.py",
        "import os, sys\nsys.stdout.buffer.write(b'caf\\xe9\\r\\n')\nprint('here:', os.getcwd())\nprint('slashes:', os.getcwd().replace('\\\\', '/'))\n",
    )
    project.write(BASELINE, rows_text([{"id": "odd", "argv": [python(), "odd.py"], "seconds": 5}]))
    project.commit_all("rows")
    result = project.build()
    assert result.code == 0, result.text()
    assert project.expected_of("odd")["lines"] == ["caf\\xe9", "here: {top}", "slashes: {top}"]
    project.commit_all("baseline")
    assert project.check().lines[-1] == "BASELINE PASS 1"


def test_rows_run_at_the_top_without_the_git_variables(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    project.write("where.py", "import os\nprint(os.getcwd())\nprint(sorted(k for k in os.environ if k.upper().startswith('GIT_')))\n")
    project.write(BASELINE, rows_text([{"id": "where", "argv": [python(), "where.py"], "seconds": 5}]))
    project.commit_all("rows")
    sub = project.path / "doc"
    project.sandbox.owner["GIT_TEST_LEAK"] = "1"
    require_program()
    result = run([python(), "-I", "-X", "utf8", str(PROGRAM), "build", "--repo", str(sub)], sub, project.sandbox.owner)
    assert result.code == 0, result.text()
    assert project.expected_of("where")["lines"] == ["{top}", "[]"]


def test_a_retired_row_is_kept_and_not_run_and_an_unbuilt_row_is_not_baseline(tmp_path: Path) -> None:
    project = built_project(tmp_path, marked=False)
    document = project.baseline()
    rows = document["rows"]
    assert isinstance(rows, list)
    first = rows[0]
    assert isinstance(first, dict)
    first["retired"] = True
    rows.append(app_row("later", "sum", "4", "4"))
    project.write(BASELINE, json.dumps(document) + "\n")
    project.commit_all("retire hello, list later")
    break_hello(project)
    result = project.check()
    assert result.code == 0, result.text()
    assert "UNBUILT later: not in the baseline until the owner builds it" in result.lines
    assert not any(line.startswith("DIFFERS") for line in result.lines)
    assert result.lines[-1] == "BASELINE PASS 2"
    project.git("checkout", "--", "app.py")
    built = project.build()
    assert built.code == 0, built.text()
    assert [line for line in built.lines if not line.startswith("  ")][:3] == ["SAME sum", "SAME missing", "NEW later"]
    kept = project.baseline()["rows"]
    assert isinstance(kept, list) and isinstance(kept[0], dict)
    assert kept[0]["id"] == "hello" and kept[0]["retired"] is True, "a retired row stays in the file"


def test_an_expected_value_changed_by_hand_is_edited(tmp_path: Path) -> None:
    project = built_project(tmp_path, marked=False)
    project.write(BASELINE, project.read_text(BASELINE).replace('"hello, world"', '"Hello, World!"'))
    break_hello(project)
    result = project.check()
    assert result.code == 1, result.text()
    assert "EDITED hello: its expected value does not match its digest; only build writes it" in result.lines
    assert "DIFFERS hello" not in result.lines
    assert result.lines[-2:] == ["BASELINE FAIL (1 of 3)", FIX["EDITED"]]


def test_a_baseline_file_of_the_wrong_form_is_unreadable(tmp_path: Path) -> None:
    project = built_project(tmp_path, marked=False)
    good = rows_text(THREE_ROWS)
    wrong = {
        "a key given twice": '{"schema": 1, "schema": 1, "rows": []}\n',
        "a byte-order mark": "﻿" + good,
        "an unknown key": good.replace('"seconds": 1', '"seconds": 1, "shell": true', 1),
        "an id of the wrong form": good.replace('"id": "hello"', '"id": "Hello World"'),
        "an id given twice": good.replace('"id": "sum"', '"id": "hello"'),
        "seconds of zero": good.replace('"seconds": 1', '"seconds": 0', 1),
        "an argv that is a string": rows_text([{"id": "x", "argv": "python app.py hello", "seconds": 1}]),
        "no rows": '{"schema": 1, "rows": []}\n',
        "a constant that is not finite": good.replace('"seconds": 1', '"seconds": NaN', 1),
    }
    for reason, text in wrong.items():
        project.write(BASELINE, text)
        result = project.check()
        assert result.code == 1, f"{reason}\n{result.text()}"
        assert any(line.startswith(f"BASELINE_UNREADABLE {BASELINE}: ") for line in result.lines), f"{reason}\n{result.text()}"
        assert result.lines[-1] == FIX["BASELINE_UNREADABLE"], reason
        built = project.build()
        assert built.code == 1 and len(built.lines) == 1, f"{reason}\n{built.text()}"
        assert built.lines[0].startswith(f"REFUSED BASELINE_UNREADABLE {BASELINE}: "), reason


def test_a_project_without_the_file_is_told_not_on_by_the_commands_a_person_runs(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    line = f"REFUSED NOT_ON {BASELINE} is missing: write its rows first (baseline reference, section 2)"
    for result in (project.build(), project.check(), project.mark()):
        assert result.code == 1, result.text()
        assert result.lines == [line]


def test_check_writes_a_result_that_names_the_tree_only_on_a_clean_work_tree(tmp_path: Path) -> None:
    project = built_project(tmp_path, marked=False)
    result_file = project.path / ".git" / "baseline-result.json"
    tree = project.tip("HEAD^{tree}")
    clean = project.check()
    assert f"RESULT {tree}" in clean.lines, clean.text()
    digest = hashlib.sha256((project.path / BASELINE).read_bytes()).hexdigest()
    written = json.loads(result_file.read_bytes().decode("utf-8"))
    assert written == {"schema": 1, "tree": tree, "baseline": digest, "verdict": "PASS", "rows": 3}
    result_file.unlink()
    break_hello(project)
    dirty = project.check()
    assert "RESULT NOT_WRITTEN the work tree differs from HEAD" in dirty.lines, dirty.text()
    assert not result_file.exists()


def test_usage_errors_exit_3_with_nothing_on_standard_output(tmp_path: Path) -> None:
    project = make_project(tmp_path, rows=THREE_ROWS)
    require_program()
    calls = [
        [],
        ["pin"],
        ["check"],
        ["check", "--repo", str(project.path), "--row", "hello"],
        ["gate", "--repo", str(project.path)],
        ["gate", "--repo", str(project.path), "--commit", "HEAD", "--commit", "HEAD"],
        ["build", "--repo", str(project.path), "--all-rows"],
        ["check", "--repo", str(project.path / "no-such-folder")],
        ["check", "--repo", str(project.path), "extra"],
    ]
    for argv in calls:
        result = run([python(), "-I", "-X", "utf8", str(PROGRAM), *argv], project.path, project.sandbox.owner)
        assert result.code == 3, f"{argv}\n{result.text()}"
        assert result.stdout == "", argv


def test_a_folder_outside_git_is_a_fault_and_prints_nothing(tmp_path: Path) -> None:
    folder = tmp_path / "not-a-repository"
    folder.mkdir()
    project = Project(folder, make_project(tmp_path).sandbox)
    for result in (project.check(), project.gate("HEAD")):
        assert result.code == 2, result.text()
        assert result.stdout == ""
        assert result.stderr.strip() != ""
