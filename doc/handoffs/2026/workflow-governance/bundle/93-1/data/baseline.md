# Baseline and the mark of the last good version

What works is pinned by a program before anything broken is fixed. A project lists the paths a user takes, each as a command, in one file. The owner's own command runs them and writes down what each printed. From then on a program runs them again and refuses a change that makes one of them print something else. The owner's own command also names the last good version with a tag, so that a defect can be answered by going back to it.

One script does this: baseline.py, in the scripts folder of this skill. It is Python 3.11 with the standard library only, with the exit codes of every gate script: `0` pass, `1` red, `2` tool fault, `3` usage error.

    python baseline.py build --repo DIR [--row ID ...]
    python baseline.py check --repo DIR
    python baseline.py mark  --repo DIR
    python baseline.py gate  --repo DIR --commit REV [--all-rows]
    python baseline.py guard --repo DIR

`build` and `mark` are the owner's own commands (section 4). `check` is run by anyone, at any time. `gate` and `guard` are run by a git hook, by CI and before an integration (section 9).

## 1. When it applies

A project has turned this on when the file `doc/baseline.json` is in the tree that is judged: the tree of the commit for `gate`, the tree of `HEAD` for `guard`, the work tree for `build`, `check` and `mark`. In a project without that file, `gate` and `guard` print nothing and exit 0: such a project is refused nothing and told nothing. A commit whose tree holds no `doc/baseline.json` while the tree of a parent holds it removes the file: `gate` judges it as a change of the file (section 8, check 2), so the baseline is turned off only by the owner, in a commit of its own. `build`, `check` and `mark` there print `REFUSED NOT_ON doc/baseline.json is missing: write its rows first (baseline reference, section 2)` and exit 1, because a person asked them.

## 2. The baseline file

`doc/baseline.json` is a file of the project, versioned with it. It is one JSON object, UTF-8 without a byte-order mark. A key given twice, and the constants `NaN`, `Infinity` and `-Infinity`, make it unreadable. It has exactly two keys:

- `schema`: the integer `1`;
- `rows`: a list of at least one row.

A row is an object with these keys and no other:

| Key | Written by | Value |
| --- | --- | --- |
| `id` | a person | a string matching `[a-z0-9][a-z0-9._-]{0,63}`, unique in the file. It never changes and is never given to another row |
| `argv` | a person | a list of strings, the first not empty: the program of one path a user takes and its arguments. It is never a shell string; a path that needs a shell names a script of the project. An item may hold `{python}`, which is replaced, wherever it occurs in the item, by the absolute path of the interpreter that runs baseline.py, written with `/`; no other text of an item is replaced |
| `seconds` | a person | an integer from 1 to 3600: the most seconds the command may take |
| `retired` | a person | optional, `true` or `false` (absent is `false`): a retired row is kept in the file, so its id is never used again, and is not run |
| `expected` | `build` only | optional: absent or `null` while the row is not built; else an object of exactly `exit` (an integer), `lines` (a list of strings) and `sha256` |

`sha256` is the sha256, as 64 lower-case hex digits, of the UTF-8 bytes of `exit=<exit>` and a line feed, followed by each line of `lines` and a line feed. The lines are kept whole, so that a difference can print the old value; the digest makes an expected value that was changed by hand visible (`EDITED`, sections 6 and 8). Anyone who can run a program can also compute a digest: it is not a signature.

A row counts as baseline only when it has an `expected` value, which only the owner's `build` writes. A row without one is `UNBUILT` and is not run by `check` or `gate`.

Anything else is `BASELINE_UNREADABLE doc/baseline.json: <detail>`, a red of every command.

`build` writes the file as `json.dumps(document, ensure_ascii=False, indent=2) + "\n"`, the rows in their order, the keys of a row in the order of the table, `retired` only when it is `true`, `expected` only when the row is built. So a person may write the rows in any layout, and the first `build` rewrites the layout.

## 3. How a row runs

A row runs in the work tree, at its top (`git rev-parse --show-toplevel`), because a path a user takes uses what the project has installed there. It runs as `argv`, without a shell, with an empty standard input, with its standard output and its standard error in one pipe, and with the program's environment less every variable whose name starts with `GIT_` (inside a git hook those name the hook's state, not the project's).

- **Its value** is its exit and its lines. The output has every CR LF and every lone CR turned into LF. It is decoded as UTF-8, each byte that does not decode written as `\xhh`, so output that is not UTF-8 still has one fixed value. Every occurrence of the path of the top, as git prints it and with `\` for `/`, is written `{top}`, so that a clone at another place gives the same value. The text is cut at each LF; an empty last piece is not a line. An exit is the program's exit, or 128 plus the signal number when a signal ended it.
- **A command that runs past `seconds`** is ended, with its children (a process group on POSIX, `taskkill /T /F` on Windows). Its value is `TIMEOUT <seconds>`, which never equals an expected value.
- **A command that cannot start** has the value `NOT_STARTED <reason>`.

**Output that changes from run to run** (a time, a temporary path, an order that is not fixed) cannot be pinned as it stands. `build` runs every row it builds twice, one run after the other; when the two values differ, the row is `UNSTABLE` and nothing is written. The project's author then makes the command print the same thing every time: an option of the program that fixes the time or the order, a path relative to the top, or a small script of the project that runs the command and removes the part that changes. The program removes nothing from the output by itself, apart from the path of the top. A row whose first run is `TIMEOUT` or `NOT_STARTED` is not run a second time. Two runs that agree do not prove that a third agrees: a row that differs from time to time without a change of the code is made stable by its author, or retired.

**What a row is.** A row is a command that a person runs on a checkout of the project, offline, without a server it must start first, a database or a secret, and that writes no file of the work tree. A row that needs the network, a database or a service is not pinned by this program: its value changes with the world and not with the commit. A row prints no secret: its lines are written into a versioned file and printed by `check` and `gate`, in CI too. A row that writes a tracked file makes the next `mark` refuse `DIRTY`. A row runs on every host that runs `gate`, CI included, so its program is named with `{python}` or is a program that every such host has under one name. A path in the form Git Bash prints, `/c/...`, is not the path of the top as git prints it and is not written `{top}`: the row prints a path relative to the top.

## 4. The owner's own command

`build` and `mark` are the owner's own commands. A program sees only its own environment, so this is what it can tell:

- The shell of an agent's tool call carries a variable that marks the host. On the first host it is `CLAUDECODE`, set to `1` (measured). The program reads the variables of the list `AGENT_VARIABLES`, which holds that one name. When one of them is set and not empty, the process runs in an agent's shell.
- Then `build` and `mark` print `REFUSED AGENT_SHELL <command>: the owner's own command; run it in your own terminal` and the line `next: in your own terminal, not an agent's, run: <python> <program> <command> --repo <top>`, where `<python>` is the absolute path of the interpreter that runs baseline.py and `<program>` that of baseline.py, both written with `/`, and `<top>` is the top as git prints it, each in double quotes when it holds a space, and exit 1, with nothing run or written; `gate` refuses a commit that changes `doc/baseline.json` (`BASELINE_BY_AGENT`, section 8); `guard` refuses a change of a mark (`MARK_BY_AGENT`, section 9). git starts its hooks with the environment of the command that started git, so the variable reaches them.
- On the second host no such variable is measured. There the list holds nothing that is set, and an agent's command is taken for the owner's.

What an agent can still do: unset the variable for one command (`env -u CLAUDECODE ...`), or start a program that does; write `doc/baseline.json` or a file under `.git/refs/tags/` by hand; run git with its hooks off; make a ref under `refs/remotes/` by hand; make an annotated tag with the right message itself, which `guard` lets in as it lets in a fetch of the owner's mark (section 9). What still catches it:

- a later `gate` refuses `doc/baseline.json` changed in the same commit as any other path, wherever it runs, CI included (section 8);
- an expected value written by hand without its digest is `EDITED`;
- a mark that `mark` did not make in that form is `MARK_INVALID` (section 7);
- CI runs every row on every push, whatever was skipped on the machine (section 10);
- `check` prints the mark with the time it was made, on its first line, for the owner to read.

None of these can tell a forged value that is complete (an expected value with its correct digest, an annotated tag with the right message) from the owner's. This rule does not claim more.

`gate` judges the shell it runs in, not the shell that made the commit. Run in an agent's shell, it refuses the owner's own commit of `doc/baseline.json` until a remote-tracking ref holds it, at an agent's push, branch, reset or integration of that commit too. So the owner commits that file alone and pushes it, in the owner's own terminal.

## 5. build

    python baseline.py build --repo DIR [--row ID ...]

`--repo` is any folder of the work tree. Without `--row`, every row that is not retired is built; with `--row`, given once per row, only those rows, and every other row keeps its value. It refuses, with nothing run or written, exit 1, in this order, printing only the first kind that applies: `REFUSED AGENT_SHELL build: ...` and its `next:` line (section 4); `REFUSED NOT_ON ...` (section 1); `REFUSED BASELINE_UNREADABLE doc/baseline.json: <detail>`; `REFUSED UNKNOWN_ROW <id>: no row of that id that is not retired`, one line per such `--row`; `REFUSED DIRTY <n>: commit or stash every change but doc/baseline.json first`, where `<n>` counts the tracked paths, other than `doc/baseline.json`, that `git status --porcelain --untracked-files=no` lists. A baseline is built on a committed tree, so that it pins what is committed.

Then it runs each row it builds twice (section 3) and prints, in the order of the file, one line per row and the lines of its values:

| Line | When |
| --- | --- |
| `NEW <id>` then its value with `+` | the row had no expected value |
| `SAME <id>` | the value equals the expected value |
| `CHANGED <id>` then the old value with `-` and the new with `+` | the value differs from the expected value |
| `UNSTABLE <id>` then the first run with `-` and the second with `+` | the two runs differ |
| `TIMEOUT <id>: TIMEOUT <seconds>` | a run went past `seconds` |
| `NOT_STARTED <id>: NOT_STARTED <reason>` | the command could not start |

A value is printed as the line `  <sign> exit=<exit>` and then one line `  <sign> <line>` per line of the value, where `<sign>` is `-` or `+`; a `TIMEOUT` or `NOT_STARTED` value is the one line `  <sign> TIMEOUT <seconds>` or `  <sign> NOT_STARTED <reason>`.

When a row is `UNSTABLE`, `TIMEOUT` or `NOT_STARTED`, nothing is written; the next lines are `BUILD REFUSED (<k>)`, where `<k>` counts those rows, and one fix line for each of these kinds that is present, in this order, exit 1:

    fix: make the command print the same on every run (a fixed time, a sorted order, a relative path), then build again
    fix: raise the seconds of the row, or make its command end sooner
    fix: correct the argv of the row

Otherwise it writes the file when its bytes change (`WROTE doc/baseline.json`) or leaves it (`KEPT doc/baseline.json`), then prints `next: read every NEW and CHANGED row above; commit doc/baseline.json alone and push it, in your own terminal` and `BUILD DONE <n>`, where `<n>` counts the rows built, exit 0. It does not commit.

**Changing a row on purpose.** When a behaviour is meant to change, the owner runs `build --row <id>` for the rows that change, reads each `CHANGED` row with its old and new value, and commits `doc/baseline.json` alone and pushes it, in the owner's own terminal. A row that is no longer a path of the product is retired (`"retired": true`), not removed.

## 6. check

    python baseline.py check --repo DIR

It reads `doc/baseline.json` of the work tree and prints, in this order:

1. one line about the mark (section 7): `MARK last-good/<n> <commit> tagged <time>`, where `<commit>` is the full id and `<time>` the tagger date as `git for-each-ref --format=%(taggerdate:iso-strict)` prints it, or the line of `MARK_MISSING` or `MARK_INVALID` of section 8. A mark line does not change the exit of `check`, is not a red line and gives no fix line;
2. `BASELINE_UNREADABLE doc/baseline.json: <detail>`, when the file cannot be read; then no row is judged, no `RESULT` line is printed, no result is written, and the last lines are `BASELINE FAIL (1 of 0)` and the fix line of `BASELINE_UNREADABLE`;
3. `UNBUILT <id>: not in the baseline until the owner builds it`, for each row that is not retired and has no expected value;
4. for each built row that is not retired, in the order of the file: `EDITED <id>: its expected value does not match its digest; only build writes it`, and the row is not run; else the row runs once, and when its value differs from the expected value, `DIFFERS <id>`, then the expected value with `-` and the value that came with `+`;
5. the line of the result: `RESULT <tree>` when the result was written, else `RESULT NOT_WRITTEN the work tree differs from HEAD`;
6. `BASELINE PASS <n>`, exit 0, or `BASELINE FAIL (<k> of <n>)`, exit 1, where `<n>` counts the built rows that are not retired and `<k>` the red lines, which are the `BASELINE_UNREADABLE`, `EDITED` and `DIFFERS` lines (an `UNBUILT` line is not red); after a fail, one fix line per code present, those of section 8 in its order.

**The result.** When the work tree's tracked files equal `HEAD` (`git status --porcelain --untracked-files=no` lists nothing), `check` writes `<git dir>/baseline-result.json`, where `<git dir>` is `git rev-parse --absolute-git-dir` of the work tree: `json.dumps(document, sort_keys=True) + "\n"`, where document holds `schema` (`1`), `tree` (the id of the tree of `HEAD`), `baseline` (the sha256 of the bytes of `doc/baseline.json`), `verdict` (`PASS` or `FAIL`) and `rows` (`<n>`). It names the tree it was run on. A later `gate` reads it (section 8). It is a file of this clone, never versioned.

## 7. mark

    python baseline.py mark --repo DIR

**The mark** of the last good version is an annotated tag `last-good/<n>`, `<n>` matching `[1-9][0-9]{0,8}`. The mark is the tag of that form with the largest `<n>`. A good version gets a new tag with the next number; a tag of the mark is never moved, because a moved tag that was pushed does not move in the clones that fetched it. The message of the tag is

    last good version

    baseline sha256:<the sha256 of doc/baseline.json at the tagged commit>
    rows <n>

and the mark is valid when the tag is annotated and the digest of its message equals the sha256 of `doc/baseline.json` at the commit it names. The digest of the message is the one line `baseline sha256:<64 lower-case hex>` after its first empty line. A mark that is not valid has one of two details: `not an annotated tag that baseline.py mark makes`, for a lightweight tag or a tag of anything but a commit, and `its baseline digest does not match doc/baseline.json at its commit`, for a message with no such line or more than one, a commit whose tree holds no `doc/baseline.json`, or a digest that differs.

`mark` refuses, with its lines and no tag made, exit 1, in this order: `REFUSED AGENT_SHELL mark: ...`; `REFUSED NOT_ON ...`; `REFUSED BASELINE_UNREADABLE ...`; `REFUSED DIRTY <n>: commit or stash every change first`, for every tracked path that differs from `HEAD`, `doc/baseline.json` included, or when there is no commit; `REFUSED NO_ROWS: no built row; the owner builds first`; and, after running every built row at `HEAD` as `check` does, the `EDITED` and `DIFFERS` lines followed by `REFUSED BASELINE_FAILS (<k> of <n>)`.

Then, when the mark is valid and names `HEAD`, it prints `MARK KEPT last-good/<n> <commit>`, exit 0. Else it makes the tag `last-good/<m>` at `HEAD` with `git tag -a`, where `<m>` is one more than the largest number of a tag of that form, or `1`, and prints `MARK SET last-good/<m> <commit>` and `next: push the mark yourself: git push origin last-good/<m>`, exit 0. It does not push.

A clone that does not hold the mark (one made without tags, or a CI checkout) meets `MARK_MISSING` at every `gate` (section 8); its fix line says how to fetch the marks.

## 8. gate

    python baseline.py gate --repo DIR --commit REV [--all-rows]

It judges the commit `REV` (`git rev-parse --verify REV^{commit}`). Its parents are the `parent` lines of the commit object; a parent that the clone does not hold, as in a shallow clone, is a fault (section 11) and is never read as no parent. Every git query of the program runs with `--no-replace-objects`, so a replace ref does not change what is judged. When the tree of `REV` holds no `doc/baseline.json` and no tree of a parent holds it, it prints nothing and exits 0 (section 1). When the tree of `REV` holds none and a tree of a parent holds it, `REV` removes the file: only check 2 is made, and with no red the line is `GATE PASS 0`. Otherwise it makes these checks, in this order:

1. The file is read from the tree of `REV`: `BASELINE_UNREADABLE doc/baseline.json: <detail>`; then no row is judged.
2. **The baseline alone.** `REV` changes `doc/baseline.json` when its entry for that path (a blob, or none) differs from the entry of every parent, or `REV` has no parent. Then: a merge commit gives `BASELINE_WITH_OTHER_PATHS <commit>: a merge; doc/baseline.json changes only in a commit of its own`; a commit whose diff against its parent, or whose tree when it has no parent, holds another path gives `BASELINE_WITH_OTHER_PATHS <commit>: <k> other paths`, where `<k>` counts the other paths of `git diff --name-only --no-renames`, or the other files of `git ls-tree -r` for a commit with no parent; `<commit>` is the full id. And when the process runs in an agent's shell (section 4) and no ref under `refs/remotes/` contains `REV` gives `BASELINE_BY_AGENT <commit>: doc/baseline.json changes in an agent's shell`. A commit that a remote-tracking ref already holds was made elsewhere and fetched, so an agent's pull of the owner's commit is not refused.
3. `EDITED <id>: ...` for each built row that is not retired whose digest does not match (section 2).
4. **The mark**, except in a commit that changes only `doc/baseline.json`, which is how the first baseline is committed before there is a mark: no tag of the mark gives `MARK_MISSING no tag last-good/<n>: the owner names the last good version; no agent guesses it`, with `<n>` written as these three characters; a mark that is not valid (section 7) gives `MARK_INVALID last-good/<n>: <detail>`.
5. **The rows**, when the file is readable and no row is `EDITED`. The rows are the built rows that are not retired; with none, nothing is run. Without `--all-rows` they are run only when the sum of their `seconds` is at most 5; else the line `ROWS DEFERRED <sum> seconds, above 5: they run with --all-rows at the push, in CI and before the integration` is printed and nothing is refused for the rows. When they are to be judged: a result (section 6) that names the tree of `REV`, the sha256 of the blob of `doc/baseline.json` in it, and `PASS` gives the line `ROWS FROM RESULT <tree>`, and the rows are not run again; else, when the work tree's tracked files differ from `REV` (`git diff --quiet REV --` exits 1), `--all-rows` gives `ROWS_NOT_RUN <commit>: the work tree is not this commit` and the commit without it gives `ROWS DEFERRED the work tree is not this commit`; else every row runs once in the work tree, each that differs gives `DIFFERS <id>` and its two values as in `check`, and the result is written for the tree of `REV`.

The red lines are those of the codes below. With none, it prints the other lines and then `GATE PASS <n>`, where `<n>` counts the rows run or taken from a result, exit 0. With a red, it prints `GATE REFUSED (<k>)`, where `<k>` counts the red lines, then every line of the checks in their order, then one fix line for each code present, in the order of this table, exit 1:

| Code | Fix line |
| --- | --- |
| `BASELINE_UNREADABLE` | `fix: correct doc/baseline.json by its form (baseline reference, section 2); the owner commits it alone` |
| `BASELINE_WITH_OTHER_PATHS` | `fix: commit doc/baseline.json alone; commit the other paths in a commit of their own` |
| `BASELINE_BY_AGENT` | `fix: an agent does not change the baseline; restore doc/baseline.json and ask the owner to run baseline.py build in the owner's own terminal` |
| `EDITED` | `fix: an expected value is written only by baseline.py build; restore doc/baseline.json from the last commit that build wrote` |
| `MARK_MISSING` | `fix: fetch the marks with git fetch origin "refs/tags/last-good/*:refs/tags/last-good/*"; when there is none, the owner names the last good version with baseline.py mark; no agent guesses it` |
| `MARK_INVALID` | `fix: the owner deletes that tag and names the last good version again with baseline.py mark` |
| `DIFFERS` | `fix: change the code until the row prints what it printed before; when the change of the row is meant, the owner runs baseline.py build --row <id> and commits doc/baseline.json alone` (with `<id>` written as these four characters) |
| `ROWS_NOT_RUN` | `fix: check out the commit with a clean work tree, run baseline.py check, then push again` |

**Why 5 seconds.** A commit is made many times a day, and a refusal must come before the branch moves. A baseline whose declared seconds add up to at most 5 is run at every commit; a longer one is run at the push, in CI and before the integration, with `--all-rows`, where its time is paid once per push and never skipped. The program's own cost, without the rows, is a few git processes.

**What the result can hold.** A result is a file of the clone: it says that the rows passed on that tree in this clone, and it is used only to avoid running them twice. An agent can write one by hand. CI never has one, because its clone is new, so CI runs the rows every time (section 10).

## 9. guard

    python baseline.py guard --repo DIR

It reads its standard input as the lines that git gives the reference-transaction hook, `<old value> <new value> <ref name>`, one per line: three fields, none empty, separated by single spaces, one CR at the end of a line removed, empty lines skipped. A line of another form is a fault, and every line is read before anything else is looked at. When the tree of `HEAD` holds no `doc/baseline.json` it prints nothing and exits 0.

A line is about a mark when its ref name starts with `refs/tags/last-good/`. Its kind is read against the ref's value in the clone at that moment (`git rev-parse --verify --quiet <ref>`), because git gives zeros as the old value of a deletion and of a forced update: a new value of zeros is a deletion when the ref exists, and nothing when it does not; else a new value equal to the old value or to the ref's value is nothing; else it is a move when the ref exists and a creation when it does not. The judged lines are the deletions, the moves and the creations.

When the process runs in an agent's shell (section 4), every judged deletion and move is refused, and a creation is refused unless its new value is a valid mark (section 7: an annotated tag of a commit whose message's digest equals the sha256 of `doc/baseline.json` at that commit); so an agent's fetch of the owner's pushed mark comes in, and its own lightweight or hand-made tag does not. With a refused line it prints `GUARD REFUSED (<k>)`, where `<k>` counts the refused lines, one line `MARK_BY_AGENT <ref>: an agent does not set, move or delete the mark` per refused line, and `fix: only the owner sets the mark, with baseline.py mark in the owner's own terminal`, exit 1. Otherwise it prints `GUARD PASS <n>`, where `<n>` counts the judged lines, exit 0.

## 10. Where it runs

The program is bound to events, not to one tool, so a slow baseline is never a reason to skip it:

- **At a commit**, the project's git hook that runs before a branch moves runs `gate --commit <new value>` for each branch that moves to a commit, and `guard` with its own lines when one of them names a ref under `refs/tags/last-good/`, in the state `prepared`; it starts neither for a transaction that names no such branch or ref, because git 2.54 runs the state `prepared` twice in one commit and each start of the program costs a Python and a few git processes. An exit other than 0 refuses the update. The rows run there only within 5 seconds and only when the work tree is the commit: a commit made with a change left unstaged defers them, and a hook's output is shown only on a refusal, so nobody sees the deferral; `--all-rows` at the push and in CI runs them. Until a project's hook runs these commands, `gate` and `guard` refuse nothing on the machine; the binding is the project hooks' (section 12).
- **At a push and before an integration**, `gate --commit <tip> --all-rows`.
- **In CI**, on the commit it tests, in a checkout that holds that commit and its parent (a depth of 2 is enough), after the project's own setup, with these two command lines:

        git fetch --depth=2 origin "+refs/tags/last-good/*:refs/tags/last-good/*"
        python baseline.py gate --repo . --commit HEAD --all-rows

  where `baseline.py` is the project's own copy. A depth of 1 for the marks would cut the parent of a marked tip, which `gate` refuses as a fault. A red or a fault fails the job. Any CI that runs these command lines works the same way; the project's owner adds them.
- **On demand**, `check`.

## 11. Faults and usage

Exit 2, the reason on standard error and nothing on standard output: `--repo` is not in a git work tree; `REV` names no commit; a parent of `REV` is not in the clone; a line of `guard` of another form; git cannot be started or a git query fails; a file cannot be read or written; any unexpected error. A fault is never a pass or a red. Nothing is printed before every line of the command is decided, so a fault leaves standard output empty.

Exit 3, nothing on standard output: no command or an unknown one; `--repo` missing, given twice or without a value, or not a directory; `--row` outside `build` or without a value; `--commit` outside `gate`, missing in `gate`, given twice or without a value; `--all-rows` outside `gate` or given twice; an unknown option or an extra argument.

## 12. Not held here

- The binding at the project's git hooks and the project's copy of the program: they are the project hooks' (project-hooks.md).
- A path that nobody listed is not in the baseline.
- A row whose output changes from run to run cannot be pinned as it stands (section 3).
- What an agent can still do to go round the owner's own command (section 4); on the second host, nothing tells an agent's command from the owner's; a valid mark that an agent made itself passes `guard` as a fetched mark does (section 9).
- A mark set, moved or deleted on the remote: a push of a tag is not seen by the hook of this clone; protecting the tags of the remote is the owner's.
- The search for the first bad version, the roll-back to the mark and the report of a defect.
