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
- **The slots.** Slot `n` is the linked worktree registered at `<top>/.worktrees/slot-NN`, where `NN` is `n` with two digits, for `n` from 1 to the count. The count is 1 to 99. The default is 4: one implementation seat, its review, an integration run that needs a work tree, and a second ticket at the same time. `.worktrees/` is the place that `AGENTS.md` P0 already gives an agent's worktrees, and the project ignores it.
- **The mark.** The tracked file `.worktree-slots.json` at the top of the project holds the count. Its bytes are `{"count": N, "schema": 1}` and one line feed. It says that the project uses fixed slots, so a fresh clone and the guard of ticket 89 can tell. `make` writes it and stages it; the project's owner commits it.
- **The table of holders.** The file `worktree-slots.json` in git's common folder of the clone (`git rev-parse --git-common-dir`) records each held slot: its holder, since when (UTC, `YYYY-MM-DDTHH:MM:SSZ`), the commit it was taken at and its branch. It is state of one clone and is never tracked. A slot it does not list is free. A table that cannot be read is a fault.
- **The lock.** Every command that changes slots or the table first creates the file `worktree-slots.lock` in the same folder, exclusively, and removes it before it returns. A command that finds the lock waits up to `--lock-wait` seconds (default 30, at most 3600), trying every tenth of a second. So two takes at the same moment run one after the other, and each gets its own slot or its own refusal. A lock still held when the wait runs out is a fault: `LOCK_BUSY <lock>: <its content>; if no worktree_slots.py command is running, remove that file`. `report` reads without the lock.
- **A holder** is a run id: one item matching `[A-Za-z0-9][A-Za-z0-9._-]{0,63}`. A holder holds at most one slot. The program checks that a name matches the table; it does not prove who runs it.
- **A stray copy** is a registered worktree of the clone that is not the main worktree, not a slot from 1 to the count, and not in the first host's own worktree folder `<top>/.claude/worktrees/`, which `AGENTS.md` P0 recognises. Paths are compared whole, component by component, after normalisation (case is ignored where the file system ignores it). So `.worktrees/slot-1`, `.worktrees/slot-01-old`, a slot number above the count and `.claude/worktrees-old/` are strays.
- **Links.** A slot folder, or the folder `.worktrees`, reached through a symbolic link, a junction or another reparse point is refused (`REPARSE_POINT`), as `AGENTS.md` P0 refuses such a path for every worktree.
- **git.** Every git child runs with the program's environment, without the variables that select another repository (`GIT_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE`, `GIT_COMMON_DIR`, `GIT_OBJECT_DIRECTORY`, `GIT_ALTERNATE_OBJECT_DIRECTORIES`, `GIT_NAMESPACE`, `GIT_PREFIX`). The program sets no git setting. A slot is a worktree of the same clone, so it reads the clone's own settings, `core.autocrlf` among them.

## 2. Lines and exits

A refusal is one or more red lines `<CODE> <subject>: <detail>`, each followed by its detail lines, which start with two spaces, and by one line `fix: <what to do>`. The last line is `<COMMAND> REFUSED (<k>)`, where `<COMMAND>` is the command in capitals and `<k>` the number of red lines; the exit is 1. Every check of a command is made before it changes anything, so a refused command has changed nothing, except where a section says so.

In a fix line, `<python>` is the absolute path of the interpreter that runs the program and `<program>` the absolute path of the program, both with forward slashes, and `<top>` is as git prints it. A command in a fix line puts each of these in double quotes.

A fault is exit 2 with the reason on standard error and nothing on standard output: git cannot be started; a folder that is not in a work tree; a bare repository; a git query that fails; a table that cannot be read; `LOCK_BUSY`; any unexpected error. A fault is never a pass.

A usage error is exit 3 with nothing on standard output: no command or an unknown one; an option that is missing, unknown, given twice, without its value or not of its command; an extra argument; a `--repo` that is not a folder; a `--count` that is not a number from 1 to 99; a `--holder` that is not a run id; a `--slot` that is not `slot-NN`; an empty `--commit`; a `--lock-wait` that is not a number above 0 and at most 3600.

## 3. make

Made once in a clone by the project's owner or the control plane; run again to change the count. No other command adds a slot.

The count is `--count`, else the mark's count, else 4. Before anything changes, `make` refuses:

| Code | When | fix |
| --- | --- | --- |
| `MARK_UNREADABLE .worktree-slots.json` | the mark is not of the form above and no `--count` is given | `write it again with "<python>" "<program>" make --repo "<top>" --count <the number of slots>` |
| `NOT_IGNORED .worktrees/` | `git check-ignore --no-index .worktrees/slot-01` says it is not ignored | `add the line /.worktrees/ to the project's .gitignore, then run make again` |
| `NO_COMMIT <top>` | the main worktree has no commit | `make a first commit, then run make again` |
| `REPARSE_POINT <path>` | `.worktrees` or a slot folder is a link (section 1) | `remove the link and run make again; make creates the folder` |
| `SLOT_PATH_TAKEN <path>` | a slot's path holds a file or folder that is not a worktree registered in this clone | `move the folder away, then run make again` |
| `SLOT_HELD slot-NN` | a slot above the new count is held | `the holder gives it back first: "<python>" "<program>" give --repo "<top>" --holder <holder>` |

Then, for each slot from 1 to the count, one line: `SLOT slot-NN KEPT` for a slot that is registered and present; `SLOT slot-NN MADE` for one that `git worktree add --detach <path> HEAD` makes, detached at the main worktree's commit; `SLOT slot-NN REMADE` for a slot registered whose folder was removed by hand, made again with `git worktree add --force --detach`, and freed, with ` (was held by <holder>)` when the table held it. For each free slot above the count, `SLOT slot-NN REMOVED`, by `git worktree remove` without force. Then it writes the mark, stages it with `git add`, and prints `MARK .worktree-slots.json count=<N> staged`; the last line is `SLOTS MADE <N>`, exit 0. A slot that git fails to make or remove (a file held open, for instance) gives `NOT_DONE slot-NN: <action>: <git's last line>`; the rest is still done and the last line is `MAKE INCOMPLETE (<k>)`, exit 1. Run again with the same count, `make` keeps every slot and changes nothing in them.

## 4. take

    take --repo DIR --holder ID --commit REV [--branch NAME]

Hands the lowest-numbered free slot to `--holder` at the commit `--commit` names. A free slot is one the table does not list, registered, present and not a link. Before anything changes, under the lock, it refuses:

| Code | When | fix |
| --- | --- | --- |
| `NOT_MARKED <top>` | the project has no mark; detail `no .worktree-slots.json: the project does not use fixed slots` | `the project's owner runs this once: "<python>" "<program>" make --repo "<top>"` |
| `MARK_UNREADABLE .worktree-slots.json` | the mark cannot be read | as in `make` |
| `STRAY <path>` | a stray copy exists, one line per stray in the order git lists them; detail `a registered worktree that is not a slot`, with `; its folder is gone` when git lists it as prunable | `git -C "<top>" worktree remove "<path>"`, or `git -C "<top>" worktree prune` when its folder is gone |
| `HOLDER_HAS_SLOT <holder>` | the holder already holds a slot; detail `holds slot-NN` | `use slot-NN, or give it back first: "<python>" "<program>" give --repo "<top>" --holder <holder>` |
| `COMMIT_UNKNOWN <rev>` | `git rev-parse --verify "<rev>^{commit}"` finds no commit | `name a commit of this clone; fetch it first when it is on a remote` |
| `BRANCH_INVALID <name>` | `git check-ref-format --branch` refuses the name | `name a valid branch` |
| `BRANCH_IN_USE <name>` | the branch exists and a worktree has it checked out; detail `checked out in <path>` | `the holder of that worktree gives it back first, or name another branch` |
| `BRANCH_ELSEWHERE <name>` | the branch exists and its tip is not the commit; detail `at <tip>, not <commit>` | `take the slot at the branch's tip, or name a new branch` |
| `NO_FREE_SLOT <top>` | no slot is free and nothing above refused; detail `<N> slots, none free`, then one detail line per slot, `HELD slot-NN <holder> since <time>` or `MISSING slot-NN` | `wait until a holder gives its slot back; for a holder that will not come back: "<python>" "<program>" reclaim --repo "<top>" --slot <slot>` |

`NOT_MARKED` and `MARK_UNREADABLE` are given alone, before the lock. The stray check is the program's own, so the rule that no copy is made beside the slots holds on every host, and not only where a host hook runs.

Then it cleans the slot and sets it, in this order: `git reset --hard`, `git clean -fdx`, `git switch --detach --discard-changes <commit>`; with `--branch`, `git switch -c <name>` for a new branch or `git switch <name>` for one at the commit. Measured by the control plane on its host (git 2.54, about 1,200 tracked files): a switch 0.37 to 0.61 seconds, a reset 0.75, a clean 1.19. So no file of anyone before, tracked, untracked or ignored, is left. When `git status --porcelain --ignored` then prints anything, or the slot's `HEAD` is not the commit, it refuses `NOT_CLEANED slot-NN: <n> entries could not be removed`, with each entry as a detail line and the fix `stop the process that holds these files open, then run the command again; the slot stays free`; the slot stays free. Otherwise it records the holder and prints

    SLOT slot-NN holder=<holder> commit=<commit> branch=<name or ->
    TAKEN <the slot's path>

exit 0. Without `--branch` the slot is detached, as a review needs; with it, the slot is on that branch at that commit, which is what the bundle runner's `check` asks of a seat's worktree (`spec-bundle.md` section 5.2: `HEAD OK`, `BRANCH OK`, `STATUS CLEAN`).

## 5. give

    give --repo DIR --holder ID

The holder gives its slot back: a seat before it returns, or the control plane for it when it returns. Under the lock, it refuses, and removes nothing:

| Code | When | fix |
| --- | --- | --- |
| `NOT_HOLDER <holder>` | the holder holds no slot | `see who holds each slot: "<python>" "<program>" report --repo "<top>"` |
| `SLOT_MISSING slot-NN` | the slot's folder is gone or is not a worktree of this clone | `the project's owner runs make again, which makes it again: "<python>" "<program>" make --repo "<top>"` |
| `UNCOMMITTED slot-NN` | `git status --porcelain` prints a change of a tracked file or an untracked file; detail `<n> changes would be lost`, then each line of the status | `commit them on a branch, or remove them yourself, in "<slot path>"; then run the command again` |
| `COMMITS_ON_NO_BRANCH slot-NN` | `git rev-list --count HEAD --not --branches --tags --remotes <the commit it was taken at>` is not 0; detail `<n> commits on no branch, head <commit>` | `keep them on a branch: git -C "<slot path>" switch -c <name>; then run the command again` |

Then it detaches the slot (`git switch --detach`), so its branch can be taken in another slot, and cleans it (`git clean -fdx`): ignored files such as caches go. When `git status --porcelain --ignored` then prints anything, it refuses `NOT_CLEANED slot-NN`, as `take` does, with the fix `stop the process that holds these files open, then run the command again; the slot stays held`. Measured on Windows: a file that another process holds open makes `git clean -fdx` exit 1 with `warning: failed to remove <file>: Invalid argument`, and the file stays. The slot then stays held by the same holder, with its other files removed. Otherwise the table drops the slot, and the line is `GIVEN slot-NN holder=<holder>`, exit 0.

## 6. reclaim

    reclaim --repo DIR --slot NAME [--holder ID]

For a holder that never comes back. It always first shows what the slot holds:

    SHOW slot-NN holder=<holder> since=<time> commit=<commit taken at> branch=<name or ->
    SHOW head <commit> <branch or detached>
    SHOW <each line of git status --porcelain --ignored>
    SHOW commits on no branch: <n>

or `SHOW folder missing` in place of the last three kinds of line. Without `--holder` it changes nothing and its last line is `RECLAIM SHOWN slot-NN: nothing was changed; to take it back from <holder>, run again with --holder <holder>`, exit 1. With `--holder`, the name must be the holder the table shows (`NOT_HOLDER slot-NN: held by <holder>, not <name>`, fix `name the holder that the lines above show: --holder <holder>`); then the checks and the cleaning of `give` apply, with the same codes, and the last line is `RECLAIMED slot-NN from <holder>`, exit 0. It also refuses `NOT_MARKED`, `MARK_UNREADABLE`, `SLOT_UNKNOWN slot-NN` for a slot above the count, and `SLOT_FREE slot-NN: held by nobody`. Work that would be lost is never removed: `reclaim` refuses exactly where `give` refuses.

## 7. report

    report --repo DIR

One line per slot from 1 to the count: `SLOT slot-NN FREE`; `SLOT slot-NN HELD <holder> since <time> commit=<commit> branch=<name or ->`; or `SLOT slot-NN MISSING`, with ` held by <holder> since <time>` when the table holds it, followed by the fix line of `SLOT_MISSING`. Then a `STRAY` line and its fix line, as in `take`, for each stray copy. The last line is `SLOTS PASS <N>`, exit 0, when there is no stray, or `SLOTS FAIL (<k>)`, exit 1, where `<k>` counts the `STRAY` lines; a project without a readable mark gives its `NOT_MARKED` or `MARK_UNREADABLE` line and `SLOTS FAIL (1)`. A missing slot is not a stray and does not fail the report.

What is not found: a stray is a registered worktree. A clone made with `git clone`, or a copy of the folder, is not in the clone's worktree list, inside `.worktrees/` or anywhere else, so the program does not see it. Folders under `.worktrees/` that are not registered worktrees, such as the output folders of seats, are not read and are not touched.

## 8. What the guard of ticket 89 reads from this reference

The guard before a shell command of ticket 89 refuses a seat's command that copies the project. Its revision pins the three statements below as they stand here.

Copying the project is any of these commands: `git clone` whose source is the project's top folder, a folder inside it, its git folder or the address of one of its remotes; `git worktree add` run in any folder of the project; a recursive copy whose source is the project's top folder. A clone of another repository is not copying the project.

A project uses fixed slots when the file `.worktree-slots.json` stands at the top of its work tree or of the main worktree of its clone.

The fix line that a refused seat reads, where `<python>` and `<program>` name the interpreter and worktree_slots.py beside the guard, and `<top>` is the main worktree's folder:

    fix: this project uses fixed working copies; take one instead, and give it back when you are done: "<python>" "<program>" take --repo "<top>" --holder <run id> --commit <commit>

The program's own `git worktree add` is not a seat's command: a hook before a tool call sees the command line it is given, and not what a program that the allowed command starts runs (`REQ-20261120-044`, order item 0am). So `make` is not refused by that guard.

## 9. Not held here

- A copy made outside the clone's worktree list (section 7) is not found.
- A person's own terminal is not stopped: anyone can still run `git worktree add` or `git clone` there.
- The refusal of a seat's copy command before it runs is ticket 89's, in a revision; it is not built here.
- The seats' output folders and their scratch folders are not touched.
- A holder name is not proof of who runs a command.
