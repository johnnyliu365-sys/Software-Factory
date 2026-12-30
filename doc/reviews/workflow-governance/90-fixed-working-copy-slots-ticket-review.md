# Ticket 90 — rule-only review before dispatch

Ticket: `modules/tickets/workflow-governance/90-fixed-working-copy-slots.md`, with its bundle `doc/handoffs/2026/workflow-governance/bundle/90-1/`. Process tier: strict. A rule-only review is outside the `CodeReview.md` §5 count. Under the strict tier, the next revision applies the reviewer's exact fixes, and there is no third round (L-19).

## Revision01: the draft and bundle `90-1` (2026-12-24)

Ticket 90 joins the hook work on the owner's instruction of 2026-12-24 (`REQ-20261120-044`, order item 0an): a project's working copies are a fixed, numbered set, made once and used again; a seat takes a slot and gives it back, and no new copy is made. The refusal of a seat's copy command before it runs is a later revision of ticket 89, which reads three statements of this ticket's reference.

Before the draft the control plane measured on this host (order item 0ad): making a worktree 0.96 s, using one again (switch, reset, clean) about 2.5 s, removing one 1.10 s.

A ticket-drafting seat (run `D90-1`, profile `ticket-review`, effort `high`) wrote revision01 of the leaf and bundle `90-1` from a brief of the control plane (not tracked), against `4cb780e7ae159119ee66ad46a328bffdae0177d3`. It worked in one working copy that the control plane made for it and made none itself. The control plane copied the fifteen files in unchanged: the leaf, the manifest (sha256 `d295001afec63357c71efe3b024163f9becba5599871dc900ae3e30031ee08eb`, `base` and `branch` `<AT_DISPATCH>`), the reference `worktree-slots.md`, four kept edits (old and new text each) and four test files.

### What the control plane checked of the draft

The fifteen files hold no CR byte and end in a line break, and none stood in the checkout before. Each of the eight entries of `owner_words` names a row that occurs once as a first cell in the requirement file, and its quotation occurs in that row. The digest of each `tests` and `data` entry is that of its file. No file holds a name the repository must not hold. Looked at, not taken from the seat's statement: the seat's working copy printed nothing for `git status --porcelain --ignored` and stood at the commit above; its scratch folder was empty; `git worktree list` showed the checkout and that one copy; no process of the run was left. The control plane did not run the acceptance tests or the red rule; the rule-only review does.

### What the drafting seat reports

- **The shape.** A new ticket: no ticket declares a feature for slots. The rule files it changes are paths of earlier tickets and are not written; their new text waits as four kept edits (one in `AGENTS.md`, three in `implementation-authority.md`). An edit of the seat instruction was dropped, because it would reopen ticket 83 and the slots need none.
- **The model.** Slots at `<top>/.worktrees/slot-NN`, default four; a tracked mark `.worktree-slots.json` at the project's top; the table of holders in git's common folder, not tracked; an exclusive lock file for every command that changes slots.
- **make** adds, keeps, remakes or removes slots to reach the count and stages the mark; **take** hands the lowest free slot to a holder at a commit, cleaned (`reset --hard`, `clean -fdx`, a detached switch, then a branch when named), and refuses with no free slot, a stray registered worktree, an unknown commit or a branch in use; **give** refuses to remove uncommitted changes, untracked files and commits on no branch, then detaches and cleans; **reclaim** shows first and acts only when the holder is named; **report** lists slots and strays and fails on a stray.
- **Probes** in the working copy: the base runner's `red`, `46 failed`, `RED VALID`; with a throwaway prototype `46 passed`; nine of the 28 mutations applied and each turned its case red; `mypy --strict` clean for Windows and for linux; `LOOKUP PASS 3` (tickets 18, 65 and 66); the lint passes once base and branch are filled in a copy. Not run: the branch of one test that only another platform takes.
- **Measured by the seat** in scratch repositories: a file held open makes `git clean -fdx` exit 1 and leaves the file; `git worktree remove` then leaves the folder; a branch checked out in another worktree cannot be switched to.
- These are the seat's statements; the rule-only review repeats what it needs.

### Choices of the drafting seat where no rule decided

The default of four slots; that `give` treats an untracked file as work and refuses; that `reclaim` is two steps; that a missing slot does not fail `report`; that a lock still held after the wait is a fault; that the mark stands at the project's top and not beside ticket 88's mark.

### What rests on the brief

The default of four and its reason; the control plane's side of the residue rule in one sentence; what counts as copying the project (it agrees with order item 0an (6)); the exemption of the first host's own worktree folder; the measured times; the slot names.

### Open with the owner

Nothing must be answered before the dispatch. The read-back shows the two defaults whose change would change pinned bytes: four slots, and that giving back refuses untracked files.

### Token use of the drafting

| Seat | Calls | Processed | Output | Expectation (`ticket-review`) |
| --- | --- | --- | --- | --- |
| `D90-1` | 75 | 16315280 | 167081 | processed 23000000, output 110000: output over |

## Revision01 (commit `8e00f343`), independent `ticket-review` seat

Run `RR90-1`, profile `ticket-review`, effort `high`, in the working copy `.worktrees/slot-01` detached at `87101ca69a66ce620bc1cb040eab8374fc56c0fc`. Python 3.11.9, pytest 9.1.1, mypy 2.3.0, git 2.54.0.windows.1, Git Bash on Windows. Every probe ran in a scratch repository made with `git init`, with an empty global git configuration and `GIT_CONFIG_NOSYSTEM=1`. The captures named below are in `.worktrees/90-rr-out/`.

**Verdict: `CHANGES_REQUESTED`.** Two high findings: the reference does not state four detail texts that the tests pin, and one test contradicts the reference's rule on detail lines. So a seat that implements the reference cannot pass five cases. Five medium findings are fix lines and refusals that do not end the refusal, or lose commits, and two steps of the leaf that do not work as written. All fixes are exact below. No question for the owner.

**Section 8 of the reference (for the seat that drafts ticket 89's revision).** One sentence of section 8 changes; nothing that ticket 89 pins changes. The three statements that `test_the_reference_states_what_the_guard_of_ticket_89_reads` pins (what counts as copying the project, when a project uses fixed slots, and the fix line), the mark's name `.worktree-slots.json` and its bytes `{"count": N, "schema": 1}` and one line feed, and the program's name `worktree_slots.py` do not change by one byte. The bytes that change: in the sentence "The program's own `git worktree add` is not a seat's command: ...", the text " (`REQ-20261120-044`, order item 0am)" is removed (S90R1-08). Section 2 gains a sentence on PowerShell that names the fix line of section 8, without changing that line (S90R1-11).

### Found correct

- **The leaf against the template.** Every field of the table is there and filled; the 狀態 row is `PLANNED` with no digest, as a ticket never dispatched; the `johnny-boundary`, `johnny-ownership` and `johnny-ownership-lookup` blocks are there; `Process tier: strict.` is the first line of 使用者拍板與可觀察結果; the role assignment, the N/A reason of the frontend section, the TDD design, the defect table, the completion section, the SOP and the write-back are there. The defect table's row 1 does not name the template's seven boundaries (S90R1-15).
- **The tier.** Strict is right: the ticket adds a program that refuses a seat's `take`, and holds kept edits of `AGENTS.md` and `implementation-authority.md`.
- **The lint.** The draft as committed printed `BAD_VALUE base`, `BAD_VALUE branch` and `LINT FAIL (2)`, exit 1. A copy with `base` `87101ca69a66ce620bc1cb040eab8374fc56c0fc` and `branch` `cp/wave3-90-slots` printed `LINT PASS`, exit 0. With `--ticket` it printed `STATE_DIGEST` (no digest on the row before the dispatch), as expected (`RR90-1_lint.txt`).
- **The owner's words.** Each of the eight quotations of `owner_words` occurs in the row that its `row` names, and that row occurs once as a first cell in `REQ-20261120-044.md` (line 244). The digests of the four `tests` and nine `data` entries are those of their files.
- **Ownership and cut.** `ticket_ownership.py lookup` printed `CANDIDATE` for tickets 18, 65 and 66 and `LOOKUP PASS 3`; `map --check` printed `MAP OK 284` (`RR90-1_lookup.txt`). By `ticket-ownership.md` sections 3 and 4 no leaf declares a feature of slots, a slot command or a stray check, and the earlier tickets whose boundary names `AGENTS.md` or `implementation-authority.md` declare no feature but ticket 86's release; so a new ticket is right, and the rule sentences as kept edits leave every earlier ticket closed. One closure: the four commands share one table and one lock and are proved together (`ticket-decomposition.md`).
- **The kept edits.** Each old text occurs once in its target at `87101ca6`; the four apply together in manifest order; each new text occurs once after all four; each new text says what decision 7 says. No CR byte; every file ends in a line break.
- **Red at the base.** The base runner's `red` on the filled copy printed `46 failed`, `RED VALID`, exit 0; each case failed with `AssertionError: the file does not exist` (`RR90-1_red.txt`).
- **The mutations.** Each of the 28 is possible and turns its named case red for the reason its sentence gives; I read every one against its test. M24 changes the reference, a data file, which `mutate` allows (spec-bundle.md 5.9). I applied twelve of them to my prototype (M01, M04, M06, M07, M08, M11, M14, M15, M16, M18, M21, M28), none of them among the nine the drafting seat applied, and the three I added (M29 to M31): all fifteen turned their case red (`RR90-1_mutations.txt`).
- **The gate scripts with a slot as the worktree** (decision 8). In my slot, the runner's `check` ran and printed its five lines (`HEAD OK`, `BRANCH MISMATCH` because the slot is detached, `STATUS DIRTY`, `CONFIRMATION MISSING`, `EFFORT OK high`); `run --group checks` ran V1 (`verified c25dfa86b385d50ddbec2b45f19d05c6c03a62d3`), D1 and L1; `red` gave `RED VALID`; my mutations ran there; `ticket_ownership.py gate` on `8e00f343` printed `OWNERSHIP PASS`; `pre-push` fed one line printed `PUSH PASS 1` (`RR90-1_runner-in-slot.txt`). L1 reads the main checkout's bundle through `../../`, as it did from `.worktrees/<ticket-id>`.
- **Nothing acts on this repository or on 0.6.0 before the release** (V1). V1 printed `verified` with the pin of ticket 86. The program, the reference and the kept edits stand outside the payload; the tests make their projects in a temporary folder and read nothing of this repository but the program's and the reference's paths.
- **Section 8** says what order item 0an (6) reads as copying the project, and the fix line names `take`.
- **mypy.** `mypy --strict --python-version 3.11` printed `Success: no issues found in 4 source files` on the four test files, for Windows and with `--platform linux`, before and after the fixes. No `Any`, `cast` or `type: ignore`.

### My prototype against the 46 cases (step 4; `RR90-1_proto-run1.txt`, `RR90-1_proto-run2.txt`, `RR90-1_proto-fixed.txt`)

I wrote `worktree_slots.py` from the reference alone, before I read the tests or the manifest's sentences. The first run had a defect of mine (a decode call on text) that failed nine cases of `give` and `reclaim`; that is my reading's bug, not the bundle's. After I fixed it, five cases failed:

- `test_make_refuses_a_folder_at_a_slot_path_that_is_not_a_slot`, `test_make_refuses_a_folder_of_the_slots_reached_through_a_link`, `test_make_refuses_a_mark_it_cannot_read_unless_a_number_is_given`, `test_take_refuses_a_commit_that_this_clone_does_not_have`: each pins a detail text that the reference does not state. A gap of the reference (S90R1-01).
- `test_take_refuses_when_every_slot_is_held_and_names_each_holder`: the test reads the detail lines without the two spaces that section 2 requires and that the tests of `UNCOMMITTED` and `NOT_CLEANED` require. A defect of the test (S90R1-02).

The places where I had to choose between two readings are S90R1-09, S90R1-10, S90R1-16 and the detail texts of S90R1-01. With the prototype changed to the fixed rules, the 49 cases of the fixed bundle gave `49 passed`.

### The design probes (step 7; `RR90-1_probes-AB.txt`, `RR90-1_probes-EM.txt`, `RR90-1_probes-L.txt`)

- **A.** A locked stray: `take` refused with the fix `git -C "<top>" worktree remove "<path>"`; that command exited 128 with "cannot remove a locked working tree". A locked stray whose folder is gone is not listed as prunable by git, so the fix is not `prune` either, and `prune` left it (S90R1-04).
- **B.** A stray with an untracked file: the fix line exited 128 ("contains modified or untracked files, use --force"). A clean stray detached at one commit on no branch: the fix line exited 0 and the commit was then reachable from no ref and no reflog (S90R1-04).
- **E.** A process held an ignored file open in the free slot; `take --branch nb` refused `NOT_CLEANED` and left the free slot on the new branch `nb`. After the process ended, the same `take` refused `BRANCH_IN_USE nb: checked out in .../slot-01`, with the fix "the holder of that worktree gives it back first", and the slot has no holder (S90R1-03).
- **F.** A held slot with one commit on no branch, its folder removed by hand: `make` printed `REMADE (was held by H-1)`, and the commit was then unreachable (S90R1-05).
- **G.** `git check-ref-format --branch` printed `other` for `@{-1}` after a switch, and the take recorded `branch=@{-1}` with the slot not on that branch. `git check-ref-format refs/heads/<name>` accepts `HEAD` and `-x`, which `--branch` refuses (S90R1-03).
- **H.** A table that does not parse: `take`, `give`, `report` and `make` each exit 2; the reference says nothing of the form or of what to do (S90R1-10).
- **I.** A `take` killed while it held the lock left the lock file; the next `take` with `--lock-wait 1` stopped with `LOCK_BUSY` and the file's content. The content is not fixed by the reference; the test writes its own form (S90R1-10).
- **J.** The main worktree on a commit without the mark, the slot with it: `take --repo <slot>` refused `NOT_MARKED`, while section 8 says such a project uses fixed slots (S90R1-09).
- **K.** Decision 8's order: in a checkout with a hand-made `slot-01` and a stray, `report` before `make` printed only `NOT_MARKED` and `SLOTS FAIL (1)`; after `make` it listed the stray. `make` kept `slot-01` as free (S90R1-06).
- **L.** A top folder with a space and a non-ASCII letter: every line came out right, and the fix line ran in Git Bash. In Windows PowerShell 5.1 the same line failed with "Unexpected token"; with `& ` before it, it ran (S90R1-11).
- **M.** A read-only ignored file in a slot: `give` removed it and passed.
- **Two commands at once** are the test `test_two_takes_at_the_same_moment_get_two_different_slots`, which passed with my prototype in every run.

### The owner's words (step 8)

With ticket 89's revision, the ticket gives what order item 0an asks: a seat's command that copies the project is refused before it runs (ticket 89, reading section 8), the refusal names `take`, the copies are a fixed numbered set made once, and no command of the program adds a slot but `make`. The stray check of `take`, `reclaim` and `report` are not asked for word for word; they are what makes "固定格" hold when a copy is made some other way, and they add no copy. After both tickets these stay manual, and the control plane can tell the owner so:

- the seats' output folders and scratch folders, and the integration clones in the temporary folder (outside the worktree list; order items 0an (5) and 0ao keep them a practice of the control plane);
- running `give` when a seat returns and when a review returns (no program does it; a slot not given back stays held until `NO_FREE_SLOT` names it);
- removing a stray: `take` and `report` print the command, and someone runs it; with S90R1-04, a stray with work or a lock first says what keeps it;
- `reclaim` of a holder that left changes: it refuses, and someone looks and removes them by hand;
- a lock left by a killed command: someone removes the file that `LOCK_BUSY` names;
- the one `make` in each project, and its commit of `.worktree-slots.json`;
- a clone or a copy made outside the repository, and anything done in a person's own terminal.

### Time (step 9; `RR90-1_time.txt`)

My prototype in a scratch repository of 1,201 tracked files, two slots, five runs each: `take` 2.59, 0.44, 0.93, 0.99 and 0.90 s (mean 1.17 s); `give` 0.90, 0.99, 0.87, 0.38 and 0.85 s (mean 0.80 s); `make` of two slots 2.80 s. Every limit the leaf names holds: the lock wait of 30 s by default is more than twenty takes in a row, the test limit of 300 s per process holds, and the paths stay below 260 characters (the longest tracked path is 120 characters).

### Findings

| Id | Severity | Drift | Location | Finding |
| --- | --- | --- | --- | --- |
| S90R1-01 | high | (c) | reference sections 2 to 7; `tests/test_worktree_slots_make.py:120,155,182`, `tests/test_worktree_slots_take.py:217`, `tests/test_worktree_slots_give.py:232-234` | The tests pin detail texts that the reference does not state (four of them no reading can guess), and the fix line after `NOT_MARKED` in `report`; `SLOT_UNKNOWN` and `SLOT_FREE` have no fix line |
| S90R1-02 | high | (c) | `tests/test_worktree_slots_take.py:100-101` | The test of `NO_FREE_SLOT` reads its detail lines without the two leading spaces that section 2 requires |
| S90R1-03 | medium | (b) | reference section 4 | A `take --branch` that cannot clean the slot makes the branch and leaves the free slot on it; the next take refuses `BRANCH_IN_USE` with a fix nobody can follow. `check-ref-format --branch` expands `@{-1}` |
| S90R1-04 | medium | (b) | reference sections 4 and 7 | The `STRAY` fix line fails on a locked stray and on a stray with changes, and on a clean stray with commits on no branch it succeeds and leaves them unreachable |
| S90R1-05 | medium | (b) | reference section 3 | `make` remakes a held slot whose folder is gone and leaves its commits on no branch unreachable |
| S90R1-06 | medium | (c) | leaf decision 8; reference section 3 | Decision 8 runs `report` before `make`, which prints only `NOT_MARKED`; `make` keeps a slot in use as free, and the next `take` cleans it |
| S90R1-07 | medium | (c) | leaf, 完成定義, `MH` | The hand check asks for a disposable clone of the candidate: a copy of the project, which this ticket's rule and section 8 refuse |
| S90R1-08 | low | (a) | reference section 8; leaf decision 6 | Order item 0am is cited for the statement that a hook does not see what a started program runs; order item 0am says nothing of it |
| S90R1-09 | low | (b) | reference section 1 | Where the program reads the mark is not said; section 8 names two places, and a mark only in a linked worktree gives `NOT_MARKED` |
| S90R1-10 | low | (b) | reference sections 1 and 2 | The table's form, how it is written and the lock's content are not fixed; an unreadable table stops every command with no text that says what it is |
| S90R1-11 | low | (b) | reference section 2 | The fix lines do not run in PowerShell as written; the encoding of the output is not said |
| S90R1-12 | low | (a) | leaf, what the owner will see; reference section 4 | "Uncommitted work and commits on no branch are never removed" is wider than what holds: `take` cleans a free slot whatever it holds |
| S90R1-13 | low | (a) | manifest `sentences` of two cases | Two sentences say "所有格" while their tests look at the first slot only |
| S90R1-14 | low | (a) | manifest `not_built`; reference section 9 | `not_built` does not say three things a reader would expect: that strays are removed, that slots are given back, that work in a free slot is kept |
| S90R1-15 | low | (a) | leaf, defect table row 1 | The row does not name the template's seven boundaries or say why some do not apply |
| S90R1-16 | low | (b) | reference sections 1, 3, 4, 6 and 7 | Readings I had to choose: which commands take the lock, the exempt folder, case, a free slot under a linked `.worktrees`, `MADE` of a held slot, the range of `REMOVED`, `NOT_DONE`, a failing git command during the cleaning, `MISSING`, and when `reclaim` refuses before it shows |

#### S90R1-01

The tests pin these detail texts, which the reference does not state: `SLOT_PATH_TAKEN`: `a folder that is not a slot of this clone`; `REPARSE_POINT`: `reached through a link or junction`; `MARK_UNREADABLE`: `not a mark of schema 1 with a count from 1 to 99`; `COMMIT_UNKNOWN`: `names no commit of this clone`; and also `NOT_IGNORED`, `NO_COMMIT`, `SLOT_HELD` and the `NOT_HOLDER` of `give`, which a reader can guess. A seat that implements the reference fails four cases, and the leaf tells it to return `CHANGE_DETECTED`. The report test also pins the fix line after `NOT_MARKED`, which section 7 does not name. Section 2 says every red line has a fix line, and section 6 gives none for `SLOT_UNKNOWN` and `SLOT_FREE`.

Fix: the reference `RR90-1_new/doc/handoffs/2026/workflow-governance/bundle/90-1/data/worktree-slots.md`, items 6, 9 to 14, 18, 24 to 26 and 30 of the list under "Replaced sentences and fixed strings". No test changes for this finding.

#### S90R1-02

Section 2: detail lines "start with two spaces"; the tests of `UNCOMMITTED` and `NOT_CLEANED` read them so. The test of `NO_FREE_SLOT` reads `HELD slot-01 ...` with no space. The drafting seat's prototype passed it, so that prototype did not write the detail lines that section 2 requires.

Fix: the test `RR90-1_new/doc/handoffs/2026/workflow-governance/bundle/90-1/tests/test_worktree_slots_take.py`, lines 100 and 101: `f"HELD slot-01 A-1 since {TIME}"` becomes `f"  HELD slot-01 A-1 since {TIME}"`, and `f"HELD slot-02 B-1 since {TIME}"` becomes `f"  HELD slot-02 B-1 since {TIME}"`. The reference does not change for this finding. The sentence of the case does not change.

#### S90R1-03

Section 4 sets the branch before it reads the status, so a `NOT_CLEANED` take with `--branch` has made the branch and left the free slot on it, although "the slot stays free" and "a refused command has changed nothing" (probe E). The next take of the same branch refuses `BRANCH_IN_USE` and names the free slot, whose fix asks its holder to give it back; it has none. `git check-ref-format --branch` expands `@{-1}` and so passes a name that the slot is then not on (probe G).

Fix: the reference, items 19, 21 and 22 of the list (the branch is set only after the status is clean; a branch that cannot be set is switched back and is a fault; `--branch` must print the name itself). A new case `test_take_that_cannot_clean_the_slot_makes_no_branch_and_leaves_it_free` in `RR90-1_new/doc/handoffs/2026/workflow-governance/bundle/90-1/tests/test_worktree_slots_take.py`, its sentence and mutation M29 in the manifest. Leaf edits:

Leaf `modules/tickets/workflow-governance/90-fixed-working-copy-slots.md`, edit decision-3-branch-after-clean, old:

```text
then `git status --porcelain --ignored` must print nothing (`test_take_leaves_no_file_of_anyone_before_it_in_the_slot`).
```

new:

```text
then `git status --porcelain --ignored` must print nothing (`test_take_leaves_no_file_of_anyone_before_it_in_the_slot`), and only then is a branch set, so that a slot that cannot be cleaned is left free and on no branch (`test_take_that_cannot_clean_the_slot_makes_no_branch_and_leaves_it_free`). A branch name is valid when `git check-ref-format --branch <name>` prints the name itself, because that command expands `@{-1}` to the branch checked out before (measured by the rule-only review RR90-1).
```

Leaf `modules/tickets/workflow-governance/90-fixed-working-copy-slots.md`, edit tdd-failure-case, old:

```text
`test_a_take_that_finds_the_lock_held_waits_and_then_stops_as_a_fault`, `test_give_with_a_file_that_cannot_be_removed_says_what_is_left_and_keeps_the_slot_held`.
```

new:

```text
`test_a_take_that_finds_the_lock_held_waits_and_then_stops_as_a_fault`, `test_give_with_a_file_that_cannot_be_removed_says_what_is_left_and_keeps_the_slot_held`, `test_take_that_cannot_clean_the_slot_makes_no_branch_and_leaves_it_free`.
```

These leaf edits count the three cases that S90R1-03, S90R1-04 and S90R1-05 add, and their mutations:

Leaf `modules/tickets/workflow-governance/90-fixed-working-copy-slots.md`, edit decision-10-mutations, old:

```text
Twenty-eight mutations name their case;
```

new:

```text
Thirty-one mutations name their case (M29 to M31 added by the rule-only review RR90-1 for the three cases it added);
```

Leaf `modules/tickets/workflow-governance/90-fixed-working-copy-slots.md`, edit red-count, old:

```text
**RED**: `RED VALID`, 46 cases, every one failed.
```

new:

```text
**RED**: `RED VALID`, 49 cases, every one failed.
```

Leaf `modules/tickets/workflow-governance/90-fixed-working-copy-slots.md`, edit red-review-statement, old:

```text
46 cases collected, `46 failed`, `RED VALID`, each with `AssertionError: the file does not exist`; that is a statement.
```

new:

```text
46 cases collected, `46 failed`, `RED VALID`, each with `AssertionError: the file does not exist`; that is a statement. With the fixes of revision02 applied, the rule-only review RR90-1 ran the same in its working copy at `87101ca69a66ce620bc1cb040eab8374fc56c0fc`: 49 cases, `49 failed`, `RED VALID`.
```

Leaf `modules/tickets/workflow-governance/90-fixed-working-copy-slots.md`, edit mutation-range, old:

```text
the manifest's `mutations` M01 to M28,
```

new:

```text
the manifest's `mutations` M01 to M31,
```

#### S90R1-04

The fix line of `STRAY` does not end the refusal for a locked stray (git exits 128, probe A) or for a stray with changes (git exits 128, probe B). For a clean stray detached at commits on no branch it succeeds, and the commits are then reachable from no ref and no reflog (probe B). The ticket keeps such work from `give`; its own fix line drops it.

Fix: the reference, item 17 of the list (a locked stray gets `; it is locked` and the `unlock` fix; a stray with changes or commits on no branch gets detail lines and a fix that keeps the work first; the plain fix stays for the rest, so the tests of strays keep their bytes). A new case `test_a_stray_with_work_or_a_lock_is_named_with_what_keeps_it` in `RR90-1_new/doc/handoffs/2026/workflow-governance/bundle/90-1/tests/test_worktree_slots_take.py`, its sentence and mutation M30. Leaf edits:

Leaf `modules/tickets/workflow-governance/90-fixed-working-copy-slots.md`, edit stray-bullet, old:

```text
- While any other registered worktree of the project exists, `take` refuses and prints the command that removes it, on every host.
```

new:

```text
- While any other registered worktree of the project exists, `take` refuses and prints the command that removes it, on every host; for a copy that still holds changes or commits on no branch, or that is locked, it says so and prints first how to keep them. The program removes no copy itself.
```

Leaf `modules/tickets/workflow-governance/90-fixed-working-copy-slots.md`, edit tdd-rule-cases, old:

```text
`test_take_in_a_project_without_the_mark_refuses_and_names_the_command_that_makes_the_slots`, `test_give_refuses_uncommitted_work_and_says_what_is_there`
```

new:

```text
`test_take_in_a_project_without_the_mark_refuses_and_names_the_command_that_makes_the_slots`, `test_a_stray_with_work_or_a_lock_is_named_with_what_keeps_it`, `test_make_refuses_to_remake_a_held_slot_with_commits_on_no_branch`, `test_give_refuses_uncommitted_work_and_says_what_is_there`
```

#### S90R1-05

`git worktree add --force` over a registered slot whose folder is gone replaces its administrative folder, so a commit on no branch at its head becomes unreachable (probe F). `make` then prints `REMADE (was held by ...)` and frees the slot.

Fix: the reference, item 14 of the list (a new refusal `COMMITS_ON_NO_BRANCH` of `make`, before anything changes). A new case `test_make_refuses_to_remake_a_held_slot_with_commits_on_no_branch` in `RR90-1_new/doc/handoffs/2026/workflow-governance/bundle/90-1/tests/test_worktree_slots_make.py`, its sentence and mutation M31. Leaf edit:

Leaf `modules/tickets/workflow-governance/90-fixed-working-copy-slots.md`, edit decision-2-remade, old:

```text
and `make` makes it again with `git worktree add --force --detach` and frees it (`test_make_remakes_a_slot_whose_folder_was_removed_by_hand_and_frees_it`).
```

new:

```text
and `make` makes it again with `git worktree add --force --detach` and frees it (`test_make_remakes_a_slot_whose_folder_was_removed_by_hand_and_frees_it`), unless the head that git lists for it has commits on no branch: then `make` refuses `COMMITS_ON_NO_BRANCH`, because making it again leaves them unreachable (measured by the rule-only review RR90-1; `test_make_refuses_to_remake_a_held_slot_with_commits_on_no_branch`).
```

#### S90R1-06

Decision 8 runs `report` first and says it lists each worktree that is not `slot-01` as a stray. Without a mark, `report` prints only `NOT_MARKED` and `SLOTS FAIL (1)` (section 7; probe K). `make` records no holder, so a hand-made slot that a seat uses at that moment is free in the table, and the next `take` cleans it.

Fix: the reference, item 16 of the list (the last sentences of section 3). Leaf edit:

Leaf `modules/tickets/workflow-governance/90-fixed-working-copy-slots.md`, edit decision-8-order, old:

```text
After the release the control plane runs once, in this checkout, `worktree_slots.py report` (each registered worktree that is not `slot-01` is listed as a stray), removes the strays it lists as order item 0an (5) already says, runs `make --repo . --count 4` (which keeps `slot-01` and makes `slot-02` to `slot-04`), and commits `.worktree-slots.json`.
```

new:

```text
After the release, at a time when no seat works in a working copy of this checkout, the control plane runs once, in this checkout, `worktree_slots.py make --repo . --count 4` (it keeps each of `slot-01` to `slot-04` that is registered, free and as it stands, and makes the others; `make` records no holder, so a slot in use at that moment would be cleaned by the next `take`), then `report`, which lists every other registered worktree as a stray (before `make` it prints only `NOT_MARKED` and `SLOTS FAIL (1)`, measured by the rule-only review RR90-1), removes the strays it lists as order item 0an (5) already says, and commits `.worktree-slots.json`.
```

#### S90R1-07

The `MH` check asks for "a disposable clone of the candidate". That is a copy of the project, which this ticket's stray rule and section 8 refuse, and which this review's brief forbade.

Fix, leaf edit:

Leaf `modules/tickets/workflow-governance/90-fixed-working-copy-slots.md`, edit mh-no-clone, old:

```text
at least two patches applied with `git apply` in a disposable clone of the candidate and the named test file run whole, the named case failing;
```

new:

```text
at least two patches applied with `git apply` in the reviewer's own working copy, detached at the candidate, and the named test file run whole, the named case failing, each patch then reverted with `git apply -R`, so that no copy of the project is made beside the working copies;
```

#### S90R1-08

Section 8 and decision 6 cite order item 0am for the statement that a hook before a tool call does not see what a program started by the allowed command runs. Order item 0am and its (3) are about the measurement of host hooks and say nothing of a started program; no other row of the requirement file says it either.

Fix: the reference, item 28 of the list (the citation is removed; the statement stays). Leaf edit:

Leaf `modules/tickets/workflow-governance/90-fixed-working-copy-slots.md`, edit decision-6-citation, old:

```text
The program's own `git worktree add` is not refused by that guard: a program that the allowed command starts is not seen by the hook before a tool call (order item 0am (3)).
```

new:

```text
The program's own `git worktree add` is not refused by that guard: a hook before a tool call is given the command of that call, not the commands that a program started by it runs.
```

#### S90R1-09

Section 1 says the mark is "at the top of the project", but not which work tree the program reads. Section 8 says a project uses slots when the mark stands at the top of its work tree or of the main worktree. Probe J: with the mark only in the linked worktree, `take` refused `NOT_MARKED`, and its fix (`make`) writes the mark at `<top>`, which ends the refusal.

Fix: the reference, item 1 of the list (the program reads and writes the mark at `<top>` only). Section 8 does not change.

#### S90R1-10

The table's form is not fixed, so a later version of the program, or a person, cannot tell what an older table means, and a half-written table is possible. An unreadable table stops `make`, `take`, `give` and `report` with exit 2 (probe H) and a reason the reference does not give. The lock's content is not fixed, while the fault shows it and the test writes `take X-1 pid=1 since=...`.

Fix: the reference, items 2, 3 and 8 of the list (the table's bytes, the write by rename, the fault `TABLE_UNREADABLE`; which commands take the lock, its one line, what a killed command leaves). No test changes.

#### S90R1-11

A fix line starts with a quoted path. Windows PowerShell 5.1 refused such a line ("Unexpected token"); with `& ` before it, it ran (probe L). PowerShell is a shell of this host. The reference does not say how the lines are encoded on a console whose code page is not UTF-8.

Fix: the reference, items 6 and 7 of the list (the output is UTF-8 with LF; a fix line runs as it stands in a POSIX shell and the Windows command shell, and in PowerShell with `& ` before it). No fix line changes its bytes, the line of section 8 included.

#### S90R1-12

The leaf says "Uncommitted work and commits on no branch are never removed". `take` cleans a free slot whatever it holds (`test_take_leaves_no_file_of_anyone_before_it_in_the_slot` pins it), and a process that still writes in a slot after `give` loses what it writes.

Fix: the reference, item 23 of the list (the paragraph after the take lines). Leaf edit:

Leaf `modules/tickets/workflow-governance/90-fixed-working-copy-slots.md`, edit give-never-removes, old:

```text
`give` takes the slot back and cleans it. Uncommitted work and commits on no branch are never removed: `give` refuses and lists them.
```

new:

```text
`give` takes the slot back and cleans it. `give` never removes uncommitted work or commits on no branch: it refuses and lists them. `take` cleans a free slot whatever it holds, so work is done only in a slot taken with `take`.
```

#### S90R1-13

The sentence of `test_take_refuses_a_branch_that_points_at_another_commit` says "所有格都保持空著", and that of `test_a_take_that_finds_the_lock_held_waits_and_then_stops_as_a_fault` says "所有格都不變"; each test reads the report's first line only, with two slots.

Fix: the two sentences in `RR90-1_new/doc/handoffs/2026/workflow-governance/bundle/90-1/manifest.json`, as given under "Replaced sentences and fixed strings". No test changes.

#### S90R1-14

A reader of the read-back would expect three things that the ticket does not do: that the program removes strays, that a slot is given back when a seat returns, and that work in a free slot is kept.

Fix: three entries added to `not_built` in `RR90-1_new/doc/handoffs/2026/workflow-governance/bundle/90-1/manifest.json`, and three lines added to section 9 of the reference (item 29 of the list). Leaf edit:

Leaf `modules/tickets/workflow-governance/90-fixed-working-copy-slots.md`, edit decision-11-counts, old:

```text
One sentence per case, forty-six, in `zh-Hant`, each saying what the owner would see when the case passes. `not_built` holds eight entries, among them the four the brief requires.
```

new:

```text
One sentence per case, forty-nine, in `zh-Hant`, each saying what the owner would see when the case passes. `not_built` holds eleven entries, among them the four the brief requires and the three that the rule-only review RR90-1 added: a stray is not removed by the program, no program gives a slot back when a seat returns, and a free slot is cleaned whatever it holds.
```

#### S90R1-15

The template asks for seven boundaries in row 1, each with its case or a reason; the row names some cases and none of the reasons.

Fix, leaf edit:

Leaf `modules/tickets/workflow-governance/90-fixed-working-copy-slots.md`, edit defect-category-1, old:

```text
| 1 | 路徑前綴誤匹配 | 是 | `.claude/worktrees/<x>` exempt against `.claude/worktrees-old/<x>` and `.claude/<x>`; `.worktrees/slot-1`, `.worktrees/slot-01-old` and a slot number above the count; a worktree beside the project (`../sibling`); paths compared whole after normalisation, case ignored where the file system ignores it |
```

new:

```text
| 1 | 路徑前綴誤匹配 | 是 | the seven boundaries of the template, all in `test_only_the_slots_and_the_first_hosts_own_worktree_folder_are_not_strays` unless said: equal, `.claude/worktrees/first-host-run` exempt and `.worktrees/slot-01` a slot; one character more or less, `.claude/worktrees-old/run`, `.worktrees/slot-01-old` and `.worktrees/slot-1`; trailing separator, not applicable, because every path compared is the one git's worktree list prints, after normalisation; case, ignored when the program runs on Windows and kept elsewhere (reference section 1), pinned by no case; URL encoding, not applicable, because no path comes from a URL; traversal, `../sibling`, a worktree beside the project; empty, not applicable, because git lists no empty path. Also `.claude/run` and a slot number above the count, `.worktrees/slot-03` |
```

#### S90R1-16

Each of these I had to read one way; another seat could read it the other way, and no test decides it: which commands take the lock (`reclaim` without `--holder`?); whether a worktree at `.claude/worktrees` itself is exempt; how "where the file system ignores" case is decided; whether a slot under a `.worktrees` that is a link is free for `take`; whether `MADE` of a slot the table holds frees it, as `REMADE` does (after the prune of a stray it is `MADE`); which slots above the count `make` removes; what `NOT_DONE`'s action words are and whether the mark is still written; whether a failing `git clean` during the cleaning is a fault (the measured `NOT_CLEANED` needs that it is not); what `MISSING` means for a slot that is unregistered or a link; whether `MARK_UNREADABLE` of `make` comes alone; whether `reclaim` shows the slot before `SLOT_FREE`.

Fix: the reference, items 3, 4, 5, 6, 9, 15, 16, 20, 25, 26 and 27 of the list. No test changes.

### Replaced sentences and fixed strings

**Manifest** (`RR90-1_new/doc/handoffs/2026/workflow-governance/bundle/90-1/manifest.json`; `base` and `branch` stay `<AT_DISPATCH>`, `ticket.revision` stays 1):

- the sentence of `tests/test_worktree_slots_take.py::test_take_refuses_a_branch_that_points_at_another_commit`: `指定的分支已存在但指向別的提交時，取格會被拒絕，畫面寫出分支目前在哪個提交，所有格都保持空著。` becomes `指定的分支已存在但指向別的提交時，取格會被拒絕，畫面寫出分支目前在哪個提交，第一格仍是空格。`
- the sentence of `tests/test_worktree_slots_take.py::test_a_take_that_finds_the_lock_held_waits_and_then_stops_as_a_fault`: `另一個指令一直占著鎖時，取格等候指定的秒數後停下，畫面上不印結果，錯誤輸出寫出鎖檔位置、鎖的內容和處理方法，所有格都不變。` becomes `另一個指令一直占著鎖時，取格等候指定的秒數後停下，畫面上不印結果，錯誤輸出寫出鎖檔位置、鎖的內容和處理方法，第一格仍是空格。`
- new sentence, after the last of the make cases, for `tests/test_worktree_slots_make.py::test_make_refuses_to_remake_a_held_slot_with_commits_on_no_branch`: `持有中的格的資料夾被手動刪掉、但它還有不在任何分支上的提交時，建立指令會拒絕補回那一格，寫出提交數、目前的提交和把它們放到分支上的指令；放好之後再執行就補回來。`
- new sentences, after the last of the take cases, for `tests/test_worktree_slots_take.py::test_take_that_cannot_clean_the_slot_makes_no_branch_and_leaves_it_free`: `取格時若有檔案清不掉，例如被其他程式開著，取格會被拒絕並寫出留下的檔案；那一格仍是空格、不在任何分支上，也不會開出指定的分支；那個程式結束後再取格就成功。`; and for `tests/test_worktree_slots_take.py::test_a_stray_with_work_or_a_lock_is_named_with_what_keeps_it`: `多出來的工作複本裡還有沒提交的檔案或不在分支上的提交時，取格會被拒絕並逐項列出，寫出先保留這些工作再移除的指令；被鎖住的複本則寫出解鎖的指令；檔案原樣保留。`
- three entries appended to `not_built`: `多出來的工作複本，程式不會自己移除：取格會被拒絕、報告會失敗，各自寫出移除指令，由控制面照著做。`; `席位結束時沒有程式自動交還它的格：控制面要執行交還指令；沒交還的格一直算有人在用，格子用完時取格會被拒絕並列出持有者。`; `空格裡的東西在取格時一律清掉：沒有取格就在格子裡做的事，或交還之後還在寫檔的程式留下的東西，都會被清掉。`
- three mutations appended: M29, M30 and M31, each with its case and its sentence as in the file;
- the digests of the two changed test files and of the reference.

**Tests**: `RR90-1_new/doc/handoffs/2026/workflow-governance/bundle/90-1/tests/test_worktree_slots_take.py` (S90R1-02; `import stat`; the two new cases at the end) and `RR90-1_new/doc/handoffs/2026/workflow-governance/bundle/90-1/tests/test_worktree_slots_make.py` (the new case at the end).

Reference `data/worktree-slots.md` (installed at `doc/handoffs/2026/workflow-governance/release-edits/90/worktree-slots.md`), each old text replaced once, in this order; the whole fixed file is under `RR90-1_new/`:

1. old:

   ```text
   `make` writes it and stages it; the project's owner commits it.
   ```

   new:

   ```text
   `make` writes it and stages it; the project's owner commits it. The program reads the mark, and `make` writes it, at `<top>` only: a mark that stands only in a linked worktree is not read, and `take` then refuses `NOT_MARKED`, whose fix writes the mark at `<top>`.
   ```

2. old:

   ```text
   records each held slot: its holder, since when (UTC, `YYYY-MM-DDTHH:MM:SSZ`), the commit it was taken at and its branch. It is state of one clone and is never tracked. A slot it does not list is free. A table that cannot be read is a fault.
   ```

   new:

   ```text
   records each held slot: its holder, since when (UTC, `YYYY-MM-DDTHH:MM:SSZ`), the full id of the commit it was taken at and its branch. Its bytes are `json.dumps(table, indent=2, sort_keys=True)` and one line feed, encoded as UTF-8, where table is `{"schema": 1, "slots": {"slot-NN": {"branch": <name or null>, "commit": "<40 hex>", "holder": "<holder>", "since": "<time>"}}}`. It is written as `worktree-slots.json.tmp` in the same folder and then renamed over the table, so no reader sees half of it. It is state of one clone and is never tracked. A slot it does not list is free; no file is a table that lists no slot. A table that is not of this form is the fault `TABLE_UNREADABLE <table>: <reason>; nothing was changed; the file was written by hand or by another version of this program`.
   ```

3. old:

   ```text
   - **The lock.** Every command that changes slots or the table first creates the file `worktree-slots.lock` in the same folder, exclusively, and removes it before it returns.
   ```

   new:

   ```text
   - **The lock.** `make`, `take`, `give` and `reclaim` (with or without `--holder`) first create the file `worktree-slots.lock` in the same folder, exclusively, and remove it before they return. Its content is one line, `<command> <holder, slot or -> pid=<pid> since=<time>`, such as `take S-1 pid=4120 since=2026-12-24T09:00:00Z`. A command that is killed while it holds the lock leaves the file; the next command waits, then stops with `LOCK_BUSY`, which shows that line.
   ```

4. old:

   ```text
   and not in the first host's own worktree folder `<top>/.claude/worktrees/`, which `AGENTS.md` P0 recognises. Paths are compared whole, component by component, after normalisation (case is ignored where the file system ignores it).
   ```

   new:

   ```text
   and not inside the first host's own worktree folder `<top>/.claude/worktrees/`, which `AGENTS.md` P0 recognises (a worktree at that folder itself is a stray). Paths are compared whole, component by component, after normalisation; case is ignored when the program runs on Windows and kept elsewhere.
   ```

5. old:

   ```text
   is refused (`REPARSE_POINT`), as `AGENTS.md` P0 refuses such a path for every worktree.
   ```

   new:

   ```text
   is refused (`REPARSE_POINT`), as `AGENTS.md` P0 refuses such a path for every worktree. For `take`, a slot that is a link, or that stands in a `.worktrees` that is a link, is not free.
   ```

6. old:

   ```text
   The last line is `<COMMAND> REFUSED (<k>)`, where `<COMMAND>` is the command in capitals and `<k>` the number of red lines; the exit is 1. Every check of a command is made before it changes anything, so a refused command has changed nothing, except where a section says so.
   ```

   new:

   ```text
   The last line is `<COMMAND> REFUSED (<k>)`, where `<COMMAND>` is the command in capitals and `<k>` the number of red lines; the exit is 1. The detail of each red line is the one its table gives, and so are its detail lines. Every check of a command is made before it changes anything, so a refused command has changed nothing, except where a section says so. A git command that cleans or sets a slot (`reset`, `clean`, `switch`) and exits other than 0 is not a fault: the status read after it decides (sections 4 and 5). Every line is written to standard output as UTF-8 with LF line ends, whatever the code page of the console.
   ```

7. old:

   ```text
   `<top>` is as git prints it. A command in a fix line puts each of these in double quotes.
   ```

   new:

   ```text
   `<top>` is as git prints it. A command in a fix line puts each of these in double quotes. A fix line that starts with a quoted path runs as it stands in a POSIX shell and in the Windows command shell; in PowerShell, put `& ` before it. This holds for the fix line of section 8 too.
   ```

8. old:

   ```text
   a table that cannot be read; `LOCK_BUSY`; any unexpected error.
   ```

   new:

   ```text
   `TABLE_UNREADABLE`; `LOCK_BUSY`; any unexpected error.
   ```

9. old:

   ```text
   | `MARK_UNREADABLE .worktree-slots.json` | the mark is not of the form above and no `--count` is given |
   ```

   new:

   ```text
   | `MARK_UNREADABLE .worktree-slots.json` | the mark is not of the form above and no `--count` is given; detail `not a mark of schema 1 with a count from 1 to 99`; given alone |
   ```

10. old:

   ```text
   | `NOT_IGNORED .worktrees/` | `git check-ignore --no-index .worktrees/slot-01` says it is not ignored |
   ```

   new:

   ```text
   | `NOT_IGNORED .worktrees/` | `git check-ignore --no-index .worktrees/slot-01` says it is not ignored; detail `the folder of the slots is not ignored` |
   ```

11. old:

   ```text
   | `NO_COMMIT <top>` | the main worktree has no commit |
   ```

   new:

   ```text
   | `NO_COMMIT <top>` | the main worktree has no commit; detail `the main worktree has no commit` |
   ```

12. old:

   ```text
   | `REPARSE_POINT <path>` | `.worktrees` or a slot folder is a link (section 1) |
   ```

   new:

   ```text
   | `REPARSE_POINT <path>` | `.worktrees` or a slot folder is a link (section 1); detail `reached through a link or junction` |
   ```

13. old:

   ```text
   | `SLOT_PATH_TAKEN <path>` | a slot's path holds a file or folder that is not a worktree registered in this clone |
   ```

   new:

   ```text
   | `SLOT_PATH_TAKEN <path>` | a slot's path holds a file or folder that is not a worktree registered in this clone; detail `a folder that is not a slot of this clone` |
   ```

14. old:

   ```text
   | `SLOT_HELD slot-NN` | a slot above the new count is held | `the holder gives it back first: "<python>" "<program>" give --repo "<top>" --holder <holder>` |
   ```

   new:

   ```text
   | `SLOT_HELD slot-NN` | a slot above the new count is held; detail `held by <holder> since <time>` | `the holder gives it back first: "<python>" "<program>" give --repo "<top>" --holder <holder>` |
   | `COMMITS_ON_NO_BRANCH slot-NN` | a slot from 1 to the count is registered, its folder is gone, and `git rev-list --count <head> --not --branches --tags --remotes` is not 0, where `<head>` is the head that git's worktree list prints for it, followed by the commit it was taken at when the table holds it; detail `<n> commits on no branch, head <head>` | `keep them on a branch: git -C "<top>" branch <name> <head>; then run make again` |
   ```

15. old:

   ```text
   `SLOT slot-NN MADE` for one that `git worktree add --detach <path> HEAD` makes, detached at the main worktree's commit; `SLOT slot-NN REMADE` for a slot registered whose folder was removed by hand, made again with `git worktree add --force --detach`, and freed, with ` (was held by <holder>)` when the table held it. For each free slot above the count, `SLOT slot-NN REMOVED`, by `git worktree remove` without force.
   ```

   new:

   ```text
   `SLOT slot-NN MADE` for one that is not registered, which `git worktree add --detach <path> HEAD` makes, detached at the main worktree's commit; `SLOT slot-NN REMADE` for a slot registered whose folder was removed by hand, made again with `git worktree add --force --detach`. A slot made or made again is freed, with ` (was held by <holder>)` after its line when the table held it. For each registered `slot-NN` above the count, up to `slot-99`, that the table does not hold, `SLOT slot-NN REMOVED`, by `git worktree remove` without force.
   ```

16. old:

   ```text
   A slot that git fails to make or remove (a file held open, for instance) gives `NOT_DONE slot-NN: <action>: <git's last line>`; the rest is still done and the last line is `MAKE INCOMPLETE (<k>)`, exit 1. Run again with the same count, `make` keeps every slot and changes nothing in them.
   ```

   new:

   ```text
   A slot that git fails to make or remove (a file held open, for instance) gives, in place of its line, `NOT_DONE slot-NN: <action>: <git's last line>`, where `<action>` is `make`, `remake` or `remove`, with no fix line; the rest is still done, the mark is still written, and the last line is `MAKE INCOMPLETE (<k>)`, exit 1. A slot above the count that git fails to remove stays registered and is then a stray. Run again with the same count, `make` keeps every slot and changes nothing in them. `make` records no holder: a slot that someone works in when `make` runs is free in the table, and the next `take` cleans it, so `make` is run when nobody works in a slot.
   ```

17. old:

   ```text
   | `STRAY <path>` | a stray copy exists, one line per stray in the order git lists them; detail `a registered worktree that is not a slot`, with `; its folder is gone` when git lists it as prunable | `git -C "<top>" worktree remove "<path>"`, or `git -C "<top>" worktree prune` when its folder is gone |
   ```

   new:

   ```text
   | `STRAY <path>` | a stray copy exists, one line per stray in the order git lists them; detail `a registered worktree that is not a slot`, with `; its folder is gone` when git lists it as prunable, else with `; it is locked` when git lists it as locked; for a stray that is neither, the detail lines `<n> changes would be lost`, when `git -C "<path>" status --porcelain` prints `<n>` lines, and `<n> commits on no branch, head <commit>`, when `git -C "<path>" rev-list --count HEAD --not --branches --tags --remotes` is not 0 | `git -C "<top>" worktree remove "<path>"`; when its folder is gone, `git -C "<top>" worktree prune`; when it is locked, `git -C "<top>" worktree unlock "<path>"; then run the command again`; when it has detail lines, `keep its work first: commit or remove its changes, and keep its commits on a branch with git -C "<path>" switch -c <name>; then: git -C "<top>" worktree remove "<path>"` |
   ```

18. old:

   ```text
   | `COMMIT_UNKNOWN <rev>` | `git rev-parse --verify "<rev>^{commit}"` finds no commit |
   ```

   new:

   ```text
   | `COMMIT_UNKNOWN <rev>` | `git rev-parse --verify "<rev>^{commit}"` finds no commit; detail `names no commit of this clone` |
   ```

19. old:

   ```text
   | `BRANCH_INVALID <name>` | `git check-ref-format --branch` refuses the name |
   ```

   new:

   ```text
   | `BRANCH_INVALID <name>` | `git check-ref-format --branch <name>` refuses the name, or prints a name other than it (it expands `@{-1}` to the branch checked out before); detail `not a valid branch name` |
   ```

20. old:

   ```text
   then one detail line per slot, `HELD slot-NN <holder> since <time>` or `MISSING slot-NN` |
   ```

   new:

   ```text
   then one detail line per slot, `HELD slot-NN <holder> since <time>` for a slot the table holds, else `MISSING slot-NN` |
   ```

21. old:

   ```text
   Then it cleans the slot and sets it, in this order: `git reset --hard`, `git clean -fdx`, `git switch --detach --discard-changes <commit>`; with `--branch`, `git switch -c <name>` for a new branch or `git switch <name>` for one at the commit. Measured
   ```

   new:

   ```text
   Then it cleans the slot, in this order: `git reset --hard`, `git clean -fdx`, `git switch --detach --discard-changes <commit>`. Measured
   ```

22. old:

   ```text
   with each entry as a detail line and the fix `stop the process that holds these files open, then run the command again; the slot stays free`; the slot stays free. Otherwise it records the holder and prints
   ```

   new:

   ```text
   with each entry as a detail line and the fix `stop the process that holds these files open, then run the command again; the slot stays free`; the slot stays free and detached, and no branch is made or switched to. Otherwise, with `--branch`, it runs `git switch -c <name>` for a new branch or `git switch <name>` for one at the commit; when the slot is then not on that branch at the commit, it runs `git switch --detach <commit>` and the failure is a fault, and the slot stays free. Then it records the holder and prints
   ```

23. old:

   ```text
   which is what the bundle runner's `check` asks of a seat's worktree (`spec-bundle.md` section 5.2: `HEAD OK`, `BRANCH OK`, `STATUS CLEAN`).
   ```

   new:

   ```text
   which is what the bundle runner's `check` asks of a seat's worktree (`spec-bundle.md` section 5.2: `HEAD OK`, `BRANCH OK`, `STATUS CLEAN`).
   
   `take` does not ask what a free slot holds: what someone wrote in a slot without taking it, or what a process still writes in a slot after `give`, is removed by the cleaning.
   ```

24. old:

   ```text
   | `NOT_HOLDER <holder>` | the holder holds no slot |
   ```

   new:

   ```text
   | `NOT_HOLDER <holder>` | the holder holds no slot; detail `holds no slot` |
   ```

25. old:

   ```text
   | `SLOT_MISSING slot-NN` | the slot's folder is gone or is not a worktree of this clone |
   ```

   new:

   ```text
   | `SLOT_MISSING slot-NN` | the slot is not registered and present (section 4); detail `the slot's folder is gone or is not a worktree of this clone` |
   ```

26. old:

   ```text
   It also refuses `NOT_MARKED`, `MARK_UNREADABLE`, `SLOT_UNKNOWN slot-NN` for a slot above the count, and `SLOT_FREE slot-NN: held by nobody`.
   ```

   new:

   ```text
   Before it shows anything it refuses `NOT_MARKED` and `MARK_UNREADABLE` as `take` does, `SLOT_UNKNOWN slot-NN: the project has <N> slots` for a slot above the count (fix `name a slot from slot-01 to slot-<NN>`, where `<NN>` is the count with two digits), and `SLOT_FREE slot-NN: held by nobody` (fix `see who holds each slot: "<python>" "<program>" report --repo "<top>"`).
   ```

27. old:

   ```text
   or `SLOT slot-NN MISSING`, with ` held by <holder> since <time>` when the table holds it, followed by the fix line of `SLOT_MISSING`.
   ```

   new:

   ```text
   or `SLOT slot-NN MISSING` for a slot that is not registered and present (section 4), with ` held by <holder> since <time>` when the table holds it, followed by the fix line of `SLOT_MISSING`.
   ```

28. old:

   ```text
   and not what a program that the allowed command starts runs (`REQ-20261120-044`, order item 0am). So
   ```

   new:

   ```text
   and not what a program that the allowed command starts runs. So
   ```

29. old:

   ```text
   - A holder name is not proof of who runs a command.
   
   ```

   new:

   ```text
   - A holder name is not proof of who runs a command.
   - A stray is not removed by the program: `take` refuses and `report` fails, each with the command that removes it.
   - No program gives a slot back when a seat returns: the control plane runs `give`.
   - A free slot is cleaned by `take` whatever it holds (section 4).
   
   ```

30. old:

   ```text
   a project without a readable mark gives its `NOT_MARKED` or `MARK_UNREADABLE` line and `SLOTS FAIL (1)`.
   ```

   new:

   ```text
   a project without a readable mark gives its `NOT_MARKED` or `MARK_UNREADABLE` line, the fix line that `take` gives for it, and `SLOTS FAIL (1)`.
   ```

### Questions only the owner can answer

None. The two defaults that the read-back already shows (four slots, and that `give` refuses untracked files) do not change. One choice stays as drafted and is now said in `not_built`: `take` cleans a free slot whatever it holds (`test_take_leaves_no_file_of_anyone_before_it_in_the_slot` pins it).

### Residue

- **A recursive copy of a slot folder or of the git folder** is not "copying the project" by section 8 (only the top folder is). A copy of a slot's folder shares the slot's administrative folder. Not a finding: section 8 follows the reading that order item 0an (6) gave the owner, and the guard's tokenizer is ticket 89's to judge.
- **`git worktree prune`**, the fix of a stray whose folder is gone, also prunes a slot whose folder is gone; `make` then makes it with `MADE`, which frees it under S90R1-16. No loss.
- **A mark changed by hand** to a smaller count while a slot above it is held makes that slot a stray; with S90R1-04 its stray line says what it holds, and `make` without `--count` refuses `SLOT_HELD` until it is given back.
- **`reclaim` of a holder that left an untracked file** refuses, and the fix says to remove it by hand: the slot is not held for ever, but a person acts. Listed under the owner's words.
- **A seat that gives its own slot back** makes the control plane's later `give` refuse `NOT_HOLDER`, which is harmless.
- **An abbreviated commit id that names two commits** gives `COMMIT_UNKNOWN ... names no commit of this clone`. A tag and a remote branch resolve to their commit. Not worth a rule.
- **A branch renamed while its slot is held** leaves the table's branch name stale in `report`; `give` still detaches.
- **L1 reads the main checkout's bundle through `../../`** from a slot, as it did from `.worktrees/<ticket-id>`; not a change of this ticket.
- **Not run**: the five other test files of cell P1, F0, F1 and the POSIX branches of the two tests that hold a file. V1 printed `verified`.
- **The drafting seat's statements** I did not repeat: its 111 s run and its nine mutations.

### Files of the fixes

| Path under `RR90-1_new/` | sha256 |
| --- | --- |
| `doc/handoffs/2026/workflow-governance/bundle/90-1/manifest.json` | `28ee7ab7b0f9547bec8375873b7f563d3891d94992d957007b5438c350e6a64b` |
| `doc/handoffs/2026/workflow-governance/bundle/90-1/data/worktree-slots.md` | `ed52a91371313bcc3cfea7f1d8bfc566291f3d6c0679ff9aa080771ec86f8a90` |
| `doc/handoffs/2026/workflow-governance/bundle/90-1/tests/test_worktree_slots_make.py` | `0f04707206473dcade1f5c8ed00fa689706c0f48c30ef1688764282da947c648` |
| `doc/handoffs/2026/workflow-governance/bundle/90-1/tests/test_worktree_slots_take.py` | `ee718c5cc1b0676bb040b377e660f324881f9934b3c1e47d36b034385b994153` |

With every fix applied in my working copy (`RR90-1_final.txt`): the lint printed `LINT PASS` with `base` and `branch` filled; the base runner's `red` printed `49 failed` and `RED VALID`, exit 0; my prototype changed to the fixed rules gave `49 passed in 97.33s`; `mypy --strict --python-version 3.11` printed `Success: no issues found in 4 source files` on the four test files, for Windows and with `--platform linux`. The leaf edits above were checked by a script: each old text occurs once in the leaf at `87101ca6`, and each new text once after all fifteen are applied.

## Revision02: the exact fixes applied (control plane, 2026-12-24)

Under the strict tier the control plane applied the sixteen fixes of `RR90-1` word for word, and there is no further rule-only round (L-19).

- The four files the reviewer left whole under its output folder (the reference, the manifest and two test files) were hashed against the digests the section gives and copied in unchanged.
- The reviewer left no whole leaf. The control plane applied the section's fifteen leaf edits by a script that takes each old and new text from the section and requires the old text to occur exactly once before and the new text exactly once after.
- Then, as the control plane's own part of a new revision: the leaf's rows "Agent Context binding" and "Closure revision" say revision02, the manifest's `ticket.revision` is 2, and the index row says revision02. The manifest's sha256 is now `dcfc9a144d784e62e7f2768aaefdb226773a9a84f50b77951420d42bc60e4710`, with `base` and `branch` `<AT_DISPATCH>`: 8 cells, 31 mutations, 49 sentences, 11 `not_built` entries, 8 `owner_words`.
- Checked after the change: the digest of every `tests` and `data` entry is that of its file; each `owner_words` row occurs once as a first cell in the requirement file and holds its quotation; `lookup` on the leaf and `map --check`. The lint, the red rule, the prototype run and mypy on the fixed files are the reviewer's statements; the control plane did not repeat them.
- Looked at when the seat returned: its working copy printed nothing for `git status --porcelain --ignored` and stood at its commit; its scratch folder was empty. Its captures were not committed and were removed with its output folder; a capture name in the section above names a file that no longer exists (order item 0ao).
- What ticket 89 revision03 pins of this ticket's reference (its decision 14) was compared with the fixed reference; the result is in ticket 89's review record.
- The reviewer's residue is carried with the ticket's code review.

### What stays manual after tickets 90 and 89 (the reviewer's list, for the owner)

The seats' output and scratch folders and any clone outside the repository's worktree list; running `give` when a seat or a review returns; running the command that removes a stray; removing what an absent holder left before `reclaim` passes; removing a lock file left by a killed command; the one `make` in each project and the commit of its mark; anything done in a person's own terminal.

### Token use before the dispatch

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting, revision01 (`D90-1`) | 75 | 16315280 | 167081 | output over (110000 output, 23000000 processed) |
| Rule-only review of revision01 (`RR90-1`) | 78 | 20899102 | 171394 | output over |

## Read-back of revision02 (the owner's answer)

Bundle `90-1` was frozen before the read-back (commit `75855db8`): the manifest's `base` is `c61a61ff766e9a7577dfe2cd5bd1985c1fbd1286`, a commit of `cp/wave3` that holds the leaf of revision02 (`PLANNED`) and the bundle, and its `branch` is `cp/wave3-90-working-copy-slots`; no other byte of the bundle changed. The manifest's sha256 is `dabb94c071525e771a159f838389d4d4371d89bbbdc29680e557b0bcacbe3728`, and the lint gives `LINT PASS`.

The read-back was made by the released script: `READBACK WRITTEN sha256=b9c9f5c1db7d796958ddc02ab560fa06003e52b70681379c4ca4615a9614c68d` (147 lines, 18480 bytes; eight rows of the owner's words, forty-nine of what will be built, eleven of what will not). The control plane gave the owner the file with a short summary marked as its own and wrote that one word is enough. The read-back held no choice. The owner answered on 2026-12-30, in one message for the read-backs of tickets 87, 88 and 90: "三張都派，88兩個選擇照建議" (`REQ-20261120-044`, order item 0au). It is the confirmation; the bundle does not change.

## Dispatch of revision02

**The confirmation record** `doc/handoffs/2026/workflow-governance/bundle/90-1.confirmation.json` was written by the released script (`RECORD WRITTEN sha256=dabb94c071525e771a159f838389d4d4371d89bbbdc29680e557b0bcacbe3728`).

**The working copy.** `.worktrees/slot-03` on the new branch `cp/wave3-90-working-copy-slots` at the base, made by the control plane and unchanged by it; the dispatch forbids the seat a clone, a worktree or a copy of the project (order item 0an).

**RED0**: the base runner's `red` on the frozen bundle with that working copy: `49 failed`, each because the file of the ticket does not exist, `RED VALID`, exit 0; its scratch directory was empty after it and the working copy printed nothing for `git status --porcelain --ignored`. The runner's `check` printed `HEAD OK`, `BRANCH OK cp/wave3-90-working-copy-slots`, `STATUS CLEAN`, `CONFIRMATION OK` with the manifest's digest and `EFFORT OK high` from the control plane's own shell. The captures were not tracked and were removed after this record was written.

**LOOKUP** at the dispatch: `CANDIDATE` for tickets 18, 65 and 66, `LOOKUP PASS 3`; `map --check` passed (`MAP OK 286`).

**The state row** of the leaf is `IN_PROGRESS` with the manifest's digest, and the bundle lint with `--ticket` passes.

**The dispatch file** is `doc/handoffs/2026/workflow-governance/dispatch/JAS-90-1.yaml`, for a new `implementation-standard` seat in `.worktrees/slot-03`, run id `JAS90-1`, out directory `.worktrees/90-impl-out`. Its `steps` are those of the leaf's **Order** bullet. It is written from the dispatch files of the first seats of tickets 87 and 88, and three seats work at the same time (tickets 87, 88 and 90, in `.worktrees/slot-01`, `slot-02` and `slot-03`). Lines that are the control plane's and not the leaf's, beside those of the earlier dispatches: "running `worktree_slots.py`, or any command of it, with a `--repo` that is this repository, your worktree, the control plane's checkout or any folder that is not a scratch project" and the contract that says the same (the program's `give` cleans a folder and its `make` adds working copies; before the release none of it acts on this repository, the leaf's decision 8); and, in every dispatch from now on: the contract on `AGENTS.md` P0 (finite states as named types, an outside value turned into a typed value where it enters), which three new scripts of this wave did not meet; that the STATEMENT names every capture that is not of the last commit and holds only what the seat ran or read (finding S88-08); that a file written outside the seat's folders carries the run id and is removed (the first seat of ticket 87 left two); and, as the last step, that the working copy holds no cache folder.

## Revision03: the draft and bundle `90-2` (control plane, 2026-12-30)

Revision02 was implemented. Its seat returned `CHANGE_DETECTED` with the commit `12eaf5a6fa957ae3d96e8991a9a0b42d97d8ce65` (one acceptance case judges the line ends of a checked-out file and fails on the Windows job of CI), and the code review `R90-1` of that commit returned `CHANGES_REQUESTED` with twelve findings (`doc/reviews/workflow-governance/90-fixed-working-copy-slots-code-review.md`, with the control plane's disposition at its end). Revision03 is revision02 with the corrected case and the corrections that review asks for, pinned by acceptance cases: the same one closure, items A to F.

A ticket-drafting seat (run `D90-2`, profile `ticket-review`, model `claude-opus-5-5`, effort `high`) wrote the leaf of revision03 and bundle `90-2` from a request of the control plane (`.worktrees/90-draft2-out/D90-2_BRIEF.md`, not tracked) and from the two corrected and five new cases the reviewer left. The control plane copied the fifteen files in unchanged: the leaf, the manifest (sha256 `381697d76d74d695456de5745c85f0a5ece020e47fee9dabd3a70a997dd7a792`, `base` and `branch` `<AT_DISPATCH>`, `ticket.revision` 3; 8 cells, 60 cases with 60 sentences, 43 mutations, 12 `not_built` entries, 8 `owner_words`), four test files and nine data files.

### What revision03 holds beyond revision02

- The two corrected cases: the case that reads the reference turns CR LF into LF first (S90-08, the case that failed on the Windows job); the helper sets `GIT_CEILING_DIRECTORIES` for every case and the case of a folder outside git first asserts that git finds no repository there (S90-07).
- Eleven new cases with their sentences and twelve new mutations (M32 to M43): untracked files are seen whatever the clone's or the person's configuration says (S90-01); `give` cleans ignored files only, so a file written after its check stays and the slot stays held (S90-02); a clone at a slot path is a missing slot, is passed over by `take` and refused by `make`, and nothing in it is removed (S90-03); `make` refuses to remove a free slot above the count whose head has commits on no branch (S90-04); a switch that git refuses keeps the slot held (`give`) or free (`take`) and is named with git's own line, one case each (S90-05); a stray and a slot whose folder stands but is not a worktree are named with moving the folder away, one case each (S90-06); a control character in `--commit` or `--branch` is a usage error (S90-10); a branch that a free slot has gets a fix line a person can follow (S90-12); the line `HOST` of `report` (the owner's question). The usage case of `take` gains three values of `--lock-wait` (S90-11).
- The reference `data/worktree-slots.md`: the definition of a present slot; which variables the program removes and that every other one is kept; the sentences of S90-09 and of the review's two notes; every refusal and fix line above.
- S90-10 (`AGENTS.md` P0) is stated in the leaf with its evidence, the strict checker's cells and the code review's reading, naming the five places; no cell or gate was added.
- One new `not_built` entry (S90-09): settings a holder made on single files of a slot, or on which files are checked out there, are not cleaned and pass to the next holder.
- The leaf: "What revision03 corrects"; the MH line with what the next reviewer tries; a path a person walks, in words; the program of `12eaf5a6` named as starting material, on a new branch from the tip that holds this leaf; where pytest's temporary folder stands. Cell L1 names bundle `90-2`. The boundary block, the ownership blocks and D1 are unchanged.
- The owner's question (the line `HOST <path>: in the first host's own worktree folder; not a stray` in `report`, which does not fail the report) stands in the places the seat's report lists, so that it can be taken out: one sentence of reference section 7, one case with its sentence, mutation M43, and five places of the leaf.

### Lines a person reads that are new or changed (the seat's report, word for word)

- `STRAY <path>: a registered worktree that is not a slot; its folder is still there and is not a worktree`
- `fix: move the folder away, then: git -C "<top>" worktree prune`
- `fix: move the folder away, then the project's owner runs make again, which makes it again: "<python>" "<program>" make --repo "<top>"`
- `SHOW folder is not a worktree`
- `NOT_CLEANED slot-NN: <n> entries could not be removed` with git's first line as an entry, and `fix: finish or stop what git names above in "<slot path>", then run the command again; the slot stays held` (or `stays free` for `take`)
- `fix: that worktree is a free slot; detach it: git -C "<path>" switch --detach; then run the command again`
- `HOST <path>: in the first host's own worktree folder; not a stray`

### What the control plane checked of the draft

- Each of the fifteen files has a digest that the seat's report gives, holds no CR byte and ends in a line break. Unchanged against bundle `90-1`, byte for byte: the eight kept edits (`data/agents-worktree.new`, `data/agents-worktree.old`, `data/authority-correction.new`, `data/authority-correction.old`, `data/authority-lane.new`, `data/authority-lane.old`, `data/authority-residue.new`, `data/authority-residue.old`).
- The digest of every `tests` and `data` entry is that of its file. Every sentence and every `not_built` entry of bundle `90-1` stands unchanged in `90-2`; of the mutations of `90-1` only M14's sentence changed (`give` now cleans with `git clean -fdX`, so the old sentence named a command `give` no longer runs); `owner_words` and `seat` are equal to those of `90-1`. Each `owner_words` row occurs once as a first cell in the requirement file and holds its quotation.
- The seat's working copy printed nothing for `git status --porcelain --ignored` and its scratch folder was empty when looked at. This checkout was looked at too, because the program of this ticket cleans the repository it finds: `git status --porcelain` empty, the worktree list the main worktree and three slots, no mark file, the hooks folder and setting unchanged.
- Not repeated by the control plane (the seat's statements, for the rule-only review to check): the lint on a copy with `base` and `branch` filled (`LINT PASS`), the runner's `red` on that copy (`60 failed`, `RED VALID`), a prototype that passes the 60 cases and the strict checker on both platforms, the same 60 with all installed files in CR LF, the returned program failing exactly the eleven new cases and the changed usage case, each of the 43 mutations turning its case red by an assertion, one further wrong program per new case, the corrected case of a folder outside git passing with pytest's temporary folder inside a fixture repository that was unchanged afterwards. The new cases ran on Windows only.
- What the seat did other than the request: it names git's first line on standard error and not its last, because the last line git prints for a rebase names no cause and suggests making a copy; its fix line for S90-12 is not the reviewer's text, which holds only when that free slot is the lowest free one; it added a case for the `take` half of S90-05; one removal of its own used a variable in its path, on its own fixture.
- What other tickets rest on (the seat's statement, to be read again when ticket 89 is dispatched): every passage, line number and name that ticket 89 takes from the reference keeps its text and its number; lines 16 and 51 gain a clause beside the words it reads; one line is added at the end of section 9.

### Token use of the draft

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting (`D90-2`) | 136 | 46895392 | 171567 | over both (110000 output, 23000000 processed) by a wide margin: twelve findings, eleven new cases, 43 mutations and twelve wrong programs proved against a prototype, and the CR LF and ceiling runs |
