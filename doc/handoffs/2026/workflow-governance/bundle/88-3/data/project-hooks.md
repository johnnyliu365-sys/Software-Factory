# Project hooks

A rule that only an agent's memory holds is not a guard. This reference gives a target project a check at git's own hook: a commit that a clone makes, whose ticket index and ticket leaves disagree, is refused before the branch moves, whichever tool wrote the files. Commits that the clone's remote already holds pass; the project's CI checks them (section 6). The project's owner turns it on with one command. The plugin installs no git hook by itself.

Two scripts do this, both in the scripts folder of this skill, both Python 3.11 with the standard library only, with the exit codes of every gate script: `0` pass, `1` red, `2` tool fault, `3` usage error.

    python index_pins.py --check [--root DIR] [--sealed-state WORD] --tree REV [--moved-from OLD]
    python project_hooks.py install --repo DIR
    python project_hooks.py status  --repo DIR

index_pins.py keeps the pins of index rows (its section in the scripts README). This reference adds a second kind of pin to it (section 1) and the check of a commit (section 2). project_hooks.py turns the hook on and says whether it is on (sections 4 and 5). The hook file, reference-transaction, stands beside the two scripts.

This is the git layer only. A hook of an agent host is not here (section 7).

## 1. The content pin

An index row pins a leaf with three cells: `revision`, `digest` and `leaf` (the header names of index_pins.py). There are two kinds of row.

- **The commit pin** (the existing kind): the revision cell holds `git:<40 hex>`, the commit that last changed the leaf, and the digest cell `sha256:<64 hex>`, the sha256 of the leaf's bytes at that commit. That commit exists only after the leaf is committed, so a leaf and its row cannot both be right in one commit.
- **The content pin**: the revision cell holds the word `same-commit`, and the digest cell `sha256:<64 hex>`, the sha256 of the leaf's bytes in the same tree as the index. So a leaf and its row are written in one commit, and they can be compared before the commit.

A row is of the content kind when its revision cell, with white space and then backticks removed at both ends, is exactly `same-commit`. Every other row is read as before. Where a row holds several pin groups (a prefix before `revision`, `digest` and `leaf`), each group has its own kind. One file, and one table, can hold rows of both kinds.

`--check` and `--write` without `--tree` judge a content row against the leaf as it is staged: the bytes of the blob that `git ls-files -s` lists for the leaf at stage 0. The work tree is not read for it. A content row never needs the history: it is never `SHALLOW_HISTORY`, and it is judged in a repository that has no commit yet. A leaf whose entry at stage 0 is not a blob (its mode is not `100644`, `100755` or `120000`), such as a gitlink (mode `160000`), is `SKIP_NO_BLOB` in `--check` and in `--write`, as for the commit kind: a red, never a tool fault.

| Row | `--check` | `--write` |
| --- | --- | --- |
| content, open, digest equal | nothing | nothing |
| content, open, digest differs | `STALE <index>:<line> <leaf>`, exit 1 | the digest cell is rewritten, the revision cell stays `same-commit` |
| content, digest cell without a hash | `SKIP_NO_HASH_IN_CELL` | `SKIP_NO_HASH_IN_CELL` |
| content, leaf cell names no tracked path | `SKIP_UNRESOLVED`, as for the commit kind | `SKIP_UNRESOLVED` |
| content, leaf tracked but with no entry at stage 0 (a path in a merge conflict) | `SKIP_UNTRACKED` | `SKIP_UNTRACKED` |
| content, sealed, digest equal | nothing | nothing |
| content, sealed, digest differs | `SEALED_PIN_INVALID` | `SEALED_PIN_INVALID`, the row is not rewritten |
| content, sealed, no digest | `SEALED_PIN_MISSING` | `SEALED_PIN_MISSING` |
| content, on a line that is not a row of a valid table (section 2) | `ORPHAN_PINNED_ROW` | `ORPHAN_PINNED_ROW`, the line is not rewritten |
| commit | as before | as before |

A row is sealed as before: its state cell, stripped, equals the sealed word (default `SEALED`), case ignored. These are the existing codes with their existing lines and exits; the content kind adds none. Every index of the commit kind is read and judged exactly as before.

## 2. The check of a commit

    python index_pins.py --check [--root DIR] [--sealed-state WORD] --tree REV [--moved-from OLD]

`REV` names a commit or a tree. The script reads that tree only: not the work tree and not the index. It resolves `REV` with one `git rev-parse`, lists the tree with one `git ls-tree -r -z --full-tree`, and reads every blob it needs through one `git cat-file --batch`, so the number of git processes does not grow with the number of rows.

**The index files** are the blobs of the tree whose path is `modules/tickets/<one folder>/README.md`, the place of a ticket index in "Target project 正式來源" of `AGENTS.md`, with mode `100644` or `100755`. No other file is read, and no index argument is taken.

**What a table is.** The check of a commit and `--check` without `--tree` read an index file line by line in the same way. A line is a row when, with white space removed at its start (every character that Python's `str.isspace` takes for white space: spaces, tabs, a no-break space among them), it starts with `|`; its cells are the texts between its bars. A table is a header row, then a separator row (cells of two or more `-`, each with an optional `:` at either end), then the rows below it, up to the first line that is not a row. So each of these ends a table: an empty line or one of only spaces and tabs, a line of text, an HTML comment, a row written without its leading bar, a quoted line (`>`), a line that opens a fenced code block, and the end of the file. A row indented under a list item is a row. A table is valid when its header has a `revision`, a `digest` and a `leaf` cell.

**The rows judged** are the content rows (section 1) of a valid table that have the header's number of cells. A row whose revision cell under the open header is a content cell, or a row that holds a commit pin (a `git:<40 hex>` and a `sha256:<64 hex>` cell), is a row of the table and never a header, also when a separator line follows it, so a separator line under such a row hides no row; `--check` without `--tree` reads a table the same way and reports such a separator line as `ROW_SHAPE_MISMATCH`. A separator line under a row whose revision cell is of neither kind and that holds no pin still makes that row a header, of a table that is not valid unless that row has a `revision`, a `digest` and a `leaf` cell: a content row below it is then a content row outside a table (below), red whatever its digest, and a row of the commit kind below it is not read, at a commit and in the CI line; `--check` reads it the same way, except under a row that holds a malformed pin (a `git:` or `sha256:` whose hex has the wrong length or letter case), which it keeps as a row, reporting the separator line as `ROW_SHAPE_MISMATCH` and judging the rows below it as rows of the open table (section 7). Rows of the commit kind are not judged at a commit, because the commit they name does not exist yet; `--check` without `--tree` judges them as before.

**A content row outside a table.** A line that is not a row of a valid table, yet, cut at each `|` whether or not it starts with one, has a cell that is `same-commit` (white space and then backticks removed at both ends) and a cell that holds `sha256:`, is a red in both readers, whatever its digest: at a commit it is `INDEX_PIN_OUTSIDE_TABLE`, and `--check` and `--write` report it as `ORPHAN_PINNED_ROW` with `pinned row outside a valid table`, the code and the words that `--check` already gives a commit pin in that place. `--write` leaves such a line as it is and exits 1. Such a line is a content row after any line that ends a table; a row in a quoted table; a row under a header without a `revision`, a `digest` and a `leaf` cell; and a row of a table whose header line starts with a byte-order mark, because that line does not start with `|`. When no table is open, such a line is never a header, so a separator line under it hides nothing. None of the other three codes of the table below can name it: each compares the leaf that the leaf cell under a header names with the cells under that header, and a line outside a table has no header that says which of its cells is the leaf, the state or the digest; and the first `fix:` line ends in `--write`, which leaves such a line as it is.

A line inside a fenced code block is not looked at for a content row outside a table, because Markdown shows it as code and not as a row of the index. A fenced code block opens at a line that, after any spaces and tabs, starts with three or more backticks or tildes, and it closes at the next line that holds at least as many of the same character and, before and after them, nothing but spaces and tabs; the line end (LF or CR LF) is part of neither line, and both lines belong to the block. A line that opens a block and that no later line closes opens none, so the lines below it are looked at: a block left open fails closed. The readers do not otherwise know code blocks: a table written whole inside a fenced code block, header and separator included, is read as a table, as `--check` has always read it, so a content row there that disagrees is refused; an example row is written alone in the block. A sentence that mentions `same-commit` and a `sha256:` value without bars between them is no such line; a sentence that writes a row between bars, also as inline code, is one, and so is an example row in a code block inside a quotation, because a quoted line (`>`) opens no block. A commit pin on a line outside a table, also inside a fenced code block, is `ORPHAN_PINNED_ROW` in `--check`, as before.

`--check` and `--write` without an index argument read the files that the existing search for index files finds: a file with a row that has a `revision` and a `digest` cell and a separator line below it. A file whose only table has a header line that starts with a byte-order mark, is quoted, or has no `revision` or no `digest` cell is not found, so they report nothing for it, and with the file named as an argument they report its content rows as above. The check of a commit reads every file at the place of a ticket index, so the commit and the CI line refuse those rows.

For each row of a valid table that is judged, the leaf cell's path is read as index_pins.py reads it (a Markdown link, then backticks, then bare text) and resolved in the tree: as a repository path, else relative to the folder of the index file. It must name a blob of the tree. Then:

| Code | When |
| --- | --- |
| `INDEX_PIN_MISMATCH` | an open row whose digest cell holds no `sha256:<64 hex>`, or one that differs from the sha256 of the leaf's blob |
| `INDEX_PIN_NO_LEAF` | the leaf cell names no blob of the tree |
| `INDEX_PIN_SEALED` | a sealed row whose digest differs from the sha256 of the leaf's blob, or that has none |
| `INDEX_PIN_OUTSIDE_TABLE` | a content row on a line that is not a row of a valid table (above) |

Output, on standard output. With no red, one line, exit 0:

    COMMIT PASS <n>

where `<n>` is the number of rows judged, a content row outside a table and a row left out by `--moved-from` counted; a project with no index file, or with no content row, gives `COMMIT PASS 0`. With a red, exit 1:

    COMMIT REFUSED (<k>)
    why: this check keeps the ticket index and the tickets saying the same thing, so that no one who reads the index is misled
    <CODE> <index file> row <line>
    ...
    fix: <what to do>

The first line counts the red lines. The second line says what the check protects; it is the same in every refusal. No line says how to go on anyway: the owner left it out, because it would tell an agent how to skip the check (`REQ-20261120-044`, order item 0ar, question 3 A). Each red line names the code, the index file's path and the line number of the row in the file, counted from 1, in the order of the index files' paths and then of the lines. Then one `fix:` line for each code that is present, in the order of the table:

    fix: in the project's top folder, git add the ticket files you changed, run py -3 .githooks/index_pins.py --write (if py is not found, python3 or python in place of py -3), then git add each index file named above and commit again; a digest cell that has no hash first needs sha256: and 64 zeros
    fix: stage the leaf or correct the leaf cell of the row, commit again
    fix: a sealed row's leaf does not change; restore the leaf, stage it, commit again
    fix: move each row named above into its ticket table (a table whose header has revision, digest and leaf cells and whose lines do not start with >; if the file has none, write that header and a separator line first), as a line that starts with | directly below the table's other rows, with no blank or other line between, then git add the index file and commit again; a row meant only as an example goes inside a fenced code block instead; a file that starts with a byte-order mark first needs to be saved without one

**A move that brings commits from a remote**: `--moved-from OLD`, which the hook gives (section 3). `OLD` is the commit the branch moves from, or all zeros for a new branch. With it, a red row that came in from a remote unchanged is left out. The commits that the move adds are those that `REV` reaches and that neither a remote-tracking ref nor `OLD` reaches; the script lists them with `git rev-list --boundary REV --not --remotes OLD --` (without `OLD` when it is all zeros). Each boundary commit it prints is a parent of such a commit. A boundary commit that `OLD` does not reach (`git merge-base --is-ancestor`) is one that a remote holds and that the move brings in, and the script checks its tree the same way. A red row of `REV` is left out when a red row of such a commit has the same code, the same index file, the same row text and the same leaf blob (for a content row outside a table, which names no leaf, the same code, index file and row text). So a merge that a pull makes, and a pull with `--rebase`, keep the disagreement a teammate pushed and are not refused for it; a red row that this clone's side brought is not left out. A commit on top of a pulled disagreement is refused for it: the branch held it before the commit, so `OLD` reaches the commit it came from. This extra reading happens only when a row is red and the clone has a remote-tracking ref. Without `--moved-from` nothing is left out: the CI line of section 6 judges the whole tip.

Faults, exit 2, the reason on standard error and nothing on standard output: `REV` names no commit or tree; `OLD` is not all zeros and names no commit; an index file is not UTF-8; git cannot be started or a git query fails. Usage errors, exit 3: `--tree` without a value or given twice, `--tree` with `--write`, with `--json` or with an index argument, `--moved-from` without `--tree`, without a value or given twice, and the existing usage errors.

index_pins.py runs its git children without the variables that select a repository, `GIT_CEILING_DIRECTORIES` among them (its existing rule), so git looks for the repository from `--root`, or from the working directory without it, upward: a folder without a `.git` of its own that lies inside the work tree of another repository is read as a folder of that repository, and `--check --tree REV` there judges that repository's tree. The hook always passes the top that git gives it.

## 3. The hook

The hook is the file reference-transaction, a POSIX shell script. git runs it in a clone whose `core.hooksPath` names the folder that holds it, at every reference transaction, with the state as its first argument and one line `<old value> <new value> <ref name>` per update on standard input. When it exits other than 0 in the state `prepared`, git aborts the transaction: the ref does not move (githooks, section reference-transaction). `git commit --no-verify` does not skip it.

1. In every state but `prepared` it exits 0 at once.
2. A line is a move when the ref name starts with `refs/heads/`, the new value is not `ref:<target>` (a symbolic update) and not all zeros (a deletion), and the new value differs from the old one. So a branch that is created or moved is a move; a deletion, `HEAD` (a detached commit, each step of a rebase), tags, `refs/stash`, remote-tracking refs (a fetch) and pseudo-refs such as `AUTO_MERGE` are not. A rebase is one move, at the commit its branch moves to at the end.
3. A move to a commit that a remote of this clone holds passes. The hook runs `git rev-list -n 1 <new value> --not --remotes <fetched> --`, where `<fetched>` are the new values of the transaction's lines for `refs/remotes/` that are not `ref:<target>` and not all zeros (a fetch into a local branch writes both in one transaction). When it prints nothing, a remote-tracking ref reaches the commit, and the move is not judged. When it fails, the move is judged. Every other move is judged. This is decided before Python is started.
4. When no move is judged it exits 0 without starting Python.
5. It finds the work tree with `git rev-parse --show-toplevel`, never from the working directory, and runs `<top>/.githooks/index_pins.py`. When git gives it no top (a move in a repository without a work tree), it exits 1 and writes no line of its own; what git itself writes stays on standard error. When that file is missing it writes `commit refused: .githooks/index_pins.py is missing in this worktree` on standard error, then the `why:` line of section 2, and exits 1.
6. It finds a Python 3.11 or later, trying `py -3`, then `python3`, then `python`, and takes the first that runs and reports such a version. When it finds none it writes `commit refused: no Python 3.11 or later (tried py -3, python3, python)` on standard error, then the `why:` line of section 2, and exits 1.
7. For each judged move it runs `index_pins.py --check --root <top> --tree <new value> --moved-from <old value>`. When an exit is not 0, it writes the script's output on standard error, then the `why:` line when the exit is not 1 (the script's refusal already holds it), and exits 1. git then writes `fatal: in 'prepared' phase, update aborted by the reference-transaction hook`, and `git commit` exits 128. The commit object stays in the object store, unreferenced; the index stays staged, so the fix and the next commit start from it.

Every refusal says `commit refused`, also when another command moves the branch. The hook does not ask who made a commit; it asks whether a remote of this clone holds it. So these pass without a check, whatever the commit holds: a pull that fast-forwards, `git fetch` and then `git merge` that fast-forwards, `git fetch` into a local branch, `git reset --hard origin/<branch>`, `git switch -c <name> origin/<branch>`, `git checkout <branch>` that makes a branch from a remote one, and any branch made or moved to a commit that a remote-tracking ref reaches. Every other move is judged: a commit, `git commit --amend`, a cherry-pick, a merge, the end of a rebase, `git branch`, `git branch -f`, `git checkout -b` and `-B`, `git switch -c`, `git worktree add -b`, `git update-ref` and `git reset`, to a commit that no remote-tracking ref reaches. In a judged move, a red row that came in from a remote is left out (`--moved-from`, section 2): a pull that makes a merge commit, and a pull with `--rebase`, pass a disagreement that a teammate pushed and are refused for one of this clone's own side. A red row that the merge changed is this clone's own: when this clone's side also changed that leaf or that row, or a conflict was resolved in it, a pull that makes a merge commit is refused for it; git keeps the merge in progress, and `index_pins.py --write`, staging the index and `git commit` finish the merge with the row repinned. A pull from an address rather than from a remote's name writes no remote-tracking ref, so what it brings is judged as this clone's own. `git pull`, `git merge`, `git reset --hard`, `git checkout -B` and `git switch -c` write the target commit's files into the work tree and the index before git moves the branch: after their refusal the branch stays where it was, the work tree and the index hold the target's files, and `git reset --hard` puts back those of the branch; a refused rebase stops before its end, and `git rebase --abort` ends it. `git reset --hard` and `git checkout -B` to a commit that does not hold `.githooks/` remove the hook files from the work tree before git moves the branch, so no hook runs and the branch moves.

A linked worktree shares the clone's `core.hooksPath` and its remote-tracking refs, and git runs the hook file of the worktree's own checkout. A worktree whose branch does not hold the hook files runs no hook, and nothing on the git layer says so; `status` run there says `OFF NOT_INSTALLED` (section 5).

The hook needs git 2.29.0 or later: the release notes of 2.29.0 list a fix to how git finds this hook, so it works there; what an older git does with it is not measured. `install` refuses an older git and `status` says `OFF GIT_TOO_OLD`.

## 4. Turning it on: install

    python project_hooks.py install --repo DIR

`--repo` is any folder of the project's work tree; the command works at its top. It is run once by the project's owner in each clone. In the first clone it writes the files; the owner commits them, so that every later clone holds them, and each later clone runs the command once more (or `git config core.hooksPath .githooks`), because a git setting belongs to one clone.

It writes these four files, as the project's own versioned files:

| File | Content |
| --- | --- |
| `.githooks/.gitattributes` | the one line `* text eol=lf`, so the hook is checked out with LF on every machine |
| `.githooks/index_pins.py` | the bytes of index_pins.py beside the command, each CR LF written as LF |
| `.githooks/reference-transaction` | the bytes of the hook file beside the command, each CR LF written as LF |
| `.githooks/hooks-manifest.json` | the mark of what the command wrote |

The mark is `json.dumps(document, indent=2, sort_keys=True) + "\n"`, UTF-8, where document has the keys `schema` (`1`), `source` (the plugin version the files came from, a string) and `files` (an object from each of the other three paths to the sha256 of the bytes written there). A file is the command's when the mark lists it and its bytes have the listed sha256.

Before it writes anything, it refuses, with one line each and nothing written, when:

| Code | When |
| --- | --- |
| `GIT_TOO_OLD` | `git version` is older than 2.29.0 |
| `HOOKS_PATH_OTHER` | `core.hooksPath`, as `git config --get` reads it, is set to a value other than `.githooks` |
| `ACTIVE_HOOKS` | `core.hooksPath` is not set and the folder `git rev-parse --git-path hooks` holds a file whose name does not end in .sample: setting the path would turn it off |
| `MANIFEST_UNREADABLE` | `.githooks/hooks-manifest.json` exists and is not a mark of the form above |
| `PROJECT_FILE` | one of the three files exists and the mark does not list it |
| `CHANGED_COPY` | one of the three files is listed and its bytes no longer have the listed sha256 |
| `PROJECT_HOOKS` | `core.hooksPath` is not set and `.githooks` holds an entry other than the four files: setting the path would turn it on |

A refusal line is `REFUSED <CODE> <subject>: <what to do>`, where the subject is the path, the value or the version it is about; the lines come in the order of the table, then `INSTALL REFUSED (<k>)`, exit 1. What to do: update git (`GIT_TOO_OLD`); add the check of section 2 to the project's own hooks, or move them into `.githooks` (`HOOKS_PATH_OTHER`, `ACTIVE_HOOKS`); move the entry elsewhere, or set the path yourself first (`PROJECT_HOOKS`, whose line is `REFUSED PROJECT_HOOKS <path>: setting core.hooksPath would turn it on; move it elsewhere or set the path yourself first`); rename or remove the file, or restore it from the commit that added it (`PROJECT_FILE`, `CHANGED_COPY`, `MANIFEST_UNREADABLE`). A project that has hooks of its own keeps them; the command overwrites nothing it did not write.

Otherwise it writes the files with LF line ends, marks the hook file executable, stages the four files (`git add`, with `--chmod=+x` for the hook file), sets `git config --local core.hooksPath .githooks`, and prints, exit 0:

    <WROTE|UPDATED|KEPT> .githooks/.gitattributes
    <WROTE|UPDATED|KEPT> .githooks/index_pins.py
    <WROTE|UPDATED|KEPT> .githooks/reference-transaction
    <WROTE|UPDATED|KEPT> .githooks/hooks-manifest.json
    STAGED 4
    <SET|KEPT> core.hooksPath .githooks
    next: commit the files in .githooks; in every other clone run git config core.hooksPath .githooks once
    HOOKS ON

`WROTE` is a file that did not exist, `UPDATED` a file of the command whose bytes change, `KEPT` a file whose bytes stay. The setting line is `KEPT` when `git config --local --get core.hooksPath` already reads `.githooks`, else `SET`. So after a plugin update the same command updates the copies it wrote. It sets one git setting, in the clone it is run in; linked worktrees of that clone share it. It does not commit.

Faults, exit 2, the reason on standard error and nothing on standard output: `--repo` is not in a git work tree; git cannot be started or a git query fails; a file cannot be read or written. Usage errors, exit 3, nothing on standard output: no command or an unknown one; `--repo` missing, given twice or without a value; an unknown option or an extra argument; `--repo` not a directory.

## 5. Whether it is on: status

    python project_hooks.py status --repo DIR

It reads, for the clone and the worktree of `--repo`, and prints one line per finding, in this order:

| Line | When |
| --- | --- |
| `OFF GIT_TOO_OLD git <version> is older than 2.29.0` | as in section 4 |
| `OFF NOT_INSTALLED .githooks/hooks-manifest.json is missing in this worktree` | no mark; then no `FILE_MISSING` and no `STALE` line |
| `OFF FILE_MISSING <path>` | for `.githooks/reference-transaction` and `.githooks/index_pins.py`, each missing in this worktree |
| `OFF HOOKS_PATH_UNSET core.hooksPath is not set in this clone` | the setting is absent |
| `OFF HOOKS_PATH_OTHER core.hooksPath is <value>, not .githooks` | another value |
| `STALE <path> differs from the copy this command would write: run project_hooks.py install again` | a file of the three that exists and whose bytes differ from what `install` would write now, in the order of the table of section 4 |

When there is an `OFF` line, the next line is one `fix:` line, `fix: git config core.hooksPath .githooks` when the only `OFF` line is `HOOKS_PATH_UNSET`, else `fix: run project_hooks.py install --repo <top>`; the last line is `HOOKS OFF (<n>)`, where `<n>` counts the `OFF` lines, exit 1. Else the last line is `HOOKS ON`, exit 0; a `STALE` line does not turn it off. A health check, and a host hook, read the last line and the exit. Faults and usage errors as in section 4.

## 6. The same check in CI

A setting of one clone covers no other clone, and `git -c core.hooksPath=/dev/null commit` runs no hook. So the project's CI runs the same check on the commit it tests, the tip of the push or of the pull request:

    python .githooks/index_pins.py --check --tree HEAD

It needs no history (a checkout of depth 1 is enough) and Python 3.11 or later. A red or a fault fails the job. It judges the tip, not each commit of the push: the pins say what is true in a tree, and a later commit that repairs an earlier one leaves a tip that agrees. For a GitHub Actions workflow the step, after the checkout and a Python 3.11 setup, is:

    - name: Index pins of the tested commit
      run: python .githooks/index_pins.py --check --tree HEAD

No CI system is required; any CI that can run this command line works the same way. The project's owner adds it; the command does not write it.

## 7. Not held here

- A person or an agent who runs git with another `core.hooksPath`, or `-c core.hooksPath=/dev/null`, is not stopped on the machine; only the CI check of section 6 stops it, after the push.
- A clone where the command, or `git config core.hooksPath .githooks`, was never run has no hook, and nothing on the git layer says so; `status` says so when it is run.
- A worktree whose branch does not hold the hook files (section 3).
- A `git reset --hard` or `git checkout -B` to a commit that does not hold `.githooks/`: it runs no hook (section 3).
- A disagreeing commit that a clone without the hook pushed: a pull takes it in (section 3). It stays in this clone and on the shared branch until someone fixes it; the CI check of section 6 is what catches it, after the push. The next commit on top of it in a clone with the hook is refused until the person who commits repins the row, also a row of another feature that the person did not touch; a pull that makes a merge commit is refused for it when this clone's side also changed that leaf or that row (section 3).
- A remote-tracking ref is what says that a remote holds a commit. A commit that such a ref reaches passes, also when the ref was written by hand (`git update-ref refs/remotes/...`, or `git fetch . <branch>:refs/remotes/<name>/<branch>`) or the commit was pushed to any remote added for it, a folder on the same machine among them. The hook sees such an update, but nothing in it tells it from a fetch or a push that a person cannot also write: `GIT_REFLOG_ACTION` is unset in all three, and `FETCH_HEAD` is a file. Only the CI check of section 6 catches the commit, after a push to the shared remote.
- Whether a pin change was approved: a content pin is written in the same commit as its leaf, so the check shows that they agree, not that the change was approved (the trace of T3 to an approval record is not built).
- An index file outside `modules/tickets/<folder>/README.md` is not read at a commit; rows of the commit kind are not judged at a commit.
- A separator line under an index row whose revision cell is of neither kind and that holds no pin makes that row the header of a table that is not valid: the content rows below it are refused as rows outside a table, whatever their digest, and the rows of the commit kind below it are not read at a commit or in the CI line, nor judged by `--check`; under such a row that holds a malformed pin, `--check` reports the separator line and judges the rows below it, while the commit and the CI line refuse their content rows as rows outside a table (section 2).
- A table written whole inside a fenced code block is read as a table, so a disagreeing content row in it is refused although Markdown shows it as code (section 2).
- `--check` and `--write` without an index argument do not find an index file whose only table has a header line that starts with a byte-order mark, is quoted, or has no `revision` or no `digest` cell; the check of a commit and the CI line refuse its content rows (section 2).
- A line that the readers take for the opening of a fenced code block although Markdown does not, such as one inside an HTML comment or one indented by four spaces or more, hides the lines below it from the guard of a content row outside a table up to the next line that closes it (section 2).
- A line outside a valid table that has a cell `same-commit` but no cell that holds `sha256:` in lower case (its digest cell empty, or `SHA256:`), or whose revision cell is not exactly `same-commit` (another letter case), is not judged at a commit, in the CI line or in `--check` (section 2).
- A push: this reference adds no check at push. `git push --no-verify` skips a pre-push hook.
- A hook of an agent host: refusing an agent's command that carries `--no-verify` or changes the hooks path, or an agent's commit in a clone where the hooks are off. That is the next ticket. It reads `status` (section 5).
- A push into this clone, `git push .` among them, moves a branch without the check, because git looks for the hooks of a push in the repository folder, where the relative path `.githooks` names no file; the guard of an agent's shell command (the next ticket) is where an agent's push into a clone is to be refused.
