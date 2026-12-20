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

### The owner's answers (2026-12-21)

The owner answered the nine questions in one message, "票86按建議" (`REQ-20261120-044`, order item 0ae, with each question as asked and the control plane's reading): 1A the version is 0.6.0; 2B before any push the control plane installs the new version once from a marketplace on this host and runs the whole chain from the installed place; 3C `README.md` gains a section on what is new and how a project starts; 4 the roadmap line as drafted; 5A the publication repository's default branch stays at 0.5.0; 6A the pushes are commands by hand, each shown with its dry run; 7A the fourteen registered rows stand until the anchor push; 8A what a project needs and this version does not ship is listed as steps by hand; 9B the ticket adds the index rows by which an agent in a project finds the new references. Answers 2B, 3C, 8A and 9B change the draft. Ticket 85 was integrated on 2026-12-20 at `a1ea35d91a492a15b0a84ddbc949b192bfca9bb1`, so the probes that revision01 ran against a stub can be run with the real script.

## Revision02: the answers and the new base (2026-12-21)

A new ticket-drafting seat (run `D86-2`, profile `ticket-review`, effort `high`) revised the leaf and bundle `86-1` at `cp/wave3` `cdb30b0469a99430650bd7d5e43f64d5c7f5a8b5`, from a brief of the control plane (`.worktrees/86-draft2-out/D86-2_BRIEF.md`, not tracked). Before the seat was started the control plane looked up the provider's current models (order item 0x, 2026-12-21): no newer model in the seat's tier, no change proposed. The control plane copied the 65 files in unchanged: the leaf (revision02), the manifest (sha256 `c8e428cf153847c64e7c57b45d51ab13d160ab94881b17ff5c143e2d09c12d92`, `ticket.revision` 2, `base` and `branch` still `<AT_DISPATCH>`; 17 cells, 29 edits, 16 mutations, 9 sentences, 9 not-built entries, 5 owner_words), the acceptance test file (9 cases), 14 new edit files, and 47 bundle files that are byte for byte revision01's.

### What the control plane checked of revision02

The 65 files hold no CR byte and end in a line break; three differ from revision01 (the leaf, the manifest, the acceptance test file), fourteen are new and none was removed. Each of the five entries of `owner_words` names a row that occurs once as a first cell in the requirement file, and its quotation occurs in that row; the fifth is the answer "票86按建議". The digest of each `tests` entry is that of its file. The seat's scratch directory is empty and the checkout was clean when it returned. The control plane did not run the acceptance tests or the red rule and did not read the 29 edits; the rule-only review does.

### What the drafting seat reports

- **2B, the install before any push.** It is a step of the control plane in the 正式環境移植 SOP, after integration and before the tag check, not a cell of the implementing seat. It follows how ticket 77 isolated its installs (`ci/acceptance/lifecycle.py`): a new configuration directory, an allow-list of inherited variables, the home directories pointed into the run directory. It archives the pinned commit, writes a marketplace file with a local source, adds the marketplace and installs with the host CLI in that isolated configuration, reads the installed place from the host's own record, and runs the acceptance test with a new variable `WAVE4_RELEASE_INSTALLED` that makes the package cases run from that copy (only if it holds every pinned file byte for byte and nothing else). It compares the digest of the owner's own installation record before and after. Any command that does not print what the step names stops the release before a push is shown to the owner. The seat ran no install, as its brief required; it probed the archive, the marketplace file, the isolated environment and the test with the variable (`9 passed`; `3 failed` with one changed byte). Unproved before the pushes, and said so in the leaf: the shipped source and the `marketplace` branch (the smoke install after the pushes), the upgrade from 0.5.0, the other host CLI, a session that loads the plugin.
- **3C and 8A, the README section.** A new section 9, "0.6.0 新增什麼、怎麼開始用", before the roadmap (which becomes 10; authors 11), as exact edits, with one more exact edit in `tests/test_plugin_payload_boundary.py`, which counts the sections. It lists as steps by hand: the two ownership blocks of a ticket, the pre-push hook with `core.hooksPath`, the CI gate step, and the project's own copy of `ticket_ownership.py` with `spec_bundle_runner.py` beside it. A new case checks its place, that every path it names is a published file, that the cited sections exist, that the hook and the CI file are not in the payload, and that the published template lacks the blocks. What each item does is prose only.
- **9B, the index rows.** Two rows in the 流程索引 of `AGENTS.md` (a bundle row linking three references and an ownership row linking `ticket-ownership.md`), above the SPEC and ticket row. `AGENTS.md` moves from `forbid` to `modify` in the boundary; `tests/test_entry_read_only_lookup.py`, which pins the whole table, gets three exact edits. `Workflow.md` stays forbidden: a router row would be a routing rule. A new case checks that the rows stand in the table, that every link is a published file and that all four references are reached.
- **Probes at the new base with the real script:** the lint on the bundle with base and branch filled in a scratch copy, and on the six frozen bundles, `LINT PASS`; the base runner's `red`, `9 failed`, `RED VALID`; with the moves and edits applied, the acceptance tests `9 passed`, P1 `528 passed, 1 skipped`, P2 (the 21 files of tickets 83 to 85) `591 passed, 1 skipped`, `mypy --strict` clean; the generator twice the same publication commit and `--verify-only` passed; the payload scan passes; M13 to M16 applied by hand each turned its case red; `lookup` prints `LOOKUP PASS 50` (ticket 79 is new among the candidates), `MAP WRITTEN 280`, `OWNERSHIP PASS`. In a clone without the anchor exactly the seven registered tests fail, so the fourteen rows stand as answered (7A).
- These are the seat's statements; the rule-only review repeats what it needs.

### Choices of the drafting seat where no rule decided, shown to the owner with the read-back

1. "裝一次" is read as one host CLI, the one the control plane runs in; the other host is left to the smoke install after the pushes.
2. The marketplace entry of the trial install is written from the development marketplace file with a local source.
3. A marker folder that the host writes into an installed copy is allowed when the installed copy is compared with the pin.
4. The README and index cases judge what is published by the payload declaration and not by the pinned commit, so that they pass in CI before the anchor is pushed.
5. The index rows stand in `AGENTS.md` only.

### What rests on the brief and not on the owner's words

The content of the README section follows the sample release note that the control plane showed the owner with the nine questions; the requirement row says that a sample was shown and does not quote it. "約 1 小時" is the option's text, and that "我" is the control plane is the control plane's reading in the row.

### One finding beyond the brief, shown to the owner with the read-back

No published file states the grammar of the `johnny-boundary` block: it stands only in the development `modules/tickets/TEMPLATE.md`, and the lookup and the gate in a project need the block. The seat recorded it as a not-built entry and in decision 13, as part of the template block that answer 8A leaves for later. Publishing the grammar in this ticket would change the README section and add a published file, which are bytes the tests pin.

### Token use before the dispatch, so far

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting, revision01 (`D86-1`) | 121 | 33679335 | 165681 | no expectation is recorded for a drafting seat |
| Drafting, revision02 (`D86-2`) | 115 | 30243371 | 149109 | no expectation is recorded for a drafting seat |
