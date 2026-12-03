# 83｜A ticket's machine part is a spec bundle: the format, its lint, the runner and the receipt builder

| 欄位 | 內容 |
| --- | --- |
| 對應規格 ID | `SPEC-AI-WORKFLOW-WORKFLOW-GOVERNANCE-20260805-01KZ6T8V2R4Y6B8D0F2H4J6M8P`（`REQ-20261120-044` T20, T19 levers (2) and (4), T21 rules (1) and (2); order item 0h） |
| 規格撰寫 AI | control plane; the acceptance tests and the data files of the bundle by the ticket-drafting seat (owner decision "2B") |
| 第一步排查起點 | `doc/context/workflow-governance/main.md` |
| PRD 索引 | `PRD-20261120-044` |
| 需求變更 | `CHG-20261120-044` |
| Sealed Context binding | 不適用 |
| Agent Context binding | ticket revision03 / receipt under `.worktrees/83-bundle-out/` / owner implementation seat / worktree `.worktrees/83-bundle` / branch: the manifest's `branch` / baseline: the manifest's `base` |
| 實作語言 | Python 3.11; the two scripts use the standard library only（CONTEXT.md Implementation language） |
| Closure revision | 不適用 |
| Strict checker | `mypy --strict --python-version 3.11` (mypy 2.3.0): cells T1 and T2 of the manifest |
| Profile / resource | the manifest's `seat` (`doc/runbooks/dispatch-model-profile.md`) |
| XSS classification | 不適用：no browser, WebView or DOM input |
| 狀態 | `REVIEW_APPROVED`; dispatch=sha256:706b6d10f0219b9d44813c21851feee66656bc15120e6990de31255092339c23 (`doc/handoffs/2026/workflow-governance/bundle/83-1/manifest.json`)（the token pins the bundle's manifest; revision03 dispatched by `doc/handoffs/2026/workflow-governance/dispatch/JAS-83-1.yaml` after the owner confirmed the read-back, "派", 2026-12-03） |
| 共同基準 | the manifest's `base` |
| 實作者 | `implementation-elevated` seat, worktree `.worktrees/83-bundle` (owner exception "1C", decision 5) |
| 審閱者 | `ticket-review` seat, worktree `.worktrees/83-bundle-review` |
| 責任邊界 | two new scripts, the format's reference and the seat-instruction template under `unreleased/`, `unreleased/README.md`, four new test files, an optional unit-test file of the implementer, and one new line of `.gitattributes` |
| 禁止修改 | every published path (`skills/`, `.claude-plugin/`, `commands/`, `template/`, `hooks/`, the root documents), `library/`, `modules/`, `doc/`, `ci/`, `.github/`, every existing test |
| 環境 | `LOCAL` and GitHub Actions on the development repository; nothing is published |

## 邊界宣告（機器可讀，整合前由閘門讀取）

```johnny-boundary
modify = .gitattributes
create = unreleased/README.md
create = unreleased/skills/johnny-project-takeover/scripts/spec_bundle_lint.py
create = unreleased/skills/johnny-project-takeover/scripts/spec_bundle_runner.py
create = unreleased/skills/johnny-project-takeover/references/spec-bundle.md
create = unreleased/skills/johnny-project-takeover/references/spec-bundle-seat-instruction.md
create = tests/spec_bundle_support.py
create = tests/test_spec_bundle_lint.py
create = tests/test_spec_bundle_runner.py
create = tests/test_spec_bundle_boundary_parity.py
create = tests/test_spec_bundle_unit.py
forbid = skills/
forbid = .claude-plugin/
forbid = commands/
forbid = template/
forbid = hooks/
forbid = library/
forbid = modules/
forbid = doc/
forbid = ci/
forbid = .github/
forbid = AGENTS.md
forbid = Workflow.md
forbid = CodeReview.md
forbid = README.md
forbid = CLAUDE.md
```

## 使用者拍板與可觀察結果

Process tier: strict.

The tier is strict because the ticket adds two gate scripts and tests that pin their grammar (`skills/johnny-project-takeover/references/specification-ticketing.md`, section rule-process-tier).

**The owner's words**, each verbatim from `doc/requirements/active/2026/workflow-governance/REQ-20261120-044.md`; the bundle's manifest carries the same quotations in `owner_words`:

- row "Owner decision 2026-11-26 (T20, "加，排第四波第一張票")": "重點還是機器之間用程式碼跟腳本的方式寫工單,盡量避免自然語言,這怎麼解", answered "加，排第四波第一張票";
- row "Owner decisions 2026-12-03 (the first tickets of wave 4, "1B", "2B", "3A", "4A")": "1B" (ticket 83 is the bundle format, its lint, the runner and the receipt builder), "2B" (the seat that drafts the ticket writes its acceptance tests, and the rule-only review judges them), "3A" (a documents-only ticket made of exact edits is applied by the runner, with no implementation seat, and the independent review stays).

**The problem.** A dispatch today is prose that a seat reads and follows. About 59% of ticket 78c's 84 KB is fixed text (row "Owner decisions 2026-12-03 ..."). Each restatement can drift (T21), and the seat spends its calls running and reading cells one by one (T19).

**What the owner will see after this ticket:**

- A ticket can carry a bundle at `doc/handoffs/<year>/<feature>/bundle/<ticket-id>-<n>/`: one JSON manifest of typed values, each fixed text as a data file, and the acceptance tests. The ticket's state row pins the manifest with the existing `dispatch=sha256:` token, and the manifest pins every other file.
- `spec_bundle_lint.py` refuses a bundle that breaks the format, each refusal with one code.
- `spec_bundle_runner.py` checks the worktree, installs the bundle, runs the cells of one group per command (one line per cell), takes the host full-suite lock itself, verifies a candidate against the leaf's boundary and the bundle's bytes, and builds a receipt that `evidence_gate.py` and the ticket 48 checker accept.
- A documents-only ticket can now be applied by the runner (`install`) and checked by it (`verify`), with no implementation seat; the independent review stays (owner decision "3A").
- The published 0.5.0 commit does not change: `--verify-only` still prints `verified e08e82d3373547a5448040638fb22b1810dc9cf3`.

The bundle is `doc/handoffs/2026/workflow-governance/bundle/83-1/`. Its files are the contract; this leaf does not restate them.

### 1. The format

The reference `data/spec-bundle.md` of the bundle, installed whole to `unreleased/skills/johnny-project-takeover/references/spec-bundle.md`, is the one home of the format: place and pin (section 1), the manifest (section 2), the value rules V1 to V10 (section 3). The boundary has one home, the leaf's `johnny-boundary` block; the manifest has no boundary key.

### 2. The lint

`unreleased/skills/johnny-project-takeover/scripts/spec_bundle_lint.py`, standard library only, exactly as section 4 of the reference states. The acceptance tests are `tests/test_spec_bundle_lint.py`.

### 3. The runner

`unreleased/skills/johnny-project-takeover/scripts/spec_bundle_runner.py`, standard library only, with the groups `check`, `install`, `run`, `verify`, `receipt` and `boundary` exactly as section 5 of the reference states. The host full-suite lock (section 5.5) becomes a rule of the runner: its path, its stale time of 45 minutes and its owner file. `--lock-root` has no default: a group with a host-lock cell needs it, and every seat on one host passes the same directory. On this host the existing seats take the lock under `C:/Temp/claude`, so a dispatch sets the seat instruction's `lock_root` to `C:/Temp/claude`. The acceptance tests are `tests/test_spec_bundle_runner.py`.

### 4. The receipt builder

The `receipt` group (section 5.7). A built receipt passes `evidence_gate.py`. The frozen checker `doc/reviews/workflow-governance/evidence/48/receipt_check.py` is not edited: it needs the digests of its three scripts in every run cell (`receipt_check.py:17-19`) and exactly one cell named `F1` (`receipt_check.py:131-132`), so a built receipt passes it when the `--tool` paths are those three scripts and the manifest has one `F1` cell. `tests/test_spec_bundle_runner.py` runs both checkers on a built receipt.

### 5. The seat's instruction

`data/spec-bundle-seat-instruction.md`, installed whole to `unreleased/skills/johnny-project-takeover/references/spec-bundle-seat-instruction.md`: a fixed template of 17 machine-form lines (it passes `dispatch_lint.py`). It names the manifest's path and digest, the host values a command needs (the worktree, the out and scratch directories, the run id, the lock root and the receipt's tool paths), and the order of the groups; T20 asks for about ten lines, and these six values take six of the 17; it names no rule that the runner, the lint or a gate already enforces.

### 6. One grammar, two homes, held equal

The runner needs the `johnny-boundary` grammar with the standard library only; the gate's copy (`library/local_orchestration/document_mutation_gate.py:317-431`) imports pydantic (`:68`). `tests/test_spec_bundle_boundary_parity.py` judges one table of blocks and changes with the gate's own `read_boundary` and `evaluate_change` and with the runner's `boundary` command, and requires the two to agree; the table reaches every verdict.

### 7. Nothing published changes

The scripts, the reference and the template wait under `unreleased/`, at the path below it that each takes in the published tree; `unreleased/README.md` (`data/unreleased-README.md`) says so. The evidence is under "Decisions" below.

### 8. Bundle files keep their bytes

`.gitattributes` gains one line, `doc/handoffs/*/*/bundle/** -text`, after the dispatch line, so a bundle's digests hold in every checkout (the exact edit is `data/gitattributes.old` to `data/gitattributes.new`). `git check-attr text` gives `unset` for a file at any depth of a bundle and `unspecified` for `doc/handoffs/2026/workflow-governance/bundlex/a.md` (reproduced by the rule-only review seat RR83-1 at `b2e597fa`).

### 9. The acceptance tests, unchanged

The four files of the bundle's `tests/` are installed byte for byte at their `install_to` paths. The implementer may add its own unit tests in `tests/test_spec_bundle_unit.py` only; it may not change the four files. Cell X1 checks it.

### Not in this ticket

- The red step at the base in a disposable clone (reference section 5.4, reserved): ticket 85, by owner decision "2A" (2026-12-03; `REQ-20261120-044` order item 0i). T20 (3) asks for acceptance tests that fail at the base, and order item 0h did not name the step for any ticket. Until ticket 85 is integrated, the red at the base is run by hand (reference section 5.4).
- Mutation patches, the plain-language read-back, and the refusal of a dispatch without a recorded confirmation: ticket 85.
- The ownership block, the ownership map and the lookup check: ticket 84.
- Skipping a cell by its input digest: T13. The manifest only reserves `input_digest`.
- Running the lint in CI, and a lint of rule T21 (3): later wave-4 tickets.
- Retiring or changing `dispatch_lint.py`, the existing dispatch files or any existing ticket: not planned.
- The template's 狀態 row (`modules/tickets/TEMPLATE.md`) and the dispatch-digest rule of `modules/tickets/workflow-governance/README.md` say that `dispatch=sha256:` is the digest of the dispatch file. Saying that it may be a bundle's manifest is a change to ticket 75's feature and goes to ticket 75 (T22), after ticket 84 has made reopening an `INTEGRATED` ticket a listed transition (owner decision "3B", 2026-12-03; order item 0i); until then the leaf of each bundle ticket says that its token pins the manifest.
- Any change to the published 0.5.0 package. The release ticket of the next version moves each file under `unreleased/skills/` to the same path without the prefix `unreleased/`, deletes `unreleased/README.md`, adds sections for the two scripts to `skills/johnny-project-takeover/scripts/README.md` (whose count on line 3 then reads fourteen scripts), changes the one path constant `SCRIPTS` in `tests/spec_bundle_support.py`, and rebuilds the publication. The control plane records this in the carried list of `REQ-20261120-044` when it dispatches this ticket, because no release step reads this leaf.
- Routing agents to the reference from `Workflow.md` or `SKILL.md`: a governance ticket after the release.

### Decisions, with their evidence

1. **Publication.** `--verify-only` compares the payload as it stands on disk with the pinned commit (`library/local_orchestration/plugin_publication.py:805-832`, `:1148-1157`), and the payload takes every file under `skills/` (`:463-482`). `tests/test_plugin_publication.py:798-808` asserts that difference is empty. In the drafting seat's clone at `94d4f97f` (its observation; the clone was not kept), one new file `skills/johnny-project-takeover/scripts/bundle_dummy.py` made `--verify-only` raise `PublicationMismatchError: the pinned commit is missing declared paths` (exit 1) and turned `test_l5_stale_candidate_pin_is_named_before_generation` red; a new reference holding a backticked dispatch path turned four `PayloadClosureTests` red (`tests/test_plugin_payload_boundary.py:143-157`, `:191-208`). `doc/runbooks/release.md:5` says a published version is never published twice. So no file of this ticket is under a published path, and the reference avoids backticked file names that would resolve nowhere once it moves into `skills/`.
2. **Ownership by hand (T22).** Candidates, from the paths this ticket touches and the facts it reuses. Ticket 57 (latest owner of `.gitattributes`, `modules/tickets/workflow-governance/57-state-file-templates.md:30`): this change adds one line for bundles, a tree no ticket owns, and leaves ticket 57's line and the tests that pin it (`tests/test_state_file_templates.py`, now in P1) as they are, so it is new work and not a reopening of 57. Tickets 72, 75 and 76 (owners of `dispatch_lint.py` and its rules R5, R7 and R8; ticket 75 also of the template's 狀態 row and of the dispatch-digest rule in `modules/tickets/workflow-governance/README.md`): this ticket changes none of them; it reads the state row by R7's reading and puts the manifest's sha256 under the same token, which T20 asks for ("its digest is on the ticket's state row"). That the template row and that rule still call the token the dispatch file's digest is listed under "Not in this ticket". `evidence_gate.py` and `doc/reviews/workflow-governance/evidence/48/receipt_check.py` are read, not changed. `skills/johnny-project-takeover/scripts/README.md` (latest owner ticket 76, `76-seat-model-and-effort-bound.md:30`) is not modified, by decision 1. No ticket owns spec bundles (order item 0h opens 83 for them).
3. **Parity.** Item 6.
4. **Size.** Source lines are not a reason to split or cut a ticket (`skills/johnny-project-takeover/references/ticket-decomposition.md`, section Closed decision). The drafting seat reported a throwaway prototype of about 370 lines for the lint and 600 for the runner that passed the 94 acceptance tests of revision01; the prototype was not kept, so this is the seat's statement, not evidence. The red step is out of this ticket for the reason given under "Not in this ticket", not for its size.
5. **Tier, profile, difficulty.** Strict (above). `implementation-elevated`, reviewer `ticket-review`, by the owner's exception for this ticket ("1C", 2026-12-03; Owner override record below). Without that exception the runbook gives `implementation-standard` (`doc/runbooks/dispatch-model-profile.md`, selection rule 2): `REQ-20261120-044` T18 (4) sends a ticket with no precedent one tier higher "as `doc/runbooks/dispatch-model-profile.md` already says", and that runbook admits `implementation-elevated` only for a ticket that cannot be split (rule 3), with a `HardTicketAssessment` and an `elevated-review` seat (rule 4); this ticket can be split (the lint; the runner and the receipt builder), which the rule-only review found (S83R-01). The owner's exception sets rules 3 and 4 aside for this one ticket. Difficulty high: a new subprocess runner, git plumbing, a lock, and a grammar kept equal to the gate's.
6. **What the manifest holds, against T20 (1).** T20 (1) lists boundary globs and the tier among the manifest's typed values. The boundary stays in the leaf's `johnny-boundary` block, which the boundary gate reads at integration; a copy in the manifest would be a second home of one fact (T21 rule (3)), and the runner reads the block from the leaf. "Tier" is the seat's tier, as T18 (4) uses the word, and is the manifest's `seat.profile`; the process tier is stated once, in the leaf.

## 實作範圍、依賴與 ticket elements

### 角色指派（必填）

- 流程／Grill／ticket owner：control plane.
- implementation owner：`implementation-elevated` seat in `.worktrees/83-bundle`, started with the model and effort of the manifest's `seat`.
- reviewer：`ticket-review` seat in `.worktrees/83-bundle-review`.
- **Owner override record**：project owner, 2026-12-03, this ticket only. The owner answered "1C" to "誰來實作票 83？", whose option C reads "Opus，由你特許。規則原本要求先拆，並配更高階的審查席位，成本最高" (`REQ-20261120-044`, row "Owner decisions 2026-12-03 (ticket 83 after its rule-only review and read-back, "1C", "2A", "3B")"). Scope of the exception: the `implementation-elevated` seat builds this ticket without the split of `doc/runbooks/dispatch-model-profile.md` rule 3 and without the `HardTicketAssessment` and the `elevated-review` seat of rule 4; the reviewer stays `ticket-review`. Reason: the runner has no precedent in the repository, and the owner accepts the higher cost. The control plane does not implement.
- `ImplementationHandoff`：this ticket and the bundle `doc/handoffs/2026/workflow-governance/bundle/83-1/` at the digest on the state row.
- `ImplementationReturn`：`COMPLETED → ACTION_COMPLETED`／`BLOCKED → HALT`／`CHANGE_DETECTED → REQUIREMENT_CHANGED → Grill`。An acceptance test that cannot pass without contradicting the reference, or the reference contradicting a test, is a `CHANGE_DETECTED` return naming the test and the section; the seat changes neither.

### 前端組合與依賴注入

**N/A reason**：command-line scripts; no UI boundary.

- element 路徑：不適用
- 實際原始碼路徑：the paths in the boundary block
- 公開契約／資料模型：the manifest of reference section 2, the lint codes of section 4, the step lines, captures and groups of section 5.

## TDD 設計

The acceptance tests are written; the seat makes them pass and does not change them.

1. 正常行為：the green tests of the three test files, among them `test_a_valid_bundle_passes`, `test_check_passes_at_the_base`, `test_install_writes_the_bundle_byte_for_byte_and_commits_nothing`, `test_run_executes_one_group_in_order_with_lf_captures`, `test_verify_accepts_a_candidate_that_is_the_bundle`, `test_a_built_receipt_passes_the_evidence_gate_and_the_ticket_48_checker`, `test_every_change_is_judged_as_the_gate_judges_it`.
2. 規則違反／輸入錯誤：one red case per lint code (`test_manifest_invalid` to `test_state_digest`), and per runner group (`test_check_refuses_*`, `test_install_writes_nothing_*`, `test_a_missed_exit_is_red_*`, `test_verify_refuses`, `test_a_receipt_is_not_written_*`, `test_a_block_the_gate_cannot_read_*`).
3. 外部失敗／fail-closed：a fresh lock of another run (exit 2, no cell runs), a program that cannot start (`NOT_STARTED`, exit 127), usage errors (exit 3), the lint run first by every group.
4. 回歸保護：`tests/test_plugin_payload_boundary.py`, `tests/test_plugin_publication.py`, `tests/test_document_mutation_gate.py`, `tests/test_tracked_path_length.py`, `tests/test_ticket_status_pipeline.py` and `tests/test_state_file_templates.py` (which pins `.gitattributes`) pass unchanged (P1), and V1.

### 適用的缺陷類別

| # | 類別 | 是否適用 | 本工單的必要案例 |
| --- | --- | --- | --- |
| 1 | 路徑前綴誤匹配 | 是 | the parity table: equal, one character more, trailing slash, case, `%2F`, `..` inside and leaving the root, empty, backslash, leading slash, drive letter; lint `test_path_escapes` |
| 2 | null／空字串／陣列 | 是 | `expect_exit` `null` against `true`; an empty `owner_words`; a blank quotation; an empty seat value; an empty change path |
| 3 | 權限繞過 | 是 | a candidate path outside the boundary and a forbidden path (`test_verify_refuses`); a lock released only by its owner |
| 4 | Token 格式與比較 | 是 | digests: upper-case, 63 characters, another value (`test_state_digest`); a base in upper case; capture names compared without case |
| 5 | 錯誤碼是否一致 | 是 | one lint code per defect (`assert_lint_red`); exits 0, 1, 2, 3 as reference sections 4 and 5 state |
| 6 | 例外是否會拋出 | 是 | a program that cannot start is a capture, not a traceback; a lock wait that runs out is exit 2 |

## 完成定義與證據

The runner does not exist at the base, so this ticket is dispatched by hand. The state row carries the manifest's sha256 (reference section 1); the dispatch file `doc/handoffs/2026/workflow-governance/dispatch/JAS-83-1.yaml` names the manifest's path and sha256 and is linted by `dispatch_lint.py` without `--ticket`. The cells run in this order: F0 and RED before the first edit; P1, U1, T1 and T2; the commit; V1, D1, L1, X1, X2 and VERIFY at the candidate; M1; C1; F1; the receipt, P9 and E1. The cells of the manifest are run with their `argv` (placeholders filled by hand: `{python}` the venv interpreter, `{base}` the manifest's base, `{head}` the candidate), the others as written here. Every capture is written as reference section 5.1 states.

- **F0**: the manifest's cell F0 at the base in a disposable clone, under the host lock, before the first edit.
- **RED** (reference section 5.4; not a first-red claim of the implementer, which `skills/johnny-project-takeover/references/implementation-tdd.md` rules out for new behaviour, but a check, repeatable at the base, that no acceptance test passes without this ticket's change): at the base, in a disposable clone, the four files of the manifest's `tests` copied to their `install_to` paths, then `{python} -m pytest tests/test_spec_bundle_lint.py tests/test_spec_bundle_runner.py tests/test_spec_bundle_boundary_parity.py -q -p no:cacheprovider` run once, its capture written as RED.txt: exit 1, and its last line reports as many failed tests as `--collect-only -q` collects from the same three files at the base, with none passed, skipped or in error. The rule-only review saw this at `b2e597fa` with the tests of revision02 (129 collected, 129 failed).
- **P1**, **T1**: the manifest's cells; exit 0. **U1**, **T2**: exit 0 when `tests/test_spec_bundle_unit.py` exists; the STATEMENT says when it does not.
- **X1** (the acceptance tests and data files unchanged): for each entry of the manifest's `tests` and `data`, `git rev-parse <candidate>:<install_to>` equals `git hash-object --no-filters <bundle file>`, the bundle read in the control plane's checkout.
- **X2**: `.gitattributes` at the candidate equals the base file with `data/gitattributes.old` replaced by `data/gitattributes.new`, byte for byte, and the old text occurs once at the base.
- **V1**: the manifest's cell V1 at the candidate: exit 0 and `verified e08e82d3373547a5448040638fb22b1810dc9cf3`.
- **D1**: the manifest's cell D1 prints exactly these lines, plus `A	tests/test_spec_bundle_unit.py` when that file exists:

```text
M	.gitattributes
A	tests/spec_bundle_support.py
A	tests/test_spec_bundle_boundary_parity.py
A	tests/test_spec_bundle_lint.py
A	tests/test_spec_bundle_runner.py
A	unreleased/README.md
A	unreleased/skills/johnny-project-takeover/references/spec-bundle-seat-instruction.md
A	unreleased/skills/johnny-project-takeover/references/spec-bundle.md
A	unreleased/skills/johnny-project-takeover/scripts/spec_bundle_lint.py
A	unreleased/skills/johnny-project-takeover/scripts/spec_bundle_runner.py
```

- **L1**: the manifest's cell L1 at the candidate: the candidate's lint on this ticket's own bundle with `--ticket` on this leaf, both read in the control plane's checkout through `../../`, which holds because every worktree is `.worktrees/<ticket-id>` under the repository root (`AGENTS.md`, P0：權限與所有權): `LINT PASS`.
- **VERIFY**: the candidate's runner, `verify --candidate <candidate>` on this ticket's own bundle: exit 0. X1, X2 and D1 stay, because a tool does not prove itself.
- **反向突變證據** (M1), each in a disposable clone of the candidate, each test file run whole, then restored byte for byte. Each change below must turn the named test red:
  - the lint accepts a shell as the first item of `argv` → `test_shell_string`;
  - the lint accepts a `.git` segment → `test_path_escapes`;
  - the lint compares capture names with case → `test_duplicates`;
  - the lint ignores an unlisted file → `test_file_unlisted`;
  - the runner compares the allow lists without case → `test_every_change_is_judged_as_the_gate_judges_it`;
  - the runner checks the entry mode of a deletion → the same test;
  - the runner keeps CR bytes in a capture → `test_run_executes_one_group_in_order_with_lf_captures`;
  - the runner never finds a lock stale → `test_a_stale_lock_is_broken_and_the_cell_runs`;
  - the runner releases a lock whose owner file names another run → `test_a_lock_whose_owner_file_names_another_run_is_not_released`;
  - `install` accepts an old text found more than once → `test_install_writes_nothing_when_an_old_text_is_not_found_exactly_once`;
  - `verify` judges an installed file by its presence only → `test_verify_refuses`;
  - `receipt` builds without a manifest cell's capture → `test_a_receipt_is_not_written_while_a_cell_has_no_capture`.
  - `verify` judges every change with the mode `100644` → `test_verify_refuses`;
  - the runner writes an output line of four backticks unescaped → `test_a_capture_merges_both_streams_and_escapes_what_would_break_a_receipt`.
- **CI evidence** (C1): one run on a commit of this branch with both jobs `success`, and `ci/check_registered_failures.py` printing no `UNREGISTERED_FAILURE`, `REGISTERED_NOW_PASSING` or `REGISTERED_NOT_FAILING` line on either job.
- **F1**: the manifest's cell F1 under the host lock: its failure set is a subset of F0's, and it collects F0's tests plus the new ones.
- **Receipt**: built by the candidate's own `receipt` group from the captures in the out directory (RED, the manifest's cells, VERIFY), with `--extra-cell` for X1, X2, M1 and C1 in that order, `--tool` for the three scripts of the ticket 48 checker, and a `--statement` whose first line is `return:` and which lists each M1 case with the test it turned red, the F0 and F1 failure sets side by side, and the residue removed. It passes P9 (`python -I -X utf8 doc/reviews/workflow-governance/evidence/48/receipt_check.py <receipt> <worktree>`) and then E1 (`evidence_gate.py <receipt> --repo <worktree> --candidate <candidate> --tool skills/johnny-project-takeover/scripts/index_pins.py --tool skills/johnny-project-takeover/scripts/receipt_fence_check.py --evidence-root <out> --require-cell P1 --require-cell T1 --require-cell M1 --require-cell F1`), E1 last.

## 正式環境移植 SOP

- None. Nothing is published; the publication commit and the marketplace pin do not change (V1).

## 完成回寫

- 實際檔案：`<paths>`
- commit：`<SHA>`
- WorkProgress：不適用
