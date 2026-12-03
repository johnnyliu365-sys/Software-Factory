# 84｜A change goes to the ticket that owns the feature: the ownership block, the map, the refusing lookup, and reopening as a listed transition

| 欄位 | 內容 |
| --- | --- |
| 對應規格 ID | `SPEC-AI-WORKFLOW-WORKFLOW-GOVERNANCE-20260805-01KZ6T8V2R4Y6B8D0F2H4J6M8P`（`REQ-20261120-044` T22 (1), (2), (3), (6)(c)(d); T21 rules (1) and (2); order items 0h and 0k） |
| 規格撰寫 AI | control plane; the acceptance tests and the data files of the bundle by the ticket-drafting seat (owner decision "2B") |
| 第一步排查起點 | `doc/context/workflow-governance/main.md` |
| PRD 索引 | `PRD-20261120-044` |
| 需求變更 | `CHG-20261120-044` |
| Sealed Context binding | 不適用 |
| Agent Context binding | ticket revision01 / receipt under `.worktrees/84-ownership-out/` / owner implementation seat / worktree `.worktrees/84-ownership` / branch: the manifest's `branch` / baseline: the manifest's `base` |
| 實作語言 | Python 3.11; the script uses the standard library only（CONTEXT.md Implementation language） |
| Closure revision | 不適用 |
| Strict checker | `mypy --strict --python-version 3.11` (mypy 2.3.0): cells T1 and T2 of the manifest |
| Profile / resource | the manifest's `seat` (`doc/runbooks/dispatch-model-profile.md`) |
| XSS classification | 不適用：no browser, WebView or DOM input |
| 狀態 | `PLANNED` |
| 共同基準 | the manifest's `base` |
| 實作者 | `implementation-standard` seat, worktree `.worktrees/84-ownership` |
| 審閱者 | `ticket-review` seat, worktree `.worktrees/84-ownership-review` |
| 責任邊界 | one new script and its reference under `unreleased/`, the generated map, three exact edits of rule and CI texts (two in the ticket template, one CI step, one CI README paragraph), four release-edit files, three acceptance test files and an optional unit-test file of the implementer |
| 禁止修改 | every published path, ticket 83's files, `library/`, the ticket leaves, the requirement, review and runbook trees, `.gitattributes`, the root documents |
| 環境 | `LOCAL` and GitHub Actions on the development repository; nothing is published |

## 邊界宣告（機器可讀，整合前由閘門讀取）

```johnny-boundary
modify = modules/tickets/TEMPLATE.md
modify = .github/workflows/ci.yml
modify = ci/README.md
create = modules/tickets/ownership-map.json
create = unreleased/skills/johnny-project-takeover/scripts/ticket_ownership.py
create = unreleased/skills/johnny-project-takeover/references/ticket-ownership.md
create = doc/handoffs/2026/workflow-governance/release-edits/84/specification-ticketing.old
create = doc/handoffs/2026/workflow-governance/release-edits/84/specification-ticketing.new
create = doc/handoffs/2026/workflow-governance/release-edits/84/codereview.old
create = doc/handoffs/2026/workflow-governance/release-edits/84/codereview.new
create = tests/ticket_ownership_support.py
create = tests/test_ticket_ownership_map.py
create = tests/test_ticket_ownership_gate.py
create = tests/test_ticket_ownership_unit.py
forbid = skills/
forbid = .claude-plugin/
forbid = commands/
forbid = template/
forbid = hooks/
forbid = library/
forbid = unreleased/README.md
forbid = unreleased/skills/johnny-project-takeover/scripts/spec_bundle_lint.py
forbid = unreleased/skills/johnny-project-takeover/scripts/spec_bundle_runner.py
forbid = unreleased/skills/johnny-project-takeover/references/spec-bundle.md
forbid = unreleased/skills/johnny-project-takeover/references/spec-bundle-seat-instruction.md
forbid = modules/spec/
forbid = modules/tickets/workflow-governance/
forbid = doc/requirements/
forbid = doc/reviews/
forbid = doc/runbooks/
forbid = ci/registered-failures.json
forbid = .gitattributes
forbid = AGENTS.md
forbid = Workflow.md
forbid = CodeReview.md
forbid = README.md
forbid = CLAUDE.md
```

```johnny-ownership
feature = ticket ownership map
feature = ownership lookup gate
feature = reopening an integrated ticket
```

```johnny-ownership-lookup
candidate = modules/tickets/workflow-governance/18-scrub-before-publication.md | a publication scrub whose boundary covers all of doc/, modules/ and tests/; it owns no ownership block, map, gate or reopening rule
candidate = modules/tickets/workflow-governance/62-registered-known-failures.md | it registered CI failures in ci/README.md; the ownership gate step is a feature it does not own
candidate = modules/tickets/workflow-governance/63-short-name-containment.md | it changed path containment and its rows in ci/README.md; the ownership gate is not its feature
candidate = modules/tickets/workflow-governance/65-retire-engine-and-private-router.md | it retired the router library and edited ci/README.md and tests/ for the deletions; it owns no ownership gate
candidate = modules/tickets/workflow-governance/66-retire-bridge.md | it retired the bridge and edited ci/README.md and tests/ for the deletions; it owns no ownership gate
candidate = modules/tickets/workflow-governance/75-own-tickets-follow-the-harness.md | it owns the template's target rows and the dispatch-digest rule, which this ticket leaves unchanged; the ownership blocks and the reopening paragraph are new
candidate = modules/tickets/workflow-governance/78-retire-level2-live-install.md | it retired the Level 2 install chain and updated the registered counts in ci/README.md; it owns no ownership gate
candidate = modules/tickets/workflow-governance/78b-retire-older-installer-line.md | it retired the older installer line and updated the registered counts in ci/README.md; it owns no ownership gate
candidate = modules/tickets/workflow-governance/78c-archive-retired-install-lines.md | it archived the retired install lines and edited ci/README.md; it owns no ownership gate
```

The two blocks above are this ticket's own ownership block and ownership-lookup block, in the grammar this ticket defines (bundle file `data/ticket-ownership.md`, sections 2 and 3), as their first use. The candidates are those the drafting seat's prototype computed at `bfea2256`; cell O1 recomputes them at the candidate.

## 使用者拍板與可觀察結果

Process tier: strict.

The tier is strict because the ticket adds a gate script with its own grammar and exit codes, binds it to CI, and edits the ticket template (`skills/johnny-project-takeover/references/specification-ticketing.md:58-66`).

**The owner's words**, each verbatim from `doc/requirements/active/2026/workflow-governance/REQ-20261120-044.md`; the bundle's manifest carries the same quotations in `owner_words`:

- row "Owner finding and decision 2026-11-27 (new tickets opened beside their owners; the existing hook did not hold, "通用經驗,要加強")": "這個我做過hook要你先找需求地圖沿原票修改,為什麼沒約束到", then "通用經驗,要加強", and the question "需求地圖本身要放在哪一個環節要求檢查?／開新票之前?";
- row "Owner decisions 2026-12-03 (the first tickets of wave 4, "1B", "2B", "3A", "4A")": "1B" (ticket 84 is the ownership block, the ownership map, the refusing check and the rule text for reopening an integrated ticket), "2B" (the seat that drafts the ticket writes its acceptance tests, and the rule-only review judges them), "3A" (a documents-only change made of exact edits is applied by the runner, and the independent review stays);
- row "Owner decisions 2026-12-03 (ticket 83 after its rule-only review and read-back, "1C", "2A", "3B")": "3B" (ticket 75's wording on the digest token is changed after this ticket makes reopening a listed transition);
- row "Owner decision 2026-12-03 (ticket 84's scope, "A")": "A" (the two blocks live in the ticket leaf and this ticket's own new script checks them; ticket 83's files are not changed).

**The problem.** Today a ticket says which paths it may touch, but nothing says which feature it owns, and nothing refuses a new ticket for a feature another ticket owns. In another project the rule was text shown at every commit, a check in warn mode and a check after the edit, and an agent opened new tickets beside their owners (row of 2026-11-27). `specification-ticketing.md` lists no transition out of `INTEGRATED`, and `CodeReview.md` §4 item 5 names only a follow-up `PLANNED` ticket, so tickets 82 and 77 were reopened by owner overrides (T22 (3)).

**What the owner will see after this ticket:**

- A new ticket leaf carries an ownership block (the feature names) and an ownership-lookup block (each ticket the script finds overlapping, with one line saying why it is not the owner). The script prints the candidates; the block is not written from memory.
- Every push and pull request runs the gate in CI before the tests. A new or revised leaf with a missing block, a missing reason, a candidate left out or a candidate that is not one fails the job, and so does a map that no longer matches the leaves.
- The map from feature to owning ticket is a generated file, `modules/tickets/ownership-map.json`, rebuilt by the script and never edited by hand.
- The ticket template says that a change to a feature whose ticket is `INTEGRATED` reopens that ticket, and the reference says what its state row looks like.
- The published 0.5.0 commit does not change: `--verify-only` still prints `verified e08e82d3373547a5448040638fb22b1810dc9cf3`.

The bundle is `doc/handoffs/2026/workflow-governance/bundle/84-1/`. Its files are the contract; this leaf does not restate them.

### 1. The ownership block and the map (T22 (1))

The grammar of the ownership block and of the map, and how existing tickets enter the map, are sections 1, 2 and 4 of the reference `data/ticket-ownership.md`, installed whole to `unreleased/skills/johnny-project-takeover/references/ticket-ownership.md`. The paths a ticket owns have one home, its `johnny-boundary` block; the ownership block holds feature names only (T21 rule (2)). The implementer runs `map --write` and commits the map at the candidate. The acceptance tests are `tests/test_ticket_ownership_map.py`.

### 2. The refusing lookup (T22 (2))

`unreleased/skills/johnny-project-takeover/scripts/ticket_ownership.py`, standard library only, with the commands `map`, `lookup` and `gate` exactly as section 6 of the reference states. Overlap of paths and the comparison of feature names are section 3. The acceptance tests are `tests/test_ticket_ownership_gate.py` and the lookup tests of `tests/test_ticket_ownership_map.py`.

### 3. Reopening is a listed transition (T22 (3))

The rule, the state row of a reopened ticket and its digest token are section 5 of the reference. The repository's own template points to it (`data/template-state.old` to `data/template-state.new`) and gains the two blocks (`data/template-blocks.old` to `data/template-blocks.new`). `CodeReview.md` §4 item 5 and the records paragraph of `specification-ticketing.md` are published files; their exact edits are installed as files for the next release (`data/release-*`, installed under `doc/handoffs/2026/workflow-governance/release-edits/84/`) and are not applied now (decision 1). `Workflow.md`, `template/modules/tickets/TEMPLATE.md` and the ticket index `modules/tickets/workflow-governance/README.md` list no transition out of `INTEGRATED` and name no follow-up ticket, so they are not edited (decision 8).

### 4. Where the check runs (T22 (6)(c) and (6)(d))

A step before the tests in `.github/workflows/ci.yml` (`data/ci-yml.old` to `data/ci-yml.new`) and one paragraph in `ci/README.md` (`data/ci-readme.old` to `data/ci-readme.new`). Section 7 of the reference states both points; decision 7 gives the evidence.

### 5. The acceptance tests, unchanged

The three files of the bundle's `tests/` are installed byte for byte at their `install_to` paths. The implementer may add its own unit tests in `tests/test_ticket_ownership_unit.py` only; it may not change the three files. The runner's `verify` checks that (`INSTALLED OK`, reference `unreleased/skills/johnny-project-takeover/references/spec-bundle.md` section 5.6).

### Not in this ticket

- The settled-decision list of the map and T22 (4), a ticket citing the decisions it rests on: with T16 (3) (order item 0c).
- T22 (5), the guard inventory: T12 (order item 0c).
- T22 (6)(a) and (6)(b), the change-record field and the read-back line: ticket 85, with T21 rule (0) (order item 0h).
- T22 (7), several requirement lines, the product map and the ticket-first push: after this ticket (order item 0c).
- Any change to what ticket 83 owns, among them the carried rows of its code review (S83-04 and the notes): ticket 83 is reopened for them after this ticket is integrated (order item 0k).
- The wording of ticket 75 on the digest token (the template's 狀態 row and the dispatch-digest rule of the ticket index): after this ticket, by owner decision "3B" (order item 0i).
- The seat-cost rules ticket (order item 0j).
- Moving the files out of `unreleased/`, applying the release edits, and any change to the published 0.5.0 package: the release ticket of the next version. When it dispatches this ticket, the control plane appends to the carried list of `REQ-20261120-044`: the release moves `ticket_ownership.py` and `ticket-ownership.md` from `unreleased/skills/` to the same path without `unreleased/`, applies the two exact edits in `doc/handoffs/2026/workflow-governance/release-edits/84/` (each old text must occur once at the release base) and deletes that folder, changes the path in the **Reopening** paragraph and the new section of `modules/tickets/TEMPLATE.md`, in `.github/workflows/ci.yml`, in `ci/README.md` and in the constant `TOOL` of `tests/ticket_ownership_support.py`, and rebuilds the publication.
- The carried row "A reopened ticket's boundary" (`REQ-20261120-044`, carried from wave 3, ticket 82 N10): it stays with the boundary gate.

### Decisions, with their evidence

1. **Publication.** No path of this ticket is in the payload: `payload.trees` and `payload.files` (`.claude-plugin/plugin.json:24-46`) list no `unreleased/`, `modules/`, `doc/`, `ci/`, `.github/` or `tests/` path. `--verify-only` compares the payload on disk with the pinned commit, so an edit of `CodeReview.md` or of `skills/` would turn V1 and `tests/test_plugin_publication.py:798-808` red, and `doc/runbooks/release.md:5` says a version is never published twice. Tickets 79 to 82 edited published files before 0.5.0 was released and rebuilt the publication commit (`80-lookup-through-the-index.md:96`, `81-old-and-new-do-not-fight.md:79`); ticket 83, after the release, put its new files under `unreleased/` (`83-spec-bundle-format-lint-runner.md:129`), and no ticket since the release has edited a published file. So the new script and reference wait under `unreleased/` as ticket 83's did (`unreleased/README.md`), and the two published edits wait as files for the next release. With every edit and data file of the bundle applied and a stand-in script, the drafting seat saw at `bfea2256`: `verified e08e82d3373547a5448040638fb22b1810dc9cf3`, and `tests/test_plugin_payload_boundary.py`, `tests/test_plugin_publication.py` and the other files of cell P1 pass (520 cases). The reference avoids inline-code path tokens that would resolve nowhere once it moves into `skills/` (`tests/test_plugin_payload_boundary.py:143-157`).
2. **Ownership by hand (T22), for the three existing files this ticket edits.** `modules/tickets/TEMPLATE.md`: latest owner ticket 75 (`75-own-tickets-follow-the-harness.md:24`); its target rows and the dispatch-digest rule stay as they are, and the two blocks and the pointer to the reopening rule belong to a feature no ticket owns (order item 0h opens 84 for it). `.github/workflows/ci.yml`: ticket 59 created it (`59-ci-linux-windows.md:24`) and no later ticket lists it under `modify`; this adds one step for the gate and leaves 59's steps and their pins (`tests/test_ci_registered_failures.py:309-334`, the checker step stays last) as they are. `ci/README.md`: created by 59 (`:27`), latest owner 78c (`78c-archive-retired-install-lines.md:32`); one paragraph describes the new step, and the registered counts are not touched. In each case the change is new work, not a change to the owner's feature; and reopening is not a listed transition until this ticket is integrated. Ticket 59's own block has no `modify` key, so the gate's grammar cannot read it and the map shows it `UNPARSABLE`; that is why 59 is not in the lookup block above although it created two of these files.
3. **The existing tickets.** A leaf of an integrated ticket is not edited by another ticket, so the map takes each existing ticket's paths from its `johnny-boundary` block and leaves its features empty; the ownership block is required only from a leaf that a diff adds, or whose `johnny-boundary` or `johnny-ownership` block a diff changes (reference sections 4 and 6.3). Run over the real leaves at `bfea2256` with the drafting seat's prototype: 277 ticket leaves; 112 with a readable `johnny-boundary` block, 162 without one, 3 whose block has no `modify` (`59-ci-linux-windows.md`, `61-wave2-end-to-end.md`, `workstation-dispatch/p8r-provider-neutral-executor-routing-r03.md`); none with an ownership block. `document_mutation_gate.read_boundary` gives the same status for every one of the 277 leaves.
4. **One grammar.** The boundary grammar's home is `library/local_orchestration/document_mutation_gate.py:317-377`, which imports pydantic (`:68`). The runner's standard-library copy (`unreleased/skills/johnny-project-takeover/scripts/spec_bundle_runner.py:736-872`) is held equal to it by ticket 83's parity test. The script imports that copy from its own folder instead of writing a third reading; with `-I` the script's folder is not on `sys.path`, so the script adds it before the import. `mypy --strict` resolves the import when the script is checked alone (cell T1; seen with the prototype). The test `test_the_map_reads_a_boundary_block_as_the_boundary_gate_reads_it` compares the map with the gate's own `read_boundary` on eleven blocks.
5. **Decomposition.** One ticket (`skills/johnny-project-takeover/references/ticket-decomposition.md`, Closed decision): one observable closure (a leaf that does not name its overlapping owners is refused at push and at integration, and reopening is the listed route), one implementation owner, one primary boundary (the script and its two bindings), a finite TDD matrix (100 cases) and deterministic verification. The rule texts are exact edits that `install` applies before the seat starts, so they add no seat work. File and line counts are not a criterion. The drafting seat reports a throwaway prototype of 375 lines that passed all 100 cases; it was not kept, so this is the seat's statement, not evidence.
6. **Tier, profile, difficulty.** Strict (above). `implementation-standard` with reviewer `ticket-review` (`doc/runbooks/dispatch-model-profile.md:36-38`, selection rule 2); the manifest's `seat` takes the host values recorded at `doc/runbooks/dispatch-model-profile.md:124-127`. No elevation: the owner's exception for ticket 83 was for that one ticket (order item 0i), and rules 3 and 4 (`:39-45`) are not met. Difficulty medium: git plumbing on two commits, an overlap of path patterns, and a byte-exact generated file.
7. **Where the check is bound, and why it refuses.** The repository has no git commit hook, and `hooks/hooks.json` holds one host `SessionStart` hook, which only prints text. The events a program can bind to are the CI run that every push and pull request starts (`.github/workflows/ci.yml:3-6`) and the integration script, whose `invariant_command` runs on the merged tree before the atomic push and bounces the entry when it fails (`skills/johnny-project-takeover/scripts/integrate.py:35-38`, `:1636-1671`). This repository does not configure the integration script (no integration configuration is committed); it integrates by pushing the integration branch, which starts the same CI run. So the gate is a CI step before the tests, on every push and pull request: the remote runs it whichever tool wrote the files, a red fails the job, and the job's result is cell C1, which ticket 83's completion list required green before integration (`83-spec-bundle-format-lint-runner.md:217`) and this ticket's requires too. The push of the integration branch runs it again on the integrated change (T22 (6)(d)). It is placed before the tests because `tests/test_ci_registered_failures.py:332-334` pins the checker step as the last step. Section 7 of the reference also names the `invariant_command` binding for a project that uses the integration script. What this does not hold: a commit pushed directly to the shared branch is judged after the branch moved, which T22 (5) counts as a report, not a guard. The map check stays red on every later push until the map is rebuilt; a lookup block's red shows only on the push that brings it. The report of seat D84-1 raises this for the control plane.
8. **Where the states and transitions are listed.** Searched at `bfea2256` in `AGENTS.md`, `Workflow.md`, `CodeReview.md`, `skills/`, `template/`, `doc/runbooks/`, the ticket template and the ticket indexes: `specification-ticketing.md:56` (the control plane's state-row transitions), `CodeReview.md:89-90` (§4 item 5), `modules/tickets/TEMPLATE.md:25-30` (the eight states and the digest), `template/modules/tickets/TEMPLATE.md:17` and `template/README.md:68` (when `INTEGRATED` and `DONE` are set; no transition out of `INTEGRATED`). A reopened ticket takes the existing state `PLANNED`, so the target template's list of states does not change. Each old text of the bundle's edits occurs exactly once at `bfea2256` (six of six, the two release edits included).

## 實作範圍、依賴與 ticket elements

### 角色指派（必填）

- 流程／Grill／ticket owner：control plane.
- implementation owner：`implementation-standard` seat in `.worktrees/84-ownership`, started with the model and effort of the manifest's `seat`.
- reviewer：`ticket-review` seat in `.worktrees/84-ownership-review`.
- **Owner override record**：`N/A`
- `ImplementationHandoff`：this ticket and the bundle `doc/handoffs/2026/workflow-governance/bundle/84-1/` at the digest on the state row.
- `ImplementationReturn`：`COMPLETED → ACTION_COMPLETED`／`BLOCKED → HALT`／`CHANGE_DETECTED → REQUIREMENT_CHANGED → Grill`。An acceptance test that cannot pass without contradicting the reference, or the reference contradicting a test, is a `CHANGE_DETECTED` return naming the test and the section; the seat changes neither.

### 前端組合與依賴注入

**N/A reason**：a command-line script; no UI boundary.

- element 路徑：不適用
- 實際原始碼路徑：the paths in the boundary block
- 公開契約／資料模型：the two blocks (reference sections 2 and 3), the map (section 4), the commands, lines and exit codes (section 6).

## TDD 設計

The acceptance tests are written; the seat makes them pass and does not change them.

1. 正常行為：`test_a_new_leaf_whose_lookup_names_every_candidate_passes`, `test_a_revised_leaf_whose_blocks_did_not_change_needs_no_lookup_block`, `test_the_map_lists_every_ticket_leaf_with_its_paths_and_features_byte_for_byte`, `test_the_lookup_prints_the_candidates_in_path_order_and_passes_a_matching_block`, `test_overlap_of_boundary_entries`, `test_the_repository_map_is_fresh`.
2. 規則違反／輸入錯誤：one red case per gate refusal (`LOOKUP_MISSING`, `OWNERSHIP_MISSING`, `OWNERSHIP_UNPARSABLE`, `LOOKUP_UNPARSABLE`, `REASON_MISSING`, `CANDIDATE_MISSING`, `CANDIDATE_EXTRA`, `BOUNDARY_UNREADABLE`, `LEAF_DELETED`, `LEAF_NOT_A_FILE`, `MAP_STALE`), `test_a_stale_map_is_refused_by_the_check`, and the usage errors (exit 3).
3. 外部失敗／fail-closed：a work tree outside git, a base that names no commit and a missing blob (exit 2, no verdict line); an unexpected error, a report that cannot be written, exits 2 and never 1.
4. 回歸保護：the other files of cell P1 pass unchanged, among them `tests/test_ci_registered_failures.py` (pins `ci.yml`), `tests/test_spec_bundle_boundary_parity.py` (holds the runner's grammar that the script imports) and the publication tests; and V1.

### 適用的缺陷類別

| # | 類別 | 是否適用 | 本工單的必要案例 |
| --- | --- | --- | --- |
| 1 | 路徑前綴誤匹配 | 是 | `test_overlap_of_boundary_entries`: equal, a directory against a file, no trailing slash, one character more, case, wildcards that match, do not match and do not cross a slash, sibling and nested directories; the ticket-leaf rule (README, the root template, a JSON file and a nested leaf in the map test) |
| 2 | null／空字串／陣列 | 是 | an empty lookup block (no candidates), an empty reason in three forms, an empty feature, a feature empty after normalisation, an empty leaf path, a map that is absent |
| 3 | 權限繞過 | 是 | a narrowed owner in the same diff (`..._read_at_the_base_and_not_at_the_candidate`), a rename, a deletion, a symbolic link, a block written against an older set of tickets |
| 4 | Token 格式與比較 | 是 | feature names in four spellings, full-width included; leaf paths compared exactly; the map compared byte for byte after CR LF to LF |
| 5 | 錯誤碼是否一致 | 是 | one code per refusal; exits 0, 1, 2 and 3 as reference section 6 states |
| 6 | 例外是否會拋出 | 是 | a git failure and an unwritable report are exit 2 with no verdict line, never a traceback that exits 1 |

## 完成定義與證據

The runner (`unreleased/skills/johnny-project-takeover/scripts/spec_bundle_runner.py`) applies this ticket. The seat runs `check` and `install`, which apply the four edits and install the data and test files before the first line of code, then the groups `tests`, `base`, `checks` and `final` of the manifest, `verify` and `receipt`, as the seat instruction states. Three steps are still by hand until ticket 85 (order item 0i): RED, M1 and the CI readback C1 and C2.

- **RED** (`spec-bundle.md` section 5.4): at the base, in a disposable clone, the three test files of the manifest copied to their `install_to` paths, then `{python} -m pytest tests/test_ticket_ownership_gate.py tests/test_ticket_ownership_map.py -q -p no:cacheprovider` once, its capture written as RED.txt: exit 1, and as many failed as `--collect-only -q` collects from the same two files, none passed, skipped or in error. The drafting seat saw this at `bfea2256`: 100 collected, 100 failed, each with `AssertionError: the script does not exist`.
- **P1**, **T1**, **V1** (`verified e08e82d3373547a5448040638fb22b1810dc9cf3`), **L1**, **O1**, **G1**: the manifest's cells, exit 0. **U1**, **T2**: exit 0 when `tests/test_ticket_ownership_unit.py` exists; the STATEMENT says when it does not. **F0**, **F1**: F1's failure set is a subset of F0's.
- **D1**: the manifest's cell D1 prints exactly these lines, plus `A	tests/test_ticket_ownership_unit.py` when that file exists:

```text
M	.github/workflows/ci.yml
M	ci/README.md
A	doc/handoffs/2026/workflow-governance/release-edits/84/codereview.new
A	doc/handoffs/2026/workflow-governance/release-edits/84/codereview.old
A	doc/handoffs/2026/workflow-governance/release-edits/84/specification-ticketing.new
A	doc/handoffs/2026/workflow-governance/release-edits/84/specification-ticketing.old
M	modules/tickets/TEMPLATE.md
A	modules/tickets/ownership-map.json
A	tests/test_ticket_ownership_gate.py
A	tests/test_ticket_ownership_map.py
A	tests/ticket_ownership_support.py
A	unreleased/skills/johnny-project-takeover/references/ticket-ownership.md
A	unreleased/skills/johnny-project-takeover/scripts/ticket_ownership.py
```

- **VERIFY**: `verify --candidate <candidate>` on this ticket's bundle: exit 0. D1 stays, because a tool does not prove itself.
- **反向突變證據** (M1), each in a disposable clone of the candidate, both acceptance test files run whole, then restored byte for byte. Each change must turn the named test red:
  - the gate reads the other tickets at the candidate → `test_the_other_tickets_are_read_at_the_base_and_not_at_the_candidate`;
  - the gate accepts a listed leaf that is not a candidate → `test_a_listed_leaf_that_is_not_a_candidate_is_refused`;
  - the gate skips deletions → `test_a_deleted_leaf_is_refused`;
  - the gate skips the mode of the candidate → `test_a_leaf_turned_into_a_symbolic_link_is_refused`;
  - the gate judges added leaves only → `test_a_revised_leaf_whose_boundary_grows_needs_its_own_lookup`;
  - the gate accepts an empty reason → `test_a_candidate_without_a_reason_is_refused`;
  - the gate skips the map → `test_a_stale_map_is_refused`;
  - feature names compared without normalisation → `test_a_ticket_that_shares_a_feature_name_is_a_candidate_whatever_the_paths`;
  - overlap compares with case → `test_overlap_of_boundary_entries[case-ignored]`;
  - `forbid` counted as ownership → `test_overlap_of_boundary_entries[forbid-is-not-ownership]`;
  - the map check compares without turning CR LF into LF → `test_a_map_checked_out_with_crlf_line_ends_is_not_stale`;
  - an unexpected error exits 1 → `test_an_unexpected_error_exits_2_and_never_1`.
- **CI evidence** (C1): one run on a commit of this branch with both jobs `success`, the step "Ownership gate of ticket 84" printing `OWNERSHIP PASS` on both, and `ci/check_registered_failures.py` printing no mismatch line on either job.
- **The binding refuses** (C2, after C1): a throwaway branch cut from the candidate, with one commit that adds a ticket leaf without an ownership-lookup block and the rebuilt map; its CI run fails at the step "Ownership gate of ticket 84" on both jobs with a `LOOKUP_MISSING` line, and the later steps do not run. The branch is deleted afterwards. The push waits for the owner's confirmation.
- **Receipt**: built by the runner's `receipt` from the captures in the out directory (RED, the manifest's cells, VERIFY), with `--extra-cell` for M1, C1 and C2 in that order, `--tool` for the three scripts of the ticket 48 checker (`doc/reviews/workflow-governance/evidence/48/receipt_check.py:17-19`), and a `--statement` whose first line is `return:` and which lists each M1 case with the test it turned red, the F0 and F1 failure sets side by side, and the residue removed. It passes P9 (`python -I -X utf8 doc/reviews/workflow-governance/evidence/48/receipt_check.py <receipt> <worktree>`) and then E1 (`evidence_gate.py <receipt> --repo <worktree> --candidate <candidate> --tool skills/johnny-project-takeover/scripts/index_pins.py --tool skills/johnny-project-takeover/scripts/receipt_fence_check.py --evidence-root <out> --require-cell P1 --require-cell T1 --require-cell G1 --require-cell M1 --require-cell F1`), E1 last, as ticket 83's receipt did (`83-spec-bundle-format-lint-runner.md:219`).
- **At integration**: when the integration tip has a ticket leaf whose blocks differ from the candidate's base, the control plane rebuilds the map in the merge (`map --write`) and runs `gate --repo . --base <integration tip> --candidate <merge commit>` on it: exit 0.

## 正式環境移植 SOP

- None. Nothing is published; the publication commit and the marketplace pin do not change (V1).

## 完成回寫

- 實際檔案：`<paths>`
- commit：`<SHA>`
- WorkProgress：不適用
