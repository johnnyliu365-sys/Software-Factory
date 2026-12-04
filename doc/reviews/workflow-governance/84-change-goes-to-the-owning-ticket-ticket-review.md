# Ticket 84 — rule-only review before dispatch

Ticket: `modules/tickets/workflow-governance/84-change-goes-to-the-owning-ticket.md`, with its bundle `doc/handoffs/2026/workflow-governance/bundle/84-1/`. Process tier: strict. A rule-only review is outside the `CodeReview.md` §5 count. Under the strict tier, the next revision applies the reviewer's exact fixes, and there is no third round (L-19).

Revision01 was drafted for the control plane by a seat (run `D84-1`) from the owner decisions of 2026-12-03 ("1B", "2B", "3A"; ticket 84's scope, "A") and committed at `7e7bbf8c`. It bound the gate to a CI step only, and the drafting seat raised that a direct push to the shared branch is then judged after the branch has moved. The control plane put that to the owner before any review, and the owner chose a pre-push hook of the repository with the CI step as the second layer (2026-12-04, "A"; `REQ-20261120-044` order item 0l). A second drafting run (`D84-2`) revised the leaf and the bundle for it, and the control plane committed revision02 at `9670241a`. One point of that revision is the control plane's own and not the owner's: a new branch whose commit has no parent and whose tree has no ticket tree is not judged by the hook, so that a release's publication branch can be pushed. By owner decision "2B" the drafting seat also wrote the acceptance tests of the bundle, and this review judges them.

The reviewer's summary and findings table follow unchanged. Its fix texts (one subsection per finding, with the old and new text or a diff) are 347 lines; they stay in `.worktrees/84-rr-out/SECTION.md` with the reviewer's scripts and captures, and are not tracked, because the next revision holds every one of them.

The request to the reviewer was ordered by REQ-044 T19 levers (7) and (8), applied by hand: nine mechanical checks first, then the reading, each file once. The control plane estimated the required reading at about 47,000 tokens over about 54,000 of fixed context, under the mark of lever (8), so one seat did the review.

## Revision02 (commit `9670241a`), independent `ticket-review` seat

Run id `RR84-1`, model `claude-opus-5-5`, effort high. Rule-only review before dispatch of ticket 84 revision02 and bundle `84-1`. HEAD `497a8c35` differs from `9670241a` only in the control-plane work log; the requirement file is the same at both.

**verdict: CHANGES_REQUESTED**

### What I found correct

- **Boundary.** The leaf's `johnny-boundary` block reads `DECLARED` with `document_mutation_gate.read_boundary`. `evaluate_change` admits every line of the leaf's D1 list, with and without `tests/test_ticket_ownership_unit.py` (the hook as mode `100755`). Probes outside D1 (the leaf itself, the manifest, another test file, `.githooks/pre-commit`, another script under `unreleased/`) are refused. Every `create` path is absent and every `modify` path present at `9670241a`. No path is in `payload.trees` or `payload.files`. The longest path is 82 characters, under the cap of 120. (Script `RR84-1_a1to4.py`, capture `RR84-1_a1to4.txt`.)
- **Template.** The 19 rows of the field table are the template's, in order, none added. The template's sections are present in order; the shortened headings `### 前端組合與依賴注入` and `### 適用的缺陷類別` follow 42 and 37 existing leaves. (`RR84-1_template.txt`.)
- **Quotations.** All nine `owner_words` entries: the row is found once in the requirement and the quotation occurs in it in quotation marks. The leaf's quotations are the same strings.
- **Edits.** Each of the seven old texts occurs exactly once at `9670241a` (five against their targets, the two release olds against `specification-ticketing.md` and `CodeReview.md`); no CR in any old or new file. In a disposable clone with a filled manifest and the dispatch digest written into the state row, `spec_bundle_lint.py` gives `LINT PASS`. The runner's `check` and `install` exit 0. After `install` and `git update-index --chmod=+x .githooks/pre-push`, `check-attr` gives `text: set`, `eol: lf`, and these pass, one at a time: `test_state_file_templates.py` (72), `test_ci_registered_failures.py` (39), `test_plugin_payload_boundary.py` (56), `test_governance_consistency.py` (79), `test_tracked_path_length.py` (19), `test_ticket_status_pipeline.py` (24), and also `test_acceptance_lifecycle.py` (69, it reads the `ci.yml` step after which the new step is inserted), `test_governance_rule_texts.py` (16), `test_plugin_publication.py` (76). Cell V1 prints `verified e08e82d3373547a5448040638fb22b1810dc9cf3`.
- **Tests at the base.** 132 collected, 132 failed: 125 `the script does not exist`, 5 `the hook does not exist`, 1 `the hook is not in the index`, 1 `eol: unspecified`, as the leaf says. `mypy --strict --python-version 3.11` is clean on the four files. No `Any`, no `type: ignore`. The only import outside the helper is `read_boundary` of the boundary gate; the script is only run as a command. Git identity, `core.autocrlf`, signing and `GIT_*` variables are set by the helper; an empty e-mail commits on git 2.54. No absolute host path, locale or timing.
- **Lookup block.** My own script, from reference section 3 and the gate's `pattern_components`, finds at `9670241a` exactly the 11 leaves the block lists, in the same order (`RR84-1_cands.txt`). 278 leaves: 113 with a readable boundary, 162 without, 3 unparsable; one ownership block (this leaf).
- **Hook on this host** (git 2.54.0.windows.1, path with a space, stand-in script): a red refuses and the bare remote has no ref; a green pushes; `python3` and `python` (WindowsApps stubs) fail the probe and `py -3` is taken; with no Python on `PATH` the hook prints its line and the push is refused; `git push --dry-run` runs the hook (H1 rests on that). The script gets `-I` and UTF-8 mode, and the root with the space arrives whole.
- **Reopened state row.** The row of reference section 5 put into a copy of leaf 83 passes `test_ticket_status_pipeline.py`. `dispatch_lint.py` and `spec_bundle_lint.py --ticket` refuse only for the missing digest token, which section 5 item 3 intends. With a token, both forms tried (token before or after the reopening note) pass both linters.
- **CI base.** The checkout has `fetch-depth: 0`, so `github.event.before` of an ordinary push and the pull request's base are in the clone. A root commit fails the step through `bash -e` on `git rev-parse HEAD^1`, as the leaf says.
- **Reopening.** Section 5 and the two release edits agree with `CodeReview.md` §5 ("新 closure revision 的第一次 review 是它的 initial review；計數重新開始") and with the records paragraph of `specification-ticketing.md:56`, which counts the state-row transitions a governance rule assigns to the control plane. The reason is a field of the row. Nothing published changes (V1).
- **Profile and decomposition.** `implementation-standard` with `ticket-review` follows selection rule 2; no elevation is asked, so rules 3 and 4 do not apply. One closure (refused at push on the machine, in CI and at integration) is not split into layers.
- **Ownership by hand.** `TEMPLATE.md` (75), `ci.yml` (created by 59, whose block is unparsable), `ci/README.md` (59, then 78c), `.gitattributes` (57 and 83) and the new folder `.githooks` (no owner) are as the leaf says. Ticket 77 reads a step of `ci.yml` and forbids it; it is a dependent, not an owner, and its test passes after the edit.
- **Scope.** "Not in this ticket" matches order items 0c, 0h, 0i, 0k and 0l. The settled-decision list of T22 (1) stays with T16 (3) by order item 0c, which 0h changes in one other point only.

### Findings

| id | severity | kind (T21) | location | finding |
| --- | --- | --- | --- | --- |
| S84R-01 | high | (b) | tests gate, push; leaf lines 159, 211, M1 | In every gate and pre-push test the base is the candidate's parent, so an implementation that diffs only the last commit passes all 132 cases. T22 (2) at integration rests on judging the whole range. |
| S84R-02 | medium | (b) | reference 6.5 item 4; leaf decision 7 "The base" | A new branch is judged from the first parent of its tip only. A leaf added by an earlier commit of a new branch is not judged at that push, and a test pins this, but neither text states the limit or where the leaf is judged later. |
| S84R-03 | medium | (a) | reference lines 87, 102; gate tests; leaf lines 192, 238 | `LEAF_DELETED` is a rule T22 does not state. Its reason, "A ticket ends as `SUPERSEDED`, never by deletion", is contradicted by ticket 78, which deleted two leaves under `delete =` entries (`78-retire-level2-live-install.md:77-78`, commit `fc97441b`). |
| S84R-04 | medium | (b) | reference section 7; leaf decision 7 | In a linked worktree git runs the hook file of that worktree's checkout. A worktree whose branch has no `.githooks/pre-push` pushes with no check and no message (seen here). This repository's seats work in such worktrees. Neither text says so. |
| S84R-05 | medium | (b) | leaf "What the owner will see" | Candidates by feature name cannot occur yet (no other leaf has an ownership block), 165 of 278 leaves are never candidates by path, and ticket 18 is a candidate of nearly every new ticket. The owner reads none of this where the outcome is described. |
| S84R-06 | medium | (b) | leaf section 1 | T22 (1) says the map "is pinned like an index (T3)". Neither the leaf nor the reference says how that is met. |
| S84R-07 | low | (b) | reference section 4; leaf "At integration" | It is not stated that a merge whose sides changed leaves rebuilds the map. The leaf's integration condition ("a ticket leaf whose blocks differ from the candidate's base") has two readings. |
| S84R-08 | low | (b) | reference section 7; `data/ci-readme.new` | After a push that rewrote a branch, `github.event.before` names a commit no branch holds, which the checkout does not fetch. The gate then faults and the job fails. Not stated. |
| S84R-09 | low | (b) | reference 5 item 3 | Where the new token goes on a reopened row is not stated. |
| S84R-10 | low | (b) | gate tests; M1 | No test tells "candidates computed from the leaves" from "candidates read from the base's map file". The two differ when the base's map is stale. |
| S84R-11 | low | (b) | reference 6.2 | "the red lines of section 6.3 for this leaf" leaves open whether `lookup` checks the map. `test_the_lookup_does_not_list_the_leaf_itself` requires that it does not (the map is stale there). |
| S84R-12 | low | (b) | leaf C2 | C2 does not say `--no-verify`. Where the hook is active in the pushing clone, it refuses the push and CI never sees it. |
| S84R-13 | low | (b) | reference 6.3 item 1, third bullet | The "not judged" rule has two readings: each block unchanged, or the two blocks equal to each other. |
| S84R-14 | low | (b) | reference section 7 | Order item 0l: T22 (6)(c) says "at commit" and the binding is at push. The leaf says so (decision 7). The reference, which the implementer and later readers have alone, does not. |

## Questions only the owner can answer

1. **A deleted ticket file.** The draft refuses any change that deletes a ticket file. Your rule T22 does not ask for that, and ticket 78 deleted two ticket files with your approval. A (recommended): this check ignores deletions, and the existing path check still decides whether a deletion is allowed (S84R-03 as written). B: keep refusing deletions; a ticket to retire is marked `SUPERSEDED` and its file stays (S84R-03's alternative).
2. **The map's "pin".** T22 (1) says the map is pinned like an index. The draft rebuilds the map at every push and refuses it when it differs, with no separate fingerprint. A (recommended): that is enough (S84R-06 records this reading). B: also give the map a fingerprint in the index pins, as the other indexes have; that is a small extra step at every ticket change.
3. **A new branch with several commits.** The local check judges only the last commit of a brand-new branch. A ticket file added earlier on that branch is caught when the branch joins the shared branch, not when it is first pushed. A (recommended): accept and state it (S84R-02). B: a later ticket judges a new branch from everything the remote does not have yet. That is more code, and it would change this ticket's tests.

## The owner's answers, and revision03

The control plane put the three questions to the owner in Chinese, each with its options, a recommendation and the effects. The wording is in `REQ-20261120-044`, the row of 2026-12-04 on this review. The owner answered "1A 2A 3A" (2026-12-04; order item 0m): the gate does not judge a deleted leaf; the map is pinned by recomputation and gets no stored digest; the limit of a new branch is accepted and stated.

Revision03 applies the reviewer's texts word for word.

- **The leaf, the reference and `data/ci-readme.new`.** A script read each old and new text block from the reviewer's section and replaced it; each old text occurred exactly once. The four texts the reviewer gave as insertions were placed where it said: three M1 lines and one bullet of "What the owner will see". For S84R-03 the main fix is applied, by answer "1A", and its alternative is not.
- **The tests.** The reviewer's own script (`RR84-1_mktests.py`) was run on the bundle's `test_ticket_ownership_gate.py` and `test_ticket_ownership_push.py`: three tests added (S84R-01 two, S84R-10 one) and two changed (S84R-03). 135 cases (132 before).
- **Changes of the control plane's own:** the Agent Context binding row says revision03, the manifest's `ticket.revision` is 3, and the leaf's 對應規格 ID row names order item 0m.
- **Checked by the control plane after the change**, in disposable clones of `2269b52f`: the three test files collect 135 and fail 135 (128 `the script does not exist`, 5 `the hook does not exist`, 1 `the hook is not in the index`, 1 `eol: unspecified`); `mypy --strict --python-version 3.11` is clean on the four files; with a filled manifest and the digest on the state row, `spec_bundle_lint.py` gives `LINT PASS`; the runner's `check` and `install` exit 0; after `git update-index --add --chmod=+x .githooks/pre-push` the hook is `100755` with `text: set` and `eol: lf`; and these pass, one at a time: `test_ci_registered_failures.py` (39), `test_acceptance_lifecycle.py` (69), `test_governance_consistency.py` (79), `test_state_file_templates.py` (72), `test_plugin_payload_boundary.py` (56), `test_tracked_path_length.py` (19), `test_ticket_status_pipeline.py` (24).
- **No further review round** under the strict tier (L-19). The read-back to the owner is next, then the freeze of the bundle and the dispatch.

## Read-back and dispatch

The control plane read the ticket back to the owner in three columns (the owner's words, what the implementer is given, the differences), with a list of what the owner did not say and the control plane or a seat added: the skip of a parentless new branch without a ticket tree, the refusal when no Python 3.11 or later is found, what the lookup can find today (113 of 278 leaves with paths, no feature-name candidate yet, ticket 18 a candidate of nearly every new ticket), the three cases the machine does not hold (`--no-verify`, a clone without the setting, a worktree whose branch lacks the hook), the fault after a rewritten branch, the hand steps C2 and H1, and the seats. The owner answered "派" (2026-12-04).

Bundle `84-1` was then frozen: the manifest's `base` is `9a6f48eaf537e1be5b910518552305d646f31374`, its `branch` is `cp/wave3-84-ownership`, and it holds the sha256 of every other file of the bundle. The manifest's sha256, `62fdfc3be3509ebcd7658000a0eca8d84b8ec1d455858cb9e2463b28d4f180aa`, stands on the ticket's state row. The dispatch file is `doc/handoffs/2026/workflow-governance/dispatch/JAS-84-1.yaml` (linted without `--ticket`, because the state row holds the manifest's digest): the fields of the seat-instruction template with this host's values, for an `implementation-standard` seat (model `claude-sonnet-5-5`, effort `high`) in `.worktrees/84-ownership`. The seat stops after C1. C2 waits for the owner's confirmation, and the receipt, P9 and E1 follow it. The carried row for the next release was appended to `REQ-20261120-044` in the same commit, as the leaf says.

## Residue (the reviewer's list; not findings)

- The brief named line 145 of the requirement for the owner's finding of 2026-11-27. At `9670241a` that line is the row of 2026-11-26; the finding is line 146, which I read.
- I did not run the hook end-to-end tests on Linux. They depend on git putting its exec path on `PATH` for the hook, so that `git` is found after `stubs_first` drops `/usr/bin`. C1 is the evidence.
- The gate and the hook judge a push with the copy of the script in the commit being pushed, so a change to the script judges itself. The boundary block forbids it to other tickets. This is not a finding against this ticket.
- The leaf's other evidence at `bfea2256` and `099896a3` (prototype counts, 520 and 582 cases) is the drafting seat's own statement. I reproduced the RED counts, the candidate list, the regression files, V1, `--dry-run` and the no-Python refusal at `9670241a`.
- Scripts and captures: `C:/Users/User/Desktop/Johnny_AI_Skill/.worktrees/84-rr-out/RR84-1_*`. The scratch clones are removed.

## Token use before dispatch, so far

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting, revision01 (`D84-1`) | 95 | 22952215 | 179065 | no expectation is recorded for a drafting seat |
| Drafting, revision02 (`D84-2`), with one follow-up | 84 | 15779466 | 121374 | the same |
| Rule-only review (`RR84-1`) | 77 | 12657075 | 101136 | `ticket-review`: under 23000000 processed and 110000 output |

For T18: ticket 83's rule-only review, one seat with the reading first, processed 26251712 tokens in 31 minutes; this one processed 12657075 in about 20 minutes. The second drafting run was needed because the control plane asked the owner where the check binds after revision01 was drafted and not before; the question could have been asked first.
