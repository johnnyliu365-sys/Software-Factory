"""Ticket 92, items B, C and D: the check program judges the start of a subagent, and in a project that uses spec
bundles refuses an implementation seat whose instruction names no bundle with a confirmation record (reference
sections 2 to 6).

Each case runs the program as a process with a standard input of the measured shape, in projects the test makes.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

from subagent_start_guard_support import (
    BUNDLE,
    FIX_CONFIRMATION,
    FIX_FAULT,
    FIX_MANIFEST,
    FIX_NO_BUNDLE,
    KINDS,
    LAST,
    MANIFEST,
    MANIFEST_BYTES,
    NO_BUNDLE,
    PARAGRAPH,
    PREFIX,
    RUNNER,
    SCRIPTS,
    Sandbox,
    allowed,
    bundle_project,
    finding,
    git,
    hook_input,
    judge,
    judge_input,
    make_repository,
    record,
    refused,
    run,
    seat_instruction,
    sha256,
    stub,
    write_bundle,
)

DIGEST = sha256(MANIFEST_BYTES)


def test_a_folder_or_a_project_that_does_not_use_bundles_is_not_judged(tmp_path: Path) -> None:
    sandbox = Sandbox(tmp_path / "sandbox")
    plain = tmp_path / "plain-folder"
    plain.mkdir()
    allowed(judge(sandbox, PARAGRAPH, plain))
    project = make_repository(sandbox, tmp_path / "no-bundles")
    (project / "doc" / "handoffs").mkdir(parents=True)
    for prompt in (PARAGRAPH, seat_instruction(MANIFEST, DIGEST), ""):
        allowed(judge(sandbox, prompt, project))
    allowed(judge(sandbox, PARAGRAPH, project, subagent=True))


def test_a_paragraph_of_its_own_is_refused_with_the_code_and_what_to_do(tmp_path: Path) -> None:
    sandbox = Sandbox(tmp_path / "sandbox")
    project, _ = bundle_project(sandbox, tmp_path / "project")
    result = judge(sandbox, PARAGRAPH, project)
    assert refused(result) == [PREFIX + NO_BUNDLE, FIX_NO_BUNDLE, LAST], result.text()


def test_a_start_that_is_not_the_seat_instruction_is_refused_whatever_its_wording(tmp_path: Path) -> None:
    sandbox = Sandbox(tmp_path / "sandbox")
    project, _ = bundle_project(sandbox, tmp_path / "project")
    instruction = seat_instruction(MANIFEST, DIGEST)
    for prompt in (
        "",
        "Review ticket 7 and also fix what you find.",
        "Please " + instruction,
        "\n" + instruction,
        " " + instruction,
        instruction.replace("make the acceptance tests", "make the tests", 1),
        'seat_kind: "implementation"\n' + PARAGRAPH,
        "seat_kind: review\n" + PARAGRAPH,
        'seat_kind: "Review"\n' + PARAGRAPH,
        'seat_kind: "review" \n' + PARAGRAPH,
        PARAGRAPH + '\nseat_kind: "review"',
    ):
        assert finding(judge(sandbox, prompt, project)) == NO_BUNDLE, repr(prompt)


def test_the_seat_instruction_with_a_confirmed_bundle_runs(tmp_path: Path) -> None:
    sandbox = Sandbox(tmp_path / "sandbox")
    project, manifest = bundle_project(sandbox, tmp_path / "project")
    allowed(judge(sandbox, seat_instruction(MANIFEST, DIGEST), project))
    allowed(judge(sandbox, seat_instruction(manifest.as_posix(), DIGEST), project))
    allowed(judge(sandbox, seat_instruction(str(manifest), DIGEST), project, tool="Task"))
    allowed(judge(sandbox, seat_instruction(MANIFEST, DIGEST), project, background=True))
    crlf = seat_instruction(MANIFEST, DIGEST).replace("\n", "\r\n")
    allowed(judge(sandbox, crlf, project))
    sub = project / "src" / "deep"
    sub.mkdir(parents=True)
    allowed(judge(sandbox, seat_instruction(MANIFEST, DIGEST), sub))


def test_a_bundle_without_a_confirmation_record_is_refused(tmp_path: Path) -> None:
    sandbox = Sandbox(tmp_path / "sandbox")
    project, manifest = bundle_project(sandbox, tmp_path / "project", confirmed=False)
    result = judge(sandbox, seat_instruction(MANIFEST, DIGEST), project)
    lines = refused(result)
    expected = manifest.parent.parent / (manifest.parent.name + ".confirmation.json")
    assert lines[0].startswith(PREFIX + "CONFIRMATION MISSING "), result.text()
    assert os.path.normcase(lines[0][len(PREFIX + "CONFIRMATION MISSING "):]) == os.path.normcase(os.path.abspath(expected)), result.text()
    assert lines[1] == FIX_CONFIRMATION, result.text()


def test_a_record_that_names_another_digest_or_breaks_the_form_is_refused(tmp_path: Path) -> None:
    sandbox = Sandbox(tmp_path / "sandbox")
    project, manifest = bundle_project(sandbox, tmp_path / "project")
    other = "0" * 64
    path = record(manifest, other)
    result = judge(sandbox, seat_instruction(MANIFEST, DIGEST), project)
    assert refused(result)[:2] == [f"{PREFIX}CONFIRMATION MISMATCH {other} manifest={DIGEST}", FIX_CONFIRMATION], result.text()
    for broken in (b"", b"\xef\xbb\xbf{}", b"[]", b'{"schema_version": 1}', json.dumps({"schema_version": 2, "manifest_sha256": DIGEST, "owner_answer": {}}).encode("utf-8")):
        path.write_bytes(broken)
        lines = refused(judge(sandbox, seat_instruction(MANIFEST, DIGEST), project))
        assert lines[0].startswith(PREFIX + "CONFIRMATION INVALID "), (broken, lines)
        assert lines[1] == FIX_CONFIRMATION, lines


def test_a_manifest_changed_after_the_confirmation_is_refused(tmp_path: Path) -> None:
    sandbox = Sandbox(tmp_path / "sandbox")
    project, manifest = bundle_project(sandbox, tmp_path / "project")
    changed = MANIFEST_BYTES.replace(b"the test", b"a later edit")
    manifest.write_bytes(changed)
    new = sha256(changed)
    stale = judge(sandbox, seat_instruction(MANIFEST, DIGEST), project)
    assert refused(stale)[:2] == [f"{PREFIX}MANIFEST_DIGEST {DIGEST} manifest={new}", FIX_MANIFEST], stale.text()
    renamed = judge(sandbox, seat_instruction(MANIFEST, new), project)
    assert refused(renamed)[:2] == [f"{PREFIX}CONFIRMATION MISMATCH {DIGEST} manifest={new}", FIX_CONFIRMATION], renamed.text()


def test_an_instruction_that_names_no_manifest_or_two_is_refused(tmp_path: Path) -> None:
    sandbox = Sandbox(tmp_path / "sandbox")
    project, _ = bundle_project(sandbox, tmp_path / "project")
    second = write_bundle(project, "doc/handoffs/2026/demo/bundle/8-1", b'{"other": 1}\n')
    record(second)
    instruction = seat_instruction(MANIFEST, DIGEST)
    lines = instruction.split("\n")
    without_manifest = "\n".join(line for line in lines if not line.startswith("manifest:"))
    without_digest = "\n".join(line for line in lines if not line.startswith("manifest_sha256:"))
    two = instruction + f'manifest: "{BUNDLE[:-3]}8-1/manifest.json"\n'
    two_digests = instruction + f'manifest_sha256: "{DIGEST}"\n'
    cases = {
        without_manifest: "MANIFEST_NOT_NAMED no manifest line",
        two: "MANIFEST_NOT_NAMED 2 manifest lines",
        instruction.replace(f'manifest: "{MANIFEST}"', f"manifest: {MANIFEST}"): 'MANIFEST_NOT_NAMED the manifest line is not manifest: "<path>"',
        instruction.replace(f'manifest: "{MANIFEST}"', 'manifest: ""'): 'MANIFEST_NOT_NAMED the manifest line is not manifest: "<path>"',
        without_digest: "MANIFEST_NOT_NAMED no manifest_sha256 line",
        two_digests: "MANIFEST_NOT_NAMED 2 manifest_sha256 lines",
        instruction.replace(DIGEST, DIGEST.upper()): 'MANIFEST_NOT_NAMED the manifest_sha256 line is not manifest_sha256: "<sha256>"',
        instruction.replace(DIGEST, DIGEST[:-1]): 'MANIFEST_NOT_NAMED the manifest_sha256 line is not manifest_sha256: "<sha256>"',
    }
    for prompt, expected in cases.items():
        result = judge(sandbox, prompt, project)
        assert refused(result)[:2] == [PREFIX + expected, FIX_MANIFEST], (expected, result.text())


def test_a_manifest_outside_the_bundles_of_the_project_is_refused(tmp_path: Path) -> None:
    sandbox = Sandbox(tmp_path / "sandbox")
    project, _ = bundle_project(sandbox, tmp_path / "project")
    elsewhere, foreign = bundle_project(sandbox, tmp_path / "elsewhere")
    loose = project / "notes" / "manifest.json"
    loose.parent.mkdir()
    loose.write_bytes(MANIFEST_BYTES)
    shallow = project / "doc" / "handoffs" / "bundle" / "7-1" / "manifest.json"
    shallow.parent.mkdir(parents=True)
    shallow.write_bytes(MANIFEST_BYTES)
    for written in (
        foreign.as_posix(),
        "../elsewhere/" + MANIFEST,
        "notes/manifest.json",
        "doc/handoffs/bundle/7-1/manifest.json",
        BUNDLE + "/data.json",
        BUNDLE,
    ):
        result = judge(sandbox, seat_instruction(written, DIGEST), project)
        assert refused(result)[:2] == [f"{PREFIX}MANIFEST_OUTSIDE {written}", FIX_MANIFEST], (written, result.text())
    missing = "doc/handoffs/2026/demo/bundle/9-1/manifest.json"
    result = judge(sandbox, seat_instruction(missing, DIGEST), project)
    lines = refused(result)
    assert lines[0].startswith(PREFIX + "MANIFEST_MISSING "), result.text()
    assert os.path.normcase(lines[0][len(PREFIX + "MANIFEST_MISSING "):]) == os.path.normcase(os.path.realpath(project / missing)), result.text()
    assert lines[1] == FIX_MANIFEST, result.text()
    assert elsewhere.is_dir()


def test_a_bundle_of_an_older_schema_is_judged_by_the_same_rule(tmp_path: Path) -> None:
    sandbox = Sandbox(tmp_path / "sandbox")
    project, _ = bundle_project(sandbox, tmp_path / "project")
    older = b'{"schema_version": 1, "ticket": {"leaf": "modules/tickets/demo/5.md", "revision": 1}}\n'
    manifest = write_bundle(project, "doc/handoffs/2025/demo/bundle/5-1", older)
    path = "doc/handoffs/2025/demo/bundle/5-1/manifest.json"
    unconfirmed = judge(sandbox, seat_instruction(path, sha256(older)), project)
    assert finding(unconfirmed).startswith("CONFIRMATION MISSING "), unconfirmed.text()
    record(manifest)
    allowed(judge(sandbox, seat_instruction(path, sha256(older)), project))


def test_a_declared_seat_that_writes_no_product_code_runs(tmp_path: Path) -> None:
    sandbox = Sandbox(tmp_path / "sandbox")
    project, _ = bundle_project(sandbox, tmp_path / "project", confirmed=False)
    for kind in KINDS:
        allowed(judge(sandbox, f'seat_kind: "{kind}"\n' + PARAGRAPH, project))
        allowed(judge(sandbox, f'seat_kind: "{kind}"\r\nRead the ticket.', project, subagent_type="Explore"))
        allowed(judge(sandbox, f'seat_kind: "{kind}"', project, background=True))


def test_a_start_made_by_a_subagent_is_judged_by_the_same_rule(tmp_path: Path) -> None:
    sandbox = Sandbox(tmp_path / "sandbox")
    project, _ = bundle_project(sandbox, tmp_path / "project")
    result = judge(sandbox, PARAGRAPH, project, subagent=True)
    assert refused(result) == [PREFIX + NO_BUNDLE, FIX_NO_BUNDLE, LAST], result.text()
    allowed(judge(sandbox, 'seat_kind: "search"\nFind the tests.', project, subagent=True))
    allowed(judge(sandbox, seat_instruction(MANIFEST, DIGEST), project, subagent=True))


def test_a_linked_worktree_and_a_slot_are_judged_as_their_project(tmp_path: Path) -> None:
    sandbox = Sandbox(tmp_path / "sandbox")
    project = make_repository(sandbox, tmp_path / "project")
    (project / ".gitignore").write_bytes(b"/.worktrees/\n")
    git(sandbox, project, "add", ".gitignore")
    git(sandbox, project, "commit", "-q", "-m", "ignore the slots")
    slot = project / ".worktrees" / "slot-01"
    git(sandbox, project, "worktree", "add", "-q", "--detach", str(slot), "HEAD")
    outside = tmp_path / "outside-worktree"
    git(sandbox, project, "worktree", "add", "-q", "--detach", str(outside), "HEAD")
    manifest = write_bundle(project)
    record(manifest)
    git(sandbox, project, "add", "-A")
    git(sandbox, project, "commit", "-q", "-m", "the bundle of ticket 7")
    assert not (slot / MANIFEST).exists() and not (outside / MANIFEST).exists()
    for worktree in (slot, outside):
        assert finding(judge(sandbox, PARAGRAPH, worktree)) == NO_BUNDLE
        relative = judge(sandbox, seat_instruction(MANIFEST, DIGEST), worktree)
        assert finding(relative).startswith("MANIFEST_MISSING "), relative.text()
        allowed(judge(sandbox, seat_instruction(manifest.as_posix(), DIGEST), worktree))
        allowed(judge(sandbox, 'seat_kind: "review"\nReview ticket 7.', worktree))


def test_another_tool_is_not_judged(tmp_path: Path) -> None:
    sandbox = Sandbox(tmp_path / "sandbox")
    project, _ = bundle_project(sandbox, tmp_path / "project")
    for tool in ("Bash", "PowerShell", "Write", "agent"):
        allowed(judge_input(sandbox, json.dumps({"tool_name": tool, "tool_input": {"command": PARAGRAPH}}).encode("utf-8"), project))


def test_an_input_that_cannot_be_read_is_refused_as_a_fault(tmp_path: Path) -> None:
    sandbox = Sandbox(tmp_path / "sandbox")
    folder = tmp_path / "plain-folder"
    folder.mkdir()
    good = json.loads(hook_input(PARAGRAPH, folder).decode("utf-8"))
    assert isinstance(good, dict)
    no_prompt = dict(good, tool_input={"description": "x"})
    no_cwd = {key: value for key, value in good.items() if key != "cwd"}
    for stdin in (
        b"",
        b"not json",
        b"\xff\xfe",
        b"[]",
        json.dumps({"tool_input": {"prompt": PARAGRAPH}, "cwd": str(folder)}).encode("utf-8"),
        json.dumps(no_prompt).encode("utf-8"),
        json.dumps(no_cwd).encode("utf-8"),
        json.dumps(dict(good, tool_input=PARAGRAPH)).encode("utf-8"),
    ):
        result = judge_input(sandbox, stdin, folder)
        lines = refused(result)
        assert lines[0].startswith(PREFIX + "CHECK_FAULT INPUT_UNREADABLE"), (stdin, result.text())
        assert lines[1] == FIX_FAULT, result.text()


def test_a_runner_that_is_missing_refuses_as_a_fault(tmp_path: Path) -> None:
    sandbox = Sandbox(tmp_path / "sandbox")
    project, _ = bundle_project(sandbox, tmp_path / "project")
    (sandbox.plugin / SCRIPTS / RUNNER).unlink()
    result = judge(sandbox, seat_instruction(MANIFEST, DIGEST), project)
    lines = refused(result)
    assert lines[0].startswith(PREFIX + "CHECK_FAULT RUNNER_MISSING "), result.text()
    assert lines[1] == FIX_FAULT, result.text()
    (sandbox.plugin / SCRIPTS / RUNNER).write_bytes(b"raise SystemExit(0)\n")
    broken = judge(sandbox, seat_instruction(MANIFEST, DIGEST), project)
    assert finding(broken).startswith("CHECK_FAULT RUNNER_MISSING "), broken.text()


def test_the_program_runs_nothing_of_the_project(tmp_path: Path) -> None:
    sandbox = Sandbox(tmp_path / "sandbox")
    project, _ = bundle_project(sandbox, tmp_path / "project")
    trace = tmp_path / "trace.txt"
    planted = f"open({str(trace)!r}, 'a').write('ran\\n')\n"
    (project / RUNNER).write_bytes(planted.encode("utf-8"))
    (project / SCRIPTS).mkdir(parents=True)
    (project / SCRIPTS / RUNNER).write_bytes(planted.encode("utf-8"))
    (project / "sitecustomize.py").write_bytes(planted.encode("utf-8"))
    stub(sandbox.stubs, "git", f"echo ran >> '{trace.as_posix()}'\nexit 1")
    stub(sandbox.stubs, "git.exe", f"echo ran >> '{trace.as_posix()}'\nexit 1")
    allowed(judge(sandbox, seat_instruction(MANIFEST, DIGEST), project))
    assert finding(judge(sandbox, PARAGRAPH, project)) == NO_BUNDLE
    assert not trace.exists(), trace.read_text(encoding="utf-8")


def test_an_argument_is_a_usage_error_and_nothing_is_judged(tmp_path: Path) -> None:
    sandbox = Sandbox(tmp_path / "sandbox")
    folder = tmp_path / "plain-folder"
    folder.mkdir()
    result = run([sys.executable, "-I", "-X", "utf8", str(sandbox.guard), "--check"], folder, sandbox.env, hook_input(PARAGRAPH, folder))
    assert result.code == 3, result.text()
    assert result.stdout == "" and result.lines == ["usage: subagent_start_guard.py < hook-input.json"], result.text()
