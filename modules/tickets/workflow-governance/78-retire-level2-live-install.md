# 78｜Retire the Level 2 live-install chain: the 0.4.x installer, its runtime modules and their tests, `.codex-plugin/plugin.json`, a staging folder and two never-dispatched tickets are deleted; the three gates keep the root layout

| 欄位 | 內容 |
| --- | --- |
| 對應規格 ID | `SPEC-AI-WORKFLOW-WORKFLOW-GOVERNANCE-20260805-01KZ6T8V2R4Y6B8D0F2H4J6M8P`（REQ-20261103-043, owner decisions 2026-11-19 "Level 2 runtime does not ship in 0.5.0" and "`.codex-plugin` retired, "A"", 2026-12-01 "第四波開始" and "三題都選 A"） |
| 規格撰寫 AI | control plane |
| 第一步排查起點 | `doc/context/workflow-governance/main.md` |
| PRD 索引 | `PRD-20261103-043` |
| 需求變更 | `CHG-20261103-043` |
| Sealed Context binding | 不適用 |
| Agent Context binding | ticket revision02 / receipt under `.worktrees/78-level2-out/` / owner implementation seat / worktree `.worktrees/78-level2` / branch `cp/wave3-78-level2` / baseline the `cp/wave3` commit named in the dispatch |
| 實作語言 | Python 3.11 for the two changed modules and the tests; Markdown and JSON for the records（CONTEXT.md Implementation language） |
| Closure revision | 不適用 |
| Strict checker | `mypy --strict --python-version 3.11` (mypy 2.3.0) |
| Profile / resource | the dispatch's `profile:` line (`doc/runbooks/dispatch-model-profile.md`) |
| XSS classification | 不適用：no browser, WebView or DOM input |
| 狀態 | `REVIEW_APPROVED`; dispatch=sha256:0be40685d5c2dc808b1279380597921447cac4ccff1b179d6d14b1a89a723e88 (`doc/handoffs/2026/workflow-governance/dispatch/JAS-78-1.yaml`)（revision02 dispatched after the owner confirmed the read-back, "可以", 2026-12-01） |
| 共同基準 | the `cp/wave3` commit named in the dispatch |
| 實作者 | `implementation-standard` seat, worktree `.worktrees/78-level2` |
| 審閱者 | `ticket-review` seat, worktree `.worktrees/78-level2-review` |
| 責任邊界 | the forty paths of the `delete` lines; the root layout module and the refusal-guidance module; four test files; the registered failures and their README; the plugin-distribution ticket registry; the harness change log |
| 禁止修改 | `AGENTS.md`, `Workflow.md`, `CodeReview.md`, `README.md`, `skills/`, `commands/`, `template/`, `hooks/`, `.claude-plugin/`, `ci/acceptance/`, `.github/`, `library/local_orchestration/__init__.py`, the three gate modules, `path_containment.py`, `library/workflow_router/`, every file of the older installer line (ticket 78b) |
| 環境 | `LOCAL` and GitHub Actions on the development repository; nothing is pushed to the publication repository |

## 邊界宣告（機器可讀，整合前由閘門讀取）

```johnny-boundary
modify = library/local_orchestration/johnny_root_layout.py
modify = library/local_orchestration/refusal_guidance.py
modify = tests/test_live_install_root.py
modify = tests/test_refusal_guidance.py
modify = tests/test_runtime_dependency_lock.py
modify = tests/test_plugin_payload_boundary.py
modify = requirements-dev.txt
modify = ci/registered-failures.json
modify = ci/README.md
modify = modules/tickets/plugin-distribution/README.md
modify = doc/HARNESS-CHANGELOG.md
delete = .codex-plugin/plugin.json
delete = install.ps1
delete = johnny-install.cmd
delete = johnny-router.ps1
delete = requirements-runtime.lock
delete = library/local_orchestration/bootstrap_install.py
delete = library/local_orchestration/johnny_live_install.py
delete = library/local_orchestration/johnny_live_cli.py
delete = library/local_orchestration/johnny_router_entry.py
delete = library/local_orchestration/live_uninstall_composition.py
delete = library/local_orchestration/payload_effect_ports.py
delete = library/local_orchestration/registration_readback_port.py
delete = library/local_orchestration/venv_effect_port.py
delete = library/local_orchestration/verifying_venv_port.py
delete = library/local_orchestration/plugin_bundle_builder.py
delete = library/local_orchestration/release_pin_guard.py
delete = library/local_orchestration/plugin_install_transaction.py
delete = library/local_orchestration/plugin_uninstall_transaction.py
delete = library/local_orchestration/windows_package_manifest.py
delete = library/local_orchestration/runtime_dependency_lock.py
delete = library/local_orchestration/johnny_router_contracts.py
delete = tests/test_live_install_bootstrap.py
delete = tests/test_live_install_qualification.py
delete = tests/test_live_payload_ports.py
delete = tests/test_live_registration_readback.py
delete = tests/test_live_uninstall_composition.py
delete = tests/test_live_venv_port.py
delete = tests/test_live_cli_retired_families.py
delete = tests/test_one_click_installer.py
delete = tests/test_release_pin_guard.py
delete = tests/test_review_correction_regressions.py
delete = tests/test_plugin_distribution_bundle.py
delete = tests/test_plugin_distribution_dependency_lock.py
delete = tests/test_plugin_distribution_install_transaction.py
delete = tests/test_plugin_distribution_payload_manifest.py
delete = tests/test_plugin_distribution_uninstall_transaction.py
delete = tests/staging/plugin_distribution_vita/__init__.py
delete = tests/staging/plugin_distribution_vita/harness.py
delete = modules/tickets/plugin-distribution/14-scripted-vita-qualification.md
delete = modules/tickets/plugin-distribution/15-real-role-vita-smoke.md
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
forbid = library/local_orchestration/__init__.py
forbid = library/local_orchestration/document_mutation_gate.py
forbid = library/local_orchestration/control_plane_mutation.py
forbid = library/local_orchestration/ticket_status_publish.py
forbid = library/local_orchestration/path_containment.py
forbid = library/workflow_router/
```

## 使用者拍板與可觀察結果

Process tier: strict.

**The decisions** are quoted in `REQ-20261103-043`:
- row "Owner decision 2026-11-19 (Level 2 runtime does not ship in 0.5.0; Codex install path from the owner)": users of 0.4.x Level 2 keep an uninstall path, and the README tells them how to remove the old runtime;
- row "Owner findings and decision 2026-11-19 (Codex install path; `.codex-plugin` retired, "A")": deleting `.codex-plugin/plugin.json` needs the Level 2 packaging code retired as well, in a ticket 78;
- row "Owner decision 2026-12-01 (wave 4 starts; ticket 78 also deletes a staging path named after another project)";
- row "Owner decisions 2026-12-01 (scope of ticket 78 after the inventory, "三題都選 A")": this ticket retires the live-install chain only; the older installer line that `library/local_orchestration/__init__.py` loads is ticket 78b; tickets 14 and 15 of plugin-distribution are deleted here; the specs and contexts are archived by a later documents-only ticket.

**Why nothing changes for a user.** None of the paths below is in the published package (`.claude-plugin/plugin.json`, `payload`), so the 0.5.0 package and its publication commit do not change and no version is published. A 0.4.x Level 2 install removes itself with the copy installed under `%LOCALAPPDATA%\JohnnyRouter`, as README section 6 says; that copy does not read this repository. Ticket 77's `level2` acceptance step downloads the v0.4.9 release assets and uses no file this ticket deletes.

**The risk this ticket closes.** These files are code nobody runs: the installer they belong to does not ship, and every test of them either passes against a payload that no longer exists or is registered as failing on Linux. A stale `.codex-plugin/plugin.json` (name `johnny-ai-skill`, version 0.4.9) sits at the root of the development repository beside the real manifest.

After this ticket:

1. **The forty paths of the `delete` lines are deleted**, and no other file is deleted or added.
2. **`library/local_orchestration/johnny_root_layout.py`** keeps the root layout the three gates use and loses the install bookkeeping.
   - The imports from `.plugin_install_transaction` and `.plugin_uninstall_transaction` are removed.
   - The classes `FileInstallAttemptJournal` and `FileUninstallLedgerStore` are removed, with their two entries in `__all__`.
   - Imports left unused are removed: `json`, and `ValidationError` from the `pydantic` import line.
   - The first line of the module docstring becomes exactly `"""Per-user Johnny root layout.`; the rest of the docstring does not change.
   - The class `JohnnyRootLayout` and the module constants do not change by one byte (evidence A1).
3. **`tests/test_live_install_root.py`** keeps `JohnnyRootLayoutTests` unchanged. The classes `FileInstallAttemptJournalTests` and `FileUninstallLedgerStoreTests` are removed, with the imports and helpers only they use. The module docstring becomes exactly `"""L1 closure tests: Johnny root layout."""`. The two registered Linux rows of `JohnnyRootLayoutTests` stay.
4. **`library/local_orchestration/refusal_guidance.py`** covers three surfaces: the two mutation gates and its own lookup failures.
   - Removed: `INSTALL_SCRIPT_SURFACE` and `INSTALL_WRAPPER_SURFACE`, with the comment above them; every `GUIDANCE` entry of those two surfaces; the two section comments inside `GUIDANCE` that begin `# -- install.ps1` and `# -- johnny-install.cmd`; their two lines in `COVERED_SURFACES`; `_PS_CALL_SITE`, `_PS_TABLE_ENTRY`, `_PS_STRING` and `_CMD_CODE` with their comments; `discover_install_script_codes`, `discover_install_wrapper_codes` and `parse_install_script_guidance`; the two `members[...]` assignments for those surfaces in `audit_classification`; their five entries in `__all__`.
   - Every other `GUIDANCE` entry does not change by one byte.
   - Module docstring: "-- from the enum sources by syntax, and from the installer scripts by their call sites --" becomes exactly "-- from the enum sources by syntax --". The two sentences that begin "This module covers five surfaces:" and "That leaves ten of the thirteen" become exactly "This module covers three surfaces: the two mutation gates and its own lookup failures. Every other `Failure` enum under `library/` is left for later batches." As the docstring's last paragraph, before its closing quotes, with one blank line before it, this paragraph is added exactly: "The installer codes named above (`INSTALL_BLOCKED_INSIDE_REPOSITORY`, `PYTHON_311_UNAVAILABLE`, `DIGEST_MISMATCH`, `USER_DECLINED`) belonged to the 0.4.x installer, which ticket 78 retired. They stay here as the cases the three categories were drawn from."
   - The comment above `GUIDANCE` that begins "Guidance text is ASCII" becomes exactly these three lines: `# Guidance text is ASCII and carries no quote, apostrophe or backslash, so it`, `# can be placed in a JSON literal without escaping. guidance_is_transport_safe`, `# pins the constraint.`
   - The docstring of `guidance_is_transport_safe` becomes exactly `"""Whether every step can be placed in a JSON literal without escaping."""`.
   - In the `ClassificationAudit` docstring, "Ticket 22 covers five surfaces and leaves ten enums for later batches; those ten are a known state, and a known state has to be printable." becomes exactly "The enums no batch has classified yet are a known state, and a known state has to be printable."; in `audit_classification`, "would report full coverage of a script nobody could open." becomes exactly "would report full coverage of a file nobody could open."
   - Imports left unused are removed.
5. **`tests/test_refusal_guidance.py`**:
   - removed: the class `InstallScriptTests`; the constants `_INSTALL_SCRIPT` and `_INSTALL_WRAPPER`; the imports of the removed names; `test_a_declined_confirmation_is_not_an_owner_decision_to_relay`; `test_installer_guidance_survives_a_json_round_trip`;
   - in `test_the_codes_the_ticket_names_are_in_the_third_category`, the line `(INSTALL_WRAPPER_SURFACE, "DIGEST_MISMATCH"),` is removed and the six document-gate lines stay;
   - in `test_a_covered_surface_that_cannot_be_read_is_not_a_surface_with_no_codes`, the two `assertIn` lines name `DOCUMENT_GATE_SURFACE` and `CONTROL_PLANE_SURFACE`, and the comment's "An unreadable installer" becomes "An unreadable gate module";
   - `_UNCOVERED_ROSTER` loses exactly the four entries of the deleted modules (`plugin_bundle_builder.py::PluginBundleBuildFailure`, `plugin_install_transaction.py::PluginInstallFailure`, `plugin_uninstall_transaction.py::PluginUninstallFailure`, `release_pin_guard.py::ReleasePinFailure`); the entry of `antigravity_registration.py` stays;
   - in `test_every_failure_enum_in_the_library_is_covered_or_uncovered`, `self.assertEqual(len(audit.discovered_enums), 13)` becomes exactly `self.assertEqual(len(audit.discovered_enums), 9)` and `self.assertEqual(len(audit.uncovered_enums), 10)` becomes exactly `self.assertEqual(len(audit.uncovered_enums), 6)`;
   - the imports `json` and `subprocess`, which only the removed tests use, are removed; the two comment lines above `_COVERED_ENUM_ROSTER` become exactly the one line ``#: The three `Failure` enums that ticket 22 classifies.``;
   - the docstring of `GuidanceTransportTests` becomes exactly `"""The text needs no escaping in a JSON literal: ASCII, with no quote, apostrophe or backslash."""`.
   - After items 4 and 5, `git grep -n -e install.ps1 -e johnny-install -e INSTALL_SCRIPT -e INSTALL_WRAPPER -e PowerShell -e _PS_ -e _CMD_CODE -- library/local_orchestration/refusal_guidance.py tests/test_refusal_guidance.py` prints nothing.
6. **`tests/test_runtime_dependency_lock.py`** loses the class `PytestRuntimeLockExclusionTests`. In the module docstring, "This module locks the division of labor between the two dependency files:" becomes exactly "This module locks the pytest declaration:", and the third bullet, which begins "``requirements-runtime.lock`` (the lock for the shipped bundle)", is removed. The first line of the module docstring becomes exactly `"""Pins the pytest dev-dependency declaration.`. In `test_pin_capture_is_an_exact_token_not_a_prefix_match`, the line `        assert declaration is not None` is added directly above `        self.assertNotEqual(declaration[1], "9.1.1")`; nothing else in that test changes. Imports left unused are removed.
7. **`requirements-dev.txt`**: the three comment lines that begin `# - pytest is the pinned dev-time test runner.` become exactly the one line `# - pytest is the pinned dev-time test runner. See governance ticket 13.` No requirement line changes.
8. **`tests/test_plugin_payload_boundary.py`** loses `_LEVEL_TWO_MANIFEST`, `_read_level_two_tree_roots` and the whole class `ManifestIndependenceTests` (its three tests). The module docstring loses the paragraph that begins "This declaration is intentionally *independent data* from" and one of the blank lines around it; the rest of the docstring does not change. The assertions that Level 2 files and `.codex-plugin` are absent from the payload stay.
9. **`ci/registered-failures.json`** loses exactly four Linux rows: the three of `tests/test_one_click_installer.py` and `tests/test_refusal_guidance.py::InstallScriptTests::test_a_real_refusal_keeps_status_and_code_where_they_were`. No other row changes; the row that becomes the last of `linux` (`tests/test_metadata_runtime_and_guarded_git.py::MetadataRuntimeAndGuardedGitTests::test_d7_persistence_is_metadata_only_and_repositories_are_unchanged`) loses the comma after its closing brace, and the file stays valid JSON with its indentation unchanged.
10. **`ci/README.md`**, section "Registered counts": "Windows runner 5 rows, Linux runner 189 rows." becomes exactly "Windows runner 1 row, Linux runner 181 rows. Ticket 78 removed 4 Linux rows with the deleted Level 2 tests (`test_one_click_installer` 3, `test_refusal_guidance::InstallScriptTests` 1). The figures that stood here before, 5 and 189, had not been updated after later tickets removed rows; at ticket 78's baseline the file held 1 Windows and 185 Linux rows." The rest of the section does not change. In section "Windows runner failures that do not fail on the host", "(the first four of those test files were deleted by ticket 66)" becomes exactly "(the first four of those test files were deleted by ticket 66, the fifth by ticket 78)", and the sentence that begins "The 39th, `test_plugin_distribution_bundle.py::" becomes exactly "The 39th, a test of the bundle builder, failed on the runner only because the test spelt its patched path from the unresolved short temp name while the builder walks the resolved root; ticket 63 fixed the fixture, and ticket 78 deleted the test with the builder."
11. **`modules/tickets/plugin-distribution/README.md`**: the rows of tickets 14 and 15 are removed from the table, and the sentence that begins "Ticket 15 is a Senior-controlled verification gate" is removed. Directly below the table, with one blank line on each side, this line is added exactly: "Tickets 14 and 15 were deleted on 2026-12-01 by workflow-governance ticket 78 (owner decision in `REQ-20261103-043`); they were never dispatched."
12. **`doc/HARNESS-CHANGELOG.md`**: directly below the last row of the first table, the row in the fenced block below is added exactly:

    ```text
    | 2026-12-01 | The Level 2 live-install chain was retired: the 0.4.x installer, its runtime modules and their tests, and the stale `.codex-plugin/plugin.json` were deleted; an installed 0.4.x copy still removes itself as README section 6 says (ticket 78) | `REQ-20261103-043`, owner decisions 2026-11-19 "A" and 2026-12-01 | `modules/tickets/workflow-governance/78-retire-level2-live-install.md` |
    ```

**Not in this ticket:** the older installer line loaded by `library/local_orchestration/__init__.py` (ticket 78b); the specs, contexts and ADR that describe Level 2 (a later documents-only ticket); the README sentence that names `live_uninstall_composition.py`, which describes the installed copy and is in the published package.

## 實作範圍、依賴與 ticket elements

### 角色指派（必填）

- 流程／Grill／ticket owner：control plane.
- implementation owner：`implementation-standard` seat in `.worktrees/78-level2`.
- reviewer：`ticket-review` seat in `.worktrees/78-level2-review`.
- **Owner override record**：N/A.
- `ImplementationHandoff`：this ticket; ticket 66 (the live CLI keeps status and uninstall), ticket 71 (the payload allowlist), ticket 77 (the `level2` acceptance step).
- `ImplementationReturn`：`COMPLETED → ACTION_COMPLETED`／`BLOCKED → HALT`／`CHANGE_DETECTED → REQUIREMENT_CHANGED → Grill`。A kept file outside the boundary that imports or reads a deleted path is a `CHANGE_DETECTED` return naming the file and line; so is a test whose purpose cannot be kept with the replacement this ticket names.

### 前端組合與依賴注入

**N/A reason**：deletions, two Python modules, tests and records; no UI boundary.

- element 路徑：不適用
- 實際原始碼路徑：the paths in the boundary block
- 公開契約／資料模型：`JohnnyRootLayout` unchanged; `refusal_guidance` loses the five exported names item 4 lists.

## TDD 設計

1. 正常行為：
   - `python -c "import library.local_orchestration; import library.local_orchestration.johnny_root_layout; import library.local_orchestration.refusal_guidance"` exits 0.
   - The tests of the three gates (`tests/test_document_mutation_gate.py`, `tests/test_control_plane_mutation.py`, `tests/test_ticket_status_publish.py`), `tests/test_live_install_root.py`, `tests/test_refusal_guidance.py`, `tests/test_runtime_dependency_lock.py` and `tests/test_plugin_payload_boundary.py` pass, apart from registered rows.
   - `audit_classification` on the candidate tree returns a complete audit.
2. 規則違反／輸入錯誤, each turning a named test red, then restored:
   - the string `"install.ps1"` added to `COVERED_SURFACES` (the surface is unreadable, so the audit is incomplete) → `test_this_repository_is_complete_on_every_covered_surface` and `test_every_covered_surface_has_at_least_one_entry`;
   - one of the four removed roster entries put back in `_UNCOVERED_ROSTER` → `test_every_failure_enum_in_the_library_is_covered_or_uncovered`;
   - the `antigravity_registration.py` entry removed from `_UNCOVERED_ROSTER` → `test_every_failure_enum_in_the_library_is_covered_or_uncovered`;
   - one `GUIDANCE` entry of the document gate removed (the audit reports the code unclassified) → `test_this_repository_is_complete_on_every_covered_surface` and `DecisionLogicIsUnchangedTests.test_every_member_of_both_gates_is_classified`;
   - in `audit_classification`, a covered surface whose members are `None` treated as a surface with no codes (`actual = ()` in place of the `unreadable.append` branch): item 5's unreadable-surface test turns red.
3. 外部失敗／fail-closed：with an empty `library/`, the audit is `INCOMPLETE` and names both gate surfaces as unreadable (item 5's test); an unreadable surface is never counted as one with no codes.
4. 回歸保護：
   - the publication route: `python -m library.local_orchestration.plugin_publication --repo . --manifest .claude-plugin/plugin.json --marketplace .claude-plugin/marketplace.json --ref refs/heads/publication-0.5.0 --verify-only` exits 0 and prints the same `verified <sha>` line as at the baseline;
   - `tests/test_acceptance_lifecycle.py`, `tests/test_plugin_publication.py`, `tests/test_governance_consistency.py` and `tests/test_wayfinder_gap.py` pass, apart from registered rows;
   - the full suite on the host shows no new failure against the baseline's full run.

### 適用的缺陷類別

| # | 類別 | 是否適用 | 本工單的必要案例 |
| --- | --- | --- | --- |
| 1 | 路徑前綴誤匹配 | 否 | no path matching changes; `JohnnyRootLayout` unchanged |
| 2 | null／空字串／陣列 | 是 | an empty `library/` in the unreadable-surface test (TDD 3) |
| 3 | 權限繞過 | 否 | no gate verdict changes; the three gates are forbidden paths |
| 4 | Token 格式與比較 | 否 | no token or digest comparison changes |
| 5 | 錯誤碼是否一致 | 是 | every remaining refusal code keeps its category and guidance byte for byte |
| 6 | 例外是否會拋出 | 是 | an unreadable covered surface is reported, never raised (TDD 3) |

## 完成定義與證據

- `python -m pytest` over the test files TDD 1 and 4 name exits 0 on the host apart from registered rows; `mypy --strict` on `johnny_root_layout.py`, `refusal_guidance.py` and the four changed test files exits 0.
- **D1**: `git diff --name-status <baseline> <candidate>` lists exactly the forty `D` lines of the boundary block and `M` lines only for the `modify` paths; no `A` line.
- **A1**: in `git diff <baseline> <candidate> -- library/local_orchestration/johnny_root_layout.py`, no changed line lies inside `class JohnnyRootLayout` or among the module constants.
- **R1**: for each of the sixteen deleted module stems under `library/local_orchestration/` (the `delete` lines from `bootstrap_install` to `johnny_router_contracts`), `git grep -n -w <stem> -- . ':!doc' ':!modules'` at the candidate prints only: `README.md` for `live_uninstall_composition` (the installed-copy sentence of section 6), and `library/local_orchestration/johnny_root_layout.py` for `johnny_router_entry` (the `runtime_entry` property). Any other line is a `CHANGE_DETECTED` return.
- **G1**: the `git grep` of item 5 prints nothing.
- **V1**: the command of TDD 4's first bullet at the candidate, exit 0, with its output beside the baseline's.
- **反向突變證據**: every case of TDD 2, each restored after it turns a named test red.
- **CI evidence**: one run on a commit of this branch with both jobs `success`; `ci/check_registered_failures.py` reports no `REGISTERED_NOT_FAILING`.
- **Receipt**: R4-7 cells, passing P9 and E1 (E1 runs last).

## 正式環境移植 SOP

- None. Nothing is published; the publication commit and the marketplace pin do not change. After integration the control plane opens ticket 78b (the older installer line) under T22 by hand: it lists the tickets that own those modules and the settled decisions before writing it.

## 完成回寫

- 實際檔案：`<paths>`
- commit：`<SHA>`
- WorkProgress：不適用
