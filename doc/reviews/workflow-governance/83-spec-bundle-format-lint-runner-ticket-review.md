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
