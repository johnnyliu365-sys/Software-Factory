# 84｜A change goes to the ticket that owns the feature: the ownership block, the map, the refusing lookup, and reopening as a listed transition

| 欄位 | 內容 |
| --- | --- |
| 對應規格 ID | `SPEC-AI-WORKFLOW-WORKFLOW-GOVERNANCE-20260805-01KZ6T8V2R4Y6B8D0F2H4J6M8P`（`REQ-20261120-044` T22 (1), (2), (3), (6)(c)(d); T21 rules (1) and (2); order items 0h, 0k, 0l and 0m） |
| 規格撰寫 AI | control plane; the acceptance tests and the data files of the bundle by the ticket-drafting seat (owner decision "2B") |
| 第一步排查起點 | `doc/context/workflow-governance/main.md` |
| PRD 索引 | `PRD-20261120-044` |
| 需求變更 | `CHG-20261120-044` |
| Sealed Context binding | 不適用 |
| Agent Context binding | ticket revision03 / receipt under `.worktrees/84-ownership-out/` / owner implementation seat / worktree `.worktrees/84-ownership` / branch: the manifest's `branch` / baseline: the manifest's `base` |
| 實作語言 | Python 3.11; the script uses the standard library only（CONTEXT.md Implementation language） |
| Closure revision | 不適用 |
| Strict checker | `mypy --strict --python-version 3.11` (mypy 2.3.0): cells T1 and T2 of the manifest |
| Profile / resource | the manifest's `seat` (`doc/runbooks/dispatch-model-profile.md`) |
| XSS classification | 不適用：no browser, WebView or DOM input |
| 狀態 | `REVIEW_APPROVED`; dispatch=sha256:62fdfc3be3509ebcd7658000a0eca8d84b8ec1d455858cb9e2463b28d4f180aa (`doc/handoffs/2026/workflow-governance/bundle/84-1/manifest.json`)（the token pins the bundle's manifest; revision03 dispatched by `doc/handoffs/2026/workflow-governance/dispatch/JAS-84-1.yaml` after the owner confirmed the read-back, "派", 2026-12-04） |
| 共同基準 | the manifest's `base` |
| 實作者 | `implementation-standard` seat, worktree `.worktrees/84-ownership` |
| 審閱者 | `ticket-review` seat, worktree `.worktrees/84-ownership-review` |
| 責任邊界 | one new script and its reference under `unreleased/`, the repository's git pre-push hook, the generated map, five exact edits of rule, CI and attribute texts (two in the ticket template, one CI step, one CI README paragraph, one `.gitattributes` line), four release-edit files, four acceptance test files (a shared helper among them) and an optional unit-test file of the implementer |
| 禁止修改 | every published path, ticket 83's files, `library/`, the ticket leaves, the requirement, review and runbook trees, the existing lines of `.gitattributes`, the root documents |
| 環境 | `LOCAL` and GitHub Actions on the development repository; nothing is published |

## 邊界宣告（機器可讀，整合前由閘門讀取）

```johnny-boundary
modify = modules/tickets/TEMPLATE.md
modify = .github/workflows/ci.yml
modify = ci/README.md
modify = .gitattributes
create = modules/tickets/ownership-map.json
create = .githooks/pre-push
create = unreleased/skills/johnny-project-takeover/scripts/ticket_ownership.py
create = unreleased/skills/johnny-project-takeover/references/ticket-ownership.md
create = doc/handoffs/2026/workflow-governance/release-edits/84/specification-ticketing.old
create = doc/handoffs/2026/workflow-governance/release-edits/84/specification-ticketing.new
create = doc/handoffs/2026/workflow-governance/release-edits/84/codereview.old
create = doc/handoffs/2026/workflow-governance/release-edits/84/codereview.new
create = tests/ticket_ownership_support.py
create = tests/test_ticket_ownership_map.py
create = tests/test_ticket_ownership_gate.py
create = tests/test_ticket_ownership_push.py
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
feature = repository pre-push hook
```

```johnny-ownership-lookup
candidate = modules/tickets/workflow-governance/18-scrub-before-publication.md | a publication scrub whose boundary covers all of doc/, modules/ and tests/; it owns no ownership block, map, gate or reopening rule
candidate = modules/tickets/workflow-governance/57-state-file-templates.md | it owns the line-ending pin of the state-file templates in .gitattributes and the test that holds it; this adds one line for the hook and leaves that line and that test as they are
candidate = modules/tickets/workflow-governance/62-registered-known-failures.md | it registered CI failures in ci/README.md; the ownership gate step is a feature it does not own
candidate = modules/tickets/workflow-governance/63-short-name-containment.md | it changed path containment and its rows in ci/README.md; the ownership gate is not its feature
candidate = modules/tickets/workflow-governance/65-retire-engine-and-private-router.md | it retired the router library and edited ci/README.md and tests/ for the deletions; it owns no ownership gate
candidate = modules/tickets/workflow-governance/66-retire-bridge.md | it retired the bridge and edited ci/README.md and tests/ for the deletions; it owns no ownership gate
candidate = modules/tickets/workflow-governance/75-own-tickets-follow-the-harness.md | it owns the template's target rows and the dispatch-digest rule, which this ticket leaves unchanged; the ownership blocks and the reopening paragraph are new
candidate = modules/tickets/workflow-governance/78-retire-level2-live-install.md | it retired the Level 2 install chain and updated the registered counts in ci/README.md; it owns no ownership gate
candidate = modules/tickets/workflow-governance/78b-retire-older-installer-line.md | it retired the older installer line and updated the registered counts in ci/README.md; it owns no ownership gate
candidate = modules/tickets/workflow-governance/78c-archive-retired-install-lines.md | it archived the retired install lines and edited ci/README.md; it owns no ownership gate
candidate = modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md | it added the bundle line of .gitattributes and owns the bundle format, lint and runner; this adds one line for the hook after that line and changes none of them
```

The two blocks above are this ticket's own ownership block and ownership-lookup block, in the grammar this ticket defines (bundle file `data/ticket-ownership.md`, sections 2 and 3), as their first use. The candidates were computed at `099896a3` for this revision's boundary block by a throwaway script of the drafting seat (seat D84-2): it read the ticket leaves of `git ls-tree -r -z --full-tree 099896a3 -- modules/tickets` by the rule of reference section 1, read each `johnny-boundary` block with the runner's own `read_block`, and applied the overlap of reference section 3; no other leaf has an ownership block. Revision02 adds 57 and 83, through `.gitattributes`. Cell O1 recomputes them at the candidate.

## 使用者拍板與可觀察結果

Process tier: strict.

The tier is strict because the ticket adds a gate script with its own grammar and exit codes, binds it to a git pre-push hook and to CI, and edits the ticket template (`skills/johnny-project-takeover/references/specification-ticketing.md:58-66`).

**The owner's words**, each verbatim from `doc/requirements/active/2026/workflow-governance/REQ-20261120-044.md`; the bundle's manifest carries the same quotations in `owner_words`:

- row "Owner finding and decision 2026-11-27 (new tickets opened beside their owners; the existing hook did not hold, "通用經驗,要加強")": "這個我做過hook要你先找需求地圖沿原票修改,為什麼沒約束到", then "通用經驗,要加強", and the question "需求地圖本身要放在哪一個環節要求檢查?／開新票之前?";
- row "Owner decisions 2026-12-03 (the first tickets of wave 4, "1B", "2B", "3A", "4A")": "1B" (ticket 84 is the ownership block, the ownership map, the refusing check and the rule text for reopening an integrated ticket), "2B" (the seat that drafts the ticket writes its acceptance tests, and the rule-only review judges them), "3A" (a documents-only change made of exact edits is applied by the runner, and the independent review stays);
- row "Owner decisions 2026-12-03 (ticket 83 after its rule-only review and read-back, "1C", "2A", "3B")": "3B" (ticket 75's wording on the digest token is changed after this ticket makes reopening a listed transition);
- row "Owner decision 2026-12-03 (ticket 84's scope, "A")": "A" (the two blocks live in the ticket leaf and this ticket's own new script checks them; ticket 83's files are not changed);
- row "Owner decision 2026-12-04 (where ticket 84's check binds, "A")": "A" (a git pre-push hook that is a file of the repository runs the same gate on the machine before the push and refuses it on a red; the CI step stays as the second layer; the owner sets `core.hooksPath` once in this checkout with one command the control plane gives).

**The problem.** Today a ticket says which paths it may touch, but nothing says which feature it owns, and nothing refuses a new ticket for a feature another ticket owns. In another project the rule was text shown at every commit, a check in warn mode and a check after the edit, and an agent opened new tickets beside their owners (row of 2026-11-27). `specification-ticketing.md` lists no transition out of `INTEGRATED`, and `CodeReview.md` §4 item 5 names only a follow-up `PLANNED` ticket, so tickets 82 and 77 were reopened by owner overrides (T22 (3)). A check in CI alone judges a push after the shared branch has moved, and the control plane adds a ticket leaf by pushing to the shared branch directly (row of 2026-12-04).

**What the owner will see after this ticket:**

- A new ticket leaf carries an ownership block (the feature names) and an ownership-lookup block (each ticket the script finds overlapping, with one line saying why it is not the owner). The script prints the candidates; the block is not written from memory.
- In a clone where `core.hooksPath` is `.githooks`, `git push` runs the gate on the machine first. A new or revised leaf with a missing block, a missing reason, a candidate left out or a candidate that is not one refuses the push, and so does a map that no longer matches the leaves; the shared branch does not move. A machine with no Python 3.11 or later refuses the push too. `git push --no-verify` skips this check.
- After integration, the owner runs one command in this checkout, `git config core.hooksPath .githooks`, and the control plane shows the hook refusing a push that adds a leaf without its lookup block (H1).
- Every push and pull request also runs the gate in CI before the tests, whatever the machine did. The same reds fail the job.
- The map from feature to owning ticket is a generated file, `modules/tickets/ownership-map.json`, rebuilt by the script and never edited by hand.
- Until existing tickets carry an ownership block, the lookup finds an existing owner by overlapping boundary paths only. No leaf but this one has an ownership block. Of the 278 ticket leaves at `9670241a`, 162 have no `johnny-boundary` block and 3 have one the gate cannot read, so those 165 are never candidates. A new ticket for a feature such a ticket owns, or for a feature whose owner's paths it does not overlap, is not refused by the script; for it the control plane's lookup by hand (order item 0c) stays. Ticket 18's boundary covers whole trees such as `doc/`, `modules/` and `tests/`, so it is a candidate of nearly every new ticket. Adding ownership blocks to the existing tickets is T22 (7)(h), not this ticket.
- The ticket template says that a change to a feature whose ticket is `INTEGRATED` reopens that ticket, and the reference says what its state row looks like.
- The published 0.5.0 commit does not change: `--verify-only` still prints `verified e08e82d3373547a5448040638fb22b1810dc9cf3`.

The bundle is `doc/handoffs/2026/workflow-governance/bundle/84-1/`. Its files are the contract; this leaf does not restate them.

### 1. The ownership block and the map (T22 (1))

The grammar of the ownership block and of the map, and how existing tickets enter the map, are sections 1, 2 and 4 of the reference `data/ticket-ownership.md`, installed whole to `unreleased/skills/johnny-project-takeover/references/ticket-ownership.md`. The paths a ticket owns have one home, its `johnny-boundary` block; the ownership block holds feature names only (T21 rule (2)). The implementer runs `map --write` and commits the map at the candidate. The acceptance tests are `tests/test_ticket_ownership_map.py`. T22 (1) asks that the map be pinned like an index (T3). The map is generated from the leaves, so it is held by recomputation and not by a stored digest. `map --check`, and the gate at every run, build it again and refuse a map that differs (reference section 4), on the machine at push and in CI. Those are T3's blocking check and its CI backstop. The map gets no `index_pins.py` pin. The read-back before dispatch states this reading to the owner.

### 2. The refusing lookup (T22 (2))

`unreleased/skills/johnny-project-takeover/scripts/ticket_ownership.py`, standard library only, with the commands `map`, `lookup`, `gate` and `pre-push` exactly as section 6 of the reference states. Overlap of paths and the comparison of feature names are section 3. The acceptance tests are `tests/test_ticket_ownership_gate.py` and the lookup tests of `tests/test_ticket_ownership_map.py`.

### 3. Reopening is a listed transition (T22 (3))

The rule, the state row of a reopened ticket and its digest token are section 5 of the reference. The repository's own template points to it (`data/template-state.old` to `data/template-state.new`) and gains the two blocks (`data/template-blocks.old` to `data/template-blocks.new`). `CodeReview.md` §4 item 5 and the records paragraph of `specification-ticketing.md` are published files; their exact edits are installed as files for the next release (`data/release-*`, installed under `doc/handoffs/2026/workflow-governance/release-edits/84/`) and are not applied now (decision 1). `Workflow.md`, `template/modules/tickets/TEMPLATE.md` and the ticket index `modules/tickets/workflow-governance/README.md` list no transition out of `INTEGRATED` and name no follow-up ticket, so they are not edited (decision 8).

### 4. Where the check runs (T22 (6)(c) and (6)(d); order item 0l)

Two layers run the same gate. On the machine: the hook `.githooks/pre-push` (`data/pre-push`, installed whole), which runs the script's `pre-push` command (reference section 6.5), and one line of `.gitattributes` (`data/gitattributes.old` to `data/gitattributes.new`) so that the hook is checked out with LF on every machine. The runner copies bytes and sets no mode, so the seat runs `git update-index --chmod=+x .githooks/pre-push` before its commit; the test `test_the_hook_is_in_the_index_as_an_executable_file_without_cr` holds the mode `100755`. On the remote: a step before the tests in `.github/workflows/ci.yml` (`data/ci-yml.old` to `data/ci-yml.new`) and one paragraph in `ci/README.md` (`data/ci-readme.old` to `data/ci-readme.new`). Section 7 of the reference states the three points (the hook, CI, integration); decision 7 gives the evidence. The acceptance tests are `tests/test_ticket_ownership_push.py`.

### 5. The acceptance tests, unchanged

The four files of the bundle's `tests/` are installed byte for byte at their `install_to` paths. The implementer may add its own unit tests in `tests/test_ticket_ownership_unit.py` only; it may not change the four files. The runner's `verify` checks that (`INSTALLED OK`, reference `unreleased/skills/johnny-project-takeover/references/spec-bundle.md` section 5.6).

### Not in this ticket

- The settled-decision list of the map and T22 (4), a ticket citing the decisions it rests on: with T16 (3) (order item 0c).
- T22 (5), the guard inventory: T12 (order item 0c).
- T22 (6)(a) and (6)(b), the change-record field and the read-back line: ticket 85, with T21 rule (0) (order item 0h).
- T22 (7), several requirement lines, the product map and the ticket-first push: after this ticket (order item 0c).
- Any change to what ticket 83 owns, among them the carried rows of its code review (S83-04 and the notes): ticket 83 is reopened for them after this ticket is integrated (order item 0k).
- The wording of ticket 75 on the digest token (the template's 狀態 row and the dispatch-digest rule of the ticket index): after this ticket, by owner decision "3B" (order item 0i).
- The seat-cost rules ticket (order item 0j).
- Moving the files out of `unreleased/`, applying the release edits, and any change to the published 0.5.0 package: the release ticket of the next version. When it dispatches this ticket, the control plane appends to the carried list of `REQ-20261120-044`: the release moves `ticket_ownership.py` and `ticket-ownership.md` from `unreleased/skills/` to the same path without `unreleased/`, applies the two exact edits in `doc/handoffs/2026/workflow-governance/release-edits/84/` (each old text must occur once at the release base) and deletes that folder, changes the path in the **Reopening** paragraph and the new section of `modules/tickets/TEMPLATE.md`, in `.github/workflows/ci.yml`, in `.githooks/pre-push`, in `ci/README.md` and in the constant `TOOL` of `tests/ticket_ownership_support.py`, and rebuilds the publication.
- A check that a clone has `core.hooksPath` set. Such a check can only report, so it belongs with the guard inventory (T22 (5), T12, order item 0c); a clone without the setting is still judged by the CI step.
- The carried row "A reopened ticket's boundary" (`REQ-20261120-044`, carried from wave 3, ticket 82 N10): it stays with the boundary gate.

### Decisions, with their evidence

1. **Publication.** No path of this ticket is in the payload: `payload.trees` and `payload.files` (`.claude-plugin/plugin.json:24-46`) list no `unreleased/`, `modules/`, `doc/`, `ci/`, `.github/`, `.githooks/` or `tests/` path, nor `.gitattributes`. `--verify-only` compares the payload on disk with the pinned commit, so an edit of `CodeReview.md` or of `skills/` would turn V1 and `tests/test_plugin_publication.py:798-808` red, and `doc/runbooks/release.md:5` says a version is never published twice. Tickets 79 to 82 edited published files before 0.5.0 was released and rebuilt the publication commit (`80-lookup-through-the-index.md:96`, `81-old-and-new-do-not-fight.md:79`); ticket 83, after the release, put its new files under `unreleased/` (`83-spec-bundle-format-lint-runner.md:129`), and no ticket since the release has edited a published file. So the new script and reference wait under `unreleased/` as ticket 83's did (`unreleased/README.md`), and the two published edits wait as files for the next release. With every edit and data file of the bundle applied and a stand-in script, the drafting seat saw at `bfea2256`: `verified e08e82d3373547a5448040638fb22b1810dc9cf3`, and `tests/test_plugin_payload_boundary.py`, `tests/test_plugin_publication.py` and the other files of cell P1 pass (520 cases). Seat D84-2 saw the same at `099896a3` with revision02's edits and data files, the hook among them: `verified e08e82d3373547a5448040638fb22b1810dc9cf3`, and `tests/test_ticket_ownership_push.py` with the files of cell P1 other than the gate and map tests pass (582 cases, 1101 subtests). `.githooks` is a new top-level folder, so it is not shipped; `test_the_declared_payload_is_a_list_not_a_remainder` (`tests/test_plugin_payload_boundary.py:227-238`) passes with it. The reference avoids inline-code path tokens that would resolve nowhere once it moves into `skills/` (`tests/test_plugin_payload_boundary.py:143-157`).
2. **Ownership by hand (T22), for the four existing files this ticket edits.** `modules/tickets/TEMPLATE.md`: latest owner ticket 75 (`75-own-tickets-follow-the-harness.md:24`); its target rows and the dispatch-digest rule stay as they are, and the two blocks and the pointer to the reopening rule belong to a feature no ticket owns (order item 0h opens 84 for it). `.github/workflows/ci.yml`: ticket 59 created it (`59-ci-linux-windows.md:24`) and no later ticket lists it under `modify`; this adds one step for the gate and leaves 59's steps and their pins (`tests/test_ci_registered_failures.py:309-334`, the checker step stays last) as they are. `ci/README.md`: created by 59 (`:27`), latest owner 78c (`78c-archive-retired-install-lines.md:32`); one paragraph describes the new step, and the registered counts are not touched. `.gitattributes`: latest owner ticket 83 (`83-spec-bundle-format-lint-runner.md:28`), which added its bundle line beside ticket 57's line (`57-state-file-templates.md:30`) as new work (`83-spec-bundle-format-lint-runner.md:130`); this adds one line for the hook after 83's line and leaves 57's line, 83's line and the test that pins the file (`tests/test_state_file_templates.py:567-572`, which counts 57's line once and keeps the existing lines) as they are. `.githooks/pre-push` is a new file in a folder no ticket owns. In each case the change is new work, not a change to the owner's feature; and reopening is not a listed transition until this ticket is integrated. Ticket 59's own block has no `modify` key, so the gate's grammar cannot read it and the map shows it `UNPARSABLE`; that is why 59 is not in the lookup block above although it created two of these files.
3. **The existing tickets.** A leaf of an integrated ticket is not edited by another ticket, so the map takes each existing ticket's paths from its `johnny-boundary` block and leaves its features empty; the ownership block is required only from a leaf that a diff adds, or whose `johnny-boundary` or `johnny-ownership` block a diff changes (reference sections 4 and 6.3). Run over the real leaves at `bfea2256` with the drafting seat's prototype: 277 ticket leaves; 112 with a readable `johnny-boundary` block, 162 without one, 3 whose block has no `modify` (`59-ci-linux-windows.md`, `61-wave2-end-to-end.md`, `workstation-dispatch/p8r-provider-neutral-executor-routing-r03.md`); none with an ownership block. `document_mutation_gate.read_boundary` gives the same status for every one of the 277 leaves. At `099896a3` the leaves are 278, this one among them, and the runner's `read_block` gives the same counts for the 277 others (seat D84-2).
4. **One grammar.** The boundary grammar's home is `library/local_orchestration/document_mutation_gate.py:317-377`, which imports pydantic (`:68`). The runner's standard-library copy (`unreleased/skills/johnny-project-takeover/scripts/spec_bundle_runner.py:736-872`) is held equal to it by ticket 83's parity test. The script imports that copy from its own folder instead of writing a third reading; with `-I` the script's folder is not on `sys.path`, so the script adds it before the import. `mypy --strict` resolves the import when the script is checked alone (cell T1; seen with the prototype). The test `test_the_map_reads_a_boundary_block_as_the_boundary_gate_reads_it` compares the map with the gate's own `read_boundary` on eleven blocks.
5. **Decomposition.** One ticket (`skills/johnny-project-takeover/references/ticket-decomposition.md`, Closed decision): one observable closure (a leaf that does not name its overlapping owners is refused at push on the machine, at push on the remote and at integration, and reopening is the listed route), one implementation owner, one primary boundary (the script and its bindings), a finite TDD matrix (135 cases) and deterministic verification. The rule texts are exact edits that `install` applies before the seat starts, so they add no seat work. File and line counts are not a criterion. The drafting seat reports a throwaway prototype of 375 lines that passed all 100 cases; it was not kept, so this is the seat's statement, not evidence. Seat D84-2 ran the 32 cases of `tests/test_ticket_ownership_push.py` green with the bundle's hook and a throwaway stand-in script whose `pre-push` follows reference section 6.5 over a reduced gate; not kept either.
6. **Tier, profile, difficulty.** Strict (above). `implementation-standard` with reviewer `ticket-review` (`doc/runbooks/dispatch-model-profile.md:36-38`, selection rule 2); the manifest's `seat` takes the host values recorded at `doc/runbooks/dispatch-model-profile.md:124-127`. No elevation: the owner's exception for ticket 83 was for that one ticket (order item 0i), and rules 3 and 4 (`:39-45`) are not met. Difficulty medium: git plumbing on two commits, an overlap of path patterns, a byte-exact generated file, and git's pre-push lines; the hook is a fixed file of the bundle.
7. **Where the check is bound, and why it refuses (order item 0l).** Revision01 bound the gate to CI only, and a commit pushed directly to the shared branch was judged after the branch had moved, which T22 (5) counts as a report, not a guard. The owner chose two layers (row of 2026-12-04, "A"). T22 (6)(c) says "at commit"; the binding chosen is at push, the last local event before the shared branch moves (order item 0l).
   - **On the machine, the hook.** git runs a pre-push hook with the refs it is about to push on standard input, before it sends anything, and refuses the whole push when the hook exits other than 0. The drafting seat saw this with git 2.54.0.windows.1: a hook that exits 1 left a bare remote at its old commit, under `git push` and under `git push --dry-run`; and the bundle's hook with a stand-in script refused a push that added a leaf without its lookup block and let a clean one through (the end-to-end cases of `tests/test_ticket_ownership_push.py`). The repository has no git hook today, and `hooks/hooks.json` holds one host `SessionStart` hook, which only prints text, so this is the first. It is a file of the repository, so every clone gets it with the commit; it is active only where `core.hooksPath` names `.githooks` (H1 sets it in this checkout). It holds a push from such a clone whichever tool wrote the files, the control plane's direct push of a ticket leaf among them, and it fails closed: no Python 3.11, a malformed line, a remote commit this clone has not fetched and a new branch whose commit has no parent and holds a ticket tree refuse the push. It does not hold a clone without the setting or `git push --no-verify`.
   - **On the remote, the CI step.** A step before the tests on every push and pull request (`.github/workflows/ci.yml:3-6`): the remote runs it whatever the machine did, a red fails the job, and the job's result is cell C1, which ticket 83's completion list required green before integration (`83-spec-bundle-format-lint-runner.md:217`) and this ticket's requires too. This repository does not configure the integration script (no integration configuration is committed); it integrates by pushing the integration branch, which starts the same CI run on the integrated change (T22 (6)(d)). The step is placed before the tests because `tests/test_ci_registered_failures.py:332-334` pins the checker step as the last step. Section 7 of the reference also names the `invariant_command` binding (`skills/johnny-project-takeover/scripts/integrate.py:35-38`, `:1636-1671`) for a project that uses the integration script.
   - **What neither holds.** A push with `--no-verify`, from a clone without the setting, or from a linked worktree whose branch does not hold `.githooks/pre-push`, is judged only by CI after the branch has moved: a report, not a guard. The setting is shared by the worktrees of a clone, but git runs the hook file of the worktree's own checkout (seen by the rule-only review with git 2.54.0.windows.1). A seat worktree cut from a base before this ticket's integration is such a worktree. The remote does not refuse a push; branch protection would, and the owner chose earlier not to turn it on (row of 2026-12-04, option "C"). A commit that is never pushed is judged by neither. On CI the map check stays red on every later push until the map is rebuilt, while a lookup block's red shows only on the push that brings it.
   - **The base.** Both layers judge a moved branch from the commit it moved from and a new branch from the first parent of its commit, the rule stated once in reference section 6.5. So a leaf added by an earlier commit of a new branch is not judged when that branch is first pushed. It is judged, on the machine and in CI, when the branch moves the shared branch, whose base is the commit it moved from (`test_a_moved_branch_is_judged_over_every_commit_since_the_remote_commit`, `test_a_leaf_added_before_the_last_commit_of_the_range_is_judged`). T22 (2) holds at the move of the shared branch, not at the first push of a new branch. A new branch whose commit has no parent fails the CI step (`git rev-parse HEAD^1` fails). The hook does not judge it when its tree has no entry under modules/tickets, which holds no ticket leaf and no map: `SKIP <ref>: no ticket tree`. A release's publication branch is such a commit (`refs/heads/publication-0.5.0` is one commit without a parent), and its tree holds no workflow file, so it starts no CI run. A parentless new branch whose tree has that entry stays a fault of the hook (reference section 6.5).
8. **Where the states and transitions are listed.** Searched at `bfea2256` in `AGENTS.md`, `Workflow.md`, `CodeReview.md`, `skills/`, `template/`, `doc/runbooks/`, the ticket template and the ticket indexes: `specification-ticketing.md:56` (the control plane's state-row transitions), `CodeReview.md:89-90` (§4 item 5), `modules/tickets/TEMPLATE.md:25-30` (the eight states and the digest), `template/modules/tickets/TEMPLATE.md:17` and `template/README.md:68` (when `INTEGRATED` and `DONE` are set; no transition out of `INTEGRATED`). A reopened ticket takes the existing state `PLANNED`, so the target template's list of states does not change. Each old text of the bundle's edits occurs exactly once at `099896a3` (seven of seven, the two release edits and the `.gitattributes` edit included).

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

1. 正常行為：`test_a_new_leaf_whose_lookup_names_every_candidate_passes`, `test_a_revised_leaf_whose_blocks_did_not_change_needs_no_lookup_block`, `test_the_map_lists_every_ticket_leaf_with_its_paths_and_features_byte_for_byte`, `test_the_lookup_prints_the_candidates_in_path_order_and_passes_a_matching_block`, `test_overlap_of_boundary_entries`, `test_the_repository_map_is_fresh`, `test_a_moved_branch_with_a_clean_change_passes`, `test_a_new_branch_is_judged_from_the_first_parent_of_its_commit`, `test_several_lines_are_judged_in_order`, `test_a_new_branch_whose_commit_has_no_parent_and_no_ticket_tree_is_not_judged`, `test_the_hook_lets_a_clean_change_through`, `test_the_hook_passes_over_a_python_that_fails_and_takes_the_next`.
2. 規則違反／輸入錯誤：one red case per gate refusal (`LOOKUP_MISSING`, `OWNERSHIP_MISSING`, `OWNERSHIP_UNPARSABLE`, `LOOKUP_UNPARSABLE`, `REASON_MISSING`, `CANDIDATE_MISSING`, `CANDIDATE_EXTRA`, `BOUNDARY_UNREADABLE`, `LEAF_NOT_A_FILE`, `MAP_STALE`), `test_a_deleted_leaf_is_not_judged`, `test_a_stale_map_is_refused_by_the_check`, a moved and a new branch refused at `pre-push`, `test_the_hook_refuses_a_push_that_brings_a_leaf_without_its_lookup_block`, a deletion and a ref outside refs/heads not judged, and the usage errors of every command (exit 3).
3. 外部失敗／fail-closed：a work tree outside git, a base that names no commit and a missing blob (exit 2, no verdict line); an unexpected error, a report that cannot be written, exits 2 and never 1; at `pre-push`, a malformed line, a remote commit not fetched and a new branch whose commit has no parent and holds a ticket tree (exit 2, nothing on standard output); a hook that finds no Python 3.11 refuses the push.
4. 回歸保護：the other files of cell P1 pass unchanged, among them `tests/test_ci_registered_failures.py` (pins `ci.yml`), `tests/test_spec_bundle_boundary_parity.py` (holds the runner's grammar that the script imports), `tests/test_state_file_templates.py` (pins `.gitattributes`), the payload boundary and publication tests (a new top-level folder, `.githooks`) and `tests/test_tracked_path_length.py`; and V1. The hook in this repository: `test_the_hook_is_in_the_index_as_an_executable_file_without_cr`, `test_the_hook_is_checked_out_with_lf_line_ends`.

### 適用的缺陷類別

| # | 類別 | 是否適用 | 本工單的必要案例 |
| --- | --- | --- | --- |
| 1 | 路徑前綴誤匹配 | 是 | `test_overlap_of_boundary_entries`: equal, a directory against a file, no trailing slash, one character more, case, wildcards that match, do not match and do not cross a slash, sibling and nested directories; the ticket-leaf rule (README, the root template, a JSON file and a nested leaf in the map test); a remote ref under refs/heads-old is not a branch |
| 2 | null／空字串／陣列 | 是 | an empty lookup block (no candidates), an empty reason in three forms, an empty feature, a feature empty after normalisation, an empty leaf path, a map that is absent; empty `pre-push` input, an empty line |
| 3 | 權限繞過 | 是 | a narrowed owner in the same diff (`..._read_at_the_base_and_not_at_the_candidate`), a rename, a deletion, a symbolic link, a block written against an older set of tickets; a new branch judged from its first parent and not from nothing, and a parentless one skipped only when its tree has no ticket tree; a Python that exists and fails is passed over, and no Python refuses the push; `--no-verify` and a clone without the setting are left to CI (decision 7) |
| 4 | Token 格式與比較 | 是 | feature names in four spellings, full-width included; leaf paths compared exactly; the map compared byte for byte after CR LF to LF; object ids of 40 or 64 lower-case hex digits, one length per line (short, upper-case and mixed lengths are faults) |
| 5 | 錯誤碼是否一致 | 是 | one code per refusal; exits 0, 1, 2 and 3 as reference section 6 states, `pre-push` included; the hook exits with the script's exit |
| 6 | 例外是否會拋出 | 是 | a git failure and an unwritable report are exit 2 with no verdict line, never a traceback that exits 1; a `pre-push` fault after a judged line prints nothing on standard output |

## 完成定義與證據

The runner (`unreleased/skills/johnny-project-takeover/scripts/spec_bundle_runner.py`) applies this ticket. The seat runs `check` and `install`, which apply the five edits and install the data and test files before the first line of code, then sets the hook's mode (section 4), then runs the groups `tests`, `base`, `checks` and `final` of the manifest, `verify` and `receipt`, as the seat instruction states. Three steps are still by hand until ticket 85 (order item 0i): RED, M1 and the CI readback C1 and C2. H1 is by hand after integration.

- **RED** (`spec-bundle.md` section 5.4): at the base, in a disposable clone, the four test files of the manifest copied to their `install_to` paths, then `{python} -m pytest tests/test_ticket_ownership_gate.py tests/test_ticket_ownership_map.py tests/test_ticket_ownership_push.py -q -p no:cacheprovider` once, its capture written as RED.txt: exit 1, and as many failed as `--collect-only -q` collects from the same three files, none passed, skipped or in error. The rule-only review (RR84-1) saw this at `9670241a` with the tests of this revision: 135 collected, 135 failed; 128 with `AssertionError: the script does not exist`, 5 with `AssertionError: the hook does not exist`, 1 with `AssertionError: the hook is not in the index`, and 1 where `git check-attr` gives `eol: unspecified` for the hook.
- **P1**, **T1**, **V1** (`verified e08e82d3373547a5448040638fb22b1810dc9cf3`), **L1**, **O1**, **G1**: the manifest's cells, exit 0. **U1**, **T2**: exit 0 when `tests/test_ticket_ownership_unit.py` exists; the STATEMENT says when it does not. **F0**, **F1**: F1's failure set is a subset of F0's.
- **D1**: the manifest's cell D1 prints exactly these lines, plus `A	tests/test_ticket_ownership_unit.py` when that file exists:

```text
M	.gitattributes
A	.githooks/pre-push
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
A	tests/test_ticket_ownership_push.py
A	tests/ticket_ownership_support.py
A	unreleased/skills/johnny-project-takeover/references/ticket-ownership.md
A	unreleased/skills/johnny-project-takeover/scripts/ticket_ownership.py
```

- **VERIFY**: `verify --candidate <candidate>` on this ticket's bundle: exit 0. D1 stays, because a tool does not prove itself.
- **反向突變證據** (M1), each in a disposable clone of the candidate, the three acceptance test files run whole, then restored byte for byte. Each change must turn the named test red:
  - the gate reads the other tickets at the candidate → `test_the_other_tickets_are_read_at_the_base_and_not_at_the_candidate`;
  - the gate diffs from the candidate's first parent in place of `--base` → `test_a_leaf_added_before_the_last_commit_of_the_range_is_judged`;
  - the gate takes the candidates from the map file at the base → `test_the_candidates_come_from_the_leaves_and_not_from_a_stale_map`;
  - the gate accepts a listed leaf that is not a candidate → `test_a_listed_leaf_that_is_not_a_candidate_is_refused`;
  - the gate refuses a deleted leaf → `test_a_deleted_leaf_is_not_judged`;
  - the gate skips the mode of the candidate → `test_a_leaf_turned_into_a_symbolic_link_is_refused`;
  - the gate judges added leaves only → `test_a_revised_leaf_whose_boundary_grows_needs_its_own_lookup`;
  - the gate accepts an empty reason → `test_a_candidate_without_a_reason_is_refused`;
  - the gate skips the map → `test_a_stale_map_is_refused`;
  - feature names compared without normalisation → `test_a_ticket_that_shares_a_feature_name_is_a_candidate_whatever_the_paths`;
  - overlap compares with case → `test_overlap_of_boundary_entries[case-ignored]`;
  - `forbid` counted as ownership → `test_overlap_of_boundary_entries[forbid-is-not-ownership]`;
  - the map check compares without turning CR LF into LF → `test_a_map_checked_out_with_crlf_line_ends_is_not_stale`;
  - an unexpected error exits 1 → `test_an_unexpected_error_exits_2_and_never_1`;
  - `pre-push` judges a deletion → `test_a_deletion_is_not_judged`;
  - `pre-push` takes the candidate itself as the base of a new branch → `test_a_new_branch_is_judged_from_the_first_parent_of_its_commit`;
  - `pre-push` judges a moved branch from the candidate's first parent in place of the remote oid → `test_a_moved_branch_is_judged_over_every_commit_since_the_remote_commit`;
  - `pre-push` tests the remote ref against refs/heads without the slash → `test_a_ref_outside_refs_heads_is_not_judged[prefix-without-slash]`;
  - `pre-push` prints each line as soon as it is judged → `test_a_remote_commit_unknown_here_is_a_fault_and_nothing_is_printed`;
  - `pre-push` skips every parentless new branch, with or without a ticket tree → `test_a_new_branch_whose_commit_has_no_parent_and_holds_a_ticket_tree_is_a_fault`;
  - `pre-push` exits 0 whatever its gates gave → `test_a_moved_branch_with_a_leaf_without_its_lookup_block_is_refused`;
  - the hook takes the first Python that exists without running it (`command -v` in place of the version check) → `test_the_hook_passes_over_a_python_that_fails_and_takes_the_next[python]`;
  - the hook's last line `exit 2` becomes `exit 0` → `test_a_hook_that_finds_no_python_refuses_the_push`;
  - the hook's mode in the index is `100644` → `test_the_hook_is_in_the_index_as_an_executable_file_without_cr`.
- **CI evidence** (C1): one run on a commit of this branch with both jobs `success`, the step "Ownership gate of ticket 84" printing `OWNERSHIP PASS` on both, `tests/test_ticket_ownership_push.py` passing on both (the hook run by git on Linux and on Windows), and `ci/check_registered_failures.py` printing no mismatch line on either job.
- **The binding refuses** (C2, after C1): a throwaway branch cut from the candidate, with one commit that adds a ticket leaf without an ownership-lookup block and the rebuilt map; its CI run fails at the step "Ownership gate of ticket 84" on both jobs with a `LOOKUP_MISSING` line, and the later steps do not run. The branch is pushed with `git push --no-verify`, so that a hook active in the pushing clone does not stop it before CI sees it. The branch is deleted afterwards. The push waits for the owner's confirmation.
- **Receipt**: built by the runner's `receipt` from the captures in the out directory (RED, the manifest's cells, VERIFY), with `--extra-cell` for M1, C1 and C2 in that order, `--tool` for the three scripts of the ticket 48 checker (`doc/reviews/workflow-governance/evidence/48/receipt_check.py:17-19`), and a `--statement` whose first line is `return:` and which lists each M1 case with the test it turned red, the F0 and F1 failure sets side by side, and the residue removed. It passes P9 (`python -I -X utf8 doc/reviews/workflow-governance/evidence/48/receipt_check.py <receipt> <worktree>`) and then E1 (`evidence_gate.py <receipt> --repo <worktree> --candidate <candidate> --tool skills/johnny-project-takeover/scripts/index_pins.py --tool skills/johnny-project-takeover/scripts/receipt_fence_check.py --evidence-root <out> --require-cell P1 --require-cell T1 --require-cell G1 --require-cell M1 --require-cell F1`), E1 last, as ticket 83's receipt did (`83-spec-bundle-format-lint-runner.md:219`).
- **At integration**: in the merge, the control plane runs `map --repo . --check`. When it exits 1, the control plane runs `map --repo . --write` and commits the map in the merge. Then it runs `gate --repo . --base <integration tip> --candidate <merge commit>` on it: exit 0.
- **The hook is active here** (H1, after integration, by hand): the owner runs in this checkout the one command the control plane gives, `git config core.hooksPath .githooks`. The control plane reads it back with `git config --get core.hooksPath`: `.githooks`. Then it cuts a local throwaway branch from the integrated commit, commits a ticket leaf without an ownership-lookup block and the rebuilt map, and runs `git push --dry-run origin <branch>:refs/heads/<branch>`: a non-zero exit, with `LOOKUP_MISSING <leaf>: no johnny-ownership-lookup block` and `PUSH FAIL (1)` in its output. `git ls-remote origin refs/heads/<branch>` then prints nothing, and the local branch is deleted. `--dry-run` sends nothing; git runs the pre-push hook under it (seen by the drafting seat with git 2.54.0.windows.1). The captures go to the integration record; the receipt is built before integration and does not hold H1.

## 正式環境移植 SOP

- None. Nothing is published; the publication commit and the marketplace pin do not change (V1).

## 完成回寫

- 實際檔案：`<paths>`
- commit：`<SHA>`
- WorkProgress：不適用
