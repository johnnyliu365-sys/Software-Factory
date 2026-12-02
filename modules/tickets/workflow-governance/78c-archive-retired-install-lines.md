# 78c｜Archive the retired install lines: two SPECs archived, four ADRs and twenty records superseded, four stale state rows corrected, the contexts marked historical, and the retired-name sweep taught the deleted modules

| 欄位 | 內容 |
| --- | --- |
| 對應規格 ID | `SPEC-AI-WORKFLOW-WORKFLOW-GOVERNANCE-20260805-01KZ6T8V2R4Y6B8D0F2H4J6M8P`（REQ-20261103-043, owner decisions 2026-12-01 "三題都選 A" (question 3) and "A", "A", "A"; SPEC archive rule of `skills/johnny-project-takeover/references/requirement-lineage.md`, section "SPEC archive"） |
| 規格撰寫 AI | control plane |
| 第一步排查起點 | `doc/context/workflow-governance/main.md` |
| PRD 索引 | `PRD-20261103-043` |
| 需求變更 | `CHG-20261103-043` |
| Sealed Context binding | 不適用 |
| Agent Context binding | ticket revision02 / receipt under `.worktrees/78c-archive-out/` / owner implementation seat / worktree `.worktrees/78c-archive` / branch `cp/wave3-78c-archive` / baseline the `cp/wave3` commit named in the dispatch |
| 實作語言 | Markdown for the documents and records; Python 3.11 for the test change（CONTEXT.md Implementation language） |
| Closure revision | 不適用 |
| Strict checker | `mypy --strict --python-version 3.11` (mypy 2.3.0) on `tests/test_governance_consistency.py` |
| Profile / resource | the dispatch's `profile:` line (`doc/runbooks/dispatch-model-profile.md`) |
| XSS classification | 不適用：no browser, WebView or DOM input |
| 狀態 | `REVIEW_APPROVED`; dispatch=sha256:7290bbe641f7a2e55f93ee72c1dc0f89f0e8b5f74617900a5bea367ccf8322b8 (`doc/handoffs/2026/workflow-governance/dispatch/JAS-78c-1.yaml`)（revision02 dispatched after the owner confirmed the read-back, "派", 2026-12-02） |
| 共同基準 | the `cp/wave3` commit named in the dispatch |
| 實作者 | `implementation-standard` seat, worktree `.worktrees/78c-archive` |
| 審閱者 | `ticket-review` seat, worktree `.worktrees/78c-archive-review` |
| 責任邊界 | the two SPEC moves (each a `delete` plus a `create`); the 44 files of the `modify` lines: the SPEC archive index and the active SPEC index, four ADRs and the ADR index, twenty-four ticket leaves and three ticket registries, two context indexes, `CONTEXT.md`, `ProjectSchedule.md`, four active requirement leaves, `ci/README.md` and `tests/test_governance_consistency.py` |
| 禁止修改 | `AGENTS.md`, `Workflow.md`, `CodeReview.md`, `README.md`, `skills/`, `commands/`, `template/`, `hooks/`, `.claude-plugin/`, `ci/acceptance/`, `ci/registered-failures.json`, `.github/`, `library/`, every context file itself, `doc/reviews/`, `doc/handoffs/`, and the other paths of the `forbid` lines |
| 環境 | `LOCAL` and GitHub Actions on the development repository; nothing is pushed to the publication repository |

## 邊界宣告（機器可讀，整合前由閘門讀取）

A move is declared as ticket 68 declared its `git mv`s: the old path on a `delete` line. Unlike ticket 68, which granted the whole `doc/archive/specs/` directory, the new path is on its own exact `create` line.

```johnny-boundary
modify = CONTEXT.md
modify = ProjectSchedule.md
modify = ci/README.md
modify = doc/adr/ADR-20260811-004-safe-codex-compensation-boundary.md
modify = doc/adr/ADR-20260812-005-codex-registration-transaction-boundary.md
modify = doc/adr/ADR-20260812-006-version-one-staging-and-package-convergence.md
modify = doc/adr/ADR-20260905-038-msix-delivery-boundary.md
modify = doc/adr/README.md
modify = doc/archive/specs/2026/README.md
modify = doc/context/README.md
modify = doc/context/local-orchestration-installer/README.md
modify = doc/requirements/active/2026/distribution/REQ-20260802-004.md
modify = doc/requirements/active/2026/local-installer/REQ-20260808-011.md
modify = doc/requirements/active/2026/local-installer/REQ-20260905-050.md
modify = doc/requirements/active/2026/workflow-governance/REQ-20261103-043.md
modify = modules/spec/README.md
modify = modules/tickets/live-install-binding/README.md
modify = modules/tickets/local-orchestration-installer/04a-payload-manifest-contract.md
modify = modules/tickets/local-orchestration-installer/04c-version-one-candidate-freeze.md
modify = modules/tickets/local-orchestration-installer/04d-staging-warm-backup.md
modify = modules/tickets/local-orchestration-installer/04e-disposable-windows-environment-qualification.md
modify = modules/tickets/local-orchestration-installer/04f-windows-release-build.md
modify = modules/tickets/local-orchestration-installer/04g-disposable-windows-install-verification.md
modify = modules/tickets/local-orchestration-installer/04h-disposable-windows-uninstall-verification.md
modify = modules/tickets/local-orchestration-installer/04i-version-one-artifact-freeze.md
modify = modules/tickets/local-orchestration-installer/05b4b2b-codex-registration-forward-composition.md
modify = modules/tickets/local-orchestration-installer/05c2c3-codex-oracle-marketplace-source-truth.md
modify = modules/tickets/local-orchestration-installer/06g0-restricted-session-transport-proof.md
modify = modules/tickets/local-orchestration-installer/06g1-reviewer-gateway-authority.md
modify = modules/tickets/local-orchestration-installer/06g2-restricted-profile-gateway-lifecycle.md
modify = modules/tickets/local-orchestration-installer/06g3-reviewer-gateway-composition.md
modify = modules/tickets/local-orchestration-installer/06g4-role-isolation-acceptance.md
modify = modules/tickets/local-orchestration-installer/README.md
modify = modules/tickets/local-orchestration-installer/cap-msix-01-package-lifecycle-primitives.md
modify = modules/tickets/local-orchestration-installer/cap-msix-02-build-input-qualification.md
modify = modules/tickets/local-orchestration-installer/env-msix-01-disposable-hyper-v.md
modify = modules/tickets/local-orchestration-installer/env-msix-02-temporary-evaluation-activation.md
modify = modules/tickets/local-orchestration-installer/env-msix-03-sdk-archive-verification.md
modify = modules/tickets/local-orchestration-installer/env-msix-04-sdk-native-qualification.md
modify = modules/tickets/local-orchestration-installer/env-msix-05-clean-python-packaging.md
modify = modules/tickets/plugin-distribution/README.md
modify = modules/tickets/workflow-governance/06-mklink-output-decoded-as-utf8.md
modify = modules/tickets/workflow-governance/09-junction-helper-decodes-as-utf8.md
modify = tests/test_governance_consistency.py
create = doc/archive/specs/2026/plugin-distribution.md
create = doc/archive/specs/2026/local-orchestration-installer.md
delete = modules/spec/plugin-distribution.md
delete = modules/spec/local-orchestration-installer.md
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
forbid = ci/registered-failures.json
forbid = .github/
forbid = library/
forbid = doc/reviews/
forbid = doc/handoffs/
forbid = doc/runbooks/
forbid = doc/archive/requirements/
forbid = doc/HARNESS-CHANGELOG.md
forbid = doc/context/*/main.md
forbid = doc/context/local-orchestration-installer/msix.md
forbid = modules/spec/workflow-governance.md
forbid = modules/tickets/TEMPLATE.md
forbid = tests/test_plugin_payload_boundary.py
```

## 使用者拍板與可觀察結果

Process tier: strict.

The tier is strict because the ticket archives two SPECs under the SPEC archive rule and edits `tests/test_governance_consistency.py`, a test that pins a governance rule.

**The decisions** are quoted in `REQ-20261103-043`:

- row "Owner decisions 2026-12-01 (scope of ticket 78 after the inventory, "三題都選 A")", question 3, "A（建議）：另開一張只改文件的票，照票 68 的做法封存" (after 78b): the specs and contexts that still describe the retired lines are archived by a documents-only ticket, by ticket 68's method. This is that ticket.
- row "Owner decision 2026-12-01 (ticket 78b: five unfinished tickets whose code it deletes become SUPERSEDED, "A")", with its two same-day corrections: 78b did not touch 05B4B2B, 05C2C3 or workflow-governance 06 and 09, and "the stale State rows go to the later documents-only ticket".
- row "Owner decisions 2026-12-01 (scope of the documents-only archive ticket after 78b, "A", "A", "A")": (1) "A（建議）：一起退役": the MSIX line is retired with the rest, its SPEC revision archived, ADR-038 and ADR-006 marked `SUPERSEDED`, its tickets marked `SUPERSEDED`, `REQ-20260905-050` listed for a later archive, no file deleted; (2) "A（建議）：標 SUPERSEDED": 06G0 to 06G4; (3) "A（建議）：原位加註記": the contexts stay in place, marked `HISTORICAL` in the context indexes with the note that tickets 78 and 78b deleted the code, with no rule change and no payload change. The inventory of that row also names ADR-004 and ADR-005 (they decide only about deleted code), the four stale table state rows, the stale section "Linux runner" of `ci/README.md` and the seven MSIX capability and environment records.
- carried findings: S78R-14 (`doc/reviews/workflow-governance/78-retire-level2-live-install-ticket-review.md`) and S78bR-03 (`78b-retire-older-installer-line-ticket-review.md`), the stale sentences of `ci/README.md` section "Linux runner"; S78b-02 (`78b-retire-older-installer-line-code-review.md`, disposition "Carried to the documents-only archive ticket, which adds those names to the retired list"); the term also names the fifteen modules ticket 78 deleted (all but `live_uninstall_composition`), the same gap for the Level 2 line, added by the control plane under the same disposition.

**What the inventory found** (read-only, at `bcbf085b`): nothing active needs either SPEC. The plugin-distribution SPEC specifies the Codex ZIP bundle, the Level 2 install and the event runner, whose code tickets 65, 66 and 78 deleted. The installer SPEC (revision 04, the MSIX refreeze) specifies the older installer line, whose code ticket 78b deleted, and an MSIX package that was never built; every ticket of its MSIX slices is `PLANNED`, `BLOCKED` or a capability or environment record, and none is dispatched. No test and no file of the published payload (`.claude-plugin/plugin.json`, `payload`) names either SPEC path, and neither path is in the exact-equality map `_REFERENCES_OUTSIDE_PAYLOAD` of `tests/test_plugin_payload_boundary.py`, whose `doc/archive/specs/README.md` entry this ticket does not change. Every active reference to the two paths is in item 10, 6, 4 or 3 below; the other references are historical records (review records, tickets, handoffs, the feature Context files), which keep their path by the SPEC archive rule.

**What the owner will see after this ticket:**

- `modules/spec/` no longer holds the two SPECs; `doc/archive/specs/2026/` holds them byte for byte, indexed as `ARCH-SPEC-20261201-001` and `-002`, and `modules/spec/README.md` lists only those IDs and links.
- ADR-004, 005, 006 and 038 read `SUPERSEDED`, in the files and in the ADR index; their decision text is unchanged.
- The thirteen never-dispatched MSIX and 06G tickets and the seven MSIX records read `SUPERSEDED`, each with the state it had; 05B4B2B and 05C2C3 read `COMPLETE / APPROVED / INTEGRATED` and workflow-governance 06 and 09 read `INTEGRATED`, as their own records say.
- The two installer contexts and the plugin-distribution context read `HISTORICAL` in the context indexes; the context files themselves are unchanged.
- The three ticket registries of the retired lines open or close with one line saying the code was deleted and the leaves are history.
- `ci/README.md` describes the registry as it is: 3 Linux rows and 1 Windows row, all environment failures.
- A README of the swept set that names a module deleted by ticket 78 or 78b, or one of the five staging packages of 78b, turns `tests/test_governance_consistency.py` red.

Each edit below gives the old text, which occurs exactly once in each file it names, and the new text that replaces it exactly. Blocks are `text` blocks; a block ends with its last character, and the line end after it is the file's own.

### 1. The two SPECs move to the SPEC archive, unchanged

`git mv modules/spec/plugin-distribution.md doc/archive/specs/2026/plugin-distribution.md` and `git mv modules/spec/local-orchestration-installer.md doc/archive/specs/2026/local-orchestration-installer.md`. The content of both is not edited: each archived file is byte-identical to its source blob (`bc895ad2dc3638f5d8267e54ac63899bc7935765:modules/spec/plugin-distribution.md` is blob `c583845e2775e4d33a67da13c4cb03689591c226`, `bc895ad2dc3638f5d8267e54ac63899bc7935765:modules/spec/local-orchestration-installer.md` is blob `cce38e74eae09884dbc682fac97300e281f2a0ef`). Both already open with the precedence note (line 3, ``> Precedence note (`CHG-20261103-043`): …``), which `note_defects` requires of an archived SPEC, so neither needs one added.

### 2. `doc/archive/specs/2026/README.md` gains two rows, each with all seven fields

Directly below the row of `ARCH-SPEC-20261118-007`, two rows are added. The archive IDs are the first two of 2026-12-01; no ID of that date exists. The historical source is the last commit with each SPEC at its active path, as the SPEC archive rule defines it: the baseline, written `<B>` below, the full 40-hex SHA of the `cp/wave3` commit named in the dispatch (ticket 68 used its dispatch base, `96f095a9`). The SPEC blob at `<B>` is the blob of item 1. X1 applies Edit 2.1 with `<B>` replaced by that SHA.

**Edit 2.1** · `doc/archive/specs/2026/README.md`: the first block, once in the file, becomes exactly the second block.

```text
| `ARCH-SPEC-20261118-007` | [`context-load-telemetry.md`](context-load-telemetry.md) | `SPEC-AI-WORKFLOW-CONTEXT-LOAD-TELEMETRY-20260803-01KZ5E7F9G1H3J5K7M9N1P3Q5R` | Revision 11 (`REVIEWER_DECOMPOSITION_AUTHORIZED`) | the router library that this SPEC specifies was retired by tickets 65 and 66 (owner decision 2026-11-18 "1A") | none | `96f095a900bf8b6efc554816461dfb1180a7f764:modules/spec/context-load-telemetry.md` |
```

```text
| `ARCH-SPEC-20261118-007` | [`context-load-telemetry.md`](context-load-telemetry.md) | `SPEC-AI-WORKFLOW-CONTEXT-LOAD-TELEMETRY-20260803-01KZ5E7F9G1H3J5K7M9N1P3Q5R` | Revision 11 (`REVIEWER_DECOMPOSITION_AUTHORIZED`) | the router library that this SPEC specifies was retired by tickets 65 and 66 (owner decision 2026-11-18 "1A") | none | `96f095a900bf8b6efc554816461dfb1180a7f764:modules/spec/context-load-telemetry.md` |
| `ARCH-SPEC-20261201-001` | [`plugin-distribution.md`](plugin-distribution.md) | `SPEC-AI-WORKFLOW-PLUGIN-DISTRIBUTION-20260802-01KZ3N5P7R9T1V3X5Z7B9D1F3H` | Revision 02 (`APPROVED_REVISION_02 / IMPLEMENTATION_PENDING`; amended 2026-11-03 by `CHG-20261103-043`) | the Codex plugin bundle, install and runtime that this SPEC specifies were deleted by workflow-governance tickets 65, 66 and 78 (owner decision 2026-12-01 "三題都選 A", question 3, in `REQ-20261103-043`) | none | `<B>:modules/spec/plugin-distribution.md` |
| `ARCH-SPEC-20261201-002` | [`local-orchestration-installer.md`](local-orchestration-installer.md) | `SPEC-AI-WORKFLOW-LOCAL-ORCHESTRATION-INSTALLER-20260808-01KZ8L0C2E4G6J8M0P2R4T6V8X` | Revision 04 (`APPROVED / BOUNDED_TICKETING_AUTHORIZED`) | the older installer line that this SPEC specifies was deleted by workflow-governance ticket 78b, and its MSIX revision was retired (owner decisions 2026-12-01 "A", "A", "A", question 1, in `REQ-20261103-043`) | none | `<B>:modules/spec/local-orchestration-installer.md` |
```

### 3. `modules/spec/README.md` keeps only the archive IDs and links

The row of the installer SPEC leaves the table 獨立規格 (the plugin-distribution SPEC has no row there), and the table 已歸檔 SPEC gains one row per archived SPEC.

**Edit 3.1** · `modules/spec/README.md` (the installer row is deleted): the first block, once in the file, becomes exactly the second block.

```text
| Environment capability bootstrap | [`environment-capability-bootstrap.md`](environment-capability-bootstrap.md) | `APPROVED / REVIEWER_DECOMPOSITION_AUTHORIZED`；reviewer 可拆票／開票，仍不得自行 dispatch、安裝工具或執行外部 effect。 |
| Local orchestration installer | [`local-orchestration-installer.md`](local-orchestration-installer.md), revision `04`, SHA-256 `c2af8d8b3a10418a1450ef44eaf3ee89c6494311ceb68f543a4ef7e0e75de0af` | `APPROVED / BOUNDED_TICKETING_AUTHORIZED` |
```

```text
| Environment capability bootstrap | [`environment-capability-bootstrap.md`](environment-capability-bootstrap.md) | `APPROVED / REVIEWER_DECOMPOSITION_AUTHORIZED`；reviewer 可拆票／開票，仍不得自行 dispatch、安裝工具或執行外部 effect。 |
```

**Edit 3.2** · `modules/spec/README.md`: the first block, once in the file, becomes exactly the second block.

```text
| `ARCH-SPEC-20261118-007` | [`doc/archive/specs/2026/context-load-telemetry.md`](../../doc/archive/specs/2026/context-load-telemetry.md) |
```

```text
| `ARCH-SPEC-20261118-007` | [`doc/archive/specs/2026/context-load-telemetry.md`](../../doc/archive/specs/2026/context-load-telemetry.md) |
| `ARCH-SPEC-20261201-001` | [`doc/archive/specs/2026/plugin-distribution.md`](../../doc/archive/specs/2026/plugin-distribution.md) |
| `ARCH-SPEC-20261201-002` | [`doc/archive/specs/2026/local-orchestration-installer.md`](../../doc/archive/specs/2026/local-orchestration-installer.md) |
```

### 4. Four ADRs are marked `SUPERSEDED` in place

Ticket 68's form: the status line keeps the previous status in brackets and a `Superseded by` line follows; the decision text is not changed. ADR-007 and every other ADR are not touched. In ADR-038 the `Context / SPEC` metadata row also repoints its SPEC link to the archive path, as ticket 68 did in ADR-016.

**Edit 4.1** · `doc/adr/ADR-20260811-004-safe-codex-compensation-boundary.md`: the first block, once in the file, becomes exactly the second block.

```text
- Status: `ACCEPTED`
```

```text
- Status: `SUPERSEDED` (previous status: `ACCEPTED`)
- Superseded by: `REQ-20261103-043` (owner decisions 2026-12-01 "三題都選 A", question 3, archived by ticket 68's method). The compensation code that this decision governs was deleted by workflow-governance ticket 78b. Its SPEC was archived as `ARCH-SPEC-20261201-002` by workflow-governance ticket 78c. The decision text is unchanged.
```

**Edit 4.2** · `doc/adr/ADR-20260812-005-codex-registration-transaction-boundary.md`: the first block, once in the file, becomes exactly the second block.

```text
- Status: `ACCEPTED`
```

```text
- Status: `SUPERSEDED` (previous status: `ACCEPTED`)
- Superseded by: `REQ-20261103-043` (owner decisions 2026-12-01 "三題都選 A", question 3, archived by ticket 68's method). The registration transaction code that this decision governs was deleted by workflow-governance ticket 78b. Its SPEC was archived as `ARCH-SPEC-20261201-002` by workflow-governance ticket 78c. The decision text is unchanged.
```

**Edit 4.3** · `doc/adr/ADR-20260812-006-version-one-staging-and-package-convergence.md`: the first block, once in the file, becomes exactly the second block.

```text
- Status: `ACCEPTED`
```

```text
- Status: `SUPERSEDED` (previous status: `ACCEPTED`)
- Superseded by: `REQ-20261103-043` (owner decisions 2026-12-01 "A", "A", "A"). The version-one Windows package line that this decision governs was retired with the MSIX line. Its SPEC was archived as `ARCH-SPEC-20261201-002` by workflow-governance ticket 78c. The decision text is unchanged.
```

**Edit 4.4** · `doc/adr/ADR-20260905-038-msix-delivery-boundary.md`: the first block, once in the file, becomes exactly the second block.

```text
| Status | `ACCEPTED / JOHNNY_COMPLETE_REMOVAL / CAPABILITY_FIRST` |
```

```text
| Status | `SUPERSEDED` (previous status: `ACCEPTED / JOHNNY_COMPLETE_REMOVAL / CAPABILITY_FIRST`) |
| Superseded by | `REQ-20261103-043` (owner decisions 2026-12-01 "A", "A", "A"). The MSIX line that this decision governs was retired. Its SPEC was archived as `ARCH-SPEC-20261201-002` by workflow-governance ticket 78c. The decision text is unchanged. |
```

**Edit 4.5** · `doc/adr/ADR-20260905-038-msix-delivery-boundary.md`: the first block, once in the file, becomes exactly the second block.

```text
| Context / SPEC | [MSIX draft](../context/local-orchestration-installer/msix.md) / [installer SPEC](../../modules/spec/local-orchestration-installer.md) |
```

```text
| Context / SPEC | [MSIX draft](../context/local-orchestration-installer/msix.md) / [installer SPEC](../archive/specs/2026/local-orchestration-installer.md) (`ARCH-SPEC-20261201-002`) |
```

**Edit 4.6** · `doc/adr/README.md`: the first block, once in the file, becomes exactly the second block.

```text
| [ADR-20260811-004-safe-codex-compensation-boundary.md](ADR-20260811-004-safe-codex-compensation-boundary.md) | `ACCEPTED` | 將任意 callable 邊界收斂為零副作用 capability、純 reducer 與薄 composition。 |
```

```text
| [ADR-20260811-004-safe-codex-compensation-boundary.md](ADR-20260811-004-safe-codex-compensation-boundary.md) | `SUPERSEDED` | 將任意 callable 邊界收斂為零副作用 capability、純 reducer 與薄 composition。 |
```

**Edit 4.7** · `doc/adr/README.md`: the first block, once in the file, becomes exactly the second block.

```text
| [ADR-20260812-005-codex-registration-transaction-boundary.md](ADR-20260812-005-codex-registration-transaction-boundary.md) | `ACCEPTED` | 將 process-local 一次性交易 authority、forward effects、settlement 與 disposable lifecycle acceptance 分開驗收。 |
```

```text
| [ADR-20260812-005-codex-registration-transaction-boundary.md](ADR-20260812-005-codex-registration-transaction-boundary.md) | `SUPERSEDED` | 將 process-local 一次性交易 authority、forward effects、settlement 與 disposable lifecycle acceptance 分開驗收。 |
```

**Edit 4.8** · `doc/adr/README.md`: the first block, once in the file, becomes exactly the second block.

```text
| [ADR-20260812-006-version-one-staging-and-package-convergence.md](ADR-20260812-006-version-one-staging-and-package-convergence.md) | `ACCEPTED` | 以遠端 staging 溫備、串行小工單與不可變 evidence record 收斂第一版打包／系統整合。 |
```

```text
| [ADR-20260812-006-version-one-staging-and-package-convergence.md](ADR-20260812-006-version-one-staging-and-package-convergence.md) | `SUPERSEDED` | 以遠端 staging 溫備、串行小工單與不可變 evidence record 收斂第一版打包／系統整合。 |
```

**Edit 4.9** · `doc/adr/README.md`: the first block, once in the file, becomes exactly the second block.

```text
| [ADR-20260905-038-msix-delivery-boundary.md](ADR-20260905-038-msix-delivery-boundary.md) | `ACCEPTED / JOHNNY_COMPLETE_REMOVAL / CAPABILITY_FIRST` | MSIX 取代 Inno；owner 已接受 Johnny 一鍵完整移除與直接 Windows 移除的較窄保證，先證明實際 package lifecycle 能力。 |
```

```text
| [ADR-20260905-038-msix-delivery-boundary.md](ADR-20260905-038-msix-delivery-boundary.md) | `SUPERSEDED` | MSIX 取代 Inno；owner 已接受 Johnny 一鍵完整移除與直接 Windows 移除的較窄保證，先證明實際 package lifecycle 能力。 |
```

**Edit 4.10** · `doc/adr/README.md`: the first block, once in the file, becomes exactly the second block.

```text
`SUPERSEDED` 的 ADR 留在原處、決策內文不變；取代依據為 `REQ-20261103-043`（owner 2026-11-18 決定「3A 4A」）與 workflow-governance Revision 04。
```

```text
`SUPERSEDED` 的 ADR 留在原處、決策內文不變。ADR-001、002、003、010、011、012、014、016、029 的取代依據為 `REQ-20261103-043`（owner 2026-11-18 決定「3A 4A」）與 workflow-governance Revision 04；ADR-004、005 的取代依據為 `REQ-20261103-043`（owner 2026-12-01 決定「三題都選 A」第 3 題，照票 68 的做法封存）：其程式已由 workflow-governance ticket 78b 刪除；ADR-006、038 的取代依據為 `REQ-20261103-043`（owner 2026-12-01 決定「A」「A」「A」第 1 題）：MSIX 線已退役。四者的規格已由 ticket 78c 歸檔為 `ARCH-SPEC-20261201-002`。
```

### 5. Twenty state rows become `SUPERSEDED`

Each leaf changes only its state row; no other line of these files changes. The first block is once in each of the files named with it.

**Edit 5.1** · `modules/tickets/local-orchestration-installer/04a-payload-manifest-contract.md`, `modules/tickets/local-orchestration-installer/04c-version-one-candidate-freeze.md`, `modules/tickets/local-orchestration-installer/04d-staging-warm-backup.md`, `modules/tickets/local-orchestration-installer/04e-disposable-windows-environment-qualification.md`, `modules/tickets/local-orchestration-installer/04f-windows-release-build.md`, `modules/tickets/local-orchestration-installer/04g-disposable-windows-install-verification.md`, `modules/tickets/local-orchestration-installer/04h-disposable-windows-uninstall-verification.md`, `modules/tickets/local-orchestration-installer/04i-version-one-artifact-freeze.md`: the first block, once in each file, becomes exactly the second block.

```text
| State | `PLANNED / DEPENDENCY_WAIT / NOT_DISPATCHED` |
```

```text
| State | `SUPERSEDED` (was `PLANNED / DEPENDENCY_WAIT / NOT_DISPATCHED`; the MSIX line was retired, owner decision 2026-12-01 in `REQ-20261103-043`) |
```

**Edit 5.2** · `modules/tickets/local-orchestration-installer/06g0-restricted-session-transport-proof.md`, `modules/tickets/local-orchestration-installer/06g1-reviewer-gateway-authority.md`, `modules/tickets/local-orchestration-installer/06g2-restricted-profile-gateway-lifecycle.md`, `modules/tickets/local-orchestration-installer/06g3-reviewer-gateway-composition.md`, `modules/tickets/local-orchestration-installer/06g4-role-isolation-acceptance.md`: the first block, once in each file, becomes exactly the second block.

```text
| State | `PLANNED / DEPENDENCY_WAIT / NOT_DISPATCHED` |
```

```text
| State | `SUPERSEDED` (was `PLANNED / DEPENDENCY_WAIT / NOT_DISPATCHED`; it depends on 06G0P, which workflow-governance ticket 78b marked `SUPERSEDED`, and the role-probe code it changes was deleted by ticket 78b, owner decision 2026-12-01 in `REQ-20261103-043`) |
```

**Edit 5.3** · `modules/tickets/local-orchestration-installer/cap-msix-01-package-lifecycle-primitives.md`: the first block, once in the file, becomes exactly the second block.

```text
| State / closure | `RESEARCH_COMPLETE / FINDINGS_REVIEWED / LIFECYCLE_UNPROVED` / `CLOSURE-CAP-MSIX-01`, revision 01 (unchanged questions) |
```

```text
| State / closure | `SUPERSEDED` (was `RESEARCH_COMPLETE / FINDINGS_REVIEWED / LIFECYCLE_UNPROVED`; the MSIX line was retired, owner decision 2026-12-01 in `REQ-20261103-043`) / `CLOSURE-CAP-MSIX-01`, revision 01 (unchanged questions) |
```

**Edit 5.4** · `modules/tickets/local-orchestration-installer/cap-msix-02-build-input-qualification.md`: the first block, once in the file, becomes exactly the second block.

```text
| State / closure | `RESEARCH_COMPLETE / METADATA_PINNED / BUILD_UNPROVED` / `CLOSURE-CAP-MSIX-02`, revision 01 (unchanged) |
```

```text
| State / closure | `SUPERSEDED` (was `RESEARCH_COMPLETE / METADATA_PINNED / BUILD_UNPROVED`; the MSIX line was retired, owner decision 2026-12-01 in `REQ-20261103-043`) / `CLOSURE-CAP-MSIX-02`, revision 01 (unchanged) |
```

**Edit 5.5** · `modules/tickets/local-orchestration-installer/env-msix-01-disposable-hyper-v.md`: the first block, once in the file, becomes exactly the second block.

```text
| Kind / revision / state | `OPERATIONAL_ENVIRONMENT_ACTION` / `06` / `VM_BOOTED_SETUP_PENDING / OWNER_GUEST_SETUP_REQUIRED` |
```

```text
| Kind / revision / state | `OPERATIONAL_ENVIRONMENT_ACTION` / `06` / `SUPERSEDED` (was `VM_BOOTED_SETUP_PENDING / OWNER_GUEST_SETUP_REQUIRED`; the MSIX line was retired, owner decision 2026-12-01 in `REQ-20261103-043`) |
```

**Edit 5.6** · `modules/tickets/local-orchestration-installer/env-msix-02-temporary-evaluation-activation.md`: the first block, once in the file, becomes exactly the second block.

```text
| Kind / revision / state | `OPERATIONAL_ENVIRONMENT_ACTION` / `04` / `COMPLETED / NETWORK_DISCONNECTED / ACTIVATION_OWNER_REPORTED` |
```

```text
| Kind / revision / state | `OPERATIONAL_ENVIRONMENT_ACTION` / `04` / `SUPERSEDED` (was `COMPLETED / NETWORK_DISCONNECTED / ACTIVATION_OWNER_REPORTED`; the MSIX line was retired, owner decision 2026-12-01 in `REQ-20261103-043`) |
```

**Edit 5.7** · `modules/tickets/local-orchestration-installer/env-msix-03-sdk-archive-verification.md`: the first block, once in the file, becomes exactly the second block.

```text
| State / closure | `COMPLETED / ARCHIVE_SIGNATURE_VERIFIED / OVERRIDE_CONSUMED` / `CLOSURE-ENV-MSIX-03`, revision 02 (unchanged) |
```

```text
| State / closure | `SUPERSEDED` (was `COMPLETED / ARCHIVE_SIGNATURE_VERIFIED / OVERRIDE_CONSUMED`; the MSIX line was retired, owner decision 2026-12-01 in `REQ-20261103-043`) / `CLOSURE-ENV-MSIX-03`, revision 02 (unchanged) |
```

**Edit 5.8** · `modules/tickets/local-orchestration-installer/env-msix-04-sdk-native-qualification.md`: the first block, once in the file, becomes exactly the second block.

```text
| State / closure | `COMPLETED / SDK_NATIVE_OPERATIONS_QUALIFIED / ACTION_CONSUMED` / `CLOSURE-ENV-MSIX-04` revision 01 |
```

```text
| State / closure | `SUPERSEDED` (was `COMPLETED / SDK_NATIVE_OPERATIONS_QUALIFIED / ACTION_CONSUMED`; the MSIX line was retired, owner decision 2026-12-01 in `REQ-20261103-043`) / `CLOSURE-ENV-MSIX-04` revision 01 |
```

**Edit 5.9** · `modules/tickets/local-orchestration-installer/env-msix-05-clean-python-packaging.md`: the first block, once in the file, becomes exactly the second block.

```text
| State / closure | `HALT / TOOL_POLICY_BLOCKED / NOT_EXECUTED` / `CLOSURE-ENV-MSIX-05` revision 01 |
```

```text
| State / closure | `SUPERSEDED` (was `HALT / TOOL_POLICY_BLOCKED / NOT_EXECUTED`; the MSIX line was retired, owner decision 2026-12-01 in `REQ-20261103-043`) / `CLOSURE-ENV-MSIX-05` revision 01 |
```

### 6. `modules/tickets/local-orchestration-installer/README.md`

Its SPEC link points at the archive and a closing note follows it; the rows of the twenty leaves of item 5 show `SUPERSEDED`, the CAP and ENV rows with the LF SHA-256 of their leaf after item 5 (computed from the exact texts of item 5); the two stale sentences change. The rows of 04, 04B, 06G0P and every other row do not change.

**Edit 6.1** · `modules/tickets/local-orchestration-installer/README.md`: the first block, once in the file, becomes exactly the second block.

```text
> Approved SPEC: [local-orchestration-installer.md](../../spec/local-orchestration-installer.md) (`SPEC-AI-WORKFLOW-LOCAL-ORCHESTRATION-INSTALLER-20260808-01KZ8L0C2E4G6J8M0P2R4T6V8X`). Planning this set does not authorize source/test changes.
```

```text
> Archived SPEC: [local-orchestration-installer.md](../../../doc/archive/specs/2026/local-orchestration-installer.md) (`SPEC-AI-WORKFLOW-LOCAL-ORCHESTRATION-INSTALLER-20260808-01KZ8L0C2E4G6J8M0P2R4T6V8X`, `ARCH-SPEC-20261201-002`). Planning this set does not authorize source/test changes.

> Closing note (2026-12-01): workflow-governance ticket 78b deleted the code of this ticket set, except `library/local_orchestration/contracts.py` and `library/local_orchestration/runtime_contracts.py`, which the publication-closure modules import; the leaves are kept as history.
```

**Edit 6.2** · `modules/tickets/local-orchestration-installer/README.md`: the first block, once in the file, becomes exactly the second block.

```text
Unstarted 04A and
04C–04I are `BLOCKED / MSIX_REFREEZE_REQUIRED / NOT_DISPATCHED`.
```

```text
04A and
04C–04I are `SUPERSEDED`: the MSIX line was retired (owner decision 2026-12-01 in `REQ-20261103-043`, workflow-governance ticket 78c).
```

**Edit 6.3** · `modules/tickets/local-orchestration-installer/README.md`: the first block, once in the file, becomes exactly the second block.

```text
| `CAP-MSIX-01` / [cap-msix-01-package-lifecycle-primitives.md](cap-msix-01-package-lifecycle-primitives.md) | `CAPABILITY_INVESTIGATION` | `02` | `2c2de792c65dd0565bd187f768c2432b068fab7d9e771af89eaf9f09b4232541` | `RESEARCH_COMPLETE / FINDINGS_REVIEWED / LIFECYCLE_UNPROVED` |
| `CAP-MSIX-02` / [cap-msix-02-build-input-qualification.md](cap-msix-02-build-input-qualification.md) | `CAPABILITY_INVESTIGATION` | `02` | `0436de8dacb6f203b8f500da92beadfb2b778ae2089383c7bc0a58df88d6671d` | `RESEARCH_COMPLETE / METADATA_PINNED / BUILD_UNPROVED` |
```

```text
| `CAP-MSIX-01` / [cap-msix-01-package-lifecycle-primitives.md](cap-msix-01-package-lifecycle-primitives.md) | `CAPABILITY_INVESTIGATION` | `02` | `dc41edafb19a8d30a1f78ef8dcc3e15cc985f6dedf6e33e08a9992f759728a75` | `SUPERSEDED` (was `RESEARCH_COMPLETE / FINDINGS_REVIEWED / LIFECYCLE_UNPROVED`; MSIX line retired, workflow-governance ticket 78c) |
| `CAP-MSIX-02` / [cap-msix-02-build-input-qualification.md](cap-msix-02-build-input-qualification.md) | `CAPABILITY_INVESTIGATION` | `02` | `d80e6f3450b94b9403dba6fb0844fc2bba06e49e6b6ef28aa104fca5c3e7a2c2` | `SUPERSEDED` (was `RESEARCH_COMPLETE / METADATA_PINNED / BUILD_UNPROVED`; MSIX line retired, workflow-governance ticket 78c) |
```

**Edit 6.4** · `modules/tickets/local-orchestration-installer/README.md`: the first block, once in the file, becomes exactly the second block.

```text
| `ENV-MSIX-01` / [env-msix-01-disposable-hyper-v.md](env-msix-01-disposable-hyper-v.md) | `OPERATIONAL_ENVIRONMENT_ACTION` | `06` | `19380f00c10caedaddd740d5f43dc41d1a5f9f06816c3bb3fc04ed5062b0f12b` | `VM_BOOTED_SETUP_PENDING / OWNER_GUEST_SETUP_REQUIRED` |
| `ENV-MSIX-02` / [env-msix-02-temporary-evaluation-activation.md](env-msix-02-temporary-evaluation-activation.md) | `OPERATIONAL_ENVIRONMENT_ACTION` | `04` | `336e7024d026cc20295f8f3e52f7aa7679c1d9aa5f217368fa351dc4dbcc3d08` | `COMPLETED / NETWORK_DISCONNECTED / ACTIVATION_OWNER_REPORTED` |
| `ENV-MSIX-03` / [env-msix-03-sdk-archive-verification.md](env-msix-03-sdk-archive-verification.md) | `OPERATIONAL_ENVIRONMENT_ACTION` | `05` | `4013b9b6c024d13b8bd154eee905de432e53bfba825933835bb05c990426ab60` | `COMPLETED / ARCHIVE_SIGNATURE_VERIFIED / OVERRIDE_CONSUMED` |
| `ENV-MSIX-04` / [env-msix-04-sdk-native-qualification.md](env-msix-04-sdk-native-qualification.md) | `OPERATIONAL_ENVIRONMENT_ACTION` | `03` | `5db8b7f31ec62cb595790dc11efca2a0544872b9516190bbcdcc0760fd882e31` | `COMPLETED / SDK_NATIVE_OPERATIONS_QUALIFIED / ACTION_CONSUMED` |
| `ENV-MSIX-05` / [env-msix-05-clean-python-packaging.md](env-msix-05-clean-python-packaging.md) | `OPERATIONAL_ENVIRONMENT_ACTION` | `04` | `adc2875098ee080b468c26591c99fca314b729c07f3266bde73e2b49876db9d8` | `HALT / TOOL_POLICY_BLOCKED / NOT_EXECUTED` |
```

```text
| `ENV-MSIX-01` / [env-msix-01-disposable-hyper-v.md](env-msix-01-disposable-hyper-v.md) | `OPERATIONAL_ENVIRONMENT_ACTION` | `06` | `c61e19bb365a0cd981458ed66b52af10d25a50e5f66dffec0a50b417c6ec0049` | `SUPERSEDED` (was `VM_BOOTED_SETUP_PENDING / OWNER_GUEST_SETUP_REQUIRED`; MSIX line retired, workflow-governance ticket 78c) |
| `ENV-MSIX-02` / [env-msix-02-temporary-evaluation-activation.md](env-msix-02-temporary-evaluation-activation.md) | `OPERATIONAL_ENVIRONMENT_ACTION` | `04` | `3676a053532ebf7db1b232a938a54c56154bfbab7da4c152477572be88a081b1` | `SUPERSEDED` (was `COMPLETED / NETWORK_DISCONNECTED / ACTIVATION_OWNER_REPORTED`; MSIX line retired, workflow-governance ticket 78c) |
| `ENV-MSIX-03` / [env-msix-03-sdk-archive-verification.md](env-msix-03-sdk-archive-verification.md) | `OPERATIONAL_ENVIRONMENT_ACTION` | `05` | `9ec3090c5f0356082f1bb8dad6bf85bc81796cfbe43396ed89ea585728d65a82` | `SUPERSEDED` (was `COMPLETED / ARCHIVE_SIGNATURE_VERIFIED / OVERRIDE_CONSUMED`; MSIX line retired, workflow-governance ticket 78c) |
| `ENV-MSIX-04` / [env-msix-04-sdk-native-qualification.md](env-msix-04-sdk-native-qualification.md) | `OPERATIONAL_ENVIRONMENT_ACTION` | `03` | `1d0778a8734a2c1fd9df320e445456fd15b367fd24072a0aa27d4288258ff0d2` | `SUPERSEDED` (was `COMPLETED / SDK_NATIVE_OPERATIONS_QUALIFIED / ACTION_CONSUMED`; MSIX line retired, workflow-governance ticket 78c) |
| `ENV-MSIX-05` / [env-msix-05-clean-python-packaging.md](env-msix-05-clean-python-packaging.md) | `OPERATIONAL_ENVIRONMENT_ACTION` | `04` | `0986e3d49890978bdd76936c642d43116396c8d9aa6658d6b2e6b513f5dbc9a9` | `SUPERSEDED` (was `HALT / TOOL_POLICY_BLOCKED / NOT_EXECUTED`; MSIX line retired, workflow-governance ticket 78c) |
```

**Edit 6.5** · `modules/tickets/local-orchestration-installer/README.md`: the first block, once in the file, becomes exactly the second block.

```text
| [06G0 restricted-session transport proof](06g0-restricted-session-transport-proof.md) | Prove one supported transport binds the exact restricted implementer profile/worktree and reads forbidden tools absent. | `PLANNED / DEPENDENCY_WAIT / NOT_DISPATCHED` | 06G0P integrated |
| [06G1 pure reviewer-gateway authority](06g1-reviewer-gateway-authority.md) | Admit one exact reviewer action and reject implementation/replay/mismatch before a fake effect. | `PLANNED / DEPENDENCY_WAIT / NOT_DISPATCHED` | 06G0 `SUPPORTED` and integrated |
| [06G2 restricted-profile/gateway lifecycle](06g2-restricted-profile-gateway-lifecycle.md) | Own/read/remove exact restricted-profile and gateway artifacts while preserving foreign/global/target state. | `PLANNED / DEPENDENCY_WAIT / NOT_DISPATCHED` | 06G1 integrated |
| [06G3 reviewer-gateway composition](06g3-reviewer-gateway-composition.md) | Compose pure admission with one injected reviewer effect port and no implementer port. | `PLANNED / DEPENDENCY_WAIT / NOT_DISPATCHED` | 06G1/06G2 integrated |
| [06G4 role-isolation acceptance](06g4-role-isolation-acceptance.md) | Disposable effective-session, reviewer-positive, implementer-negative, removal and isolation acceptance. | `PLANNED / DEPENDENCY_WAIT / NOT_DISPATCHED` | 06G0-06G3 integrated |
```

```text
| [06G0 restricted-session transport proof](06g0-restricted-session-transport-proof.md) | Prove one supported transport binds the exact restricted implementer profile/worktree and reads forbidden tools absent. | `SUPERSEDED` (depends on the `SUPERSEDED` 06G0P; workflow-governance ticket 78c) | 06G0P integrated |
| [06G1 pure reviewer-gateway authority](06g1-reviewer-gateway-authority.md) | Admit one exact reviewer action and reject implementation/replay/mismatch before a fake effect. | `SUPERSEDED` (depends on the `SUPERSEDED` 06G0P; workflow-governance ticket 78c) | 06G0 `SUPPORTED` and integrated |
| [06G2 restricted-profile/gateway lifecycle](06g2-restricted-profile-gateway-lifecycle.md) | Own/read/remove exact restricted-profile and gateway artifacts while preserving foreign/global/target state. | `SUPERSEDED` (depends on the `SUPERSEDED` 06G0P; workflow-governance ticket 78c) | 06G1 integrated |
| [06G3 reviewer-gateway composition](06g3-reviewer-gateway-composition.md) | Compose pure admission with one injected reviewer effect port and no implementer port. | `SUPERSEDED` (depends on the `SUPERSEDED` 06G0P; workflow-governance ticket 78c) | 06G1/06G2 integrated |
| [06G4 role-isolation acceptance](06g4-role-isolation-acceptance.md) | Disposable effective-session, reviewer-positive, implementer-negative, removal and isolation acceptance. | `SUPERSEDED` (depends on the `SUPERSEDED` 06G0P; workflow-governance ticket 78c) | 06G0-06G3 integrated |
```

**Edit 6.6** · `modules/tickets/local-orchestration-installer/README.md`: the first block, once in the file, becomes exactly the second block.

```text
| [04A payload manifest contract](04a-payload-manifest-contract.md) | Reassess existing manifest reuse against MSIX ownership. | `BLOCKED / MSIX_REFREEZE_REQUIRED / NOT_DISPATCHED` | Replacement MSIX SPEC; old dependency list does not authorize dispatch |
| [04B Inno installer build source](04b-inno-installer-build-source.md) | Historical unstarted Inno build scope. | `SUPERSEDED / INNO_TARGET_RETIRED / NON_DISPATCHABLE` | `CHG-20260905-050` |
| [04C version-one candidate freeze](04c-version-one-candidate-freeze.md) | Freeze exact complete MSIX source after replacement source acceptance. | `BLOCKED / MSIX_REFREEZE_REQUIRED / NOT_DISPATCHED` | Replacement MSIX source tickets |
| [04D staging warm backup](04d-staging-warm-backup.md) | Exact candidate staging and direct SHA readback. | `BLOCKED / MSIX_REFREEZE_REQUIRED / NOT_DISPATCHED` | New exact candidate and scoped push authority |
| [04E disposable Windows environment qualification](04e-disposable-windows-environment-qualification.md) | Qualify a real standard-user Windows lifecycle environment. | `BLOCKED / MSIX_REFREEZE_REQUIRED / NOT_DISPATCHED` | Replacement MSIX qualification contract |
| [04F Windows release build](04f-windows-release-build.md) | Build exact MSIX identity from a clean reviewed source. | `BLOCKED / MSIX_REFREEZE_REQUIRED / NOT_DISPATCHED` | Pinned SDK/runtime and signing boundary |
| [04G disposable Windows install verification](04g-disposable-windows-install-verification.md) | Independently prove package installation and selected host activation. | `BLOCKED / MSIX_REFREEZE_REQUIRED / NOT_DISPATCHED` | Replacement lifecycle SPEC and exact artifact |
| [04H disposable Windows uninstall verification](04h-disposable-windows-uninstall-verification.md) | Prove owner-selected complete removal and direct Windows removal semantics. | `BLOCKED / MSIX_REFREEZE_REQUIRED / NOT_DISPATCHED` | Removal choice accepted; capability proof and replacement lifecycle SPEC pending |
| [04I version-one artifact freeze](04i-version-one-artifact-freeze.md) | Bind source, MSIX identity, toolchain, signature and lifecycle evidence. | `BLOCKED / MSIX_REFREEZE_REQUIRED / NOT_DISPATCHED` | New install/upgrade/removal evidence |
```

```text
| [04A payload manifest contract](04a-payload-manifest-contract.md) | Reassess existing manifest reuse against MSIX ownership. | `SUPERSEDED` (MSIX line retired; workflow-governance ticket 78c) | Replacement MSIX SPEC; old dependency list does not authorize dispatch |
| [04B Inno installer build source](04b-inno-installer-build-source.md) | Historical unstarted Inno build scope. | `SUPERSEDED / INNO_TARGET_RETIRED / NON_DISPATCHABLE` | `CHG-20260905-050` |
| [04C version-one candidate freeze](04c-version-one-candidate-freeze.md) | Freeze exact complete MSIX source after replacement source acceptance. | `SUPERSEDED` (MSIX line retired; workflow-governance ticket 78c) | Replacement MSIX source tickets |
| [04D staging warm backup](04d-staging-warm-backup.md) | Exact candidate staging and direct SHA readback. | `SUPERSEDED` (MSIX line retired; workflow-governance ticket 78c) | New exact candidate and scoped push authority |
| [04E disposable Windows environment qualification](04e-disposable-windows-environment-qualification.md) | Qualify a real standard-user Windows lifecycle environment. | `SUPERSEDED` (MSIX line retired; workflow-governance ticket 78c) | Replacement MSIX qualification contract |
| [04F Windows release build](04f-windows-release-build.md) | Build exact MSIX identity from a clean reviewed source. | `SUPERSEDED` (MSIX line retired; workflow-governance ticket 78c) | Pinned SDK/runtime and signing boundary |
| [04G disposable Windows install verification](04g-disposable-windows-install-verification.md) | Independently prove package installation and selected host activation. | `SUPERSEDED` (MSIX line retired; workflow-governance ticket 78c) | Replacement lifecycle SPEC and exact artifact |
| [04H disposable Windows uninstall verification](04h-disposable-windows-uninstall-verification.md) | Prove owner-selected complete removal and direct Windows removal semantics. | `SUPERSEDED` (MSIX line retired; workflow-governance ticket 78c) | Removal choice accepted; capability proof and replacement lifecycle SPEC pending |
| [04I version-one artifact freeze](04i-version-one-artifact-freeze.md) | Bind source, MSIX identity, toolchain, signature and lifecycle evidence. | `SUPERSEDED` (MSIX line retired; workflow-governance ticket 78c) | New install/upgrade/removal evidence |
```

**Edit 6.7** · `modules/tickets/local-orchestration-installer/README.md`: the first block, once in the file, becomes exactly the second block.

```text
Integrated 06A remains truthful blocked evidence; 06G0P-06G4 correct, implement and prove the replacement boundary.
```

```text
Integrated 06A remains truthful blocked evidence; 06G0P-06G4 are `SUPERSEDED` (workflow-governance tickets 78b and 78c), and no ticket proves the replacement boundary.
```

### 7. Four stale state rows are corrected from each leaf's own record

05B4B2B and 05C2C3 take the state their section "Guarded integration" states, which is also their state in the ticket index. Workflow-governance 06 and 09 take `INTEGRATED`, the verdict their 完成回寫 records; the `johnny-status` block of each keeps `state = DONE` and is not edited. Nothing else in the four files changes.

**Edit 7.1** · `modules/tickets/local-orchestration-installer/05b4b2b-codex-registration-forward-composition.md`: the first block, once in the file, becomes exactly the second block.

```text
| State | `CHANGES_REQUESTED / SAME_CLOSURE_CORRECTION_REQUIRED` |
```

```text
| State | `COMPLETE / APPROVED / INTEGRATED` (was `CHANGES_REQUESTED / SAME_CLOSURE_CORRECTION_REQUIRED`; corrected from this leaf's section "Guarded integration", merge `63e8a7b6825f1807b5810007edcc10744149182d`, by workflow-governance ticket 78c, `REQ-20261103-043` 2026-12-01) |
```

**Edit 7.2** · `modules/tickets/local-orchestration-installer/05c2c3-codex-oracle-marketplace-source-truth.md`: the first block, once in the file, becomes exactly the second block.

```text
| State | `COMPLETE / APPROVED / READY_FOR_GUARDED_INTEGRATION` |
```

```text
| State | `COMPLETE / APPROVED / INTEGRATED` (was `COMPLETE / APPROVED / READY_FOR_GUARDED_INTEGRATION`; corrected from this leaf's section "Guarded integration", guarded merge `1e6872acac7df28b5d5bd44991348354a1cd9779`, by workflow-governance ticket 78c, `REQ-20261103-043` 2026-12-01) |
```

**Edit 7.3** · `modules/tickets/workflow-governance/06-mklink-output-decoded-as-utf8.md`: the first block, once in the file, becomes exactly the second block.

```text
| 狀態 | `IN_PROGRESS` |
```

```text
| 狀態 | `INTEGRATED`（原為 `IN_PROGRESS`；依本票「完成回寫」所載 `admit_document_mutation` 的 `INTEGRATED` 判定更正，workflow-governance ticket 78c，`REQ-20261103-043` 2026-12-01） |
```

**Edit 7.4** · `modules/tickets/workflow-governance/09-junction-helper-decodes-as-utf8.md`: the first block, once in the file, becomes exactly the second block.

```text
| 狀態 | `IN_PROGRESS` |
```

```text
| 狀態 | `INTEGRATED`（原為 `IN_PROGRESS`；依本票「完成回寫」所載 `admit_document_mutation` 的 `INTEGRATED` 判定更正，workflow-governance ticket 78c，`REQ-20261103-043` 2026-12-01） |
```

### 8. The contexts stay in place and are marked `HISTORICAL` in the context indexes

No context file is edited, and no digest of an unchanged file changes. The partition row of the root index carries the LF SHA-256 of `doc/context/local-orchestration-installer/README.md` after this item; its revision stays `REVISION_03`: the line is retired, nothing binds this revision (the old digest occurs only in this row), and the row pins the new bytes by their LF SHA-256. The CAP and ENV rows of item 6 keep their revisions for the same reason. `doc/context/plugin-distribution/` has no index of its own, so the root index names it.

**Edit 8.1** · `doc/context/local-orchestration-installer/README.md`: the first block, once in the file, becomes exactly the second block.

```text
| `CTX-LOCAL-INSTALLER-MSIX-20260905-01` / [msix.md](msix.md) | `SHARED_CONTEXT` | `03` | `be7f3f2ae72ae69101531a5bfb54e4289719d9468e30b923cc3f0c740d48f6a9` | `SEALED / OWNER_APPROVED` |
| Legacy installer Context / [main.md](main.md) | `LEGACY_CONTEXT` | `117346cf44fbbc75a08aca5677f223c38df0fb00` | `147904185804b6ba49c84051c2364fe8f6b7b66c1eac4e2c9101fe9b72ffdc39` | `HISTORICAL_BASELINE / INNO_PACKAGING_SUPERSEDED` |
```

```text
| `CTX-LOCAL-INSTALLER-MSIX-20260905-01` / [msix.md](msix.md) | `SHARED_CONTEXT` | `03` | `be7f3f2ae72ae69101531a5bfb54e4289719d9468e30b923cc3f0c740d48f6a9` | `HISTORICAL` (was `SEALED / OWNER_APPROVED`) |
| Legacy installer Context / [main.md](main.md) | `LEGACY_CONTEXT` | `117346cf44fbbc75a08aca5677f223c38df0fb00` | `147904185804b6ba49c84051c2364fe8f6b7b66c1eac4e2c9101fe9b72ffdc39` | `HISTORICAL` (was `HISTORICAL_BASELINE / INNO_PACKAGING_SUPERSEDED`) |

Both contexts are kept in place as history and are not edited: workflow-governance tickets 78 and 78b deleted the code they describe, and the MSIX line was retired (owner decisions 2026-12-01 in `REQ-20261103-043`).
```

**Edit 8.2** · `doc/context/README.md`: the first block, once in the file, becomes exactly the second block.

```text
| `CTX-PARTITION-LOCAL-INSTALLER` | `PARTITION_INDEX` | `REVISION_03` | `9cf9d5762f21a767eef48b99009cff525be29759cb4aac3180cbc940850b2f1e` | `SEALED / OWNER_APPROVED` | [`local-orchestration-installer/README.md`](local-orchestration-installer/README.md) |
```

```text
| `CTX-PARTITION-LOCAL-INSTALLER` | `PARTITION_INDEX` | `REVISION_03` | `74efa4c61676d7f202cd98f7ba1d641975ae57f11b5273d5efb6dcfbbdc96bc1` | `HISTORICAL` (was `SEALED / OWNER_APPROVED`; workflow-governance tickets 78 and 78b deleted the code it describes) | [`local-orchestration-installer/README.md`](local-orchestration-installer/README.md) |

The `plugin-distribution/` folder has no partition index. Its [`main.md`](plugin-distribution/main.md) is `HISTORICAL`: workflow-governance tickets 65, 66 and 78 deleted the code it describes. It is kept in place as history and is not edited.
```

### 9. Closing notes in the other two ticket registries

(The closing note of `modules/tickets/local-orchestration-installer/README.md` is in item 6.)

**Edit 9.1** · `modules/tickets/plugin-distribution/README.md`: the first block, once in the file, becomes exactly the second block.

```text
Tickets 14 and 15 were deleted on 2026-12-01 by workflow-governance ticket 78 (owner decision in `REQ-20261103-043`); they were never dispatched.
```

```text
Tickets 14 and 15 were deleted on 2026-12-01 by workflow-governance ticket 78 (owner decision in `REQ-20261103-043`); they were never dispatched.

Closing note (2026-12-01): the code of this ticket set was deleted, its router and bridge parts by workflow-governance tickets 65 and 66 and the rest by workflow-governance ticket 78; the leaves are kept as history.
```

**Edit 9.2** · `modules/tickets/live-install-binding/README.md`: the first block, once in the file, becomes exactly the second block.

```text
Closure evidence is recorded per ticket in this file (STANDARD intensity: commit-per-ticket,
compact evidence rows; no separate leaf tree).
```

```text
Closure evidence is recorded per ticket in this file (STANDARD intensity: commit-per-ticket,
compact evidence rows; no separate leaf tree).

Closing note (2026-12-01): workflow-governance ticket 78 deleted the code of this ticket set, apart from the root layout in `library/local_orchestration/johnny_root_layout.py`, which the three gates keep; this registry and its leaves are kept as history.
```

### 10. Active references point at the archive path

Historical records (review records, tickets, handoffs, feature Context files) keep the path they were written with, by the SPEC archive rule. The installer row of `CONTEXT.md` is changed because it names an archived path; its `.johnny-router` sentence is not. In `ProjectSchedule.md` the specification row is repointed and the rows that show the retired tickets as pending or awaiting review are marked; the dated narrative and the row of the parent ticket 04 do not change. In `REQ-20261103-043` only the scope row of the change record changes (ticket 68 changed the same row); no decision row is edited.

**Edit 10.1** · `CONTEXT.md`: the first block, once in the file, becomes exactly the second block.

```text
| Plugin distribution | `SPEC-AI-WORKFLOW-PLUGIN-DISTRIBUTION-20260802-01KZ3N5P7R9T1V3X5Z7B9D1F3H` / `modules/spec/plugin-distribution.md` | `doc/context/plugin-distribution/main.md` |
```

```text
| Plugin distribution | `SPEC-AI-WORKFLOW-PLUGIN-DISTRIBUTION-20260802-01KZ3N5P7R9T1V3X5Z7B9D1F3H` / `doc/archive/specs/2026/plugin-distribution.md` | `doc/context/plugin-distribution/main.md` |
```

**Edit 10.2** · `CONTEXT.md`: the first block, once in the file, becomes exactly the second block.

```text
| Local orchestration installer | `SPEC-AI-WORKFLOW-LOCAL-ORCHESTRATION-INSTALLER-20260808-01KZ8L0C2E4G6J8M0P2R4T6V8X` / `modules/spec/local-orchestration-installer.md` | `doc/context/local-orchestration-installer/msix.md` |
```

```text
| Local orchestration installer | `SPEC-AI-WORKFLOW-LOCAL-ORCHESTRATION-INSTALLER-20260808-01KZ8L0C2E4G6J8M0P2R4T6V8X` / `doc/archive/specs/2026/local-orchestration-installer.md` | `doc/context/local-orchestration-installer/msix.md` |
```

**Edit 10.3** · `ProjectSchedule.md`: the first block, once in the file, becomes exactly the second block.

```text
| Specification | DONE | `modules/spec/local-orchestration-installer.md` was approved by the owner on `2026-08-08`. |
```

```text
| Specification | DONE | `doc/archive/specs/2026/local-orchestration-installer.md` (`ARCH-SPEC-20261201-002`) was approved by the owner on `2026-08-08`. |
```

**Edit 10.4** · `ProjectSchedule.md`: the first block, once in the file, becomes exactly the second block.

```text
| Ticket 06G0P role-probe result contract | IMPLEMENTATION_COMPLETED / REVIEW_PAUSED_BY_CHG-019 | Implementation `d6cca42c`; handoff `42857fd`; immutable return awaits independent review after Router phase acceptance. |
| Ticket 06G0 restricted-session transport proof | PLANNED / DEPENDENCY_WAIT | After 06G0P; must prove supported exact-profile/worktree effective binding or return truthful `ROLE_ISOLATION_UNPROVEN`. |
| Tickets 06G1-06G4 reviewer gateway sequence | PLANNED / DEPENDENCY_WAIT | Pure authority, owned lifecycle, composition and end-to-end acceptance run serially after independently approved 06G0 `SUPPORTED`. |
| Ticket 04 package parent | DECOMPOSED / NON_DISPATCHABLE | `CHG-20260812-014`; replaced by serial 04A-04I. |
| Ticket 04A payload manifest contract | PLANNED / DEPENDENCY_WAIT | After runtime/host prerequisites; pure typed source/test only. |
| Ticket 04B Inno installer build source | PLANNED / DEPENDENCY_WAIT | After 04A integration; `.iss`/build source and disposable compile only. |
| Ticket 04C version-one candidate freeze | PLANNED / DEPENDENCY_WAIT | After 04A/04B integration; freeze complete clean source SHA. |
| Ticket 04D remote staging warm backup | PLANNED / DEPENDENCY_WAIT | After 04C: create/fast-forward exact candidate to `origin/staging`, then SHA readback. No push now. |
| Ticket 04E disposable Windows environment | PLANNED / DEPENDENCY_WAIT | After 04D; qualify standard-user Windows isolation only, no product install. |
| Ticket 04F Windows release build | PLANNED / DEPENDENCY_WAIT | After 04D/04E; clean staging export build only, no install. |
| Ticket 04G disposable Windows install | PLANNED / DEPENDENCY_WAIT | After 04F; physical install acceptance only. |
| Ticket 04H disposable Windows uninstall | PLANNED / DEPENDENCY_WAIT | After 04G; product removal/absence/foreign preservation only. |
| Ticket 04I first-version freeze | PLANNED / DEPENDENCY_WAIT | After 04G/04H; immutable source/toolchain/manifest/artifact/review record. |
```

```text
| Ticket 06G0P role-probe result contract | SUPERSEDED | Implementation `d6cca42c`; handoff `42857fd`. Workflow-governance ticket 78b deleted the code it changes and marked it `SUPERSEDED` (`REQ-20261103-043`, 2026-12-01). |
| Ticket 06G0 restricted-session transport proof | SUPERSEDED | Never dispatched; it depended on 06G0P and on the role-probe code that workflow-governance ticket 78b deleted (`REQ-20261103-043`, 2026-12-01; ticket 78c). |
| Tickets 06G1-06G4 reviewer gateway sequence | SUPERSEDED | Never dispatched; they depended on 06G0 (`REQ-20261103-043`, 2026-12-01; workflow-governance ticket 78c). |
| Ticket 04 package parent | DECOMPOSED / NON_DISPATCHABLE | `CHG-20260812-014`; replaced by serial 04A-04I. |
| Ticket 04A payload manifest contract | SUPERSEDED | Never dispatched; the MSIX line was retired (owner decision 2026-12-01 in `REQ-20261103-043`; workflow-governance ticket 78c). |
| Ticket 04B Inno installer build source | SUPERSEDED | Never dispatched; the Inno target was retired by `CHG-20260905-050`. |
| Ticket 04C version-one candidate freeze | SUPERSEDED | Never dispatched; the MSIX line was retired (owner decision 2026-12-01 in `REQ-20261103-043`; workflow-governance ticket 78c). |
| Ticket 04D remote staging warm backup | SUPERSEDED | Never dispatched; the MSIX line was retired (owner decision 2026-12-01 in `REQ-20261103-043`; workflow-governance ticket 78c). |
| Ticket 04E disposable Windows environment | SUPERSEDED | Never dispatched; the MSIX line was retired (owner decision 2026-12-01 in `REQ-20261103-043`; workflow-governance ticket 78c). |
| Ticket 04F Windows release build | SUPERSEDED | Never dispatched; the MSIX line was retired (owner decision 2026-12-01 in `REQ-20261103-043`; workflow-governance ticket 78c). |
| Ticket 04G disposable Windows install | SUPERSEDED | Never dispatched; the MSIX line was retired (owner decision 2026-12-01 in `REQ-20261103-043`; workflow-governance ticket 78c). |
| Ticket 04H disposable Windows uninstall | SUPERSEDED | Never dispatched; the MSIX line was retired (owner decision 2026-12-01 in `REQ-20261103-043`; workflow-governance ticket 78c). |
| Ticket 04I first-version freeze | SUPERSEDED | Never dispatched; the MSIX line was retired (owner decision 2026-12-01 in `REQ-20261103-043`; workflow-governance ticket 78c). |
```

**Edit 10.5** · `doc/requirements/active/2026/distribution/REQ-20260802-004.md`: the first block, once in the file, becomes exactly the second block.

```text
| Acceptance source | `modules/spec/plugin-distribution.md`; `.codex-plugin/plugin.json` |
```

```text
| Acceptance source | `doc/archive/specs/2026/plugin-distribution.md`; `.codex-plugin/plugin.json` |
```

**Edit 10.6** · `doc/requirements/active/2026/local-installer/REQ-20260808-011.md`: the first block, once in the file, becomes exactly the second block.

```text
| Acceptance source | `modules/spec/local-orchestration-installer.md` |
```

```text
| Acceptance source | `doc/archive/specs/2026/local-orchestration-installer.md` |
```

**Edit 10.7** · `doc/requirements/active/2026/local-installer/REQ-20260905-050.md`: the first block, once in the file, becomes exactly the second block.

```text
[Installer SPEC](../../../../../modules/spec/local-orchestration-installer.md)
```

```text
[Installer SPEC](../../../../archive/specs/2026/local-orchestration-installer.md) (`ARCH-SPEC-20261201-002`)
```

**Edit 10.8** · `doc/requirements/active/2026/workflow-governance/REQ-20261103-043.md`: the first block, once in the file, becomes exactly the second block.

```text
`doc/archive/specs/2026/autonomous-collaboration-audit.md`, `modules/spec/plugin-distribution.md` and
```

```text
`doc/archive/specs/2026/autonomous-collaboration-audit.md`, `doc/archive/specs/2026/plugin-distribution.md` and
```

### 11. `ci/README.md`, section "Linux runner", fits the registry as it stands

`ci/registered-failures.json` holds 3 Linux rows and 1 Windows row, every one with `follow_up` `environment`; commit `b602c87b` (2026-11-27, "release step 9") removed the eight ticket-62 rows of the four publication tests, four per operating system. The first bullet of the section (the three rows ticket 62 fixed) and every other line do not change.

**Edit 11.1** · `ci/README.md`: the first block, once in the file, becomes exactly the second block.

```text
Most Linux failures are a Windows-only facility the test needs (`st_file_attributes`, `cmd.exe`, `powershell.exe`, `%LOCALAPPDATA%`, batch-file shims, Windows path forms). Not every row is an environment failure:
```

```text
Each of the three Linux rows needs a Windows-only facility: the Windows `MoveFileEx` proof environment (`test_acr1_windows_movefileex_final_window_qualifies_no`) and Windows-form absolute paths (the two `tests/test_live_install_root.py::JohnnyRootLayoutTests` rows). Earlier rows that were not environment failures are all gone:
```

**Edit 11.2** · `ci/README.md`: the first block, once in the file, becomes exactly the second block.

```text
- Four rows per operating system stay registered with ticket 62 as their follow-up: the marketplace pin `0b3afd3645946f97662c336f0e6ac0dcae502e69` (one payload-boundary test and three publication tests). The pinned commit is the generated publication commit of the separate publication repository, so this repository holds no such object; the pin is also stale against the declared payload. Re-pinning is the owner's publication step. The other three OS-independent rows that ticket 62 inherited (`test_acr6_exact_test_only_boundary`, the router audit step, the refusal-guidance roster) are fixed in their tests and their rows are gone.
```

```text
- Four rows per operating system were registered with ticket 62 as their follow-up: the marketplace pin (one payload-boundary test and three publication tests). The pinned commit was the generated publication commit of the separate publication repository, which this repository did not hold. Commit `b602c87b` (2026-11-27, release step 9) removed those eight rows once `refs/heads/publication-0.5.0` was on the remote. The other three OS-independent rows that ticket 62 inherited (`test_acr6_exact_test_only_boundary`, the router audit step, the refusal-guidance roster) are fixed in their tests and their rows are gone.
```

**Edit 11.3** · `ci/README.md`: the first block, once in the file, becomes exactly the second block.

```text
Those four Linux rows, and the four on Windows, carry `modules/tickets/workflow-governance/62-registered-known-failures.md` as their follow-up.
```

```text
The three Linux rows and the one Windows row all carry `environment` as their follow-up; no row names a ticket.
```

### 12. `tests/test_governance_consistency.py`

Six edits, the last of them a new test. `EXPECTED_TOLERATED` does not change: it is the report of the precedence-note sweep (`PATTERNS`), which the move leaves at the same five files and counts (S1 below). The retired-name sweep has no tolerated verdict (every `RETIRED_SURFACE` hit is live), so the sentence of `README.md` line 133, which describes the installed 0.4.x copy and which ticket 78 left in the published README, is handled by leaving `live_uninstall_composition` out of the term, not by `EXPECTED_TOLERATED`; that needs no change to the test's logic.

**Edit 12.1** · `tests/test_governance_consistency.py` (the module docstring): the first block, once in the file, becomes exactly the second block.

```text
* ticket 67: `RETIRED_SURFACE`, a closed list of retired router and bridge names, over its own swept set
  (never a historical file); the bridge exemptions "transitional", "過渡", "until wave 3" and "bridge route"
  are gone, and the SPEC's frozen R4-1 sentence is honoured only under its wave-3 status note.
```

```text
* ticket 67: `RETIRED_SURFACE`, a closed list of retired router and bridge names, over its own swept set
  (never a historical file); the bridge exemptions "transitional", "過渡", "until wave 3" and "bridge route"
  are gone, and the SPEC's frozen R4-1 sentence is honoured only under its wave-3 status note.
* ticket 78c (S78b-02): one more `RETIRED_SURFACE` term, `RETIRED_INSTALLER_MODULES`, names the library
  modules that tickets 78 and 78b deleted and the five staging packages of ticket 78b;
  `live_uninstall_composition` is left out, because README section 6 names it as a file of the installed 0.4.x copy, in a sentence ticket 78 left in the published README.
```

**Edit 12.2** · `tests/test_governance_consistency.py` (the new constant, directly above the comment of `RETIRED_TERMS`): the first block, once in the file, becomes exactly the second block.

```text
# Item 1: a closed term list, matched case-sensitively. The bare word "Router" is not on it, and neither is
```

```text
# Ticket 78c (S78b-02): the library modules that tickets 78 and 78b deleted and the five staging packages of
# ticket 78b, as one term. The generic stems fakes, installation, ports and runtime count only behind
# `local_orchestration`, so the kept `contracts.py` and `runtime_contracts.py` never match.
# `live_uninstall_composition` is left out: README section 6 names it as a file of the installed 0.4.x
# copy, a sentence ticket 78 left in the published README, and this sweep has no tolerated hit.
RETIRED_INSTALLER_MODULES: str = (
    r"local_orchestration[./](?:fakes|installation|ports|runtime)\b"
    r"|\b(?:guarded_git|project_registry|host_(?:contracts|fakes|lifecycle)"
    r"|codex_(?:cli_adapter|command_attempts|agent_profiles|lifecycle_oracle|protocol"
    r"|compensation_(?:port|reducer|composition)|receipt_removal_(?:request|composition)"
    r"|registration_(?:contracts|port|reducer|transaction|forward|settlement_authority|proof_settlement"
    r"|compensation_settlement))"
    r"|environment_core|process_runner|bootstrap_install|johnny_live_(?:install|cli)|johnny_router_(?:entry|contracts)"
    r"|payload_effect_ports|registration_readback_port|venv_effect_port|verifying_venv_port|plugin_bundle_builder"
    r"|release_pin_guard|plugin_(?:install|uninstall)_transaction|windows_package_manifest|runtime_dependency_lock)\b"
)
# Item 1: a closed term list, matched case-sensitively. The bare word "Router" is not on it, and neither is
```

**Edit 12.3** · `tests/test_governance_consistency.py` (`RETIRED_TERMS` gains the term as its last entry): the first block, once in the file, becomes exactly the second block.

```text
    r"dispatch_cli", r"review_cli", r"johnny_router_cli", r"worktree_containment\.py", r"local_orchestration/file_lock",
)
```

```text
    r"dispatch_cli", r"review_cli", r"johnny_router_cli", r"worktree_containment\.py", r"local_orchestration/file_lock",
    RETIRED_INSTALLER_MODULES,
)
```

**Edit 12.4** · `tests/test_governance_consistency.py` (`test_the_archive_tree_is_in_the_sweep`): the first block, once in the file, becomes exactly the second block.

```text
        self.assertEqual(len(archived), 7)
```

```text
        self.assertEqual(len(archived), 9)
```

**Edit 12.5** · `tests/test_governance_consistency.py` (`ONE_TERM_SAMPLES` gains the term's one sample): the first block, once in the file, becomes exactly the second block.

```text
        r"local_orchestration/file_lock": "Import local_orchestration/file_lock here.",
    }
```

```text
        r"local_orchestration/file_lock": "Import local_orchestration/file_lock here.",
        RETIRED_INSTALLER_MODULES: "Import codex_cli_adapter here.",
    }
```

**Edit 12.6** · `tests/test_governance_consistency.py` (a new test in `RetiredSurfaceTests`, directly below the pending-descriptor test): the first block, once in the file, becomes exactly the second block.

```text
    def test_a_sentence_whose_only_listed_term_is_pending_descriptor_is_red_in_a_swept_file(self) -> None:
        sentence = self.ONE_TERM_SAMPLES[r"pending descriptor"]
        self.append(SKILL, sentence)
        self.assertIn(SKILL, self.retired_paths())
```

```text
    def test_a_sentence_whose_only_listed_term_is_pending_descriptor_is_red_in_a_swept_file(self) -> None:
        sentence = self.ONE_TERM_SAMPLES[r"pending descriptor"]
        self.append(SKILL, sentence)
        self.assertIn(SKILL, self.retired_paths())

    # ---- ticket 78c (S78b-02): a deleted installer module is red by name; a kept module stays green
    def test_a_deleted_installer_module_is_red_and_a_kept_one_is_green(self) -> None:
        for sentence in (
            "Import library.local_orchestration.runtime first.",
            "Read library/local_orchestration/fakes.py first.",
            "The codex_lifecycle_oracle package proves it.",
            "The johnny_router_entry.py file starts it.",
        ):
            with self.subTest(sentence=sentence):
                self.assertEqual(len(retired_surface_hits("a.md", sentence + "\n")), 1)
        for sentence in (
            "Import library.local_orchestration.runtime_contracts first.",
            "Read library/local_orchestration/contracts.py first.",
            "The runtime and the fakes of a test are local.",
            "這個行為寫在 live_uninstall_composition.py。",
            "The codex_cli_adapter module was retired by ticket 78b.",
        ):
            with self.subTest(sentence=sentence):
                self.assertEqual(retired_surface_hits("a.md", sentence + "\n"), [])
        self.append("library/local_orchestration/README.md", "Read `library/local_orchestration/runtime.py` first.")
        self.assertIn("library/local_orchestration/README.md", self.retired_paths())
```

No other line of any file changes; no file is added or deleted other than the two moves of item 1.

**Not in this ticket:**

- `REQ-20260802-004` and `REQ-20260905-050` stay active; they are listed for a later owner decision under the `ARCH-REQ` rule, as ticket 68 listed its PRD/CHG pairs. This ticket only repoints their acceptance-source path (item 10); the `.codex-plugin/plugin.json` path in `REQ-20260802-004`, deleted by ticket 78, waits for that decision. The other active requirement leaves of the installer line, `REQ-20260808-011`, `REQ-20260812-014`, `REQ-20260813-015` and `REQ-20260814-018`, whose acceptance source is the installer SPEC, are listed the same way; only `REQ-20260808-011` names the SPEC path, and only that path changes.
- The context files themselves: `doc/context/plugin-distribution/main.md`, `doc/context/local-orchestration-installer/main.md` and `msix.md`, and every other `main.md` that names a moved SPEC path (they are historical records). `requirement-lineage.md` does not change, and no context archive rule is added.
- `README.md` section 6 and its sentence on line 133 that names `live_uninstall_composition.py` (a file of the installed 0.4.x copy, in the published README, left by ticket 78); item 12 leaves that name out of the term instead.
- The stale header rows and narrative of the plugin-distribution leaves 04, 05, 06 and 10 to 13 and of `modules/tickets/plugin-distribution/README.md` (`REPLANNED / LIVE_ALLOCATION_REQUIRED / NOT_DISPATCHED`), and the delivery-objective and allocation narrative of `modules/tickets/local-orchestration-installer/README.md`: the closing notes cover them.
- The four relative links inside the archived installer SPEC (to `REQ-20260905-050`, ADR-038, the MSIX context and a review record) no longer resolve from the archive path; the SPEC archive rule moves a SPEC unchanged, so they are not edited.
- `ProjectSchedule.md`: the header lines 6 and 7, the dated narrative under "Ticket 05 selection after external capability proof" and "Version-one staging and package convergence", and the row "Other implementation lanes" of section "Guided Project Bootstrap and Adaptive Delivery", which waits on the retired Router acceptance as a whole.
- ADR-007 (still cited by live tests) and every ADR other than 004, 005, 006 and 038; `doc/archive/README.md` and `doc/archive/specs/README.md` (the SPEC partition and the 2026 year already exist).
- `doc/HARNESS-CHANGELOG.md`: no row; nothing published changes.

## 實作範圍、依賴與 ticket elements

### 角色指派（必填）

- 流程／Grill／ticket owner：control plane.
- implementation owner：`implementation-standard` seat in `.worktrees/78c-archive`.
- reviewer：`ticket-review` seat in `.worktrees/78c-archive-review`.
- **Owner override record**：N/A.
- `ImplementationHandoff`：this ticket; ticket 68 (the archive method, integrated at `8c4e9a77`); tickets 78 and 78b (integrated at `47fffba8` and `27d364e9`); `skills/johnny-project-takeover/references/requirement-lineage.md`, section "SPEC archive".
- `ImplementationReturn`：`COMPLETED → ACTION_COMPLETED`／`BLOCKED → HALT`／`CHANGE_DETECTED → REQUIREMENT_CHANGED → Grill`。An old block of an edit that does not occur exactly once at the baseline, an active document outside the boundary that cites a moved SPEC path, or a kept test that fails because of a move is a `CHANGE_DETECTED` return naming the file and line.

### 前端組合與依賴注入

**N/A reason**：documents, records and one test; no UI boundary.

- element 路徑：不適用
- 實際原始碼路徑：the paths in the boundary block
- 公開契約／資料模型：the year-index row of the SPEC archive rule (seven fields); the closed term list `RETIRED_TERMS`.

## TDD 設計

1. 正常行為：
   - `tests/test_governance_consistency.py` passes with nine archived SPECs read from `doc/archive/specs/`: `RealTreeTests` (among them `test_the_spec_archive_is_consistent`, `test_the_archive_tree_is_in_the_sweep`, `test_every_tolerated_hit_is_reported_by_file_and_count` with `EXPECTED_TOLERATED` unchanged, `test_no_document_of_the_swept_set_names_a_retired_surface`) and `RetiredSurfaceTests` with the new `test_a_deleted_installer_module_is_red_and_a_kept_one_is_green`.
   - `tests/test_plugin_payload_boundary.py` passes unchanged.
   - Every relative link of the changed Markdown files resolves (L1).
2. 規則違反／輸入錯誤, each turning a named test red, then restored byte for byte:
   - line 3 (the precedence note) removed from `doc/archive/specs/2026/plugin-distribution.md` → `RealTreeTests::test_every_historical_spec_and_dated_runbook_carries_the_note_and_the_template_and_index_carry_none` (`NOTE_MISSING doc/archive/specs/2026/plugin-distribution.md`);
   - `len(archived), 9` set back to `7` → `RealTreeTests::test_the_archive_tree_is_in_the_sweep`;
   - the sentence ``The `codex_cli_adapter.py` module registers the plugin.`` appended to `library/local_orchestration/README.md` → `RealTreeTests::test_no_document_of_the_swept_set_names_a_retired_surface` (the CM07 mutation of the 78b code review, green before this ticket);
   - the leaf cell `[`plugin-distribution.md`](plugin-distribution.md)` of the `ARCH-SPEC-20261201-001` row replaced by `plugin-distribution.md` (no link) → `RealTreeTests::test_the_spec_archive_is_consistent` (`ARCHIVE_LEAF_NOT_INDEXED doc/archive/specs/2026/plugin-distribution.md`);
   - the ID cell `` `ARCH-SPEC-20261201-002` `` changed to `` `ARCH-SPEC-20261201-1` `` → the same test (`ARCHIVE_ID_MALFORMED`);
   - the deleted installer row of `modules/spec/README.md` put back → the same test (`MIXED_ACTIVE_ARCHIVE_REFERENCE modules/spec/README.md: local-orchestration-installer.md`);
   - a copy of the archived installer SPEC put back at `modules/spec/local-orchestration-installer.md` → the same test (`SPEC_AT_BOTH_PATHS local-orchestration-installer.md`);
   - `RETIRED_INSTALLER_MODULES,` removed from `RETIRED_TERMS` → `RetiredSurfaceTests::test_the_closed_list_is_exactly_the_ticket_list_and_each_term_alone_is_red` and `RetiredSurfaceTests::test_a_deleted_installer_module_is_red_and_a_kept_one_is_green`;
   - `runtime)\b"` changed to `runtime)"` in the first line of the term → `RetiredSurfaceTests::test_a_deleted_installer_module_is_red_and_a_kept_one_is_green` (`runtime_contracts` would match);
   - `|live_uninstall_composition` added before `)\b"` in the last line of the term → `RealTreeTests::test_no_document_of_the_swept_set_names_a_retired_surface` (`README.md:133`) and the new test.
3. 外部失敗／fail-closed：an archived SPEC that cannot be read or decoded is reported (`MISSING_OR_UNREADABLE` / `UNDECODABLE`) by the existing `read_strict`, as for an active one; the move adds no new reader.
4. 回歸保護：
   - the publication route: `python -m library.local_orchestration.plugin_publication --repo . --manifest .claude-plugin/plugin.json --marketplace .claude-plugin/marketplace.json --ref refs/heads/publication-0.5.0 --verify-only` exits 0 and prints `verified e08e82d3373547a5448040638fb22b1810dc9cf3`, as at the baseline;
   - `tests/test_ticket_status_pipeline.py`, `tests/test_ticket_status_template.py`, `tests/test_document_mutation_gate.py`, `tests/test_ci_registered_failures.py` and `tests/test_plugin_publication.py` pass;
   - the full suite on the host shows no new failure against the baseline's full run, and collects the same tests plus the one new test.

### 適用的缺陷類別

| # | 類別 | 是否適用 | 本工單的必要案例 |
| --- | --- | --- | --- |
| 1 | 路徑前綴誤匹配 | 是 | the generic stems `fakes`, `installation`, `ports`, `runtime` count only behind `local_orchestration` and never as a prefix of `runtime_contracts` (TDD 2, the `\b` case); `codex_protocol` does not match `codex_protocol_fixture`, `process_runner` does not match `bounded_child_process_runner` (S1) |
| 2 | null／空字串／陣列 | 否 | no input is read that could be empty; the empty-file cases of the sweep are unchanged |
| 3 | 權限繞過 | 否 | no gate verdict changes; `library/` is a forbidden path |
| 4 | Token 格式與比較 | 是 | archive IDs `ARCH-SPEC-YYYYMMDD-NNN`, exact (TDD 2, `ARCHIVE_ID_MALFORMED`) |
| 5 | 錯誤碼是否一致 | 否 | no refusal or exit code changes |
| 6 | 例外是否會拋出 | 否 | no new code path; TDD 3 |

## 完成定義與證據

- **P1**: `python -m pytest tests/test_governance_consistency.py tests/test_plugin_payload_boundary.py tests/test_ticket_status_pipeline.py tests/test_ticket_status_template.py tests/test_document_mutation_gate.py tests/test_ci_registered_failures.py tests/test_plugin_publication.py -q` exits 0 on the host, apart from registered rows. **T1**: `mypy --strict --python-version 3.11 tests/test_governance_consistency.py` exits 0.
- **D1**: `git diff -M --name-status <baseline> <candidate>` prints exactly these lines, in any order, and no other:

```text
R100	modules/spec/plugin-distribution.md	doc/archive/specs/2026/plugin-distribution.md
R100	modules/spec/local-orchestration-installer.md	doc/archive/specs/2026/local-orchestration-installer.md
M	CONTEXT.md
M	ProjectSchedule.md
M	ci/README.md
M	doc/adr/ADR-20260811-004-safe-codex-compensation-boundary.md
M	doc/adr/ADR-20260812-005-codex-registration-transaction-boundary.md
M	doc/adr/ADR-20260812-006-version-one-staging-and-package-convergence.md
M	doc/adr/ADR-20260905-038-msix-delivery-boundary.md
M	doc/adr/README.md
M	doc/archive/specs/2026/README.md
M	doc/context/README.md
M	doc/context/local-orchestration-installer/README.md
M	doc/requirements/active/2026/distribution/REQ-20260802-004.md
M	doc/requirements/active/2026/local-installer/REQ-20260808-011.md
M	doc/requirements/active/2026/local-installer/REQ-20260905-050.md
M	doc/requirements/active/2026/workflow-governance/REQ-20261103-043.md
M	modules/spec/README.md
M	modules/tickets/live-install-binding/README.md
M	modules/tickets/local-orchestration-installer/04a-payload-manifest-contract.md
M	modules/tickets/local-orchestration-installer/04c-version-one-candidate-freeze.md
M	modules/tickets/local-orchestration-installer/04d-staging-warm-backup.md
M	modules/tickets/local-orchestration-installer/04e-disposable-windows-environment-qualification.md
M	modules/tickets/local-orchestration-installer/04f-windows-release-build.md
M	modules/tickets/local-orchestration-installer/04g-disposable-windows-install-verification.md
M	modules/tickets/local-orchestration-installer/04h-disposable-windows-uninstall-verification.md
M	modules/tickets/local-orchestration-installer/04i-version-one-artifact-freeze.md
M	modules/tickets/local-orchestration-installer/05b4b2b-codex-registration-forward-composition.md
M	modules/tickets/local-orchestration-installer/05c2c3-codex-oracle-marketplace-source-truth.md
M	modules/tickets/local-orchestration-installer/06g0-restricted-session-transport-proof.md
M	modules/tickets/local-orchestration-installer/06g1-reviewer-gateway-authority.md
M	modules/tickets/local-orchestration-installer/06g2-restricted-profile-gateway-lifecycle.md
M	modules/tickets/local-orchestration-installer/06g3-reviewer-gateway-composition.md
M	modules/tickets/local-orchestration-installer/06g4-role-isolation-acceptance.md
M	modules/tickets/local-orchestration-installer/README.md
M	modules/tickets/local-orchestration-installer/cap-msix-01-package-lifecycle-primitives.md
M	modules/tickets/local-orchestration-installer/cap-msix-02-build-input-qualification.md
M	modules/tickets/local-orchestration-installer/env-msix-01-disposable-hyper-v.md
M	modules/tickets/local-orchestration-installer/env-msix-02-temporary-evaluation-activation.md
M	modules/tickets/local-orchestration-installer/env-msix-03-sdk-archive-verification.md
M	modules/tickets/local-orchestration-installer/env-msix-04-sdk-native-qualification.md
M	modules/tickets/local-orchestration-installer/env-msix-05-clean-python-packaging.md
M	modules/tickets/plugin-distribution/README.md
M	modules/tickets/workflow-governance/06-mklink-output-decoded-as-utf8.md
M	modules/tickets/workflow-governance/09-junction-helper-decodes-as-utf8.md
M	tests/test_governance_consistency.py
```

  With `--no-renames` the same command prints the two `delete` paths as `D`, the two `create` paths as `A` and the same 44 `M` lines.
- **B1**: for each SPEC, `git rev-parse <baseline>:modules/spec/<name>.md`, `git rev-parse <candidate>:doc/archive/specs/2026/<name>.md` and the blob named in item 1 are equal (`c583845e2775e4d33a67da13c4cb03689591c226` for plugin-distribution, `cce38e74eae09884dbc682fac97300e281f2a0ef` for local-orchestration-installer), and `git cat-file -e <candidate>:modules/spec/<name>.md` fails.
- **X1**: every old block of 使用者拍板與可觀察結果 occurs exactly once in each file it names at the baseline, and the file at the candidate equals the baseline file with the edits of this ticket applied, byte for byte, for all 44 `modify` paths; the script and its output are the X1 capture. The two LF SHA-256 values of items 6 and 8 equal `sha256` of the candidate's files they name.
- **L1**: a link check of every changed Markdown file at the candidate (every `[text](target)` outside fenced blocks whose target is not a URL or an anchor), in which every relative target resolves; the four links of the archived installer SPEC are listed in the capture as not checked (see Not in this ticket).
- **S1**: the simulation of the new term, run read-only at the ticket's opening against `bcbf085b` (`retired_surface` over the swept set with the term appended to `RETIRED_TERMS`): the swept set has 65 files and no defect; with the term as item 12 writes it, 0 live hits; with `live_uninstall_composition` added, 1 live hit, `README.md:133` ("這個行為寫在 live_uninstall_composition"). The term matches each of the 44 deleted names (15 modules of ticket 78, the 24 of ticket 78b and the 5 staging packages of 78b) as `<name>.py`, as `library.local_orchestration.<name>` and under `tests/staging/`, the four generic stems only behind `local_orchestration`, and none of `contracts.py`, `runtime_contracts.py`, `live_uninstall_composition.py`, `johnny_root_layout.py`, `johnny-router.ps1`, `path_containment.py`, `plugin_publication.py`, `refusal_guidance.py` or `publication_repository_closure.py`. The seat reruns the same simulation at the candidate; its capture is the S1 cell.
- **V1**: the command of TDD 4's first bullet at the candidate, exit 0, with its output beside the baseline's.
- **反向突變證據**: every case of TDD 2, each restored after it turns its named test red.
- **CI evidence**: one run on a commit of this branch with both jobs `success`; `ci/check_registered_failures.py` prints no `UNREGISTERED_FAILURE`, `REGISTERED_NOW_PASSING` or `REGISTERED_NOT_FAILING` line on either job.
- **Receipt**: R4-7 cells (F0, P1, T1, V1, M1, F1, with X1, L1 and S1), passing P9 and E1 (E1 runs last).

## 正式環境移植 SOP

- None. Nothing is published: no changed or moved path is in the payload, and the publication commit and the marketplace pin do not change.

## 完成回寫

- 實際檔案：`<paths>`
- commit：`<SHA>`
- WorkProgress：不適用
