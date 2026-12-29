"""Ticket 88, item D: one command of the project's owner turns the hook on, and says whether it is on
(reference project-hooks.md, sections 4 and 5).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

from project_hooks_support import (
    ATTRIBUTES,
    COPY,
    HOOK,
    HOOK_SOURCE,
    INDEX_PINS,
    INSTALLER,
    MARK,
    WRITTEN,
    Project,
    as_written,
    change_leaf,
    git_program,
    installed_project,
    make_project,
    require_release_files,
    run,
    sha256,
)

NEXT: str = "next: commit the files in .githooks; in every other clone run git config core.hooksPath .githooks once"
UNSET: str = "OFF HOOKS_PATH_UNSET core.hooksPath is not set in this clone"
NOT_INSTALLED: str = "OFF NOT_INSTALLED .githooks/hooks-manifest.json is missing in this worktree"
STALE_COPY: str = f"STALE {COPY} differs from the copy this command would write: run project_hooks.py install again"


def top(project: Project) -> str:
    return project.git("rev-parse", "--show-toplevel").strip()


def hooks_path(project: Project) -> str | None:
    result = project.git_result("config", "--local", "--get", "core.hooksPath")
    return result.stdout.strip() if result.code == 0 else None


def success(first: str, second: str, third: str, fourth: str, setting: str) -> list[str]:
    return [
        f"{first} {ATTRIBUTES}",
        f"{second} {COPY}",
        f"{third} {HOOK}",
        f"{fourth} {MARK}",
        "STAGED 4",
        f"{setting} core.hooksPath .githooks",
        NEXT,
        "HOOKS ON",
    ]


def older_copy(project: Project) -> None:
    """The copy and the mark as an earlier version of the command would have left them."""
    older = b"# an older copy of index_pins.py\n"
    (project.path / COPY).write_bytes(older)
    mark = json.loads(project.read_bytes(MARK).decode("utf-8"))
    mark["files"][COPY] = sha256(older)
    (project.path / MARK).write_bytes((json.dumps(mark, indent=2, sort_keys=True) + "\n").encode("utf-8"))


def assert_nothing_written(project: Project, *kept: str) -> None:
    for path in WRITTEN:
        if path not in kept:
            assert not (project.path / path).exists(), path
    assert hooks_path(project) is None or hooks_path(project) != ".githooks"


def test_install_writes_the_files_stages_them_and_turns_the_hook_on(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    result = project.install()
    assert result.code == 0, result.text()
    assert result.lines == success("WROTE", "WROTE", "WROTE", "WROTE", "SET"), result.text()
    assert project.read_bytes(ATTRIBUTES) == b"* text eol=lf\n"
    assert project.read_bytes(COPY) == as_written(INDEX_PINS.read_bytes())
    assert project.read_bytes(HOOK) == as_written(HOOK_SOURCE.read_bytes())
    mark = json.loads(project.read_bytes(MARK).decode("utf-8"))
    assert sorted(mark) == ["files", "schema", "source"]
    assert mark["schema"] == 1 and isinstance(mark["source"], str) and mark["source"].strip() != ""
    assert mark["files"] == {path: sha256(project.read_bytes(path)) for path in (ATTRIBUTES, COPY, HOOK)}
    assert project.read_bytes(MARK) == (json.dumps(mark, indent=2, sort_keys=True) + "\n").encode("utf-8")
    for path in WRITTEN:
        assert b"\r" not in project.read_bytes(path), path
    assert sorted(project.staged()) == sorted(WRITTEN)
    assert project.git("ls-files", "-s", "--", HOOK).split()[0] == "100755"
    assert hooks_path(project) == ".githooks"
    assert Path(project.sandbox.env["GIT_CONFIG_GLOBAL"]).read_bytes() == b""


def test_a_second_install_keeps_what_it_wrote(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    result = project.install()
    assert result.code == 0, result.text()
    assert result.lines == success("KEPT", "KEPT", "KEPT", "KEPT", "KEPT"), result.text()


def test_an_install_updates_a_copy_it_wrote_after_a_plugin_update(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    older_copy(project)
    result = project.install()
    assert result.code == 0, result.text()
    assert result.lines == success("KEPT", "UPDATED", "KEPT", "UPDATED", "KEPT"), result.text()
    assert project.read_bytes(COPY) == as_written(INDEX_PINS.read_bytes())


def test_install_refuses_a_file_it_did_not_write_and_writes_nothing(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    own = "#!/bin/sh\n# the project's own hook\nexit 0\n"
    project.write(HOOK, own)
    result = project.install()
    assert result.code == 1, result.text()
    assert len(result.lines) == 2, result.text()
    assert result.lines[0].startswith(f"REFUSED PROJECT_FILE {HOOK}: "), result.text()
    assert result.lines[1] == "INSTALL REFUSED (1)"
    assert project.read_bytes(HOOK) == own.encode("utf-8")
    assert_nothing_written(project, HOOK)
    assert hooks_path(project) is None


def test_install_refuses_a_copy_changed_by_hand(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    edited = project.read_bytes(COPY) + b"# changed by hand\n"
    (project.path / COPY).write_bytes(edited)
    result = project.install()
    assert result.code == 1, result.text()
    assert result.lines[0].startswith(f"REFUSED CHANGED_COPY {COPY}: "), result.text()
    assert result.lines[-1] == "INSTALL REFUSED (1)"
    assert project.read_bytes(COPY) == edited


def test_install_refuses_a_mark_it_cannot_read(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    project.write(MARK, "not a mark\n")
    result = project.install()
    assert result.code == 1, result.text()
    assert result.lines[0].startswith(f"REFUSED MANIFEST_UNREADABLE {MARK}: "), result.text()
    assert_nothing_written(project, MARK)


def test_install_refuses_a_hooks_path_of_the_projects_own(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    project.git("config", "--local", "core.hooksPath", "my-hooks")
    project.write(COPY, "# the project's own file\n")
    result = project.install()
    assert result.code == 1, result.text()
    assert [line.split(":", 1)[0] for line in result.lines] == [
        "REFUSED HOOKS_PATH_OTHER my-hooks",
        f"REFUSED PROJECT_FILE {COPY}",
        "INSTALL REFUSED (2)",
    ], result.text()
    assert hooks_path(project) == "my-hooks"
    assert_nothing_written(project, COPY)


def test_install_refuses_when_the_clone_has_active_hooks(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    folder = project.git("rev-parse", "--git-path", "hooks").strip()
    hooks = project.path / folder
    hooks.mkdir(parents=True, exist_ok=True)
    (hooks / "pre-commit").write_bytes(b"#!/bin/sh\nexit 0\n")
    (hooks / "pre-push.sample").write_bytes(b"#!/bin/sh\nexit 0\n")
    result = project.install()
    assert result.code == 1, result.text()
    assert [line.split(": ", 1)[0] for line in result.lines] == [f"REFUSED ACTIVE_HOOKS {folder}/pre-commit", "INSTALL REFUSED (1)"], result.text()
    assert_nothing_written(project)


def test_install_refuses_files_of_the_project_in_githooks_unless_the_path_already_names_it(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    own = b"#!/bin/sh\n# the project's own pre-push hook\nexit 0\n"
    project.write(".githooks/pre-push", own.decode("utf-8"))
    refused = project.install()
    assert refused.code == 1, refused.text()
    assert [line.split(": ", 1)[0] for line in refused.lines] == ["REFUSED PROJECT_HOOKS .githooks/pre-push", "INSTALL REFUSED (1)"], refused.text()
    assert_nothing_written(project)
    project.git("config", "--local", "core.hooksPath", ".githooks")
    result = project.install()
    assert result.code == 0, result.text()
    assert result.lines == success("WROTE", "WROTE", "WROTE", "WROTE", "KEPT"), result.text()
    assert project.read_bytes(".githooks/pre-push") == own


def test_status_says_on_after_install_and_gives_one_fix_when_the_setting_is_missing(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    on = project.status()
    assert on.code == 0, on.text()
    assert on.lines == ["HOOKS ON"], on.text()
    project.git("config", "--local", "--unset", "core.hooksPath")
    off = project.status()
    assert off.code == 1, off.text()
    assert off.lines == [UNSET, "fix: git config core.hooksPath .githooks", "HOOKS OFF (1)"], off.text()


def test_status_in_a_fresh_clone_says_the_setting_is_missing(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    clone = tmp_path / "clone"
    cloned = run([git_program(), "clone", "-q", str(project.path), str(clone)], tmp_path, project.sandbox.env)
    assert cloned.code == 0, cloned.text()
    result = project.status(clone)
    assert result.code == 1, result.text()
    assert result.lines == [UNSET, "fix: git config core.hooksPath .githooks", "HOOKS OFF (1)"], result.text()


def test_status_of_a_project_never_turned_on(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    result = project.status()
    assert result.code == 1, result.text()
    assert result.lines == [NOT_INSTALLED, UNSET, f"fix: run project_hooks.py install --repo {top(project)}", "HOOKS OFF (2)"], result.text()


def test_status_names_a_missing_file_and_another_hooks_path(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    (project.path / COPY).unlink()
    project.git("config", "--local", "core.hooksPath", "other")
    result = project.status()
    assert result.code == 1, result.text()
    assert result.lines == [
        f"OFF FILE_MISSING {COPY}",
        "OFF HOOKS_PATH_OTHER core.hooksPath is other, not .githooks",
        f"fix: run project_hooks.py install --repo {top(project)}",
        "HOOKS OFF (2)",
    ], result.text()


def test_status_in_a_worktree_whose_branch_lacks_the_hook_files(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    first = project.tip()
    assert project.install().code == 0
    project.git("commit", "-q", "-m", "turn the hooks on")
    old = tmp_path / "old"
    project.git("worktree", "add", "-q", "-b", "old", str(old), first)
    worktree = Project(old, project.sandbox)
    result = project.status(old)
    assert result.code == 1, result.text()
    assert result.lines == [NOT_INSTALLED, f"fix: run project_hooks.py install --repo {top(worktree)}", "HOOKS OFF (1)"], result.text()
    change_leaf(worktree)
    unchecked = worktree.commit("leaf without its row, where no hook runs")
    assert unchecked.code == 0, unchecked.text()


def test_status_names_a_stale_copy_and_stays_on(tmp_path: Path) -> None:
    project = installed_project(tmp_path)
    older_copy(project)
    result = project.status()
    assert result.code == 0, result.text()
    assert result.lines == [STALE_COPY, "HOOKS ON"], result.text()


@pytest.mark.parametrize(
    "args",
    [
        [],
        ["bogus", "--repo", "{repo}"],
        ["install"],
        ["install", "--repo"],
        ["install", "--repo", "{repo}", "--repo", "{repo}"],
        ["install", "--repo", "{repo}", "extra"],
        ["status", "--repo", "{file}"],
        ["status", "--bogus", "{repo}"],
    ],
    ids=["nothing", "unknown-command", "no-repo", "no-value", "twice", "extra", "not-a-directory", "unknown-option"],
)
def test_a_usage_error_exits_3_with_nothing_on_standard_output(tmp_path: Path, args: list[str]) -> None:
    require_release_files()
    project = make_project(tmp_path)
    values = {"{repo}": str(project.path), "{file}": str(project.path / "README.md")}
    argv = [values.get(arg, arg) for arg in args]
    result = run([sys.executable, "-I", "-X", "utf8", str(INSTALLER), *argv], project.path, project.sandbox.env)
    assert result.code == 3, result.text()
    assert result.stdout == ""
    assert hooks_path(project) is None
    assert not (project.path / ".githooks").exists()


@pytest.mark.parametrize("command", ["install", "status"])
def test_a_folder_outside_git_is_a_fault_and_prints_nothing(tmp_path: Path, command: str) -> None:
    require_release_files()
    project = make_project(tmp_path)
    outside = tmp_path / "outside"
    outside.mkdir()
    env = dict(project.sandbox.env)
    env["GIT_CEILING_DIRECTORIES"] = str(tmp_path)
    result = run([sys.executable, "-I", "-X", "utf8", str(INSTALLER), command, "--repo", str(outside)], outside, env)
    assert result.code == 2, result.text()
    assert result.stdout == ""
    assert result.stderr.strip() != ""
    assert not (outside / ".githooks").exists()


def test_the_refusal_of_a_hook_of_the_project_in_githooks_says_what_to_do(tmp_path: Path) -> None:
    project = make_project(tmp_path)
    project.write(".githooks/pre-push", "#!/bin/sh\nexit 0\n")
    result = project.install()
    assert result.code == 1, result.text()
    assert result.lines == [
        "REFUSED PROJECT_HOOKS .githooks/pre-push: setting core.hooksPath would turn it on; "
        "move it elsewhere or set the path yourself first",
        "INSTALL REFUSED (1)",
    ], result.text()
