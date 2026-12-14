"""Ticket 83 acceptance: spec_bundle_lint.py, called as a command line on bundles built here.

Each refusal of the format's section 4 has one red case; each red case changes one thing in a
valid bundle and must give exactly that one code.
"""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

import pytest

from spec_bundle_support import (
    LINT,
    assert_lint_red,
    build_bundle,
    cell,
    entry,
    items,
    lint,
    mutation,
    obj,
    run_script,
    sha256_bytes,
    write_manifest,
)

BASE = "1234567890abcdef1234567890abcdef12345678"

Mutation = Callable[[dict[str, object], Path], None]


def valid_bundle(tmp_path: Path) -> tuple[Path, dict[str, object]]:
    bundle = tmp_path / "bundle"
    bundle.mkdir()
    cells = [
        cell("P1", "tests", ["{python}", "-m", "pytest", "tests/test_feature.py", "-q"]),
        cell("F1", "final", ["{python}", "-c", "print('{base}')"], cwd="base_clone", expect_exit=None, host_lock=True),
    ]
    manifest = build_bundle(bundle, base=BASE, cells=cells)
    obj(items(manifest["cells"])[1])["input_digest"] = None
    write_manifest(bundle, manifest)
    return bundle, manifest


def mutated(tmp_path: Path, mutation: Mutation) -> Path:
    bundle, manifest = valid_bundle(tmp_path)
    mutation(manifest, bundle)
    write_manifest(bundle, manifest)
    return bundle


def test_a_valid_bundle_passes(tmp_path: Path) -> None:
    bundle, _ = valid_bundle(tmp_path)
    result = lint(bundle)
    assert result.code == 0, result.stdout + result.stderr
    assert result.lines == ["LINT PASS"]


def test_an_input_digest_of_the_reserved_form_passes(tmp_path: Path) -> None:
    def digest(manifest: dict[str, object], _: Path) -> None:
        entry(manifest, "cells", 0)["input_digest"] = "sha256:" + "0" * 64

    result = lint(mutated(tmp_path, digest))
    assert result.code == 0, result.stdout


@pytest.mark.parametrize(
    "raw",
    [
        b'{"schema_version": 1, "schema_version": 1}\n',
        b"{not json\n",
        b"\xef\xbb\xbf{}\n",
        b'{"schema_version": NaN}\n',
        b"[]\n",
    ],
    ids=["repeated-key", "not-json", "byte-order-mark", "nan", "not-an-object"],
)
def test_manifest_invalid(tmp_path: Path, raw: bytes) -> None:
    bundle, _ = valid_bundle(tmp_path)
    (bundle / "manifest.json").write_bytes(raw)
    assert_lint_red(lint(bundle), "MANIFEST_INVALID")


def _unknown_top(manifest: dict[str, object], _: Path) -> None:
    manifest["boundary"] = ["src/"]


def _unknown_in_cell(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "cells", 0)["shell"] = True


def _missing_branch(manifest: dict[str, object], _: Path) -> None:
    del manifest["branch"]


def _missing_capture(manifest: dict[str, object], _: Path) -> None:
    del entry(manifest, "cells", 0)["capture"]


def _host_lock_text(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "cells", 0)["host_lock"] = "yes"


def _exit_bool(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "cells", 0)["expect_exit"] = True


def _argv_numbers(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "cells", 0)["argv"] = ["{python}", 3]


def _upper_base(manifest: dict[str, object], _: Path) -> None:
    manifest["base"] = BASE.upper()


def _unknown_placeholder(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "cells", 0)["argv"] = ["{python}", "{candidate}"]


def _bad_cwd(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "cells", 0)["cwd"] = "home"


def _short_digest(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "tests", 0)["sha256"] = "abc"


def _exit_too_large(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "cells", 0)["expect_exit"] = 256


def _schema_four(manifest: dict[str, object], _: Path) -> None:
    manifest["schema_version"] = 4


def _revision_zero(manifest: dict[str, object], _: Path) -> None:
    obj(manifest["ticket"])["revision"] = 0


def _bad_branch(manifest: dict[str, object], _: Path) -> None:
    manifest["branch"] = "work..tip"


def _bad_date(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "owner_words", 0)["date"] = "2026-12-3"


def _blank_row(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "owner_words", 0)["row"] = " "


def _lower_id(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "cells", 0)["id"] = "p1"


def _bad_group(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "cells", 0)["group"] = "Tests"


def _bad_capture(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "cells", 0)["capture"] = "P1.log"


def _short_input_digest(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "cells", 0)["input_digest"] = "sha256:" + "0" * 63


def _empty_argv(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "cells", 0)["argv"] = []


def _empty_program(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "cells", 0)["argv"] = ["", "-m", "pytest"]


@pytest.mark.parametrize(
    ("code", "mutation"),
    [
        ("UNKNOWN_KEY", _unknown_top),
        ("UNKNOWN_KEY", _unknown_in_cell),
        ("MISSING_KEY", _missing_branch),
        ("MISSING_KEY", _missing_capture),
        ("WRONG_TYPE", _host_lock_text),
        ("WRONG_TYPE", _exit_bool),
        ("WRONG_TYPE", _argv_numbers),
        ("BAD_VALUE", _upper_base),
        ("BAD_VALUE", _unknown_placeholder),
        ("BAD_VALUE", _bad_cwd),
        ("BAD_VALUE", _short_digest),
        ("BAD_VALUE", _exit_too_large),
        ("BAD_VALUE", _schema_four),
        ("BAD_VALUE", _revision_zero),
        ("BAD_VALUE", _bad_branch),
        ("BAD_VALUE", _bad_date),
        ("BAD_VALUE", _blank_row),
        ("BAD_VALUE", _lower_id),
        ("BAD_VALUE", _bad_group),
        ("BAD_VALUE", _bad_capture),
        ("BAD_VALUE", _short_input_digest),
        ("BAD_VALUE", _empty_argv),
        ("BAD_VALUE", _empty_program),
    ],
    ids=[
        "unknown-top-key",
        "unknown-cell-key",
        "missing-branch",
        "missing-capture",
        "host-lock-text",
        "exit-bool",
        "argv-numbers",
        "upper-case-base",
        "unknown-placeholder",
        "bad-cwd",
        "short-digest",
        "exit-256",
        "schema-4",
        "revision-0",
        "branch-dot-dot",
        "date-short",
        "row-blank",
        "id-lower-case",
        "group-upper-case",
        "capture-not-txt",
        "input-digest-63",
        "argv-empty",
        "program-empty",
    ],
)
def test_schema_refusals(tmp_path: Path, code: str, mutation: Mutation) -> None:
    assert_lint_red(lint(mutated(tmp_path, mutation)), code)


@pytest.mark.parametrize(
    "argv",
    [
        "python -m pytest tests -q",
        ["bash", "-c", "python -m pytest tests"],
        ["C:/Windows/System32/cmd.EXE", "/c", "dir"],
        ["pwsh", "-Command", "Get-ChildItem"],
        ["C:\\Windows\\System32\\cmd.exe", "/c", "dir"],
        ["/usr/bin/env", "bash", "-c", "python -m pytest tests"],
        ["tools/run-tests.BAT"],
        ["tools/probe.bat "],
        ["bash.exe. "],
        ["tools:probe"],
    ],
    ids=[
        "string",
        "bash",
        "cmd-exe",
        "pwsh",
        "backslash-cmd",
        "env",
        "batch-file",
        "batch-file-trailing-space",
        "shell-trailing-dot-and-space",
        "colon",
    ],
)
def test_shell_string(tmp_path: Path, argv: object) -> None:
    def shell(manifest: dict[str, object], _: Path) -> None:
        entry(manifest, "cells", 0)["argv"] = argv

    assert_lint_red(lint(mutated(tmp_path, shell)), "SHELL_STRING")


@pytest.mark.parametrize(
    ("key", "field", "value"),
    [
        ("tests", "install_to", "../outside.py"),
        ("tests", "install_to", "/abs/test_x.py"),
        ("tests", "install_to", "C:/x/test_x.py"),
        ("tests", "install_to", "tests\\test_x.py"),
        ("data", "install_to", ".GIT/hooks/pre-commit"),
        ("data", "install_to", "docs//notice.md"),
        ("data", "file", "../outside.md"),
        ("edits", "target", "./config.txt"),
        ("data", "install_to", "docs/notice.md:stream"),
        ("data", "install_to", "docs/Aux.md"),
        ("data", "install_to", "docs/notice.md."),
        ("data", "install_to", "docs /notice.md"),
        ("data", "install_to", "GIT~1/hooks/post-checkout"),
        ("data", "install_to", "docs/-notice.md"),
    ],
    ids=[
        "parent",
        "absolute",
        "drive",
        "backslash",
        "git-dir",
        "empty-segment",
        "bundle-parent",
        "dot-segment",
        "colon",
        "reserved-name",
        "trailing-dot",
        "trailing-space",
        "short-name",
        "leading-dash",
    ],
)
def test_path_escapes(tmp_path: Path, key: str, field: str, value: str) -> None:
    def escape(manifest: dict[str, object], bundle: Path) -> None:
        listed = entry(manifest, key, 0)
        if field == "file":  # the file the entry named is removed, so nothing else is unlisted
            original = listed[field]
            assert isinstance(original, str)
            (bundle / original).unlink()
        listed[field] = value

    assert_lint_red(lint(mutated(tmp_path, escape)), "PATH_ESCAPES")


def test_file_missing(tmp_path: Path) -> None:
    bundle, _ = valid_bundle(tmp_path)
    (bundle / "data" / "notice.md").unlink()
    assert_lint_red(lint(bundle), "FILE_MISSING")


def test_digest_mismatch(tmp_path: Path) -> None:
    bundle, _ = valid_bundle(tmp_path)
    test_file = bundle / "tests" / "test_feature.py"
    test_file.write_bytes(test_file.read_bytes() + b"\n")
    assert_lint_red(lint(bundle), "DIGEST_MISMATCH")


def test_an_edit_digest_is_checked_too(tmp_path: Path) -> None:
    bundle, _ = valid_bundle(tmp_path)
    (bundle / "data" / "config.new").write_bytes(b"beta three\n")
    assert_lint_red(lint(bundle), "DIGEST_MISMATCH")


def test_file_unlisted(tmp_path: Path) -> None:
    bundle, _ = valid_bundle(tmp_path)
    (bundle / "data" / "notes.txt").write_bytes(b"not pinned\n")
    assert_lint_red(lint(bundle), "FILE_UNLISTED")


def _duplicate_id(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "cells", 1)["id"] = "P1"


def _step_name_id(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "cells", 1)["id"] = "VERIFY"


def _duplicate_capture(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "cells", 1)["capture"] = "p1.txt"


def _step_capture(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "cells", 1)["capture"] = "CHECK.txt"


def _install_twice(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "data", 0)["install_to"] = "tests/test_feature.py"


def _install_and_edit(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "data", 0)["install_to"] = "config.txt"


@pytest.mark.parametrize(
    ("code", "mutation"),
    [
        ("DUPLICATE_ID", _duplicate_id),
        ("DUPLICATE_ID", _step_name_id),
        ("DUPLICATE_CAPTURE", _duplicate_capture),
        ("DUPLICATE_CAPTURE", _step_capture),
        ("DUPLICATE_PATH", _install_twice),
        ("DUPLICATE_PATH", _install_and_edit),
    ],
    ids=["id-twice", "id-step-name", "capture-case", "capture-step", "install-twice", "install-and-edit"],
)
def test_duplicates(tmp_path: Path, code: str, mutation: Mutation) -> None:
    assert_lint_red(lint(mutated(tmp_path, mutation)), code)


@pytest.mark.parametrize(
    ("field", "value"),
    [("model", "model a"), ("effort", "high,low"), ("profile", "-standard"), ("effort", "")],
    ids=["model-blank", "effort-list", "profile-dash", "effort-empty"],
)
def test_seat_value(tmp_path: Path, field: str, value: str) -> None:
    def seat(manifest: dict[str, object], _: Path) -> None:
        obj(manifest["seat"])[field] = value

    assert_lint_red(lint(mutated(tmp_path, seat)), "SEAT_VALUE")


def test_a_seat_value_that_is_not_a_string_is_wrong_type(tmp_path: Path) -> None:
    def seat(manifest: dict[str, object], _: Path) -> None:
        obj(manifest["seat"])["effort"] = ["high"]

    assert_lint_red(lint(mutated(tmp_path, seat)), "WRONG_TYPE")


def test_owner_quote_blank(tmp_path: Path) -> None:
    def blank(manifest: dict[str, object], _: Path) -> None:
        entry(manifest, "owner_words", 0)["quote"] = " \t"

    assert_lint_red(lint(mutated(tmp_path, blank)), "OWNER_QUOTE_EMPTY")


def test_owner_quote_missing(tmp_path: Path) -> None:
    def none(manifest: dict[str, object], _: Path) -> None:
        manifest["owner_words"] = []

    assert_lint_red(lint(mutated(tmp_path, none)), "OWNER_QUOTE_EMPTY")


def _leaf(tmp_path: Path, digest: str) -> Path:
    leaf = tmp_path / "leaf.md"
    leaf.write_bytes(
        (
            "# 83\n\n| 欄位 | 內容 |\n| --- | --- |\n"
            f"| 狀態 | `PLANNED`; dispatch=sha256:{digest} (`bundle/manifest.json`) |\n"
        ).encode("utf-8")
    )
    return leaf


def test_state_digest_equal_passes(tmp_path: Path) -> None:
    bundle, _ = valid_bundle(tmp_path)
    digest = sha256_bytes((bundle / "manifest.json").read_bytes())
    result = lint(bundle, "--ticket", str(_leaf(tmp_path, digest)))
    assert result.code == 0, result.stdout
    assert result.lines == ["LINT PASS"]


@pytest.mark.parametrize("which", ["other", "upper", "short"])
def test_state_digest(tmp_path: Path, which: str) -> None:
    bundle, _ = valid_bundle(tmp_path)
    digest = sha256_bytes((bundle / "manifest.json").read_bytes())
    found = {"other": "f" * 64, "upper": digest.upper(), "short": digest[:63]}[which]
    assert_lint_red(lint(bundle, "--ticket", str(_leaf(tmp_path, found))), "STATE_DIGEST")


def test_without_ticket_the_state_row_is_not_read(tmp_path: Path) -> None:
    bundle, _ = valid_bundle(tmp_path)
    _leaf(tmp_path, "f" * 64)
    assert lint(bundle).code == 0


def test_usage_errors_exit_3(tmp_path: Path) -> None:
    bundle, _ = valid_bundle(tmp_path)
    empty = tmp_path / "empty"
    empty.mkdir()
    leaf = str(_leaf(tmp_path, "f" * 64))
    not_utf8 = tmp_path / "latin.md"
    not_utf8.write_bytes(b"| \xe9tat | x |\n")
    for args in (
        [],
        [str(bundle), str(bundle)],
        [str(empty)],
        [str(bundle), "--ticket"],
        [str(bundle), "--fast"],
        [str(bundle), "--ticket", leaf, "--ticket", leaf],
        [str(bundle), "--ticket", str(not_utf8)],
    ):
        result = run_script(LINT, *args)
        assert result.code == 3, (args, result.stdout, result.stderr)


# ----------------------------------------------------------------------------- schema 2


def valid_schema_two(tmp_path: Path) -> tuple[Path, dict[str, object]]:
    bundle = tmp_path / "bundle"
    bundle.mkdir()
    cells = [
        cell("P1", "tests", ["{python}", "-m", "pytest", "tests/test_feature.py", "-q"]),
        cell("T1", "tests", ["{python}", "-m", "mypy", "--cache-dir", "{tmp}/mypy", "tests/test_feature.py"]),
    ]
    manifest = build_bundle(
        bundle,
        base=BASE,
        cells=cells,
        schema=2,
        pass_at_base=["tests/test_feature.py::test_feature_exists"],
        mutations=[mutation("M1", "test_feature_exists", "The patch deletes feature.txt.")],
    )
    return bundle, manifest


def mutated_schema_two(tmp_path: Path, change: Mutation) -> Path:
    bundle, manifest = valid_schema_two(tmp_path)
    change(manifest, bundle)
    write_manifest(bundle, manifest)
    return bundle


def test_a_valid_schema_two_bundle_passes(tmp_path: Path) -> None:
    bundle, _ = valid_schema_two(tmp_path)
    result = lint(bundle)
    assert result.code == 0, result.stdout + result.stderr
    assert result.lines == ["LINT PASS"]


def test_a_schema_two_bundle_with_no_case_passing_at_the_base_and_no_mutation_passes(tmp_path: Path) -> None:
    bundle = tmp_path / "bundle"
    bundle.mkdir()
    build_bundle(bundle, base=BASE, cells=[cell("P1", "tests", ["{python}", "-m", "pytest", "-q"])], schema=2)
    result = lint(bundle)
    assert result.code == 0, result.stdout + result.stderr
    assert result.lines == ["LINT PASS"]


def _mutation_id_lower(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "mutations", 0)["id"] = "m1"


def _mutation_id_of_a_cell(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "mutations", 0)["id"] = "P1"


def _mutation_id_step_name(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "mutations", 0)["id"] = "RED"


def _mutation_capture_of_a_cell(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "cells", 1)["capture"] = "m1.txt"


def _mutation_test_file_unknown(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "mutations", 0)["test_file"] = "tests/test_other.py"


def _mutation_test_blank(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "mutations", 0)["test"] = " "


def _mutation_test_padded(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "mutations", 0)["test"] = "test_feature_exists "


def _mutation_change_blank(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "mutations", 0)["change"] = ""


def _mutation_key_missing(manifest: dict[str, object], _: Path) -> None:
    del entry(manifest, "mutations", 0)["change"]


def _mutation_patch_key(manifest: dict[str, object], _: Path) -> None:
    entry(manifest, "mutations", 0)["patch"] = "data/m1.patch"


def _mutations_not_a_list(manifest: dict[str, object], _: Path) -> None:
    manifest["mutations"] = {}


def _mutations_missing(manifest: dict[str, object], _: Path) -> None:
    del manifest["mutations"]


def _pass_at_base_missing(manifest: dict[str, object], _: Path) -> None:
    del manifest["pass_at_base"]


def _pass_at_base_other_file(manifest: dict[str, object], _: Path) -> None:
    manifest["pass_at_base"] = ["tests/test_other.py::test_feature_exists"]


def _pass_at_base_no_name(manifest: dict[str, object], _: Path) -> None:
    manifest["pass_at_base"] = ["tests/test_feature.py::"]


def _pass_at_base_twice(manifest: dict[str, object], _: Path) -> None:
    case = "tests/test_feature.py::test_feature_exists"
    manifest["pass_at_base"] = [case, case]


def _pass_at_base_number(manifest: dict[str, object], _: Path) -> None:
    manifest["pass_at_base"] = [3]


@pytest.mark.parametrize(
    ("code", "change"),
    [
        ("BAD_VALUE", _mutation_id_lower),
        ("DUPLICATE_ID", _mutation_id_of_a_cell),
        ("DUPLICATE_ID", _mutation_id_step_name),
        ("DUPLICATE_CAPTURE", _mutation_capture_of_a_cell),
        ("BAD_VALUE", _mutation_test_file_unknown),
        ("BAD_VALUE", _mutation_test_blank),
        ("BAD_VALUE", _mutation_test_padded),
        ("BAD_VALUE", _mutation_change_blank),
        ("MISSING_KEY", _mutation_key_missing),
        ("UNKNOWN_KEY", _mutation_patch_key),
        ("WRONG_TYPE", _mutations_not_a_list),
        ("MISSING_KEY", _mutations_missing),
        ("MISSING_KEY", _pass_at_base_missing),
        ("BAD_VALUE", _pass_at_base_other_file),
        ("BAD_VALUE", _pass_at_base_no_name),
        ("BAD_VALUE", _pass_at_base_twice),
        ("WRONG_TYPE", _pass_at_base_number),
    ],
    ids=[
        "mutation-id-lower-case",
        "mutation-id-of-a-cell",
        "mutation-id-step-name",
        "mutation-capture-of-a-cell",
        "mutation-test-file-not-an-acceptance-test",
        "mutation-test-blank",
        "mutation-test-padded",
        "mutation-change-blank",
        "mutation-key-missing",
        "mutation-patch-key",
        "mutations-not-a-list",
        "mutations-missing",
        "pass-at-base-missing",
        "pass-at-base-other-file",
        "pass-at-base-no-name",
        "pass-at-base-twice",
        "pass-at-base-number",
    ],
)
def test_schema_two_refusals(tmp_path: Path, code: str, change: Mutation) -> None:
    assert_lint_red(lint(mutated_schema_two(tmp_path, change)), code)


def test_the_tmp_placeholder_is_refused_in_schema_one(tmp_path: Path) -> None:
    def tmp(manifest: dict[str, object], _: Path) -> None:
        entry(manifest, "cells", 0)["argv"] = ["{python}", "-m", "mypy", "--cache-dir", "{tmp}/mypy"]

    assert_lint_red(lint(mutated(tmp_path, tmp)), "BAD_VALUE")


# ----------------------------------------------------------------------------- revision07
# A pin of behaviour that the candidate of revision06 has and no case held (code review S83R6-04, CM13B).


@pytest.mark.parametrize("key", ["pass_at_base", "mutations"])
def test_a_key_of_schema_two_is_refused_in_schema_one(tmp_path: Path, key: str) -> None:
    def add(manifest: dict[str, object], _: Path) -> None:
        manifest[key] = []

    assert_lint_red(lint(mutated(tmp_path, add)), "UNKNOWN_KEY")
