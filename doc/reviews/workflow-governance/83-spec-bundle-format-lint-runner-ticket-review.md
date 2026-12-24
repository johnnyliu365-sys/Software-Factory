# Ticket 83 — rule-only review before dispatch

Ticket: `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, with its bundle `doc/handoffs/2026/workflow-governance/bundle/83-1/`. Process tier: strict. A rule-only review is outside the `CodeReview.md` §5 count. Under the strict tier, the next revision applies the reviewer's exact fixes, and there is no third round (L-19).

Revision01 was drafted for the control plane by a seat, from the read-only inventory at `4ab6cfa7` and the owner decisions of 2026-12-03 ("1B", "2B", "3A", "4A"), and committed by the control plane at `b2e597fa`. By owner decision "2B" the drafting seat also wrote the acceptance tests of the bundle, and this review judges them.

The reviewer's summary and findings table follow unchanged. Its fix texts (one subsection per finding, with the old and new text or a diff) are 1,156 lines; they stay in `.worktrees/83-rr-out/SECTION.md` with the reviewer's proposed files and captures, and are not tracked, because revision02 holds every one of them.

## Revision01 (commit `b2e597fa`), independent `ticket-review` seat

**verdict: CHANGES_REQUESTED**

Run id `RR83-1`, model `claude-opus-5-5`, effort `high`. The seat changed nothing in the repository. It worked in a disposable `--no-hardlinks` clone at `b2e597fa` under `.worktrees/83-rr-scratch/`, which it removed before returning. Every test change below was type-checked with `mypy --strict --python-version 3.11` (clean) and run at the base in that clone.

It found correct:

- **Template and gate.** Every fixed field of `modules/tickets/TEMPLATE.md` is present, in order, and no field is invented. `read_boundary` reads the block as `DECLARED`. `evaluate_change` admits all eleven paths of D1 (with `tests/test_spec_bundle_unit.py`). The ten `create` paths are absent at `b2e597fa` and `.gitattributes` is present. `is_payload_path` is false for every path. The longest path has 84 characters, under the cap of 120 in `tests/test_tracked_path_length.py`.
- **The acceptance tests at the base.** The three test files collect 94 cases at `b2e597fa`, and all 94 fail. Each failure is an `AssertionError` that comes from the missing script (`can't open file`, or exit 2 where the test wants 0, 1 or 3). `mypy --strict` is clean. There is no `Any` and no `type: ignore`. The tests call the scripts only as command lines.
- **Host and platform.** The tests use `tmp_path` for every repository, bundle, lock and scratch directory. They pass `-c core.autocrlf=false` to git, set their own git identity, use forward slashes, and do not name `C:/Temp`, a code page or the network. The lock tests leave 60 seconds of margin and wait at most one second, so they do not depend on timing.
- **Parity.** The parity test judges each change with the gate's own `read_boundary` and `evaluate_change`, not with a copied table, and its main table reaches all seven verdicts.
- **The `.gitattributes` edit.** The old text occurs once at the base, the file ends in LF, and `git check-attr text` gives `unset` at any depth of a bundle and `unspecified` for `bundlex/a.md` and for a `bundle/` one level too high or too low.
- **Nothing published changes.** A tree with exactly the ten D1 paths (stub scripts) keeps these files green: `test_governance_consistency`, `test_plugin_payload_boundary`, `test_tracked_path_length`, `test_ticket_status_pipeline`, `test_state_file_templates`, `test_gate_index_pins` and `test_plugin_publication`. Each was run alone. So `unreleased/` collides with no sweep. The citations in decision 1 are right: `plugin_publication.py:463-482`, `:805-832`, `:1148-1157`, `tests/test_plugin_publication.py:798-808` and `tests/test_plugin_payload_boundary.py:143-157`.
- **The receipt checkers.** `receipt_check.py:17-19` holds the three script paths and `:131-132` the single-`F1` check, as the leaf says. `evidence_gate.py` reads every `exit=` line of a capture and compares them with the `exit:` field joined by `,`. That matches reference section 5.7.
- **M1.** Each of the twelve mutations would turn the named test red, by reading the test.
- **Quotations.** The quotation of the 2026-11-26 T20 row and its row name are byte-identical in the leaf and the manifest, and so is the 2026-12-03 row name in the leaf.
- **The seat instruction** passes `dispatch_lint.py`.
- **Ownership of `.gitattributes`.** Ticket 57 is its latest owner, and a new line for a tree no ticket owns is new work, not a reopening of 57.
- **Owner's words to tests and data.** Each promise that order item 0h gives ticket 83 has a home:
  - T20 (1), a typed manifest: reference sections 2 and 3, and every lint test. For the boundary and the tier, see S83R-15.
  - T20 (2), fixed texts named by path and digest: `data` and `edits`, `test_digest_mismatch`, `test_an_edit_digest_is_checked_too`, the install tests, and `INSTALLED` and `EDIT` in the verify tests.
  - T20 (3), tests the seat may not change: `tests`, X1, and `test_verify_refuses[test-changed]`. For "failing at the base", see S83R-02 and S83R-03.
  - The runner's steps: checking the worktree (the `check` tests), running the cells (the `run` tests) and building the receipt (the `receipt` tests). The mutations are ticket 85's.
  - The seat's fixed template: `data/spec-bundle-seat-instruction.md`. See S83R-04.
  - The owner's words quoted in the bundle: `owner_words` and `OWNER_QUOTE_EMPTY`.
  - A bundle outside the writable boundary with its digest on the state row: reference section 1, `STATE_DIGEST` and `verify`.
  - T19 (2): `run`, the step-line assertions and `receipt`.
  - T19 (4): the manifest.
  - "3A": the install and verify tests.
  - The control plane's statements in the 2026-12-03 row that the owner let stand: `boundary` and the parity test ("the boundary check is part of the runner"), and `input_digest`.
  - Kept although no owner word asks for them: the host lock as a runner rule, because F0 and F1 need it and it is the host's practice (`JAS-82-4.yaml`); and exits 0 to 3, the convention of every gate script.
  - Nothing of tickets 84 or 85 is pulled in.
- **Hand dispatch.** X1, X2 and D1 check the candidate without the candidate's code, and P9 and E1 are frozen or existing checkers, so a defective runner cannot pass its own receipt. L1 is circular, but the lint tests carry it. Once S83R-03 and S83R-13 give the run order and a defined RED, every cell can be run as written.

| id | severity | kind (T21) | location | finding |
| --- | --- | --- | --- | --- |
| S83R-01 | major | (a) | leaf 實作者, 角色指派, decision 5; manifest `seat` | `implementation-elevated` without the runbook's rules 3 and 4: the ticket can be split, there is no `HardTicketAssessment`, and an elevated ticket binds `elevated-review`, not `ticket-review`. The T18 (4) quotation drops "as `doc/runbooks/dispatch-model-profile.md` already says" |
| S83R-02 | major | (a) | leaf "Not in this ticket", decision 4 | The red step is given to ticket 85, but order item 0h does not list it for 85. The cut rests on a 900-line limit that has no home, and `ticket-decomposition.md` says source-line count is not a decomposition criterion |
| S83R-03 | major | (b) | leaf RED; reference 5.4 | The RED cell reads as the first red that `implementation-tdd.md` and the template forbid for new behaviour, and the capture of three runs is not defined. "report of seat D83-1" is not in the repository |
| S83R-04 | major | (b) | reference 5, 5.5; seat instruction; leaf items 3 and 5 | `--lock-root` falls back to the system temp directory, which differs per session, so the runner does not exclude this host's seats. Two more gaps in the seat instruction: it passes `--scratch` and `--run-id` to every group although only `run` takes them (exit 3), and it gives no `--tool` for `receipt` |
| S83R-05 | major | (b) | reference 5.6; `test_verify_refuses` | `git diff --raw` without `-z` quotes non-ASCII paths, and the mode judged is unstated. No verify test turns on a mode or a non-ASCII path, so a `--name-status` runner with a fixed `100644` passes |
| S83R-06 | minor | (b) | reference 5.1; runner tests | A capture does not say which streams it reads, what standard input and environment the cell has, or what exit a signal gives. A line of four backticks, or a line `exit=<n>` in the output, can make the capture impossible to put in a receipt or ambiguous. LINT's silence on a pass is pinned by the tests but not stated. `{head}` and the scratch refusal have no test |
| S83R-07 | minor | (b) | reference 5.7; receipt tests | Four of the five receipt refusals have no red case. The `## <ID>` heading and the `cell: STATEMENT` line that `evidence_gate.py` needs are not stated, nor the base of the line number |
| S83R-08 | minor | (b) | reference 2, 4; lint tests | `branch` has no rule, although `BAD_VALUE` lists it. Eleven `BAD_VALUE` items have no red case. The precedence of `PATH_ESCAPES` over `FILE_MISSING` is pinned by a test but not stated. Two usage errors have no test |
| S83R-09 | minor | (b) | reference V1, V7; lint tests | V1 admits `docs/notice.md:stream`, which `install` writes to an alternate data stream on Windows, and it admits reserved names and trailing dots. V7 reads `/` only as a separator and admits `env bash -c` and `.bat` files |
| S83R-10 | minor | (b) | reference 5.5 | Two processes that find the same stale lock can remove a fresh one. A rename or removal that fails under Windows share-mode (pitfall B2) has no stated outcome |
| S83R-11 | minor | (a) | reference 1 | "A committed bundle is never rewritten" is untrue of this bundle, which is committed as a draft and changed at dispatch and in revision02 |
| S83R-12 | minor | (b) | manifest cell L1; leaf L1 | L1 waits for absolute paths of the control plane's checkout. The relative path `../../` reaches the same files on every host, because `AGENTS.md` fixes every worktree at `.worktrees/<id>` |
| S83R-13 | minor | (b) | leaf decision 2, 完成定義; reference 1 | The state row's token pins the manifest. A dispatch file of this ticket would need the same single token (R7), and the template row and the digest rule of the tickets README, both ticket 75's, still say "dispatch file". The ownership lookup names 57 and 76 only |
| S83R-14 | minor | (a) | leaf owner's words, what the owner will see | "3A" loses "only the independent review stays", and "judged by it (`verify`)" reads as if the runner replaced the review |
| S83R-15 | minor | (b) | leaf decisions | T20 (1) puts the boundary globs and the tier in the manifest. The bundle keeps the boundary in the leaf and maps "tier" to `seat.profile` without saying so |
| S83R-16 | minor | (b) | manifest P1; leaf TDD 4 | `tests/test_state_file_templates.py` pins `.gitattributes` (ticket 57) and is not in P1. In the reviewer's scratch a CRLF `.gitattributes` blob turned three of its tests red |
| S83R-17 | low | (b) | leaf "Not in this ticket"; `data/unreleased-README.md` | "moves each file under `unreleased/` to the same path without the prefix" would move `unreleased/README.md` onto the root `README.md`. No release step reads this leaf. "whose first line" is line 3 |
| S83R-18 | low | (b) | parity test; reference 5.8 | The coverage check compares with a copied list, so a new gate refusal stays unseen. Where the block sits (mid-line, CRLF, the first of two, a space after the name) is not tested. An empty path after the second colon is judged but not stated |
| S83R-19 | low | (a) | leaf "The problem" | "that a seat applies by hand" and "Nothing checks ... except a review" go beyond the row |
| S83R-20 | low | (c) | manifest `owner_words`, `ticket.revision` | `row` adds ", question N" to the row's name. `revision` stays 1 for revision02 |
| S83R-21 | low | (b) | lint and support tests | `_leaf` uses `write_text`, which writes CRLF on Windows and LF on Linux. The git helper does not turn off `commit.gpgsign` from a host's config |
| S83R-22 | low | (a) | leaf item 8, decisions 1 and 4 | Statements rest on clones and a prototype that were not kept |

## What the rules permit for the builder (S83R-01)

- **`implementation-standard` with `ticket-review`** is lawful without an owner decision (runbook selection rule 2). The reviewer's texts apply it, and revision02 carries it.
- **A split into ticket 83 (format and lint) and ticket 83b (runner and receipt builder)** is lawful without an owner decision: order item 0h's content and order stay the same. The reviewer gave both boundary blocks and the test split.
- **`implementation-elevated`** is not lawful as things stand: the ticket can be split (rule 3), and elevation needs a `HardTicketAssessment`, an `elevated-review` seat and an `elevated-review` entry in the host's expectation file, which only the owner can add (rule 4).

## Revision02

Revision02 applies the reviewer's texts word for word.

- **The leaf.** A script read each old and new text block from the reviewer's section and replaced it; each old text occurred exactly once. The three texts the reviewer gave as additions were placed where it said: two M1 lines after the last M1 item, one bullet after the bullet on `dispatch_lint.py`, and decision 6 after decision 5.
- **The bundle.** The manifest, the reference, the seat instruction, the `unreleased` README and the four test files are the reviewer's files, byte for byte; the reviewer's diffs describe them. The two `.gitattributes` data files did not change.
- **One change of the control plane's own:** the Agent Context binding row says revision02.
- **Not applied yet:** the carried row of S83R-17 is appended to `REQ-20261120-044` when the ticket is dispatched, as the reviewer's text says.
- **The tests after the change:** 129 cases (94 before). The reviewer ran them at `b2e597fa` in its own clone: all collect, all fail because the scripts do not exist, and `mypy --strict` is clean.

## Questions only the owner can answer

1. **Which model builds ticket 83?**
   - A (the rules' default, and this review's text): the standard model. It costs the least, and the tests fix what must be built. The risk is that a large ticket takes a second round.
   - B: split it into two tickets, the checker first and then the runner. Each is smaller, but there are two dispatches and two reviews, about a day more of control-plane time.
   - C: the strongest model, as an exception you grant. The rules would otherwise require the split first and a top-tier reviewer as well. This option has the highest token cost.
2. **The automatic proof that the tests fail before the work starts:** it is not in ticket 83, and your list for ticket 85 does not include it.
   - A: add it to ticket 85, about 60 lines more there.
   - B: a small ticket of its own after 85.
   - C: keep it a manual step.
3. **Ticket 75's wording.** The template and the tickets README say that the digest on a ticket's state row is the digest of its dispatch file. With bundles it can be the digest of the bundle's manifest.
   - A: reopen ticket 75 now, by your override, for this one-sentence change.
   - B: wait until ticket 84 adds the rule for reopening. Meanwhile each bundle ticket says in its own text which file its digest pins (this review's text).

## Read-back, and revision03 (owner decisions)

On 2026-12-03 the control plane gave the owner the plain-language read-back of revision02 and, as the owner had asked, a table that sets the owner's words beside the control plane's brief to the drafting seat. The owner answered the three questions above: "1C", "2A", "3B" (`REQ-20261120-044`, row "Owner decisions 2026-12-03 (ticket 83 after its rule-only review and read-back, "1C", "2A", "3B")"; order item 0i).

Revision03 changes only what those answers decide, and it is not reviewed again (L-19: no third round):

| Answer | Change in revision03 |
| --- | --- |
| "1C" | 實作者, 角色指派 and decision 5 name the `implementation-elevated` seat; the Owner override record holds the exception and its scope; the manifest's `seat` is `implementation-elevated`, `claude-opus-5-5`, `high`. The reviewer stays `ticket-review` |
| "2A" | The bullet on the red step under "Not in this ticket" names ticket 85 |
| "3B" | The bullet on ticket 75's wording says it follows ticket 84's reopening rule |
| (form) | The Agent Context binding row and the manifest's `ticket.revision` say 3 |

The acceptance tests, the reference, the seat instruction and the data files are those of revision02, byte for byte.

## Dispatch

The control plane told the owner how it read "1C" (the split and the higher review seat are both set aside, and the reviewer stays `ticket-review`) and what revision03 changed. The owner answered "派" (2026-12-03).

Bundle `83-1` was then frozen: the manifest's `base` is `72aca4a1f0001ceb9d415c6cf4dca949d7673914`, its `branch` is `cp/wave3-83-bundle`, and it holds the sha256 of every other file of the bundle. The manifest's sha256, `706b6d10f0219b9d44813c21851feee66656bc15120e6990de31255092339c23`, stands on the ticket's state row. The ticket was dispatched by hand, because the runner does not exist at the base, as `doc/handoffs/2026/workflow-governance/dispatch/JAS-83-1.yaml` (linted without `--ticket`, because the state row holds the manifest's digest) to an `implementation-elevated` seat (model `claude-opus-5-5`, effort `high`) in `.worktrees/83-bundle`. The carried row of S83R-17 was appended to `REQ-20261120-044` in the same commit.

## Left for later tickets (the reviewer's list; not findings)

- A cell longer than 45 minutes loses the host lock, because nothing refreshes owner.txt while it runs (T13 measured 16 to 27 minutes for a full suite).
- A cell has no time limit.
- The test helper `git_env` passes on any `GIT_DIR` of the calling process.
- V1 does not cap a path's length, so a bundle under a long feature name can pass the lint and still fail `test_tracked_path_length.py`.

## Reopening, 2026-12-11: revision04 and bundle `83-2`

Ticket 83 was reopened from `INTEGRATED` at `50b8dacfa5d293df51a8fb1cc2b3e071012f4529` by section 5 of `unreleased/skills/johnny-project-takeover/references/ticket-ownership.md` (`REQ-20261120-044` order items 0q and 0r; the owner's "A" of 2026-12-10 and "C" of 2026-12-11). Revision04 of the leaf and the bundle `doc/handoffs/2026/workflow-governance/bundle/83-2/` were drafted for the control plane by a seat (run `D83-2`) and committed at `e95493af`, with the rebuilt ownership map. By owner decision "2B" the drafting seat also wrote the acceptance tests, and this review judges them. The scope question was asked of the owner before the drafting (order item 0r); no second drafting run was needed.

The control plane's brief to the drafting seat carried four readings that are not the owner's words, and the control plane told the owner each of them when the drafting started: the form of the confirmation record is fixed by this revision, because it comes before ticket 85; a mutation is named in the bundle and its patch is written by the implementing seat after its commit; the two sentences of the seat instruction are taken here by the ownership rule; and a `check` that reads the seat's model and effort stays with the seat-cost rules ticket (order item 0o). The drafting seat reported that the fail-closed routing of `skills/johnny-project-takeover/references/ticket-decomposition.md` gives `SPLIT_REQUIRED` for this revision; the control plane put that to the owner on 2026-12-11, before the review returned (below).

The request to the reviewer was ordered by REQ-044 T19 levers (7) and (8), applied by hand: nine mechanical checks first, then the reading, each file once, and the two scripts of the base not read whole. The control plane estimated the required reading at about 54,000 tokens over about 54,000 of fixed context, under the mark of lever (8), so one seat did the review.

The reviewer's summary, findings table, rulings, questions and residue follow unchanged. Its fix texts (one subsection per finding, with the old and new text or a diff) are 299 lines; they stay in `.worktrees/83r-rr-out/SECTION.md` with the reviewer's scripts and captures, and are not tracked, because revision05 holds every one of them. The two row texts the reviewer wrote for the requirement file are in that file's "Carried from wave 3".

## Revision04 (commit `e95493af`), independent `ticket-review` seat

Run id `RR83-2`, model `claude-opus-5-5`, effort `high`. Read-only on the repository; scratch clone `.worktrees/83r-rr-scratch/clone-RR83-2` of `e95493af` (removed). Captures: `.worktrees/83r-rr-out/RR83-2_*`.

**verdict: CHANGES_REQUESTED**

The bundle encodes the owner's words closely. The changes are ten fixes of text and tests. No finding changes `pass_at_base` or `mutations`.

### What is correct

- **Boundary (A1).** `read_boundary` gives `DECLARED`. `evaluate_changes` admits the D1 list, with and without `M tests/test_spec_bundle_unit.py`. Every `modify` and `create` entry is in that list; no entry is admitted with another kind or as a delete. Every `modify` path exists at `e95493af`; no `create` path does. No path is in the payload of `.claude-plugin/plugin.json`. The longest path, the record's included, is 84 characters (cap 120). (`RR83-2_a1.txt`)
- **Template (A2).** The 19 rows of the table and the sections are the template's, in its order. `### Items`, `### Not in this revision` and `### Decisions` are free subsections under 使用者拍板. `WorkProgress：不適用` stands in 49 other leaves.
- **Quotations (A3).** The 8 `owner_words` entries: each `row` is the first cell of exactly one row of the requirement file, and each `quote` is a substring of that row. All 46 quoted strings in the leaf occur in the requirement file byte for byte. (`RR83-2_a3.txt`)
- **State row and blocks (A4).** The 狀態 row has the form of `ticket-ownership.md` section 5 item 2. `50b8dacfa5d293df51a8fb1cc2b3e071012f4529` is the commit the integration record names for revision03. My own script from section 3 and `ticket_ownership.py lookup` both give tickets 18, 65 and 66: `LOOKUP PASS 3`. `map --check`: `MAP OK 278`. (`RR83-2_a4*.txt`)
- **Bundle, filled (A5).** The base lint without `--ticket` prints the five lines decision 8 names and `LINT FAIL (5)`. With `--ticket`, a sixth line `STATE_DIGEST` appears, as expected before dispatch. `dispatch_lint.py` on the filled seat instruction: `LINT PASS`. With `tests` and `data` installed at the base, these all pass: runner 34, parity 24, ownership gate 53, map 49, push 33, unit 16, payload 56, governance 79, path length 19, status pipeline 24, publication 76, mutation gate 62, and `test_spec_bundle_unit.py` 21. V1 prints `verified e08e82d3373547a5448040638fb22b1810dc9cf3`.
- **RED0 (A6).** Collection of the seven files exits 0 with 159 cases. The run gives `65 failed, 94 passed`. The `PASSED` set equals `pass_at_base` exactly. There is no `ERROR`, `SKIPPED`, `XFAIL` or `XPASS` line. Each failure comes from absent behaviour: lint `LINT PASS` or `UNKNOWN_KEY` (schema 2 is absent); `check` exits 0 with no record; `red` is a usage error; mutate, receipt and notes fail at `install` of a schema 2 bundle, or on the old RETURN.md, or on `{tmp}`. `mypy --strict --python-version 3.11`: clean on 8 files. There is no `Any`, `cast` or `type: ignore`, and no host path, code page, identity, network or timing dependency. (`RR83-2_a6_*.txt`)
- **Receipt line (A7).** I wrote a receipt by hand at `e95493af` whose three run cells carry `expect_exit:` after `exit:`. `evidence_gate.py` gave `cells=3 defects=0`, both with the three tools and with E1's two. `receipt_check.py` gave `receipt defects: 0`. (`RR83-2_a7.txt`)
- **Record path (A8).** `git check-attr` gives `text: unset`, from `doc/handoffs/*/*/bundle/** -text`. An uncommitted record shows as `?? doc/handoffs/2026/workflow-governance/bundle/83-2.confirmation.json`. Once added, its bytes are kept, CR LF included. No test, lint or index pin walks `doc/handoffs/` bundle directories. The bundle lint's `FILE_UNLISTED` does not see it, because the record is beside the directory, not in it.
- **Two doors (A9).** These were started with `subprocess` and no shell, by absolute path. `probe.bat ` ran the batch through `cmd.exe`. With `probe.bat.`, `cmd.exe` itself started and reported the name as not found. `tools:probe` failed with `WinError 193`, which means Windows tried to load the stream as a program. `GIT~1` names `.git` in a plain clone here (`samefile` true). So V7's stripping of dots and spaces, its refusal of `:`, and V1's `[^/]*~[0-9]` close what row 81 names, no more and no less. (`RR83-2_a9*.txt`)
- **Written-in choices (10d).** I checked each against the base. They match the base: `verify`'s two `BOUNDARY` lines (`spec_bundle_runner.py:964-972`); the lint exits passed on (`:352`); LINT.txt on a pass (`:348`); `WRONG_TYPE` for a seat value (test passes at the base); the check lines in INSTALL.txt (`:431-458`); V2's resolution (`spec_bundle_lint.py:322-324`); the release after a failed read (`:606-609`); and the 30 attempts (`:58`). `MANIFEST_INVALID` for an integer past the digit limit and for deep nesting is also base behaviour (probed). The one exception is RETURN.md (S83R2-04).
- **Mutations (14).** I read each of M01 to M19 against its test. Each can turn its named case red.
- **Four readings (13).** (b) is stated in item G. It holds more firmly than stated: order item 0k says ticket 84 does not change the seat instruction, "which ticket 83 owns". (c) is in the text of order item 0r itself. (d) is stated in decision 4 and reference 5.2, and it is the plain reading of 0r ("the bundle the seat was given"). For (a), see S83R2-03.
- **Carried rows.** Row 84 is met: section 5.8 and the 17 contract cases cover it, M19 is red there, and the cases pass at the base. Row 85 is met by its last sentence only: `scratch_names` and `clone_git`.

### Findings

| id | severity | drift kind | location | finding |
| --- | --- | --- | --- | --- |
| S83R2-01 | medium | (b) | tests red, mutate; leaf defect row 1 | No case pins reading a case by its whole node id. A `red` or `mutate` that matches by prefix passes every test. The leaf's defect row 1 claims this case. |
| S83R2-02 | medium | (b) | leaf 完成定義 | The seat instruction's first step runs `check`, `install` and `red` with a runner that reads schema 2. The base has no such runner (decision 8). The leaf does not give this revision's step order or say how its dispatch differs. |
| S83R2-03 | medium | (a) | leaf "What the owner will see", item B | T20 (4) says the bundle holds each mutation as a patch file. Here the seat writes the patch after its commit. Only decision 2 and 完成定義 say so. The owner-facing bullet and item B do not. |
| S83R2-04 | low | (a) | leaf item E | Item E lists "a refused receipt build removes an older RETURN.md" as a choice written in. The first implementation leaves the file in place (`spec_bundle_runner.py:1101-1103`), so this is new behaviour. |
| S83R2-05 | low | (b) | reference 5.2, 6; tests confirmation | Several points about the record are undecidable or unpinned: whether `owner_answer` may hold other keys; a `--bundle` with a trailing separator or `..`; a record that is not UTF-8; and whether commands other than `check` and `install` read the record. |
| S83R2-06 | low | (b) | reference 5.9 | The exact `git apply` command is not given. Nor is the order of `NOT_APPLIED` and `CHANGES_TEST` when both apply. |
| S83R2-07 | low | (a), (c) | leaf decisions 1, 5, 6; 完成定義 RED0 | Decision 5 gives "229 cases" for the runner, parity and ticket 84 files; they hold 209. The RED0 counts change with S83R2-01 and S83R2-05. Decision 6 rests only on the prototype, although it can be reproduced. |
| S83R2-08 | low | (a) | leaf decision 12 | Decision 12 states as fact that "1C" was for revision03 only. Order item 0i says "for this one ticket", so this is the control plane's reading. |
| S83R2-09 | low | (a) | leaf defect row 6 | Defect row 6 says "a clone that cannot be made or removed is exit 2" as a required case. No test has it. |
| S83R2-10 | low | (b) | reference 5.4, 5.9 | The pytest commands do not turn colour off. Under `PY_COLORS=1` or `FORCE_COLOR`, no line names a case, so every red is `INVALID` and every mutation `NOT_RED`. This fails closed but is false. |

### Rulings asked for

- **10a (red).** A case is read by its whole node id (S83R2-01). The ids are relative to the working directory, also on Windows and with no ini file (probed). A skipped case has no outcome. A file with no case, and a collection error (exit 2), are refused (pitfall C14) and tested. The clone is named `<run-id>-red` and removed. A present scratch entry is exit 2. Schema 1 is read with an empty list. Colour: see S83R2-10.
- **10b (mutate).** For the command, see S83R2-06. "Changes a test" compares each path from `--numstat`, case folded, with every `install_to` of `tests`; the shared helper is included. A patch that applies but changes nothing the test reads gives `NOT_RED` (tested). A receipt cell holds the capture of 5.9 with `expect_exit: 0`. `mutate` on schema 1 is exit 3, because such a bundle has no mutation. That route has no case of its own; residue.
- **10c (confirmation).** See S83R2-05. `INVALID` is a breach of the form; `MISMATCH` is a well-formed record with another digest. An upper-case digest is `INVALID` (tested). The exit is 1. `install` asks again; no later command does. Every schema is asked.
- **10d.** `{tmp}` is made before the group's first cell and removed before return (tested). The lint exits are passed on as the base passes them. For the choices of row 82, see "What is correct" and S83R2-04.
- **11 (promises with no test).** Kept, with reasons. A lint exit other than 1 or 3 passed on as 2, and the release after a failed read: both are base behaviour and hard to provoke portably. An older RETURN.md that cannot be removed gives exit 2: same reason. V11's control-character rule: low risk. No rule lacks an owner word or a carried row. `pass_at_base` is the reading of T20 (3) for a reopened ticket (owner question 3). Schema 2 versioning keeps the frozen bundles valid. The new `MANIFEST_INVALID` wording and the "30 times" sentence write in base behaviour. "Not in this revision" agrees with order items 0i, 0o, 0q and 0r.
- **12.** I tried these plausible wrong implementations against the tests. A `red` run in the worktree, or at `HEAD`, is caught (M07; `test_red_runs_at_the_base_with_the_tests_only`). A `mutate` that judges the file's exit is caught (M10). A `check` that only looks for the file is caught (M01, `INVALID` cases). A prefix reader was not caught: S83R2-01. A `mutate` that ignores `--candidate` and uses `HEAD` is not caught, because the tests' candidate is `HEAD`. That is residue, low risk. No test constrains beyond the reference. On Linux, no test uses separators, `.exe`, file modes or CR LF in a way that differs.
- **14.** The by-hand cells stand beside each step: RED0, X1, D1, BH, MH, P9, E1, and C1 for the cells. E1 works with its two tools (A7). The order is missing: S83R2-02.
- **15.** `ticket-decomposition.md` Fail-closed routing gives `SPLIT_REQUIRED`. The red step, the mutation step, the confirmation stop, the lint doors, the receipt line and the six-name contract are each independently verifiable. Its method's clause for slices that "must write the same contract" allows a prior contract ticket (schema 2 and its lint) before the step tickets, which is still a split. The runbook's rule 2 gives `implementation-standard` with `ticket-review` (rank of Opus ≥ Sonnet). Rules 3 and 4 apply only before an elevation. The `Owner override record` field covers one agent being both control plane and implementation owner, not decomposition. So it can stay `N/A` if the owner keeps one revision. That choice goes in the requirement's owner decisions and is cited in decision 12.
- **17.** By the boundary blocks, four leaves list `evidence_gate.py`: ticket 51 `create`, and tickets 60, 69 and 76 `modify`. None has a `johnny-ownership` block. The run-cell verdict codes, `EXIT_MISMATCH` among them, are defined in `51-evidence-gate.md:83`, so ticket 51 owns the verdict. A lookup at drafting will list all four. Exact rows for the requirement file: The two row texts are in `REQ-20261120-044`, "Carried from wave 3": the row whose last cell names "ticket 83 revision05 (decision 6)" and the release row of S83R-17.

### Questions only the owner can answer

1. **Who writes the mutation patches?** Your words for the bundle say each mutation is a patch file in the bundle. That cannot be done before the code exists. So the draft has the building seat write each patch after its work, and the reviewer checks at least two by hand. Options: A) as drafted; B) the seat writes them, and the reviewer checks every patch by hand (more review time); C) the control plane writes them after the commit, not the seat.
2. **Does your Opus exception "1C" cover this reopening?** It was given "for this one ticket" at revision02's read-back. The draft reads it as used up, and puts the standard Sonnet seat on this revision. Options: A) standard seat, as drafted; B) Opus again under "1C", with the higher review seat the rules then ask for.
3. **May a reopened ticket's tests include cases that already pass before the work?** Your words say the tests fail before the work starts. 94 of the 164 cases pin behaviour that this revision keeps, so they pass at the base, and the draft lists them by name for the review to judge. Options: A) as drafted; B) the bundle carries only cases that fail at the base, and kept behaviour is held by the existing test files outside the bundle.

### Residue

- I removed the scratch clone and the bundle and probe copies under `.worktrees/83r-rr-scratch/`. The captures and scripts `RR83-2_*` stay in `.worktrees/83r-rr-out/`, including `RR83-2_test_fixes.diff`.
- I did not run the Linux CI job; my reading of Linux is from the code. No candidate exists, so MH, P9 and E1 on a real receipt are for the code review.
- The seat instruction has 20 lines, against T20's "about ten" (revision03 had 18). I did not count this as a finding.
- `mutate` does not prove that the named case is green at the candidate. P1, F1 and C1 show that.

## Revision05 (the reviewer's fixes, applied)

Revision05 applies the reviewer's texts word for word. No further review round follows under the strict tier (L-19).

- **The leaf and the reference.** A script (`t83r_rev05.py`, not tracked) read each old and new text block from the reviewer's section and replaced it; each old text occurred exactly once. The two texts the reviewer gave as insertions were placed where it said: the **Order** bullet directly after the **CHECK**, **INSTALL** bullet (S83R2-02), and the sentence of decision 1 after "(`65 failed, 94 passed`)." (S83R2-07).
- **The tests.** The reviewer's diff (`RR83-2_test_fixes.diff`) was applied with `git apply` to the bundle's `test_spec_bundle_red.py`, `test_spec_bundle_mutate.py` and `test_spec_bundle_confirmation.py`: five cases added (S83R2-01 two, S83R2-05 three). 164 cases (159 before). The manifest's `pass_at_base` and `mutations` do not change.
- **Changes of the control plane's own:** the Agent Context binding row and the Closure revision row say revision05, the bullet on ticket 75's wording says "the dispatch of revision05", and the manifest's `ticket.revision` is 5. In the two row texts for the requirement file the control plane wrote "revision05" where the reviewer wrote "revision04", because the revision that is dispatched is revision05; nothing else in them is changed.
- **Checked by the control plane after the change**, in a disposable clone of `ae6b9236` with the bundle's eight test files copied to their `install_to` paths: the collection of the seven acceptance files exits 0 with 164 cases; `pytest -q -rA --color=no -p no:cacheprovider` on them gives `70 failed, 94 passed`, the `PASSED` set equals the manifest's `pass_at_base`, and there is no `ERROR`, `SKIPPED`, `XFAIL` or `XPASS` line; `mypy --strict --python-version 3.11` is clean on the eight files; no `Any`, `cast(` or `type: ignore` in them. The first try of this check failed by the control plane's own slip (a file list written with CR LF line ends, so pytest collected nothing, exit 4); the second try is the result above. The clone is removed.
- **Before the commit of revision04**, in the checkout: `ticket_ownership.py lookup` on the leaf printed the three candidates and `LOOKUP PASS 3`, `map --write` wrote the map and `map --check` printed `MAP OK 278`; `test_ticket_status_pipeline.py` (24), `test_governance_consistency.py` (79), `test_tracked_path_length.py` (19) and `test_ticket_ownership_map.py` (49) passed, one at a time. The pre-push hook printed `OWNERSHIP PASS` at the push of `e95493af`.

## Open with the owner before the read-back is confirmed

Four points wait for the owner; none is decided by the control plane or by a seat. (1) One revision or a split: the decomposition rule gives `SPLIT_REQUIRED` (ruling 15), and the owner's "A" of 2026-12-10 rests on "so that these files are changed and reviewed once"; asked on 2026-12-11. (2) to (4) are the reviewer's three questions above: who writes the mutation patches, whether the exception "1C" covers this reopening, and whether a reopened ticket's bundle may hold cases that pass at the base. The answers are recorded verbatim in `REQ-20261120-044` and a later revision changes only what they decide.

## Read-back of revision05, and revision06 (owner decisions)

On 2026-12-11 the control plane gave the owner the read-back of revision05 in three columns (the owner's words, what the implementing seat is given, the differences), a list of what the owner did not say and the control plane or a seat added, the result of the control plane's own rerun, the token use of the two seats, and the four questions above. The owner answered in two lines: "AAAA" and "可以的話直接盡量前進到1.0版" (`REQ-20261120-044`, row "Owner decisions 2026-12-11 (the read-back of the reopened ticket 83, "AAAA")"; order item 0s).

Revision06 only records those answers, and it is not reviewed again (L-19: no further rule-review round):

| Answer | Change in revision06 |
| --- | --- |
| 1, "A" (one revision) | Decision 12 cites order item 0s. The Owner override record stays `N/A`, as the reviewer ruled |
| 2, "A" (the implementing seat writes the patches; the review applies at least two by hand) | Decision 2 cites it. Nothing else changes |
| 3, "A" (the standard seat) | Decision 12 and the 實作者 row cite it. The manifest's `seat` is unchanged |
| 4, "A" (cases that pass at the base, listed by name) | Decision 1 cites it |
| (form) | The Agent Context binding and Closure revision rows say revision06, and the binding and 實作者 rows name the worktree `.worktrees/83-reopen`; the bullet on ticket 75's wording says "the dispatch of revision06"; the owner's words gain the row of 2026-12-11; the manifest's `ticket.revision` is 6 and its `owner_words` has a ninth entry for that row |

The acceptance tests, the reference and the seat instruction are those of revision05, byte for byte.

The read-back had asked for the word "派" with the answers, and the owner did not write it. The control plane reads the owner's second line as the confirmation of the read-back and the word to dispatch, and as no confirmation of any later ticket's read-back. That is the control plane's reading; order item 0s records it and the next report tells the owner.

## Dispatch of revision06

Bundle `83-2` was frozen: the manifest's `base` is `2cc96dacb7415f62068b3a13f0147c936d7fd310`, its `branch` is `cp/wave3-83-reopen`, and it holds the sha256 of every other file of the bundle. The manifest's sha256, `87907af63520019024d4baafc03ae7cc5dabcdaa4238985fd0f19ca560ffe060`, stands on the ticket's state row, between the state and the reopening note.

**RED0** (the control plane, by hand, before the dispatch): in a disposable clone at the base with the bundle's eight test files copied to their `install_to` paths, the collection of the seven acceptance files exits 0 with 164 cases, and `pytest -q -rA --color=no -p no:cacheprovider` on them gives `70 failed, 94 passed`; the `PASSED` set equals the manifest's `pass_at_base`, the `FAILED` set is every other case, and there is no `ERROR`, `SKIPPED`, `XFAIL` or `XPASS` line. The clone is removed.

The confirmation record `doc/handoffs/2026/workflow-governance/bundle/83-2.confirmation.json` was written by hand, as order item 0r says until ticket 85 is integrated: `schema_version` 1, the manifest's sha256, and the owner's answer of 2026-12-11 quoted whole (both lines), with the row that records it. The owner did not write "派"; the record rests on the control plane's reading of the owner's second line (order item 0s, (a)).

The dispatch file is `doc/handoffs/2026/workflow-governance/dispatch/JAS-83-2.yaml` (linted without `--ticket`, because the state row holds the manifest's digest): the fields of the bundle's seat instruction with this host's values, for an `implementation-standard` seat (model `claude-sonnet-5-5`, effort `high`) in `.worktrees/83-reopen`, run id `JAS83-2`. Its `steps` are those of the leaf's **Order** bullet, because the base runner cannot read a schema 2 bundle: CHECK and INSTALL by hand, the code, the commit, then the candidate's `red`, `run`, `verify` and `mutate`, with X1 and BH by hand, C1 after the push, and the receipt, P9 and E1 last.

## Token use before dispatch of the reopened ticket, so far

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting, revision04 (`D83-2`) | 116 | 36152842 | 201944 | no expectation is recorded for a drafting seat |
| Rule-only review (`RR83-2`) | 105 | 17483037 | 111971 | `ticket-review`: under 23000000 processed; 1971 over 110000 output |

Both seats ran on `claude-opus-5-5` at effort `high`, as started. For T18: the drafting run of revision04 is the size of ticket 83's first (about 38.6 million) and one run was enough; the review was ordered as ticket 84's was and processed 17.5 million tokens in about 21 minutes, against 26.3 million for ticket 83's first rule-only review.

## Closure rebuilt after the code review of revision06, 2026-12-11: revision07 and bundle `83-3`

The initial code review of closure revision06 (seat R83-3, candidate `6ac8a4e08bbb29247660b724d2526b18d2185e5f`) returned `CHANGES_REQUESTED` with four findings. One, S83R6-02, is a `TICKET_DEFECT`, and `CodeReview.md` §4 item 3 sends it back to the control plane: the ticket is revised and its closure revision rebuilt before anything is implemented. The review and the control plane's disposition are in `doc/reviews/workflow-governance/83-spec-bundle-format-lint-runner-code-review.md`. The disposition puts all four findings into the rebuilt closure.

Revision07 of the leaf and the bundle `doc/handoffs/2026/workflow-governance/bundle/83-3/` were drafted for the control plane by a seat (run `D83-3`) and committed at `99c03430`. The drafting seat also wrote the acceptance tests, as for bundle `83-2`, and this review judges them. The 狀態 row is `CONVERGENCE_REPLANNED`, the state that the leaves of tickets 47, 49 and 51 took after a `TICKET_DEFECT`.

The control plane's brief to the drafting seat carried three sentences that are not the owner's words, and the control plane told the owner each of them on 2026-12-11, when the rule-only review started: revision07 holds the closing of the four findings and nothing else, and the reviewer's notes are carried; the candidate is not rewritten, and the closure is built on it by additive commits; the implementing seat is a new agent. The brief also gave one reading to check: that the manifest's base is the candidate. The drafting seat found that it does not hold, because `verify` reads the leaf's boundary block at the base (decision R2 of the leaf), and chose a merge of `cp/wave3` into the candidate as the base.

Where no rule decides, the drafting seat chose, and said so in its report: the state word; the merge as the base; no new defect line when pytest's output cannot be read (each case then has no outcome); the union of `--numstat` and the status as the paths of a patch; CM12 and CM17 in the implementer's unit file; CHECK, INSTALL and RED not run again after a later commit; the runner of the base for RED.

The request to the reviewer was ordered by REQ-044 T19 lever (7), applied by hand: eight mechanical checks first, then the reading, each changed file as its difference from revision06.

The reviewer's summary, findings table, notes, questions and residue follow unchanged. Its fix texts (one subsection per finding, with the old and new text or a diff, and the new digests) are 266 lines; they stay in `.worktrees/83r7-rr-out/SECTION.md` with the reviewer's scripts, captures and proposed files, and are not tracked, because revision08 holds every one of them.

## Revision07 (commit `99c03430`), independent `ticket-review` seat

Run id `RR83-3`, model `claude-opus-5-5`, effort `high`. Read-only on the repository. Scratch: the clone `.worktrees/83r7-rr-scratch/clone-RR83-3` of the checkout, with the simulated base `882be4774c6d51f9404ad8a8f72aa2d7ea403932` (the `--no-ff` merge of `99c03430` into `6ac8a4e0`, `6ac8a4e0` first parent; removed). Scripts and captures: `.worktrees/83r7-rr-out/RR83-3_*`.

**verdict: CHANGES_REQUESTED**

The reference, the manifest and the tests close S83R6-01 to S83R6-04, and every door the reviewer's reproducers show is shut by a test that fails at the base. The changes asked for are one procedure that breaks P0 (the control plane would commit in the seat's worktree), one rename form the tests let through, three small places where the reference or a test leaves a reading open, and three sentences of the leaf that rest on more than the evidence. No finding changes `pass_at_base` or `mutations`.

### What is correct

- **What changed (check 1).** By blob ids: the seat instruction, `spec_bundle_support.py`, the contract, notes and receipt files are those of `83-2`. The four changed test files differ by added lines only (numstat 39/0, 12/0, 179/0, 138/0); each addition is the `import pytest` line or new top-level code after the last case of revision06. The reference differs only in 5.4 and 5.9. `owner_words` is equal; no quoted string of revision06's leaf is missing in revision07's. The manifest changes `ticket.revision`, `base`, four test digests, the reference digest, L1's bundle path, `pass_at_base` (94 kept, 86 added) and M20 to M32; M01 to M19 are unchanged. (`RR83-3_partA.txt`)
- **Template (check 2).** The 19 rows are the template's, in its order, none invented; the sections are those of revision06. (`RR83-3_template.txt`)
- **State row (check 3).** `CONVERGENCE_REPLANNED` is one of the eight states. `TEMPLATE.md:25-26` and `ticket-ownership.md` section 5 give no state for a closure revision rebuilt after a `TICKET_DEFECT`; section 5 items 2 and 3 keep the reopening note and drop the token until the next dispatch. The six cited commits each set `CONVERGENCE_REPLANNED` with such a note (tickets 51, 47, 49). The row as written has no token: the bundle lint with `--ticket` gives `STATE_DIGEST … found 0 dispatch=sha256:`. The row the dispatch writes (R1's form, with the filled manifest's digest) gives `LINT PASS`. For `dispatch_lint.py` R7, see S83R7-06.
- **Boundary and blocks (check 4).** `read_boundary`: `DECLARED` at the merge base `99c03430` and at the simulated base. `evaluate_change` admits each of the seven D1 lines as a modification from the base, and from the merge base each with its kind there (three acceptance files `CREATE`, four `MODIFY`); the line of the unit file is now always in D1. Revision06's 13 paths from the merge base are admitted. `lookup` prints tickets 18, 65 and 66 and `LOOKUP PASS 3`, the block's three. `map --check`: `MAP OK 278`. `gate --base 6ac8a4e0 --candidate <simulated base>`: `OWNERSHIP PASS`; from the merge base too.
- **The base (check 5).** The base runner's `boundary` with revision06's leaf on `M` of the three acceptance files: `MODIFICATION_OUTSIDE_BOUNDARY` for each, exit 1; with revision07's leaf: `OK`, exit 0. So R2's need for a base that holds this leaf is real. What the rules give for the merge: S83R7-01.
- **The bundle, filled (check 6).** With `base` the simulated base, the candidate's lint gives `LINT PASS`; unfilled it gives `BAD_VALUE base`. `83-1` (leaf at `50b8dacf`), `83-2` (leaf at `3a2f7f99`) and `84-1` (its leaf): `LINT PASS`. V1: `verified e08e82d3373547a5448040638fb22b1810dc9cf3`.
- **RED0 (check 7).** At the simulated base with the eight test files installed: collection exit 0, 190 cases, no node id with ` - `. `pytest -q -rA --color=no --force-short-summary -p no:cacheprovider`: one summary header, last line `10 failed, 180 passed in 202.70s (0:03:22)`, 180 `PASSED` lines equal to `pass_at_base`, 10 `FAILED` lines equal to every other case, no other word. Each failure is the behaviour absent at the base: six red cases see `RED exit=0` where 1 is expected (revision06 reads printed and reason lines and gives a two-case line to the shorter id); three mutate cases see `M1 exit=0` (`MUTATION RED`); `[rename-old-new]` sees `MUTATION NOT_RED NONE` where `CHANGES_TEST` is expected. The candidate's `red` on the filled bundle there: `RED VALID`, exit 0, scratch empty. `mypy --strict --python-version 3.11` on the eight files: no issues; no `Any`, `cast` or `type: ignore`. The new cases use only `tmp_path`, relative ids and byte literals: no host path, code page, identity, network, `CI` or timing dependence, and no order dependence. (`RR83-3_red0.txt`, `RR83-3_RED0-pytest.txt`, `RR83-3_RED-candidate.txt`, `RR83-3_mypy.txt`)
- **pytest 9.1.1 (check 8).** `--force-short-summary` exists ("Force condensed summary output regardless of verbosity level"). Lines a test prints, to standard output or error, land in "Captured stdout/stderr call" before the summary; a print at import adds nothing to `--collect-only -q` output; an `atexit` print lands after the count line. Under `-q` the count line is plain, last, and of the form `2 failed, 3 passed, 1 skipped, 1 xfailed, 1 xpassed, 1 warning, 2 errors in 0.13s` (`4 deselected`, `1 error` and `in 202.70s (0:03:22)` seen too). Under `CI=true` without the option a failure message runs over three lines; with it, one. Per bullet of 5.4, for an honest run on Windows: one header, yes; count line last, yes, unless something writes after pytest (see Notes); counts equal, yes; no line names two cases, yes unless ids hold `] - ` (Notes). On the Linux job, by reading: the same code paths; `CI=true` is set and the option is given; `COLUMNS` is unset, so the width is 80. (`RR83-3_probe.txt`, `RR83-3_probe-raw.txt`)
- **Findings to tests (check 10).** S83R6-01 (`R83-3_P14.txt` row "prefix id … RED VALID") is the case `test_a_summary_line_that_names_two_cases_leaves_every_case_unread`, by the sentence "no summary line names two or more cases". S83R6-02 way 1 (`R83-3_P15.txt` C19) is `test_a_failing_case_whose_summary_line_also_names_the_named_case_does_not_make_it_red`; way 2 (P14 "skipped case, another failing case prints FAILED") is `test_an_outcome_line_that_a_test_prints_gives_no_case_an_outcome` and its mutate twin, by "only from pytest's short test summary". S83R6-03 (C08) is `[rename-old-new]`, by 5.9 step 4. S83R6-04: CM01 `test_install_writes_nothing_when_the_confirmation_does_not_match` (both params), CM02 `…only_in_its_last_digit_is_a_mismatch`, CM05 `[error-at-setup]`, CM08 `test_the_patch_is_applied_to_the_candidate_and_not_to_head`, CM13B `test_a_key_of_schema_two_is_refused_in_schema_one`; each passes at the base, as a pin of kept behaviour must, and M28 to M32 name them. CM12 and CM17 in the unit file can be seen: D1 must hold the file, the STATEMENT names the two ids, U1 runs them, and the review applies the counter-mutations (their wording: S83R7-07). CM14 is in "Not in this revision".
- **Plausible wrong implementations (check 11).** A reading after the last header that ignores what follows the count line fails the second-summary case. A guard that reads only `rename from` fails `[rename-old-new]`. A `mutate` that clones `HEAD` fails the `HEAD` case. A `mutate` that knows only the named case fails the two-case mutate case (M25). A reader that gives a two-case line to the longest id fails the whole-id mutate case. For the gaps, see S83R7-02, -03 and -04. No test constrains beyond the reference. On Linux the mode patch is seen by `--numstat` (file mode true), the quoted path by `-z`, and `atexit` output stays after the count line in one stream.
- **Scope (check 12).** Every new rule, key, cell and test serves one of the four findings. Kept beyond the reviewer's list, with reason: the forms `deletion`, `mode`, `binary`, `quoted-path`, `test-path-second`, `helper` (the guard is rewritten; each is a door the rewrite could reopen); `XFAIL` and `XPASS` beside CM05 (the reading changes for every word); the `mutations` key beside CM13B. "Not in this revision" matches the disposition table row for row.
- **Runners (check 13).** No step is proved only by the tool the seat changes: RED0 beside RED (RED itself by revision06's runner), X1, D1 and BH beside VERIFY, MH beside the mutations, P9 and E1 beside the receipt, C1 beside the cells. BH with the checkout's runner on the D1 list and this leaf: seven `OK`, exit 0. Each of M20 to M32 can turn its named case red by its sentence (read against each test). M01 to M19 stay true of the code after revision07; M09 must now drop both comparisons of 5.9 steps 3 and 4, which its sentence covers.
- **Full suite (check 14).** 5.5 runs every cell of a group and 5.7 builds the receipt from the manifest's cells, so F0 and F1 of revision07 must be run anew at its base (R10 holds). Only F0 and F1 hold the host lock past 2700 seconds (revision06's F0 held it 70 minutes); nothing else in revision07 depends on renewal. Their result is sound while the control plane runs one lock-taking seat at a time, as the disposition says.
- **Decomposition and profile (check 15).** `ticket-decomposition.md` "Fail-closed routing" would give `SPLIT_REQUIRED` (the reading and the guard are independently verifiable), but its method keeps one owner when "two slices must write the same contract": both write 5.9 and `mutate`. `CodeReview.md` §4 items 1 and 3 route all four findings to this ticket, and order item 0s (1) keeps the reopened ticket one revision. Runbook rule 2 gives `implementation-standard` with `ticket-review`; no `HardTicketAssessment`, so rule 4 does not apply. The `Owner override record` `N/A` stands (role separation, ruling 15 of RR83-2).

### Findings

| id | severity | drift | location | finding |
| --- | --- | --- | --- | --- |
| S83R7-01 | medium | (a) | leaf R2; 完成定義 Order (1) | The control plane would merge into the seat's branch and move the seat's worktree `.worktrees/83-reopen`. `AGENTS.md` P0: "Agent 只能修改與提交自己的 worktree"; `implementation-authority.md:90`: "no other Agent may edit across worktrees". |
| S83R7-02 | medium | (b) | tests mutate; leaf R5, R2, R3, R8, TDD, defect row 1, RED0 | `git apply` takes a third rename form: a `diff --git` line with two names and no rename header. `--numstat -z` gives only the new path; the status gives ` D` of the old. A guard that reads `rename from` and `rename old` from the text (the reviewer's first fix) passes all eight forms and lets this one through. R5 says "both rename forms". The `CHANGES` lines of 5.9 are not pinned. |
| S83R7-03 | low | (b) | reference 5.9 step 5; tests mutate | When the named case is not collected, two readings: no outcome, or the words of the lines that name its id. With ids `test_t[x] - y]` only and the named `test_t[x]`, the second gives `MUTATION RED` for a case that does not exist. |
| S83R7-04 | low | (b) | tests red | The count check is pinned for `FAILED` only. A reader that compares only failed counts passes every test and reads a `PASSED` line forged by a skip reason, so a skipped listed case reads `PASSED` and the red is valid. |
| S83R7-05 | low | (b) | reference 5.4 | The reading depends on line order, but 5.4 does not say that standard output and standard error share one pipe (5.1 says it for cells only). Read apart and joined, any honest standard-error line follows the count line. Nor does it say what holds when no line ends the summary. |
| S83R7-06 | low | (a) | leaf R1 | "`dispatch_lint.py` rule R7 and the lint's `STATE_DIGEST` need exactly one token, equal to the digest of the dispatched file." R7 compares the token with the sha256 of the dispatch file. The row holds the manifest's digest, so R7 with `--ticket` fails on the dispatch file; revision06's dispatch was linted without `--ticket`. |
| S83R7-07 | low | (c) | leaf R6 | The review's counter-mutations CM12 and CM17 are named only as entries of `R83-3_mhcm.py`, a script that is not tracked. |
| S83R7-08 | low | (a) | leaf R9 | "the sentences of revision07 stay in the drafting seat's report": a report not in the repository. Order item 0t (1) says the rule-only review judges each sentence; this review was not given them. |

### Notes that are not findings

- **Honest runs that 5.4 refuses.** Each fails closed and none touches this bundle. (1) Two collected ids where one is the other plus ` - ` and more: every run is unread (needs a parametrize id holding `] - `). (2) Output after pytest's last line: an `atexit` print, or a shutdown-time "Exception ignored" message. (3) In one pipe, standard output is block-buffered and standard error is not: my probe's `PytestUnraisableExceptionWarning`, which pytest 9.1.1 emits after the summary, landed before it. In output over the buffer size such a line can land inside the summary. (4) In `mutate`, a skip, `XFAIL` or `XPASS` reason with a line break in another case of the file (`--force-short-summary` trims only `FAILED` and `ERROR` messages, and cuts at `\n` only; a lone CR is split by the reading and makes a count disagree, as intended).
- **A patch that `git apply --check` accepts and `git apply` refuses** is `NOT_APPLIED`, with git's output in the capture: decidable. I know of no portable way to make one, so no case.
- **Step 3 reads only `--numstat`.** 5.9 step 3 no longer allows revision06's reading of `rename from` from the text; keeping it changes only where a rename is refused (step 3 or 4), not the verdict.
- **The review record's lookup claim (R11).** Reproduced on the simulated base, not on `3a2f7f99`; same three candidates.

### Questions only the owner can answer

1. **Plain sentences for this revision's read-back.** Your answer 0t (1) says the drafting seat writes one plain sentence per test, puts it in the bundle, and the review judges it. The bundle format cannot hold them until ticket 85, and this review did not see them. Options: A) the read-back of revision07 names each new test and the leaf's one-line description, and the sentences start with ticket 85; B) the control plane adds the drafting seat's sentences to the read-back, marked as not reviewed; C) the sentences are added to the leaf and a further review judges them (one more round).
2. **The base merge.** The rules let the control plane make the merge only in a worktree of its own; the new seat then moves its branch to it as its first step (S83R7-01). Options: A) as fixed; B) for this revision only, you allow the control plane to make the merge in the seat's worktree, recorded as an exception to P0.

### Residue

- `.worktrees/83r7-rr-out/`: this `SECTION.md`, the brief, and `RR83-3_*`: the scripts `partA.py`, `red0.py`, `probe.py`, `reader.py`, `fixtests.py`, `fixref.py`, `fixcheck.py`, `setup.sh`; the captures `partA.txt`, `template.txt`, `setup.txt`, `red0.txt`, `RED0-collect.txt`, `RED0-pytest.txt`, `RED-candidate.txt`, `mypy.txt`, `probe.txt`, `probe-raw.txt`, `fixcheck.txt`, `fixcheck-pytest.txt`, `red0fix.txt`, `red0fix-pytest.txt`, `red0fix-collect.txt`; the diffs `leaf.diff`, `manifest.diff`, `diff_test_spec_bundle_*.py.txt`, `tests.diff`; the proposed files `test_spec_bundle_red.py`, `test_spec_bundle_mutate.py`, `spec-bundle.md`; `runner6.py.txt` (the runner at `6ac8a4e0`).
- Scratch: the clone, the probe directories and the bundle copies are removed; `.worktrees/83r7-rr-scratch/` is empty.
- Repository: no commit, push, fetch, ref or config change in the checkout; nothing written there. The ignored `__pycache__` directories under `library/` and `unreleased/…/scripts/` predate this run (2026-12-03 and 2026-12-10) and are not mine. I read `.worktrees/83-reopen-review-out/` only, among other worktrees. I did not take the host lock (the brief keeps me out of `C:/Temp/claude`); my pytest runs were one at a time in my clone, none a full suite.
- Processes: none of mine left. `PROCESSES_LEFT=0`.

## Revision08 (the reviewer's fixes, applied)

Revision08 applies the reviewer's texts word for word (`skills/johnny-project-takeover/references/specification-ticketing.md`: the `CHANGES_REQUESTED` of a rule-only review produces a new ticket revision before dispatch). No further review round follows under the strict tier.

- **The leaf.** A script (`t83r_rev08.py`, not tracked) replaced each old text with the reviewer's new text; each old text occurred exactly once. The two texts the reviewer gave as additions were placed where it said: after "which was corrected, and the two then passed." (S83R7-02) and after "its counts equal to the `FAILED` and `PASSED` lines." (S83R7-02).
- **The bundle.** The reviewer's three proposed files replaced `tests/test_spec_bundle_red.py`, `tests/test_spec_bundle_mutate.py` and `data/spec-bundle.md`; each has the sha256 the reviewer's section gives, and the manifest's three digests are those. 191 cases (190 before). The manifest's `pass_at_base` and `mutations` do not change.
- **Changes of the control plane's own.** The revision that is dispatched is not revision07, so the leaf says "revision08" wherever revision07's leaf named itself (38 places, the reviewer's fix texts of S83R7-06 and S83R7-08 among them), the index row says revision08, and the manifest's `ticket.revision` is 8. The section comments of the four changed test files still say "revision07": that is the revision in which the cases were drafted, and the files are the reviewer's bytes. The disposition in the code-review record names the rebuilt closure "revision07"; the closure revision that is dispatched is the last ticket revision before the dispatch.
- **S83R7-01 is applied as the reviewer fixed it**: the control plane makes the base merge in a worktree and on a branch of its own, and the seat's first step is `git merge --ff-only <base>` in its own worktree.
- **Checked by the control plane after the change**: the three files' digests; `ticket_ownership.py lookup` on the leaf (`LOOKUP PASS 3`) and `map --check` (`MAP OK 278`) in the checkout. The reviewer ran the corrected bundle at its simulated base (191 cases, `11 failed, 180 passed`, the `PASSED` set equal to `pass_at_base`, `LINT PASS`, mypy clean); the control plane did not repeat that run.

## Open with the owner before the read-back of revision08 is confirmed

The reviewer's two questions above wait for the owner; neither is decided by the control plane or by a seat. (1) How the read-back of this revision carries a plain sentence for each new test, when the bundle format cannot hold them before ticket 85 and no review has judged them. (2) Whether the base merge is made as S83R7-01 fixes it, or whether the owner allows an exception to P0 for this revision. The answers are recorded verbatim in `REQ-20261120-044`, and a later revision changes only what they decide.

## Read-back of revision08 (owner decisions)

The control plane gave the owner the read-back of revision08 in three columns (the owner's earlier decisions on which each part rests, what the implementing seat is given, the differences), with a plain sentence for each of the 27 new acceptance cases (9 of the red file, 13 of the mutate file, 3 of the confirmation file, 2 of the lint file), a list of what the owner did not say and the control plane or a seat added, the naming of the revisions (the code review's disposition says "revision07" for the rebuilt closure; the revision that is dispatched is revision08), the token use of the rule-only review, and the reviewer's two questions. The plain sentences were those of the drafting seat D83-3, and three that the control plane wrote for the scenarios the rule-only review added (a rename given only by the two names of the `diff --git` line; a named case that is not collected; a `PASSED` line written from a skip reason); the read-back said that no review had judged any of them.

The owner answered on 2026-12-13, in two lines: "1B" and "2A" (`REQ-20261120-044`, row "Owner decisions 2026-12-13 (the read-back of ticket 83 revision08, "1B", "2A")"; order item 0u).

| Answer | What it decides | Change |
| --- | --- | --- |
| 1, "B" | The read-back carries the plain sentences as sent, marked as judged by no review; a sentence per acceptance test in the bundle begins with ticket 85 (order item 0t, (1)) | None: bundle `83-3` holds no such sentence (decision R9) |
| 2, "A" | The base merge is made by the control plane in a worktree and on a branch of its own, and the seat fast-forwards to it; no exception to P0 | None: decision R2 already says so (finding S83R7-01) |

Neither answer changes the leaf or bundle `83-3`, so no further revision is made and revision08 is dispatched: the leaf, the acceptance tests, the reference and the seat instruction are those the rule-only review's fixes left, byte for byte. The manifest's `owner_words` keeps its nine entries, because revision08's content rests on no new words of the owner; the answer is held by the confirmation record of bundle `83-3`, which quotes it word for word (order item 0t, (2)). That reading is the control plane's; order item 0u records it and the next report tells the owner.

## Dispatch of revision08

**The base** (decision R2; order item 0u, answer 2). The control plane made the worktree `.worktrees/83-3-base` on the branch `cp/wave3-83-3-base` at the candidate of revision06, `6ac8a4e08bbb29247660b724d2526b18d2185e5f`, and merged `cp/wave3` at `793823772941e26986ceaf4531c8cad69e3ed25c` into it with `--no-ff`: the merge commit is `609883fb16728ade6e0768b28188a527c7241332`, its first parent the candidate. Under `unreleased/`, `tests/` and `skills/` its tree equals the candidate's; under `doc/` and `modules/` it equals that commit of `cp/wave3`. `ticket_ownership.py gate` from the candidate to the merge printed `OWNERSHIP PASS`. The seat's worktree `.worktrees/83-reopen` and its branch were not touched; the branch `cp/wave3-83-3-base` is not pushed, because the seat's branch carries the merge once the seat has fast-forwarded and pushed.

Bundle `83-3` was frozen: the manifest's `base` is `609883fb16728ade6e0768b28188a527c7241332`, and no other byte of the bundle changed. The manifest's sha256, `84e80455384491b710091380a136e937c5d0460beefd72e455de8ae6038e717f`, stands on the ticket's state row, between the state and the reopening note.

**RED0** (the control plane, by hand, before the dispatch): in a disposable clone at the base with the bundle's eight test files copied to their `install_to` paths, the collection of the seven acceptance files exits 0 with 191 cases, and `pytest -q -rA --color=no --force-short-summary -p no:cacheprovider` on them gives `11 failed, 180 passed`. Read as reference section 5.4 says: one summary header; the count line is the last line; 180 `PASSED` lines and 11 `FAILED` lines, equal to the count line; no summary line names two cases; the `PASSED` set equals the manifest's `pass_at_base`, the `FAILED` set is every other case, and there is no `ERROR`, `SKIPPED`, `XFAIL` or `XPASS` line. The clone is removed.

The confirmation record `doc/handoffs/2026/workflow-governance/bundle/83-3.confirmation.json` was written by hand, as order item 0r says until ticket 85 is integrated: `schema_version` 1, the manifest's sha256, and the owner's answer of 2026-12-13 quoted whole (both lines), with the row that records it (order item 0u).

The dispatch file is `doc/handoffs/2026/workflow-governance/dispatch/JAS-83-3.yaml` (linted without `--ticket`, because the state row holds the manifest's digest): the fields of the bundle's seat instruction with this host's values, for a new `implementation-standard` seat (model `claude-sonnet-5-5`, effort `high`) in `.worktrees/83-reopen`, run id `JAS83-3`, out directory `.worktrees/83-reopen-r08-out`. Its `steps` are those of the leaf's **Order** bullet: the fast-forward to the base, then `check`, `install` and `red` with the worktree's runner before the first edit, the code, the commit, then the candidate's `run`, `verify` and `mutate`, with X1 and BH by hand, C1 after the push, and the receipt, P9 and E1 last. It names the base branch, which the seat does not check out, and it keeps `.worktrees/83-reopen-out`, revision06's receipt, unchanged.

## Token use before the dispatch of the rebuilt closure, so far

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting, revision07 (`D83-3`) | 147 | 51616380 | 194075 | no expectation is recorded for a drafting seat |
| Rule-only review (`RR83-3`) | 101 | 22845193 | 150495 | `ticket-review`: under 23000000 processed; 40495 over 110000 output |

Both seats ran on `claude-opus-5-5` at effort `high`, as started. For T18: the drafting run processed 51.6 million tokens, against 36.2 million for the drafting of revision04; it probed pytest's output and built a prototype of the new reading before it wrote the tests.

## Second reopening, 2026-12-14: revision09 and bundle `83-4`

Ticket 83 was `INTEGRATED` with revision08 at `9a8674e04cd79a06814ccbdca293c68027c3745a`. On 2026-12-14 the owner answered "1A" and "2A" (`REQ-20261120-044`, order item 0v): the plain-language sentence of each acceptance test is a key of the manifest, so ticket 83 is reopened once more before ticket 85, with the two rows that the code reviews of closure revisions 06 and 08 carried; and layer (1) of order item 0o joins if a seat can read the model and the effort it runs on.

A ticket-drafting seat (run `D83-4`, `claude-opus-5-5`, effort `high`) wrote revision09 of the leaf and bundle `83-4` from a brief of the control plane (`.worktrees/83r9-draft-out/D83-4_BRIEF.md`, not tracked). The control plane copied the drafted files in unchanged. The leaf's 狀態 is `PLANNED`, reopened from `INTEGRATED` at the integration commit of revision08.

### The measurement for order item 0v (2)

The control plane made it before the draft and gave it to the drafting seat as a file that is not tracked. Its text, whole:

> Measurement of 2026-12-14 by the control plane, for REQ-20261120-044 order item 0v (2): can a seat read the model and the effort it runs on?
>
> Host: the agent host of this repository's control plane, as it runs today (the variable AI_AGENT reads claude-code_2-1-334_agent). No other host was measured.
>
> Method: the control plane started two seats with the host's agent tool, each with a model and an effort of its own and a nonce in its prompt, and each ran one shell script once. The script printed a few environment values, then looked in the host's own record directory of the session for a seat record file that holds the nonce, and printed the distinct "model" and "effort" values found in that file and the key names of the meta file beside it. The script is beside this file's writer and is not tracked; its output follows, verbatim.
>
> Seat A, started with model haiku and effort low:
>
>     nonce=MEASURE-0v-ALPHA-7731
>     CLAUDE_EFFORT=low
>     ANTHROPIC_MODEL=<unset>
>     CLAUDE_MODEL=<unset>
>     names: AI_AGENT CLAUDE_AGENT_SDK_MCP_NO_PREFIX CLAUDE_AGENT_SDK_VERSION CLAUDE_EFFORT
>     session_dir_exists=yes
>     transcripts_holding_nonce=1
>     file=agent-a15f3433e047e20e4.jsonl
>     models:       3 "model":"claude-haiku-5-5"       1 "model":"claude-opus-5-5"
>     efforts:       4 "effort":"low"
>     meta_keys: "agentType": "description": "effort": "isBuiltIn": "model": "pickedEffortModel": "requestNonInteractive": "requestShape": "spawnDepth": "toolUseId":
>
> Seat B, started with model sonnet and effort medium:
>
>     nonce=MEASURE-0v-BRAVO-4418
>     CLAUDE_EFFORT=medium
>     ANTHROPIC_MODEL=<unset>
>     CLAUDE_MODEL=<unset>
>     names: AI_AGENT CLAUDE_AGENT_SDK_MCP_NO_PREFIX CLAUDE_AGENT_SDK_VERSION CLAUDE_EFFORT
>     session_dir_exists=yes
>     transcripts_holding_nonce=1
>     file=agent-af0aca1e8ca6407d2.jsonl
>     models:       1 "model":"claude-opus-5-5"       2 "model":"claude-sonnet-5-5"
>     efforts:       3 "effort":"medium"
>     meta_keys: "agentType": "description": "effort": "isBuiltIn": "model": "pickedEffortModel": "requestNonInteractive": "requestShape": "spawnDepth": "toolUseId":
>
> The control plane's own shell, for comparison: CLAUDE_EFFORT=high, no variable that names a model, and a variable CLAUDE_CODE_SESSION_ID that equals the name of the session's record directory.
>
> What this shows, and what it does not:
>
> - The effort: a seat's shell holds a variable CLAUDE_EFFORT whose value was the effort the seat was started with, in both seats.
> - The model: no environment variable names it. The host's record file of the seat holds it. A seat can find its own record file by a string that only its own prompt holds. Each file also held one "model" value that is not the seat's (claude-opus-5-5, in both); which line holds it was not looked at.
> - The directory of those record files is under the user's home directory, in a layout that the host does not state as a contract. The path the script used is specific to this machine and this session.
> - A seat's process can set an environment variable itself, so the variable stops a seat that was started wrongly or by mistake, not a seat that forges it.
> - Nothing here was measured on another agent host.

The leaf's decision S10 and "The problem" paragraph cite that file by its untracked path; this section is the tracked copy.

### What the brief said that is not in the owner's words

The drafting seat lists these sentences of the leaf as resting on the brief's wording: that the reopening starts from `cp/wave3` and the branch `cp/wave3-83-reopen` is not used again, with a new worktree (the new worktree is the seat's inference); that ticket 85 writes the generator and no part of the format; the placing in "Not in this revision" of layer (2) of order items 0o and 0r and of ticket 51's reopening; that a bundle must still be usable on a host where the effort cannot be read; and, the seat's own, that a new bundle is written in schema 3. The brief also asked that the format hold the list of what is not built, because order item 0t (1) names it as an input of ticket 85's generator.

### What the drafting seat chose where no rule decides

- A sentence is required for exactly the cases that are not in `pass_at_base` (58 of the bundle's 260), not for every acceptance case.
- A sentence or an entry of `not_built` holds no line break, no `|`, no markup character and no invisible format character, and at most 200 characters; `not_built` has at least one entry.
- The sentences of bundle `83-4` are in Traditional Chinese (`zh-Hant`), stated by the key `sentence_language`.
- A patch that adds or changes a file that pytest reads before the test is `MUTATION CHANGES_TEST`, with no new verdict word; `RED DESELECTED` is added beside the rule on the pytest environment.
- A failing subtest names its case; the `unittest` form then reads `PASSED` and `FAILED` at once and is never valid. This differs from the code review's smallest fix, with the seat's probe as the reason.
- The defaults: 1800 seconds for `--pytest-timeout`, 60 seconds for `--lock-renew`.
- A confirmation record that is a link counts; a receipt refused by a usage error or by the lint keeps an older `RETURN.md`.
- The effort joins `check`; the model is left out, because it is readable only from the host's record files.
- The 32 mutations of bundle `83-3` are kept, and M33 to M47 are added.
- In the leaf, the decisions, the TDD lists and the completion section of revisions 06 and 08 are replaced by pointers to the leaf at `9a8674e0`.

### The drafting seat's runs, as it reports them

The red rule by hand at `cp/wave3` (`73b94391`) with the bundle's twelve test files installed: the collection exits 0 with 260 cases, and the run gives `58 failed, 202 passed`; the failed set is the 58 cases of `sentences` and the passed set is `pass_at_base`. The base's lint on the draft with `base` and `branch` filled prints `LINT FAIL (9)`, because it reads schema 1 and 2 only. With a throwaway prototype of the two scripts, the acceptance, runner, parity and unit files gave `1 failed, 348 passed`; the one failure is a unit case of the implementer's file that the seat must update. `ticket_ownership.py lookup` on the leaf: three candidates (tickets 18, 65 and 66) and `LOOKUP PASS 3`. These are the seat's statements; the rule-only review repeats what it needs.

### Questions the drafting seat leaves for the owner

(1) The language of the sentences: Traditional Chinese as drafted, or English. (2) Whether bundle `83-4` names `CLAUDE_EFFORT` as its effort variable, or `null`. (3) Effort only, without the model, or neither until the seat-cost rules ticket. (4) One revision although the decomposition rule gives `SPLIT_REQUIRED`. (5) A sentence for the new cases only, or for every acceptance case. None is decided by the control plane or by a seat; they go to the owner with the read-back, after the rule-only review.

## Revision09 (commit `324bd1a1`), independent `ticket-review` seat

Run `RR83-4`, model `claude-opus-5-5`, effort `high`. Rule-only review before dispatch of the leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md` (revision09) and bundle `doc/handoffs/2026/workflow-governance/bundle/83-4/`. Captures and scripts are in `.worktrees/83r9-rr-out/`, named `RR83-4_*`; they are not tracked.

**verdict: CHANGES_REQUESTED**

### What is correct

- The seven files the leaf calls byte for byte those of `cp/wave3` (six acceptance files and the seat instruction) have the same sha256 as the installed files at `324bd1a1` (`RR83-4_A1.txt`).
- `tests/spec_bundle_support.py` differs from the installed file by added lines only (0 removed lines). `tests/test_spec_bundle_lint.py` differs exactly as decision S12 says: `_schema_three` to `_schema_four`, `[schema-3]` to `[schema-4]`, and the case `[leading-dash]`.
- The reference differs from the installed one in its opening paragraph and in sections 2, 3, 4, 5 (the usage and exit paragraphs), 5.2, 5.3, 5.4, 5.5, 5.7, 5.9, 6 and 7. Sections 1, 5.1, 5.6 and 5.8 are unchanged (`diff` hunks, `RR83-4_A1.txt`).
- The first nine `owner_words` entries equal bundle `83-3`'s. The two new ones ("1A", "2A") and all eleven owner quotations of the leaf occur verbatim in `REQ-20261120-044` (`RR83-4_A1_owner.txt`, `RR83-4_A1_quotes.txt`; the four strings not found there are section names and a term, not quotations).
- Every fixed field of `TEMPLATE.md` is present, in order, and none is invented. No rule read forbids the pointers of decision S12; each pointed section exists at `9a8674e0` under the name the leaf gives.
- The 狀態 row has the form of `ticket-ownership.md` section 5 item 2, with no digest token (item 3). `9a8674e0` is the commit the integration record names. The row that the dispatch will write holds one token; the bundle lint's `STATE_DIGEST` compares it with the manifest, so the dispatch file is linted without `--ticket` (R7 would compare it with the dispatch file), as decision S1 says.
- The `johnny-boundary` block reads as `DECLARED` with the base's `read_boundary`, and `evaluate_change` admits the ten changes of the D1 list and nothing else among every entry of the block and six near paths (`RR83-4_A4.txt`). `lookup` prints the three listed candidates and `LOOKUP PASS 3`; `map --check` prints `MAP OK 278`; `gate --base 73b94391 --candidate 324bd1a1` prints `OWNERSHIP PASS` (`RR83-4_A4_own.txt`).
- The base's lint on a copy of bundle `83-4` with `base` and `branch` filled prints the nine lines decision S3 lists and `LINT FAIL (9)`. It gives `LINT PASS` for `83-1`, `83-2`, `83-3` and `84-1`; with the leaf at `9a8674e0`, `83-3` passes and `83-1` and `83-2` give `STATE_DIGEST`, as they must, because that leaf pins `83-3` (`RR83-4_A5.txt`). Cell V1 prints `verified e08e82d3373547a5448040638fb22b1810dc9cf3` in a clone that has the branch `publication-0.5.0`.
- My own reading script of the manifest (`RR83-4_a5_manifest.py`): every key of schema 3 is present and of its type; `effort_variable` and `sentence_language` have their forms; the 58 `sentences` cases are exactly the collected cases that are not in `pass_at_base`, none twice; every text and `not_built` entry obeys V13 (at most 57 and 43 code points).
- RED0 at the base with the bundle's tests installed: the collection exits 0 with 260 cases; the run prints one summary header, the count line `58 failed, 202 passed` last, no `ERROR`, `SKIPPED`, `XFAIL`, `XPASS`, deselected or subtest line; `PASSED` is exactly `pass_at_base` and `FAILED` exactly the cases of `sentences` (`RR83-4_A6_red_summary.txt`). Each failure is an absent behaviour: the base's lint refuses schema 3 (and so writes no CHECK.txt or RED.txt), the base takes neither new option, the base's `red` passes the seat's environment and reads no subtest line, the base's `mutate` has no guard, the base's V1 and record accept a leading `-`, the base's `install` reads the manifest twice.
- `mypy --strict --python-version 3.11` is clean on the twelve test files; none holds `Any`, `cast` or `type: ignore`. The tests name the effort variable `T83_SEAT_EFFORT`, which no host sets, so `CLAUDE_EFFORT`, `CI` and `BUILD_NUMBER` of a shell change nothing. The tests that sleep or set a time limit are the two time-limit cases (a 30-second sleep under a 5-second limit) and the lock case (4-second sleeps under a 1-second renewal); a slow runner gives the same lines in each, because a collection that runs past 5 seconds gives the same `TIMEOUT` result.
- The probes of S6, S7 and S8, repeated with pytest 9.1.1 (`RR83-4_A7_probes.txt`), agree with the leaf: each of the seven settings files is read at the top and in `tests/`; a conftest.py and an __init__.py at the top or in `tests/` act, and in `docs/` do not; pytest.py, sitecustomize.py, usercustomize.py and a `.pth` file at the top have no effect under `-I`; the two subtest styles write the lines and count lines decision S8 gives (`2 failed, 1 passed` with `SUBFAILED(i=0)` and `FAILED ... - contains 1 failed subtest`; `1 failed, 1 passed` with `PASSED` beside `SUBFAILED`; passing subtests only as `<n> subtests passed`). One result differs from the leaf: finding S83R9-01.
- The Linux job, by reading: paths are built with `pathlib`; the directory link is a junction on Windows and `os.symlink` on Linux; the audit hook reads the `open` event, which both systems raise; the lock case's threads and times do not depend on the system; the effort tests do not read `CLAUDE_EFFORT`.
- M01 to M32 are those of bundle `83-3`, and their sentences still describe code that revision09 keeps. Each of M33 to M47 names a case that the change of its sentence turns red, by reading the case.
- The carried rows close as follows. Runner row: `install` reads once (5.3, the install case, made sharper by S83R9-04); the lock is renewed (5.5 item 4, the lock case, made sharper by S83R9-05). Reference row: S83R8-03 by 5.9 and its twelve forms; S83R8-04 by 5.4, the four environment cases and `RED DESELECTED`; S83R8-05 by 5.4 and the four subtest cases; a record that is a link by section 6 and the unit case of S9 (S83R9-07); a refused receipt by 5.7 and a case that passes at the base; a leading `-` by V1 and two cases; the forge and the CR line by 5.4, with the leaf saying why neither is pinned; the time limit by 5.4, 5.9 and two cases; CM14 by section 6 and the junction case; S83R8-06 by S9. Each door of `R83-4_P13.txt`, `R83-4_P13b.txt` and `R83-4_P14b.txt` is closed by the new text or written in as a limit. Decision S8 is right to depart from the reviewers' smallest fix: that fix reads a `unittest` case `PASSED` when its subtest fails.
- `ticket-decomposition.md` gives `SPLIT_REQUIRED` for items K to O, as decision S17 says. Selection rule 2 of the runbook gives `implementation-standard` with `ticket-review`; no elevation is made, so rules 3 and 4 do not apply. The `seat` values are the host values the runbook records. The `Owner override record` `N/A` stands: the control plane does not implement.
- Scope: items K to O, and nothing else of weight. `--pytest-timeout` and `--lock-renew` are kept, because the two time-limit cases and the lock case need short values; `RED DESELECTED` is the second fix that S83R8-04 names; the 200-character limit and the character set of V13 are kept, because order item 0t (1) has a script set the sentences into table cells; the `null` form of `effort_variable` is kept, because "2A" ties the check to what a host can give. "Not in this revision" agrees with the dispositions and with order item 0v.
- The by-hand first step: CHECK by hand reads the record and returns `BLOCKED` without one; each later step has a by-hand cell beside it (RED0, X1, D1, BH, MH, P9, E1, CK); the order is stated.

### Findings

| id | severity | kind (T21) | location | finding |
| --- | --- | --- | --- | --- |
| S83R9-01 | major | (b) | reference 5.4 and 5.9; leaf item L, S6, S7, TDD 4; `tests/test_spec_bundle_reading.py`; manifest | `-I` takes the top of the clone off the import path. 47 of the 90 files `tests/*.py` of this repository import `library` from there, and under `-I -X utf8 -m pytest --collect-only` `tests/test_document_mutation_gate.py` and `tests/test_plugin_publication.py` give `1 error during collection` (`RR83-4_A7_I.txt`). A later bundle whose acceptance tests import `library` could never have a valid red. The leaf checked only the eleven acceptance files of this bundle. |
| S83R9-02 | minor | (b) | reference 5.2 | `EFFORT MISMATCH` writes the value "as section 5 writes a subject", and section 5 says nowhere how a subject is written. |
| S83R9-03 | minor | (b) | reference 5.3 | `install` refuses "unless they all hold"; whether `EFFORT NOT_CHECKED` holds is not said, and no case decides it. |
| S83R9-04 | minor | (b) | `tests/test_spec_bundle_written_in.py`; leaf S11, TDD 2; manifest | The install case swaps the changed manifest in at the first open only. An `install` that hashes first and parses at a second read prints `CONFIRMATION MISMATCH` and passes, yet reads twice. |
| S83R9-05 | minor | (b) | `tests/test_spec_bundle_written_in.py`; leaf S11 | The lock case ages the lock once, so a renewal made once, one interval after the cell starts, passes. |
| S83R9-06 | minor | (b) | reference 5 (exit 3); `tests/test_spec_bundle_reading.py`; leaf S9, TDD 2; manifest | Exit 3 for a `--pytest-timeout` that is not a finite number above 0 and for a `--lock-renew` outside 0 to 2700 has no case. |
| S83R9-07 | minor | (b) | leaf S9, TDD 4, 完成定義 "Unit cases" | The CI job runs pytest with `-rf`, which lists failures only, so "C1's Linux log shows the link case `PASSED`" cannot be seen; a case skipped wherever the link cannot be made could also be skipped on Linux unseen. |
| S83R9-08 | minor | (c) | leaf "The problem", S10 | The leaf cites `.worktrees/83r9-draft-out/MEASURE-0v.txt`, which is not tracked; the tracked copy is a section of the ticket-review record. |
| S83R9-09 | minor | (a) | leaf S3 | The first sentence lists four `UNKNOWN_KEY` lines; the run in the same decision, and mine, give six, and two `BAD_VALUE` lines for `{tmp}`. |
| S83R9-10 | minor | (a) | reference 2 and 6 | The four keys are said to hold "every input of the read-back", but 5.2 has the read-back state `EFFORT NOT_CHECKED`, which comes from `seat`, and T22 (3)(b) has it show whether the revision reopens a ticket, which is in the leaf's 狀態 row (check 11). |
| S83R9-11 | minor | (a) | leaf S10, S17 | Questions 2 and 4 of the drafting seat are put to the owner, but "2A" and "1A" decide them. |
| S83R9-12 | minor | (a) | manifest `sentences`, `not_built` | Twelve sentences name a file that a reader outside the project cannot follow, or say more than their case; two `not_built` entries use terms the owner has not been given; `not_built` leaves out the forge limit that "Not in this revision" states. |

The exact fix of each finding (old and new text for prose, a diff for each test file, the JSON fragment for the manifest) is in the seat's `SECTION.md`, with the seat's own fixed copies of the leaf, the reference, the two test files and the manifest beside it, in `.worktrees/83r9-rr-out/`; they are not tracked. What they changed is the difference between `324bd1a1` and the commit of revision10.

### Sentences replaced

| case | old text | new text | reason |
| --- | --- | --- | --- |
| `test_schema_three_refusals[sentence-markup]` | 白話句子裡有反引號這類排版符號時，檢查工具會拒絕。 | 白話句子裡有反引號這個排版符號時，檢查工具會拒絕。 | the case tries one character, not a class |
| `test_a_patch_that_adds_a_file_pytest_reads_before_the_test_is_refused[conftest]` | 突變補丁在專案最上層加了 conftest.py 時，突變步驟會拒絕這個補丁，不跑測試。 | 突變補丁在專案最上層加了測試工具會先載入的設定程式檔（conftest.py）時，突變步驟會拒絕這個補丁，不跑測試。 | names a file a reader outside the project cannot follow; now said in plain words first |
| `test_a_patch_that_adds_a_file_pytest_reads_before_the_test_is_refused[tests-conftest]` | 突變補丁在測試資料夾加了 conftest.py 時，突變步驟會拒絕這個補丁，不跑測試。 | 突變補丁在測試資料夾加了測試工具會先載入的設定程式檔（conftest.py）時，突變步驟會拒絕這個補丁，不跑測試。 | names a file a reader outside the project cannot follow; now said in plain words first |
| `test_a_patch_that_adds_a_file_pytest_reads_before_the_test_is_refused[pytest-ini]` | 突變補丁在專案最上層加了 pytest.ini 設定檔時，突變步驟會拒絕這個補丁，不跑測試。 | 突變補丁在專案最上層加了測試工具的設定檔（pytest.ini）時，突變步驟會拒絕這個補丁，不跑測試。 | names a file a reader outside the project cannot follow; now said in plain words first |
| `test_a_patch_that_adds_a_file_pytest_reads_before_the_test_is_refused[tests-pytest-ini]` | 突變補丁在測試資料夾加了 pytest.ini 設定檔時，突變步驟會拒絕這個補丁，不跑測試。 | 突變補丁在測試資料夾加了測試工具的設定檔（pytest.ini）時，突變步驟會拒絕這個補丁，不跑測試。 | names a file a reader outside the project cannot follow; now said in plain words first |
| `test_a_patch_that_adds_a_file_pytest_reads_before_the_test_is_refused[dot-pytest-ini]` | 突變補丁加了 .pytest.ini 設定檔時，突變步驟會拒絕這個補丁，不跑測試。 | 突變補丁在專案最上層加了測試工具的隱藏設定檔（.pytest.ini）時，突變步驟會拒絕這個補丁，不跑測試。 | names a file a reader outside the project cannot follow; now said in plain words first |
| `test_a_patch_that_adds_a_file_pytest_reads_before_the_test_is_refused[pytest-toml]` | 突變補丁加了 pytest.toml 設定檔時，突變步驟會拒絕這個補丁，不跑測試。 | 突變補丁在專案最上層加了另一種格式的測試工具設定檔（pytest.toml）時，突變步驟會拒絕這個補丁，不跑測試。 | names a file a reader outside the project cannot follow; now said in plain words first |
| `test_a_patch_that_adds_a_file_pytest_reads_before_the_test_is_refused[dot-pytest-toml]` | 突變補丁加了 .pytest.toml 設定檔時，突變步驟會拒絕這個補丁，不跑測試。 | 突變補丁在專案最上層加了另一種格式的測試工具隱藏設定檔（.pytest.toml）時，突變步驟會拒絕這個補丁，不跑測試。 | names a file a reader outside the project cannot follow; now said in plain words first |
| `test_a_patch_that_adds_a_file_pytest_reads_before_the_test_is_refused[tox-ini]` | 突變補丁加了 tox.ini 設定檔時，突變步驟會拒絕這個補丁，不跑測試。 | 突變補丁在專案最上層加了測試工具也會讀的共用設定檔（tox.ini）時，突變步驟會拒絕這個補丁，不跑測試。 | names a file a reader outside the project cannot follow; now said in plain words first |
| `test_a_patch_that_adds_a_file_pytest_reads_before_the_test_is_refused[setup-cfg]` | 突變補丁加了 setup.cfg 設定檔時，突變步驟會拒絕這個補丁，不跑測試。 | 突變補丁在專案最上層加了測試工具也會讀的安裝設定檔（setup.cfg）時，突變步驟會拒絕這個補丁，不跑測試。 | names a file a reader outside the project cannot follow; now said in plain words first |
| `test_a_patch_that_adds_a_file_pytest_reads_before_the_test_is_refused[pyproject-toml]` | 突變補丁加了 pyproject.toml 設定檔時，突變步驟會拒絕這個補丁，不跑測試。 | 突變補丁在專案最上層加了測試工具也會讀的專案設定檔（pyproject.toml）時，突變步驟會拒絕這個補丁，不跑測試。 | names a file a reader outside the project cannot follow; now said in plain words first |
| `test_a_case_whose_subtest_fails_reads_failed_with_the_subtests_fixture` | 一個測試裡的子測試失敗時，紅燈步驟會把那個測試讀成失敗，而不是讀不出來。 | 用 pytest 的子測試寫法，一個測試裡的子測試失敗時，紅燈步驟會把那個測試讀成失敗，而不是讀不出來。 | the case is the pytest style only; the unittest style reads otherwise |
| `not_built` entry 4 | 這次不在推送和 CI 擋下沒有確認紀錄的派工，那是重開的票 84 的工作。 | 這次不在推送和遠端自動檢查時擋下沒有確認紀錄的派工，那是重開的票 84 的工作。 | CI is a term the owner was not given |
| `not_built` entry 5 | 這次不讓證據閘門拒絕結束碼不符的步驟，那是重開的票 51 的工作。 | 這次不讓證據檢查拒絕結果和預期不符的步驟，那是重開的票 51 的工作。 | 證據閘門 and 結束碼 are project terms |
| `not_built` entry 7 (new) | (none) | 這次不擋下故意偽造測試結果的測試：程式分辨不出來，由審查者在派工前逐一讀過驗收測試來把關。 | the forge limit of "Not in this revision" was missing |

New sentences for new cases (S83R9-04, S83R9-06) are in the fragment; the old sentence of the install case is kept for `[changed-first]`.

### Questions only the owner can answer

1. **The language of the sentences.** The read-back shows each sentence as written. (A) Traditional Chinese, as drafted: you read it without translation; an English-only reader cannot. (B) English: every reader of the repository can read it; you read a translation in your head, which is the misunderstanding the read-back is meant to catch.
2. **Which part of the seat check joins this reopening.** "2A" said: join if a seat can read its model and effort. The measurement found the effort readable and the model not. (A) Join the effort only, as drafted: a seat started with the wrong effort stops at its first step; a wrong model is not caught until the seat-cost rules ticket. (B) Join neither: the seat-cost rules ticket takes the whole check later, and ticket 83 is reopened once more for it.
3. **Which tests get a sentence.** (A) Only the tests this revision adds or changes, as drafted: 63 sentences, all about new work. (B) Every acceptance test: about 267 sentences, most about work already confirmed; the read-back becomes long, against "short" in T21 rule (0).

### Residue

- `<program>` (S83R9-01) lets a module at the top of the clone that no installed package names be imported by pytest itself, for an optional import; with the pinned requirements, every optional import of pytest 9.1.1 on Windows (colorama, pygments) is installed. The review judges such a patch.
- `install` copies each bundle file without hashing it again; a file changed between the lint and the copy is written unhashed. Not in the carried rows; not raised as a finding.
- A `unittest` acceptance case whose subtest fails at the base can never make a red valid (decision S8); a drafting seat must use the `subtests` fixture for such a case.
- A renewal that reads owner.txt and then sets its time can, in a race, refresh once a lock that another run has just taken; that lock is new anyway, and the next renewal stops.
- My new and changed cases were run at the base only, not against an implementation; the `-c` program was probed on Windows only.
- Scratch clone and directories removed; no process of mine is left.

## Revision10 (the reviewer's fixes, applied)

The control plane applied the twelve findings word for word, by taking the seat's own fixed files: the leaf with its edits, the reference (sha256 `b2fd82acb4f95014b75a833577b31e69134fd1caa85925f6af8c5c7963a0705b`), `tests/test_spec_bundle_reading.py` (`d1c344d03de8b1f71af009b504a151ecc18d8bba8a4900d815812eb4256f7cc6`), `tests/test_spec_bundle_written_in.py` (`160055425198c974221ee0507b338fe49c8661792db2173f83a9e938b15f069a`) and the manifest (as the seat wrote it, sha256 `522deb93ddb8a320ce9265618cd5eb720b58fbbdd29f2e45f16034c0d1850694`). The control plane checked that the seat's starting leaf is the committed draft byte for byte, that each of the fourteen files the manifest lists has the sha256 the manifest gives, and the counts: 63 `sentences`, 204 cases in `pass_at_base`, 7 entries of `not_built`, 49 mutations, 11 `owner_words`.

Because a rule-only review that asks for changes gives a new ticket revision before dispatch (`skills/johnny-project-takeover/references/specification-ticketing.md`), the leaf is revision10: the label `revision09` became `revision10` in its 20 places, and the manifest's `ticket.revision` is 10 (so the manifest's sha256 is no longer the seat's; it is fixed at the dispatch). The comments of the bundle's test files still say "revision09"; they name the reopening's draft, and the dispatched closure revision is revision10. The control plane did not run the tests again after applying; it runs RED0 by hand at the base before the dispatch, as the leaf says.

## Open with the owner before the read-back of revision10 is confirmed

Three questions wait for the owner; none is decided by the control plane or by a seat. (1) The language of the sentences: Traditional Chinese as drafted, or English. (2) Which part of the seat check joins this reopening: the effort only, or neither. (3) Which tests get a sentence: only those the revision adds or changes, or every acceptance test. The drafting seat's questions 2 and 4 are not asked again: the reviewer found that the owner's "2A" and "1A" decide them (S83R9-11). The answers are recorded verbatim in `REQ-20261120-044`, and a later revision changes only what they decide.

## Read-back of revision10 (owner decisions)

The control plane gave the owner the read-back of revision10 in three columns (the owner's decisions of 2026-12-14 on which each part rests, what the implementing seat is given, the differences). The plain sentences were the bundle's own: the 63 entries of the manifest's `sentences` and the seven of `not_built`, as the rule-only review RR83-4 left them. The message gave them in groups (25 of the sentences file, 7 of the seat file, 26 of the reading file, 4 of the written-in file and 1 of the lint file), with sentences of one pattern given once and their varying part listed, and beside it the whole list, taken from the manifest by a script with no change of a character (`.worktrees/83r9-rr-out/READBACK-83-4.md`, not tracked). It also held a list of what the owner did not say and the control plane or a seat added (one revision although the decomposition rule gives `SPLIT_REQUIRED`; the list of what is not built as a key of the format; the seat's first step by hand; 267 cases, 49 mutations, the full suite twice, a new worktree and a new agent; the revision number), the major finding of the rule-only review (S83R9-01) and its fix, the reviewer's three questions, and the token use of the drafting seat and of the rule-only review.

The owner answered on 2026-12-16: "1A", "2A" and "3A", and a remark on question 2 in two lines (`REQ-20261120-044`, row "Owner decisions 2026-12-16 (the read-back of ticket 83 revision10, "1A", "2A", "3A", and a remark on model names)"; order item 0w).

| Answer | What it decides | Change |
| --- | --- | --- |
| 1, "A" | The sentences are written in Traditional Chinese | None: the bundle's `sentence_language` is `zh-Hant` (decision S5) |
| 2, "A" | The effort joins this reopening; the model does not | None: decision S10 |
| 3, "A" | A sentence for exactly the cases the revision adds or changes | None: decision S4, first point |
| The remark on 2: "2有一個問題 模型迭代很快" / "現在給的模型名稱可能會失效,核心是希望以當代最新模型的能力去分配工作" | Read by the control plane as a requirement on the seat-cost rules ticket, not on this revision | None here: `check` reads no model, and the manifest's `seat.model` is the record of the model this one seat is started with |

No answer changes the leaf or bundle `83-4`, so no further revision is made and revision10 is dispatched: the leaf, the acceptance tests, the reference and the manifest are those of commit `62accefd`, but for the manifest's `base` and `branch`, which the dispatch fills. The manifest's `owner_words` keeps its eleven entries; the answer is held by the confirmation record of bundle `83-4`, which quotes it whole (order item 0t, (2)). The control plane's reading of the remark: the remark does not change answer 2 and changes nothing in the leaf or in bundle `83-4`: `check` reads no model, and the manifest's `seat.model` is the record of the model that this one seat is started with, frozen with the bundle. It is a requirement on the seat-cost rules ticket (order items 0j, 0o and 0p): work is assigned by the capability of the newest models of the time, and a rule does not depend on a model name written today. As the harness stands, the profile registry of `doc/runbooks/dispatch-model-profile.md` is provider-neutral and names no model; the model names of this host stand in `doc/handoffs/2026/workflow-governance/usage-expectation.json` (not shipped), in each dispatch file and in each manifest's `seat` entry, and `usage_report.py` compares a seat's model with the expectation's by equality of the two names (`MODEL_MISMATCH`). No rule says who replaces those host values when a newer model exists, or when. The control plane puts the form of that rule to the owner before the seat-cost rules ticket is drafted. Order item 0w records both readings and the next report tells the owner.

## Dispatch of revision10

**The base** (decision S2). The base is `41b31720d5cfbe265961aa5cb9532475fe0a6fe7`, the commit of `cp/wave3` that holds the leaf of revision10, bundle `83-4` and the record of the owner's answer (order item 0w); no merge was made. The control plane made the seat's worktree `.worktrees/83-reopen2` on the new branch `cp/wave3-83-reopen2` at that commit and changed nothing in it.

Bundle `83-4` was frozen: the manifest's `base` is `41b31720d5cfbe265961aa5cb9532475fe0a6fe7` and its `branch` is `cp/wave3-83-reopen2`, and no other byte of the bundle changed since commit `62accefd`. The manifest's sha256, `e4378de075241fc157d59beef7d901fbec67d3baf7d97801dccb4bd0c62c7872`, stands on the ticket's state row, between the state and the reopening note. The leaf's Agent Context binding row names the worktree in the place the draft left open.

**RED0** (the control plane, by hand, before the dispatch): in a disposable clone at the base with the bundle's twelve `tests` entries copied to their `install_to` paths, the two commands of reference section 5.4 as revision10 states them (`<python> -I -X utf8 -c "<program>"`, with no `PYTEST_` variable in the environment) on the eleven acceptance files in manifest order. The collection exits 0 with 267 cases; the run gives `63 failed, 204 passed` in 276 seconds for both commands together. Read as section 5.4 says: one summary header; the count line is the last line and names `failed` and `passed` only, so `deselected` has no count; 204 `PASSED` lines and 63 `FAILED` lines, equal to the count line; no summary line names two cases; the `PASSED` set equals the manifest's `pass_at_base`; the `FAILED` set is every other case and equals the cases of the manifest's `sentences`, each named once; and there is no `ERROR`, `SKIPPED`, `XFAIL`, `XPASS` or subtest line. The clone is removed; the two outputs are in `.worktrees/83r10-cp-out/`, not tracked.

The confirmation record `doc/handoffs/2026/workflow-governance/bundle/83-4.confirmation.json` was written by hand, as order item 0r says until ticket 85 is integrated: `schema_version` 1, the manifest's sha256, and the owner's answer of 2026-12-16 quoted whole (the three answers, the two empty lines and the two lines of the remark), with the row that records it (order item 0w).

The dispatch file is `doc/handoffs/2026/workflow-governance/dispatch/JAS-83-5.yaml` (linted without `--ticket`, because the state row holds the manifest's digest): the fields of the bundle's seat instruction with this host's values, for a new `implementation-standard` seat (model `claude-sonnet-5-5`, effort `high`) in `.worktrees/83-reopen2`, run id `JAS83-5`, out directory `.worktrees/83-reopen2-out`. There is no `JAS-83-4.yaml`: the run `JAS83-4` was the correction round of closure revision08, started from a brief. Its `steps` are those of the leaf's **Order** bullet: CHECK and INSTALL by hand before the first edit, the code, the commit, then the candidate's `red`, `run` and `verify`, X1 and BH by hand, the patches and `mutate`, C1 after the push, and the receipt, P9 and E1 last.

Three lines of the dispatch file are the control plane's and not the leaf's. (1) "after a commit that follows a run of any other step, red among them, run that step again": the leaf says that `red` is run once after the commit; the control plane adds that a later commit means a new run, because a capture made by an earlier runner is not the candidate's. (2) "each patch is checked by you to apply and to parse before mutate runs it": the initial review of closure revision08 found a patch that broke the syntax of the script (S83R8-01), and the control plane had counted the `MUTATION RED` lines without reading the patch. (3) "starting an agent of your own" among the prohibitions: an implementation owner does not control other agents (`AGENTS.md`, P0), stated because order item 0o records that it happened elsewhere.

## Token use before the dispatch of the second reopening, so far

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting, revision09 (`D83-4`) | 113 | 40021885 | 185823 | no expectation is recorded for a drafting seat |
| Rule-only review (`RR83-4`) | 169 | 39343649 | 143370 | `ticket-review`: 16343649 over 23000000 processed; 33370 over 110000 output |

Both seats ran on `claude-opus-5-5` at effort `high`, as started. For T18: the rule-only review repeated the drafting seat's probes of pytest and wrote and ran the fix of each finding at the base, the changed test files among them; it is the third rule-only review of this ticket in a row over its expected output.

## Revision11: the third reopening, the project's list of cases to test (draft and bundle `83-5`, 2026-12-24)

The owner's answer of 2026-12-24 (`REQ-20261120-044`, order item 0ap, part 2 of the sample and question 3, "四項都A"; item 5 of the table of order item 0ak): a project keeps a list of the cases that must be tested; every ticket answers every open row with the test that covers it or with why it does not apply; an unanswered row stops the dispatch.

The control plane asked a ticket-drafting seat (run `D91-1`, profile `ticket-review`, effort `high`) for a new ticket 91, from a brief (not tracked), against `6e9136d058472e16a8e135d4176a4f876871a007`, in one working copy that the control plane made for it. The seat found by the ownership rules that the work is not a new ticket: the manifest's key and the lint's refusals are the features `spec bundle format` and `spec bundle lint` of this ticket, which is `INTEGRATED`, so a change of them reopens it (`ticket-ownership.md` section 5; order item 0ak (5); ticket 87's decisions 1 and 4, which the owner decided in order item 0ai). The control plane accepts that: no ticket 91 exists, and this leaf is reopened as revision11 with bundle `83-5`. The lines that the read-back shows of the answers are a feature of ticket 85 and are left to a reopening of ticket 85, drafted later.

The control plane copied the eleven files in unchanged: the leaf whole (it replaces revision10's text, as each reopening did), the manifest (sha256 `81f05f2186a0c1a7d88e9916b3013e872f9f5b9487792d1f73b48191fc8fae16`, `base` and `branch` `<AT_DISPATCH>`), the whole reference as it reads after the next release, two kept edits (old and new text each) and four test files.

### What the control plane checked of the draft

The eleven files hold no CR byte and end in a line break; only the leaf stood in the checkout before. Each entry of `owner_words` names a row that occurs once as a first cell in the requirement file, and its quotation occurs in that row. The digest of each `tests` and `data` entry is that of its file. No file holds a name the repository must not hold. Looked at, not taken from the seat's statement: the seat's working copy printed nothing for `git status --porcelain --ignored` and stood at the commit above; its scratch folder was empty. The control plane did not run the acceptance tests or the red rule; the rule-only review does.

### What the drafting seat reports

- **The list**: `modules/tickets/CASES.md` of the target project, a Markdown table with a fixed header; the k-th row's id is `C<k>`, so a removed row is seen; a row is `open` or `closed`, and a closed row keeps its place and gives its reason.
- **The answers**: an optional key `cases` of a schema 3 manifest (the digest of the list it answers, and one answer per open row: the covering cases of the bundle, or a sentence why the row does not apply). No new schema number, because the runner and the read-back read no other schema as 3. As a key of the manifest it is covered by the confirmation's digest.
- **The lint**: six new codes (an open row unanswered, an unknown row, an unknown covering case, a missing reason, another list than the one at the base, an unreadable list), each with its fix. The list is read at the manifest's base with git, never in the work tree. A project without the list gets exactly today's lines.
- **Existing bundles**: the published tools refuse a bundle with the new key until the release; the four drafted bundles (87-1, 88-1, 89-1, 90-1) stay valid, and a test copies every committed bundle through the new lint.
- **Where the files wait**: the whole new lint and the whole new reference under `doc/handoffs/2026/workflow-governance/release-edits/83/`, with two kept edits; V1 printed `verified`.
- **Probes** in the working copy: the base runner's `red`, `64 failed`, `RED VALID`; with a prototype `64 passed` and the P1 set `468 passed, 1 skipped`; each of the 27 mutations turned its case red; `mypy --strict` clean; `LOOKUP PASS 3` (tickets 18, 65 and 66); the lint passes on a copy with base and branch filled.
- These are the seat's statements; the rule-only review repeats what it needs.

### Choices of the drafting seat where no rule decided

Adding and closing a row are hand edits that are records, and a row is closed only on the owner's word; rows stand in id order without a gap; an entry of `pass_at_base` may cover a row; a bundle outside any git work tree and without the key is not compared; the file's place and name, with English header and state words and sentences in the owner's language; a base the repository does not hold is refused; until ticket 85 is reopened, the control plane lists the answers "does not apply" by hand in its read-back report.

### Open with the owner

Nothing must be answered before the dispatch. One default the owner may want changed, which would change pinned bytes: the list's header and state words are English (`id`, `state`, `case`, `closed because`; `open`, `closed`).

### Token use of the drafting of revision11

| Seat | Calls | Processed | Output | Expectation (`ticket-review`) |
| --- | --- | --- | --- | --- |
| `D91-1` | 109 | 33836665 | 192885 | processed 23000000, output 110000: over on both |
