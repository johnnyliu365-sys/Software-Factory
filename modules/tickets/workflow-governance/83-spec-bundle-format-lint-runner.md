# 83｜A ticket's machine part is a spec bundle: the format, its lint, the runner and the receipt builder

| 欄位 | 內容 |
| --- | --- |
| 對應規格 ID | `SPEC-AI-WORKFLOW-WORKFLOW-GOVERNANCE-20260805-01KZ6T8V2R4Y6B8D0F2H4J6M8P`（`REQ-20261120-044` T20 (3) and (4), T21 rule (0), T22 (3) and (5); order items 0h, 0i, 0k, 0q and 0r; the carried rows "ticket 83 code review (S83-04)", "ticket 83 code review (notes)" and "ticket 84 code review (runner names)", and the last sentence of "ticket 84 code review (notes)"） |
| 規格撰寫 AI | control plane; the acceptance tests and the data files of the bundle by the ticket-drafting seat D83-2 (owner decision "2B") |
| 第一步排查起點 | `doc/context/workflow-governance/main.md` |
| PRD 索引 | `PRD-20261120-044` |
| 需求變更 | `CHG-20261120-044` |
| Sealed Context binding | 不適用 |
| Agent Context binding | ticket revision06 / receipt under `.worktrees/83-reopen-out/` / owner implementation seat / worktree `.worktrees/83-reopen` / branch: the manifest's `branch` / baseline: the manifest's `base` |
| 實作語言 | Python 3.11; the two scripts use the standard library only（CONTEXT.md Implementation language） |
| Closure revision | revision06, a new closure revision; its first code review is its initial review (`unreleased/skills/johnny-project-takeover/references/ticket-ownership.md` section 5 item 4) |
| Strict checker | `mypy --strict --python-version 3.11` (mypy 2.3.0): cells T1 and T2 of the manifest |
| Profile / resource | the manifest's `seat` (`doc/runbooks/dispatch-model-profile.md`) |
| XSS classification | 不適用：no browser, WebView or DOM input |
| 狀態 | `IN_PROGRESS`; dispatch=sha256:87907af63520019024d4baafc03ae7cc5dabcdaa4238985fd0f19ca560ffe060 (`doc/handoffs/2026/workflow-governance/bundle/83-2/manifest.json`); reopened from `INTEGRATED` at `50b8dacfa5d293df51a8fb1cc2b3e071012f4529`; reason: the runner gains the red step at the base, the mutation step and the stop of `check` without a confirmation on record, and the reference takes the carried rows of the code reviews of tickets 83 and 84, as order items 0q and 0r of `REQ-20261120-044` assign them to the reopened ticket 83 |
| 共同基準 | the manifest's `base` |
| 實作者 | `implementation-standard` seat, worktree `.worktrees/83-reopen` (order item 0s, answer 3) |
| 審閱者 | `ticket-review` seat |
| 責任邊界 | the two scripts, the format's reference and the seat instruction under `unreleased/`, the shared test helper, the lint's acceptance tests, six new acceptance test files and the implementer's unit-test file |
| 禁止修改 | every published path, `ticket_ownership.py` and its reference and tests, `unreleased/README.md`, the unchanged acceptance test files of revision03, `library/`, `modules/`, `doc/`, `ci/`, `.github/`, `.githooks/`, the root documents |
| 環境 | `LOCAL` and GitHub Actions on the development repository; nothing is published |

## 邊界宣告（機器可讀，整合前由閘門讀取）

```johnny-boundary
modify = unreleased/skills/johnny-project-takeover/scripts/spec_bundle_lint.py
modify = unreleased/skills/johnny-project-takeover/scripts/spec_bundle_runner.py
modify = unreleased/skills/johnny-project-takeover/references/spec-bundle.md
modify = unreleased/skills/johnny-project-takeover/references/spec-bundle-seat-instruction.md
modify = tests/spec_bundle_support.py
modify = tests/test_spec_bundle_lint.py
modify = tests/test_spec_bundle_unit.py
create = tests/test_spec_bundle_confirmation.py
create = tests/test_spec_bundle_red.py
create = tests/test_spec_bundle_mutate.py
create = tests/test_spec_bundle_receipt.py
create = tests/test_spec_bundle_notes.py
create = tests/test_spec_bundle_contract.py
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
forbid = .githooks/
forbid = unreleased/README.md
forbid = unreleased/skills/johnny-project-takeover/scripts/ticket_ownership.py
forbid = unreleased/skills/johnny-project-takeover/references/ticket-ownership.md
forbid = tests/test_spec_bundle_runner.py
forbid = tests/test_spec_bundle_boundary_parity.py
forbid = tests/ticket_ownership_support.py
forbid = tests/test_ticket_ownership_gate.py
forbid = tests/test_ticket_ownership_map.py
forbid = tests/test_ticket_ownership_push.py
forbid = tests/test_ticket_ownership_unit.py
forbid = .gitattributes
forbid = AGENTS.md
forbid = Workflow.md
forbid = CodeReview.md
forbid = README.md
forbid = CLAUDE.md
```

### 歸屬宣告與歸屬查核（機器可讀，推送與整合時由閘門讀取）

```johnny-ownership
feature = spec bundle format
feature = spec bundle lint
feature = spec bundle runner
feature = spec bundle receipt builder
feature = spec bundle seat instruction
feature = confirmation record of a read-back
```

```johnny-ownership-lookup
candidate = modules/tickets/workflow-governance/18-scrub-before-publication.md | a publication scrub whose boundary covers the whole of tests/; it owns no bundle format, lint, runner or confirmation record
candidate = modules/tickets/workflow-governance/65-retire-engine-and-private-router.md | it retired the router library and may modify any file under tests/ for those deletions; it owns no spec bundle feature
candidate = modules/tickets/workflow-governance/66-retire-bridge.md | it retired the cross-lifetime bridge and may modify any file under tests/ for those deletions; it owns no spec bundle feature
```

The lookup block holds what `ticket_ownership.py lookup` printed for this leaf (decision 9).

## 使用者拍板與可觀察結果

Process tier: strict.

The tier is strict because the revision changes two gate scripts, their grammar and exit codes, and tests that pin them (`skills/johnny-project-takeover/references/specification-ticketing.md`, section rule-process-tier).

**The owner's words**, each verbatim from `doc/requirements/active/2026/workflow-governance/REQ-20261120-044.md`; the bundle's manifest carries the same quotations in `owner_words`:

- row "Owner decision 2026-11-26 (T20, "加，排第四波第一張票")": "重點還是機器之間用程式碼跟腳本的方式寫工單,盡量避免自然語言,這怎麼解";
- row "Owner decisions 2026-12-03 (the first tickets of wave 4, "1B", "2B", "3A", "4A")": "1B" (ticket 83 is the bundle format, its lint, the runner and the receipt builder) and "2B" (the seat that drafts the ticket writes its acceptance tests, and the rule-only review judges them);
- row "Owner decisions 2026-12-03 (ticket 83 after its rule-only review and read-back, "1C", "2A", "3B")": "2A" (the red step at the base was put in ticket 85; the row of 2026-12-10 moved it here) and "3B" (ticket 75's wording on the digest token waits for ticket 84);
- row "Owner decision 2026-12-03 (ticket 84's scope, "A")": "A" (ticket 83 is reopened for what its code review carried, once reopening is a listed transition);
- row "Owner decision 2026-12-10 (ticket 85's scope, "A")": "A", to the option "**A（建議）：併進重開的票 83，而且先做它。**" (the mutation patches and the red step at the base join the reopened ticket 83, which comes before ticket 85);
- row "Owner decision 2026-12-11 (where the refusal of a dispatch without a confirmation binds, "C")": "C", to the option "**C（建議）：兩層都做，分兩次。**" (layer one, the runner's `check`, is this revision);
- row "Owner decisions 2026-12-11 (the read-back of the reopened ticket 83, "AAAA")": "AAAA", to the four questions of the read-back of revision05 (one revision; the patches by the implementing seat, at least two applied by hand in the review; an `implementation-standard` seat; cases that pass at the base, listed by name). Order item 0s.

The limit that the control plane told the owner with the question of 2026-12-11, in its own words: "不論選哪個都有同一個限制：確認紀錄是版本庫裡的一個檔案，擋得住「忘了或跳過讀回」，擋不住蓄意偽造一份紀錄。" Order item 0r states it: "the check stops a read-back that was forgotten or skipped and does not stop a record that is forged".

**The problem.** Ticket 83 revision03 left four things to later: the red at the base and the mutations are run by hand on every bundle ticket (`modules/tickets/workflow-governance/84-change-goes-to-the-owning-ticket.md:210`); nothing refuses a seat that starts on a bundle the owner never confirmed (T21 rule (0)); its code review found three doors the reference leaves open and six choices of the implementation to write into it (`doc/reviews/workflow-governance/83-spec-bundle-format-lint-runner-code-review.md:41`, `:45-57`); and `ticket_ownership.py` imports six names of the runner that no contract of ticket 83 holds (carried row "ticket 84 code review (runner names)").

**What the owner will see after this revision:**

- A seat's first step stops when no confirmation of the bundle is on record: `check` and `install` print `CONFIRMATION MISSING`, `CONFIRMATION INVALID` or `CONFIRMATION MISMATCH` and exit 1. The record is a small file beside the bundle that names the manifest's digest and quotes the owner's answer to the read-back. Until ticket 85 is integrated, the control plane writes it by hand after the owner's answer. It stops a read-back that was forgotten or skipped, not a forged record. Until the reopened ticket 84 is integrated, this is the only layer in force (order item 0r).
- `red` proves at the base, in a disposable clone, that the acceptance tests fail before the work starts, and refuses a test that cannot be collected. A reopened ticket names the cases that pass at the base because they pin kept behaviour.
- `mutate` applies each mutation's patch in a disposable clone of the candidate, refuses a patch that does not apply or touches a test, and requires the named case red. The bundle names each mutation, its case and its change in one sentence; the patch itself is written by the implementing seat after its commit, not frozen in the bundle as T20 (4) words it, because the code it changes does not exist before the work (decision 2). The review still judges whether each patch is the change its sentence names.
- The receipt names, for each run cell, the exit it must have (`expect_exit:`). The evidence gate does not refuse a missed exit yet; that stays carried (decision 6).
- The lint refuses a first program `probe.bat ` with a trailing space, a first program holding `:`, and a path segment such as `GIT~1`.
- The published 0.5.0 commit does not change: `--verify-only` still prints `verified e08e82d3373547a5448040638fb22b1810dc9cf3`.

The bundle is `doc/handoffs/2026/workflow-governance/bundle/83-2/`. Its files are the contract; this leaf does not restate them. What revision03 built is described by revision03's leaf at `50b8dacfa5d293df51a8fb1cc2b3e071012f4529` and by the frozen bundle `doc/handoffs/2026/workflow-governance/bundle/83-1/`.

### Items

Each item is in the reference `data/spec-bundle.md` of the bundle, installed whole to `unreleased/skills/johnny-project-takeover/references/spec-bundle.md`, at the section named.

- **A. The red step at the base** (T20 (3); order item 0i "2A" as changed by 0q): section 5.4, and the key `pass_at_base` (section 2, rule V11).
- **B. Mutations and their step** (T20 (4); order item 0h as changed by 0q): the key `mutations` (section 2, rule V12) and section 5.9. The patches are the implementing seat's, written after its commit: a deviation from the words of T20 (4) (decision 2).
- **C. `check` stops without a confirmation on record** (T21 rule (0); order item 0r layer (1)): section 5.2, section 5.3 (install requires the same four lines), and the record's form, section 6.
- **D. The three doors** (carried row "ticket 83 code review (S83-04)"): V7 and V1 in section 3; the `expect_exit:` line in section 5.7.
- **E. The choices written in, and three further points** (carried row "ticket 83 code review (notes)"): `verify`'s two `BOUNDARY` lines (5.6); the lint's exits passed on (5.1); LINT.txt on a pass (5.1); a seat value that is not a string (section 4, `WRONG_TYPE`); INSTALL.txt on success (5.3); a refused receipt build removes an older RETURN.md (5.7; this one is new behaviour, not a choice written in: the first implementation leaves the older file in place, `unreleased/skills/johnny-project-takeover/scripts/spec_bundle_runner.py:1101-1103`, and its code review asked for the change, `doc/reviews/workflow-governance/83-spec-bundle-format-lint-runner-code-review.md:55`); the mypy cells' cache directory through `{tmp}` (V7, 5.5); the lint resolves a bundle path, links included (V2); the release of the lock after a failed read (5.5 item 4).
- **F. The six names** (carried row "ticket 84 code review (runner names)"): section 5.8.
- **G. Two sentences of the seat instruction** (carried row "ticket 84 code review (notes)", its last sentence): `scratch_names` and `clone_git` in `data/spec-bundle-seat-instruction.md`, installed whole. That row sends its other points to the reopened ticket 84; the seat instruction is a file of ticket 83, so this sentence is taken here. This placing is the control plane's reading of the ownership rule, not the owner's words.

The schema is 2 (decision 4). The acceptance tests are the eight files of the bundle's `tests/` (decision 5).

### Not in this revision

- The read-back generator: ticket 85 (order items 0q and 0r). Until it is integrated, the control plane writes the read-back and the confirmation record by hand.
- The refusal at push and in CI of a leaf moved to its dispatched state without a confirmation on record: the reopened ticket 84 (order item 0r, layer (2)).
- A `check` that reads the model and the effort the seat runs on: order item 0o puts it in the seat-cost rules ticket, whose drafting settles which ticket carries it.
- The evidence gate's refusal of a required cell whose exit differs from its `expect_exit:` line (decision 6).
- Skipping a cell by its input digest: T13.
- Running the bundle lint in CI, and the lint of T21 rule (3): later tickets.
- The wording of ticket 75 (the template's 狀態 row and the dispatch-digest rule): ticket 75, by order item 0i ("3B"). Until then this leaf says what its digest pins: the dispatch of revision06 writes a `dispatch=sha256:` token that pins the manifest of bundle `83-2`.
- Any change to `skills/johnny-project-takeover/scripts/evidence_gate.py`, to the frozen checker `doc/reviews/workflow-governance/evidence/48/receipt_check.py`, to `ticket_ownership.py` and its tests, to `dispatch_lint.py`, or to a published path. The published 0.5.0 commit stays `e08e82d3373547a5448040638fb22b1810dc9cf3`.

### Decisions, with their evidence

The drafting seat ran each probe below in a disposable clone of `55868099` (`cp/wave3`), with the bundle's tests installed, and with a throwaway prototype of the two scripts that was not kept; a prototype result is the seat's statement, not evidence.

1. **A valid red for a reopened ticket.** Rule: the cases are what `pytest --collect-only -q` lists at the base, with the bundle's `tests` installed; every acceptance file must have a case and the collection must exit 0, so a test that cannot be collected stays refused (pitfall C14); each case listed in `pass_at_base` must pass, every other case must fail, and at least one must fail (section 5.4). For a new ticket the list is empty, which is revision03's rule. Run by hand at `55868099`: the collection exits 0 with 159 cases in the seven acceptance files; the run reports 65 `FAILED` and 94 `PASSED` lines and no `ERROR`, `SKIPPED`, `XFAIL` or `XPASS` line (`65 failed, 94 passed`). After the rule-only review added five cases that fail at the base (RR83-2, S83R2-01 and S83R2-05), the same run at `e95493af` gives 164 cases, `70 failed, 94 passed`, and the `PASSED` set is still exactly `pass_at_base`. The 94 passing cases are the manifest's `pass_at_base`: 73 of the 96 cases of the lint file (its 71 cases of revision03, `schema-3` among them, and two new pins of behaviour the base already has), four pins of written-in choices in `tests/test_spec_bundle_notes.py`, and the 17 cases of `tests/test_spec_bundle_contract.py`, which pin names that exist at the base. The prototype's `red` on the filled bundle printed `RED VALID`. The owner confirmed that a reopened ticket's bundle may hold such cases, each listed by name (order item 0s, answer 4).
2. **Where a mutation patch comes from.** The bundle names each mutation by typed values (`id`, `test_file`, `test`, `change`) and holds no patch; the implementing seat writes `<out>/<id>.patch` after its commit, and `mutate` applies it (section 5.9). This is a deviation from T20 (4)'s words, which list "each mutation as a patch file" among the parts of a bundle: a bundle is frozen before dispatch, and the code that this revision's mutations change (the red step, the mutation step, the confirmation) does not exist at the base. One form is kept for every ticket, so a reopened or documents ticket also writes its patches after the commit. The receipt holds, per mutation, a run cell with the patch's path and sha256, the paths it changes, pytest's own lines and the verdict; the review reads the patch from the out directory. The prototype ran M02, M11 and M14 on a throwaway candidate: each `MUTATION RED`. The owner confirmed this placing, with the review seat reading every patch and applying at least two by hand (order item 0s, answer 2; MH below).
3. **The confirmation record.** Path: the bundle directory's name followed by .confirmation.json, beside the directory (`doc/handoffs/2026/workflow-governance/bundle/83-2.confirmation.json` for this revision); `check` finds it from `--bundle`. It cannot be a file of the bundle: it names the manifest's digest, and the lint refuses an unlisted file (`FILE_UNLISTED`). Keys: `schema_version`, `manifest_sha256`, `owner_answer` with `date`, `source`, `row` and `quote`, the form of an `owner_words` entry (section 6). The control plane writes and commits it after the owner's answer and before the dispatch (order item 0r). `check` prints one `CONFIRMATION` line, exit 1 on each refusal (section 5.2); `git check-attr text` gives `unset` for the record's path, so `.gitattributes` keeps it byte for byte like the bundle.
4. **The format's version.** Schema 2: the keys `pass_at_base` and `mutations` and the placeholder `{tmp}` exist in schema 2 only, and the lint takes the keys of schema 1 for any other `schema_version`. The frozen bundles `83-1` and `84-1` keep `schema_version` 1 and stay valid. `red` reads a schema 1 bundle with an empty `pass_at_base`; `mutate` on it is a usage error. `check` asks a confirmation of every bundle, schema 1 included, because a guard counts only if it can refuse (T22 (5)) and a new bundle in schema 1 would otherwise pass unconfirmed; the frozen bundles belong to integrated revisions, and nothing runs `check` on them again.
5. **The existing acceptance tests.** The helper `tests/spec_bundle_support.py` writes a matching record for every project it builds (`make_project(..., confirmed=True)`), so `tests/test_spec_bundle_runner.py` and `tests/test_spec_bundle_boundary_parity.py` stay byte for byte and are not in the bundle; the boundary forbids them. In `tests/test_spec_bundle_lint.py` one case changes: `schema-2` becomes `schema-3`, because schema 2 is now valid; the other cases keep their names and bodies, and new cases are added. With the prototype, the unchanged runner, parity and ticket 84 files passed (209 cases: 34, 24, 53, 49, 33 and 16; the same 209 pass at `e95493af` with the bundle's helper installed and the base runner); one case of the implementer's `tests/test_spec_bundle_unit.py`, `test_install_names_a_target_absent_at_the_base`, failed, because it rewrites the manifest and `install` then finds no matching record. That file is the implementer's (`modify`), and the seat updates it.
6. **The `expect_exit:` line.** `evidence_gate.py` reads only `cell:`, `candidate:`, `capture:` and `exit:` as run fields (`skills/johnny-project-takeover/scripts/evidence_gate.py:117`, `:678-684`), and the frozen checker matches `^(cell|candidate|capture|exit):` (`doc/reviews/workflow-governance/evidence/48/receipt_check.py:85`). Both pass over the new line: with the prototype, a receipt whose eight run cells carry it passed both (`cells=8 defects=0`, `receipt defects: 0`); the rule-only review RR83-2 repeated it at `e95493af` with a receipt written by hand whose three run cells carry `expect_exit:` after `exit:` (`cells=3 defects=0`, `receipt defects: 0`). So this revision closes the receipt's part of the door: every run cell carries the exit it must have. The refusal stays carried for the ticket that owns the evidence gate's verdict, `modules/tickets/workflow-governance/51-evidence-gate.md` (tickets 60, 69 and 76 also list the file), as its reopening; the control plane records the carried row.
7. **The mypy cells' cache directory.** A schema 2 placeholder `{tmp}`: the directory `<scratch>/<run-id>-tmp`, made empty before the group's first cell and removed before the command returns (section 5.5). The manifest's T1 and T2 pass `--cache-dir {tmp}/mypy-t1` and `{tmp}/mypy-t2`, so no `.mypy_cache` is left in the worktree.
8. **Which runner runs this revision's own cells.** The base runner cannot read bundle `83-2`: its lint prints `LINT FAIL (5)` (two `UNKNOWN_KEY`, `schema_version` and `{tmp}` twice as `BAD_VALUE`). So the seat's first step is by hand (CHECK, INSTALL), and every later step is run by the candidate's runner from the worktree. A tool does not prove itself, so a by-hand cell stands beside each step that proves the candidate's own work: RED0 beside RED, X1, D1 and BH beside VERIFY, MH beside the mutations, and P9 and E1 beside the receipt (完成定義與證據).
9. **The boundary and the ownership blocks.** The files revision03 created are under `modify` now, because the boundary gate judges from the merge base, where they exist (carried row "ticket 82 revision08 review, N10"). The six new test files are `create`. The lookup, run in a clone of `55868099` with this leaf added to the index, printed three candidates, tickets 18, 65 and 66, each through its `modify = tests/` entry; each reason is in the block, and the lookup then passed. Ticket 84 is not a candidate: none of its `modify`, `create` or `delete` entries overlaps this revision's, and a `forbid` entry is never ownership. After the leaf is committed the control plane runs `ticket_ownership.py map --repo . --write` and commits the map with it.
10. **The users of the runner.** `ticket_ownership.py` imports the runner from its own folder (`unreleased/skills/johnny-project-takeover/scripts/ticket_ownership.py:77-90`) and uses the six names (`:341-376`, `:394-400`). Cell P1 runs `tests/test_ticket_ownership_gate.py`, `_map.py`, `_push.py` and `_unit.py`; T1 type-checks `ticket_ownership.py` with the runner. `tests/test_spec_bundle_contract.py` pins the six names, and M19 shows a renamed `BLOCK` red there.
11. **Publication.** Every new or changed file is under `unreleased/`, `tests/` or the bundle; cell V1 prints `verified e08e82d3373547a5448040638fb22b1810dc9cf3`. The reference keeps no inline-code token that would resolve nowhere once it moves into `skills/` (`tests/test_plugin_payload_boundary.py:143-157`). This revision adds no file under `unreleased/skills/`, and the new test files find the scripts through the constant `SCRIPTS` of `tests/spec_bundle_support.py`, so the moves of the carried release row (S83R-17) stay as they are. The control plane adds one point to that row: the sections of `spec_bundle_lint.py` and `spec_bundle_runner.py` in `skills/johnny-project-takeover/scripts/README.md` describe schema 2, the steps `red` and `mutate`, and the confirmation record that `check` reads.
12. **Decomposition, tier, profile, difficulty.** One revision: order item 0q records the owner's "A" of 2026-12-10, "so that these files are changed and reviewed once". `skills/johnny-project-takeover/references/ticket-decomposition.md` (Fail-closed routing) would give `SPLIT_REQUIRED`, since the red step, the mutation step and the confirmation are each independently verifiable; the read-back of revision05 put that rule to the owner, and the owner kept one revision (order item 0s, answer 1), so the Owner override record stays `N/A`: that field is about the separation of roles. Strict tier (above). `implementation-standard` with the reviewer `ticket-review` (`doc/runbooks/dispatch-model-profile.md`, selection rule 2); the manifest's `seat` takes the host values recorded at `doc/runbooks/dispatch-model-profile.md:124-127`. Order item 0i grants the exception "1C" "for this one ticket"; the control plane read it as given for the dispatch of revision03 and not for this reopening, the read-back of revision05 stated that reading, and the owner chose the standard seat (order item 0s, answer 3). Difficulty high: pytest's output read per case, `git apply` in clones, and a contract for another script.

## 實作範圍、依賴與 ticket elements

### 角色指派（必填）

- 流程／Grill／ticket owner：control plane.
- implementation owner：`implementation-standard` seat in the worktree of the Agent Context binding, started with the model and effort of the manifest's `seat`.
- reviewer：`ticket-review` seat in its own worktree.
- **Owner override record**：`N/A`
- `ImplementationHandoff`：this ticket and the bundle `doc/handoffs/2026/workflow-governance/bundle/83-2/` at the digest on the state row, with its confirmation record beside it.
- `ImplementationReturn`：`COMPLETED → ACTION_COMPLETED`／`BLOCKED → HALT`／`CHANGE_DETECTED → REQUIREMENT_CHANGED → Grill`。An acceptance test that cannot pass without contradicting the reference, or the reference contradicting a test, is a `CHANGE_DETECTED` return naming the test and the section; the seat changes neither.

### 前端組合與依賴注入

**N/A reason**：command-line scripts; no UI boundary.

- element 路徑：不適用
- 實際原始碼路徑：the paths in the boundary block
- 公開契約／資料模型：the manifest of schema 2 (reference section 2), the lint codes (section 4), the step lines, captures and commands (section 5), the six names (section 5.8), the confirmation record (section 6).

## TDD 設計

The acceptance tests are written; the seat makes them pass and does not change them. The implementer may add unit tests in `tests/test_spec_bundle_unit.py`.

1. 正常行為：`test_check_names_the_confirmation_that_matches_the_manifest`, `test_red_is_valid_when_every_case_fails_at_the_base`, `test_a_listed_case_that_passes_at_the_base_keeps_the_red_valid`, `test_a_patch_that_turns_its_test_red_passes`, `test_each_run_cell_names_the_exit_it_must_have_and_both_checkers_pass`, `test_a_valid_schema_two_bundle_passes`, `test_a_cell_names_a_directory_of_its_own_under_the_scratch_directory`.
2. 規則違反／輸入錯誤：one red case per new refusal: the confirmation (`test_check_stops_*`, `test_install_writes_nothing_without_a_confirmation`), the red (`test_a_*_makes_the_red_invalid`, `test_a_red_with_no_failure_is_invalid`), the mutation (`test_a_patch_that_*_is_refused`, `test_only_the_named_test_counts`, `test_a_missing_patch_is_refused`), the receipt (`test_a_receipt_is_not_written_while_a_mutation_has_no_capture`, `test_an_extra_cell_may_not_take_the_id_of_a_mutation`, `test_a_refused_receipt_build_removes_an_older_receipt`), the lint (`test_schema_two_refusals`, the new cases of `test_shell_string` and `test_path_escapes`).
3. 外部失敗／fail-closed：a scratch entry of the run id (`red`, exit 2); a test file that cannot be collected; a bundle without a mutation (`mutate`, exit 3); a lint usage error passed on as 3.
4. 回歸保護：`tests/test_spec_bundle_runner.py` and `tests/test_spec_bundle_boundary_parity.py` unchanged, the ticket 84 tests, the payload, publication, boundary-gate, path-length and status-pipeline tests (cell P1); the six names (`tests/test_spec_bundle_contract.py`); V1.

### 適用的缺陷類別

| # | 類別 | 是否適用 | 本工單的必要案例 |
| --- | --- | --- | --- |
| 1 | 路徑前綴誤匹配 | 是 | a case id that starts with another (`outcomes` read by the whole id or the id and ` - `: `test_a_case_is_read_by_its_whole_node_id`, `test_the_named_case_is_read_by_its_whole_node_id`); a patch path equal to a test path; `GIT~1`; `tools:probe` |
| 2 | null／空字串／陣列 | 是 | an empty `pass_at_base` and `mutations`; a blank `test`, `change`, `quote` or `row`; a file with no case; a red with no failure |
| 3 | 權限繞過 | 是 | a patch that changes an acceptance test; a red run in the worktree in place of the base (M07); a record of an older manifest; `install` without the record |
| 4 | Token 格式與比較 | 是 | the record's digest in upper case and another digest; `expect_exit:` values `0` and `null` |
| 5 | 錯誤碼是否一致 | 是 | one `CONFIRMATION`, `RED` or `MUTATION` word per refusal; exits 0, 1, 2 and 3 as reference section 5 states |
| 6 | 例外是否會拋出 | 是 | a record that is not JSON or not UTF-8 is `CONFIRMATION INVALID`, not a traceback; a scratch entry of the run id already present is exit 2 (`test_a_scratch_entry_of_the_run_id_is_a_tool_fault_for_red`); a clone that cannot be made or removed is exit 2 by reference section 5, with no acceptance case, because no portable test makes a clone fail |

## 完成定義與證據

Before the dispatch, the control plane fills the manifest's `<AT_DISPATCH>` values, writes the confirmation record after the owner's answer to the read-back, and runs **RED0** by hand at the base (below). Bundle `83-2` is schema 2, so the base runner cannot run it (decision 8).

- **CHECK**, **INSTALL** (the seat, by hand, before the first edit): the three lines of reference section 5.2 from `git rev-parse HEAD`, `git symbolic-ref HEAD` and `git status --porcelain`, and `CONFIRMATION OK <sha256>` when the record beside the bundle has `manifest_sha256` equal to the sha256 of manifest.json; then each entry of `tests` and `data` copied byte for byte to its `install_to`. Each capture is written in the form of section 5.1 as CHECK.txt and INSTALL.txt. Any line that is not `OK` or `CLEAN` is a `BLOCKED` return.
- **Order** (this revision only): the seat instruction's first step runs `check`, `install` and `red` with a runner that reads schema 2, which the base does not have (decision 8). So the dispatch file of this revision replaces the instruction's `steps` with these, in this order: (1) CHECK and INSTALL by hand as above, returning `BLOCKED` at a line that is not `OK` or `CLEAN`; (2) the code, until every cell of the group `tests` exits as expected under the candidate's `run`; (3) the commit; (4) with the candidate's runner from the worktree, `red`, then `run` for the groups `base`, `checks` and `final` in manifest order, then `verify --candidate` with the last commit; (5) X1 and BH by hand, then each patch and `mutate --candidate` with the last commit; (6) C1 after the push; (7) `receipt` with the extra cells X1, BH and C1. The other lines of the instruction are used as written, and dispatch_lint.py checks the dispatch file.
- **P1**, **U1**, **T1**, **T2**, **F0**, **V1** (`verified e08e82d3373547a5448040638fb22b1810dc9cf3`), **L1** (`LINT PASS`), **F1**: the manifest's cells, run by the candidate's `run`; exit 0 where the manifest says so; F1's failure set is a subset of F0's.
- **RED**: the candidate's `red`: `RED VALID`. **RED0** beside it (the control plane, before the dispatch, by hand): in a disposable clone at the base with the bundle's `tests` installed, the collection of the seven acceptance files exits 0, and `pytest -q -rA -p no:cacheprovider` on them prints `PASSED` for exactly the cases of `pass_at_base`, `FAILED` for every other case, and no `ERROR`, `SKIPPED`, `XFAIL` or `XPASS` line. At `e95493af`, with the tests as amended by the rule-only review RR83-2, it gives 164 cases, 70 failed and 94 passed.
- **D1**: the manifest's cell D1 prints exactly these lines, plus `M	tests/test_spec_bundle_unit.py` when the seat changed that file:

```text
M	tests/spec_bundle_support.py
A	tests/test_spec_bundle_confirmation.py
A	tests/test_spec_bundle_contract.py
M	tests/test_spec_bundle_lint.py
A	tests/test_spec_bundle_mutate.py
A	tests/test_spec_bundle_notes.py
A	tests/test_spec_bundle_receipt.py
A	tests/test_spec_bundle_red.py
M	unreleased/skills/johnny-project-takeover/references/spec-bundle-seat-instruction.md
M	unreleased/skills/johnny-project-takeover/references/spec-bundle.md
M	unreleased/skills/johnny-project-takeover/scripts/spec_bundle_lint.py
M	unreleased/skills/johnny-project-takeover/scripts/spec_bundle_runner.py
```

- **VERIFY**: the candidate's `verify --candidate <candidate>`: exit 0. Beside it: **X1**, for each entry of the manifest's `tests` and `data`, `git rev-parse <candidate>:<install_to>` equals `git hash-object --no-filters <bundle file>`, the bundle read in the control plane's checkout; **BH**, the base runner's `boundary` (`unreleased/skills/johnny-project-takeover/scripts/spec_bundle_runner.py` read in the control plane's checkout, unchanged since the base) on this leaf at the base, with each entry of `git diff --raw --no-renames <base> <candidate>` as a change `<letter>:<mode>:<path>` (the candidate's mode for `A` and `M`, the base's for `D`): exit 0.
- **反向突變證據**: the manifest's `mutations` M01 to M19, each patch written by the seat after its last commit, run by the candidate's `mutate`: each `MUTATION RED`. The STATEMENT lists each with its sentence. Beside it: **MH**, the reviewer applies at least two patches by hand with `git apply` in a disposable clone of the candidate and runs the named test file whole; the named case fails.
- **CI evidence** (C1): one run on a commit of this branch with both jobs `success`, the ownership gate step printing `OWNERSHIP PASS`, and `ci/check_registered_failures.py` printing no mismatch line on either job.
- **Receipt**: built by the candidate's `receipt` from the captures in the out directory (CHECK, INSTALL, RED, the manifest's cells, the mutations, VERIFY), with `--extra-cell` for X1, BH and C1 in that order, `--tool` for the three scripts of the ticket 48 checker (`doc/reviews/workflow-governance/evidence/48/receipt_check.py:17-19`), and a `--statement` whose first line is `return:` and which lists each mutation with its sentence, the F0 and F1 failure sets side by side, and the residue removed. It passes P9 (`python -I -X utf8 doc/reviews/workflow-governance/evidence/48/receipt_check.py <receipt> <worktree>`) and then E1 (`evidence_gate.py <receipt> --repo <worktree> --candidate <candidate> --tool skills/johnny-project-takeover/scripts/index_pins.py --tool skills/johnny-project-takeover/scripts/receipt_fence_check.py --evidence-root <out> --require-cell P1 --require-cell T1 --require-cell RED --require-cell M01 --require-cell F1`), E1 last.

## 正式環境移植 SOP

- None. Nothing is published; the publication commit and the marketplace pin do not change (V1).

## 完成回寫

- 實際檔案：`<paths>`
- commit：`<SHA>`
- WorkProgress：不適用
