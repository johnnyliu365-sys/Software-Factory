# Ticket 78: initial review of closure revision02

The section below is the independent review seat's `SECTION.md`, copied unchanged except for one added row in its token table (the review seat's own usage, which the seat could not know). Its captures stay in `.worktrees/78-level2-review-out/` and are not tracked.

## Initial review of closure revision02 (code review round 1), independent `ticket-review` seat R78-1

- **Ticket:** `modules/tickets/workflow-governance/78-retire-level2-live-install.md`, revision02 (blob `411d99cc` at `378394de`; at `342f1958` only the state row differs, and it carries the dispatch digest). Process tier: strict.
- **Dispatch:** `doc/handoffs/2026/workflow-governance/dispatch/JAS-78-1.yaml`, sha256 `0be40685d5c2dc808b1279380597921447cac4ccff1b179d6d14b1a89a723e88` (re-hashed by me).
- **Candidate:** `fc97441bb9bc8040bf796926b3484b2909be5b3e` on `origin/cp/wave3-78-level2`. It is one commit on base `378394de`.
- **Label:** initial review of closure revision02. This is CodeReview §5 round 1.
- **Reviewer:** `ticket-review` seat, run id `R78-1`, model `claude-opus-5-5`. My worktree is `.worktrees/78-level2-review`, detached at the candidate. `git status --porcelain` was empty before and after.
- **Receipt reviewed:** `.worktrees/78-level2-out/RETURN.md` and `RETURN.as-returned.md`. They differ only by the appended `USAGE` cell.
- **Rules read:** `CodeReview.md`, `references/review-checks.md`, the ticket leaf, `78-retire-level2-live-install-ticket-review.md`, the dispatch, the form of `76-seat-model-and-effort-bound-code-review.md`, and `doc/runbooks/dispatch-model-profile.md` lines 80 to 105.
- **Captures** are in `.worktrees/78-level2-review-out/`. Each file is named `R78-1_*`, and the script that produced each one sits beside it:

  | capture | script / command | what |
  | --- | --- | --- |
  | `R78-1_D1.txt`, `D1r.txt` | `R78-1_d1.py` | D1 against the boundary block; registered-failures JSON |
  | `R78-1_TEXTS.txt` | `R78-1_texts.py` | exact texts of items 2 to 12; unchanged regions (AST source segments); unused imports |
  | `R78-1_modify.diff` | `git diff --diff-filter=M` | the eleven modify diffs, read in full |
  | `R78-1_R1.txt`, `R78-1_R1b.txt`, `R78-1_G1.txt` | `git grep` (word and literal) | R1, a literal-path sweep, G1 |
  | `R78-1_CLOSURE.txt` | `R78-1_closure.py` | AST import closure, plus the imports of every kept `.py` |
  | `R78-1_CM.txt` | `R78-1_cm.py` | thirteen counter-mutations CM01 to CM13 (unfiltered) |
  | `R78-1_COLLECT.txt` | `R78-1_collect.py` | collected test ids at base and at the candidate |
  | `R78-1_P1.txt`, `R78-1_T1.txt` | dispatch P1 and T1 | under the host lock |
  | `R78-1_V1.txt` | dispatch V1 | `--verify-only` at the candidate |
  | `R78-1_C1.json`, `R78-1_ci_*.log` | `gh run view` | CI read-back and both job logs |
  | `R78-1_E1.txt` | dispatch E1 | on both receipt copies |
  | `R78-1_USAGE.txt` | `usage_report.py` | the seat's USAGE cell |
  | `R78-1_MERGE.txt` | `git merge-tree --write-tree` | mergeability into `origin/cp/wave3` |

### Findings

No finding blocks approval. Both rows are `OUT_OF_SCOPE_HARDENING`. Each names its smallest fix, as §4 asks.

| id | §4 class | severity | location | finding | evidence | smallest fix |
| --- | --- | --- | --- | --- | --- | --- |
| S78-01 | OUT_OF_SCOPE_HARDENING | Low | `library/local_orchestration/refusal_guidance.py`: module docstring lines 82 to 90, `ClassificationAudit` docstring lines 863 to 865, the blank line above `def _is_str_enum_base` (line 797) | **The exact texts are in place, but the hard-wrapped prose around them was not rewrapped.**<br>Item 4 quotes three docstring passages that span line breaks in the base. The seat put each new text on its own line, so each can be found as written; the STATEMENT says so. That choice leaves:<br>- ragged lines: `and reports any` and `The audit accounts for` stand alone, and one line is 152 characters;<br>- five joints where a space became a newline;<br>- one blank line instead of two before a top-level `def` (PEP 8 E302), because the two blank lines after `_CMD_CODE` went with the removed block.<br>No behavior or test depends on this. The ticket gives no line layout for texts that span lines. | The whitespace-normalised docstring equals the base docstring with exactly the three edits of item 4 (`R78-1_TEXTS.txt`, "item4 module docstring equals base …"). The base has 3 newlines before `def _is_str_enum_base` and the candidate has 2. | None needed for this ticket. Rewrap these lines the next time a ticket edits `refusal_guidance.py`. |
| S78-02 | OUT_OF_SCOPE_HARDENING | Low | `tests/test_refusal_guidance.py`; defect table row 5 of the ticket | **No test pins the category of a kept `GUIDANCE` entry outside the codes the tests name** (counter-mutation rule 2: zero red is recorded).<br>In CM08 I flipped the document gate's `REQUEST_INVALID` from `AGENT_MAY_RESOLVE` to `OWNER_MUST_DECIDE`. The result was 33 passed, so it stayed green. The same holds for a step text.<br>For this candidate the property holds: all 27 kept entries are byte-identical to the base (AST source segments). So defect row 5 is met by review evidence, not by a test.<br>The gap predates ticket 78. Ticket 22 pins only the named codes (`test_the_codes_the_ticket_names_are_in_the_third_category`) and the lookup surface. | `R78-1_CM.txt` CM08: exit 0. `R78-1_TEXTS.txt`: "GUIDANCE: base 38 entries, install 11, candidate 27, every kept entry byte-identical". | Carry it to the next ticket that changes `refusal_guidance.py`. That ticket adds one test that lists `(surface, code, category)` for every entry. This is an ordinary test, not a new mechanism. A downgrade from `NEVER_AUTO_RESOLVE` would then turn red. |

### Notes that are not findings

- **The seat's disclosure (a), its F0 run held the host lock while its own M1 worker and P1 run were going.** This breaks the dispatch's `full_suite_rule`. It does not weaken a conclusion:
  - Interference between checkouts can only add failures to F0.
  - F0 holds exactly one failure: `test_atomic_conditional_replace_capability.py::test_acr2_linux_requires_an_actual_linux_kernel_and_backend`, the known host failure that `ci/README.md` describes.
  - F1, which was run clean, holds the same single failure.
  - My collect-only comparison accounts for every one of the 126 test ids missing at the candidate (3596 − 3470; see check 3).
  - CI is green on both operating systems.

  It is not a finding, because the rule is a dispatch environment rule and not a Closure item, and the evidence it protects is intact. The control plane may want to restate the rule in the next dispatch.
- **The seat's disclosure (b), a local `publication-0.5.0` branch in its disposable F0 clone.** It was created from that clone's `origin/publication-0.5.0`, which is `e08e82d3`. The clone has been removed (`.worktrees/78-level2-scratch` is empty). In the repository, `refs/heads/publication-0.5.0` is still `e08e82d3`. The prohibition covers the repository's publication refs, and none was touched. This weakens no conclusion and is not a finding.
- **Counter-mutations that stayed green, and why each is acceptable.**
  - **CM03 (overlap door).** Deleting the two count assertions is green. The set equality in the same test pins the enum list, and CM02 and CM04 turn that test red.
  - **CM09.** Dropping the `.codex-plugin` assertion alone is green, because no payload path has that prefix. The assertion fires when one does: CM10 is red, with `SUBFAILED(path='.codex-plugin/plugin.json')`.
  - **CM11.** It removes the guard together with the violation, so green is expected.
  - **CM12.** Putting `.codex-plugin/plugin.json`, `install.ps1` and `requirements-runtime.lock` back into the tree is green on the payload, governance and refusal tests. Nothing in the test suite pins their absence from the repository. On the integration path, a re-add is a `CREATION_NOT_AUTHORIZED` refusal of the document gate unless a ticket declares a `create` line. Their absence from the payload is pinned (CM10). For a deletion ticket, D1 is the evidence.
- **Tool digests.** Every cell lists `dispatch_lint.py`, which E1 does not name. This is the same three-line set as the receipts of tickets 76 and 77, and the gate accepts it. It is not a finding.
- **F0's `candidate:` line** names the candidate although F0 ran at the base. The dispatch's `cells_rule` and the gate require this, and the STATEMENT says where F0 ran.
- **`test_plugin_payload_boundary.py` keeps `import json` and `import ast`.** Both are still used, and item 8 allows no import removal.
- **CI's Linux pytest line** reads `290 failed, … 2 errors`. That count includes subtests. `check_registered_failures.py` compares junit test cases and printed nothing, and the step succeeded.
- **I used `--cache-dir C:/Temp/claude/R78-1-mypycache` for T1** so that no cache lands in a checkout. The checked files and flags are the dispatch's.

### Per-check table

| # | check | result | evidence |
| --- | --- | --- | --- |
| 1a | D1: forty `D`, only `modify` paths as `M`, no `A`, no forbid path | PASS | **`git diff --name-status --no-renames 378394de fc97441b`:** the 40 `D` lines equal the 40 `delete` lines, and the 11 `M` lines are exactly the 11 `modify` lines. There is no other status line, and no path matches any of the 17 forbid entries. With `-M`, the statuses are still only D and M. |
| 1b | Items 2 to 12, exact texts, positions, indentation | PASS (see S78-01) | **Exact texts.** `R78-1_TEXTS.txt` is all PASS. Each new text appears once, and each old text is gone.<br>**Whole-file reconstructions.** `ci/README.md`, the plugin-distribution README, `HARNESS-CHANGELOG.md` and `requirements-dev.txt` each equal the base file with exactly the item's edits. The change-log row sits directly below base line 21, the last row of the first table.<br>**Python files** are compared by AST source segment:<br>- `refusal_guidance.py`: only `COVERED_SURFACES`, `GUIDANCE`, `guidance_is_transport_safe`, `ClassificationAudit`, `audit_classification` and `__all__` changed; 9 names were removed and none added.<br>- `test_refusal_guidance.py`: the `named` tuple lost only the wrapper line, and the six document-gate lines stay. `_UNCOVERED_ROSTER` lost exactly four entries.<br>- `test_runtime_dependency_lock.py`: the `assert` is directly above `assertNotEqual`.<br>- `test_plugin_payload_boundary.py`: every kept top-level segment is unchanged, and the docstring equals the base minus the paragraph and one blank line.<br>**Imports.** No unused import is left in any of the six Python files. |
| 1c | `JohnnyRootLayout` and the module constants | PASS | The source segments of `JohnnyRootLayout`, `_StrictModel` and the constants `_ENVIRONMENT_KEY`, `_DEFAULT_DIRECTORY_NAME`, `_JOURNAL_FILE_NAME`, `_LEDGER_FILE_NAME` and `_OWNED_DIRECTORY_NAMES` are byte-identical. The rest of the docstring after line 1 is unchanged, and `__all__ == ["JohnnyRootLayout"]`. |
| 1d | `ci/registered-failures.json` | PASS | **Rows.** The file parses as JSON. The base holds 1 Windows and 185 Linux rows; the candidate holds 1 and 181.<br>**Changes.** Exactly the four named Linux rows are gone (the three `test_one_click_installer` rows and `InstallScriptTests::test_a_real_refusal_keeps_status_and_code_where_they_were`). No row is new, and the order of the rows is kept. The Windows rows are unchanged. |
| 1e | Author, trailer, model | PASS | **Commit.** The author is `Johnny Liu <johnny.liu365@gmail.com>`, as in the dispatch's `identity`. The parent is `378394de`. The subject is the dispatch's.<br>**Trailer.** The last line is `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>`. This matches the dispatch's `model: claude-sonnet-5-5` and the USAGE cell's model. |
| 2a | R1 (sixteen stems, word match, outside `doc/` and `modules/`) | PASS | There are only two hits: `README.md:133` (`live_uninstall_composition`) and `library/local_orchestration/johnny_root_layout.py:95` (`johnny_router_entry`). These are the two lines the ticket allows. |
| 2b | Literal-path sweep | PASS | **Search.** I searched for `.codex-plugin`, `install.ps1`, `johnny-install`, `johnny-router.ps1`, `requirements-runtime`, `plugin_distribution_vita`, the ticket 14 and 15 slugs, all fifteen deleted test-module names and the removed symbols.<br>**What the hits are:**<br>- strings in absence checks (`test_plugin_payload_boundary.py`);<br>- the installed copy's launcher path (`README.md`, `ci/acceptance/lifecycle.py`, `test_acceptance_lifecycle.py`, `test_governance_consistency.py`);<br>- the v0.4.9 release asset name and digest (`lifecycle.py:181/184`, read from `downloads/`);<br>- an exclusion tuple (`target_document_contracts.py`);<br>- the two new `ci/README.md` sentences.<br>None of them opens a deleted repository path. |
| 2c | AST import closure | PASS | **Closure.** Starting from `__init__.py`, the three gates, `refusal_guidance` and `plugin_publication`, the closure has 35 modules, and none of them is a deleted module.<br>**Every kept file.** I scanned the imports of all 239 kept `.py` files outside `doc/`, `modules/` and `.worktrees/`. None imports a deleted module, and every `library.` or `tests.` import resolves to a file. |
| 2d | G1 | PASS | `git grep` of item 5: no output, exit 1. |
| 3a | Seat's M1 | PASS | **Five mutations.** I read `M1.txt` unfiltered. Each mutation is red for the test the ticket names: M1-a 2 failed, M1-b 1, M1-c 1, M1-d 4 (including `DecisionLogicIsUnchangedTests.test_every_member_of_both_gates_is_classified`), and M1-e 1.<br>**Restores.** Porcelain is empty after each restore. The baseline is 33 passed. |
| 3b | My counter-mutations | PASS (S78-02 recorded) | **Setup.** I ran thirteen mutations in a `git clone --no-hardlinks` copy (`core.autocrlf=false`) of the candidate. Each ran with its full test file, without `-x`, and I read the output unfiltered. Porcelain was empty after each restore.<br>**Red:**<br>- CM01: an install `GUIDANCE` entry put back, red through the orphan "surface is not declared covered" check;<br>- CM02 (copy door): a roster entry left in, with the counts moved to agree with it, red through the set equality;<br>- CM04: a new `Failure` enum in a kept module, red;<br>- CM05 (first-match door): stop after the first unreadable surface, red on TDD 3;<br>- CM06: unreadable surfaces no longer make the audit incomplete, red;<br>- CM07: `LOOKUP_SURFACE` dropped, 2 red;<br>- CM10: `.codex-plugin` admitted to the payload, red;<br>- CM13: item 6's `assert` removed, so mypy strict gives `test_runtime_dependency_lock.py:131: error … not indexable`, exit 1 (the environment door: the checker, not pytest).<br>**Green:** CM03, CM08, CM09, CM11 and CM12. Each is explained above or in S78-02. |
| 3c | Lost tests are only the ticket's | PASS | **Collect-only** in the clone gives 3596 ids at the base and 3470 at the candidate.<br>**The 126 lost ids:**<br>- 107 are in the fifteen deleted test files;<br>- 19 are the removals items 3, 5, 6 and 8 name.<br>No other id is lost and none is gained. This matches F0 − F1 (3596 − 3470). |
| 4a | P1 (rerun, host lock) | PASS | I ran the dispatch's thirteen files in my worktree with `jas-venv` and `PYTHONUTF8=1`: `507 passed, 1732 subtests passed`, exit 0. This is the same count as the seat's P1. There was no failure, so there was nothing to compare with F0. |
| 4b | T1 (rerun, host lock) | PASS | `mypy --strict --python-version 3.11` on the six files: `Success: no issues found in 6 source files`, exit 0. |
| 4c | F0 against F1 (captures, not rerun) | PASS | **F0:** `1 failed, 3582 passed, 13 skipped, 8442 subtests`. **F1:** `1 failed, 3462 passed, 7 skipped, 8254 subtests`.<br>**Failure sets.** Both sets are `{test_atomic_conditional_replace_capability.py::test_acr2_linux_requires_an_actual_linux_kernel_and_backend}`, so there is no new red. |
| 5 | V1 | PASS | **Where it ran.** `refs/heads/publication-0.5.0` resolves in my worktree (`e08e82d3`, equal to `origin/publication-0.5.0`), so I needed no clone.<br>**Result.** At the candidate, `verified e08e82d3373547a5448040638fb22b1810dc9cf3`, exit 0. This is the same line as the seat's base and candidate halves. |
| 6 | CI | PASS | **Run.** `gh run view 46575295220` gives head `fc97441b…`, conclusion `success`, `test (windows)` success and `test (linux)` success.<br>**Logs.** In both job logs, `UNREGISTERED_FAILURE`, `REGISTERED_NOT_FAILING` and `REGISTERED_NOW_PASSING` each appear 0 times. |
| 7 | E1 and P9 | PASS | **E1.** The dispatch's E1, run from my worktree with `--candidate fc97441b…`, gives `cells=13 defects=0`, exit 0, on `RETURN.md` and again on `RETURN.as-returned.md`.<br>**P9.** The capture reads `receipt defects: 0`, exit 0, with eleven `[ok]` cells.<br>**Candidates.** All thirteen run cells name `fc97441bb9bc8040bf796926b3484b2909be5b3e`. |
| 8 | Seat disclosures (a), (b) | ACCEPTED | See the notes above. Neither disclosure weakens a conclusion, and neither is a finding. |
| 9 | USAGE cell | RECORDED | See "Seat token use" below. |
| 10 | Merge into `origin/cp/wave3` | PASS | **Changes since the base.** `origin/cp/wave3` is `342f1958`, and the merge base is `378394de`. The two control-plane commits since then touch only five files under `doc/` and `modules/tickets/workflow-governance/`. None of them is in the candidate's diff.<br>**Merge.** `git merge-tree --write-tree` writes tree `7c2b7a92`, exit 0, with no conflict. |
| P0 | Strong types | PASS | Only deletions and docstring/comment edits touch the library code. mypy `--strict` is clean on the six T1 files. There is no `Any` and no `type: ignore` in the diff's added lines. |
| — | Full suite | NOT RERUN | Per the request, F0 and F1 are read from their captures. CI ran the full suite on both operating systems. |

```review-verdict
candidate: fc97441bb9bc8040bf796926b3484b2909be5b3e
verdict: APPROVED
round: initial
closure_revision: revision02
reviewer: ticket-review seat R78-1 (claude-opus-5-5)
reviewed_at: 2026-12-01
```

```rework-record
candidate: fc97441bb9bc8040bf796926b3484b2909be5b3e
round: 1
kind: INITIAL
verdict: APPROVED
causes:
```

### Seat token use (runbook `dispatch-model-profile.md`, the section that lines 84 to 102 belong to)

| Seat | Model | Effort | input | cache write | cache read | output | processed | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `seat:implementation-standard/JAS78R2` | claude-sonnet-5-5 | medium | 282 | 251650 | 24091308 | 69298 | 24343240 | `EFFORT_MISMATCH,OVER_PROCESSED` |
| `seat:ticket-review/R78-1` (added by the control plane after the review returned) | claude-opus-5-5 | high | 118 | 220850 | 9080645 | 59458 | 9301613 | `WITHIN` |

**The report.** `usage_report.py --expectation doc/handoffs/2026/workflow-governance/usage-expectation.json` prints this line and exits 1 (`R78-1_USAGE.txt`). The sum checks: 282 + 251650 + 24091308 = 24343240.

**Effort.** The seat ran at effort `medium`. The dispatch (`effort: "high"`) and the `implementation-standard` entry (`high`) both name `high`. The control plane launched the seat without setting the effort, so the cause is in the launch and not in the seat.

**Tokens.** Processed tokens are 343240 over the 24000000 limit, which is 1.4%. Output is 69298 against a limit of 130000.

**Effect on the review.** The runbook says this is a fact for the review record and not a block on integration. My verification above does not rely on how the seat ran: every conclusion comes from my own reruns. Because the seat ran at a different effort from the one its profile assumes, its token counts are not comparable with other `implementation-standard` runs at `high`.

### Not done here, and why

- **Full suite.** I did not rerun it. The request says to read F0 and F1 from their captures, and CI ran it on both operating systems.
- **The seat's M1 cases.** I did not rerun them. Rule 1 asks for doors of my own, so I read M1 unfiltered and ran CM01 to CM13 instead.
- **Mergeability.** I did not merge, push or move any ref. I checked mergeability only with `git merge-tree`.
- **Adversarial, XSS and security-boundary references.** I did not load them:
  - **XSS:** not applicable. There is no browser, WebView or DOM input, as the ticket says.
  - **Security-boundary:** not applicable. There are no secrets, logs, providers or external effects; nothing is published, and V1 is verify-only.
  - **Adversarial:** not applicable. This is not a deployment-readiness review.

### Residue

- **Run id `R78-1`, in this directory:** `SECTION.md`, the `R78-1_*` captures and scripts listed above, and `D1r.txt`.
- **Scratch.** The candidate clone `.worktrees/78-level2-review-scratch/R78-1-cm` was used for CM01 to CM13 and for the collect-only check. Its mypy cache `R78-1-mypycache` sat beside it. Both are removed, and so is the scratch directory itself, which I created and which was then empty.
- **Temp.** The T1 cache `C:/Temp/claude/R78-1-mypycache` is removed.
- **Host lock.** I acquired `C:/Temp/claude/jas-fullsuite.lock` with `owner.txt` = `R78-1` for P1 and T1. I released it by renaming it to `jas-fullsuite.lock.R78-1-released` and removing that.
  - **At acquisition, other pytest processes were running, none of them in this repository or in `jas-venv`:** `pytest tests/backend/video_demo/...` (pids 34016 and 60628), `scripts/gate/test_sql_danger.py` and other `C:/VerifyPool` unittest runs.
  - **My own processes.** No pytest or mutation worker of mine ran while I held the lock.
- **Object store.** `git merge-tree --write-tree` left unreachable tree objects in the repository's object store. No ref points at them, and `git gc` prunes them.
- **Processes:** none of mine is left. `PROCESSES_LEFT=0`.

### Disposition (control plane)

| Item | Class | Disposition |
| --- | --- | --- |
| S78-01: the hard-wrapped docstring prose in `refusal_guidance.py` was not rewrapped around item 4's exact texts | Low, `OUT_OF_SCOPE_HARDENING` | Carried: the next ticket that edits `refusal_guidance.py` rewraps those lines and restores the two blank lines above `def _is_str_enum_base` |
| S78-02: no test pins `(surface, code, category)` for every kept `GUIDANCE` entry | Low, `OUT_OF_SCOPE_HARDENING` | Carried to the same ticket: one test listing every entry's surface, code and category |
| The seat's F0 ran while its own M1 worker and P1 run were going (dispatch `full_suite_rule`) | Not a finding | The next implementation dispatch states the rule as an order of cells: F0 finishes before P1 or any M1 run starts |
| The implementation seat ran at effort `medium` (`EFFORT_MISMATCH,OVER_PROCESSED`, +1.4% processed) | Control plane | The cause is the launch: the control plane started the seat with the model but without the effort. From now on each seat is launched with both the model and the effort its dispatch names, and the usage report is read before the review is dispatched |
