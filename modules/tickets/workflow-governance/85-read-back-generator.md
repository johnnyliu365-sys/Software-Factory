# 85｜Before a dispatch the owner reads what will be built: the read-back generator and the writer of the confirmation record

| 欄位 | 內容 |
| --- | --- |
| 對應規格 ID | `SPEC-AI-WORKFLOW-WORKFLOW-GOVERNANCE-20260805-01KZ6T8V2R4Y6B8D0F2H4J6M8P`（`REQ-20261120-044` T21 rule (0), T22 (6)(b); order items 0b, 0c, 0h, 0q, 0r, 0t, 0v, 0w, 0x, 0y and 0z, as revision04's leaf names them; revision05: order item 0ak, item 5 of its table, and order item 0ap, part 2 of its sample and question 3） |
| 規格撰寫 AI | revision05: the ticket-drafting seat D85-5, from the control plane's brief, with the acceptance tests and the data files of bundle `85-2`; revisions 01 to 04 and bundle `85-1` as revision04's leaf at `41430d2d60f13fde7314dd1c1b93007672c702fe` names them (owner decision "2B") |
| 第一步排查起點 | `doc/context/workflow-governance/main.md` |
| PRD 索引 | `PRD-20261120-044` |
| 需求變更 | `CHG-20261120-044` |
| Sealed Context binding | 不適用 |
| Agent Context binding | ticket revision06 / receipt under the `out_dir` that the dispatch of revision06 names (the receipts of revision04 stay as returned) / owner implementation seat, a new agent / worktree: the working copy under `.worktrees/` that the dispatch names, not one of revision04 / branch: the manifest's `branch` / baseline: the manifest's `base` |
| 實作語言 | Python 3.11; the script uses the standard library only（CONTEXT.md Implementation language） |
| Closure revision | revision06, which is revision05 with the exact fixes of the rule-only review RR85-5 (S85R5-01 to S85R5-15); revision05 was never dispatched. It is a new closure revision of a ticket reopened from `INTEGRATED` (`skills/johnny-project-takeover/references/ticket-ownership.md` section 5, items 1 and 4); its first code review is its initial review, and the count of reviews starts again (`CodeReview.md` §5, rule-review-label). Closure revision04 was that of the first dispatch |
| Strict checker | `mypy --strict --python-version 3.11` (mypy 2.3.0): cells T1 and T2 of the manifest |
| Profile / resource | the manifest's `seat` (`doc/runbooks/dispatch-model-profile.md`) |
| XSS classification | 不適用：no browser, WebView or DOM input; the script writes a text file and a JSON file and renders nothing |
| 狀態 | `PLANNED`; reopened from `INTEGRATED` at `a1ea35d91a492a15b0a84ddbc949b192bfca9bb1`; reason: the read-back shows each open row of the project's list of cases to test with the bundle's answer to it, before the confirmation, as order items 0ak (item 5) and 0ap (question 3) of REQ-20261120-044 ask and finding S83R11-03 of the rule-only review of ticket 83 requires |
| 共同基準 | the manifest's `base` |
| 實作者 | `implementation-standard` seat, a new agent, in the working copy of the Agent Context binding |
| 審閱者 | `ticket-review` seat |
| 責任邊界 | the new script and its reference as they read after the next release, and one kept release edit, all in the folder `doc/handoffs/2026/workflow-governance/release-edits/85/`; a test helper, two acceptance test files and an optional unit-test file of the implementer |
| 禁止修改 | every published path, `unreleased/`, the files of tickets 83, 84, 87 to 90 and 92, the acceptance tests and helpers of the spec bundle tools, `library/`, `modules/`, `ci/`, `.github/`, `.githooks/`, the root documents |
| 環境 | `LOCAL` and GitHub Actions on the development repository; nothing is published |

## 邊界宣告（機器可讀，整合前由閘門讀取）

```johnny-boundary
modify = doc/handoffs/2026/workflow-governance/release-edits/85/spec_bundle_readback.py
create = doc/handoffs/2026/workflow-governance/release-edits/85/spec_bundle_readback.py
create = doc/handoffs/2026/workflow-governance/release-edits/85/spec-bundle-readback.md
create = doc/handoffs/2026/workflow-governance/release-edits/85/scripts-readme-readback.old
create = doc/handoffs/2026/workflow-governance/release-edits/85/scripts-readme-readback.new
create = tests/spec_bundle_readback_cases_support.py
create = tests/test_spec_bundle_readback_cases_block.py
create = tests/test_spec_bundle_readback_cases_kept.py
create = tests/test_spec_bundle_readback_cases_unit.py
forbid = skills/
forbid = .claude-plugin/
forbid = commands/
forbid = template/
forbid = hooks/
forbid = library/
forbid = modules/
forbid = unreleased/
forbid = ci/
forbid = .github/
forbid = .githooks/
forbid = doc/requirements/
forbid = doc/reviews/
forbid = doc/runbooks/
forbid = doc/handoffs/2026/workflow-governance/bundle/
forbid = doc/handoffs/2026/workflow-governance/dispatch/
forbid = doc/handoffs/2026/workflow-governance/release-edits/83/
forbid = doc/handoffs/2026/workflow-governance/release-edits/84/
forbid = doc/handoffs/2026/workflow-governance/release-edits/87/
forbid = doc/handoffs/2026/workflow-governance/release-edits/88/
forbid = doc/handoffs/2026/workflow-governance/release-edits/89/
forbid = doc/handoffs/2026/workflow-governance/release-edits/90/
forbid = doc/handoffs/2026/workflow-governance/release-edits/92/
forbid = tests/spec_bundle_support.py
forbid = tests/spec_bundle_readback_support.py
forbid = tests/spec_bundle_cases_support.py
forbid = tests/ticket_ownership_support.py
forbid = tests/defect_record_support.py
forbid = tests/project_hooks_support.py
forbid = tests/git_command_guard_support.py
forbid = tests/worktree_slots_support.py
forbid = tests/test_spec_bundle_lint.py
forbid = tests/test_spec_bundle_confirmation.py
forbid = tests/test_spec_bundle_red.py
forbid = tests/test_spec_bundle_mutate.py
forbid = tests/test_spec_bundle_receipt.py
forbid = tests/test_spec_bundle_notes.py
forbid = tests/test_spec_bundle_contract.py
forbid = tests/test_spec_bundle_runner.py
forbid = tests/test_spec_bundle_boundary_parity.py
forbid = tests/test_spec_bundle_unit.py
forbid = tests/test_spec_bundle_sentences.py
forbid = tests/test_spec_bundle_seat.py
forbid = tests/test_spec_bundle_reading.py
forbid = tests/test_spec_bundle_written_in.py
forbid = tests/test_spec_bundle_readback_show.py
forbid = tests/test_spec_bundle_readback_record.py
forbid = tests/test_spec_bundle_readback_unit.py
forbid = tests/test_spec_bundle_cases_list.py
forbid = tests/test_spec_bundle_cases_answers.py
forbid = tests/test_spec_bundle_cases_kept.py
forbid = tests/test_ticket_ownership_*
forbid = tests/test_wave4_release.py
forbid = tests/wave4_release_sample/
forbid = tests/test_plugin_*
forbid = tests/test_gate_contract.py
forbid = tests/test_entry_read_only_lookup.py
forbid = .gitattributes
forbid = .gitignore
forbid = AGENTS.md
forbid = Workflow.md
forbid = CodeReview.md
forbid = README.md
forbid = CLAUDE.md
```

### 歸屬宣告與歸屬查核（機器可讀，推送與整合時由閘門讀取）

```johnny-ownership
feature = spec bundle read-back generator
feature = writer of the confirmation record
```

```johnny-ownership-lookup
candidate = modules/tickets/workflow-governance/18-scrub-before-publication.md | a publication scrub whose boundary covers the whole of doc/ and tests/; it owns no read-back of a bundle and no writer of a confirmation record
candidate = modules/tickets/workflow-governance/65-retire-engine-and-private-router.md | it retired the router library and may modify any file under tests/ for those deletions; it owns no read-back of a bundle and no writer of a confirmation record
candidate = modules/tickets/workflow-governance/66-retire-bridge.md | it retired the cross-lifetime bridge and may modify any file under tests/ for those deletions; it owns no read-back of a bundle and no writer of a confirmation record
```

The lookup block holds what `ticket_ownership.py lookup` printed for this leaf (decision Y1; for revision04, decision 1 of revision04's leaf).

## 使用者拍板與可觀察結果

Process tier: strict.

The tier is strict because the revision changes a script of the skill's scripts folder, its lines and its exit codes, and its reference, as whole copies that the release publishes; the script writes the record that a gate reads (`skills/johnny-project-takeover/references/specification-ticketing.md`, section rule-process-tier).

**Revision05** reopens this ticket. Ticket 85 was `INTEGRATED` with revision04 at `a1ea35d91a492a15b0a84ddbc949b192bfca9bb1` (`doc/reviews/workflow-governance/wave3-integration-2026-11-18.md`, section "Ticket 85 (2026-12-20, wave 4)", the table's last column). The read-back generator is a feature of this ticket, so a change to it reopens it (`ticket-ownership.md` section 5; decision Y1). Revision05 adds the items D to H below and nothing else. What revisions 01 to 04 built is described by revision04's leaf at `41430d2d60f13fde7314dd1c1b93007672c702fe` and by the frozen bundle `85-1`; ticket 86 then moved the script and its reference, unchanged, to their published paths in version 0.6.0.

**The owner's words**, each verbatim from `doc/requirements/active/2026/workflow-governance/REQ-20261120-044.md`; the bundle's manifest carries the same quotations in `owner_words`:

- row "Owner instruction 2026-12-22 (hooks join the plugin; five gaps found by comparing with another project, "把掛勾補進工廠", "12345都做")": "12345都做" (order item 0ak). Item 5 of the table the owner answered is "教訓變成機器檢查".
- row "Owner answer 2026-12-24 (the walked acceptance path, the list of cases, no dispatch without a confirmed bundle, "四項都A"; the measurement of the hook before a subagent is started)": "真的很累" and "四項都A" (order item 0ap). Part 2 of the sample, "情況清單": the project keeps a list of the cases that must be tested; each ticket answers each row with the test that covers it or with why it does not apply; an unanswered row fails the check. Question 3, option A: "檢查不過，不能派工". "真的很累" is not an instruction (order item 0ap (1)).
- row "Owner decisions 2026-12-11 (ticket 85's read-back sentences, what counts as a confirmation, the place of the reopened ticket 84, "AAA")": "AAA" (order item 0t): the generator is a plain script, with no model call, and the same input always gives the same output; the block of this revision is made the same way (item C).
- row "Owner decisions 2026-12-18 (ticket 85 before its rule-only review, "1A2A3B"; the issues are updated after the dispatch)": "1A2A3B" (order item 0y): "2A" (a long read-back is given whole) and "3B" (the fixed words follow the sentences' language, "先支援繁體中文與英文"), which the block follows (items A and C).

The quotations in brackets of the option texts above are the control plane's words that the owner chose, as the requirement file records them; the owner's own words are the answers.

**The problem.** Ticket 83's revision12 adds a project's list of cases to test, which each bundle answers row by row in the key `cases` of its manifest, and a lint that refuses a bundle that leaves an open row unanswered. Its rule-only review found that the answers reach no reader before the confirmation: the read-back shows none of them, and a covering case that has nothing to do with its row, or a reason of one word, passes the lint (`doc/reviews/workflow-governance/83-spec-bundle-format-lint-runner-ticket-review.md`, finding S83R11-03). So the new lint is not released before the read-back shows the answers (ticket 83, decision U7). This revision makes the read-back show them.

**What the owner will see after this revision:**

- When a bundle answers the project's list of cases, its read-back has one more part, before "where each row comes from": the list and its digest; how many open rows the list has, how many the ticket's tests cover, how many it answers "does not apply" and how many rows are closed; then each open row in the order of the list, with its case in the list's own words and the ticket's answer: each covering test in the sentence that the read-back already shows for it, or the reason the row does not apply. A closed row is counted, not listed.
- So a cover that has nothing to do with its row, and a reason that is no reason, stand beside the row, in a minute and without opening a file. The part says that no program judges them: it shows the answers, it does not judge them.
- A covering test that already passes at the base has no sentence; the part names it and says so.
- The read-back refuses answers to another list than the one at the base, so you are never shown answers to another list.
- The part's own words are in Traditional Chinese or English, as the rest of the read-back. Every row and every covering test is shown; a long list makes a longer read-back, never a shortened one.
- A bundle without answers, and every project without a list, get exactly the read-back they get today. The confirmation record does not change: the answers are already keys of the manifest, so the digest your confirmation names covers them.
- Until the next release nothing of this acts: the new script and its reference wait outside the plugin's payload, and the release publishes them together with ticket 83's new lint. The published 0.6.0 commit does not change: `--verify-only` still prints `verified` with the pin of ticket 86 (cell V1).

The bundle is `doc/handoffs/2026/workflow-governance/bundle/85-2/`. Its files are the contract; this leaf does not restate them. The block, how the list is read and the new refusals are section 3 ("The answers to the list of cases") of the reference `data/spec-bundle-readback.md` of the bundle, installed whole to `doc/handoffs/2026/workflow-governance/release-edits/85/spec-bundle-readback.md`; sections 1, 5, 6, 7 and 8 there name what changes with it.

### Items

Built by revisions 01 to 04, kept: **A** (the read-back), **B** (the line on ownership) and **C** (the confirmation record), revision04's leaf at `41430d2d`, section "Items". Revision05 adds, under new letters of its own:

- **D. The block of the answers** (order item 0ak item 5; order item 0ap part 2): for a manifest with `cases`, `show` adds a block after the closing sentence and before the heading of the sources (reference section 3, item 5 and "The answers to the list of cases"). Decisions Y3 and Y5.
- **E. The list is the one at the base** (finding S83R11-03): the script reads the list at the manifest's base of `--repo` as ticket 83's reference says the lint reads it, and refuses answers whose `list_sha256` is not that list's (`CASES_LIST_DIFFERS`). Decision Y4.
- **F. No model call, fixed words** (order items 0t and 0y): every text of the block is copied from the bundle or the list; the block's own words are fixed in `zh-Hant` and `en`. Decision Y3.
- **G. A bundle without `cases`** gives the bytes it gives today. Decision Y6.
- **H. The confirmation**: the record does not change. Decision Y5.

### Not in this revision

- The walked acceptance path (order item 0ak item 4, order item 0ap part 1): a later revision of ticket 83 (bundle `83-6`), and its steps in the read-back a later reopening of this ticket (decision Y11).
- Any change of the lint, the runner or the list's format: ticket 83 (spec-bundle.md section 8 after ticket 83's revision12; section 7 before it).
- A check that a covering test truly tests its row's case, or that a reason is true: no program can make it; the owner reads the block, and the rule-only review of each bundle reads each covering case against its row (spec-bundle.md section 7.6).
- A release: the files wait outside the payload (decision Y7).
- Any change of `record`'s form, of the line on ownership, or of the block of sources.
- The interim listing of the answers by hand ends with the release, not with this revision (decision Y8).

### Decisions of revisions 01 to 04

Decisions 1 to 17 of revisions 01 to 04 are in revision04's leaf at `41430d2d60f13fde7314dd1c1b93007672c702fe`. They are replaced here by this pointer, as ticket 83's revision11 did for its earlier revisions. They hold for revision05 except where a decision Y1 to Y12 below decides anew; decision 2 (the script under `unreleased/`) is replaced by Y7, because ticket 86 published the script.

### Decisions of revision05, with their evidence

The drafting seat D85-5 ran each probe below in its working copy `.worktrees/slot-01`, detached at `5daaf24c208cb9dfa75bec5b01336f407dae3dae`, and in scratch folders of its own, with Python 3.11.9, pytest 9.1.1, mypy 2.3.0 and git 2.54.0.windows.1. "The prototype" means a throwaway copy of the published script with the block added, written at `release-edits/85/spec_bundle_readback.py` of the working copy, and "the prototype lint" a throwaway copy of the published lint with section 7 of ticket 83's reference added, written at `release-edits/83/spec_bundle_lint.py` with that reference beside it; neither is kept, and a prototype result is the seat's statement, not evidence.

Y1. **The reopening.** The block changes the feature `spec bundle read-back generator` of this ticket's `johnny-ownership` block, and this ticket is `INTEGRATED`: "A change to a feature whose ticket is `INTEGRATED` reopens that ticket as a new closure revision ... It does not open a new ticket" (`ticket-ownership.md` section 5). Ticket 83 gives the same cut (its decision U1: "The read-back's lines changes the feature `spec bundle read-back generator` of ticket 85, which is `INTEGRATED`: a reopening of ticket 85"). The state row follows section 5, item 2, with the integration commit `a1ea35d91a492a15b0a84ddbc949b192bfca9bb1` as the integration record names it (`doc/reviews/workflow-governance/wave3-integration-2026-11-18.md`, section "Ticket 85 (2026-12-20, wave 4)", the table row of revision04, column "Integration commit"; `git log -1 a1ea35d9`: "integrate ticket 85 revision04 (9e7e8b45)"), and no digest token (item 3). The revision is 05, the next after revision04; the bundle is `85-2`, the next after `85-1`; the Agent Context binding row and the Closure revision row say revision05 (items 1 and 4). One observable closure: the owner reads, before the confirmation, each open row of the list with the bundle's answer, from a read-back that refuses answers to another list; one implementation owner, one script, a finite matrix of 32 cases, deterministic verification: `READY_LOW_MODEL` (`ticket-decomposition.md`, Closed decision). The list's reading cannot be accepted without the block, and the block cannot be shown without the reading, so they are not two closures. The boundary changes, so the leaf carries a lookup block computed for this revision (section 5, item 5). The lookup, run in the working copy with this leaf in place of revision04's (the index already holds the path), printed three candidates and, with the block filled, `LOOKUP PASS 3`: ticket 18, through its `modify = doc/` and `modify = tests/` entries; tickets 65 and 66, through their `modify = tests/` entries; each owns no read-back of a bundle and no writer of a confirmation record. Ticket 83 is not a candidate: its paths are in `release-edits/83/` and its own test files, which do not overlap these, and its features (among them `confirmation record of a read-back` and `list of cases to test`) have other normal forms. Ticket 86 is not a candidate: its paths are the published ones, which this revision forbids. `map --check` printed `MAP_STALE` in the seat's working copy, because the boundary changed; the control plane ran `map --write` and committed the map with the leaf at `b4c033e7` (the rule-only review RR85-5 at `05df54ac`: `LOOKUP PASS 3`, `MAP OK 285`).
Y2. **The order of dispatch.** The block reads the key `cases`, which only ticket 83's new lint accepts: the published lint refuses it (`UNKNOWN_KEY`, ticket 83's decision U3), and the script runs the lint beside it first (reference section 1). So this revision is dispatched only after ticket 83 revision12 is `INTEGRATED` on `cp/wave3`. Its files then stand where its leaf puts them: the new lint at `doc/handoffs/2026/workflow-governance/release-edits/83/spec_bundle_lint.py`, its reference at `release-edits/83/spec-bundle.md`, and its acceptance tests under `tests/` (ticket 83's boundary block; decision U7). The script and the tests run that lint and no second whole copy of it, as the rule-only review RR83-11 asks (its residue: "Ticket 85's reopening should run its script beside the lint in `release-edits/83/`, not beside a copy of its own"): the helper reaches it through one constant, `NEW_LINT` of `tests/spec_bundle_readback_cases_support.py`, and each test writes the bytes of the new script and of that lint side by side into a folder of its own temporary directory, because the script runs the lint that sits in its own folder (reference section 1); nothing is committed twice. What this revision stands on in ticket 83's revision12 is pinned by `test_the_reference_of_the_list_states_what_this_script_reads`, which requires each of twenty-two statements of `release-edits/83/spec-bundle.md` to stand there exactly once (the list's place and table, the line cut, what a table line is, the cells, the header, the rule row, the rows of four cells, the ids and states, the case a plain sentence of rule V13 and the characters that rule keeps out, `list_sha256`, the two forms of an answer and the reason a plain sentence of rule V13, the listing of the folder at the base, the file entry, the eight git variables, a bundle outside a work tree, the sentence that leaves the read-back to this reference, and what the lint checks of the answers), so a change of any of them in ticket 83's review or integration turns that case red here, as ticket 89 pins ticket 90's statements (its decision 14). The block shows a case and a reason without a check of its own because the lint holds them to rule V13, and the script faults on answers that do not fit because the lint refuses them, so those statements are pinned; a heading, which the script does not rest on, is not (rule-only review RR85-5, finding S85R5-03). A later revision of ticket 83 that changes a pinned statement, such as the revision of bundle `83-6` for the walked path, turns this case red in its own cell F1; the control plane drafts that revision together with the reopening of this ticket that follows it (decision Y11), which changes the pin, and dispatches neither before both are drafted. Ticket 83 is `PLANNED`, not integrated; this revision rests on these sentences of its revision12 (bundle `83-5`, `data/spec-bundle.md`): section 7.1, "The list is the file modules/tickets/CASES.md of the project", the table form and "The id of the k-th row is `C<k>`"; section 7.2, the two forms of an answer and "Whether and how the read-back shows them is the matter of spec-bundle-readback.md."; section 7.3, the listing with `git ls-tree -z <base> -- modules/tickets/` and the eight variables; section 7.6, "the read-back shows it to the owner only as spec-bundle-readback.md says"; and decisions U1, U3, U7 and U13 (f) of its leaf. If ticket 83's integrated reference differs from these, the control plane revises this bundle before the read-back.
Y3. **The block exactly** (reference section 3, "The answers to the list of cases" and "The fixed words of the block"). Its place: after the closing sentence of the table and before the heading of the sources, so the three columns stay as they are and the block of sources stays last before the line on replies. Its lines: a heading; one line naming the list, as read at the base, with its sha256; one line of counts (open rows, covered, "does not apply", closed); a table of three columns, `#`, the case and the ticket's answer, one row per answer that does not apply and one row per covering case, each row in the order of the list and each covering case in the order of its answer, the case written on the first row of its list row only; a closing line that says no program judges the answers. A covering case with a sentence is shown as `S<i>` and its sentence, the same row id and the same words as the table above, so the owner reads a case in the words the read-back already uses; a covering case of `pass_at_base` has no sentence, so it is shown by its name with the words "a test that passes at the base, which has no sentence". A closed row is counted and not shown: it takes no answer, and its reason is the project's. A list with no open row gives the heading, the two lines and the closing line, and no table. A long text: a case, a reason and a sentence are plain sentences of rule V13, at most 200 characters, so a line is bounded; nothing is cut, joined or summed up (order item 0y, answer "2A"), and a long list adds one line per row that does not apply and one per covering case. The smallest form for the purpose: a count line, which alone would not let the owner catch a wrong cover, and one line per answer, which lets the owner read each cover beside its row; the alternative of naming only `S<i>` would send the owner up the table for each cover, and the alternative of one cell with every cover joined by `<br>` would hide the order of the covers. For the list of four rows of `test_the_answers_stand_in_their_block_before_the_sources` (C1 and C4 open and covered, C2 open and not applying, C3 closed), the block is these bytes, with `<sha256>` the list's digest:

```text
## 要測的情況清單的回答

- 清單: modules/tickets/CASES.md，基準提交裡的版本，指紋（sha256）：<sha256>
- 回答: 開著的列 3 列：測試涵蓋 2 列，回答不適用 1 列；已關閉的列 1 列，不必回答

| # | 要測的情況 | 這張票的回答 |
| --- | --- | --- |
| C1 | 數量超過一個畫面能顯示的筆數 | 涵蓋：S1 第二個測試通過時，你會看到第二件事做好了。 |
| C1 |  | 涵蓋：基準提交時就通過的測試 tests/test\_feature.py::test\_kept（沒有句子） |
| C2 | 每一種支援的裝置 | 不適用：這張票沒有畫面，只有命令列。 |
| C4 | 設定檔不存在時 | 涵蓋：S2 第一個測試通過時，你會看到第一件事做好了。 |

這一段只列出每一列的回答：沒有程式檢查涵蓋的測試是否真的測到那一列，也沒有檢查不適用的理由是否成立。
```

  The English words are in the same table of the reference and are pinned by `test_an_english_bundle_gets_the_block_in_english_words`. The Traditional Chinese words use the words of the read-back (指紋, 基準提交) and of ticket 83's sentences (開著, 已關閉, 不適用, 涵蓋); the rule-only review judges the wording. Pinned: every byte of the read-back by the case above, and each property by its own case (decision Y9).
Y4. **Reading the list** (reference section 3, "Reading the list"). The script does itself what it shows: it reads the list at the manifest's base of `--repo` with `git ls-tree -z --full-tree <base> -- modules/tickets/` and `git cat-file blob`, the entry whose path is exactly modules/tickets/CASES.md and is a file, never the work tree (`test_the_list_is_read_at_the_base_and_not_in_the_work_tree`), from the top of the tree as the leaf is read, so that a `--repo` that is a folder of the work tree reads the same list (`test_a_repo_given_as_a_folder_of_its_work_tree_reads_the_list_at_the_base`; without `--full-tree` the listing is relative to that folder, finds no list and refuses the bundle, as the rule-only review RR85-5 measured), with every git command run without the eight variables of ticket 83's section 7.3 (the published script removes five, `GIT_DIR` among them; `test_a_variable_that_points_git_at_another_repository_is_not_followed` pins `GIT_DIR`, and `test_the_objects_of_another_repository_named_in_the_environment_are_not_read` pins `GIT_ALTERNATE_OBJECT_DIRECTORIES`, which the published script follows; `GIT_NAMESPACE` and `GIT_PREFIX` are removed and not pinned). It takes from the lint beside it, run first as today, everything the lint judges: the form of `cases`, the form of the list, one answer for each open row, a covering case that the bundle names, the sha256 at the bundle's own repository; it imports nothing of the lint and runs nothing of the project as code. Its own refusals, each one line ending with what to do: `CASES_LIST_DIFFERS modules/tickets/CASES.md: the base holds no list, and cases answers one; ...` and `CASES_LIST_DIFFERS modules/tickets/CASES.md: the list at the base has sha256 <sha256>, not cases.list_sha256; ...`, and `UNSHOWABLE cases.answers[<i>].covered_by[<j>]: U+<hex>` for a covering case without a sentence that holds a character that cannot be seen (rule V11 keeps only control characters out of a case; `test_a_covering_case_with_a_character_that_cannot_be_seen_is_refused`, two forms). With ticket 83's lint beside it, a bundle that answers another list is refused by the lint first (`LINT exit=1`, `test_answers_to_another_list_are_refused_by_the_lint_beside_the_script_first`); the script's own check is proved beside a lint that passes everything (`test_answers_to_another_list_are_refused_even_when_the_lint_beside_passes_them`, three forms: another sha256, no list, a list named cases.md), so the owner is not shown answers to another list even with a lint that does not read the list or a `--repo` that is not the bundle's repository. After the digest matches, a list of another form or answers that do not fit it were passed by the lint, so they are a tool fault, exit 2, nothing written (`test_answers_that_do_not_fit_the_list_are_a_tool_fault_when_the_lint_beside_passes_them`, three forms). A git fault is a tool fault, as today (reference section 7). A bundle with `cases` outside any git work tree is refused by the lint (`CASES_LIST_UNREADABLE cases`, ticket 83's section 7.3), so it gets `LINT exit=1` (`test_a_bundle_with_answers_outside_any_git_work_tree_gets_no_read_back`). `--repo` keeps its meaning: the work tree of a repository that holds the base; the list and the leaf are both read there.
Y5. **The confirmation.** The record does not change: the answers are keys of the manifest, so the digest that the record names covers each answer and, through `list_sha256`, the list (spec-bundle.md section 7.2; ticket 83's decision U5). `record` makes the read-back again with the block and compares bytes, so a read-back without the block is refused (`test_a_read_back_without_the_block_is_refused_for_a_bundle_with_answers`), and the record of a bundle with answers is written in the same form (`test_the_record_of_a_bundle_with_answers_is_written_from_the_read_back_that_shows_them`). No code of `record` changes.
Y6. **Bundles that exist.** A manifest without `cases` makes the script read no list, and its read-back is the bytes of today (reference sections 1 and 3). Pinned three ways: the 68 cases of revision04's three test files pass against the new script beside the new lint (`test_the_read_back_cases_of_ticket_85_pass_against_the_new_script`, which sets the helper's `READBACK` to the new script, as ticket 83's decision U4 sets `LINT`); every bundle committed under `doc/handoffs` without `cases`, as committed and as a copy whose `base` is the repository's `HEAD`, gets from the new script the same exit, the same lines and the same read-back as from the published one (`test_every_committed_bundle_without_answers_gets_the_bytes_of_the_published_script`); and a bundle without answers in a project with and without a list (`test_a_bundle_without_answers_gets_the_bytes_of_the_published_script`, two forms). Run with the prototype and the prototype lint in the working copy: all three pass; for the 14 bundles committed at `5daaf24c`, the two scripts gave the same exit, lines and file in all 28 runs, a read-back written in 11 of them (`83-4`, `85-1`, `86-1` and `86-2` as committed; `83-4`, `83-5`, `87-1`, `88-1`, `89-1`, `90-1` and `92-1` filled), `SCHEMA` in 8 (`83-1` to `83-3` and `84-1`), `LINT exit=1` in the 6 drafts as committed, and `OWNERSHIP_UNSAID` in the 3 filled ones whose leaf is `INTEGRATED` at `HEAD` (`85-1`, `86-1`, `86-2`). Bundle `85-2` joins them once committed.
Y7. **Where the changed files stand until the release.** After ticket 86 the script and its reference are published (`skills/johnny-project-takeover/scripts/spec_bundle_readback.py`, `skills/johnny-project-takeover/references/spec-bundle-readback.md`), and a change under `skills/` before a release makes `--verify-only` exit 1 (ticket 87, decision 2, which measured it). The way of tickets 83 and 87 to 90 is taken: the files wait in `doc/handoffs/2026/workflow-governance/release-edits/85/`, which no published test reads. They are the whole new script, spec_bundle_readback.py (the published script with the block added, which the seat writes), the whole new reference, spec-bundle-readback.md (installed from the bundle), and one kept edit, `scripts-readme-readback`, which adds the block and `CASES_LIST_DIFFERS` to the script's `show` item in `skills/johnny-project-takeover/scripts/README.md` (`test_the_kept_edit_finds_its_old_text_once_in_the_published_scripts_readme`). The tests reach the files through `NEW_SCRIPT`, `NEW_REFERENCE`, `README_OLD` and `README_NEW` of the helper. The new reference writes the list's place without code marks and adds no inline-code token without a space that ends in a path suffix or a slash (`tests/test_plugin_payload_boundary.py`, `scan_file_references`). Nothing under a published path changes, so V1 prints `verified` with the pin of ticket 86 (the seat's run in the working copy with the prototype in place: `verified c25dfa86b385d50ddbec2b45f19d05c6c03a62d3`). The release of the next version, in the same version as ticket 83's new lint (ticket 83, decision U7): moves the new script over the published one and the new reference over the published one, in one commit with ticket 83's moves, since the script runs the lint beside it; applies the kept edit; changes `NEW_SCRIPT`, `NEW_REFERENCE`, `NEW_LINT` and `LIST_REFERENCE` to the published paths, after which the two cases that compare the new script with the published one compare the script with itself, which the release may keep or drop, and the kept edit's case has no folder to read and its old text no longer stands once in the README, so the release adapts or drops it; deletes the folder. The control plane adds this to the carried rows of `REQ-20261120-044` for that release. Ticket 85's revision04 leaf cited "spec-bundle.md section 7" for what is not in the format; after ticket 83's revision12 that section is 8, and this leaf cites section 8 ("Not in this revision"), as the rule-only review RR83-11 asks (its residue).
Y8. **This repository.** Before the release nothing of this revision acts here: the installed plugin is the released one, the control plane's checkout runs the published lint and the published script, and this repository has no list (ticket 83, decision U8). Until the release no bundle with `cases` is read back or dispatched: the published lint refuses the key (`UNKNOWN_KEY`, ticket 83's decision U3), and the published script and the runner's `check` run it first. So the control plane's interim of ticket 83, decision U13 (f), to list by hand in its report the answers of any bundle with `cases`, has nothing to list here, and no program checks it; entry 9 of `not_built` tells the owner so. The release ends the interim: from then on the read-back that the published script makes shows the answers.
Y9. **Which runner, the acceptance tests and the mutations.** The runner does not change, so the seat runs every step with `skills/johnny-project-takeover/scripts/spec_bundle_runner.py` of its working copy: `check` (five lines, the last `EFFORT OK high`), `install`, `red`, the code until the group `tests` passes, the commit, `run` for `base`, `checks` and `final` in manifest order, `verify`, the patches and `mutate`, and `receipt`; no by-hand cell stands beside a step (revision04, decision 8). The acceptance tests are two files and a helper, black-box: each test writes a git repository with the leaf, the requirement file and, when it gives one, the list at the base, and a bundle inside its work tree, lays out the new script beside ticket 83's lint or beside a lint that prints `LINT PASS`, and runs the script as a command line; nothing of either is imported. They import the helper of revision04's tests, `tests/spec_bundle_readback_support.py`, which they do not change. They pass `mypy --strict --python-version 3.11` and hold no `Any`, `cast` or `type: ignore` (the seat's run with the prototype: `Success: no issues found in 4 source files`). They collect at the base and every case fails there, because the new script does not exist: each case asserts it first ("the script does not exist"), before it reads ticket 83's files, as ticket 89's helper does (`require_release_files`), so a case fails at the base whether or not ticket 83 is integrated there. The base runner's `red`, run in the working copy on a copy of the bundle with `base` set to `5daaf24c208cb9dfa75bec5b01336f407dae3dae` (where ticket 83 is not integrated) and `branch` filled, printed `30 tests collected`, `30 failed`, `RED VALID` and `exit=0`, each case failing with `AssertionError: the script does not exist`; the published lint printed `LINT PASS` on that copy, and so did the prototype lint. At the dispatch base, where ticket 83 is integrated, RED0 shows the same. With the prototype, the prototype lint and the three data files at their `install_to`, the two files gave `30 passed`. `pass_at_base` is empty: every case is new. The rule-only review RR85-5 added the cases `test_a_repo_given_as_a_folder_of_its_work_tree_reads_the_list_at_the_base` and `test_the_objects_of_another_repository_named_in_the_environment_are_not_read` and the mutations M30 and M31; its run of the base runner's `red` on the fixed bundle, with `base` `05df54acff0b1617326fba0469dff44d0fb7173f` and `branch` filled, printed `32 failed`, `RED VALID` and `exit=0`, each case failing with `AssertionError: the script does not exist`, and its own prototype gave `32 passed`. The mutations M01 to M31 each name the case they must turn red; the seat applied each change to the prototype and ran the case: each failed (M25 and M26 make the same change and name the two regression cases). The implementing seat writes the patches against its last commit.
Y10. **The plain sentences and `not_built`.** One sentence per case, thirty-two, in `zh-Hant` (order item 0w, "1A"), each saying what the owner would see when the case passes and no more than its case proves (order item 0w, "3A"). `not_built` holds ten entries, among them one that the rule-only review RR85-5 added (a row added to the list after the base is neither answered by this ticket nor shown) and the four the brief requires: no program checks that a covering test truly tests its row or that a reason is true; the block shows the answers and does not judge them; the steps of a walked path are not shown yet; a project without a list sees nothing new. `owner_words` holds five quotations, each found verbatim in its row: "12345都做" of the row of order item 0ak, "真的很累" and "四項都A" of the row of order item 0ap, "AAA" of the row of 2026-12-11 and "1A2A3B" of the first row of 2026-12-18.
Y11. **The full-suite cells, the boundary, the tier, the profile and the difficulty; and the walked path.** F0 (base clone, host lock) and F1 (working copy, host lock), as `spec-bundle.md` 5.5 and 5.7 require; F1's failure set is a subset of F0's. L1 runs the published lint on this bundle with the leaf (`LINT PASS`), L2 ticket 83's new lint on the same bundle at its place in the control plane's checkout, a git work tree whose base holds no list (`LINT PASS`). The boundary creates the eight paths of the revision and the optional unit-test file; `modify` names the new script because the gate's grammar needs one `modify` entry (revision04, decision 1); `forbid` holds every published tree, the folders of tickets 83, 84 and 87 to 92, every acceptance test and helper of the spec bundle tools by name, revision04's three test files among them (a `forbid` entry `tests/test_spec_bundle_readback_*` would also forbid the new files, since `forbid` wins over `create`), and the root documents. Tier strict (above). `implementation-standard` with the reviewer `ticket-review` (`doc/runbooks/dispatch-model-profile.md`, selection rule 2); no `HardTicketAssessment`. The manifest's `seat` takes its profile from the registry and its model and effort from `doc/handoffs/2026/workflow-governance/usage-expectation.json`; before the seat starts, the control plane looks up the provider's current model tiers (order item 0x). Difficulty medium: an addition of about 250 lines to a standard-library script of 885 lines (the prototype: 1139 lines), two git commands, a reading of a Markdown table and a byte-exact block. A later reopening for the walked path (bundle `83-6`) meets this block: it stands after the closing sentence and before the heading of the sources, only when `cases` is present, and the walked steps should take their own block beside it, in the same place rule, with fixed words in both languages and the same escaping; the two cases that compare with the published script and the 68 cases of revision04 then hold its bytes for a manifest without steps.
Y12. **Rules that could not be decided, and the choice made.** (a) Where the block stands: chosen between the closing sentence and the heading of the sources, the place ticket 83's decision U1 names. (b) What a closed row shows: chosen a count only. (c) Whether the script checks the digest itself: chosen yes, so that the block never rests on the lint alone (item E). (d) Whether answers that do not fit the list, after the lint passed, are a red or a fault: chosen a fault, because two tools disagree and a fault is never shown as a pass. (e) Whether the block's source lines are added to the block of sources: chosen no, which departs from the cut that ticket 83's decision U1 sketched ("the block of sources gains one line per covering case", and table rows for the "does not apply" answers only), because the block itself shows each covering case; the covers are named by `S<i>`, which the block of sources already maps to its case, and a cover without a sentence is shown by its name. (f) The kept edit of the scripts README: chosen yes, so the README is right after the release, as ticket 83 did for its lint (its decision U7). The rule-only review judges each.

## 實作範圍、依賴與 ticket elements

### 角色指派（必填）

- 流程／Grill／ticket owner：control plane.
- implementation owner：`implementation-standard` seat in the working copy of the Agent Context binding, started with the model and effort of the manifest's `seat`.
- reviewer：`ticket-review` seat in its own working copy.
- **Owner override record**：`N/A`
- `ImplementationHandoff`：this ticket and the bundle `doc/handoffs/2026/workflow-governance/bundle/85-2/` at the digest on the state row, with its confirmation record beside it.
- `ImplementationReturn`：`COMPLETED → ACTION_COMPLETED`／`BLOCKED → HALT`／`CHANGE_DETECTED → REQUIREMENT_CHANGED → Grill`。An acceptance test that cannot pass without contradicting the reference, or the reference contradicting a test, is a `CHANGE_DETECTED` return naming the test and the section; the seat changes neither.

### 前端組合與依賴注入

**N/A reason**：a command-line script; no UI boundary.

- element 路徑：不適用
- 實際原始碼路徑：the paths in the boundary block
- 公開契約／資料模型：the block of the answers, its fixed words, the reading of the list and the refusals (reference section 3, "The answers to the list of cases" and "The fixed words of the block"), the keys read (section 1), the faults (section 7); the commands, the other lines and the record as revision04 fixed them.

## TDD 設計

The acceptance tests are written; the seat makes them pass and does not change them. The lists of revisions 01 to 04 are in revision04's leaf at `41430d2d`. Revision05 adds, in bundle `85-2`:

1. 正常行為：`test_the_answers_stand_in_their_block_before_the_sources`, `test_an_english_bundle_gets_the_block_in_english_words`, `test_the_rows_stand_in_the_order_of_the_list_and_not_of_the_answers`, `test_a_row_covered_by_several_cases_shows_each_case_on_its_own_line_in_the_order_of_its_answer`, `test_a_covering_case_that_passes_at_the_base_is_shown_by_its_name`, `test_a_closed_row_is_counted_and_not_shown`, `test_a_list_without_an_open_row_gives_the_counts_and_no_table` (two forms), `test_a_cover_that_has_nothing_to_do_with_its_row_stands_beside_the_row`, `test_the_record_of_a_bundle_with_answers_is_written_from_the_read_back_that_shows_them`, `test_a_repo_given_as_a_folder_of_its_work_tree_reads_the_list_at_the_base`.
2. 規則違反／輸入錯誤：`test_answers_to_another_list_are_refused_even_when_the_lint_beside_passes_them` (three forms), `test_answers_to_another_list_are_refused_by_the_lint_beside_the_script_first`, `test_a_covering_case_with_a_character_that_cannot_be_seen_is_refused` (two forms), `test_a_read_back_without_the_block_is_refused_for_a_bundle_with_answers`.
3. 外部失敗／fail-closed：`test_a_bundle_with_answers_outside_any_git_work_tree_gets_no_read_back`, `test_a_variable_that_points_git_at_another_repository_is_not_followed`, `test_the_objects_of_another_repository_named_in_the_environment_are_not_read` (exit 2, nothing on standard output, no file), `test_answers_that_do_not_fit_the_list_are_a_tool_fault_when_the_lint_beside_passes_them` (three forms, exit 2, nothing on standard output, no file).
4. 回歸保護：`test_the_list_is_read_at_the_base_and_not_in_the_work_tree`, `test_a_bundle_without_answers_gets_the_bytes_of_the_published_script` (two forms), `test_the_read_back_cases_of_ticket_85_pass_against_the_new_script`, `test_every_committed_bundle_without_answers_gets_the_bytes_of_the_published_script`, `test_the_reference_of_the_list_states_what_this_script_reads`, `test_the_new_reference_states_the_block_its_words_and_its_refusals`, `test_the_kept_edit_finds_its_old_text_once_in_the_published_scripts_readme`; revision04's three test files, the payload, publication, path-length, release and scripts-README tests that cell P1 runs unchanged, and V1.

### 適用的缺陷類別

| # | 類別 | 是否適用 | 本工單的必要案例 |
| --- | --- | --- | --- |
| 1 | 路徑前綴誤匹配 | 是 | the list at its one path at the base and not in the work tree; a list named cases.md (`[other-case-name]`); a bundle outside any work tree; a `GIT_DIR` of another repository in the environment, and the objects of another repository named by `GIT_ALTERNATE_OBJECT_DIRECTORIES`; a `--repo` that is a folder of the work tree |
| 2 | null／空字串／陣列 | 是 | a list with no row (`[no-row]`) and one whose rows are all closed (`[all-closed]`), with an empty `answers`; a bundle without the key (`[no-list]`, `[no-open-row]`); a covering case without a sentence |
| 3 | 權限繞過 | 是 | answers to another list (`[another-sha]`) or to no list (`[no-list]`) beside a lint that passes everything; a read-back without the block given to `record`; a bundle the lint refuses |
| 4 | Token 格式與比較 | 是 | the list's sha256 compared with `cases.list_sha256`; the path compared exactly, not with case ignored; the read-back and the record compared byte for byte |
| 5 | 錯誤碼是否一致 | 是 | each refusal one line and exit 1 with the count on the last line; a fault exit 2 and nothing on standard output; the lines of a bundle without the key unchanged |
| 6 | 例外是否會拋出 | 是 | answers that do not fit the list after the lint passed are exit 2 with nothing written, never a traceback that exits 1 and never a read-back (`test_answers_that_do_not_fit_the_list_are_a_tool_fault_when_the_lint_beside_passes_them`) |

## 完成定義與證據

This section is revision05's. Revision04's, under which `9e7e8b45` was built, is in revision04's leaf at `41430d2d60f13fde7314dd1c1b93007672c702fe`.

Before the dispatch, ticket 83 revision12 is `INTEGRATED` on `cp/wave3` (decision Y2); the control plane commits this leaf and bundle `85-2`, runs `ticket_ownership.py lookup` for this leaf at the dispatch base (it must print the candidates of the block above and `LOOKUP PASS <n>`, and a leaf committed after the draft can add a candidate) and `map --repo . --check` (the map was committed with the leaf at `b4c033e7`; when a leaf committed after the draft makes it print `MAP_STALE`, it runs `map --repo . --write` and commits the map); fills the manifest's two `<AT_DISPATCH>` values; makes the read-back with the published `spec_bundle_readback.py show` (the bundle has no key `cases`, so the published script makes the bytes that the new one makes, decision Y6); writes the confirmation record after the owner's answer with `record`; and runs **RED0**: the base runner's `red` on the frozen bundle, `RED VALID`.

- **Order**: the dispatch file gives the steps of the seat instruction, with the runner of the working copy, in this order: `check`, `install` and `red` before the first edit, returning `BLOCKED` at the first exit that is not 0; the code until every cell of the group `tests` exits as expected; the commit; `run` for `base`, `checks` and `final` in manifest order; `verify --candidate` with the last commit; the patches and `mutate`; C1 after the push; `receipt` with the extra cell C1; P9 and E1.
- **CHECK**: five lines, each `OK` or `CLEAN`, the last `EFFORT OK high`. **INSTALL**: the five lines, then `TEST` for the three `tests` entries and `DATA` for the three data files. **RED**: `RED VALID`, 32 cases, every one failed. RED0 at the dispatch base is the evidence; before it, the drafting seat's run (decision Y9). The draft with `<AT_DISPATCH>` prints `BAD_VALUE base` and `BAD_VALUE branch` at the lint, as every draft does until the control plane fills them.
- **P1**, **T1**, **V1** (`verified` with the pin of ticket 86), **L1** (`LINT PASS`), **L2** (`LINT PASS`): the manifest's cells, exit 0. **U1**, **T2**: exit 0 when `tests/test_spec_bundle_readback_cases_unit.py` exists; the STATEMENT says when it does not. **F0**, **F1**: F1's failure set is a subset of F0's.
- **D1**: the manifest's cell D1 prints exactly these lines, plus `A	tests/test_spec_bundle_readback_cases_unit.py` when that file exists:

```text
A	doc/handoffs/2026/workflow-governance/release-edits/85/scripts-readme-readback.new
A	doc/handoffs/2026/workflow-governance/release-edits/85/scripts-readme-readback.old
A	doc/handoffs/2026/workflow-governance/release-edits/85/spec-bundle-readback.md
A	doc/handoffs/2026/workflow-governance/release-edits/85/spec_bundle_readback.py
A	tests/spec_bundle_readback_cases_support.py
A	tests/test_spec_bundle_readback_cases_block.py
A	tests/test_spec_bundle_readback_cases_kept.py
```

- **VERIFY**: `verify --candidate <candidate>`: exit 0.
- **反向突變證據**: the manifest's `mutations` M01 to M31, each patch written by the seat against its last commit, run by `mutate`: each `MUTATION RED`. The STATEMENT lists each with its sentence. **MH**: the reviewer applies at least two patches by hand with `git apply` in a disposable clone of the candidate and runs the named test file whole; the named case fails.
- **RB** (the review): the review makes the read-back of a bundle with `cases` of its own with the candidate's script and reads the block against reference section 3; and it confirms that the read-back the owner confirmed for bundle `85-2`, made by the published script, is the bytes that the candidate's script makes for it (decision Y6).
- **CI evidence** (C1): one run on a commit of this branch with both jobs `success`, the ownership gate step printing `OWNERSHIP PASS`, and `ci/check_registered_failures.py` printing no mismatch line on either job.
- **Receipt**: built by `receipt` from the captures in the out directory (CHECK, INSTALL, RED, the manifest's cells, the mutations, VERIFY), with `--extra-cell` for C1, `--tool` for the three scripts of the ticket 48 checker (`doc/reviews/workflow-governance/evidence/48/receipt_check.py:17-19`), and a `--statement` whose first line is `return:` and which lists each mutation with its sentence, the F0 and F1 failure sets side by side, and the residue removed. It passes P9 (`python -I -X utf8 doc/reviews/workflow-governance/evidence/48/receipt_check.py <receipt> <worktree>`) and then E1 (`evidence_gate.py <receipt> --repo <worktree> --candidate <candidate> --tool skills/johnny-project-takeover/scripts/index_pins.py --tool skills/johnny-project-takeover/scripts/receipt_fence_check.py --evidence-root <out> --require-cell P1 --require-cell T1 --require-cell RED --require-cell M01 --require-cell V1 --require-cell L2 --require-cell F1`), E1 last.

## 正式環境移植 SOP

- None. Nothing is published; the publication commit and the marketplace pin do not change (V1). After the integration the control plane adds to the carried rows of `REQ-20261120-044` what the release of the next version does with the folder `release-edits/85/`, in the same version as `release-edits/83/` (decision Y7).

## 完成回寫

- 實際檔案：revision05: (empty until the integration). Revision04: `unreleased/skills/johnny-project-takeover/scripts/spec_bundle_readback.py`、`unreleased/skills/johnny-project-takeover/references/spec-bundle-readback.md`、`tests/spec_bundle_readback_support.py`、`tests/test_spec_bundle_readback_show.py`、`tests/test_spec_bundle_readback_record.py`、`tests/test_spec_bundle_readback_unit.py`（from the base `984196da1dc4fa103ae5a5f288176443a52c6814`）, moved by ticket 86 to their published paths
- commit：revision05: (empty until the integration). Revision04: `9e7e8b45cbf768defcad8df7cdd78bd56393c54f`, integrated at `a1ea35d91a492a15b0a84ddbc949b192bfca9bb1`
- WorkProgress：不適用
