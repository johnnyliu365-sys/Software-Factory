"""Ticket 83 revision13 acceptance helper: the walked acceptance path (reference section 8).

The contract is section 8 of the reference, installed whole from the bundle to
doc/handoffs/2026/workflow-governance/release-edits/83/spec-bundle.md. Until the next release the new lint and
the new runner wait beside it, outside the plugin's payload; the tests reach them through NEW_LINT and NEW_RUNNER.
Both run as command lines on bundles, records and git repositories that the tests write; nothing of them is
imported. The bundles are built with the helpers of ticket 83's other acceptance tests.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Final

from spec_bundle_cases_support import NEW_LINT, RELEASE_EDITS, make_bundle, rewrite
from spec_bundle_support import (
    Project,
    Result,
    capture_lines,
    commit_all,
    git,
    make_project,
    read_manifest,
    run_script,
    sha256_bytes,
    steps,
    to_schema_three,
)

NEW_RUNNER: Final[Path] = RELEASE_EDITS / "spec_bundle_runner.py"
LINT_BASE: Final[str] = "1" * 40
NEW_CASE: Final[str] = "tests/test_feature.py::test_feature_exists"
SENTENCE: Final[str] = "做好之後，專案裡會有 feature.txt 這個檔案。"

READ_FEATURE: Final[str] = "print(open('feature.txt', encoding='utf-8').read().strip())"
PICTURE: Final[bytes] = b"\x89PNG\r\n\x1a\nthe screen after the walk\n"
PICTURE_NAME: Final[str] = sha256_bytes(PICTURE) + ".png"
SAW: Final[str] = "畫面上出現了新的那一筆，名稱是 ready。"
OWNER_ANSWER: Final[dict[str, str]] = {
    "date": "2026-12-24",
    "source": "doc/requirement.md",
    "row": "Owner walk 2026-12-24 (W2)",
    "quote": "我在手機上走過了，看到了，大約五秒",
}
OWNER_BECAUSE: Final[str] = "這一步要在實體手機上走，審查席位的工具碰不到。"
REVIEW_SEAT: Final[str] = "review-1"


def new_lint(bundle: Path, *extra: str) -> Result:
    assert NEW_LINT.is_file(), f"the new lint does not exist: {NEW_LINT}"
    return run_script(NEW_LINT, str(bundle), *extra)


def new_runner(*args: str) -> Result:
    """The new runner as a command line; every case fails at the base, where it does not exist yet."""
    assert NEW_RUNNER.is_file(), f"the new runner does not exist: {NEW_RUNNER}"
    return run_script(NEW_RUNNER, *args)


def command_step(
    number: int,
    code: str = READ_FEATURE,
    lines: tuple[str, ...] = ("ready",),
    *,
    exit_code: int = 0,
    seconds: int = 60,
) -> dict[str, object]:
    return {
        "id": f"W{number}",
        "kind": "command",
        "where": "在專案最上層的命令列。",
        "do": "執行功能的指令。",
        "see": "命令列印出 ready。",
        "seconds": seconds,
        "argv": ["{python}", "-c", code],
        "exit": exit_code,
        "lines": list(lines),
    }


def screen_step(number: int, walker: str = "review", *, seconds: int = 30) -> dict[str, object]:
    step: dict[str, object] = {
        "id": f"W{number}",
        "kind": "screen",
        "where": "清單頁。",
        "do": "按下新增，輸入 ready 後儲存。",
        "see": "清單最上面出現 ready 這一筆。",
        "seconds": seconds,
        "walker": walker,
    }
    if walker == "owner":
        step["owner_because"] = OWNER_BECAUSE
    return step


def lint_bundle(directory: Path, walk: object | None, *, schema: int = 3) -> Path:
    """A bundle outside any git work tree that passes the published lint, with the key walk set unless None."""
    make_bundle(directory, LINT_BASE, schema=schema)
    if walk is not None:
        rewrite(directory, walk=walk)
    return directory


@dataclass(frozen=True)
class Walked:
    """A project whose candidate holds feature.txt, a bundle of schema 3 with the key walk, a record and evidence."""

    project: Project
    candidate: str
    record: Path
    evidence: Path

    def walk(self, candidate: str | None = None) -> Result:
        return new_runner(
            "walk",
            *self.project.common(),
            *self.project.clones(),
            "--candidate",
            self.candidate if candidate is None else candidate,
            "--record",
            str(self.record),
            "--evidence",
            str(self.evidence),
        )

    def manifest_sha256(self) -> str:
        return sha256_bytes((self.project.bundle / "manifest.json").read_bytes())

    def record_with(self, *entries: dict[str, object], manifest: str | None = None, candidate: str | None = None) -> None:
        document = {
            "schema_version": 1,
            "manifest_sha256": self.manifest_sha256() if manifest is None else manifest,
            "candidate": self.candidate if candidate is None else candidate,
            "steps": list(entries),
        }
        self.record.parent.mkdir(parents=True, exist_ok=True)
        self.record.write_bytes((json.dumps(document, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))

    def picture(self, data: bytes = PICTURE, name: str = PICTURE_NAME) -> str:
        self.evidence.mkdir(parents=True, exist_ok=True)
        (self.evidence / name).write_bytes(data)
        return name

    def record_step(self, step: int, *extra: str, seen: str = "yes", seconds: str = "3.5") -> Result:
        """walk-record for the step W<step>; `extra` names the walker and the picture."""
        return new_runner(
            "walk-record",
            "--bundle",
            str(self.project.bundle),
            "--out",
            str(self.project.out),
            "--record",
            str(self.record),
            "--candidate",
            self.candidate,
            "--evidence",
            str(self.evidence),
            "--step",
            f"W{step}",
            "--seen",
            seen,
            "--seconds",
            seconds,
            *extra,
        )


def walked(tmp_path: Path, walk_steps: list[dict[str, object]]) -> Walked:
    """The candidate adds feature.txt holding ready; the work tree is left at the base, which has no feature.txt."""
    project = make_project(tmp_path, schema=2)
    to_schema_three(project, {NEW_CASE: SENTENCE})
    rewrite(project.bundle, walk={"steps": walk_steps})
    (project.repo / "feature.txt").write_bytes(b"ready\n")
    candidate = commit_all(project.repo, "candidate")
    git(project.repo, "checkout", "-q", project.base)
    return Walked(project, candidate, tmp_path / "records" / "walk.json", tmp_path / "evidence")


def review_entry(
    step: int, *, seen: bool = True, seconds: float = 3.5, picture: str = PICTURE_NAME, seat: str = REVIEW_SEAT
) -> dict[str, object]:
    return {
        "step": f"W{step}",
        "walker": "review",
        "seat": seat,
        "saw": SAW,
        "seen": seen,
        "seconds": seconds,
        "picture": picture,
    }


def owner_entry(step: int, *, seen: bool = True, seconds: float = 5, picture: str | None = None) -> dict[str, object]:
    return {
        "step": f"W{step}",
        "walker": "owner",
        "owner_answer": dict(OWNER_ANSWER),
        "seen": seen,
        "seconds": seconds,
        "picture": picture,
    }


def review_options(picture: Path | None) -> list[str]:
    options = ["--seat", REVIEW_SEAT, "--saw", SAW]
    return options if picture is None else [*options, "--picture", str(picture)]


def owner_options() -> list[str]:
    return [
        "--date",
        OWNER_ANSWER["date"],
        "--source",
        OWNER_ANSWER["source"],
        "--row",
        OWNER_ANSWER["row"],
        "--quote",
        OWNER_ANSWER["quote"],
    ]


def walk_lines(result: Result) -> list[str]:
    """The lines of WALK.txt, the capture of the step WALK, without its exit line."""
    found = [step for step in steps(result) if step.id == "WALK"]
    assert len(found) == 1, result.stdout + result.stderr
    lines = capture_lines(Path(found[0].capture))
    assert lines[-1] == f"exit={found[0].exit}", lines
    return lines[:-1]


def assert_walk_pass(result: Result, count: int) -> list[str]:
    assert result.code == 0, result.stdout + result.stderr
    lines = walk_lines(result)
    assert lines[-1] == f"WALK PASS {count}", lines
    assert all(line.startswith("WALK_OK ") for line in lines[:-1]), lines
    return lines


def assert_walk_refused(result: Result, *starts: str) -> list[str]:
    """WALK.txt holds a line starting with each of `starts`, in this order, as its defect lines, and exit 1."""
    assert result.code == 1, result.stdout + result.stderr
    lines = walk_lines(result)
    defects = [line for line in lines[:-1] if not line.startswith("WALK_OK ")]
    assert lines[-1] == f"WALK FAIL ({len(defects)})", lines
    assert len(defects) == len(starts), lines
    for line, start in zip(defects, starts):
        assert line.startswith(start), lines
        assert "; to fix: " in line, line
    return defects


def recorded(record: Path) -> dict[str, object]:
    loaded: object = json.loads(record.read_bytes().decode("utf-8"))
    assert isinstance(loaded, dict)
    return loaded


def manifest_walk(bundle: Path) -> object:
    return read_manifest(bundle)["walk"]
