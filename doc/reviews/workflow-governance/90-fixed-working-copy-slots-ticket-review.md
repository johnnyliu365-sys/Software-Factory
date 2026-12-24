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
