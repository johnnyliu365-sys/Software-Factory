# Fixed working-copy slots

A project that uses fixed slots has a fixed, numbered set of working copies. The set is made once, by one command of the project's owner. A seat takes a free slot, works in it and gives it back; giving it back cleans it. When no slot is free, the seat is told who holds each one, and no copy is made. So the number of copies cannot grow with the tickets, and removing them is not left to memory.

One program does this: worktree_slots.py. It is Python 3.11 with the standard library only. Until the release it waits in `doc/handoffs/2026/workflow-governance/release-edits/90/`; the release moves it beside the other gate scripts, `skills/johnny-project-takeover/scripts/`. Its exit codes are those of every gate script: `0` pass, `1` refused or red, `2` tool fault, `3` usage error.

    python worktree_slots.py make    --repo DIR [--count N] [--lock-wait SECONDS]
    python worktree_slots.py take    --repo DIR --holder ID --commit REV [--branch NAME] [--lock-wait SECONDS]
    python worktree_slots.py give    --repo DIR --holder ID [--lock-wait SECONDS]
    python worktree_slots.py reclaim --repo DIR --slot NAME [--holder ID] [--lock-wait SECONDS]
    python worktree_slots.py report  --repo DIR

## 1. The model

- **The clone.** `--repo` is any folder of a clone's work tree, the main worktree or a linked one. The program finds the main worktree as the first entry that `git worktree list --porcelain -z` prints; its folder, as git prints it, is `<top>`. A bare repository is a fault.
- **The slots.** Slot `n` is the linked worktree registered at `<top>/.worktrees/slot-NN`, where `NN` is `n` with two digits, for `n` from 1 to the count. A slot is **present** when git's worktree list has it and does not list it as prunable, its folder exists, neither it nor `.worktrees` is a link, and git run in its folder names this clone's common folder (`git rev-parse --path-format=absolute --git-common-dir`): a clone or another repository at a slot path is not a slot. The count is 1 to 99. The default is 4: one implementation seat, its review, an integration run that needs a work tree, and a second ticket at the same time. `.worktrees/` is the place that `AGENTS.md` P0 already gives an agent's worktrees, and the project ignores it.
- **The mark.** The tracked file `.worktree-slots.json` at the top of the project holds the count. Its bytes are `{"count": N, "schema": 1}` and one line feed. It says that the project uses fixed slots, so a fresh clone and the guard of ticket 89 can tell. `make` writes it and stages it; the project's owner commits it. The program reads the mark, and `make` writes it, at `<top>` only: a mark that stands only in a linked worktree is not read, and `take` then refuses `NOT_MARKED`, whose fix writes the mark at `<top>`.
- **The table of holders.** The file `worktree-slots.json` in git's common folder of the clone (`git rev-parse --git-common-dir`) records each held slot: its holder, since when (UTC, `YYYY-MM-DDTHH:MM:SSZ`), the full id of the commit it was taken at and its branch. Its bytes are `json.dumps(table, indent=2, sort_keys=True)` and one line feed, encoded as UTF-8, where table is `{"schema": 1, "slots": {"slot-NN": {"branch": <name or null>, "commit": "<40 hex>", "holder": "<holder>", "since": "<time>"}}}`. It is written as `worktree-slots.json.tmp` in the same folder and then renamed over the table, so no reader sees half of it. It is state of one clone and is never tracked. A slot it does not list is free; no file is a table that lists no slot. A table that is not of this form is the fault `TABLE_UNREADABLE <table>: <reason>; nothing was changed; the file was written by hand or by another version of this program`.
- **The lock.** `make`, `take`, `give` and `reclaim` (with or without `--holder`) first create the file `worktree-slots.lock` in the same folder, exclusively, and remove it before they return. Its content is one line, `<command> <holder, slot or -> pid=<pid> since=<time>`, such as `take S-1 pid=4120 since=2026-12-24T09:00:00Z`. A command that is killed while it holds the lock leaves the file; the next command waits, then stops with `LOCK_BUSY`, which shows that line. A command that finds the lock waits up to `--lock-wait` seconds (default 30, at most 3600), trying every tenth of a second. So two takes at the same moment run one after the other, and each gets its own slot or its own refusal. A lock still held when the wait runs out is a fault: `LOCK_BUSY <lock>: <its content>; if no worktree_slots.py command is running, remove that file`. `report` reads without the lock.
- **A holder** is a run id: one item matching `[A-Za-z0-9][A-Za-z0-9._-]{0,63}`. A holder holds at most one slot. The program checks that a name matches the table; it does not prove who runs it.
- **A stray copy** is a registered worktree of the clone that is not the main worktree, not a slot from 1 to the count, and not inside the first host's own worktree folder `<top>/.claude/worktrees/`, which `AGENTS.md` P0 recognises (a worktree at that folder itself is a stray). Paths are compared whole, component by component, after normalisation; case is ignored when the program runs on Windows and kept elsewhere. So `.worktrees/slot-1`, `.worktrees/slot-01-old`, a slot number above the count and `.claude/worktrees-old/` are strays.
- **Links.** A slot folder, or the folder `.worktrees`, reached through a symbolic link, a junction or another reparse point is refused (`REPARSE_POINT`), as `AGENTS.md` P0 refuses such a path for every worktree. For `take`, a slot that is a link, or that stands in a `.worktrees` that is a link, is not free.
- **git.** Every git child runs with the program's environment, without the variables that select another repository (`GIT_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE`, `GIT_COMMON_DIR`, `GIT_OBJECT_DIRECTORY`, `GIT_ALTERNATE_OBJECT_DIRECTORIES`, `GIT_NAMESPACE`, `GIT_PREFIX`); every other variable, `GIT_CEILING_DIRECTORIES` among them, is kept. The program sets no git setting. A slot is a worktree of the same clone, so it reads the clone's own settings, `core.autocrlf` among them. Every `git status` that the program reads runs with `--untracked-files=normal`, so a setting of the clone, of the person or of the environment that hides untracked files (`status.showUntrackedFiles`) does not hide them from `give`, `reclaim` or the stray check. The program's git commands run the project's own hooks: a `post-checkout` hook, for one, runs during the `git worktree add` of `make` and the `git switch` of `take` and `give`.

## 2. Lines and exits

A refusal is one or more red lines `<CODE> <subject>: <detail>`, each followed by its detail lines, which start with two spaces, and by one line `fix: <what to do>`. The last line is `<COMMAND> REFUSED (<k>)`, where `<COMMAND>` is the command in capitals and `<k>` the number of red lines; the exit is 1. The detail of each red line is the one its table gives, and so are its detail lines. Every check of a command is made before it changes anything, so a refused command has changed nothing, except where a section says so. A git command that cleans or sets a slot (`reset`, `clean`, `switch`) and exits other than 0 is not a fault: what it leaves in the status read after it, and for a `switch` of the cleaning git's first line on standard error, make the refusal `NOT_CLEANED` (sections 4 and 5). Every line is written to standard output as UTF-8 with LF line ends, whatever the code page of the console.

In a fix line, `<python>` is the absolute path of the interpreter that runs the program and `<program>` the absolute path of the program, both with forward slashes, and `<top>` is as git prints it. A command in a fix line puts each of these in double quotes. A fix line that starts with a quoted path runs as it stands in a POSIX shell and in the Windows command shell; in PowerShell, put `& ` before it. This holds for the fix line of section 8 too.

A fault is exit 2 with the reason on standard error and nothing on standard output: git cannot be started; a folder that is not in a work tree; a bare repository; a git query that fails; `TABLE_UNREADABLE`; `LOCK_BUSY`; any unexpected error. A fault is never a pass.

A usage error is exit 3 with nothing on standard output: no command or an unknown one; an option that is missing, unknown, given twice, without its value or not of its command; an extra argument; a `--repo` that is not a folder; a `--count` that is not a number from 1 to 99; a `--holder` that is not a run id; a `--slot` that is not `slot-NN`; an empty `--commit`; a `--commit` or `--branch` that holds a control character (one of the Unicode category Cc, such as a line break or a tab); a `--lock-wait` that is not one or more digits, with at most one decimal point that digits follow, or is not above 0 and at most 3600, so `1_0`, ` 5 ` and `1e1` are usage errors.

## 3. make

Made once in a clone by the project's owner or the control plane; run again to change the count. No other command adds a slot.

The count is `--count`, else the mark's count, else 4. Before anything changes, `make` refuses:

| Code | When | fix |
| --- | --- | --- |
| `MARK_UNREADABLE .worktree-slots.json` | the mark is not of the form above and no `--count` is given; detail `not a mark of schema 1 with a count from 1 to 99`; given alone | `write it again with "<python>" "<program>" make --repo "<top>" --count <the number of slots>` |
| `NOT_IGNORED .worktrees/` | `git check-ignore --no-index .worktrees/slot-01` says it is not ignored; detail `the folder of the slots is not ignored` | `add the line /.worktrees/ to the project's .gitignore, then run make again` |
| `NO_COMMIT <top>` | the main worktree has no commit; detail `the main worktree has no commit` | `make a first commit, then run make again` |
| `REPARSE_POINT <path>` | `.worktrees` or a slot folder is a link (section 1); detail `reached through a link or junction` | `remove the link and run make again; make creates the folder` |
| `SLOT_PATH_TAKEN <path>` | a slot's path holds a file or folder that is not a worktree registered in this clone, or git's worktree list has the slot, not as prunable, and its folder is not a worktree of this clone (a clone or another repository, section 1); detail `a folder that is not a slot of this clone` | `move the folder away, then run make again` |
| `SLOT_HELD slot-NN` | a slot above the new count is held; detail `held by <holder> since <time>` | `the holder gives it back first: "<python>" "<program>" give --repo "<top>" --holder <holder>` |
| `COMMITS_ON_NO_BRANCH slot-NN` | a slot from 1 to the count is registered, its folder is gone, and `git rev-list --count <head> --not --branches --tags --remotes` is not 0, where `<head>` is the head that git's worktree list prints for it, followed by the commit it was taken at when the table holds it; or a slot above the new count that `make` would remove (git's worktree list has it, also as prunable when its folder is gone, and the table does not hold it) whose head, as that list prints it, has commits on no branch by the same count; detail `<n> commits on no branch, head <head>` | `keep them on a branch: git -C "<top>" branch <name> <head>; then run make again` |

Then, for each slot from 1 to the count, one line: `SLOT slot-NN KEPT` for a slot that is present (section 1); `SLOT slot-NN MADE` for one that is not registered, which `git worktree add --detach <path> HEAD` makes, detached at the main worktree's commit; `SLOT slot-NN REMADE` for a slot registered whose folder was removed by hand, made again with `git worktree add --force --detach`. A slot made or made again is freed, with ` (was held by <holder>)` after its line when the table held it. For each registered `slot-NN` above the count, up to `slot-99`, that the table does not hold, `SLOT slot-NN REMOVED`, by `git worktree remove` without force. Then it writes the mark, stages it with `git add`, and prints `MARK .worktree-slots.json count=<N> staged`; the last line is `SLOTS MADE <N>`, exit 0. A slot that git fails to make or remove (a file held open, for instance) gives, in place of its line, `NOT_DONE slot-NN: <action>: <git's last line>`, where `<action>` is `make`, `remake` or `remove`, with no fix line; the rest is still done, the mark is still written, and the last line is `MAKE INCOMPLETE (<k>)`, exit 1. A slot above the count that git fails to remove stays registered and is then a stray. Run again with the same count, `make` keeps every slot and changes nothing in them. `make` records no holder: a slot that someone works in when `make` runs is free in the table, and the next `take` cleans it, so `make` is run when nobody works in a slot.

## 4. take

    take --repo DIR --holder ID --commit REV [--branch NAME]

Hands the lowest-numbered free slot to `--holder` at the commit `--commit` names. A free slot is one the table does not list and that is present (section 1). Before anything changes, under the lock, it refuses:

| Code | When | fix |
| --- | --- | --- |
| `NOT_MARKED <top>` | the project has no mark; detail `no .worktree-slots.json: the project does not use fixed slots` | `the project's owner runs this once: "<python>" "<program>" make --repo "<top>"` |
| `MARK_UNREADABLE .worktree-slots.json` | the mark cannot be read | as in `make` |
| `STRAY <path>` | a stray copy exists, one line per stray in the order git lists them; detail `a registered worktree that is not a slot`, with `; its folder is gone` when git lists it as prunable and its folder does not exist, or `; its folder is still there and is not a worktree` when git lists it as prunable and its folder exists, else with `; it is locked` when git lists it as locked; for a stray that is neither, the detail lines `<n> changes would be lost`, when `git -C "<path>" status --porcelain` prints `<n>` lines, and `<n> commits on no branch, head <commit>`, when `git -C "<path>" rev-list --count HEAD --not --branches --tags --remotes` is not 0 | `git -C "<top>" worktree remove "<path>"`; when its folder is gone, `git -C "<top>" worktree prune`; when its folder is still there, `move the folder out of the project, then: git -C "<top>" worktree prune`; when it is locked, `git -C "<top>" worktree unlock "<path>"; then run the command again`; when it has detail lines, `keep its work first: commit or remove its changes, and keep its commits on a branch with git -C "<path>" switch -c <name>; then: git -C "<top>" worktree remove "<path>"` |
| `HOLDER_HAS_SLOT <holder>` | the holder already holds a slot; detail `holds slot-NN` | `use slot-NN, or give it back first: "<python>" "<program>" give --repo "<top>" --holder <holder>` |
| `COMMIT_UNKNOWN <rev>` | `git rev-parse --verify "<rev>^{commit}"` finds no commit; detail `names no commit of this clone` | `name a commit of this clone; fetch it first when it is on a remote` |
| `BRANCH_INVALID <name>` | `git check-ref-format --branch <name>` refuses the name, or prints a name other than it (it expands `@{-1}` to the branch checked out before); detail `not a valid branch name` | `name a valid branch` |
| `BRANCH_IN_USE <name>` | the branch exists and a worktree has it checked out; detail `checked out in <path>` | `the holder of that worktree gives it back first, or name another branch`; when that worktree is a slot that the table does not hold, `that worktree is a free slot; detach it: git -C "<path>" switch --detach; then run the command again`, or, when that slot is not present (section 1), the fix line of `SLOT_MISSING` (section 5) |
| `BRANCH_ELSEWHERE <name>` | the branch exists and its tip is not the commit; detail `at <tip>, not <commit>` | `take the slot at the branch's tip, or name a new branch` |
| `NO_FREE_SLOT <top>` | no slot is free and nothing above refused; detail `<N> slots, none free`, then one detail line per slot, `HELD slot-NN <holder> since <time>` for a slot the table holds, else `MISSING slot-NN` | `wait until a holder gives its slot back; for a holder that will not come back: "<python>" "<program>" reclaim --repo "<top>" --slot <slot>` |

`NOT_MARKED` and `MARK_UNREADABLE` are given alone, before the lock. The stray check is the program's own, so the rule that no copy is made beside the slots holds on every host, and not only where a host hook runs.

Then it cleans the slot, in this order: `git reset --hard`, `git clean -fdx`, `git switch --detach --discard-changes <commit>`. Measured by the control plane on its host (git 2.54, about 1,200 tracked files): a switch 0.37 to 0.61 seconds, a reset 0.75, a clean 1.19. So no file of anyone before, tracked, untracked or ignored, is left; settings on single files and a sparse checkout are not cleaned (section 9). When `git status --porcelain --ignored` then prints anything, the switch exits other than 0, or the slot's `HEAD` is not the commit, it refuses `NOT_CLEANED slot-NN: <n> entries could not be removed`, with each entry as a detail line: each line of the status, then git's first line on standard error when the switch exited other than 0 (a rebase in progress in the slot, for one), else `HEAD is <head>, not <commit>` when the `HEAD` is not the commit. The fix is `stop the process that holds these files open, then run the command again; the slot stays free`, or, when the switch exited other than 0, `finish or stop what git names above in "<slot path>", then run the command again; the slot stays free`. The slot stays free, and no branch is made or switched to. Otherwise, with `--branch`, it runs `git switch -c <name>` for a new branch or `git switch <name>` for one at the commit; when the slot is then not on that branch at the commit, it runs `git switch --detach <commit>` and the failure is a fault, and the slot stays free. Then it records the holder and prints

    SLOT slot-NN holder=<holder> commit=<commit> branch=<name or ->
    TAKEN <the slot's path>

exit 0. Without `--branch` the slot is detached, as a review needs; with it, the slot is on that branch at that commit, which is what the bundle runner's `check` asks of a seat's worktree (`spec-bundle.md` section 5.2: `HEAD OK`, `BRANCH OK`, `STATUS CLEAN`).

`take` does not ask what a free slot holds: what someone wrote in a slot without taking it, or what a process still writes in a slot after `give`, is removed by the cleaning.

## 5. give

    give --repo DIR --holder ID

The holder gives its slot back: a seat before it returns, or the control plane for it when it returns. Under the lock, it refuses, and removes nothing:

| Code | When | fix |
| --- | --- | --- |
| `NOT_HOLDER <holder>` | the holder holds no slot; detail `holds no slot` | `see who holds each slot: "<python>" "<program>" report --repo "<top>"` |
| `SLOT_MISSING slot-NN` | the slot is not present (section 1); detail `the slot's folder is gone or is not a worktree of this clone` | `the project's owner runs make again, which makes it again: "<python>" "<program>" make --repo "<top>"`; when the slot's folder still stands, `move the folder out of the project, then the project's owner runs make again, which makes it again: "<python>" "<program>" make --repo "<top>"` |
| `UNCOMMITTED slot-NN` | `git status --porcelain --untracked-files=normal` prints a change of a tracked file or an untracked file; detail `<n> changes would be lost`, then each line of the status | `commit them on a branch, or remove them yourself, in "<slot path>"; then run the command again` |
| `COMMITS_ON_NO_BRANCH slot-NN` | `git rev-list --count HEAD --not --branches --tags --remotes <the commit it was taken at>` is not 0; detail `<n> commits on no branch, head <commit>` | `keep them on a branch: git -C "<slot path>" switch -c <name>; then run the command again` |

Then it detaches the slot (`git switch --detach`), so its branch can be taken in another slot, and removes its ignored files (`git clean -fdX`): caches go, and so do files that the person's own global ignore rules (`core.excludesFile`) match, because git counts them as ignored. It removes no other untracked file: `give` has refused every one above, so one that is there now appeared after that check, written by a hook of the project during the detach or by a process still running, and it stays. When `git status --porcelain --ignored` then prints anything, or the detach exited other than 0 (a rebase in progress, for one), it refuses `NOT_CLEANED slot-NN`, as `take` does: each line of the status, then git's first line on standard error when the detach exited other than 0, with the fix `stop the process that holds these files open, then run the command again; the slot stays held`, or, when the detach exited other than 0, `finish or stop what git names above in "<slot path>", then run the command again; the slot stays held`. Measured on Windows: a file that another process holds open makes `git clean` exit 1 with `warning: failed to remove <file>: Invalid argument`, and the file stays. The slot then stays held by the same holder, with its other files removed. Otherwise the table drops the slot, and the line is `GIVEN slot-NN holder=<holder>`, exit 0.

## 6. reclaim

    reclaim --repo DIR --slot NAME [--holder ID]

For a holder that never comes back. It always first shows what the slot holds:

    SHOW slot-NN holder=<holder> since=<time> commit=<commit taken at> branch=<name or ->
    SHOW head <commit> <branch or detached>
    SHOW <each line of git status --porcelain --ignored>
    SHOW commits on no branch: <n>

or, for a slot that is not present (section 1), `SHOW folder missing` when its folder does not exist and `SHOW folder is not a worktree` when it does, in place of the last three kinds of line. Without `--holder` it changes nothing and its last line is `RECLAIM SHOWN slot-NN: nothing was changed; to take it back from <holder>, run again with --holder <holder>`, exit 1. With `--holder`, the name must be the holder the table shows (`NOT_HOLDER slot-NN: held by <holder>, not <name>`, fix `name the holder that the lines above show: --holder <holder>`); then the checks and the cleaning of `give` apply, with the same codes, and the last line is `RECLAIMED slot-NN from <holder>`, exit 0. Before it shows anything it refuses `NOT_MARKED` and `MARK_UNREADABLE` as `take` does, `SLOT_UNKNOWN slot-NN: the project has <N> slots` for a slot above the count (fix `name a slot from slot-01 to slot-<NN>`, where `<NN>` is the count with two digits), and `SLOT_FREE slot-NN: held by nobody` (fix `see who holds each slot: "<python>" "<program>" report --repo "<top>"`). Work that would be lost is never removed: `reclaim` refuses exactly where `give` refuses.

## 7. report

    report --repo DIR

One line per slot from 1 to the count: `SLOT slot-NN FREE`; `SLOT slot-NN HELD <holder> since <time> commit=<commit> branch=<name or ->`; or `SLOT slot-NN MISSING` for a slot that is not present (section 1), with ` held by <holder> since <time>` when the table holds it, followed by the fix line of `SLOT_MISSING`. Then, for each registered worktree inside the first host's own worktree folder `<top>/.claude/worktrees/`, in the order git lists them, the line `HOST <path>: in the first host's own worktree folder; not a stray`, which does not fail the report, so that a copy the host leaves there is seen. Then a `STRAY` line and its fix line, as in `take`, for each stray copy. The last line is `SLOTS PASS <N>`, exit 0, when there is no stray, or `SLOTS FAIL (<k>)`, exit 1, where `<k>` counts the `STRAY` lines; a project without a readable mark gives its `NOT_MARKED` or `MARK_UNREADABLE` line, the fix line that `take` gives for it, and `SLOTS FAIL (1)`. A missing slot is not a stray and does not fail the report.

What is not found: a stray is a registered worktree. A clone made with `git clone`, or a copy of the folder, is not in the clone's worktree list, inside `.worktrees/` or anywhere else, so the program does not see it. Folders under `.worktrees/` that are not registered worktrees, such as the output folders of seats, are not read and are not touched.

## 8. What the guard of ticket 89 reads from this reference

The guard before a shell command of ticket 89 refuses a seat's command that copies the project. Its revision pins the three statements below as they stand here.

Copying the project is any of these commands: `git clone` whose source is the project's top folder, a folder inside it, its git folder or the address of one of its remotes; `git worktree add` run in any folder of the project; a recursive copy whose source is the project's top folder. A clone of another repository is not copying the project.

A project uses fixed slots when the file `.worktree-slots.json` stands at the top of its work tree or of the main worktree of its clone.

The fix line that a refused seat reads, where `<python>` and `<program>` name the interpreter and worktree_slots.py beside the guard, and `<top>` is the main worktree's folder:

    fix: this project uses fixed working copies; take one instead, and give it back when you are done: "<python>" "<program>" take --repo "<top>" --holder <run id> --commit <commit>

The program's own `git worktree add` is not a seat's command: a hook before a tool call sees the command line it is given, and not what a program that the allowed command starts runs. So `make` is not refused by that guard.

## 9. Not held here

- A copy made outside the clone's worktree list (section 7) is not found.
- A person's own terminal is not stopped: anyone can still run `git worktree add` or `git clone` there.
- The refusal of a seat's copy command before it runs is ticket 89's, in a revision; it is not built here.
- The seats' output folders and their scratch folders are not touched.
- A holder name is not proof of who runs a command.
- A stray is not removed by the program: `take` refuses and `report` fails, each with the command that removes it.
- No program gives a slot back when a seat returns: the control plane runs `give`.
- A free slot is cleaned by `take` whatever it holds (section 4).
- Settings that a holder made on single files of a slot or on which files are checked out there, such as index flags (`git update-index --skip-worktree` or `--assume-unchanged`) and a sparse checkout, are not cleaned by `take` or `give`, and pass to the next holder.
- A hook of the project that writes a file in the work tree when git switches (a `post-checkout` hook, for one) makes every `take` refuse `NOT_CLEANED` in every slot, and `give` refuse `NOT_CLEANED` when that file is not ignored, with the fix line about a process that holds files open, which is then not the cause. The project's owner changes the hook so that it writes no file in the work tree.
