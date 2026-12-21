"""Ticket 86: the release of what wave 4 built, read from outside.

The scripts of the bundle chain and the ownership gate are run only as command lines, from
the package of the commit that the marketplace pin names, extracted into a new directory as
a host installs it; nothing here imports them. The sample bundle and its project are the
files under tests/wave4_release_sample/, installed with this file.

When the environment variable WAVE4_RELEASE_INSTALLED names a directory, the package cases
run from that directory instead, the place where a host installed the plugin, once it holds
every file of the pinned commit byte for byte and no other file but the host's own markers.
The control plane sets it for the install before the pushes and the smoke install after them.

The cases on the README section and the index rows read the work tree, and judge what the
package holds by the payload declaration of plugin.json, from which the generator builds the
pinned commit byte for byte (cells G1 and V1); so they need no pinned commit to be readable.
"""

from __future__ import annotations

import hashlib
import io
import json
import os
import re
import subprocess
import sys
import tarfile
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import Final

import pytest

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
SAMPLE: Final[Path] = REPO_ROOT / "tests" / "wave4_release_sample"

RELEASE_VERSION: Final[str] = "0.6.0"
PUBLISHED_0_5_0: Final[str] = "e08e82d3373547a5448040638fb22b1810dc9cf3"
SKILL: Final[str] = "skills/johnny-project-takeover"
GATE: Final[str] = f"{SKILL}/scripts/ticket_ownership.py"
LINT: Final[str] = f"{SKILL}/scripts/spec_bundle_lint.py"
RUNNER: Final[str] = f"{SKILL}/scripts/spec_bundle_runner.py"
READBACK: Final[str] = f"{SKILL}/scripts/spec_bundle_readback.py"
MOVED: Final[tuple[str, ...]] = (
    f"{SKILL}/references/spec-bundle-readback.md",
    f"{SKILL}/references/spec-bundle-seat-instruction.md",
    f"{SKILL}/references/spec-bundle.md",
    f"{SKILL}/references/ticket-ownership.md",
    READBACK,
    LINT,
    RUNNER,
    GATE,
)
REFERENCES: Final[tuple[str, ...]] = MOVED[:4]
INSTALLED_VARIABLE: Final[str] = "WAVE4_RELEASE_INSTALLED"
# The first path segment of what a host writes into an installed copy while a session uses it.
HOST_MARKERS: Final[tuple[str, ...]] = (".in_use",)

README_SECTION: Final[str] = "## 9. 0.6.0 新增什麼、怎麼開始用"
README_NEXT: Final[str] = "## 10. 路線"
README_HOST_SECTIONS: Final[tuple[str, ...]] = ("## 3. 安裝：Claude Code", "## 4. 安裝：Codex")
# What the README section names that a program can find: the README's own sections, the
# sections of the ownership reference, the blocks, the hook and the CI step it asks for.
README_PHRASES: Final[tuple[str, ...]] = (
    "第 3 節",
    "第 4 節",
    "ticket-ownership.md 第 2、3 節",
    "第 6 節",
    "ticket-ownership.md 第 7 節",
    "johnny-ownership 與 johnny-ownership-lookup",
    "johnny-boundary",
    "pre-push",
    "git config core.hooksPath",
    "gate",
)
OWNERSHIP_SECTIONS: Final[tuple[str, ...]] = ("## 2. ", "## 3. ", "## 6. ", "## 7. ")
COPIED_SCRIPTS: Final[tuple[str, ...]] = (GATE, RUNNER)
PACKAGE_TEMPLATE: Final[str] = "template/modules/tickets/TEMPLATE.md"
NOT_SHIPPED: Final[tuple[str, ...]] = (".githooks/pre-push", ".github/workflows/ci.yml")

INDEX_HEADING: Final[str] = "## 流程索引"
INDEX_ROWS: Final[tuple[str, ...]] = (
    "| 規格包（spec bundle）、它的 lint 與 runner、讀回與確認紀錄、實作席位的指示 | [Tickets](Workflow.md#tickets) | "
    "[spec-bundle](skills/johnny-project-takeover/references/spec-bundle.md) + "
    "[spec-bundle-seat-instruction](skills/johnny-project-takeover/references/spec-bundle-seat-instruction.md) + "
    "[spec-bundle-readback](skills/johnny-project-takeover/references/spec-bundle-readback.md) |",
    "| 票的歸屬（ownership 區塊、lookup、map、重開已整合的票、推送前與 CI 的歸屬檢查） | [Tickets](Workflow.md#tickets) | "
    "[ticket-ownership](skills/johnny-project-takeover/references/ticket-ownership.md) |",
)
INDEX_ROW_BELOW: Final[str] = "| SPEC、ticket、DI、type preflight、dispatch |"

SAMPLE_BASE: Final[str] = "7a61983192501c6466847ba9d324864c6ee56ac8"
SAMPLE_BRANCH: Final[str] = "sample"
SAMPLE_LEAF: Final[str] = "modules/tickets/sample/1-sample.md"
SAMPLE_SOURCE: Final[str] = "doc/requirements/REQ-sample.md"
SAMPLE_ROW: Final[str] = "Owner answer 2026-12-20 (the read-back of bundle 1-1)"
SAMPLE_DATE: Final[str] = "2026-12-20"
SAMPLE_ANSWER: Final[str] = "好"
SAMPLE_QUOTE: Final[str] = "做一個打招呼的小程式"
SAMPLE_SENTENCE: Final[str] = "打招呼的小程式會叫出讀者的名字。"
SAMPLE_NOT_BUILT: Final[str] = "這次不做其他語言的招呼。"


@dataclass(frozen=True)
class Result:
    code: int
    stdout: str
    stderr: str

    def describe(self) -> str:
        return f"exit={self.code}\nstdout:\n{self.stdout}\nstderr:\n{self.stderr}"


def run(argv: list[str], cwd: Path, env: dict[str, str] | None = None) -> Result:
    completed = subprocess.run(argv, cwd=cwd, env=env, capture_output=True, check=False)
    return Result(
        completed.returncode,
        completed.stdout.decode("utf-8", "replace").replace("\r\n", "\n"),
        completed.stderr.decode("utf-8", "replace").replace("\r\n", "\n"),
    )


def git(cwd: Path, *args: str) -> str:
    result = run(["git", "-c", "core.autocrlf=false", *args], cwd)
    assert result.code == 0, f"git {' '.join(args)} failed\n{result.describe()}"
    return result.stdout


def script(package: Path, path: str, *args: str) -> list[str]:
    # -B: the gate imports the runner beside it, and an installed copy gets no __pycache__.
    return [sys.executable, "-I", "-B", "-X", "utf8", str(package / path), *args]


def read_json(path: Path) -> dict[str, object]:
    document: object = json.loads(path.read_text(encoding="utf-8"))
    assert isinstance(document, dict), f"{path} is not a JSON object"
    return {str(key): value for key, value in document.items()}


def first_plugin(marketplace: dict[str, object]) -> dict[str, object]:
    plugins = marketplace.get("plugins")
    assert isinstance(plugins, list) and plugins, "the marketplace lists no plugin"
    entry: object = plugins[0]
    assert isinstance(entry, dict), "the plugin entry is not an object"
    return {str(key): value for key, value in entry.items()}


def marketplace_pin() -> str:
    source = first_plugin(read_json(REPO_ROOT / ".claude-plugin" / "marketplace.json")).get("source")
    assert isinstance(source, dict), "the plugin entry has no source object"
    sha: object = source.get("sha")
    assert isinstance(sha, str) and len(sha) == 40, f"the marketplace pin is not a full commit id: {sha!r}"
    return sha


def pinned_files() -> dict[str, bytes]:
    """Every file of the pinned publication commit, by its path in the package."""
    pin = marketplace_pin()
    completed = subprocess.run(
        ["git", "-c", "core.autocrlf=false", "archive", "--format=tar", pin],
        cwd=REPO_ROOT,
        capture_output=True,
        check=False,
    )
    assert completed.returncode == 0, (
        f"the pinned publication commit {pin} cannot be read here: "
        + completed.stderr.decode("utf-8", "replace")
    )
    files: dict[str, bytes] = {}
    with tarfile.open(fileobj=io.BytesIO(completed.stdout), mode="r:") as archive:
        for member in archive.getmembers():
            if not member.isfile():
                continue
            relative = PurePosixPath(member.name)
            assert not relative.is_absolute() and ".." not in relative.parts, member.name
            content = archive.extractfile(member)
            assert content is not None, member.name
            files[relative.as_posix()] = content.read()
    return files


def files_under(root: Path) -> Iterator[tuple[str, Path]]:
    for path in sorted(root.rglob("*")):
        if path.is_file():
            yield path.relative_to(root).as_posix(), path


def installed_copy(package: Path, files: dict[str, bytes]) -> Path:
    """`package` when it holds exactly `files`, byte for byte, apart from the host's own markers."""
    found = {
        relative: path
        for relative, path in files_under(package)
        if PurePosixPath(relative).parts[0] not in HOST_MARKERS
    }
    missing = sorted(set(files) - set(found))
    extra = sorted(set(found) - set(files))
    changed = sorted(path for path in set(files) & set(found) if found[path].read_bytes() != files[path])
    assert (missing, extra, changed) == ([], [], []), (
        f"the installed copy {package} is not the pinned commit: missing {missing}, extra {extra}, changed {changed}"
    )
    return package


def installed_package(root: Path) -> Path:
    """The package of the pinned commit: the installed copy that the variable names, when it is
    that commit byte for byte, else the commit's tree written into a new directory."""
    named = os.environ.get(INSTALLED_VARIABLE, "")
    if named:
        assert Path(named).is_dir(), f"{INSTALLED_VARIABLE} names no directory: {named}"
        return installed_copy(Path(named), pinned_files())
    files = pinned_files()
    package = root / "installed"
    package.mkdir(parents=True)
    for relative, content in files.items():
        target = package.joinpath(*PurePosixPath(relative).parts)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)
    return package


def fixture(name: str) -> bytes:
    """A sample file as committed, whatever line ends the checkout gave it."""
    return (SAMPLE / name).read_bytes().replace(b"\r\n", b"\n")


def sample_project(root: Path) -> Path:
    """The sample project at the base that the sample manifest names."""
    config = root / "empty.gitconfig"
    config.write_bytes(b"")
    project = root / "project"
    leaf = project / SAMPLE_LEAF
    source = project / SAMPLE_SOURCE
    leaf.parent.mkdir(parents=True)
    source.parent.mkdir(parents=True)
    leaf.write_bytes(fixture("leaf.md"))
    source.write_bytes(fixture("requirement.md"))
    env = {
        **os.environ,
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_CONFIG_GLOBAL": str(config),
        "GIT_AUTHOR_NAME": "sample",
        "GIT_AUTHOR_EMAIL": "",
        "GIT_COMMITTER_NAME": "sample",
        "GIT_COMMITTER_EMAIL": "",
        "GIT_AUTHOR_DATE": "2026-12-20T00:00:00+0000",
        "GIT_COMMITTER_DATE": "2026-12-20T00:00:00+0000",
    }
    for args in (
        ["init", "-q", f"--initial-branch={SAMPLE_BRANCH}"],
        ["add", "-A"],
        ["commit", "-q", "-m", "the sample project"],
    ):
        result = run(["git", *args], project, env)
        assert result.code == 0, f"git {' '.join(args)} failed\n{result.describe()}"
    head = git(project, "rev-parse", "HEAD").strip()
    assert head == SAMPLE_BASE, f"the sample project is not at the sample base: {head}"
    return project


def sample_bundle(root: Path) -> Path:
    bundle = root / "bundles" / "1-1"
    bundle.mkdir(parents=True)
    (bundle / "manifest.json").write_bytes(fixture("bundle/manifest.json"))
    (bundle / "case.py").write_bytes(fixture("bundle/case.py"))
    return bundle


def manifest_digest(bundle: Path) -> str:
    return hashlib.sha256((bundle / "manifest.json").read_bytes()).hexdigest()


def show(package: Path, bundle: Path, project: Path, out: Path) -> Result:
    return run(
        script(package, READBACK, "show", "--bundle", str(bundle), "--repo", str(project), "--out", str(out)),
        project,
    )


def record(package: Path, bundle: Path, project: Path, read_back: Path, answer: Path) -> Result:
    return run(
        script(
            package,
            READBACK,
            "record",
            "--bundle",
            str(bundle),
            "--repo",
            str(project),
            "--read-back",
            str(read_back),
            "--answer",
            str(answer),
            "--date",
            SAMPLE_DATE,
            "--source",
            SAMPLE_SOURCE,
            "--row",
            SAMPLE_ROW,
        ),
        project,
    )


def test_no_file_is_left_under_unreleased() -> None:
    listed = git(REPO_ROOT, "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", "unreleased")
    left = [path for path in listed.split("\0") if path]
    assert left == [], f"files are left under unreleased/: {left}"


def test_the_manifests_name_version_0_6_0_and_the_pin_is_a_new_commit() -> None:
    plugin = read_json(REPO_ROOT / ".claude-plugin" / "plugin.json")
    entry = first_plugin(read_json(REPO_ROOT / ".claude-plugin" / "marketplace.json"))
    assert plugin.get("version") == RELEASE_VERSION, f"plugin.json names version {plugin.get('version')!r}"
    assert entry.get("version") == RELEASE_VERSION, f"marketplace.json names version {entry.get('version')!r}"
    assert marketplace_pin() != PUBLISHED_0_5_0, "the marketplace still pins the published 0.5.0 commit"


def test_the_push_hook_and_ci_run_the_gate_from_its_published_path() -> None:
    assert (REPO_ROOT / GATE).is_file(), f"the gate script is not at {GATE}"
    hook = (REPO_ROOT / ".githooks" / "pre-push").read_text(encoding="utf-8")
    hook_lines = [line for line in hook.splitlines() if line.strip().startswith("exec ")]
    assert len(hook_lines) == 1, f"the hook has {len(hook_lines)} exec lines"
    assert f'"$root/{GATE}" pre-push --repo "$root"' in hook_lines[0], hook_lines[0]
    workflow = (REPO_ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    ci_lines = [line.strip() for line in workflow.splitlines() if "ticket_ownership.py" in line]
    assert ci_lines == [
        f'python -I -X utf8 {GATE} gate --repo . --base "$base" --candidate HEAD'
    ], ci_lines
    for name in (".githooks/pre-push", ".github/workflows/ci.yml", "ci/README.md", "modules/tickets/TEMPLATE.md"):
        text = (REPO_ROOT / name).read_text(encoding="utf-8")
        assert "unreleased/" not in text, f"{name} still names unreleased/"
        assert GATE in text, f"{name} does not name {GATE}"


def test_the_package_of_the_pin_holds_the_moved_files_and_names_no_unreleased_path(tmp_path: Path) -> None:
    package = installed_package(tmp_path)
    missing = [path for path in MOVED if not (package / path).is_file()]
    assert missing == [], f"the package lacks {missing}"
    plugin = read_json(package / ".claude-plugin" / "plugin.json")
    assert plugin.get("version") == RELEASE_VERSION, f"the package names version {plugin.get('version')!r}"
    files = sorted(path for path in package.rglob("*") if path.is_file())
    under = [path.relative_to(package).as_posix() for path in files if path.relative_to(package).parts[0] == "unreleased"]
    assert under == [], f"the package holds {under}"
    naming = [path.relative_to(package).as_posix() for path in files if b"unreleased/" in path.read_bytes()]
    assert naming == [], f"package files name unreleased/: {naming}"


def test_the_bundle_chain_runs_from_the_package_of_the_pin(tmp_path: Path) -> None:
    package = installed_package(tmp_path)
    for path in (LINT, READBACK, RUNNER):
        assert (package / path).is_file(), f"the package has no {path}"
    project = sample_project(tmp_path)
    bundle = sample_bundle(tmp_path)
    digest = manifest_digest(bundle)

    lint = run(script(package, LINT, str(bundle)), project)
    assert lint.code == 0 and lint.stdout.splitlines()[-1:] == ["LINT PASS"], "lint\n" + lint.describe()

    read_back = tmp_path / "read-back.md"
    shown = show(package, bundle, project, read_back)
    assert shown.code == 0 and read_back.is_file(), "show\n" + shown.describe()
    text = read_back.read_bytes()
    assert shown.stdout == f"READBACK WRITTEN sha256={hashlib.sha256(text).hexdigest()}\n", shown.describe()
    for expected in (SAMPLE_QUOTE, SAMPLE_SENTENCE, SAMPLE_NOT_BUILT, digest, SAMPLE_BASE):
        assert expected.encode("utf-8") in text, f"the read-back lacks {expected}"

    answer = tmp_path / "answer.txt"
    answer.write_bytes(SAMPLE_ANSWER.encode("utf-8"))
    recorded = record(package, bundle, project, read_back, answer)
    assert recorded.code == 0, "record\n" + recorded.describe()
    assert recorded.stdout == f"RECORD WRITTEN sha256={digest}\n", recorded.describe()
    confirmation = read_json(bundle.parent / "1-1.confirmation.json")
    assert confirmation == {
        "schema_version": 1,
        "manifest_sha256": digest,
        "owner_answer": {"date": SAMPLE_DATE, "source": SAMPLE_SOURCE, "row": SAMPLE_ROW, "quote": SAMPLE_ANSWER},
    }, confirmation

    out = tmp_path / "out"
    checked = run(
        script(package, RUNNER, "check", "--bundle", str(bundle), "--worktree", str(project), "--out", str(out)),
        project,
    )
    assert checked.code == 0, "check\n" + checked.describe()
    lines = (out / "CHECK.txt").read_text(encoding="utf-8").splitlines()
    assert lines[:5] == [
        f"HEAD OK {SAMPLE_BASE}",
        f"BRANCH OK {SAMPLE_BRANCH}",
        "STATUS CLEAN",
        f"CONFIRMATION OK {digest}",
        "EFFORT NOT_CHECKED",
    ], lines


def test_the_ownership_lookup_runs_from_the_package_of_the_pin(tmp_path: Path) -> None:
    package = installed_package(tmp_path)
    assert (package / GATE).is_file(), f"the package has no {GATE}"
    project = sample_project(tmp_path)
    looked_up = run(script(package, GATE, "lookup", "--repo", str(project), "--leaf", SAMPLE_LEAF), project)
    assert looked_up.code == 0, "lookup\n" + looked_up.describe()
    assert looked_up.stdout == "LOOKUP PASS 0\n", looked_up.describe()


def test_an_installed_copy_is_used_only_when_it_equals_the_pin(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    files = {path: (REPO_ROOT / path).read_bytes() for path in MOVED}
    copy = tmp_path / "copy"
    for path, content in files.items():
        (copy / path).parent.mkdir(parents=True, exist_ok=True)
        (copy / path).write_bytes(content)
    (copy / HOST_MARKERS[0]).mkdir()
    (copy / HOST_MARKERS[0] / "1").write_bytes(b"in use\n")
    assert installed_copy(copy, files) == copy, "a copy that is the pinned files is not used"
    (copy / "extra.md").write_bytes(b"extra\n")
    with pytest.raises(AssertionError) as extra:
        installed_copy(copy, files)
    assert "extra ['extra.md']" in str(extra.value), str(extra.value)
    (copy / "extra.md").unlink()
    (copy / GATE).write_bytes(files[GATE] + b"# changed\n")
    with pytest.raises(AssertionError) as changed:
        installed_copy(copy, files)
    assert f"changed ['{GATE}']" in str(changed.value), str(changed.value)
    monkeypatch.setenv(INSTALLED_VARIABLE, str(tmp_path / "absent"))
    with pytest.raises(AssertionError) as absent:
        installed_package(tmp_path)
    assert f"{INSTALLED_VARIABLE} names no directory" in str(absent.value), str(absent.value)


def payload_holds(path: str) -> bool:
    """Whether the payload declaration of plugin.json publishes `path`: a declared file, or a path
    below a declared tree, without an excluded segment or suffix."""
    payload = read_json(REPO_ROOT / ".claude-plugin" / "plugin.json").get("payload")
    assert isinstance(payload, dict), "plugin.json has no payload declaration"
    def strings(key: str) -> list[str]:
        value: object = payload.get(key)
        assert isinstance(value, list) and all(isinstance(item, str) for item in value), key
        return [str(item) for item in value]
    parts = PurePosixPath(path).parts
    if any(part in strings("excludedSegments") for part in parts) or path.endswith(tuple(strings("excludedSuffixes"))):
        return False
    return path in strings("files") or any(parts[: len(PurePosixPath(tree).parts)] == PurePosixPath(tree).parts for tree in strings("trees"))


def readme_section(root: Path) -> str:
    readme = (root / "README.md").read_bytes().decode("utf-8").replace("\r\n", "\n")
    lines = readme.split("\n")
    assert lines.count(README_SECTION) == 1, f"README.md holds {lines.count(README_SECTION)} lines {README_SECTION}"
    assert lines.count(README_NEXT) == 1, f"README.md holds {lines.count(README_NEXT)} lines {README_NEXT}"
    start = lines.index(README_SECTION)
    end = lines.index(README_NEXT)
    assert start < end, f"the section does not stand before {README_NEXT}"
    for heading in README_HOST_SECTIONS:
        assert heading in lines, f"README.md has no {heading}"
    return "\n".join(lines[start:end])


def test_the_readme_says_what_0_6_0_adds_and_what_a_project_adds_by_hand() -> None:
    assert payload_holds("README.md"), "README.md is not published"
    section = readme_section(REPO_ROOT)
    for path in (*REFERENCES, *COPIED_SCRIPTS):
        assert path.rsplit("/", 1)[-1] in section, f"the README section does not name {path}"
        assert (REPO_ROOT / path).is_file() and payload_holds(path), f"{path} is not a published file"
    for path in REFERENCES:
        assert path in section, f"the README section does not name {path} by its path"
    for phrase in README_PHRASES:
        assert phrase in section, f"the README section does not say {phrase!r}"
    reference = (REPO_ROOT / REFERENCES[3]).read_text(encoding="utf-8").splitlines()
    for heading in OWNERSHIP_SECTIONS:
        assert any(line.startswith(heading) for line in reference), f"{REFERENCES[3]} has no section {heading!r}"
    shipped = [path for path in NOT_SHIPPED if payload_holds(path)]
    assert shipped == [], f"the package ships {shipped}, which the README section says it does not"
    assert payload_holds(PACKAGE_TEMPLATE), f"{PACKAGE_TEMPLATE} is not published"
    template = (REPO_ROOT / PACKAGE_TEMPLATE).read_text(encoding="utf-8")
    for block in ("```johnny-ownership\n", "```johnny-ownership-lookup\n", "```johnny-boundary\n"):
        assert block not in template, f"the published ticket template holds {block.strip()}, which the README section says it does not"


def index_defects(root: Path) -> list[str]:
    lines = (root / "AGENTS.md").read_bytes().decode("utf-8").replace("\r\n", "\n").split("\n")
    defects: list[str] = []
    if lines.count(INDEX_HEADING) != 1:
        return [f"AGENTS.md holds {lines.count(INDEX_HEADING)} lines {INDEX_HEADING}"]
    heading = lines.index(INDEX_HEADING)
    for row in INDEX_ROWS:
        if lines.count(row) != 1:
            defects.append(f"AGENTS.md holds the row {row[:24]!r} {lines.count(row)} times")
    if defects:
        return defects
    first = lines.index(INDEX_ROWS[0])
    if not heading < first or lines[first : first + 2] != list(INDEX_ROWS):
        defects.append(f"the two rows do not stand together, in order, in the table under {INDEX_HEADING}")
    elif not lines[first + 2].startswith(INDEX_ROW_BELOW):
        defects.append(f"the row directly below the two rows is not the one that begins {INDEX_ROW_BELOW!r}")
    if any(line == "" for line in lines[heading + 2 : first]):
        defects.append(f"the two rows are not in the table under {INDEX_HEADING}")
    reached: set[str] = set()
    for row in INDEX_ROWS:
        for target in re.findall(r"\]\(([^)]*)\)", row):
            path, _, anchor = target.partition("#")
            if not ((root / path).is_file() and payload_holds(path)):
                defects.append(f"the link ({target}) names no published file")
                continue
            if anchor:
                count = (root / path).read_text(encoding="utf-8").split("\n").count(f'<a id="{anchor}"></a>')
                if count != 1:
                    defects.append(f"the link ({target}) resolves to {count} anchor lines")
            reached.add(path)
    if not set(REFERENCES) <= reached:
        defects.append(f"the rows do not reach {sorted(set(REFERENCES) - reached)}")
    return defects


def test_the_entry_index_sends_a_lookup_to_the_four_new_references() -> None:
    assert payload_holds("AGENTS.md"), "AGENTS.md is not published"
    defects = index_defects(REPO_ROOT)
    assert defects == [], defects
