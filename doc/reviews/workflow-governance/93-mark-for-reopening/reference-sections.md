# The mark's part of the reference, kept for the reopening of ticket 93

Plain text, not a bundle, not installed anywhere. Every block below is copied byte for byte from `data/baseline.md` of bundle `93-1` as it stood after the exact fixes of the rule-only review RR93-1 (sha256 `cd42bc7210eed00d0c8c66e7eb7e3148c79cb5ac5e3ddc741098b74c874a899e`, at `f6c02d9882511c8485118faead7349632cab53af`). The heading of each part says where it stood and what revision02 of the reference holds there instead. The reopening writes these parts back; it renumbers nothing, because revision02 kept the numbers of the sections (sections 7 and 9 hold one paragraph each that says the mark and `guard` are not in that revision).

## A. The title, the opening and the commands (before section 1)

Revision02: the title is "Baseline of the paths a user takes"; the last sentence of the opening says that the mark and its commands are held in sections 7 and 9; the commands are `build`, `check` and `gate`; the line after them reads "`build` is the owner's own command (section 4). `check` is run by anyone, at any time. `gate` is run by a git hook, by CI and before an integration (section 10)." The draft wrote "(section 9)" there, which names `guard`; revision02 names section 10, "Where it runs", and the reopening should keep that.

````text
# Baseline and the mark of the last good version

What works is pinned by a program before anything broken is fixed. A project lists the paths a user takes, each as a command, in one file. The owner's own command runs them and writes down what each printed. From then on a program runs them again and refuses a change that makes one of them print something else. The owner's own command also names the last good version with a tag, so that a defect can be answered by going back to it.

One script does this: baseline.py, in the scripts folder of this skill. It is Python 3.11 with the standard library only, with the exit codes of every gate script: `0` pass, `1` red, `2` tool fault, `3` usage error.

    python baseline.py build --repo DIR [--row ID ...]
    python baseline.py check --repo DIR
    python baseline.py mark  --repo DIR
    python baseline.py gate  --repo DIR --commit REV [--all-rows]
    python baseline.py guard --repo DIR

`build` and `mark` are the owner's own commands (section 4). `check` is run by anyone, at any time. `gate` and `guard` are run by a git hook, by CI and before an integration (section 9).
````

## B. Section 1, its paragraph

Revision02: the tree of `HEAD` for `guard` is gone, `gate` alone prints nothing, and `build` and `check` print `NOT_ON`.

````text
A project has turned this on when the file `doc/baseline.json` is in the tree that is judged: the tree of the commit for `gate`, the tree of `HEAD` for `guard`, the work tree for `build`, `check` and `mark`. In a project without that file, `gate` and `guard` print nothing and exit 0: such a project is refused nothing and told nothing. A commit whose tree holds no `doc/baseline.json` while the tree of a parent holds it removes the file: `gate` judges it as a change of the file (section 8, check 2), so the baseline is turned off only by the owner, in a commit of its own. `build`, `check` and `mark` there print `REFUSED NOT_ON doc/baseline.json is missing: write its rows first (baseline reference, section 2)` and exit 1, because a person asked them.
````

## C. Section 3, the paragraph "What a row is"

Revision02 dropped one sentence of it: "A row that writes a tracked file makes the next `mark` refuse `DIRTY`."

````text
**What a row is.** A row is a command that a person runs on a checkout of the project, offline, without a server it must start first, a database or a secret, and that writes no file of the work tree. A row that needs the network, a database or a service is not pinned by this program: its value changes with the world and not with the commit. A row prints no secret: its lines are written into a versioned file and printed by `check` and `gate`, in CI too. A row that writes a tracked file makes the next `mark` refuse `DIRTY`. A row runs on every host that runs `gate`, CI included, so its program is named with `{python}` or is a program that every such host has under one name. A path in the form Git Bash prints, `/c/...`, is not the path of the top as git prints it and is not written `{top}`: the row prints a path relative to the top.
````

## D. Section 4, whole

Revision02 holds the parts of `build` and `BASELINE_BY_AGENT` only: `build` is the owner's own command; the refusal names `<command>` as `build`; the clause on `guard` and `MARK_BY_AGENT`, the tag file under `.git/refs/tags/`, the agent's own annotated tag, `MARK_INVALID` and the mark on the first line of `check` are gone; the last paragraph (the shell that `gate` judges) stands.

````text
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
````

## E. Section 6, line 1 of the list

Revision02: the list starts at the line `BASELINE_UNREADABLE`, and the items are numbered 1 to 5.

````text
1. one line about the mark (section 7): `MARK last-good/<n> <commit> tagged <time>`, where `<commit>` is the full id and `<time>` the tagger date as `git for-each-ref --format=%(taggerdate:iso-strict)` prints it, or the line of `MARK_MISSING` or `MARK_INVALID` of section 8. A mark line does not change the exit of `check`, is not a red line and gives no fix line;
````

## F. Section 7, whole

Revision02: the heading "## 7. The mark (not in this revision)" and one paragraph: the mark, `mark`, and the line of `check` and the check of `gate` that read it are not in that revision; `mark` is an unknown command (section 11); nothing reads or writes a tag.

````text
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
````

## G. Section 8, check 4 and two rows of the table of codes

Revision02: the checks are 1 to 4, the rows being check 4 (its text unchanged); the table has six codes. The reopening puts check 4 back before the rows, which become check 5 again, and the two rows between `EDITED` and `DIFFERS`.

````text
4. **The mark**, except in a commit that changes only `doc/baseline.json`, which is how the first baseline is committed before there is a mark: no tag of the mark gives `MARK_MISSING no tag last-good/<n>: the owner names the last good version; no agent guesses it`, with `<n>` written as these three characters; a mark that is not valid (section 7) gives `MARK_INVALID last-good/<n>: <detail>`.
````

````text
| `MARK_MISSING` | `fix: fetch the marks with git fetch origin "refs/tags/last-good/*:refs/tags/last-good/*"; when there is none, the owner names the last good version with baseline.py mark; no agent guesses it` |
| `MARK_INVALID` | `fix: the owner deletes that tag and names the last good version again with baseline.py mark` |
````

The rows' check as it stood, numbered 5:

````text
5. **The rows**, when the file is readable and no row is `EDITED`. The rows are the built rows that are not retired; with none, nothing is run. Without `--all-rows` they are run only when the sum of their `seconds` is at most 5; else the line `ROWS DEFERRED <sum> seconds, above 5: they run with --all-rows at the push, in CI and before the integration` is printed and nothing is refused for the rows. When they are to be judged: a result (section 6) that names the tree of `REV`, the sha256 of the blob of `doc/baseline.json` in it, and `PASS` gives the line `ROWS FROM RESULT <tree>`, and the rows are not run again; else, when the work tree's tracked files differ from `REV` (`git diff --quiet REV --` exits 1), `--all-rows` gives `ROWS_NOT_RUN <commit>: the work tree is not this commit` and the commit without it gives `ROWS DEFERRED the work tree is not this commit`; else every row runs once in the work tree, each that differs gives `DIFFERS <id>` and its two values as in `check`, and the result is written for the tree of `REV`.
````

## H. Section 9, whole

Revision02: the heading "## 9. guard (not in this revision)" and one paragraph that says `guard` is an unknown command (section 11).

````text
## 9. guard

    python baseline.py guard --repo DIR

It reads its standard input as the lines that git gives the reference-transaction hook, `<old value> <new value> <ref name>`, one per line: three fields, none empty, separated by single spaces, one CR at the end of a line removed, empty lines skipped. A line of another form is a fault, and every line is read before anything else is looked at. When the tree of `HEAD` holds no `doc/baseline.json` it prints nothing and exits 0.

A line is about a mark when its ref name starts with `refs/tags/last-good/`. Its kind is read against the ref's value in the clone at that moment (`git rev-parse --verify --quiet <ref>`), because git gives zeros as the old value of a deletion and of a forced update: a new value of zeros is a deletion when the ref exists, and nothing when it does not; else a new value equal to the old value or to the ref's value is nothing; else it is a move when the ref exists and a creation when it does not. The judged lines are the deletions, the moves and the creations.

When the process runs in an agent's shell (section 4), every judged deletion and move is refused, and a creation is refused unless its new value is a valid mark (section 7: an annotated tag of a commit whose message's digest equals the sha256 of `doc/baseline.json` at that commit); so an agent's fetch of the owner's pushed mark comes in, and its own lightweight or hand-made tag does not. With a refused line it prints `GUARD REFUSED (<k>)`, where `<k>` counts the refused lines, one line `MARK_BY_AGENT <ref>: an agent does not set, move or delete the mark` per refused line, and `fix: only the owner sets the mark, with baseline.py mark in the owner's own terminal`, exit 1. Otherwise it prints `GUARD PASS <n>`, where `<n>` counts the judged lines, exit 0.
````

## I. Section 10, the bullets "At a commit" and "In CI"

Revision02: the hook runs `gate` only; the CI lines are the one command line of `gate`, after a checkout of depth 2; the fetch of the marks and its depth are gone.

````text
- **At a commit**, the project's git hook that runs before a branch moves runs `gate --commit <new value>` for each branch that moves to a commit, and `guard` with its own lines when one of them names a ref under `refs/tags/last-good/`, in the state `prepared`; it starts neither for a transaction that names no such branch or ref, because git 2.54 runs the state `prepared` twice in one commit and each start of the program costs a Python and a few git processes. An exit other than 0 refuses the update. The rows run there only within 5 seconds and only when the work tree is the commit: a commit made with a change left unstaged defers them, and a hook's output is shown only on a refusal, so nobody sees the deferral; `--all-rows` at the push and in CI runs them. Until a project's hook runs these commands, `gate` and `guard` refuse nothing on the machine; the binding is the project hooks' (section 12).
````

````text
- **In CI**, on the commit it tests, in a checkout that holds that commit and its parent (a depth of 2 is enough), after the project's own setup, with these two command lines:

        git fetch --depth=2 origin "+refs/tags/last-good/*:refs/tags/last-good/*"
        python baseline.py gate --repo . --commit HEAD --all-rows

  where `baseline.py` is the project's own copy. A depth of 1 for the marks would cut the parent of a marked tip, which `gate` refuses as a fault. A red or a fault fails the job. Any CI that runs these command lines works the same way; the project's owner adds them.
````

## J. Section 11, the faults

Revision02 dropped "a line of `guard` of another form" from the list of exit 2.

````text
Exit 2, the reason on standard error and nothing on standard output: `--repo` is not in a git work tree; `REV` names no commit; a parent of `REV` is not in the clone; a line of `guard` of another form; git cannot be started or a git query fails; a file cannot be read or written; any unexpected error. A fault is never a pass or a red. Nothing is printed before every line of the command is decided, so a fault leaves standard output empty.
````

## K. Section 12, two items

Revision02: the first item ends after "nothing tells an agent's command from the owner's"; the second is gone; a new item reads "The mark of the last good version, `mark` and `guard` (sections 7 and 9)", which the reopening removes.

````text
- What an agent can still do to go round the owner's own command (section 4); on the second host, nothing tells an agent's command from the owner's; a valid mark that an agent made itself passes `guard` as a fetched mark does (section 9).
````

````text
- A mark set, moved or deleted on the remote: a push of a tag is not seen by the hook of this clone; protecting the tags of the remote is the owner's.
````
