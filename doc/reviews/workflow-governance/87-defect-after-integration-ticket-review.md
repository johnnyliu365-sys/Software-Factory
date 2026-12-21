# Ticket 87 — rule-only review before dispatch

Ticket: `modules/tickets/workflow-governance/87-defect-after-integration.md`, with its bundle `doc/handoffs/2026/workflow-governance/bundle/87-1/`. Process tier: strict. A rule-only review is outside the `CodeReview.md` §5 count. Under the strict tier, the next revision applies the reviewer's exact fixes, and there is no third round (L-19).

## Revision01: the draft and bundle `87-1` (2026-12-21)

Ticket 87 is the ticket of theme T24 (`REQ-20261120-044`, order item 0ac (1), "1A"): a defect found after its ticket was integrated is recorded, and the records are counted per gate. The owner answered its three questions before the draft, with a sample of a record (order item 0ae (3): "T24-1A", "2A", "3A"), and kept it among the few tickets built before field numbers exist (order item 0af, "A"). It was drafted while ticket 86 is being implemented (order item 0ad (2)), against the layout after that release; the leaf says what must hold at its dispatch (ticket 86 `INTEGRATED`).

A ticket-drafting seat (run `D87-1`, profile `ticket-review`, effort `high`) wrote revision01 of the leaf and bundle `87-1` from a brief of the control plane (`.worktrees/87-draft-out/D87-1_BRIEF.md`, not tracked). The control plane copied the ten drafted files in unchanged: the leaf, the manifest (sha256 `07ad1475e5eec6d431b00786465cd01f81f057711a986d37dde2a8d70a7a2848`, `base` and `branch` still `<AT_DISPATCH>`; 8 cells, no edits, 19 mutations, 19 sentences, 8 not-built entries, 6 owner_words), three test files (a helper and two acceptance files, 19 cases) and five data files (the reference `defect-record.md` and two kept edits for the next release, each as old and new text). The leaf's 狀態 is `PLANNED`. Before the seat was started the control plane looked up the provider's current models (order item 0x, 2026-12-21): no newer model in the seat's tier, no change proposed.

### What the control plane checked of the draft

The ten files hold no CR byte and end in a line break, and none stood in the checkout before. Each of the six entries of `owner_words` names a row that occurs once as a first cell in the requirement file, and its quotation occurs in that row. The digest of each `tests` and `data` entry is that of its file. The seat's scratch directory is empty and the checkout was clean when it returned. The control plane did not run the acceptance tests or the red rule; the rule-only review does.

### What the drafting seat reports

- **The shape.** Ticket 87 is new and holds the record, its checker, who checks the gate entry, and the count (items A, B, C and E of the brief). Item D, the refusal by the bundle lint of a fix ticket that names a record and has no failing case, changes the bundle format and the lint, which ticket 83 owns (`ticket-ownership.md` section 5), so by the rules it is a reopening of ticket 83; the leaf's decision 4 describes it exactly (an optional key `defect_record` of schema 3 with an id and a case, one new lint line `DEFECT_CASE_MISSING`) and this bundle does not build it.
- **The record.** One JSON object per defect at `doc/defects/<year>/DEF-YYYYMMDD-NNN.json` with eleven required keys: the schema number, the id, the day it was seen, how it was found (in use, after a deployment, while a later ticket was worked on: no value for a review, which holds answer "2A" as far as a program can), where, what, the ticket that introduced it or null, the gate that should have refused it (the acceptance tests, the rule-only review, the code review, the floor, the read-back, or no gate), its kind (the twelve defect categories of `review-checks.md` and one for an unlisted kind), why it was missed, and the ticket that fixes it or null. The checker prints one line per defect of form and ends in `RECORDS PASS`, `RECORDS FAIL` or `RECORDS FAULT`.
- **The count.** `count --records DIR --repo DIR` prints one line per gate and per kind, a `REPEAT` line for each gate and kind that two or more records share, and a total with the number of records per integrated ticket.
- **Who checks the gate entry.** The review request of a fix ticket carries one line per record, and the reviewer writes one line that confirms or corrects the gate before its verdict block. The rule text is the reference's, and one bullet of `CodeReview.md` §3 is a kept edit for the next release. No program checks that the line exists.
- **Where the files wait.** `unreleased/` is closed by ticket 86's own acceptance test, and a new file under a published path breaks the match of the published commit (probed: the generator's `--verify-only` exits 1 and four kinds of test fail or skip). So the script, the reference and the two kept edits wait in `doc/handoffs/2026/workflow-governance/release-edits/87/`, as ticket 84's kept edits did, and the next release moves them.
- **Probes** in a disposable clone with bundle `86-1` applied by the seat's own script: the base runner's `red`, `19 failed`, `RED VALID`; with a throwaway prototype `19 passed`, each of the 19 mutations turned its case red, P1 `423 passed, 1 skipped`, V1 verified the clone's own pin; `mypy --strict` clean on the three test files; `LOOKUP PASS 3`, `MAP WRITTEN 281`, `OWNERSHIP PASS`; the lint passes once base and branch are filled in a copy.
- These are the seat's statements; the rule-only review repeats what it needs.

### Choices of the drafting seat where no rule decided

The folder the files wait in; the list of kinds; that only `INTEGRATED` counts as integrated; that the day a defect was seen is not after the day of its id; a limit of 500 characters for a free text; that a missing records directory is a usage error; an optional key of schema 3 for item D in place of a schema 4; the review line of item C in `CodeReview.md` §3.

### What rests on the brief and not on the owner's words

That only ticket 87 is drafted and item D is described; that no program checks the reviewer's line; that past defects are not recorded backwards; "small" and "smallest".

### The question the drafting seat leaves for the owner

How item D is built: as a reopening of ticket 83, by the rules, drafted after ticket 87 (the bundle of ticket 87 does not change); or inside ticket 87 by a recorded override of the owner, as tickets 82 and 77 were once reopened by override (the manifest, the leaf and the tests of ticket 87 grow). The control plane puts it to the owner with the three samples the seat made (a record, the lint's refusal, the count's output) before the rule-only review, because one answer changes bytes that the tests pin.

### Token use before the dispatch, so far

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting, revision01 (`D87-1`) | 97 | 24031853 | 124888 | no expectation is recorded for a drafting seat |
