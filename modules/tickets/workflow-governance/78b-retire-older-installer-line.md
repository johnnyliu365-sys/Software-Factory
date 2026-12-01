# 78b｜Retire the older installer line: the modules `library/local_orchestration/__init__.py` loads, the modules built on them, their tests and the five staging packages are deleted; the package exports nothing

| 欄位 | 內容 |
| --- | --- |
| 對應規格 ID | `SPEC-AI-WORKFLOW-WORKFLOW-GOVERNANCE-20260805-01KZ6T8V2R4Y6B8D0F2H4J6M8P`（REQ-20261103-043, owner decisions 2026-12-01 "三題都選 A" and "A（建議）：標 SUPERSEDED" with its same-day correction） |
| 規格撰寫 AI | control plane |
| 第一步排查起點 | `doc/context/workflow-governance/main.md` |
| PRD 索引 | `PRD-20261103-043` |
| 需求變更 | `CHG-20261103-043` |
| Sealed Context binding | 不適用 |
| Agent Context binding | ticket revision02 / receipt under `.worktrees/78b-installer-out/` / owner implementation seat / worktree `.worktrees/78b-installer` / branch `cp/wave3-78b-installer` / baseline the `cp/wave3` commit named in the dispatch |
| 實作語言 | Python 3.11 for the package module; Markdown and JSON for the records（CONTEXT.md Implementation language） |
| Closure revision | 不適用 |
| Strict checker | `mypy --strict --python-version 3.11` (mypy 2.3.0) |
| Profile / resource | the dispatch's `profile:` line (`doc/runbooks/dispatch-model-profile.md`) |
| XSS classification | 不適用：no browser, WebView or DOM input |
| 狀態 | `REVIEW_APPROVED`; dispatch=sha256:0541f2d1becfa695c2854373ac5225b204565950a7978fb23d80d9668af9a87e (`doc/handoffs/2026/workflow-governance/dispatch/JAS-78b-1.yaml`)（revision02 dispatched after the owner confirmed the read-back, "派", 2026-12-01） |
| 共同基準 | the `cp/wave3` commit named in the dispatch |
| 實作者 | `implementation-standard` seat, worktree `.worktrees/78b-installer` |
| 審閱者 | `ticket-review` seat, worktree `.worktrees/78b-installer-review` |
| 責任邊界 | the eighty-two paths of the `delete` lines; the package `__init__.py` and its README; the registered failures and their README; one ticket leaf and one ticket index; the harness change log |
| 禁止修改 | `AGENTS.md`, `Workflow.md`, `CodeReview.md`, `README.md`, `skills/`, `commands/`, `template/`, `hooks/`, `.claude-plugin/`, `ci/acceptance/`, `.github/`, `library/workflow_router/`, `contracts.py` and `runtime_contracts.py`, the publication modules, the three gate modules, `johnny_root_layout.py`, `path_containment.py`, `refusal_guidance.py`, the leaves of 05B4B2B and 05C2C3, and of workflow-governance 06 and 09 |
| 環境 | `LOCAL` and GitHub Actions on the development repository; nothing is pushed to the publication repository |

## 邊界宣告（機器可讀，整合前由閘門讀取）

```johnny-boundary
modify = library/local_orchestration/__init__.py
modify = library/local_orchestration/README.md
modify = ci/registered-failures.json
modify = ci/README.md
modify = modules/tickets/local-orchestration-installer/06g0p-role-probe-result-contract.md
modify = modules/tickets/local-orchestration-installer/README.md
modify = doc/HARNESS-CHANGELOG.md
delete = library/local_orchestration/fakes.py
delete = library/local_orchestration/installation.py
delete = library/local_orchestration/ports.py
delete = library/local_orchestration/guarded_git.py
delete = library/local_orchestration/project_registry.py
delete = library/local_orchestration/runtime.py
delete = library/local_orchestration/host_contracts.py
delete = library/local_orchestration/host_fakes.py
delete = library/local_orchestration/host_lifecycle.py
delete = library/local_orchestration/codex_cli_adapter.py
delete = library/local_orchestration/codex_command_attempts.py
delete = library/local_orchestration/codex_registration_contracts.py
delete = library/local_orchestration/codex_registration_port.py
delete = library/local_orchestration/codex_compensation_port.py
delete = library/local_orchestration/codex_compensation_reducer.py
delete = library/local_orchestration/codex_compensation_composition.py
delete = library/local_orchestration/codex_receipt_removal_request.py
delete = library/local_orchestration/codex_receipt_removal_composition.py
delete = library/local_orchestration/codex_registration_reducer.py
delete = library/local_orchestration/codex_registration_transaction.py
delete = library/local_orchestration/codex_registration_forward.py
delete = library/local_orchestration/codex_registration_settlement_authority.py
delete = library/local_orchestration/codex_registration_proof_settlement.py
delete = library/local_orchestration/codex_registration_compensation_settlement.py
delete = tests/test_bounded_child_process_runner.py
delete = tests/test_codex_agent_profile_capability.py
delete = tests/test_codex_cli_preflight.py
delete = tests/test_codex_command_attempts.py
delete = tests/test_codex_compensation_composition.py
delete = tests/test_codex_compensation_oracle_adapter.py
delete = tests/test_codex_compensation_port.py
delete = tests/test_codex_compensation_reducer.py
delete = tests/test_codex_lifecycle_oracle.py
delete = tests/test_codex_oracle_identity_binding.py
delete = tests/test_codex_oracle_response_admission.py
delete = tests/test_codex_protocol_fixture.py
delete = tests/test_codex_receipt_removal_acceptance.py
delete = tests/test_codex_receipt_removal_composition.py
delete = tests/test_codex_receipt_removal_request.py
delete = tests/test_codex_registration_compensation_acceptance.py
delete = tests/test_codex_registration_compensation_settlement.py
delete = tests/test_codex_registration_contracts.py
delete = tests/test_codex_registration_foreign_state_isolation_acceptance.py
delete = tests/test_codex_registration_forward.py
delete = tests/test_codex_registration_oracle_adapter.py
delete = tests/test_codex_registration_port.py
delete = tests/test_codex_registration_proof_settlement.py
delete = tests/test_codex_registration_reducer.py
delete = tests/test_codex_registration_settlement_authority.py
delete = tests/test_codex_registration_success_acceptance.py
delete = tests/test_codex_registration_target_project_isolation_acceptance.py
delete = tests/test_codex_registration_transaction.py
delete = tests/test_disposable_environment_core.py
delete = tests/test_metadata_runtime_and_guarded_git.py
delete = tests/test_owned_install_lifecycle.py
delete = tests/test_reversible_agent_host_lifecycle.py
delete = tests/staging/codex_agent_profiles/__init__.py
delete = tests/staging/codex_agent_profiles/capability_probe.py
delete = tests/staging/codex_agent_profiles/contracts.py
delete = tests/staging/codex_lifecycle_oracle/__init__.py
delete = tests/staging/codex_lifecycle_oracle/compensation_adapter.py
delete = tests/staging/codex_lifecycle_oracle/contracts.py
delete = tests/staging/codex_lifecycle_oracle/identity_binding.py
delete = tests/staging/codex_lifecycle_oracle/oracle.py
delete = tests/staging/codex_lifecycle_oracle/oracle_child.py
delete = tests/staging/codex_lifecycle_oracle/protocol_runner.py
delete = tests/staging/codex_lifecycle_oracle/receipt_removal_acceptance.py
delete = tests/staging/codex_lifecycle_oracle/registration_adapter.py
delete = tests/staging/codex_lifecycle_oracle/registration_compensation_acceptance.py
delete = tests/staging/codex_lifecycle_oracle/registration_success_acceptance.py
delete = tests/staging/codex_lifecycle_oracle/response_admission.py
delete = tests/staging/codex_protocol/__init__.py
delete = tests/staging/codex_protocol/contracts.py
delete = tests/staging/codex_protocol/fixture.py
delete = tests/staging/codex_protocol/fixture_child.py
delete = tests/staging/environment_core/__init__.py
delete = tests/staging/environment_core/contracts.py
delete = tests/staging/environment_core/environment.py
delete = tests/staging/process_runner/__init__.py
delete = tests/staging/process_runner/contracts.py
delete = tests/staging/process_runner/fixture_child.py
delete = tests/staging/process_runner/runner.py
forbid = AGENTS.md
forbid = Workflow.md
forbid = CodeReview.md
forbid = README.md
forbid = skills/
forbid = commands/
forbid = template/
forbid = hooks/
forbid = .claude-plugin/
forbid = ci/acceptance/
forbid = .github/
forbid = library/workflow_router/
forbid = library/local_orchestration/contracts.py
forbid = library/local_orchestration/runtime_contracts.py
forbid = library/local_orchestration/plugin_publication.py
forbid = library/local_orchestration/publication_repository_closure.py
forbid = library/local_orchestration/publication_promotion.py
forbid = library/local_orchestration/claude_plugin_cache_closure.py
forbid = library/local_orchestration/document_mutation_gate.py
forbid = library/local_orchestration/control_plane_mutation.py
forbid = library/local_orchestration/ticket_status_publish.py
forbid = library/local_orchestration/johnny_root_layout.py
forbid = library/local_orchestration/path_containment.py
forbid = library/local_orchestration/refusal_guidance.py
forbid = modules/tickets/local-orchestration-installer/05b4b2b-codex-registration-forward-composition.md
forbid = modules/tickets/local-orchestration-installer/05c2c3-codex-oracle-marketplace-source-truth.md
forbid = modules/tickets/workflow-governance/06-mklink-output-decoded-as-utf8.md
forbid = modules/tickets/workflow-governance/09-junction-helper-decodes-as-utf8.md
```

## 使用者拍板與可觀察結果

Process tier: strict.

**The decisions** are quoted in `REQ-20261103-043`:
- row "Owner decisions 2026-12-01 (scope of ticket 78 after the inventory, "三題都選 A")": the older installer line that `library/local_orchestration/__init__.py` loads is ticket 78b, after ticket 78; the specs and contexts are archived by a later documents-only ticket;
- row "Owner decision 2026-12-01 (ticket 78b: five unfinished tickets whose code it deletes become SUPERSEDED, "A")", with its same-day correction and the correction of 2026-12-01 ("A（建議）：78b 不碰"): this ticket marks one ticket `SUPERSEDED` (06G0P of `local-orchestration-installer`) and does not touch 05B4B2B, 05C2C3 or workflow-governance 06 and 09, which were integrated.

**What the inventory found** (read-only, at `8d22ee9a`): `__init__.py` loads twenty modules of the line, and six more depend on them; this ticket deletes twenty-four of the twenty-six and keeps `contracts.py` and `runtime_contracts.py`, for the reason below. No keeper imports any of them: `plugin_publication.py`, the three gates, `refusal_guidance.py`, `johnny_root_layout.py`, `path_containment.py`, `library/workflow_router/`, `ci/acceptance/lifecycle.py` and the skill scripts. No keeper uses a name the package exports. `contracts.py` and `runtime_contracts.py` stay, because `publication_repository_closure.py:23` and `tests/test_publication_promotion.py:31` import `runtime_contracts`, which imports `contracts`. None of the deleted paths is in the published package (`.claude-plugin/plugin.json`, `payload`), so the 0.5.0 package and its publication commit do not change.

**The risk this ticket closes.** Every run of the publication route (`python -m library.local_orchestration.plugin_publication`, which ticket 77's acceptance also runs) imports the package, and so loads twenty modules of an installer nobody runs. 178 of the 181 registered Linux rows belong to their tests.

After this ticket:

1. **The eighty-two paths of the `delete` lines are deleted**, and no other file is deleted or added.
2. **`library/local_orchestration/__init__.py`** becomes exactly the text in the fenced block below, followed by one newline:

    ```text
    """Local orchestration package.

    Each module is imported by its own name, for example
    ``library.local_orchestration.plugin_publication``; the package exports nothing.
    """

    __all__: list[str] = []
    ```

3. **`library/local_orchestration/README.md`** becomes exactly the text in the fenced block below, followed by one newline:

    ```text
    # Local orchestration module

    This package holds the harness's own local tools. Each module is imported by its own name; the
    package exports nothing.

    - `plugin_publication.py` and the publication-closure modules (`publication_repository_closure.py`,
      `publication_promotion.py`, `claude_plugin_cache_closure.py`, with the contracts they read in
      `contracts.py` and `runtime_contracts.py`): building and verifying the plugin publication.
    - `document_mutation_gate.py`, `control_plane_mutation.py`, `ticket_status_publish.py`: the three
      gates, with `refusal_guidance.py`, `johnny_root_layout.py` and `path_containment.py`.
    - `ticket_status_pipeline.py` and `ticket_status_template.py`: the ticket status page that
      `ticket_status_publish.py` builds.
    - `target_document_management.py`, `antigravity_registration.py` and the `project_authority/` package:
      target-owned document writes, the Antigravity skill registration and the project-authority contracts.

    The older Codex registration and install line that this package used to export was retired by
    ticket 78b (`modules/tickets/workflow-governance/78b-retire-older-installer-line.md`).

    Adoption requires the target project's own approved SPEC and ticket. Catalog selection does not
    authorize installation, host mutation, target-project writes, Git effects, network access or
    Secret handling.
    ```

4. **`ci/registered-failures.json`** loses exactly the 178 Linux rows whose `test`, up to the first `::` (or the whole value when it has none), is one of the thirty-two deleted test files. The three Linux rows that stay (`tests/test_atomic_conditional_replace_capability.py::test_acr1_windows_movefileex_final_window_qualifies_no` and the two `tests/test_live_install_root.py::JohnnyRootLayoutTests` rows) and the one Windows row do not change and keep their order. The last Linux row has no comma after its closing brace, and the file stays valid JSON with its indentation unchanged.
5. **`ci/README.md`**, section "Registered counts": "Windows runner 1 row, Linux runner 181 rows. Ticket 78 removed" becomes exactly "Windows runner 1 row, Linux runner 3 rows. Ticket 78b removed 178 Linux rows with the deleted tests of the older installer line and no Windows row; at its baseline the file held 1 Windows and 181 Linux rows. Ticket 78 removed". In section "Linux runner", "`tests/test_codex_registration_contracts.py` is a collection error; the workflow passes `--continue-on-collection-errors` so that it does not stop the rest of the suite." becomes exactly "`tests/test_codex_registration_contracts.py` was a collection error, and ticket 78b deleted it; the workflow still passes `--continue-on-collection-errors`, so that a collection error does not stop the rest of the suite." The rest of the file does not change.
6. **The leaf** changes only its state row: in `modules/tickets/local-orchestration-installer/06g0p-role-probe-result-contract.md`, "| State | `IN_PROGRESS / IMPLEMENTATION_DISPATCH_CONFIRMED` |" becomes exactly "| State | `SUPERSEDED` (was `IN_PROGRESS / IMPLEMENTATION_DISPATCH_CONFIRMED`; the code it changes was deleted by workflow-governance ticket 78b, owner decision 2026-12-01 in `REQ-20261103-043`) |".
7. **`modules/tickets/local-orchestration-installer/README.md`**: in the row of 06G0P, the state cell "`IN_PROGRESS / IMPLEMENTATION_DISPATCH_CONFIRMED`" becomes exactly "`SUPERSEDED` (workflow-governance ticket 78b)". No other row changes.
8. **`doc/HARNESS-CHANGELOG.md`**: directly below the last row of the first table, the row in the fenced block below is added exactly:

    ```text
    | 2026-12-01 | The older installer line was retired: the Codex registration, compensation and install modules that `library/local_orchestration/__init__.py` loaded, the modules built on them, their thirty-two test files and the five staging packages were deleted; the package now exports nothing (ticket 78b) | `REQ-20261103-043`, owner decisions 2026-12-01 | `modules/tickets/workflow-governance/78b-retire-older-installer-line.md` |
    ```

**Not in this ticket:** `contracts.py` and `runtime_contracts.py` and the publication-closure modules (kept; they are not part of the line); the stale state rows of 05B4B2B, 05C2C3 and workflow-governance 06 and 09, and the other records of the line (the later documents-only ticket); the stale sentences of `ci/README.md` section "Linux runner": the four rows per operating system (ticket 78 review S78R-14) and the opening sentence "Most Linux failures …", which no longer fits three environment rows (the same documents-only ticket); `tests/test_wayfinder_gap.py`'s list of removed modules, which this ticket does not extend; the two carried findings of ticket 78 (S78-01, S78-02), which belong to the next ticket that edits `refusal_guidance.py`.

## 實作範圍、依賴與 ticket elements

### 角色指派（必填）

- 流程／Grill／ticket owner：control plane.
- implementation owner：`implementation-standard` seat in `.worktrees/78b-installer`.
- reviewer：`ticket-review` seat in `.worktrees/78b-installer-review`.
- **Owner override record**：N/A.
- `ImplementationHandoff`：this ticket; ticket 78 (the live-install chain, integrated at `47fffba8`); ticket 77 (the acceptance runs the publication route).
- `ImplementationReturn`：`COMPLETED → ACTION_COMPLETED`／`BLOCKED → HALT`／`CHANGE_DETECTED → REQUIREMENT_CHANGED → Grill`。A kept file outside the boundary that imports or reads a deleted path, or uses a name the package exported, is a `CHANGE_DETECTED` return naming the file and line; so is a kept test that fails because of a deletion.

### 前端組合與依賴注入

**N/A reason**：deletions, one package module and records; no UI boundary.

- element 路徑：不適用
- 實際原始碼路徑：the paths in the boundary block
- 公開契約／資料模型：the package `library.local_orchestration` exports nothing; every kept module keeps its own public names.

## TDD 設計

1. 正常行為：
   - `python -c "import library.local_orchestration as p; assert p.__all__ == []"` exits 0.
   - `python -m library.local_orchestration.plugin_publication --help` exits 0.
   - These pass, apart from registered rows: `tests/test_wayfinder_gap.py`, `tests/test_plugin_publication.py`, `tests/test_publication_promotion.py`, `tests/test_publication_repository_closure.py`, `tests/test_claude_plugin_cache_closure.py`, `tests/test_governance_consistency.py`, `tests/test_refusal_guidance.py`, `tests/test_live_install_root.py`, `tests/test_plugin_payload_boundary.py` and the tests of the three gates (`tests/test_document_mutation_gate.py`, `tests/test_control_plane_mutation.py`, `tests/test_ticket_status_publish.py`).
2. 規則違反／輸入錯誤, each turning a named test red, then restored:
   - the line `__all__: list[str] = []` removed from `__init__.py` → `tests/test_wayfinder_gap.py::RemovedRouterLibraryTests::test_no_removed_name_is_in_either_all`;
   - `__all__` set to `["fakes"]` → the same test (an exported name the package does not have);
   - `library/local_orchestration/runtime_contracts.py` deleted as well → `tests/test_plugin_publication.py` and `tests/test_publication_promotion.py` (both fail to import);
   - the line `The bridge used telemetry_cli.` added to `library/local_orchestration/README.md` → `tests/test_governance_consistency.py::RealTreeTests::test_no_document_of_the_swept_set_names_a_retired_surface`;
   - `library/local_orchestration/README.md` deleted → `tests/test_governance_consistency.py::RetiredSurfaceTests::test_the_swept_set_is_exactly_the_routed_roots_without_the_spec_plus_the_new_roots`.
3. 外部失敗／fail-closed：a kept module that still imported a deleted one would fail at import, never silently; TDD 1's import of the package and the publication route are the probes, and R1 below shows no such import is left.
4. 回歸保護：
   - the publication route: `python -m library.local_orchestration.plugin_publication --repo . --manifest .claude-plugin/plugin.json --marketplace .claude-plugin/marketplace.json --ref refs/heads/publication-0.5.0 --verify-only` exits 0 and prints the same `verified <sha>` line as at the baseline;
   - `tests/test_acceptance_lifecycle.py` and `tests/test_ci_registered_failures.py` pass;
   - the full suite on the host shows no new failure against the baseline's full run, and the tests it no longer collects are exactly those of the deleted files.

### 適用的缺陷類別

| # | 類別 | 是否適用 | 本工單的必要案例 |
| --- | --- | --- | --- |
| 1 | 路徑前綴誤匹配 | 是 | item 4 matches a row's whole test file up to the first `::`, never a prefix of a file name; J1 names the rows that stay |
| 2 | null／空字串／陣列 | 是 | the empty `__all__` (TDD 2, first two cases) |
| 3 | 權限繞過 | 否 | no gate verdict changes; the gates are forbidden paths |
| 4 | Token 格式與比較 | 否 | no token or digest comparison changes |
| 5 | 錯誤碼是否一致 | 否 | no refusal code changes; `refusal_guidance.py` is a forbidden path, and no deleted module defines a `Failure` enum |
| 6 | 例外是否會拋出 | 是 | a missing kept dependency raises at import (TDD 2, third case) |

## 完成定義與證據

- `python -m pytest` over the test files TDD 1 and 4 name exits 0 on the host apart from registered rows; `mypy --strict` on `library/local_orchestration/__init__.py` exits 0.
- **D1**: `git diff --name-status <baseline> <candidate>` lists exactly the eighty-two `D` lines of the boundary block and `M` lines only for the `modify` paths; no `A` line.
- **R1**: at the candidate, for each of the stems `guarded_git`, `project_registry`, `host_contracts`, `host_fakes`, `host_lifecycle`, `codex_cli_adapter`, `codex_command_attempts`, `codex_registration_contracts`, `codex_registration_port`, `codex_compensation_port`, `codex_compensation_reducer`, `codex_compensation_composition`, `codex_receipt_removal_request`, `codex_receipt_removal_composition`, `codex_registration_reducer`, `codex_registration_transaction`, `codex_registration_forward`, `codex_registration_settlement_authority`, `codex_registration_proof_settlement`, `codex_registration_compensation_settlement`, `codex_agent_profiles`, `codex_lifecycle_oracle`, `codex_protocol`, `environment_core` and `process_runner`, `git grep -n -w <stem> -- . ':!doc' ':!modules'` prints nothing; and for each of `fakes`, `installation`, `ports` and `runtime`, `git grep -n -E "local_orchestration[./]<stem>\b|from \.<stem> import|import \.<stem>\b" -- . ':!doc' ':!modules'` prints nothing. Any line is a `CHANGE_DETECTED` return.
- **J1**: `ci/registered-failures.json` parses as JSON with 1 Windows and 3 Linux rows, exactly those item 4 names.
- **V1**: the command of TDD 4's first bullet at the candidate, exit 0, with its output beside the baseline's.
- **反向突變證據**: every case of TDD 2, each restored after it turns a named test red.
- **CI evidence**: one run on a commit of this branch with both jobs `success`; `ci/check_registered_failures.py` exits 0 on both jobs, with no `UNREGISTERED_FAILURE`, `REGISTERED_NOW_PASSING` or `REGISTERED_NOT_FAILING` line.
- **Receipt**: R4-7 cells, passing P9 and E1 (E1 runs last).

## 正式環境移植 SOP

- None. Nothing is published; the publication commit and the marketplace pin do not change. After integration the control plane opens the documents-only ticket that archives the Level 2 and installer-line specs, contexts and records (owner decision 2026-12-01, question 3).

## 完成回寫

- 實際檔案：`<paths>`
- commit：`<SHA>`
- WorkProgress：不適用
