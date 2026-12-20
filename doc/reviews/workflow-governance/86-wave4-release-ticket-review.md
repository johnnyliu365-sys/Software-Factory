# Ticket 86 — rule-only review before dispatch

Ticket: `modules/tickets/workflow-governance/86-wave4-release.md`, with its bundle `doc/handoffs/2026/workflow-governance/bundle/86-1/`. Process tier: strict. A rule-only review is outside the `CodeReview.md` §5 count. Under the strict tier, the next revision applies the reviewer's exact fixes, and there is no third round (L-19).

## Revision01: the draft and bundle `86-1` (2026-12-20)

Ticket 86 is the release that the owner decided on 2026-12-20 (`REQ-20261120-044`, order item 0ab (2), "2A"): what wave 4 has built is released as a new version once ticket 85 is integrated. It was drafted while ticket 85 was being implemented (order item 0ad (2)), against the files that bundle `85-1` fixes; the leaf says what must hold at its dispatch (ticket 85 `INTEGRATED`, its files at their paths).

A ticket-drafting seat (run `D86-1`, profile `ticket-review`, effort `high`) wrote revision01 of the leaf and bundle `86-1` from a brief of the control plane (`.worktrees/86-draft-out/D86-1_BRIEF.md`, not tracked). The control plane copied the 51 drafted files in unchanged: the leaf, the manifest (sha256 `a09900848a905c3296880f2a36ceb495f2155c2078b0b46378fd867048a6b6c7`, `base` and `branch` still `<AT_DISPATCH>`; 17 cells, 22 edits, 12 mutations, 6 sentences, 7 not-built entries), one acceptance test file with a sample bundle of four files, and the old and new text of each of the 22 edits. The leaf's 狀態 is `PLANNED`. Before the seat was started the control plane looked up the provider's current models (order item 0x, 2026-12-20): no newer model in the seat's tier, no change proposed.

### What the control plane checked of the draft

The 51 files hold no CR byte and end in a line break, and none stood in the checkout before. Each of the four entries of `owner_words` names a row that occurs once as a first cell in the requirement file, and its quotation occurs in that row. The digest of each `tests` entry is that of its file. The seat's scratch directory is empty. The control plane did not run the acceptance tests or the red rule and did not read the 22 edits; the rule-only review does.

### What the drafting seat reports

- One new ticket, 86, version 0.6.0 by semantic-version order (`doc/runbooks/release.md`). Eight files move from `unreleased/` and its README is deleted; 22 exact edits follow the carried rows, with two needs that no carried row foresaw (the payload scan refused two path tokens of `spec-bundle.md`; the gate-contract test requires the scripts README to name and count every script).
- With the moves and edits applied in a scratch clone, the moved lint passes the six frozen bundles, ticket 83's tests gave `356 passed, 1 skipped` and ticket 84's `151 passed`; the generator built the same publication commit twice and `--verify-only` passed. The base runner's `red` on the six acceptance cases: `6 failed`, `RED VALID`. `lookup` prints `LOOKUP PASS 49`; `map --write` prints `MAP WRITTEN 280`.
- The proof of the installed version: the test extracts the commit that the marketplace pins into a new directory and runs the lint, `show`, `record`, the runner's `check` and the ownership lookup there on a sample bundle. Ticket 85's script did not exist when the seat ran, so `show` and `record` ran against a stub; they are not proved until ticket 85 is integrated.
- In a clone without the publication anchor, as CI sees it before the owner's push, seven tests fail, as four did before the 0.5.0 anchor was pushed; the bundle adds fourteen registered rows that are removed after the push.
- These are the seat's statements; the rule-only review repeats what it needs.

### What rests on the brief and not on the owner's words

"A move changes paths only"; the third not-built entry; "the smallest release a user can install and use"; that the pushes are the owner's commands after the integration (also the precedent of ticket 71).

### Questions the drafting seat leaves for the owner

Nine, put to the owner in one round before the rule-only review (order item 0ad (2)): the version number; how much of ticket 77's install lifecycle is repeated; where a release note for users stands; the roadmap line of the README; whether the publication repository's default branch moves; pushes by hand with a dry run or by a script that does not exist yet; fourteen registered CI rows until the anchor push; what a project gets to start with (the published template has no ownership blocks, no hook file and no CI step); and how a project's agents find the new references (the process index of `AGENTS.md` and the router of `Workflow.md` have no row for them).

### Token use before the dispatch, so far

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting, revision01 (`D86-1`) | 121 | 33679335 | 165681 | no expectation is recorded for a drafting seat |
