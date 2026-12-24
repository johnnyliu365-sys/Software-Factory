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

## Revision11 (commit `577f502e`), independent `ticket-review` seat

`CHANGES_REQUESTED`

Run `RR83-11`, profile `ticket-review`, effort `high`. Every probe ran in the working copy `.worktrees/slot-01`, detached at `4fc3b0199bc6afc7f949c94c2970f247ea4d81c1`, and in scratch repositories of this run, with Python 3.11.9, pytest 9.1.1, mypy 2.3.0 and git 2.54.0.windows.1. Where this section says "the prototype", it means this seat's own copy of the published lint with section 7 added, written from section 7 of the bundle's reference before the tests were read, and placed at the new lint's path in the working copy. The captures are in `.worktrees/83-rr11-out/`.

### Found correct

- **The cut.** The key `cases` and the six refusals change the features `spec bundle format` and `spec bundle lint` of this ticket, which is `INTEGRATED`, so the work is a reopening of ticket 83 and not a new ticket (`ticket-ownership.md` section 5; order item 0ak (5); ticket 87's decisions 1 and 4 and order item 0ai (4), which say the same of a new key with a refusal). The list has no owner in the map, but only the lint reads it and a list without the check cannot be accepted alone, so it stays with the lint's owner (`ticket-decomposition.md`, Decomposition method). The read-back's lines change `spec bundle read-back generator` of ticket 85, which is `INTEGRATED`: a reopening of ticket 85 that follows this one as its prior contract. No new ticket number. I agree with the seat.
- **The reopening's form.** The 狀態 row is `` `PLANNED`; reopened from `INTEGRATED` at `4c32c3ac6f8a99e07332e696be57b63a8323abdf`; reason: ... `` with the full id that the integration record names (`wave3-integration-2026-11-18.md`, section "Ticket 83, reopened a second time"), one reason sentence that names the change and the request, and no digest token (`ticket-ownership.md` section 5 items 2 and 3). The Agent Context binding names revision11; the closure revision is new, with its own initial review (items 1 and 4). The leaf carries a lookup block computed for this revision (item 5).
- **Nothing a reopening must keep was lost.** The leaf was written whole. Revision10's text at `577f502e^` is byte for byte the leaf at `6e9136d058472e16a8e135d4176a4f876871a007`, to which revision11 points for items A to O, decisions 1 to 12, R1 to R13 and S1 to S17, the TDD lists and the completion of revision10. The 完成回寫 keeps revision10's files and commits and revision08's commits; revision08's file list is reached through the same pointer. The pointer replaces text the way decision S12 of revision10 did.
- **The template.** Every row of `modules/tickets/TEMPLATE.md` is present, in order; `Process tier: strict` is the first line of 使用者拍板與可觀察結果, and the tier is right (a gate's verdicts and exit codes, the format's reference, a kept edit of `AGENTS.md`); 角色指派, the N/A reason, the four TDD headings, the six defect classes, 反向突變證據, 正式環境移植 SOP and 完成回寫 are all there.
- **Ownership.** `lookup` printed `CANDIDATE` for tickets 18, 65 and 66 and `LOOKUP PASS 3`; `map --check` printed `MAP OK 285`; `gate --base 577f502e^ --candidate 577f502e` printed `OWNERSHIP PASS` (RR83-11_ownership.txt). With all leaf fixes applied, `lookup` still prints `LOOKUP PASS 3` and `map --check` `MAP OK 285`: the fixes change no block.
- **The manifest.** The published lint on the draft prints `BAD_VALUE base`, `BAD_VALUE branch`, `LINT FAIL (2)`, as the leaf says; on a copy with `base` `4fc3b0199bc6afc7f949c94c2970f247ea4d81c1` and `branch` `cp/wave3-83-r11` it prints `LINT PASS`, and with `--ticket` the leaf only `STATE_DIGEST` (no digest on the row before the dispatch) (RR83-11_lint_filled.txt). The nine digests of `tests` and `data` are those of the files. Each `owner_words` row occurs once as a first cell of `REQ-20261120-044.md`, its quotation occurs in that row, and its date is the row's (RR83-11_owner_words.txt).
- **The kept edits.** Each old text occurs once in its target at the commit; each applies. The four kept edits of `AGENTS.md` in the package (83 `agents-sources`, 87 `agents-sources`, 88 `agents-ownership`, 90 `agents-worktree`) apply in all 24 orders (RR83-11_kept_edits.txt). No other drafted ticket holds a whole copy of `spec_bundle_lint.py` or `spec-bundle.md`.
- **Red at the base.** The base runner's `red` on the filled copy printed `64 failed`, `RED VALID`, `exit=0` (RR83-11_red_base.txt). Every case fails because the new lint or a data file is absent at the base, which is what the format asks of a new file.
- **The prototype.** Written from section 7 alone, before reading the tests, it passed all 64 cases on its first run (RR83-11_prototype_first.txt). The choices where section 7 reads two ways are findings S83R11-09 to S83R11-11; the tests decided two of them and left one open.
- **The published tools.** A bundle with the key through the published lint: `UNKNOWN_KEY manifest: the key "cases" is not defined`, `LINT FAIL (1)`; through the published read-back: `LINT exit=1`, `READBACK REFUSED (1)`; through the published runner's `check`: `LINT exit=1` (RR83-11_probe_design.txt). So the seat's U3 holds. A project on the published version that receives such a bundle gets that one line and can do nothing with it but remove the key.
- **Existing tests.** With the prototype copied over the published lint (the state after a release), every `tests/test_spec_bundle_*.py` of tickets 83 and 85 and `tests/test_wave4_release.py` passed: 450 collected, 1 skipped, none failed (RR83-11_existing_tests_new_lint_published.txt); again with the fixed prototype, the three new files included: `520 passed, 1 skipped` (RR83-11_existing_tests_new_lint_fixed.txt). No existing test changes.
- **Existing bundles.** `83-1` to `83-5`, `84-1`, `85-1`, `86-1`, `86-2`, `87-1`, `88-1`, `89-1`, `90-1` and `92-1`, filled, pass the new lint in a project without a list, and each gets exactly `CASES_UNANSWERED C1` in a project whose list has one open row (the two kept tests, run in P1). Every committed bundle with a 40-hex base names a commit of this repository.
- **The release.** With the five data files and the prototype in `release-edits/83/` and the three test files installed, V1 printed `verified c25dfa86b385d50ddbec2b45f19d05c6c03a62d3`, exit 0, and the P1 set gave `475 passed, 1 skipped` (RR83-11_V1_P1.txt).
- **The mutations.** I applied 14 of the 27 to the prototype (M01, M03, M06, M07, M11, M13, M14, M15, M18, M21, M23, M25, M26, M27, among them those I doubted, M11, M13, M14, M25 and M27): each turned its named case red (RR83-11_mutations.txt). Each of the 27 is possible: each names one branch of section 7 that the prototype has.
- **The sentences.** Each of the 64 says what its case shows and no more, but for those in S83R11-07 and S83R11-06. `not_built` holds the four entries the brief requires; S83R11-03 and S83R11-05 add what a reader would still wrongly expect.

### Step 4: the prototype and the 64 cases

The prototype passed `64 passed in 70.71s` at once. The tests pin the choice of `C<k>` (the id the row's place requires, `the id "C3" is not C2`), and the choice that a bundle with `cases` whose base holds no list gets one line only. They do not pin where the lines of the form of `cases` stand against the lines of the bundle's files (S83R11-10), and seven of the twelve form cases cannot tell whether the comparison was skipped (S83R11-07, measured with a mutation that makes the comparison all the same: those seven cases stayed green).

### Step 7: the design under attack (RR83-11_probe_form.txt, RR83-11_probe_design.txt, RR83-11_probe_readback.txt, RR83-11_probe_committed_bundles.txt)

- **The owner's purpose.** A bundle whose list has two open rows, answered with `covered_by` a kept case about `config.txt` and with `does_not_apply` "不", passes the new lint. The read-back that the published generator makes of it, with the new lint beside it as after a release of this ticket alone, shows nothing of `cases`: no row id, no reason, no covering case. The owner would confirm a record whose digest covers answers the owner never saw. The interim ("the control plane lists them by hand") is a sentence of the leaf and of `not_built`; no rule of a reference says it and nothing checks it (S83R11-03).
- **The list's form.** Per break: a missing first bar on a row added at the end is skipped as text and the row asks nothing; full-width bars on that row, the same; a missing first bar on a middle row gives `the id "C3" is not C2` (repairable, but it names the wrong line's problem); a missing last cell gives `3 cells, not 4`; extra spaces are accepted; a full-width bar inside a case is accepted as text; full-width bars on the header give `the header is not ...`; a row out of order and a duplicated id give `the id ... is not C<k>`; an id reused after a close cannot happen (the k-th row is `C<k>`); a closed row without a reason gives `a closed row has no reason`; an empty line or a prose line inside the table is skipped and the rows after it are read; CR LF is read; a byte-order mark gives `a byte-order mark`; a second table after the first gives `the id "id" is not C3` or `2 cells, not 4`; an escaped bar gives `5 cells, not 4`; a tab gives the V13 reason. A list named `cases.md`, `CASES.MD`, in `modules/Tickets/`, or at the top, is taken as no list: every bundle passes, silently (S83R11-01, S83R11-02). The one line is enough to repair every refusal above; the two silent cases are the gap.
- **The base.** A draft with `<AT_DISPATCH>` gets only the two `BAD_VALUE` lines, so a draft is never compared; its answers are compared first when the control plane fills the base. A base without the list and a work tree with it: `LINT PASS`. A list committed after the base: `LINT PASS` for the bundle at the older base. A list added between confirmation and dispatch: the filled base meets it, and the answers are written then, after the rule-only review (S83R11-03). A reopened ticket's bundle always has a new base, so it meets every row. A shallow clone that does not reach the base: `CASES_LIST_UNREADABLE base` where the published lint passes, with no list anywhere (S83R11-05). A linked worktree and a slot of ticket 90: the `.git` file is found and the list read (the test of a linked worktree). A bundle written in a folder of an unrelated repository, as a test's temporary folder inside a repository: `CASES_LIST_UNREADABLE base` where the published lint passes (S83R11-05, residue). `GIT_DIR` of another repository in the environment: the lint asks the other repository and prints a false `... is not a commit of the repository that holds the bundle` (S83R11-04).
- **Bundles that exist.** See Found correct. A bundle committed with the key, once this repository has its list, turns both kept tests over the committed bundles red: measured with a filled copy of `83-5` with `cases` added under `doc/handoffs/`, the drafted helper gave `2 failed` (`CASES_LIST_MISMATCH cases: the base holds no list`), the fixed one `2 passed` (S83R11-06).
- **The refusals.** Each of the six codes is reached by a test, with its line; every line ends with `; to fix: `. A fix that does not end the refusal: an unreadable list stays refused for a bundle whose base is fixed after the list is corrected in a later commit (the line says to give the bundle that later commit as its base, so the line is right). Copying the sha256 from the `CASES_LIST_MISMATCH` line ends that refusal without reading the list again; the `CASES_UNANSWERED` lines that follow still ask each new row. Order with several defects: `BAD_VALUE branch`, `BAD_VALUE sentences[0].text`, the form lines of `cases`, `FILE_UNLISTED`, the comparison's lines, `STATE_DIGEST`. Exit codes: 0, 1, 2 for a git fault (`.git` file to nowhere, and git not on `PATH`), with nothing on standard output; 3 unchanged.
- **Adding and closing a row.** By hand, as records of the control plane or the project's owner. Nothing guards a close: the list is the project's file, the lint reads it at the base, and a seat cannot change the base, but the control plane can commit a closed row and no program checks "on the owner's word". A closed row costs every later ticket nothing and is never asked again; the reference allows no other change of a row, so a case that applies again is a new row (residue).
- **The release.** See Found correct and S83R11-03. Two tickets of the package do not hold a whole copy of one published file today; the walked acceptance path and item D of ticket 87 are later revisions of this ticket that change the same two whole copies in `release-edits/83/`, and ticket 85's reopening runs its script beside a copy of this lint (residue).

### Step 8: the owner's words

The revision gives what part 2 of the sample says: a list the project keeps, each ticket answering each open row with a covering test or a reason, an unanswered row refusing the check and so the dispatch (the runner's `check`, `install` and the read-back all run the lint first), and a case found by hand becoming a row. It adds nothing the owner did not ask for, beyond the closed state and the digest of the list, which serve those four. What it does not give, until S83R11-03 is fixed, is the owner seeing the answers before the confirmation.

- **To start**, a project's owner (or the control plane on the owner's word) commits modules/tickets/CASES.md, named exactly so, with the header `| id | state | case | closed because |`, the rule, and the first open row, `| C1 | open | <the case in one sentence> | |`. Every bundle whose base is that commit or later must then answer C1.
- **Each ticket then costs** one answer per open row in the manifest (the covering cases, or one sentence why not), the list's sha256 copied from the lint's line, and the rule-only review's reading of each answer. About 60 ms more per run of the lint (Step 9).
- **Still not caught**: whether a covering test tests its row's case, and whether a reason is true (a one-character reason passes); a case nobody put on the list; a renumbering without a gap and the removal of the last row; a list in another folder; a row closed without the owner's word; an answer written at the dispatch, which no review reads; and, until ticket 85's reopening, every answer in the read-back.

### Step 9: time (RR83-11_time.txt)

This repository's bundle `83-5`, filled, with a list of thirty open rows at its base and thirty answers, five runs each: the new lint (prototype) 0.136, 0.132, 0.132, 0.134, 0.133 s, `LINT PASS`; the published lint 0.073, 0.072, 0.080, 0.073, 0.071 s (it refuses the key). Three git commands add about 60 ms.

### Findings

| Id | Severity | Drift | Location | Finding |
| --- | --- | --- | --- | --- |
| S83R11-01 | high | (b) | reference 7.1; tests | A row added at the end without its first bar, or written with full-width bars, is not a table line and is skipped as text: the row asks nothing and no line says so |
| S83R11-02 | medium | (b) | reference 7.1, 7.3 | A list whose name differs from CASES.md only in case is taken as no list: every bundle passes and nothing says why |
| S83R11-03 | high | (b), (c) | leaf U7, Not in this revision, U13 (f); reference 7.6; `not_built` | The answers reach no reader before the confirmation: the read-back shows none of them, the interim is text that nothing checks, the release only "should" carry ticket 85's reopening, and an answer written at the dispatch is read by no review |
| S83R11-04 | medium | (c) | reference 7.3 | The lint's git runs with the caller's `GIT_DIR`, where the runner, the read-back and the ownership gate drop it; a hook's `GIT_DIR` makes the lint read another repository and print a false line |
| S83R11-05 | medium | (a) | leaf, owner bullet; reference 7.5; `scripts-readme-lint.new`; `not_built` | "A project without the list is refused nothing" is wider than the rule: a base the repository does not hold (a shallow clone, a copied bundle) is refused, and git must run |
| S83R11-06 | medium | (b) | `spec_bundle_cases_support.py` `committed_bundles` | The two tests over every committed bundle turn red the first time this repository commits a bundle with the key, which decision U8 plans |
| S83R11-07 | low | (a) | `test_spec_bundle_cases_answers.py` | Seven form sentences say "先不跟清單比對", which their tests cannot show: a comparison made all the same adds no line to those bundles |
| S83R11-08 | low | (a) | leaf U4; tests | U4 says every line is pinned by a test or its start; the problem of a table line without its last bar, and the problem of a closed row's reason that breaks rule V13, have no test |
| S83R11-09 | low | (b) | reference 7.1, 7.4 | `<k>` names both the number of cells and the row's place, and "a value as JSON writes it" leaves open whether characters outside ASCII are escaped |
| S83R11-10 | low | (b) | reference 7.4 | "after those of `sentence_language`" reads two ways against the lines `DUPLICATE_PATH`, `FILE_MISSING`, `DIGEST_MISMATCH` and `FILE_UNLISTED`, and no test pins it |
| S83R11-11 | low | (c) | reference 7.4 | With `cases` and no list at the base, 7.4 reads as if a `CASES_ROW_UNKNOWN` line followed for each answer; the test pins one line |

#### S83R11-01

Measured: a list `C1`, `C2` and a row `C3 | open | 同一個動作連做兩次 | |` added at the end without its first bar gives only `CASES_UNANSWERED C1` and `C2`; the same row with full-width bars `｜`, as a Chinese input method types them, the same. Adding a row at the end is the one change the owner makes by hand after a miss, so the owner's own row can be lost in silence.

Fix: the reference (whole fixed file, `data/spec-bundle.md`): in 7.1 a line that is not a table line and holds `|` or `｜` (U+FF5C) breaks the form; in 7.4 the new problem `line <n>: a line that holds a bar but does not start with |`. Tests (whole fixed `test_spec_bundle_cases_list.py`): two forms of `test_an_unreadable_list_refuses_every_bundle_with_one_line`, `[no-first-bar]` and `[full-width-bars]`. Manifest: their two sentences and the mutation M28. The leaf:

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit S83R11-01-list-form, old:

```text
A row is closed by its state `closed` and a reason; it keeps its place.
```

new:

```text
A row is closed by its state `closed` and a reason; it keeps its place. A line that holds a bar but does not start with one, as a row typed without its first bar or with the full-width bars of a Chinese input method, makes the list unreadable, so a row added by hand is never read as text and skipped (rule-only review RR83-11, finding S83R11-01).
```

The counts of the leaf that the seven new cases of S83R11-01, S83R11-02, S83R11-04, S83R11-08 and S83R11-10 and the mutations M28 and M29 change:

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit count-matrix, old:

```text
a finite matrix of 64 cases, deterministic verification: `READY_LOW_MODEL`.
```

new:

```text
a finite matrix of 71 cases, deterministic verification: `READY_LOW_MODEL`.
```

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit count-mutations, old:

```text
The mutations M01 to M27 each name the case they must turn red; the seat applied each change to the prototype and ran the case: each failed. The implementing seat writes the patches against its last commit.
```

new:

```text
The mutations M01 to M27 each name the case they must turn red; the seat applied each change to the prototype and ran the case: each failed. The rule-only review RR83-11 added seven cases and the mutations M28 and M29; its run of the base runner's `red` on the fixed bundle, with `base` `4fc3b0199bc6afc7f949c94c2970f247ea4d81c1`, printed `71 failed` and `RED VALID`, and its own prototype gave `71 passed`. The implementing seat writes the patches against its last commit.
```

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit count-sentences, old:

```text
One sentence per case, sixty-four, in `zh-Hant` (order item 0w, "1A"), each saying what the owner would see when the case passes and no more than its case proves. `not_built` holds nine entries, among them the four the brief requires:
```

new:

```text
One sentence per case, seventy-one, in `zh-Hant` (order item 0w, "1A"), each saying what the owner would see when the case passes and no more than its case proves. `not_built` holds eleven entries, among them two that the rule-only review RR83-11 added (an answer written at the dispatch is read by no review; a list in another folder is not found) and the four the brief requires:
```

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit tdd-rule, old:

```text
`test_an_unreadable_list_refuses_every_bundle_with_one_line` (eleven forms), `test_a_list_that_is_not_a_file_at_the_base_is_unreadable`,
```

new:

```text
`test_an_unreadable_list_refuses_every_bundle_with_one_line` (fifteen forms), `test_a_list_that_is_not_a_file_at_the_base_is_unreadable`, `test_a_list_whose_name_differs_only_in_case_is_unreadable`, `test_the_lines_of_the_form_of_the_key_stand_before_the_lines_of_the_files`,
```

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit defect-classes, old:

```text
a covering case whose test file is not an acceptance test (`[case-of-another-form]`) |
```

new:

```text
a covering case whose test file is not an acceptance test (`[case-of-another-form]`); a list whose name differs only in case (`cases.md`); a `GIT_DIR` of another repository in the environment; a row without its first bar or with full-width bars (`[no-first-bar]`, `[full-width-bars]`) |
```

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit done-red, old:

```text
**RED**: `RED VALID`, 64 cases, every one failed. RED0 at the dispatch base is the evidence; before it, the drafting seat's run of the base runner's `red` gave `64 failed` and `RED VALID` (decision U9), which is a statement.
```

new:

```text
**RED**: `RED VALID`, 71 cases, every one failed. RED0 at the dispatch base is the evidence; before it, the rule-only review's run of the base runner's `red` on the fixed bundle gave `71 failed` and `RED VALID` (decision U9).
```

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit done-mutations, old:

```text
the manifest's `mutations` M01 to M27, each patch written by the seat against its last commit,
```

new:

```text
the manifest's `mutations` M01 to M29, each patch written by the seat against its last commit,
```

#### S83R11-02

Measured: a list at `modules/tickets/cases.md`, `modules/tickets/CASES.MD`, `modules/Tickets/CASES.md` or `CASES.md`: `LINT PASS` for a bundle without answers. A list turned on under a wrong name turns the whole check off.

Fix: the reference: in 7.1 a file of the folder whose name is CASES.md with case ignored, but not exactly, is a list under another name and unreadable; in 7.3 step 3 the lint lists the folder, `git ls-tree -z <base> -- modules/tickets/`, takes the entry modules/tickets/CASES.md, else one equal to it with case ignored; in 7.4 the new problem `named <name>, not CASES.md`; in 7.6 a list in another folder is not checked. Test: `test_a_list_whose_name_differs_only_in_case_is_unreadable`, with its sentence. `not_built` gains "清單放錯資料夾（不在 modules/tickets 底下）時，檢查看不出來，當成沒有清單。". The leaf edit is the second half of:

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit S83R11-02-S83R11-04-git, old:

```text
A git that cannot be started or fails is a tool fault, exit 2, nothing on standard output.
```

new:

```text
A git that cannot be started or fails is a tool fault, exit 2, nothing on standard output. git runs without the variables that point it at another repository, the set that the runner's git runs without, so a `GIT_DIR` that a caller set is not followed (`test_a_variable_that_points_git_at_another_repository_is_not_followed`). The list's entry is found by listing the folder modules/tickets at the base, so a list whose name differs from CASES.md only in case is unreadable, not absent (`test_a_list_whose_name_differs_only_in_case_is_unreadable`); a list in another folder is not found (`not_built`).
```

#### S83R11-03

Measured: the read-back of a bundle that answers C1 with an unrelated kept case and C2 with "不" holds none of `C1`, `C2`, the reason or the covering case (RR83-11_probe_readback.txt). The leaf's interim is a sentence of "Not in this revision" and of `not_built`; the reference says only "Whether and how the read-back shows them is the matter of spec-bundle-readback.md", which says nothing of them. U7 says the release "should" carry ticket 85's reopening. And 7.5 has the control plane write the answers to rows added since the review when it fills the base at the dispatch, so no review reads those answers.

Fix: the release moves the new lint only together with ticket 85's reopening, so no version refuses a row whose answer its read-back hides; the reference says in 7.6 that an answer written at the dispatch is read by no review; `not_built` says both. Manifest: `not_built[4]` becomes "讀回裡還看不到每一列的回答和不適用的理由：那要另外重開票 85 來做；下一版發佈時兩者一起發佈，不會只發佈新的檢查。", and a new `not_built[5]` "派工時才補上的回答（填上基準提交後才遇到的新列），票的審查不會再讀一次。". The leaf:

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit S83R11-03-not-in-this-revision, old:

```text
Until that reopening is integrated, the confirmation record still covers every answer, because the answers are keys of the manifest (reference section 2), and the control plane lists in its report of the read-back each row a bundle answers "does not apply", with its reason.
```

new:

```text
The release that moves the new lint over the published one carries that reopening in the same version and does not move the lint without it (decision U7), so no version of the plugin asks a bundle for answers that its read-back does not show the owner. Until that release nothing of this revision acts: the new lint runs only in cell L2, on this bundle, which has no key `cases`.
```

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit S83R11-03-release, old:

```text
It should carry the reopening of ticket 85 in the same version, so that the owner sees the answers in the read-back from the first version that refuses an unanswered row.
```

new:

```text
It carries the reopening of ticket 85 in the same version and does not move the new lint without it, so that the owner sees the answers in the read-back from the first version that refuses an unanswered row; an answer written when the base is filled at the dispatch, after the rule-only review, is read by no review, and the read-back is then the only place where the owner sees it (reference section 7.6).
```

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit S83R11-03-choice-f, old:

```text
(f) That the control plane lists the "does not apply" answers in its report of the read-back until ticket 85's reopening (Not in this revision).
```

new:

```text
(f) That the release moves the new lint only together with ticket 85's reopening, so that no version refuses an unanswered row whose answers its read-back does not show (decision U7; rule-only review RR83-11, finding S83R11-03).
```

The control plane also writes the release condition into the carried rows of `REQ-20261120-044` for the next release, as decision U7 already asks for the rest of the release.

#### S83R11-04

Measured: a bundle in a repository without a list, run with `GIT_DIR` of another repository: `CASES_LIST_UNREADABLE base: <base> is not a commit of the repository that holds the bundle`, a false line; with a shared base it would apply the other repository's list. `spec_bundle_runner.py` (`GIT_REPOSITORY_VARIABLES`), `spec_bundle_readback.py` (`clean_environment`) and `ticket_ownership.py` (`HOST_GIT_VARIABLES`) run git without these variables; the new lint's 7.3 says "git runs with the lint's own environment".

Fix: the reference 7.3: git runs without `GIT_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE`, `GIT_OBJECT_DIRECTORY`, `GIT_ALTERNATE_OBJECT_DIRECTORIES`, `GIT_COMMON_DIR`, `GIT_NAMESPACE` and `GIT_PREFIX`, the runner's set. Test: `test_a_variable_that_points_git_at_another_repository_is_not_followed`, with its sentence and the mutation M29. The leaf edit is `S83R11-02-S83R11-04-git` above, and:

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit tdd-fault, old:

```text
3. 外部失敗／fail-closed：`test_a_bundle_outside_any_git_work_tree_is_not_compared`,
```

new:

```text
3. 外部失敗／fail-closed：`test_a_bundle_outside_any_git_work_tree_is_not_compared`, `test_a_variable_that_points_git_at_another_repository_is_not_followed`,
```

#### S83R11-05

Measured: a shallow clone that does not reach the base, no list anywhere: the new lint `CASES_LIST_UNREADABLE base`, the published lint `LINT PASS`; the same for a bundle in a folder of an unrelated repository; git not on `PATH`: exit 2 where the published lint passed. The refusal is right (the lint cannot know whether that base holds a list, and a check that passes without an answer is no guard); the statements are too wide.

Fix: the reference 7.5, first bullet, names both exceptions; `scripts-readme-lint.new` ends "A project without the list is refused nothing new, except a bundle whose base is not a commit of the repository that holds the bundle (reference section 7.5)."; `not_built[2]` becomes "沒有情況清單的專案不會被要求回答任何一列；只有規格包的基準提交不在它所在的版本庫裡時（例如只複製了最近幾個提交），會被拒絕。". The leaf:

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit S83R11-05-owner-sees, old:

```text
- A project without the list is refused nothing and is told nothing new.
```

new:

```text
- A project without the list is refused nothing and is told nothing new, with two exceptions: a bundle whose base is not a commit of the repository that holds it (a shallow clone that does not reach the base, a bundle copied into another repository) is refused, because the lint cannot tell whether that base holds a list, and the lint of a bundle in a git work tree runs git (reference section 7.5).
- A row added by hand without its first bar, or written with full-width bars, and a list whose name differs from CASES.md only in case, make the list unreadable: they are never passed over in silence (reference sections 7.1 and 7.3).
```

#### S83R11-06

Measured: see Step 7, "Bundles that exist". Decision U8 plans this repository's list after the release; its next bundle answers it with `cases`, and `test_every_committed_bundle_passes_once_filled_in_a_project_without_a_list` and `test_every_committed_bundle_is_asked_the_open_row_of_a_list_that_the_project_turns_on`, which stay in `tests/` and run in CI, then fail.

Fix: `committed_bundles()` in the whole fixed `spec_bundle_cases_support.py` returns the committed bundles without the key `cases`; the module docstring of `test_spec_bundle_cases_kept.py` says so; the sentence of the first test becomes "這個版本庫裡每一個已存在、還沒有回答區的規格包（包括已寫好還沒派工的票 87 到 90），填上基準提交和分支後，在沒有清單的專案裡都通過新的檢查。". The leaf:

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit S83R11-06-committed-bundles, old:

```text
(`test_every_committed_bundle_passes_once_filled_in_a_project_without_a_list`, which copies each to a project without the list).
```

new:

```text
(`test_every_committed_bundle_passes_once_filled_in_a_project_without_a_list`, which copies each committed bundle without the key `cases` to a project without the list; a bundle with the key answers this repository's own list and is left out, so the two tests over the committed bundles do not turn red when this repository commits its first bundle with the key).
```

#### S83R11-07

Measured: with the comparison made even after a line of the form, the drafted cases `[unknown-key]`, `[both-answers]`, `[unknown-key-in-an-answer]`, `[covering-not-a-list]`, `[case-of-another-form]`, `[case-named-twice]` and `[reason-not-a-plain-sentence]` stayed green (RR83-11_mutations.txt, last block). Their sentences say "只印這一個問題，先不跟清單比對" or "只印這一個問題".

Fix: in the whole fixed `test_spec_bundle_cases_answers.py`, the form cases, `test_the_key_is_not_an_object`, the three cases of `test_an_answer_without_a_covering_case_or_a_reason_is_refused` and `test_a_covering_case_that_is_not_a_case_of_the_bundle_is_refused` write a base whose list `GROWN` has a fourth open row that no answer names, so a comparison made all the same adds lines. With the fix each such mutation turns its case red (RR83-11_mutations_fixed.txt). No sentence changes.

#### S83R11-08

Fix: two forms of `test_an_unreadable_list_refuses_every_bundle_with_one_line`, `[no-last-bar]` and `[reason-not-a-plain-sentence]`, with their sentences. The leaf's counts are the edits under S83R11-01.

#### S83R11-09

Fix: the reference 7.1 says that `<k>` is the row's place counted from 1; 7.4 calls the number of cells `<m>` (`line <n>: <m> cells, not 4`) and says that `C<k>` is the id that the row's place requires, and that `<value>` keeps every character outside ASCII as it is, as every other line of the lint writes a value. No line's bytes change: the tests already pin `the id "C3" is not C2` and `5 cells, not 4`.

#### S83R11-10

Fix: the reference 7.4: the lines of the form of `cases` stand "directly after those of `sentence_language` and before the lines `DUPLICATE_PATH`, `FILE_MISSING`, `DIGEST_MISMATCH` and `FILE_UNLISTED`". Test: `test_the_lines_of_the_form_of_the_key_stand_before_the_lines_of_the_files`, with its sentence; a mutation that moves the form lines after the file lines turns it red.

#### S83R11-11

Fix: the reference 7.4: "the `CASES_LIST_MISMATCH` line of `cases` where the base holds no list, which is then the only line of the comparison too". The test `test_answers_to_a_list_that_the_base_does_not_hold_are_refused` already pins it.

#### Which fixes change what later work stands on

- **The key's name or form**: no fix changes `cases`, `list_sha256`, `answers`, `row`, `covered_by` or `does_not_apply`.
- **The list's place, name or form**: the place and the name stay modules/tickets/CASES.md. The form changes: a line that holds `|` or `｜` and does not start with `|` makes the list unreadable (S83R11-01); a file of modules/tickets whose name is CASES.md with case ignored, but not exactly, makes it unreadable (S83R11-02); the lint finds the entry by listing the folder, `git ls-tree -z <base> -- modules/tickets/`, not the one path (S83R11-02); git runs without the eight repository variables (S83R11-04). The read-back of ticket 85's reopening, which reads the list at the base too, should read it by the same rules.
- **The codes**: unchanged, the same six. **The texts of the lines**: two new `<problem>` texts of `CASES_LIST_UNREADABLE modules/tickets/CASES.md`, `line <n>: a line that holds a bar but does not start with |` and `named <name>, not CASES.md`; no existing text changes. The order of the lines is now fixed against the lines of the bundle's files (S83R11-10), as the prototype and, I expect, the drafting seat's prototype already wrote them.
- **The section numbers of the reference**: no fix changes them (7.1 to 7.6, and 8 "Not in this format"). The revision itself moves "Not in this format" from 7 to 8 (see Residue).

### Questions only the owner can answer

None. The release condition of S83R11-03 holds the refusal back until ticket 85's reopening is released with it; that is the order decision U7 already recommends, and it changes no byte that a test pins. The drafting seat's optional question on the English header words stays optional: the owner's sample names no words, and changing them would change bytes that the tests pin.

### Residue

- Ticket 85's leaf, `85-read-back-generator.md` line 139, cites "spec-bundle.md section 7" for what is not in the format; after the release that section is 8. Ticket 85's reopening, which rewrites that leaf, changes the citation to section 8.
- Ticket 85's reopening should run its script beside the lint in `release-edits/83/`, not beside a copy of its own, so that two whole copies of one lint do not drift before the release.
- The walked acceptance path and item D of ticket 87 are later revisions of this ticket that change the same two whole copies in `release-edits/83/`; if the release comes between them, those revisions change published paths instead.
- After the release, `NEW_LINT` points at the published lint, and the four cases that compare the new lint with the published one compare the lint with itself; the release may keep or drop them (decision U7 says so).
- The existing tests of tickets 83 and 85 write their bundles in pytest's temporary folder. If that folder lies inside a git work tree (a `--basetemp` inside a repository, a home folder that is a repository), the new lint gives them `CASES_LIST_UNREADABLE base` and those tests fail. On this host the folder is outside any work tree.
- No program checks that a row is closed on the owner's word, or that an open row's case text is not changed in place; `list_sha256` shows such a change to a draft only.
- The kept edit `agents-sources` puts modules/tickets/CASES.md among a target's standard places, whose next paragraph speaks of required sources that are missing; ticket 87's kept edit does the same for its records. A reader of `AGENTS.md` may take the list for a required source.

### Files of the fixes

With all fixes applied in the working copy: the published lint printed `BAD_VALUE base`, `BAD_VALUE branch` and `LINT FAIL (2)` on the fixed draft, and `LINT PASS` on a copy with `base` `4fc3b0199bc6afc7f949c94c2970f247ea4d81c1` and `branch` `cp/wave3-83-r11`; the fixed prototype printed `LINT PASS` on the same copy (RR83-11_fixed_lint_mypy.txt); the base runner's `red` on that copy printed `71 failed`, `RED VALID`, `exit=0` (RR83-11_red_base_fixed.txt); the fixed prototype passed every case, `71 passed` (RR83-11_fixed_cases.txt); `mypy --strict --python-version 3.11` on the four test files and the prototype printed `Success: no issues found in 5 source files`; V1 printed `verified c25dfa86b385d50ddbec2b45f19d05c6c03a62d3` and P1 `475 passed, 1 skipped` (RR83-11_V1_P1.txt); M28, M29 and the mutations of S83R11-02, S83R11-07 and S83R11-10 each turned their case red (RR83-11_mutations_fixed.txt).

Whole fixed files under `RR83-11_new/`, at their repository paths:

- `doc/handoffs/2026/workflow-governance/bundle/83-5/data/scripts-readme-lint.new`: sha256 `b67dc060ab4f76d1481efe489affec71a77752afa3084e4d228b534da38e7769`
- `doc/handoffs/2026/workflow-governance/bundle/83-5/data/spec-bundle.md`: sha256 `1d374ad473501dd2008712159da030b664711915886653c790a81318b613dacf`
- `doc/handoffs/2026/workflow-governance/bundle/83-5/manifest.json`: sha256 `441a18bcf406a0c816246a867d48172fbcb2ebe658d4aa4603864dbb75b164fd`
- `doc/handoffs/2026/workflow-governance/bundle/83-5/tests/spec_bundle_cases_support.py`: sha256 `fd9d3cb34edcb99c186d8a70a2948d030d4df5a8b5f638f386416f66aff717a4`
- `doc/handoffs/2026/workflow-governance/bundle/83-5/tests/test_spec_bundle_cases_answers.py`: sha256 `3ebfed0c54f77ed33e3ca808967f366384abdb77ab607d3068105c8f418f850f`
- `doc/handoffs/2026/workflow-governance/bundle/83-5/tests/test_spec_bundle_cases_kept.py`: sha256 `7f9f2a2b2da954fbdd0e9f2531144b38b3650cd5f95382d2f0bcc19246117248`
- `doc/handoffs/2026/workflow-governance/bundle/83-5/tests/test_spec_bundle_cases_list.py`: sha256 `3d9a32afbc825d684f671b7b679b3f9e61f6caa8ddc64ad925ab370fb288da0c`

Not changed: `data/agents-sources.old`, `data/agents-sources.new`, `data/scripts-readme-lint.old`. `ticket.revision` stays 11, `base` and `branch` stay `<AT_DISPATCH>`. The manifest's `tests` and `data` digests are those of the fixed files. The leaf edits are the fifteen above; with all of them applied, `lookup` prints `LOOKUP PASS 3` and `map --check` `MAP OK 285`.

## Revision12: the exact fixes applied (control plane, 2026-12-24)

Under the strict tier the control plane applied the eleven fixes of `RR83-11` word for word, and there is no further rule-only round (L-19).

- The seven files the reviewer left whole under its output folder (the manifest, the reference, one kept new text and the four test files) were hashed, each digest was found in the section, and they were copied in unchanged.
- The reviewer left no whole leaf. The control plane applied the section's fifteen leaf edits by a script that takes each old and new text from the section and requires the old text to occur exactly once.
- Then, as the control plane's own part of a new revision: the leaf's rows "Agent Context binding" and "Closure revision" say revision12, the manifest's `ticket.revision` is 12, and the index row says revision12. The state row is unchanged. The manifest's sha256 is now `1ffec5d4ef7ab7a0e70413b9a8afb7a5a8b62bfa669b39dffc947f8418619c0a`, with `base` and `branch` `<AT_DISPATCH>`: 8 cells, 29 mutations, 71 sentences, 11 `not_built` entries.
- Checked after the change: the digest of every `tests` and `data` entry is that of its file; each `owner_words` row occurs once as a first cell in the requirement file and holds its quotation; `lookup` on the leaf and `map --check`. The lint, the red rule, the prototype run and mypy on the fixed files are the reviewer's statements; the control plane did not repeat them.
- Looked at when the seat returned: its working copy printed nothing for `git status --porcelain --ignored` and stood at its commit; its scratch folder was empty. Its captures were not committed and were removed with its output folder; a capture name in the section above names a file that no longer exists (order item 0ao).
- The reviewer's residue is carried with the ticket's code review; its points on ticket 85's reopening and on the later revisions of this ticket are given to the seats that draft them.

### What the control plane tells the owner of this review (2026-12-24)

Two high findings. A row added to the list without its first bar, or with full-width bars, was skipped as text and asked nothing, with no line saying so: now such a line makes the list unreadable and the lint says which line. And the answers reached no reader before the confirmation: the read-back shows none of them until ticket 85 is reopened, and the interim listing by the control plane is text that nothing checks; so the new lint is not released before ticket 85's reopening ships with it. Still not caught, in the reviewer's words: whether a covering test really tests its row or a reason is true; a case nobody put on the list; a row closed without the owner's word; a list in the wrong folder.

### Token use of revision11 and revision12

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting, revision11 (`D91-1`) | 109 | 33836665 | 192885 | over on both (110000 output, 23000000 processed) |
| Rule-only review of revision11 (`RR83-11`) | 115 | 32467837 | 143732 | over on both |

## Revision13: the walked acceptance path, on top of revision12 (drafted 2026-12-24)

The owner's answer of 2026-12-24 (`REQ-20261120-044`, order item 0ap, part 1 of the sample, questions 1 and 2, "四項都A"; item 4 of the table of order item 0ak; theme T10): a ticket names the steps a user can see; the review seat, not the seat that wrote the code, walks them with real tools, and the owner walks what it cannot reach; every ticket whose result a user can see carries the steps, and a ticket of documents only is exempt.

A ticket-drafting seat (run `D83-13`, profile `ticket-review`, effort `high`) wrote the change from a brief of the control plane (not tracked), against `3c714b90c3f17798f35637bf1ed5112c266403fc`, in one working copy that the control plane made for it. Revision12 was not dispatched, so the change is a further revision of the same ticket and bundle `83-5`. The control plane copied the eleven files in unchanged (the leaf, the manifest, the reference, one changed kept text, one new kept edit of two files, a helper and four new test files), then set the leaf's two revision cells and the manifest's `ticket.revision` to 13. The manifest's sha256 is now `aec803ee8e4079c9546ca5849c93e42a6b1277e01ad5db7c3e7cea2761009290`.

### The decomposition question, put to the delta review

The bundle now holds two closures: the list of cases (71 cases) and the walked path (93 more; 164 in all, 52 mutations). The drafting seat says that, read per refusal, the decomposition rule's "exactly one observable closure" makes this `SPLIT_REQUIRED`, and that the rule's own exit for two slices that write one contract is one owner; with one owner and one leaf the only split is in time. Its fallback: revision12 is dispatched as it stands, and the walked path becomes the next revision in a bundle `83-6`, reopened from revision12's integration. The control plane keeps one revision for the review to judge, because ticket 89 took a third item before its dispatch and its delta review did not object; if the review finds `SPLIT_REQUIRED`, the control plane returns this ticket to revision12 and keeps the walked path's files for bundle `83-6`.

### What the control plane checked of the draft

The eleven files hold no CR byte and end in a line break; the leaf and the manifest have the digests the seat reported. Each entry of `owner_words` names a row that occurs once as a first cell in the requirement file, and its quotation occurs in that row. The digest of each `tests` and `data` entry is that of its file. No file holds a name the repository must not hold. Looked at, not taken from the seat's statement: the seat's working copy printed nothing for `git status --porcelain --ignored` and stood at the commit above; its scratch folder was empty. The control plane did not run the tests or the red rule; the delta review does.

### What the drafting seat reports

- **The key**: `walk`, an optional key of a schema 3 manifest; exactly one of `steps` (1 to 20) or `documents_only` (a sentence). A step has an id `W<k>`, a kind, where, what is done, what must be seen and the most seconds. A command step adds the command, its exit and the lines it must print; a screen step adds who walks it (`review` or `owner`) and, for the owner, why. Four new lint codes.
- **Two kinds of step**: the runner's new `walk` runs every command step itself on the candidate and compares the exit, the lines and the seconds, so such a step rests on no seat's word; for a screen step the program checks what the record says.
- **The record**: a file beside the bundle that names the manifest's digest and the candidate; the review seat writes its entries with `walk-record`; the control plane adds the owner's entries from the owner's words in a requirement row; pictures are named by digest and kept outside the repository.
- **The gate**: `walk` refuses a missing record, a missing step, another candidate or bundle, a step not seen, and a step over its seconds; each line says the step and what to do. The review seat runs it before its verdict and the control plane before the integration. The integration script itself does not refuse.
- **Existing bundles**: a bundle without the key gets no lint line and `WALK NOT_NAMED`; the key is not required by a program, so frozen bundles stay valid; that a new bundle carries the key is held by the rule-only review and, after ticket 85's reopening, shown in the read-back.
- **Probes** in the working copy: the base runner's `red`, `164 failed`, `RED VALID`; the walk's cases passed against a throwaway prototype (`89 passed`, and 4 of 4 of the kept file); each of the 23 new mutations turned its case red; `mypy --strict` clean on eleven files; `LOOKUP PASS 3`; the published lint passes on a copy with base and branch filled. Not run: revision12's list and answers files against the prototype, which held no section 7.
- **Cuts of other tickets, none drafted**: ticket 85's reopening (the read-back's block for the answers and a block for the steps); a refusal in the integration script (a new ticket, not now); one line of `CodeReview.md` naming the walk capture as review evidence (a kept edit of the next release).
- These are the seat's statements; the delta review repeats what it needs.

### Open with the owner

Nothing must be answered before the dispatch.

### Token use of the drafting of revision13

| Seat | Calls | Processed | Output | Expectation (`ticket-review`) |
| --- | --- | --- | --- | --- |
| `D83-13` | 86 | 23713337 | 183643 | processed 23000000, output 110000: over on both |

## Revision13 (commit `9d7ba5da`), independent `ticket-review` seat, delta review of the walked acceptance path

Verdict: `CHANGES_REQUESTED`.

Run id `RR83-13`, profile `ticket-review`, effort `high`. Working copy `.worktrees/slot-01`, detached at `eff7ee7dda189e609bf6b4163e920020fd563de1`; Python 3.11.9, pytest 9.1.1, mypy 2.3.0, git 2.54.0.windows.1. Reviewed: `git diff 45b4c973 9d7ba5da` of the leaf and of bundle `83-5`. The captures named below are in the review's output folder `RR83-13_<name>.txt`. A prototype result is this seat's statement, not evidence.

### The decomposition

`SPLIT_REQUIRED` (finding S83R13-01). `ticket-decomposition.md` admits `READY_LOW_MODEL` only for "exactly one observable closure, one implementation owner, one primary change/effect boundary", and routes to `SPLIT_REQUIRED` "when the contract is complete but more than one observable closure, owner/effect boundary or independently verifiable responsibility remains". Revision12 has one closure: the lint refuses, before the dispatch, a bundle that leaves a row of the list unanswered. Revision13 adds a second: the runner refuses, after the review, a candidate whose walk does not pass. They have two effect boundaries (the lint before the dispatch; a new runner command after the review), and they are verified independently: the 71 cases and the 93 cases are in separate files, the walk's helper takes from the cases' helper only its bundle builders, and no walk case needs the list. Decision Z1 says the same ("read per refusal ... that reading gives `SPLIT_REQUIRED`"). Its reasons for one revision are not criteria of the rule: "keep one owner or create a prior contract ticket with an explicit integration order" is met by one owner, ticket 83, and an order, revision12 then revision14; the cost of a second review and dispatch, the precedent of ticket 89 and the common release are not in the rule. The contract of revision12 is complete and reviewed (RR83-11), so nothing upstream is missing.

So the control plane takes the fallback of decision Z1: revision12 is dispatched as it stands, and the walked path becomes revision14 in a bundle `83-6`, reopened from revision12's integration. What belongs to the walked path alone, exactly:

- **Return to revision12.** The leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md` and every file under `doc/handoffs/2026/workflow-governance/bundle/83-5/` take their bytes at `45b4c973` back. `modules/tickets/ownership-map.json` loses what `9d7ba5da` added for `feature = walked acceptance path` (`map --repo . --write` after the leaf is back), and `modules/tickets/workflow-governance/README.md` its revision13 wording. The review record keeps its section `## Revision13` and this section as records.
- **Files of the walked path alone** (to bundle `83-6`, with the fixes of this review): `tests/spec_bundle_walk_support.py`, `tests/test_spec_bundle_walk_key.py`, `tests/test_spec_bundle_walk_gate.py` (fixed), `tests/test_spec_bundle_walk_record.py`, `tests/test_spec_bundle_walk_kept.py`, `data/scripts-readme-runner.old`, `data/scripts-readme-runner.new`; and the walked path's changes to two files that revision12 also holds: `data/spec-bundle.md` (fixed; revision13 changed, in its opening, the list of the runner's work and the schema paragraph, then the table of section 2 and the paragraph after it, the line of rules V17 and V18 in section 3, the table of section 4, the usage block of section 5 and section 9, and added section 8) and `data/scripts-readme-lint.new` (its last sentence on the key `walk`). In bundle `83-6` these two are installed over revision12's copies, so its boundary gives them as `modify`, with the new runner and the two `scripts-readme-runner` files as `create`.
- **Manifest entries of the walked path alone** (manifest at `9d7ba5da`, sha256 `aec803ee...9290`, or the fixed one of this review): the five `tests` entries and the two `data` entries above; the 93 entries of `sentences` (96 with the fixes) whose `case` is in a `test_spec_bundle_walk_*` file; the last six entries of `not_built` (seven with the fixes); the mutations M30 to M52 (and M53 of the fixes); in cell `P1` the four walk test files; in cell `T1` the new runner and the five walk files. In bundle `83-6` three cases pass at its base, because revision12's new lint gives the same lines as the published one for them (capture `RR83-13_split-base.txt`, run with the published lint in place of the new one and no new runner): `test_spec_bundle_walk_key.py::test_a_bundle_without_the_key_gets_the_lines_of_the_published_lint` and `test_the_key_is_unknown_in_an_older_schema[schema-1]` and `[schema-2]`. They go to `pass_at_base` of `83-6` and lose their sentences (rule V14), or that bundle's `red` is invalid.
- **Places of the leaf of the walked path alone** (to the leaf of revision14): the boundary lines `create` of the runner, of the two `scripts-readme-runner` files and of the five walk test files; `feature = walked acceptance path` and the words "walked acceptance path" of the first lookup line; in the rows 對應規格 ID, 規格撰寫 AI, Closure revision, XSS classification and 責任邊界 the revision13 words; the paragraphs **Revision13**, **The problem of revision13** and **What the owner will see after revision13**; items R, S and T; the bullets of "Not in this revision" on the read-back's lines for the walk and on a tool that drives a screen, and the runner clause of its last bullet; the section "Decisions of revision13, with their evidence" (Z1 to Z13); in 公開契約 the clause from "the key `walk`"; the TDD list of revision13; the "revision13:" parts of the defect class table; in 完成定義 the counts 164 and nine and seven (revision12: 71, four, five), the D1 lines of the runner, the two `scripts-readme-runner` files and the five walk files, the mutations M30 to M52, and the bullet **WALK**; in 正式環境移植 SOP the words "and the walk".

The fixes below are needed in either cut. With `SPLIT_REQUIRED` they are the walked path's content for bundle `83-6` and the leaf of revision14; revision12 needs none of them.

### Found correct

- **Form.** The changed rows of the leaf keep the template's fields; the boundary creates the 18 paths of D1; `forbid` still lists every published tree and the acceptance tests of the spec bundle tools by name. A copy of the manifest with `base` `eff7ee7dda189e609bf6b4163e920020fd563de1` and `branch` `ticket/83-r13-rr` gives `LINT PASS` with the published lint; with `--ticket` the one line `STATE_DIGEST`, as for every draft. The 16 digests of `tests` and `data` are the files' sha256. The five quotations of `owner_words` each stand in the row their `row` names, byte for byte. `ticket_ownership.py lookup` printed `CANDIDATE` for tickets 18, 65 and 66 and `LOOKUP PASS 3`; `map --check` printed `MAP OK 285`. The old texts of the kept edits `scripts-readme-runner`, `scripts-readme-lint` and `agents-sources` occur once in their targets. Capture `RR83-13_form.txt`.
- **Red at the base.** The base runner's `red` on the filled copy printed `164 failed`, `RED VALID`, exit 0 (`RR83-13_red-base.txt`).
- **The key, the record and the gate** read without a choice in these places, and my prototype followed them: the lines and order of the lint (8.3), the four new codes word for word, the record's place and name (100 characters for this repository, under the 120 of `tests/test_tracked_path_length.py`), the lines of `walk` and `walk-record` and their order (8.5, 8.6), `WALK NOT_NAMED` and `WALK DOCUMENTS_ONLY` as the one line of WALK.txt with its step line.
- **Mutations.** I applied all 23 mutations M30 to M52 to my prototype by hand, in their sentences' sense, and ran each named case: each was red (`RR83-13_mutations.txt`; M41 run a second time in its faithful form).
- **The bundles that exist.** The bundles `83-1` to `92-1` give the same lines from the published lint and from my prototype lint (`RR83-13_bundles-lint.txt`); the kept case gives `WALK NOT_NAMED` for each committed bundle.
- **The published tools on a bundle with the key** refuse it: the lint prints `UNKNOWN_KEY manifest: the key "walk" is not defined` and `LINT FAIL (1)`, the runner's `check` `LINT exit=1`, and `walk` is an unknown command (`RR83-13_published-tools.txt`). A project on 0.6.0 sees nothing of this revision.
- **The exemption and the bundles without the key** are said where the owner reads them: `not_built` holds that a bundle without the key passes and that the review holds the rule, and section 8.2 assigns the refusal of a new bundle without the key to the rule-only review. Nothing compares `documents_only` with the boundary block; only the review and the read-back of ticket 85's reopening show it. That is said in 8.2.
- **The not-the-implementer rule.** Z4 and 8.7 say plainly that the seat id is a word in a file and that the control plane and the code review hold the rule. A record that names a candidate cannot lie in that candidate's own tree, because a commit cannot name itself; so the program does hold that the implementing seat cannot commit the record of its own candidate.

### The prototype (step 4)

Written from section 8 alone on copies of the published lint and runner, before reading the tests' expectations (capture `RR83-13_proto-first.txt`): 84 passed and 8 failed of the 92 cases other than the regression case. Two choices made the failures, and both are findings: the `<reason>` of `WALK_RECORD_INVALID`, which the tests pin word for word and the reference does not give (four cases, finding S83R13-06), and whether `walk-record` makes the record's folder, which the tests need and the reference does not say (four cases, finding S83R13-06). With those two changed, the 93 cases passed in 375.75 s (`RR83-13_proto-93.txt`). Other choices that no test decides are findings S83R13-05, S83R13-06 and S83R13-09: what the lines are compared with, how the kind of a picture is found, whether a record entry given twice or out of order breaks the form, what order the checks of one entry take, and the environment of a command step.

### Attacks (step 7)

Probes of my prototype in scratch repositories (`RR83-13_probes.txt`, `RR83-13_probe-hang.txt`):

- p01: a review entry with the seat id `implementation-1`, the sentence "看到了。" and a picture of one byte `x` named by its sha256 gives `WALK PASS 1`. p12: a text file named `.png` is taken by `walk-record` and passes.
- p02: an owner's entry whose quotation was never said and whose source file does not exist gives `WALK PASS 1`.
- p03: a picture removed after the record gives `WALK_PICTURE_MISSING`.
- p04: with `GIT_DIR` of another repository in the environment of `walk`, a command step `git log -1 --format=%s` printed the other repository's commit (`another repository`), not the candidate's: the step does not run on the candidate. The same effect can make a step pass wrongly (finding S83R13-05).
- p05: a variable of the walker's environment and a file outside the clone reach the step and stand in its capture.
- p06: a step that starts a child holding the pipe and the clone, limit 2 s: `walk` returned after 15.9 s, because the kill reaches the step's own process only and the clone removal waited for the child; a child that lives longer leaves the clone, a tool fault (finding S83R13-05).
- p07: the byte FF is matched by the expected line `\xff`, and a printed line `exit=0` by `exit=0`, which the capture writes `\exit=0` (finding S83R13-05).
- p08: `sys.exit(256)` gives exit 256 on this host, never equal to an `exit` of 0 to 255; on a POSIX host the same program exits 0.
- p09: a record with an entry given twice, or out of the order of the steps, is refused only because my prototype chose so; no case pins it (finding S83R13-06). A record with CR LF is read; one with a byte-order mark is refused.
- p10: `documents_only` on a candidate that adds a file gives `WALK DOCUMENTS_ONLY`.
- p11: `walk-record` refuses a second entry for a step in one record, but writes a second record of the same candidate in another file, which `walk` then passes (finding S83R13-08).

**What the gate proves.** For a command step: that the program, run once in a fresh clone of the candidate with the environment of whoever runs `walk`, ended before its limit with its exit and printed each named line in order; not that the lines mean what `see` says. For a review seat's screen step: only that a record names this manifest and candidate and holds an entry of the review seat with `seen` true, seconds within the limit and a file in the evidence folder whose sha256 is its name; not who walked, what was seen, or that the file is a picture. For an owner's step: only that such an entry holds a quotation of the form of section 6; not that the owner said it or that its row exists. The gate stops a walk that was skipped or a record that was left incomplete; it does not stop one that was forged, and it acts only when the control plane runs it.

**The gate's place.** `walk` is run by the review seat and by the control plane; `integrate.py` does not run it. A control plane that does not run it integrates. The leaf's sentence "checked by a program before the integration" and the reference's "A candidate is not integrated while that run prints `WALK FAIL`" read as a gate; it is a rule of the control plane (finding S83R13-03).

**The release.** After the split, three whole copies wait under `release-edits/83/` (the lint, the runner, the reference) with three kept edits, and the release must also carry ticket 85's reopening and the two rule edits of decision Z1 and finding S83R13-02. Ticket 87's item D, a later reopening of ticket 83 that adds the key `defect_record`, meets the copies, not the published scripts, if it comes before the release; the leaf does not say so (finding S83R13-10).

### The owner's words (step 8)

Part 1 of the sample and the answers to questions 1 and 2 are given, except where the findings say: the steps are named in the manifest, so the confirmation fixes them; the review seat walks with its own tools, the owner walks what it cannot reach, and the control plane records the owner's words; a missing step, a step over its limit or one not seen is refused. The read-back that shows the steps waits for ticket 85's reopening, which the release carries. Two departures from the sample are small and stated: a command step has a capture and no picture, and an owner's step may have no picture, its evidence being the owner's words, as question 1 A ("記成證據") reads. Nothing is built that the owner did not ask for.

What each one does and what it costs, per ticket. The ticket's author names 1 to 20 steps, each with where, what is done, what must be seen and the seconds, and for a command step its argv, exit and lines; or says `documents_only` and why. The review seat runs `walk` once (measured below: about two seconds for three small command steps on this repository), walks each screen step with its host's tools, takes a picture and runs `walk-record` for it. The owner walks each step that is the owner's, once, and answers in words; the control plane writes the row, runs `walk-record` for it, copies the review seat's record beside the bundle, commits it, and runs `walk` again before the integration. Still not caught: a forged record or picture, a picture of the wrong screen, an owner's entry not said by the owner, a false `documents_only`, a new bundle without the key, an integration that skips `walk`, a command step whose result depends on the walker's environment, and a second record file of one candidate.

### Time (step 9)

My prototype's `walk` with three command steps (the published lint on bundle `83-4`, `ticket_ownership.py map --check`, `git log -1`) on this repository at `eff7ee7d`, five runs: 1.6, 2.8, 2.5, 1.9 and 2.3 s of wall time, each `WALK PASS 3`, the steps measured 0.1, 0.2 and 0.0 s; the clone is most of it (`RR83-13_timing.txt`). One small step, five runs: 0.0 s each (`RR83-13_probe-hang.txt`). The regression case `test_the_runner_cases_of_ticket_83_pass_against_the_new_runner` alone: 213.41 s (`RR83-13_regression-set.txt`); the leaf does not state it. Cell P1 has no time limit (the runner's `run` gives a cell none), so it fits; P1 now holds about eight minutes of cases.

### Findings

| Id | Severity | Drift | Location | Finding |
| --- | --- | --- | --- | --- |
| S83R13-01 | high | (b) | leaf decision Z1, Z13 (a); bundle `83-5` | One revision holds two observable closures with two effect boundaries, each verifiable alone: `SPLIT_REQUIRED` under `ticket-decomposition.md` |
| S83R13-02 | medium | (c) | reference 8.7; leaf Z1 | `AGENTS.md` P0 says a screenshot or a file not committed is not review evidence; a picture of a walk is both, and 8.7 makes it the evidence the code review reads |
| S83R13-03 | medium | (a) | leaf paragraph "The problem of revision13", the bullet on `walk`, Z6; reference 8.6 | The words read as a program that stops the integration; nothing runs `walk` at the integration, so it is a rule of the control plane |
| S83R13-04 | medium | (a) | `not_built`; sentences of two cases; leaf Z5, Z11 | No program ties an owner's entry to words the owner said or to its row, and the owner is not told; two sentences say "依你的原話" of what the test does not show |
| S83R13-05 | medium | (b) | reference 8.6 step 3; leaf Z2, Z3 | A command step gets the variables that point git at another repository (p04), its children are not ended and can make the clone removal a fault (p06), and the reference does not say what `lines` is compared with (p07) |
| S83R13-06 | medium | (a) | reference 8.4, 8.5; test `test_a_record_that_breaks_its_form_is_refused` | The tests pin the reasons of `WALK_RECORD_INVALID` word for word and need `walk-record` to make the record's folder, and the reference gives neither; an entry given twice or out of order is not pinned by any case; how a picture's kind is found is not said |
| S83R13-07 | low | (a) | nine sentences of `sentences` | Sentences wider than their cases |
| S83R13-08 | low | (b) | reference 8.4, 8.7; leaf Z4 | "never rewritten" holds for one file only: a second record of the same candidate in another file passes (p11) |
| S83R13-09 | low | (b) | reference 8.6; leaf Z6 | A command step at exactly its limit is ended, so "a step at its limit passes" holds for screen steps only; the line rounds the measure |
| S83R13-10 | low | (c) | leaf Z8 | A later reopening of ticket 83 before the release (ticket 87's item D) meets the whole copies under `release-edits/83/`; the leaf does not say so |

#### S83R13-01

Exact fix: the cut of section "The decomposition" above. The control plane returns the leaf, bundle `83-5`, the ownership map and the index row to their bytes at `45b4c973`, dispatches revision12 as it stands, and after revision12's integration drafts revision14 of this leaf in bundle `83-6` from the places, files and entries listed there, with the fixes below applied, three cases moved to `pass_at_base` as listed, a new base, and the state row of a reopening from that integration. No leaf edit of this finding: the leaf of revision12 is restored, not edited.

#### S83R13-02

Exact fix: the reference (section 8.7, in `RR83-13_new/`) and these edits.

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit p0-screenshot, old:

```text
applies the kept edits of tickets 83 and 85 to the root documents; not drafted here.
```

new:

```text
applies the kept edits of tickets 83 and 85 to the root documents; not drafted here. The same release carries an edit of `AGENTS.md`, section P0 on permissions, whose line that a screenshot or a file that is not committed is not review evidence a picture of a walk breaks: the picture is a screenshot kept outside the repository, and section 8.7 makes it the evidence of its step that the code review reads. Both edits are rule-bearing; each is drafted and passes its own rule-only review before that release, and the release does not move section 8 without them (rule-only review RR83-13, finding S83R13-02).
```

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit p0-not-in-revision, old:

```text
a refusal of `integrate.py` (decision Z1); a line of `CodeReview.md` on the walk (decision Z1).
```

new:

```text
a refusal of `integrate.py` (decision Z1); a line of `CodeReview.md` on the walk and an edit of the line of `AGENTS.md`, section P0 on permissions, on review evidence (decision Z1).
```

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit p0-release-sop, old:

```text
drafts the reopening of ticket 85 for the answers and the walk (decisions U1 and Z1),
```

new:

```text
drafts the reopening of ticket 85 for the answers and the walk (decisions U1 and Z1) and the edits of `CodeReview.md` and `AGENTS.md` that decision Z1 names,
```

#### S83R13-03

Exact fix: the reference (section 8.6, "Who runs it", in `RR83-13_new/`) and these edits.

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit gate-problem, old:

```text
and checked by a program before the integration.
```

new:

```text
and checked by a program that the review seat runs before its verdict and the control plane runs before the integration; the integration script does not run it, so the check before the integration is a rule of the control plane (decision Z1).
```

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit gate-owner-sees, old:

```text
The review seat runs it before its verdict and the control plane before the integration (section 8.6).
```

new:

```text
The review seat runs it before its verdict and the control plane before the integration (section 8.6); `integrate.py` does not run it, so nothing refuses an integration that skips it (decision Z1).
```

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit gate-z6, old:

```text
The review seat runs it before its verdict; the control plane runs it before the integration, and a candidate is not integrated while that run prints `WALK FAIL`.
```

new:

```text
The review seat runs it before its verdict; the control plane runs it before the integration, and a candidate is not integrated while that run prints `WALK FAIL`: a rule of the control plane, which no program holds, because `integrate.py` does not run `walk` (decision Z1).
```

#### S83R13-04

Exact fix: in the manifest (in `RR83-13_new/`), `not_built` gains, last, the entry "你那一步的紀錄由控制面依你的原話寫下；沒有程式比對那句話真的在它寫的需求檔那一列裡，由程式碼審查對照那一列來看。"; the sentences of `test_an_owner_step_recorded_from_the_owner_words_passes` and `test_the_owner_step_is_recorded_from_the_owner_words_and_the_walk_waits_for_it` change as listed under S83R13-07; the reference 8.7 names the row. And these edits.

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit owner-words-z5, old:

```text
The entry then holds the quotation, `seen`, the seconds and the picture or `null`.
```

new:

```text
The entry then holds the quotation, `seen`, the seconds and the picture or `null`; no program compares the quotation with the row it names, and the code review reads the entry against that row (section 8.7).
```

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit owner-words-count, old:

```text
`not_built` gains six entries:
```

new:

```text
`not_built` gains seven entries:
```

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit owner-words-z11, old:

```text
`integrate.py` does not refuse a candidate whose walk does not pass. `owner_words` keeps
```

new:

```text
`integrate.py` does not refuse a candidate whose walk does not pass; and, added by the rule-only review RR83-13 (finding S83R13-04), no program checks that an owner's entry quotes words the owner said, or that its row is a row of the requirement file it names. `owner_words` keeps
```

#### S83R13-05

Exact fix: the reference (section 8.6 step 3, in `RR83-13_new/`): a command step runs with the runner's environment less the variables that point git at another repository (section 7.3); the processes it started are not ended, and a clone one of them holds is a tool fault; `lines` is compared with the lines of the output as section 5.4 reads them, before the escapes of the capture. The test file `tests/test_spec_bundle_walk_gate.py` gains the case `test_a_variable_that_points_git_at_another_repository_does_not_reach_a_step`; the manifest its sentence and the mutation M53. And these edits.

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit step-lines, old:

```text
`lines` (1 to 20 lines of V18, compared whole and in order)
```

new:

```text
`lines` (1 to 20 lines of V18, compared whole and in order with the lines of the output as section 5.4 reads them, not with the escaped lines of the capture; a line that holds a time, a path or a number that changes from run to run cannot be named)
```

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit step-environment, old:

```text
so it rests on no seat's word, and it has no walker:
```

new:

```text
so it rests on no seat's word, and it has no walker; it runs with the environment of whoever runs `walk`, less the variables that point git at another repository (rule-only review RR83-13, finding S83R13-05), so it reaches what that seat reaches, the network and the user's files among them, and a step whose output depends on them can differ between the review seat's run and the control plane's:
```

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit step-children, old:

```text
a command step that does not end is ended at its limit;
```

new:

```text
a command step that does not end is ended at its limit, and the processes it started itself are not ended, so a clone that one of them holds cannot be removed and is a tool fault, as in `red`;
```

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit step-tdd, old:

```text
3. 外部失敗／fail-closed：`test_the_walk_stops_when_the_lint_does_not_pass`, 
```

new:

```text
3. 外部失敗／fail-closed：`test_the_walk_stops_when_the_lint_does_not_pass`, `test_a_variable_that_points_git_at_another_repository_does_not_reach_a_step`, 
```

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit step-defect-class, old:

```text
| 3 | 權限繞過 | 是 | revision13: a record of another candidate or another manifest,
```

new:

```text
| 3 | 權限繞過 | 是 | revision13: a `GIT_DIR` of another repository in the environment of `walk`, which no command step gets; a record entry given twice or out of the order of the steps (`[duplicate-step]`, `[out-of-order]`); a record of another candidate or another manifest,
```

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit counts-z10, old:

```text
printed `164 failed` and `RED VALID`, exit 0. With the prototype, the 89 cases of the files of the key, the walk and the record passed, and so did the four kept cases.
```

new:

```text
printed `164 failed` and `RED VALID`, exit 0. With the prototype, the 89 cases of the files of the key, the walk and the record passed, and so did the four kept cases. The rule-only review RR83-13 added three cases and the mutation M53 (findings S83R13-05 and S83R13-06); its run of the base runner's `red` on the fixed bundle printed `167 failed` and `RED VALID`, and its own prototype gave `96 passed`.
```

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit counts-mutations-z10, old:

```text
The mutations M30 to M52 each name the case
```

new:

```text
The mutations M30 to M53 each name the case
```

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit counts-z11, old:

```text
One sentence per new case, ninety-three, in `zh-Hant`.
```

new:

```text
One sentence per new case, ninety-six, in `zh-Hant`.
```

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit counts-z12, old:

```text
against 164 written cases.
```

new:

```text
against 167 written cases.
```

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit counts-red, old:

```text
**RED**: `RED VALID`, 164 cases, every one failed. RED0 at the dispatch base is the evidence; before it, the drafting seat's run of the base runner's `red` on a filled copy of the bundle gave `164 failed` and `RED VALID` (decision Z10).
```

new:

```text
**RED**: `RED VALID`, 167 cases, every one failed. RED0 at the dispatch base is the evidence; before it, the rule-only review's run of the base runner's `red` on a filled copy of the fixed bundle gave `167 failed` and `RED VALID` (decision Z10).
```

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit counts-mutations, old:

```text
the manifest's `mutations` M01 to M52,
```

new:

```text
the manifest's `mutations` M01 to M53,
```

#### S83R13-06

Exact fix: the reference (in `RR83-13_new/`): section 8.4 gains a paragraph that gives every `<reason>` of `WALK_RECORD_INVALID` in the order of the checks, an entry given twice and one out of the order of the steps among them, and says that an entry of the form of rule V17 that names no screen step is `WALK_STEP_UNKNOWN`, not a defect of the form; section 8.5 says that a picture's kind is the end of its file name after the last dot, in lower case, and that the folders of `--record` and `--evidence` are made when absent. The test `test_a_record_that_breaks_its_form_is_refused` gains the forms `[duplicate-step]` and `[out-of-order]`, the manifest their sentences. And this edit.

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit record-forms, old:

```text
`test_a_record_that_breaks_its_form_is_refused` (eight forms)
```

new:

```text
`test_a_record_that_breaks_its_form_is_refused` (ten forms)
```

#### S83R13-07

Exact fix: in the manifest (in `RR83-13_new/`), the `text` of these nine cases is:

- `tests/test_spec_bundle_walk_key.py::test_a_bundle_without_the_key_gets_the_lines_of_the_published_lint`: "一份沒有寫驗收路徑、放在版本庫之外的規格包，新的檢查印出的和已發佈的檢查完全一樣。" The case compares one passing bundle outside any work tree; with section 7 the new lint does add lines for a bundle without the key in a work tree (section 7.5).
- `tests/test_spec_bundle_walk_gate.py::test_a_command_step_is_walked_on_the_candidate_and_not_on_the_work_tree`: "命令列步驟是在要整合的那個提交上執行，工作目錄裡沒提交的改動不會影響結果。" The case shows a work tree change that does not make a right candidate fail, not one that cannot make a wrong one pass.
- `tests/test_spec_bundle_walk_gate.py::test_a_step_at_its_limit_passes`: "畫面步驟記下的秒數剛好等於時限時，走查會通過。" A command step at its limit is ended.
- `tests/test_spec_bundle_walk_gate.py::test_an_owner_step_recorded_from_the_owner_words_passes`: "你那一步的紀錄寫著看到了、秒數在時限內時，走查會通過。"
- `tests/test_spec_bundle_walk_gate.py::test_the_walk_leaves_no_clone_in_the_scratch_folder`: "走查正常做完後，暫存資料夾裡不會留下複製的專案。"
- `tests/test_spec_bundle_walk_record.py::test_a_recorded_step_is_never_rewritten`: "同一份紀錄裡已經記下的一步，記錄指令不會再改寫它。" A second record file of the same candidate is written (p11).
- `tests/test_spec_bundle_walk_record.py::test_the_walk_given_must_be_of_the_walker_that_the_step_names[review]`: "該由你走的步驟，用審查席位走過的形式記錄時會被拒絕。" Anyone may give the owner's options.
- `tests/test_spec_bundle_walk_record.py::test_the_owner_step_is_recorded_from_the_owner_words_and_the_walk_waits_for_it`: "你那一步的紀錄寫進來之前，走查會一直拒絕；控制面寫進你的那一句話和秒數之後才通過。"
- `tests/test_spec_bundle_walk_kept.py::test_the_runner_cases_of_ticket_83_pass_against_the_new_runner`: "新的執行器通過票 83 原有的十個執行器測試檔。"

#### S83R13-08

Exact fix: the reference 8.7 (in `RR83-13_new/`) says that nothing stops a second record of the same candidate in another file and that the control plane gives `walk` the one committed beside the bundle. And this edit.

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit record-second-file, old:

```text
so a correction is walked again into a new file and no record is rewritten;
```

new:

```text
so a correction is walked again into a new file and `walk-record` rewrites no record; nothing stops a second record of the same candidate in another file, and before the integration the control plane gives `walk` the one committed beside the bundle (section 8.7);
```

#### S83R13-09

Exact fix: the reference 8.6 (in `RR83-13_new/`): a command step passes only when it ended before its limit, and its `<s>` is its measure rounded to one decimal while the comparison uses the measure itself. And this edit.

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit seconds-limit, old:

```text
a command still running at its limit is ended;
```

new:

```text
a command still running at its limit is ended, so a command step passes only when it ends before its limit, while a screen step whose entry gives exactly the limit passes;
```

#### S83R13-10

Leaf `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, edit release-copies, old:

```text
ticket_ownership.py imports the runner's reading of the boundary from its own folder;
```

new:

```text
A later reopening of this ticket before that release, such as the key `defect_record` of ticket 87's item D (`87-defect-after-integration.md`, decision 4), changes the whole copies under `release-edits/83/` and not the published scripts, and the release moves the copies of the last integrated revision. ticket_ownership.py imports the runner's reading of the boundary from its own folder;
```

#### With all fixes applied in the working copy

- The published lint on the fixed bundle with `base` and `branch` filled: `LINT PASS`, exit 0; my prototype lint the same.
- The base runner's `red` on it: `167 failed`, `RED VALID`, exit 0 (`RR83-13_red-fixed.txt`).
- My prototype changed to the fixed rules: `96 passed` of the four walk files (`RR83-13_proto-fixed-96.txt`); M53 applied to it turns its case red (`RR83-13_mutations.txt`).
- `mypy --strict --python-version 3.11` on the prototype lint and runner and the nine test files of cell T1: `Success: no issues found in 11 source files` (`RR83-13_fixed-checks.txt`).
- The fixed manifest equals the filled one but for `base` and `branch`, which stay `<AT_DISPATCH>`; `ticket.revision` stays 13.

### Questions only the owner can answer

None.

### Residue

- The owner's step may have no picture, and a command step has a capture and no picture; part 1 of the sample asks a picture for each step. Question 1 A makes the owner's words the evidence of the owner's step, so this review reads it as given; the read-back of ticket 85's reopening should show it.
- On this host a program can exit above 255 (p08), so a step written for another platform may never match its `exit`; the reference says nothing of the platform.
- A command step's seconds include the start of the program; a first run on a cold cache is slower. The steps measured here were 0.0 to 0.2 s against limits of 60 s; Z6's "a limit with room to spare" is the only guard.
- The regression case takes 213 s, about half of the new files' time; the leaf states no time for cell P1.
- `walk` takes `--record` and `--evidence` as given: the record's place beside the bundle is a convention that no program checks, and the evidence folder is the walker's.
- The prototypes of this review are not kept; the working copy was reset.

### Files of the fixes

Under `RR83-13_new/`, each the whole fixed file at its repository-relative path:

| File | sha256 |
| --- | --- |
| `doc/handoffs/2026/workflow-governance/bundle/83-5/manifest.json` | `4a854feb044da9eb1313144cc5e80ee98c60e65bba558f8a245eac348b103d4e` |
| `doc/handoffs/2026/workflow-governance/bundle/83-5/tests/test_spec_bundle_walk_gate.py` | `c58e64a8a4980e865fb184a2a6578cdd99d89958d6149494cee1c12e400cb572` |
| `doc/handoffs/2026/workflow-governance/bundle/83-5/data/spec-bundle.md` | `83f54de9353c3d369d9ec9c3c59d96fb34ddc3cd1a330f82c1b877e5a931eb3a` |

The manifest's digests of `tests` and `data` name these files; its `ticket.revision` is 13 and its `base` and `branch` are `<AT_DISPATCH>`.

## The walked path's draft with the delta review's fixes (control plane, 2026-12-24)

The delta review found `SPLIT_REQUIRED` (S83R13-01): one revision may hold one observable closure, and the list of cases and the walked acceptance path are two. The control plane takes the fallback of decision Z1. So that the reviewed work is not lost, the control plane first applied the review's fixes to the draft, word for word, in the commit that holds this section: the three whole files of the reviewer (the manifest, the reference and one test file, each hashed and its digest found in the section) and the section's twenty-four leaf edits, each old text occurring exactly once. The leaf's revision cells and the manifest's `ticket.revision` were left at 13. That commit is the source of the walked path for bundle `83-6`; the section above lists exactly what of it belongs to the walked path alone, and that three walk cases pass at that bundle's base and go to its `pass_at_base`. The next commit returns the ticket to revision12.

### Token use of revision13

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting (`D83-13`) | 86 | 23713337 | 183643 | over on both (110000 output, 23000000 processed) |
| Delta rule-only review (`RR83-13`) | 100 | 27287418 | 144596 | over on both |

## Returned to revision12 (control plane, 2026-12-24)

By finding S83R13-01 the leaf and every file of bundle `83-5` have their bytes of commit `45b4c973` (revision12) again, the index row says revision12, and the ownership map was rebuilt, so it no longer holds the feature of the walked path. Revision12 is the closure revision that is dispatched: the project's list of cases to test, 71 cases, manifest sha256 `1ffec5d4ef7ab7a0e70413b9a8afb7a5a8b62bfa669b39dffc947f8418619c0a`.

The walked acceptance path waits: it becomes the next revision of this ticket in a bundle `83-6`, reopened from revision12's integration. Its source is the commit `6f1bf2a13ece07cf0febbc6e678bfab80544dfba` (the draft of `D83-13` with the fixes of `RR83-13` applied), read with `git show 6f1bf2a1:<path>`; the section of `RR83-13` above lists what of it belongs to the walked path alone. Its content was reviewed once; when it is cut into bundle `83-6` only the cut is new (the boundary's `modify` entries, the three cases that pass at that base, the counts), and that cut gets its own rule-only review.

Two findings of that review reach beyond the walked path and are kept for the tickets they touch: the P0 line of `AGENTS.md` says a screenshot or an uncommitted file is not review evidence, and a walk's picture is both (S83R13-02): the release that carries the walked path carries a reviewed edit of that line; and no program runs the walk before the integration, so "not integrated while the walk fails" is a rule of the control plane until the integration script refuses (S83R13-03).
