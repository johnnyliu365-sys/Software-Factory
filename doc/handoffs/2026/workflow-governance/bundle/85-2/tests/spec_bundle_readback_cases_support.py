"""Ticket 85 revision05 acceptance helper: the read-back of a bundle that answers the project's list of cases.

The contract is section 3 of the reference spec-bundle-readback.md, installed whole from the bundle to
doc/handoffs/2026/workflow-governance/release-edits/85/. Until the next release the script waits there as a whole
copy, and the lint that reads the list waits in release-edits/83/ (ticket 83). The script runs the lint that sits
beside it, so each test lays out a folder of its own with the bytes of these two files side by side, as the release
sets them in the scripts folder. Both are called only as command lines; nothing of them is imported.
A test project is a git repository whose base commit holds the ticket leaf, the requirement file and, when the
test gives one, the list modules/tickets/CASES.md; the bundle lies inside its work tree, where the lint reads the
list at the base.
"""

from __future__ import annotations

import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Final

from spec_bundle_readback_support import (
    BRANCH,
    FEATURE_TEST,
    LEAF,
    PLANNED,
    ROW_ANSWER,
    SOURCE,
    TEST_FILE,
    Result,
    commit_all,
    english_not_built,
    english_sentences,
    git,
    leaf_text,
    manifest_for,
    requirement_text,
    run,
    sha256_bytes,
    write_manifest,
)

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
RELEASE_EDITS: Final[Path] = REPO_ROOT / "doc" / "handoffs" / "2026" / "workflow-governance" / "release-edits"
# The one place that names where the new script and its reference wait until the next release.
NEW_SCRIPT: Final[Path] = RELEASE_EDITS / "85" / "spec_bundle_readback.py"
NEW_REFERENCE: Final[Path] = RELEASE_EDITS / "85" / "spec-bundle-readback.md"
README_OLD: Final[Path] = RELEASE_EDITS / "85" / "scripts-readme-readback.old"
README_NEW: Final[Path] = RELEASE_EDITS / "85" / "scripts-readme-readback.new"
# The one place that names where ticket 83's lint of the list and its reference wait until the same release.
NEW_LINT: Final[Path] = RELEASE_EDITS / "83" / "spec_bundle_lint.py"
LIST_REFERENCE: Final[Path] = RELEASE_EDITS / "83" / "spec-bundle.md"
PUBLISHED: Final[Path] = REPO_ROOT / "skills" / "johnny-project-takeover" / "scripts"
PUBLISHED_SCRIPT: Final[Path] = PUBLISHED / "spec_bundle_readback.py"
PUBLISHED_README: Final[Path] = PUBLISHED / "README.md"
COMMITTED_BUNDLES: Final[Path] = REPO_ROOT / "doc" / "handoffs"

LIST_PATH: Final[str] = "modules/tickets/CASES.md"
BUNDLE_PLACE: Final[str] = "doc/bundle/85-9"
KEPT_CASE: Final[str] = "tests/test_feature.py::test_kept"
# A lint that passes every bundle: it shows what the script checks itself, beside a lint that checks nothing.
STAND_IN_LINT: Final[bytes] = b'print("LINT PASS")\nraise SystemExit(0)\n'

Row = tuple[str, str, str, str]


def scripts_beside(folder: Path, lint: bytes | None = None) -> Path:
    """A folder with the new script and, beside it, the lint of the list (or `lint`); the script's path."""
    assert NEW_SCRIPT.is_file(), "the script does not exist"
    if lint is None:
        assert NEW_LINT.is_file(), f"the lint of the list does not exist: {NEW_LINT}"
        lint = NEW_LINT.read_bytes()
    folder.mkdir(parents=True)
    script = folder / "spec_bundle_readback.py"
    script.write_bytes(NEW_SCRIPT.read_bytes())
    (folder / "spec_bundle_lint.py").write_bytes(lint)
    return script


def new_readback(script: Path, *args: str, env: dict[str, str] | None = None) -> Result:
    """The script as a command line, isolated and in UTF-8 mode, as the runner starts a script."""
    return run([sys.executable, "-I", "-X", "utf8", str(script), *args], env)


def published_readback(*args: str) -> Result:
    """The published script beside the published lint."""
    return run([sys.executable, "-I", "-X", "utf8", str(PUBLISHED_SCRIPT), *args])


def list_bytes(*rows: Row) -> bytes:
    """A list in the form of spec-bundle.md section 7.1: a title, the header, the rule and one line per row."""
    lines = ["# 要測的情況\n\n", "| id | state | case | closed because |\n", "| --- | --- | --- | --- |\n"]
    for row in rows:
        lines.append("| " + " | ".join(row) + " |\n")
    return "".join(lines).encode("utf-8")


def open_row(number: int, case: str) -> Row:
    return (f"C{number}", "open", case, "")


def closed_row(number: int, case: str, reason: str) -> Row:
    return (f"C{number}", "closed", case, reason)


def covered(row: str, *cases: str) -> dict[str, object]:
    return {"row": row, "covered_by": list(cases)}


def not_applying(row: str, reason: str) -> dict[str, object]:
    return {"row": row, "does_not_apply": reason}


def cases_key(listed: bytes, *answers: dict[str, object]) -> dict[str, object]:
    return {"list_sha256": sha256_bytes(listed), "answers": list(answers)}


@dataclass(frozen=True)
class CasesProject:
    tmp: Path
    repo: Path
    bundle: Path
    base: str
    script: Path

    @property
    def record_path(self) -> Path:
        return self.bundle.parent / (self.bundle.name + ".confirmation.json")

    def digest(self) -> str:
        return sha256_bytes((self.bundle / "manifest.json").read_bytes())

    def show_args(self, out: Path) -> list[str]:
        return ["show", "--bundle", str(self.bundle), "--repo", str(self.repo), "--out", str(out)]


def make_cases_project(
    tmp_path: Path,
    listed: bytes | None,
    cases: dict[str, object] | None,
    *,
    language: str = "zh-Hant",
    state_cell: str = PLANNED,
    pass_at_base: tuple[str, ...] = (KEPT_CASE,),
    lint: bytes | None = None,
) -> CasesProject:
    """A repository at its base commit, a schema 3 bundle in its work tree, and a folder of the two scripts.

    `listed` is the list at the base (None: the base holds no list); `cases` is the manifest's key (None: absent).
    """
    script = scripts_beside(tmp_path / "scripts", lint)
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-q")
    git(repo, "checkout", "-q", "-b", BRANCH)
    (repo / LEAF).parent.mkdir(parents=True)
    (repo / LEAF).write_bytes(leaf_text(state_cell).encode("utf-8"))
    (repo / SOURCE).parent.mkdir(parents=True)
    (repo / SOURCE).write_bytes(requirement_text().encode("utf-8"))
    if listed is not None:
        (repo / LIST_PATH).parent.mkdir(parents=True)
        (repo / LIST_PATH).write_bytes(listed)
    base = commit_all(repo, "base")
    bundle = repo / BUNDLE_PLACE
    (bundle / "tests").mkdir(parents=True)
    (bundle / TEST_FILE).write_bytes(FEATURE_TEST)
    english = language == "en"
    manifest = manifest_for(
        base,
        sentences=english_sentences() if english else None,
        not_built=english_not_built() if english else None,
        language=language,
    )
    manifest["pass_at_base"] = list(pass_at_base)
    if cases is not None:
        manifest["cases"] = cases
    write_manifest(bundle, manifest)
    return CasesProject(tmp_path, repo, bundle, base, script)


def shown(project: CasesProject, out: Path, env: dict[str, str] | None = None) -> bytes:
    """Make the read-back of the project's bundle; it must be written."""
    result = new_readback(project.script, *project.show_args(out), env=env)
    assert result.code == 0, result.explain()
    assert result.lines == [f"READBACK WRITTEN sha256={sha256_bytes(out.read_bytes())}"], result.stdout
    return out.read_bytes()


def refused(project: CasesProject, out: Path) -> list[str]:
    """The lines of a `show` that is refused; nothing may be written."""
    result = new_readback(project.script, *project.show_args(out))
    assert result.code == 1, result.explain()
    assert not out.exists()
    assert result.lines[-1] == f"READBACK REFUSED ({len(result.lines) - 1})", result.stdout
    return result.lines[:-1]


def block_of(read_back: bytes, heading: str, next_heading: str) -> str:
    """The text of the read-back from the line `## <heading>` up to the line `## <next_heading>`, both excluded."""
    text = read_back.decode("utf-8")
    start = text.index(f"\n## {heading}\n") + len(f"\n## {heading}\n")
    end = text.index(f"\n## {next_heading}\n")
    return text[start:end]


def record_args(project: CasesProject, read_back: Path, answer: Path) -> list[str]:
    """`record` for the project's bundle, with the answer of the requirement file's second row."""
    return [
        "record",
        "--bundle",
        str(project.bundle),
        "--repo",
        str(project.repo),
        "--read-back",
        str(read_back),
        "--answer",
        str(answer),
        "--date",
        "2026-12-16",
        "--source",
        SOURCE,
        "--row",
        ROW_ANSWER,
    ]
