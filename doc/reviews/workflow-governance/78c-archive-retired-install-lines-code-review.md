# Ticket 78c: initial review of closure revision02

The section below is the independent review seat's `SECTION.md`, copied unchanged except for one added row in its token table (the review seat's own usage, which the seat could not know). Its captures stay in `.worktrees/78c-archive-review-out/` and are not tracked.

## Initial review of closure revision02 (code review round 1), independent `ticket-review` seat R78c-1

- **Ticket:** `modules/tickets/workflow-governance/78c-archive-retired-install-lines.md`, revision02, as at base `a747b0b6` (blob `6508b5a4`). On `origin/cp/wave3` (`7d69149d`) only the state row differs, and it carries the dispatch digest (`git diff a747b0b6 origin/cp/wave3 -- <leaf>`). Process tier: strict.
- **Dispatch:** `doc/handoffs/2026/workflow-governance/dispatch/JAS-78c-1.yaml`, sha256 `7290bbe641f7a2e55f93ee72c1dc0f89f0e8b5f74617900a5bea367ccf8322b8`, re-hashed by me from `origin/cp/wave3`. It equals the value in the request and in the leaf's state row.
- **Candidate:** `a9006f14637b3797e09af1035d2f9bd36ba2216d` on `origin/cp/wave3-78c-archive` (`git ls-remote` agrees). It is one commit on base `a747b0b6ecbe57946209e5053d5950fa8eaa2f65`.
- **Label:** initial review of closure revision02. This is CodeReview §5 round 1.
- **Reviewer:** `ticket-review` seat, run id `R78c-1`, model `claude-opus-5-5`, effort high. My worktree is `.worktrees/78c-archive-review`, detached at the candidate. `git status --porcelain --ignored` was empty before and after every run in it.
- **Receipt reviewed:** `.worktrees/78c-archive-out/RETURN.md` and `RETURN.as-returned.md`. `RETURN.md` is `RETURN.as-returned.md` plus 373 appended bytes, the `USAGE` cell, and nothing else.
- **Rules read:** `CodeReview.md`; `references/review-checks.md`; the ticket leaf (boundary block, 禁止修改, items 1 to 12 with all 54 Edits, "Not in this ticket", TDD 1 to 4, the defect table, 完成定義與證據); `78c-archive-retired-install-lines-ticket-review.md`; the dispatch; and, for form only, `78b-retire-older-installer-line-code-review.md` on `origin/cp/wave3`. Where the request and a rule could differ, I found no conflict. The one tension is noted under "Not done here".
- **Captures** are in `.worktrees/78c-archive-review-out/`. Each file is named `R78c-1_*` (or `R78c-1-collect-*`), and the script that made it sits beside it:

  | capture | script / command | what |
  | --- | --- | --- |
  | `R78c-1_X1.txt` | `R78c-1_x1.py` | D1 against the ticket and the boundary block, forbid lines, commit identity, my own parse and application of all 54 Edits to the base blobs, byte comparison of the 44 files, line endings, the eight digests, B1, and the line diff of `REQ-20261103-043`. Git objects only |
  | `R78c-1_L1.txt` | `R78c-1_l1.py` | my own link check over the 45 changed Markdown files, and a sweep for the two old SPEC paths at the candidate |
  | `R78c-1_S1.txt` | `R78c-1_s1.py` | my own S1 simulation at the candidate (in the clone), with the deleted names read from the integration commits of tickets 78 and 78b |
  | `R78c-1_CM.txt` | `R78c-1_cm.sh` | counter-mutations CM01 to CM13, unfiltered |
  | `R78c-1_COLLECT.txt`, `R78c-1-collect-{a747b0b6,a9006f14}.txt` | `R78c-1_collect.sh` | collect-only at the base and at the candidate; the merged tree's governance test and pin check |
  | `R78c-1_P1.txt`, `R78c-1_T1.txt`, `R78c-1_LOCK.txt` | `R78c-1_p1t1.sh` | dispatch P1 and T1 in my worktree under the host lock |
  | `R78c-1_V1.txt` | dispatch V1 | `--verify-only` at the candidate, refs before and after |
  | `R78c-1_C1.json`, `R78c-1_ci_*.log` | `gh run view` | CI read-back and both job logs |
  | `R78c-1_E1.txt` | dispatch E1 | on both receipt copies |
  | `R78c-1_P9.txt` | `receipt_check.py` | P9 rerun on the receipt without its P9 and E1 sections |
  | `R78c-1_RAWBLOCKS.txt` | `R78c-1_rawblocks.py` | each receipt raw block against its capture, byte for byte, a CR census, and the receipt diff |
  | `R78c-1_USAGE.txt` | `usage_report.py` | the seat's USAGE cell |
  | `R78c-1_MERGE.txt` | `git merge-tree --write-tree` | mergeability into `origin/cp/wave3` and the overlap check |

### Findings

No finding blocks approval. All three rows are `OUT_OF_SCOPE_HARDENING`. S78c-01 and S78c-02 come from counter-mutations that stayed green (counter-mutation rule 2). S78c-03 is a dispatch wording matter that the request asked me to judge. Each row names its smallest fix, as §4 asks.

| id | §4 class | severity | location | finding | evidence | smallest fix |
| --- | --- | --- | --- | --- | --- | --- |
| S78c-01 | OUT_OF_SCOPE_HARDENING | Low | `tests/test_governance_consistency.py`, `RETIRED_INSTALLER_MODULES` and `test_a_deleted_installer_module_is_red_and_a_kept_one_is_green`; ticket TDD 2 and the defect table row 1 | **No test pins the term name by name, nor its two word boundaries after the first line.**<br>The tests exercise 5 of the 44 names: `runtime`, `fakes`, `codex_lifecycle_oracle`, `johnny_router_entry` and the sample `codex_cli_adapter`. Three counter-mutations of the term stayed green (79 passed each):<br>- CM08: `guarded_git` dropped from the term;<br>- CM09: the leading `\b` of the second alternative removed, so `bounded_child_process_runner` would match `process_runner`;<br>- CM10: the trailing `\b` removed, so `codex_protocol_fixture` would match `codex_protocol`.<br>The ticket assigns these properties to S1, a one-time simulation, and TDD 2 pins only the first line's `\b`. The candidate is correct: my S1 matches all 44 names in every form and no kept name (see check 6). | `R78c-1_CM.txt` CM08, CM09, CM10 (each exit 0, 79 passed); `R78c-1_S1.txt` "forms not matched: []", "kept modules matched: []". | Carry it to the next ticket that edits this test. That ticket adds one subtest loop over a literal tuple of the 44 names, each red as `<name>.py`, plus two green sentences with `bounded_child_process_runner` and `codex_protocol_fixture`. No new mechanism. |
| S78c-02 | OUT_OF_SCOPE_HARDENING | Low | `RETIRED_INSTALLER_MODULES`, first line `local_orchestration[./](?:fakes\|installation\|ports\|runtime)\b`; review-checks "Path identity" (slash variation) | **The four generic stems are seen only after `.` or `/`.**<br>Two current-tense sentences in swept files stayed green (79 passed each):<br>- CM06: `` `library\local_orchestration\installation.py` `` in `library/MODULE_CATALOG.md` (a Windows path);<br>- CM07: `` `from library.local_orchestration import ports` `` in `library/local_orchestration/README.md`.<br>The other 40 names are matched in any of these forms, because they need no prefix. The Closure names only the `.` and `/` forms, so the candidate meets it. No tracked file at the candidate holds either form today (`git grep`, 0 hits). | `R78c-1_CM.txt` CM06, CM07 (exit 0); `R78c-1_S1.txt` generic-stem lines. | Carry it with S78c-01. The first line becomes `local_orchestration(?:[./\\]\| import )(?:fakes\|installation\|ports\|runtime)\b`, and the new test gains these two red sentences. `runtime_contracts` stays green through the trailing `\b`. |
| S78c-03 | OUT_OF_SCOPE_HARDENING | Low | dispatch `JAS-78c-1.yaml`, `env.line_endings` ("set core.autocrlf false in the worktree") | **The dispatch wording made the seat write the repository's shared config.**<br>In a linked worktree, plain `git config` writes the common `.git/config`, because `extensions.worktreeConfig` is not set. The seat disclosed this (STATEMENT disclosure (e)). The shared value is now `core.autocrlf=false`, overriding the system value `true`. I cannot tell from the repository whether it was already `false` before: `.git/config` was last written at 16:19 today, and a push with upstream also writes it.<br>The observable effect today is nil for the main checkout. Its tracked files are LF and its status is clean. I did not read the other worktrees.<br>This is a defect of the dispatch wording, not of the candidate. No candidate byte depends on it (X1: every file kept its LF line endings). | `git config --show-origin` (system `true`, `.git/config` `false`); `git config --get extensions.worktreeConfig` exits 1; `R78c-1_X1.txt` eol columns. | The control plane decides whether the shared `false` is intended. Future dispatches then say "do not run `git config`; clone with `git -c core.autocrlf=false clone ...`". If a worktree value is really needed, use `git config --worktree core.autocrlf false` after the control plane sets `extensions.worktreeConfig` once. |

### Notes that are not findings

- **Disclosure (b): CR bytes converted to LF in the captures.**
  - **The raw blocks still equal the files.** Each of the 14 raw blocks equals its capture file byte for byte, in both receipt copies. No capture and no receipt holds a CR byte (`R78c-1_RAWBLOCKS.txt`).
  - **What the conversion could hide.** On this host, Python's redirected output is CRLF. Every one of my own captures shows it: for example, 84 CR bytes in `R78c-1_X1.txt` and 14 in `R78c-1_P9.txt`, and each CR sits directly before an LF.
  - **The seat's P9 shows it removed only line ends.** My P9 rerun differs from the seat's P9 capture only by those CRs (`diff --strip-trailing-cr` is empty).
  - The conversion hides nothing, and this is not a finding.
- **Disclosure (c): the first F0 start was killed within seconds, before any edit.** The F0 capture is one complete run with its `exit=1` line. Its failure set equals F1's, and my collect-only count at the base (3066) equals F0's 1 + 3058 + 7. Nothing was lost. Accepted.
- **Disclosure (d): the discarded first M1 run.** The capture in the receipt is one complete run, and I read it unfiltered:
  - it holds one clone header, one control run (79 passed), the ten TDD 2 cases in order, each with its diff (M1-7 shows the untracked file), its full unfiltered output and `restored, porcelain lines: 0`, then `final porcelain lines: 0`;
  - the exit list `0,1,1,1,1,1,1,1,1,1,1` matches the eleven `exit=` lines.
  - Each case is red for the ticket's reason:
    - M1-1: `NOTE_MISSING doc/archive/specs/2026/plugin-distribution.md`;
    - M1-2: `9 != 7`;
    - M1-3: `library/local_orchestration/README.md:23 (RETIRED_SURFACE) The codex_cli_adapter`;
    - M1-4: `ARCHIVE_LEAF_NOT_INDEXED`;
    - M1-5: `ARCHIVE_ID_MALFORMED ... ARCH-SPEC-20261201-1`;
    - M1-6: `MIXED_ACTIVE_ARCHIVE_REFERENCE modules/spec/README.md: local-orchestration-installer.md`;
    - M1-7: `SPEC_AT_BOTH_PATHS local-orchestration-installer.md`;
    - M1-8: four `0 != 1` subtests and the closed-list test;
    - M1-9: the `runtime_contracts` subtest;
    - M1-10: `README.md:133 (RETIRED_SURFACE) 這個行為寫在 live_uninstall_composition` and the `live_uninstall_composition.py` subtest.
  - The extra failures in M1-1, M1-3 to M1-7 and M1-10 come from tests that copy the real tree, as the STATEMENT says.
  - Discarding a run that stopped on a fault in the seat's own script hides no red-or-green result.
- **Disclosure (e), autocrlf in the shared config:** see S78c-03.
- **Disclosure (a), no other pytest at either lock acquisition.** I cannot check this after the fact. It cannot have changed the result: F1's failure set equals F0's, and CI is green on both operating systems. F1 ran 34 minutes against F0's 24, which affects nothing.
- **The seat's S1 capture counts "40" deleted modules.** That count includes `live_uninstall_composition`, while its "not matched: 0" line evidently excludes it. The STATEMENT gives the correct 39 (15 + 24). My own count from the integration commits is 16 for ticket 78 (15 without `live_uninstall_composition`) and 24 for ticket 78b, plus 5 staging packages of 78b. This is a labelling imprecision only.
- **The sixth deleted staging package.** Ticket 78 deleted one more staging package. The term rightly leaves it out, because the ticket names the five packages of 78b, and my S1 confirms the term does not match it. The receipt (S1 capture and STATEMENT) spells out its path. Its name contains a word that could be read as the name of another project, and the dispatch forbids naming any other project in a receipt or capture. It is a repository path, cited in four tracked files of tickets and reviews, so I do not count it as a finding. The control plane may judge it. I do not repeat the name here.
- **Counter-mutations that stayed green, and why each is acceptable** (all are in `R78c-1_CM.txt`, 79 passed each):
  - **CM01, CM02, CM03.** These put kept modules in current-tense sentences: `contracts` in the local orchestration README, `runtime_contracts.py` in the published `README.md`, and `plugin_publication` in `SKILL.md`. They must stay green, and they do.
  - **CM11.** It puts a deleted name in ADR-004, a historical file. History is never read, by design (ticket 67 item 2).
  - **CM12.** It presents `live_uninstall_composition.py` as current in `SKILL.md`. The term leaves this name out by the ticket's design (item 12 and "Not in this ticket"), because README section 6 still names it.
  - **CM13.** One sentence holds both a completed retirement and a deleted name presented as current. It stays green because ticket 67's exemption works per sentence. That behaviour predates this ticket, and this ticket does not change it.
  - **CM06 to CM10** are S78c-01 and S78c-02.
- **Counter-mutations that turned red.**
  - **CM04.** `johnny_live_install` (a ticket-78 name, not in the new test) presented as current in `AGENTS.md` gives 24 failed, with `AGENTS.md:139 (RETIRED_SURFACE)`.
  - **CM05.** `tests/staging/process_runner/` presented as current in `commands/johnny-project-takeover.md` gives 24 failed, with `commands/johnny-project-takeover.md:38`.
- **The work-log pin after integration.** The control-plane work log pins `REQ-20261103-043` (row `req043`), which the candidate changes. After integration that row drifts and needs the usual repin, as at `7d69149d`. `index_pins --check` on the uncommitted merged tree in my clone reports `req043` and also `tickets` as `STALE`. The `tickets` row is an artefact of my method: the clone's HEAD was the candidate, not a merge commit. Neither is a candidate defect.
- **F0's `candidate:` line** names the candidate although F0 ran at the base. The `cells_rule` and the gate require this, as in the 78b record.
- **Tool digests.** Every cell lists `dispatch_lint.py`, which E1 does not name. This is the same three-line set as earlier receipts, and the gate accepts it.
- **CI's Linux count** reads `4 failed`. That count includes two `SUBFAILED` lines of `test_override_and_default_resolution`. The failing ids are exactly the three registered Linux rows. The Windows job collects 1 + 3063 + 3 = 3067, equal to F1.
- **T1 cache.** I used `--cache-dir C:/Temp/claude/R78c-1-mypycache`, outside any checkout, and removed it. The flags and the file are the dispatch's.

### Per-check table

| # | check | result | evidence |
| --- | --- | --- | --- |
| 1 | D1, boundary, commit | PASS | **D1.** `git diff -M --name-status a747b0b6 a9006f14` has 46 lines (44 `M`, 2 `R100`). As a set, it equals the ticket's D1 block parsed from the leaf: no extra line, none missing.<br>**Boundary.** With `--no-renames`, the 48 paths are 44 `M`, 2 `A` and 2 `D`. Each `M` is a `modify` line (the sets are equal), each `A` a `create` line and each `D` a `delete` line. None hits any of the 23 `forbid` lines, `doc/context/*/main.md` included. The candidate changes neither the ticket leaf nor the dispatch.<br>**Commit.** The author is `Johnny Liu <johnny.liu365@gmail.com>`, the parent is the base and the subject is the dispatch's. The last line is `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>`, matching `model: claude-sonnet-5-5` and the USAGE cell. (`R78c-1_X1.txt`) |
| 2 | Exact texts, my own reconstruction | PASS | **Parse and apply.** My script parses the 54 Edit headers of the leaf at base and their two `text` blocks (65 file applications over 44 files). It applies them to the base blobs with `<B>` = `a747b0b6ecbe57946209e5053d5950fa8eaa2f65`.<br>**Old blocks.** Every old block occurs exactly once at base and once in the evolving file.<br>**Result.** All 44 candidate blobs are byte-equal to the reconstruction. Every file is LF at the base and at the candidate.<br>**Digests.** The seven CAP and ENV digests of Edits 6.3 and 6.4 and the context-index digest of Edit 8.2 equal the sha256 of the candidate blobs (no CR in any). Each old digest also equals the base blob. (`R78c-1_X1.txt`) |
| 3 | Moved SPECs (B1) | PASS | `c583845e…` and `cce38e74…` at the base, at the candidate (archive path) and at `bc895ad2`. Both old paths are absent at the candidate, and both archive paths absent at the base. The last commit changing either SPEC before the base is `bc895ad2`, so `<B>` = base is the last commit with the SPEC at its active path (S78cR-01). |
| 4 | `REQ-20261103-043` | PASS | 65 lines at both ends, and exactly one differs: line 18, the `Scope` row of `## Change record`. The change is the one path of Edit 10.8. No owner-decision row changed by one byte. |
| 5 | References and links (L1) | PASS | **L1.** 181 relative links in 45 changed Markdown files, 0 unresolved. The four links of the archived installer SPEC (lines 10, 12, 12, 13) are the only ones not checked, and none resolves from the archive path, as the ticket says.<br>**Old SPEC paths.** At the candidate they occur only in historical files: review evidence, the 78c leaf, three context `main.md`, and the `<B>:modules/spec/…` source cells of the archive index. The one exception is the verbatim decision row of `REQ-20261103-043` (line 63), which the ticket keeps. (`R78c-1_L1.txt`) |
| 6a | S1 rerun | PASS | **Swept set.** 65 files, defects `[]`, 0 live hits. With `live_uninstall_composition` added there is 1 hit, `README.md:133`.<br>**Deleted names.** I read them from the integration commits `47fffba8` and `27d364e9`: 15 + 24 modules and 5 staging packages. All 44 match as `library.local_orchestration.<name>` and `library/local_orchestration/<name>.py`. The 40 non-generic names also match as `<name>.py`, under `tests/staging/` and bare.<br>**Generic stems.** They match only behind `local_orchestration`, never bare and never as a prefix of `<stem>_contracts`.<br>**Kept names.** None of the 17 kept modules matches, nor any tracked path at the candidate, nor the ticket's named kept forms. `live_uninstall_composition` is not in the term, and the term names no other project. (`R78c-1_S1.txt`) |
| 6b | Seat's M1 | PASS | One complete run, read unfiltered; see disclosure (d). |
| 6c | My counter-mutations | PASS (S78c-01, S78c-02 recorded) | **Setup.** CM01 to CM13 ran in a `git clone --no-hardlinks` copy (`core.autocrlf=false`) of the candidate, each with the full test file and without `-x`, read unfiltered. Porcelain, including ignored files, was 0 after each restore and at the end.<br>**Red:** CM04 and CM05.<br>**Green:** CM01 to CM03 and CM11 to CM13, acceptable as noted; CM06 to CM10 are findings. |
| 7a | P1 (rerun, host lock) | PASS | The dispatch's nine files in my worktree, `jas-venv`, `PYTHONUTF8=1`: `443 passed, 1680 subtests passed`, exit 0, the same as the seat's P1. No failure, so none outside F0. |
| 7b | T1 (rerun, host lock) | PASS | `mypy --strict --python-version 3.11 tests/test_governance_consistency.py`: `Success: no issues found in 1 source file`, exit 0, mypy 2.3.0. |
| 7c | F0 against F1 (captures) and collect-only | PASS | **F0:** `1 failed, 3058 passed, 7 skipped, 6082 subtests`. **F1:** `1 failed, 3059 passed, 7 skipped, 6092 subtests`. Both fail only `test_acr2_linux_requires_an_actual_linux_kernel_and_backend`.<br>**Collect-only in my clone.** 3066 ids at the base and 3067 at the candidate. No id is lost, and the one gained is `RetiredSurfaceTests::test_a_deleted_installer_module_is_red_and_a_kept_one_is_green`. (`R78c-1_COLLECT.txt`) |
| 8 | V1 | PASS | **Result.** In my worktree at the candidate: `verified e08e82d3373547a5448040638fb22b1810dc9cf3`, exit 0.<br>**Refs.** `refs/heads/publication-0.5.0` and `origin/publication-0.5.0` are `e08e82d3` before and after, and `git ls-remote` agrees. No publication ref moved.<br>**Payload.** None of the 48 changed paths is under a `payload.trees` entry or is a `payload.files` entry of `.claude-plugin/plugin.json`. |
| 9 | CI | PASS | **Run.** `gh run view 46844444160`: head `a9006f14…`, conclusion `success`; `test (linux)` and `test (windows)` both `success`, including "Compare failures with the registered list".<br>**Logs.** In both job logs, `UNREGISTERED_FAILURE`, `REGISTERED_NOW_PASSING` and `REGISTERED_NOT_FAILING` each appear 0 times. |
| 10 | E1, P9, raw blocks | PASS | **E1.** The dispatch's E1 from my worktree with `--candidate a9006f14…` gives `cells=14 defects=0`, exit 0, on both receipt copies.<br>**P9.** My rerun on the receipt without its P9 and E1 sections gives the seat's capture (twelve `[ok]`, `receipt defects: 0`, exit 0), CRs aside.<br>**Raw blocks.** All 14 raw blocks equal their files, and every run cell names the candidate. CR bytes: 0 in every capture and both receipts. |
| 11 | Seat disclosures | ACCEPTED, (e) → S78c-03 | See the notes and S78c-03. |
| 12 | USAGE | RECORDED | See "Seat token use". |
| 13 | Mergeability | PASS | **Changes since the base.** The merge base is `a747b0b6`. `523ecd04` and `7d69149d` touch the work log, the dispatch, the 78c ticket-review record, the 78c leaf's state row and the ticket index. None of these is in the candidate's diff (empty intersection).<br>**Merge.** `git merge-tree --write-tree` gives tree `a4371b6a`, exit 0. The governance test passes on that tree (79 passed).<br>**Pins.** The work log's `req043` pin needs the usual repin after integration (see notes). |
| 14 | P0 strong types | PASS | The one Python change adds a typed `RETIRED_INSTALLER_MODULES: str`, a tuple entry, a dict entry and a test with `-> None`. mypy `--strict` is clean, and the diff adds no `Any`, no `cast` and no `type: ignore`. |
| 15 | Truthfulness of the content; "Not in this ticket" | PASS | **05B4B2B.** Its "Guarded integration" section names merge `63e8a7b6…`.<br>**05C2C3.** Its section names guarded merge `1e6872ac…`. Both index rows read `COMPLETE / APPROVED / INTEGRATED`.<br>**Workflow-governance 06 and 09.** Their 完成回寫 say `admit_document_mutation` judged `INTEGRATED`, and `state = DONE` is untouched.<br>**06G0P.** It reads `SUPERSEDED` by ticket 78b.<br>**State rows.** The old state of each of the 20 superseded rows is the exact old block, which occurred once.<br>**`ci/README.md`.** The registry at the candidate holds 3 Linux and 1 Windows rows, all `environment`. `b602c87b` (2026-11-27, release step 9) removed 40 lines of it.<br>**Closing notes.** `contracts.py`, `runtime_contracts.py` and `johnny_root_layout.py` exist at the candidate.<br>**Archive IDs.** No `ARCH-SPEC-20261201-*` existed at the base.<br>**Not in this ticket.** D1 is exact, so nothing listed there was touched: `README.md`, the context files, `requirement-lineage.md`, ADR-007, the other REQ leaves, `doc/archive/README.md`, `doc/archive/specs/README.md` and `doc/HARNESS-CHANGELOG.md`. |
| — | Full suite | NOT RERUN | Per the request, F0 and F1 are read from their captures. I verified them with collect-only, and CI ran the full suite on both operating systems. |

```review-verdict
candidate: a9006f14637b3797e09af1035d2f9bd36ba2216d
verdict: APPROVED
round: initial
closure_revision: revision02
reviewer: ticket-review seat R78c-1 (claude-opus-5-5)
reviewed_at: 2026-12-02
```

```rework-record
candidate: a9006f14637b3797e09af1035d2f9bd36ba2216d
round: 1
kind: INITIAL
verdict: APPROVED
causes:
```

### Seat token use (runbook `dispatch-model-profile.md`)

| Seat | Model | Effort | input | cache write | cache read | output | processed | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `seat:implementation-standard/JAS78cR2` | claude-sonnet-5-5 | high | 198 | 216541 | 15992153 | 58459 | 16208892 | `WITHIN` |
| `seat:ticket-review/R78c-1` (added by the control plane after the review returned) | claude-opus-5-5 | high | 158 | 278701 | 15399097 | 70912 | 15677956 | `WITHIN` |

**The report.** `usage_report.py --expectation doc/handoffs/2026/workflow-governance/usage-expectation.json` prints this line and exits 0 (`R78c-1_USAGE.txt`). The sum checks: 198 + 216541 + 15992153 = 16208892.

**Against the limits.** The model and effort match both the dispatch and the `implementation-standard` entry. Processed tokens are 67.5% of the 24000000 limit, and output is 45.0% of the 130000 limit.

### Not done here, and why

- **Full suite.** I did not rerun it. The request says to read F0 and F1 from their captures. I checked their counts with collect-only at both commits, and CI ran the suite on both operating systems.
- **The seat's M1 cases.** I did not rerun them. Rule 1 asks for doors of my own, so I read M1 unfiltered and ran CM01 to CM13 instead.
- **Other worktrees.** I did not read them, so I cannot say whether the shared `core.autocrlf=false` changed anything there (S78c-03).
- **Mergeability.** I did not merge, push or move any ref of the repository. I checked mergeability only with `git merge-tree`. In my disposable clone I did a `read-tree` of the merged tree to run the governance test and the pin check.
- **Adversarial, XSS and security-boundary references.** I did not load them:
  - **XSS:** not applicable. There is no browser, WebView or DOM input, as the ticket says.
  - **Security-boundary:** not applicable. There are no secrets, logs, providers or external effects; nothing is published, and V1 is verify-only.
  - **Adversarial:** not applicable. This is not a deployment-readiness review.
- **The stale-lock rule.** The 45-minute stale-lock rule would have conflicted with "never remove anything that does not carry your run id". The question did not arise, because no lock was present at acquisition.

### Residue

- **Run id `R78c-1`, in this directory:** `SECTION.md`, plus the `R78c-1_*` captures and scripts and the two `R78c-1-collect-*.txt` files listed above. A temporary copy `R78c-1_p9dir/`, used for the P9 rerun, is removed.
- **Scratch.** The clone `.worktrees/78c-archive-review-scratch/R78c-1-cm`, used for S1, CM01 to CM13, collect-only and the merged-tree checks, is removed. Its temporary ref `refs/r78c1/wave3` was deleted before that. The directory `.worktrees/78c-archive-review-scratch` is now empty. It does not carry my run id, so I left it for the control plane.
- **Temp.** The T1 cache `C:/Temp/claude/R78c-1-mypycache` is removed.
- **Host lock.** I acquired `C:/Temp/claude/jas-fullsuite.lock` at 17:58:08, with `owner.txt` = `R78c-1`, for P1 and T1 only. At acquisition the one `pytest` command line on the host was my own process query, which matched itself, so no other pytest was running. I released the lock at 17:59:48 by renaming it to `jas-fullsuite.lock.R78c-1-released-1796205588` and removing that. No lock directory is left. Before the lock, my counter-mutations and collect-only ran one pytest at a time, with 0 pytest processes on the host when they started.
- **Repository metadata.**
  - One `git fetch origin` in the main repository rewrote `.git/FETCH_HEAD`. `origin/cp/wave3` (`7d69149d`), `origin/cp/wave3-78c-archive` (`a9006f14`) and both publication refs (`e08e82d3`) are as named above.
  - `git merge-tree --write-tree` left unreachable objects in the object store. No ref points at them, and `git gc` prunes them.
  - My worktree and the main checkout have empty porcelain.
- **Processes.** None of mine is left. `PROCESSES_LEFT=0`.

### Disposition (control plane)

| Item | Class | Disposition |
| --- | --- | --- |
| S78c-01: the test pins 5 of the 44 retired names and not the term's two later word boundaries | Low, `OUT_OF_SCOPE_HARDENING` | Carried: the next ticket that edits the retired-surface terms of `tests/test_governance_consistency.py` adds one subtest loop over the 44 names and the two green sentences the reviewer names |
| S78c-02: the four generic stems are matched only after `.` or `/` | Low, `OUT_OF_SCOPE_HARDENING` | Carried with S78c-01: the first line of the term takes the reviewer's text, and the new test gains the two red sentences |
| S78c-03: the dispatch's `env.line_endings` wording made the seat write the shared `.git/config` | Low, `OUT_OF_SCOPE_HARDENING`, control-plane wording | **The value did not change.** The shared `core.autocrlf` was already `false` before the seat ran: every worktree since ticket 50 was checked out with LF files although the system value is `true`, and that includes this ticket's worktree, which the control plane created before the seat started. The value is kept, because it matches the LF files of every checkout. **From the next dispatch on,** `env.line_endings` reads "do not run `git config`; make every clone with `git -c core.autocrlf=false clone`; keep every edited file's existing line endings". The line in `CLAUDE.md` that says the working copy is CRLF no longer describes this checkout; it is reported to the owner and not changed here |
| The path of a staging package that ticket 78 deleted, spelled out in the receipt | Control plane | No change. It is a path of this repository, already cited in four tracked files of tickets and reviews. The receipt and its captures are not tracked, and neither the candidate nor this record names it |
| S78b-02 (carried from ticket 78b: the retired-name check did not know the deleted line's module names) | Closed | This ticket's item 12 adds the term; the reviewer's S1 matches all 44 names and no kept module |
| Residue | Control plane | After each seat returned, the control plane looked for anything carrying its run id (`r78cs1`, `R78c-1`): temporary directories, the host lock, running processes. It found none, and removed the two empty scratch directories |
| Seat launch | Control plane | Both seats ran with the model and the effort their dispatch and profile name; both are `WITHIN` |
