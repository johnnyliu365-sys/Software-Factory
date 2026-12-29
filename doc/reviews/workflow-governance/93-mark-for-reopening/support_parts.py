"""The parts of tests/baseline_support.py of ticket 93 that only the cases of the mark use, kept for its reopening.

This is a plain file, not a test file of any bundle and not installed anywhere. Each part is the text as it stood after
the exact fixes of the rule-only review RR93-1 (bundle 93-1 at f6c02d9882511c8485118faead7349632cab53af), sha256
3f8e6b42119f34d0a3bc8265c86c5b7dc6b319348c85f2733330e0b72ab22efe of the whole helper. Revision02 removed or changed
exactly these parts; the comment above each says where it stood. The fragments are not one module and are not meant
to be imported.
"""

# Part 1, after the constant ABORTED (revision02 removed it):

MARK_MISSING_LINE: Final[str] = (
    "MARK_MISSING no tag last-good/<n>: the owner names the last good version; no agent guesses it"
)

# Part 2, two entries of FIX, between "EDITED" and "DIFFERS" (revision02 removed them):

    "MARK_MISSING": (
        'fix: fetch the marks with git fetch origin "refs/tags/last-good/*:refs/tags/last-good/*"; when there is '
        "none, the owner names the last good version with baseline.py mark; no agent guesses it"
    ),
    "MARK_INVALID": "fix: the owner deletes that tag and names the last good version again with baseline.py mark",

# Part 3, the method of Project after check (revision02 removed it):

    def mark(self, agent: bool = False) -> Result:
        return self.program("mark", agent=agent)

# Part 4, the method of Project after gate (revision02 removed it):

    def guard(self, lines: str, agent: bool = False) -> Result:
        return self.program("guard", agent=agent, stdin=lines.encode("utf-8"))

# Part 5, the method hook_on of Project as it stood (revision02 removed the line that starts guard and the words
# "and guard" of its docstring):

    def hook_on(self) -> None:
        """A reference-transaction hook that stands for the project's hook: it runs gate and guard as section 10 says."""
        require_program()
        program = PROGRAM.as_posix()
        body = (
            "#!/bin/sh\n"
            '[ "$1" = prepared ] || exit 0\n'
            "input=$(cat)\n"
            "top=$(git rev-parse --show-toplevel) || exit 1\n"
            f"printf '%s\\n' \"$input\" | '{python()}' -I -X utf8 '{program}' guard --repo \"$top\" >&2 || exit 1\n"
            "for new in $(printf '%s\\n' \"$input\" | while read -r old new ref; do\n"
            "    case $ref in refs/heads/*) ;; *) continue ;; esac\n"
            "    case $new in ref:*) continue ;; *[!0]*) ;; *) continue ;; esac\n"
            '    [ "$new" = "$old" ] || echo "$new"\n'
            "done); do\n"
            f"    '{python()}' -I -X utf8 '{program}' gate --repo \"$top\" --commit \"$new\" >&2 || exit 1\n"
            "done\n"
            "exit 0\n"
        )
        hook = self.path / ".git" / "test-hooks" / "reference-transaction"
        hook.parent.mkdir(parents=True, exist_ok=True)
        hook.write_bytes(body.encode("utf-8"))
        hook.chmod(0o755)
        self.git("config", "--local", "core.hooksPath", ".git/test-hooks")

# Part 6, the function built_project as it stood (revision02 removed the parameter marked and the call of mark;
# its kept cases call built_project without a mark):

def built_project(root: Path, *, rows: list[dict[str, object]] | None = None, marked: bool = True) -> Project:
    """The owner built the rows and committed the file alone; with marked, the owner also set the mark."""
    project = make_project(root, rows=rows if rows is not None else THREE_ROWS)
    built = project.build()
    assert built.code == 0, built.text()
    committed = project.commit_all("baseline")
    assert committed.code == 0, committed.text()
    if marked:
        marking = project.mark()
        assert marking.code == 0, marking.text()
    return project

# Part 7, the line of the function refusal as it stood (revision02 removed the condition on GUARD REFUSED):

    starts = [n for n, line in enumerate(lines) if line.startswith("GATE REFUSED (") or line.startswith("GUARD REFUSED (")]
