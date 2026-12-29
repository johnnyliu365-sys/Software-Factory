# 87｜A defect found after integration is recorded with the gate that missed it, checked by a program and counted per gate

| 欄位 | 內容 |
| --- | --- |
| 對應規格 ID | `SPEC-AI-WORKFLOW-WORKFLOW-GOVERNANCE-20260805-01KZ6T8V2R4Y6B8D0F2H4J6M8P`（`REQ-20261120-044` theme T24 (1), (3) and (4); order items 0ac (1), 0ae (3), 0af and 0ai (4)） |
| 規格撰寫 AI | the ticket-drafting seat D87-1, from the control plane's brief; the acceptance tests and the data files of bundle `87-1` by the same seat; revision03 and bundle `87-2` by the ticket-drafting seat D87-3, from the code review R87-1 |
| 第一步排查起點 | `doc/context/workflow-governance/main.md` |
| PRD 索引 | `PRD-20261120-044` |
| 需求變更 | `CHG-20261120-044` |
| Sealed Context binding | 不適用 |
| Agent Context binding | ticket revision03 with bundle `87-2` / receipt under the `out_dir` that the dispatch names / owner implementation seat, a new agent / worktree: a new worktree under `.worktrees/` that the dispatch names / branch: the manifest's `branch` / baseline: the manifest's `base` |
| 實作語言 | Python 3.11; the script uses the standard library only（CONTEXT.md Implementation language） |
| Closure revision | revision03 with bundle `87-2`, which is revision02 (bundle `87-1`) with the corrections that the initial code review R87-1 of revision02 asks for (S87-01 to S87-05), each pinned by an acceptance case of bundle `87-2`; the same closure, items A, B, C and E. Revision02 was dispatched and its candidate `d8cbcc4b7ad4bdac42d283692a4811f9bccf7f3b` is not merged; revision01 was never dispatched. The first code review of revision03 is its initial review (`CodeReview.md` §5, rule-review-label) |
| Strict checker | `mypy --strict --python-version 3.11` (mypy 2.3.0): cell T1 of the manifest |
| Profile / resource | the manifest's `seat` (`doc/runbooks/dispatch-model-profile.md`) |
| XSS classification | 不適用：no browser, WebView or DOM input; the script reads JSON files and ticket leaves and prints lines |
| 狀態 | `PLANNED` |
| 共同基準 | the manifest's `base` |
| 實作者 | `implementation-standard` seat, a new agent, in the worktree of the Agent Context binding |
| 審閱者 | `ticket-review` seat |
| 責任邊界 | one new script with its reference and two kept release edits, all in the folder `doc/handoffs/2026/workflow-governance/release-edits/87/`; a test helper and two acceptance test files |
| 禁止修改 | every published path, `unreleased/`, the files of tickets 83 to 86, `library/`, `modules/`, `ci/`, `.github/`, `.githooks/`, the root documents |
| 環境 | `LOCAL` and GitHub Actions on the development repository; nothing is published |

## 邊界宣告（機器可讀，整合前由閘門讀取）

```johnny-boundary
modify = doc/handoffs/2026/workflow-governance/release-edits/87/defect_record.py
modify = doc/handoffs/2026/workflow-governance/release-edits/87/defect-record.md
create = doc/handoffs/2026/workflow-governance/release-edits/87/defect_record.py
create = doc/handoffs/2026/workflow-governance/release-edits/87/defect-record.md
create = doc/handoffs/2026/workflow-governance/release-edits/87/codereview.old
create = doc/handoffs/2026/workflow-governance/release-edits/87/codereview.new
create = doc/handoffs/2026/workflow-governance/release-edits/87/agents-sources.old
create = doc/handoffs/2026/workflow-governance/release-edits/87/agents-sources.new
create = tests/defect_record_support.py
create = tests/test_defect_record_check.py
create = tests/test_defect_record_count.py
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
forbid = tests/spec_bundle_support.py
forbid = tests/spec_bundle_readback_support.py
forbid = tests/ticket_ownership_support.py
forbid = tests/test_spec_bundle_*
forbid = tests/test_ticket_ownership_*
forbid = tests/test_wave4_release.py
forbid = tests/wave4_release_sample/
forbid = tests/test_plugin_*
forbid = tests/test_gate_contract.py
forbid = tests/test_entry_read_only_lookup.py
forbid = .gitattributes
forbid = AGENTS.md
forbid = Workflow.md
forbid = CodeReview.md
forbid = README.md
```

### 歸屬宣告與歸屬查核（機器可讀，推送與整合時由閘門讀取）

```johnny-ownership
feature = defect record after integration
feature = defect count per gate
```

```johnny-ownership-lookup
candidate = modules/tickets/workflow-governance/18-scrub-before-publication.md | a publication scrub whose boundary covers the whole of doc/ and tests/; it owns no record of a defect and no count of defects
candidate = modules/tickets/workflow-governance/65-retire-engine-and-private-router.md | it retired the router library and may modify any file under tests/ for those deletions; it owns no record of a defect and no count of defects
candidate = modules/tickets/workflow-governance/66-retire-bridge.md | it retired the cross-lifetime bridge and may modify any file under tests/ for those deletions; it owns no record of a defect and no count of defects
```

The lookup block holds what `ticket_ownership.py lookup` printed for this leaf (decision 1).

## 使用者拍板與可觀察結果

Process tier: strict.

The tier is strict because the ticket adds a script that will stand among the skill's scripts, with its own commands, lines and exit codes, and a rule of the review of a fix ticket (`skills/johnny-project-takeover/references/specification-ticketing.md`, section rule-process-tier).

**The owner's words**, each verbatim from `doc/requirements/active/2026/workflow-governance/REQ-20261120-044.md`; the bundle's manifest carries the same quotations in `owner_words`:

- row "Owner question and decisions 2026-12-20 (what stable output still lacks, "1A", "2A", "3A")": the question "要做到穩定產出還缺什麼" and the answer "1A" (order item 0ac (1)): the loop for defects found after integration is theme T24, built as one small ticket after the release; until it is integrated the control plane keeps the records of this repository by hand, and a project on the released version gets the program with the version after it.
- row "Owner decisions 2026-12-21 (ticket 86's nine questions, "票86按建議"; the measuring tools, "同意量測工具"; the ticket of T24, "T24-1A", "2A", "3A")": "T24-1A", "2A" and "3A" (order item 0ae (3)). The options chosen, in the control plane's words that the owner chose: 1A "每筆一個小的資料檔，欄位固定，程式直接讀來統計和檢查。"; 2A "只算整合後才看到的錯誤行為（使用中、部署後、或做後面的票時發現）。審查提的「可以更強」仍照現在記成待辦，不算進穩定度數字。"; 3A "我填，修正那張票的獨立審查席位核對，你不用每筆確認。", where "我" is the control plane. The sample record the owner saw had the lines "編號", "看到什麼", "哪張票帶進來的", "哪一關本來該擋下", "為什麼沒擋到" and "修正的票".
- row "Owner question and decision 2026-12-21 (whether the work has drifted from the main line; what comes after the release, "A")": "A" (order item 0af): after the release, of the harness's own tickets only T23 stage 1 and the ticket of T24 are built, "因為它小，而且就是量穩定度的工具" (the option's words).
- row "Owner answer 2026-12-22 (after the initial code review of ticket 86: the route of the two ticket defects, the push of the development `main`, ticket 87; "派，票87選A", "問題1.2照建議")": "票87選A" (order item 0ai (4)): ticket 87 stays as drafted and builds the record, its checker, the reviewer's line on the gate entry and the count; the refusal by the bundle lint of a fix ticket that names a record and holds no failing case is built later as a reopening of ticket 83, and until then the control plane checks that by hand.

**The problem.** Every gate of the harness acts before a ticket is integrated. Nothing records a defect found afterwards, so how stable the output is cannot be measured, and the same kind of defect comes back (T24). The owner chose a small data file per defect that a program reads (1A), only wrong behaviour seen after integration (2A), and the control plane filling in the gate, checked by the review of the fix (3A).

**What the owner will see after this ticket:**

- Each defect found after integration is one small file with fixed fields: its number, the day it was seen and how (in use, after a deployment, while a later ticket was worked on), where, what was seen, the ticket that brought it in or that this is not known, the gate that should have refused it or that no gate covers it, the kind of defect, why it was missed, and the ticket that fixes it.
- A program checks each record and refuses a malformed one, line by line, before it is committed.
- A program counts the records per gate and per kind, names a gate that missed the same kind twice, and gives the number of such defects per integrated ticket; with no record every count of records is 0.
- The review of the ticket that fixes a defect confirms or corrects the record's gate in one line; you do not confirm each record.
- The published 0.6.0 commit does not change: `--verify-only` still prints `verified` with the pin of ticket 86.

The bundle is `doc/handoffs/2026/workflow-governance/bundle/87-2/`. Its files are the contract; this leaf does not restate them. The commands, the record, the lines and the review's line are in the reference `data/defect-record.md` of the bundle, installed whole to `doc/handoffs/2026/workflow-governance/release-edits/87/defect-record.md`.

### Items

- **A. The record and its checker** (answer T24-1A; T24 (1)): reference sections 2 and 3, the command `check`.
- **B. What counts** (answer 2A): reference section 1 and the field `found` (decision 3).
- **C. Who fills in the gate** (answer 3A): reference sections 4 and 5, and the kept edit of `CodeReview.md` §3 (decision 5).
- **E. The count** (T24 (3)): reference section 6, the command `count` (decision 6).
- **D. The fix starts from a failing test** (T24 (2)): not in this revision; it reopens ticket 83, as decision 4 sets out exactly.

### What revision03 corrects

The initial code review R87-1 of revision02 (`doc/reviews/workflow-governance/87-defect-after-integration-code-review.md`) returned `CHANGES_REQUESTED`. Revision03 is revision02 with these corrections and nothing else; the owner's words, the items and what is not in the ticket do not change.

- **S87-01** (item E). A folder below `--records` that `count` cannot list is a record that cannot be read, so a fault: `count` prints its lines and exits 2 when it found no red. Reference section 6; case `test_a_folder_below_the_records_that_cannot_be_listed_is_a_fault`; mutation M20.
- **S87-02** (item E). A `--repo` that is in a git repository but not the top of its work tree is a fault: `input fault: --repo is not the top of its work tree`, exit 2, nothing on standard output. Reference section 7; case `test_a_repo_below_the_top_of_its_work_tree_is_a_fault`; mutation M21.
- **S87-03** (items A and E; `AGENTS.md` P0 原始碼型別). Gate, kind and found are named types whose values are the reference's words; judging a record without a red of its own gives a typed record, which `count` counts; no output stream is chosen by a string. The printed lines do not change. No black-box case can pin it: the command line shows only the printed lines, and they are the same before and after. It is evidenced by the strict checker's cell T1, which shows that the types hold together, and by the code review, which reads that the types exist and are used; no program or gate is added for it.
- **S87-04** (items A and E). Six properties that revision02's candidate gets right had no case: only the first 狀態 row of a leaf decides; a red line is escaped to one line; every `VALUE_INVALID` of a record is printed; a leaf of the index that cannot be read is a fault; `count` with a record that cannot be read exits 2; a record nested too deep is `RECORD_INVALID`, exit 1. Each now has a case and a mutation (M23 to M28), and so has a `check` of two records that cannot be read, which prints two fault lines and `RECORDS FAULT (2)` (M29).
- **S87-05** (item E). git is run without the variables of the caller's environment whose names start with `GIT_`, so that only `--repo` chooses the repository. Reference section 6; case `test_the_git_variables_of_the_caller_are_not_used`; mutation M22. The review classed it as a hardening note that does not block; the control plane took it in because the same function changes for S87-02.
- The reviewer's notes that a person could trip on are entries of `not_built`: the reasons of a usage error are not printed; very long numbers and very deep nesting are refused as an invalid record; a junction or link below `--records` is followed; a 狀態 row inside a fenced block is read as a table row; `count --records -d` takes `-d` as the value.

### Not in this ticket

- Item D, the key of the spec bundle that names a record and the lint's refusal of a bundle that names one and has no case failing at the base: a change of the bundle format and of its lint, which ticket 83 owns (decisions 1 and 4). The owner decided so (order item 0ai (4)); until that reopening is integrated, the control plane checks by hand, when it freezes the bundle of a ticket that fixes a recorded defect, that the bundle holds a case that fails at the base.
- The floor of T23 and its tools; any change of what a gate refuses; a record of a defect of another project; the seat-cost rules ticket and the reopened ticket 84 (order item 0af).
- A release: the script and the reference wait outside the payload and are published with the version after 0.6.0 (order item 0ac (1); decision 2).
- A change of `AGENTS.md` or `CodeReview.md`: their two edits are kept for that release (decisions 3 and 5).
- Records of defects found before this ticket: until its integration the control plane keeps the records of this repository by hand (T24 (4)); none exists today.

### Decisions, with their evidence

The drafting seat D87-1 ran each probe below in a disposable clone of `cp/wave3` at `3550bc1a79e69e5eaf89fe3970dabdaabcaac764` with bundle `86-1` applied by a script of its own: the eight `git mv` of its leaf's boundary, the `git rm` of `unreleased/README.md` and of the folder `doc/handoffs/2026/workflow-governance/release-edits/84/`, its five `tests` at their `install_to`, its twenty-nine edits in manifest order (each old text found once), the version of `.claude-plugin/marketplace.json` set to 0.6.0, and the generator, which printed `publication commit c25dfa86b385d50ddbec2b45f19d05c6c03a62d3` and `pin verified against the declaration`; the pin is the clone's, and the real one is ticket 86's. There, `tests/test_wave4_release.py`, `tests/test_plugin_payload_boundary.py`, `tests/test_plugin_publication.py` and `tests/test_gate_contract.py` gave `385 passed, 1 skipped` (the skip: "this host cannot make a link here"). Python 3.11.9, pytest 9.1.1, mypy 2.3.0, git 2.54.0.windows.1. Where it says "the prototype", it means a throwaway script of the seat's, written to see that the acceptance tests can pass, and not kept; a prototype result is the seat's statement, not evidence. The rule-only review RR87-1 repeated the checks it needed in a clone of `deac4968` with ticket 86's candidate `586b90b10637d8c3bfb29e4ac5d219519660f91c` merged, whose bundle is `86-2`; its results are its statements too, and the evidence is what the cells give at the dispatch base.

1. **A new ticket, and item D a reopening of ticket 83.** Items A, B, C and E are a feature that no leaf declares: the lookup below names no ticket whose features or paths are a defect record or a count of defects, and `rework_report.py` (ticket 73) counts review rounds before integration, not defects after it. So they are a new ticket (`ticket-ownership.md` section 5: "a new ticket number is for a feature no ticket owns"), and the id is 87, the next after `86-wave4-release.md`. Item D changes the manifest's keys and the lint's refusals: those are the features `spec bundle format` and `spec bundle lint` of ticket 83's `johnny-ownership` block, and ticket 83 is `INTEGRATED`. A change to a feature whose ticket is `INTEGRATED` reopens that ticket and "does not open a new ticket" (same section). So the rules give two tickets: this one and a reopening of ticket 83. The owner's answer "1A" chose one small ticket (order item 0ac (1)); the brief directs that the first one is drafted, the one that gives the record, its checker and the count, and that the rest is described exactly; decision 4 is that description. The owner decided so on 2026-12-22 (order item 0ai (4), "票87選A"): this ticket stays as drafted, and item D is built later as a reopening of ticket 83. Decomposition (`ticket-decomposition.md`, Closed decision): one observable closure (a record is checked and counted), one implementation owner, one script, a finite matrix of nineteen cases (twenty-nine in revision03), deterministic verification; the review's line (item C) is a rule text with no code; `READY_LOW_MODEL`. The leaf carries both ownership blocks. The lookup, run in the scratch clone with the leaf added to the index, printed three candidates, tickets 18, 65 and 66, each through its `modify = tests/` entry (and ticket 18 through `modify = doc/` too); with the block filled it printed `LOOKUP PASS 3` (完成定義, LOOKUP). The control plane runs it again before it commits the leaf, because a leaf committed after this draft can add a candidate, and commits the map with it.
2. **Where the files stand until the next release.** After ticket 86 every file under `skills/` is published, and a probe showed what a new or changed file there does before a release. In a probe branch of the clone, a new script and a new reference under `skills/johnny-project-takeover/` and one line appended to `spec_bundle_lint.py` made `--verify-only --ref refs/heads/publication-0.6.0` exit 1 (`PublicationMismatchError: the pinned commit is missing declared paths`), turned `test_l5_stale_candidate_pin_is_named_before_generation` red, skipped nine tests of `PinnedTreeBindingTests` as "current pin is stale", and turned three tests of `ReadmeNamesEveryScript` in `tests/test_gate_contract.py` red (the scripts README must name and count every script of the folder). The way tickets 83 to 85 waited, under `unreleased/`, is closed: `test_no_file_is_left_under_unreleased` of ticket 86 (`tests/test_wave4_release.py`) refuses any file there, committed or untracked and not ignored, and changing that case would change an acceptance test of ticket 86. So the files wait in a folder outside the payload that no test reads, the one ticket 84 used for its kept edits: `doc/handoffs/2026/workflow-governance/release-edits/87/`. It holds the script defect_record.py, its reference defect-record.md (installed whole from the bundle), and two kept edits (decisions 3 and 5). The tests reach the script through one constant, `SCRIPT` of `tests/defect_record_support.py`. Nothing under a published path changes, so V1 prints `verified` with the pin of ticket 86. The release of the next version then: moves defect_record.py to `skills/johnny-project-takeover/scripts/` and defect-record.md to `skills/johnny-project-takeover/references/`; changes `SCRIPT` to the new path; applies the two kept edits; adds a section for the script to `skills/johnny-project-takeover/scripts/README.md` and its name and count to the introduction and to the paragraph on an unexpected error (the three tests above); deletes the folder. The two moves and the edit of `CodeReview.md` go in one commit: that edit names the reference at its new path, and applied alone it turns `test_every_path_shaped_token_resolving_nowhere_is_declared` and `test_the_committed_payload_is_closed` of `tests/test_plugin_payload_boundary.py` red (measured by the rule-only review). In a probe branch of the clone, the two moves and the two kept edits, with the generator run again, left `tests/test_plugin_payload_boundary.py` and `tests/test_entry_read_only_lookup.py` green (`101 passed`): the reference and the two edits add no path token that resolves nowhere. The control plane adds this to the carried rows of `REQ-20261120-044` for that release. The reference is written as it reads after that release ("in the scripts folder of this skill"); until then this leaf and the constant say where the script is.
3. **The record** (reference section 2). Its place in a project is doc/defects/<year>/<id>.json, and in this repository the same, `doc/defects/2026/` for this year; `count` takes the directory, so the place is not a contract of the script. "Target project 正式來源" of `AGENTS.md` lists no place for it, and a change of that list is a change of a published rule file, so this ticket does not make it: the line `doc/defects/<year>/DEF-YYYYMMDD-NNN.json`, after the line of the code-review records, is a kept edit (`agents-sources.old` to `agents-sources.new`) that the release applies. Until then the reference states the place; nothing reads that list for this ticket. The file is JSON, because the standard library reads it and the bundle's manifest is JSON (`spec-bundle.md` section 2). Eleven keys, each required, with `null` the only way to say "not known" (`introduced_by`) or "not yet" (`fixed_by`); the gate is one of the five gates of T24 (1) or `NO_GATE`, in the owner's sample's order of the line "哪一關本來該擋下"; the kind is one of the twelve rows of the table "Defect categories" of `skills/johnny-project-takeover/references/review-checks.md`, which `modules/tickets/TEMPLATE.md` cites for the defect classes of a ticket, plus `UNLISTED` (the template says that a class not listed becomes a ticket defect; a record must still be able to say it). The id is `DEF-YYYYMMDD-NNN`, after the form of the requirement and ADR ids; `seen_on` is not after the day of the id. The free text is in the language the project's owner reads, in this repository Traditional Chinese, as the sample the owner saw was; it is not tagged and no program reads it. A ticket is named by its leaf path, which `count` and a later check can find; the shape is that of a ticket leaf of `ticket-ownership.md` section 1. What `check` prints for each defect of form: section 3 of the reference, one code per defect: `RECORD_INVALID`, `KEY_UNKNOWN`, `KEY_MISSING`, `VALUE_INVALID`, `NAME_MISMATCH`, `ID_REPEATED`, then `RECORDS PASS <n>` (exit 0) or `RECORDS FAIL (<k>)` (exit 1); an unreadable file is a fault (exit 2, `RECORDS FAULT (<f>)` when there is no red); usage exit 3. A record holds no amount of money, no secret, no personal data and, in this repository, no name of another project; no program checks the content, and the reference says so.
   **What counts (item B).** The field `found` has the three values of answer 2A, `IN_USE`, `AFTER_DEPLOYMENT` and `LATER_TICKET`, and none for a review, so a record cannot say that a review found it, and a hardening note has no value to be written with (reference section 1). That is as far as a program holds the line. Whether the behaviour is wrong, and whether it was seen after the integration of the ticket that brought it in, is judged by the control plane when it writes the record and checked by the review of the fix ticket (section 5). `check` does not compare `seen_on` with the integration of `introduced_by`: the leaf's integration commit is not a field of every leaf, and the review reads it.
4. **Item D, exactly: the reopening of ticket 83** (T24 (2); not in this bundle). A new revision of ticket 83's leaf, reopened from `INTEGRATED` (`ticket-ownership.md` section 5), with a bundle of its own:
   - **The key.** `spec-bundle.md` section 2 gains one optional key of schema 3, `defect_record`: an object with exactly the keys `id`, a record id of `DEF-YYYYMMDD-NNN` (defect-record.md section 2), and `case`, a case of rule V11. The section allows an optional key ("Every key below is required unless it says optional or names a schema"); a new schema 4 would make every program that reads schema 3 (the runner, the read-back generator, the lint) read a fourth schema, so an optional key is the smaller change. A bundle without the key is read as now, so the frozen bundles `83-1` to `86-2` pass the lint unchanged; cells K1 to K7 of that bundle show it.
   - **The case that fails at the base.** The key's `case` must be the `case` of an entry of `sentences`. Then the existing `red` of the runner proves it, with no change of the runner: a sentence whose case is not collected is `RED SENTENCE_UNMATCHED`, a case outside `pass_at_base` that does not fail is `RED UNEXPECTED`, and a case of `sentences` is never in `pass_at_base` (rule V14). The lint cannot see the cases, which only a collection gives (V14). Whether the case fails "because of the defect" is judged by the rule-only review of that bundle; a mutation that undoes the fix and turns the case red, which the bundle can name, shows that the fix is what makes it pass.
   - **The lint rules**, in the table of section 4: `UNKNOWN_KEY defect_record` in schema 1 and 2 (the existing code); `WRONG_TYPE defect_record` for a value that is not an object; `UNKNOWN_KEY` and `MISSING_KEY` for the keys inside it; `BAD_VALUE defect_record.id` for an id of another form and `BAD_VALUE defect_record.case` for a case that breaks V11; and one new code, `DEFECT_CASE_MISSING defect_record.case: <case> is the case of no entry of sentences, so red does not prove that it fails at the base`. Each is one line counted in `LINT FAIL (<n>)`, exit 1; nothing else of the exits changes.
   - **Where it stands until the release after it.** The lint and `spec-bundle.md` are published files after ticket 86, so the reopened revision's changes wait as kept edits, as this ticket's do, or are made by that release ticket itself; until then the lint does not refuse such a bundle, and the control plane checks the key by hand when it freezes a fix ticket's bundle.
   - The record says which ticket fixes it (`fixed_by`); the bundle key says which record a bundle fixes. Both are needed: the review of item C starts from the record, the lint of item D from the bundle.
5. **Item C, exactly** (answer 3A; reference sections 4 and 5). The control plane fills in every field of a record, the gate among them; it sets `fixed_by` when it writes the fix ticket and corrects the gate after the review; those are record changes that the reference gives to the control plane, which `specification-ticketing.md` (section rule-process-tier, **Records**) allows for transitions "a governance rule assigns to the control plane". The check stands in three places: (1) the request of the fix ticket's first code review holds one line `defect_record: <path>` per record whose `fixed_by` names the ticket, written by the control plane, which labels every review request already (`CodeReview.md`, rule-review-label); (2) the reviewer writes in its review section, before the `review-verdict` block, `defect-gate: <id> CONFIRMED` or `defect-gate: <id> CORRECTED <gate>`, a plain line that `integrate.py` and `rework_report.py` do not read, so it changes no integration decision and no count of rounds; (3) the rule text: reference section 5, and at the release one bullet at the end of `CodeReview.md` §3, after the bullets of the rework record, which points to it (the kept edit `codereview.old` to `codereview.new`). §3 is chosen because it holds what a review section must contain (the `review-verdict` and `rework-record` blocks); §4 routes findings, and a wrong gate in a record is not a finding of the ticket under review. A program holds the closed set of gates and the form of the record; it does not check that the request or the section holds the line, and whether the gate is right is the reviewer's judgement (reference section 5, last paragraph; `not_built`). A check of the line would be a new gate on review records, which the brief leaves out.
6. **The count** (T24 (3); reference section 6). `python defect_record.py count --records DIR --repo DIR`. Input: a directory of records, read at any depth, every file whose name ends in .json, so year folders work and a README beside them is not read; and the work tree of the repository, whose integrated tickets are the ticket leaves of its index whose 狀態 row starts with `` `INTEGRATED` `` (the leaves of `ticket-ownership.md` section 1, read as its lookup reads them). A reopened ticket is not counted while it is reopened, because its row says `PLANNED`. Output: one `GATE` line per gate and one `KIND` line per kind, all of them with their zeros, in table order, as `rework_report.py` prints every cause; one `REPEAT <gate> <kind>` line per pair that two or more records share ("a gate that misses the same kind twice is the one to strengthen", T24 (3)); `TOTAL records=<n> integrated=<t> per_integrated=<r>`, the measure T18 reads, `<r>` with three decimals or `none` for no integrated ticket; then the red lines of `check`, and a red record is not counted. Exits: 0, 1 for a red, 2 for a fault (a git query that fails prints nothing on standard output), 3 for usage, as every gate script. With no record at all every count is 0 and the exit is 0; this repository has none today, and `--records` must be a directory, so the count is first run on it once the first record is written. Cell R1 runs `count` on this repository with an empty directory and shows its number of integrated tickets, the `INTEGRATED` leaves of the index at the candidate (40 in the rule-only review's release clone, where ticket 86 is still `IN_PROGRESS`). Only the state `INTEGRATED` counts: the older leaves of this repository that end in `DONE`, `CLOSED` or `REVIEW_APPROVED` are not counted, because the template's eight states make `INTEGRATED` the state of a ticket whose work is on the shared branch, and a record is about a defect found after that (a rule that could not be decided; the rule-only review judges it).
7. **Which runner, the acceptance tests and the mutations.** The runner does not change, so the seat runs every step with `skills/johnny-project-takeover/scripts/spec_bundle_runner.py` of its worktree, which is ticket 86's moved runner: `check` (five lines, the last `EFFORT OK high`), `install`, `red`, the code until the group `tests` passes, the commit, `run` for `base`, `checks` and `final` in manifest order, `verify`, the patches and `mutate`, and `receipt`; no by-hand cell stands beside a step (ticket 85, decision 8). The acceptance tests are two files and a helper, black-box: the script is run as a command line and nothing of it is imported. They pass `mypy --strict --python-version 3.11` and hold no `Any`, `cast` or `type: ignore` (the seat's run: `Success: no issues found in 3 source files`). They collect at the base and every case fails there because the script does not exist: the helper asserts that it exists before each run. With the prototype the two files gave `19 passed`; with the prototype at the script's path and the five data files at their `install_to`, the seven files of cell P1 gave `423 passed, 1 skipped`, and V1 printed `verified c25dfa86b385d50ddbec2b45f19d05c6c03a62d3`, the clone's pin, unchanged. The base runner's `red` in the layout after the release is in 完成定義 (RED). `pass_at_base` is empty: a new ticket (`spec-bundle.md` 5.4). The mutations M01 to M19 each name the case they must turn red; the seat applied each change to the prototype and ran the case: each failed. The implementing seat writes the patches after its commit. Revision03 adds ten cases with the mutations M20 to M29, and two functions to the helper: `run` takes variables to add to the script's environment, and `unreadable` keeps a file or folder from being read while the script runs, on Windows by holding it open shared with no reader and elsewhere by the mode 000; where the path stays readable, as for a superuser, the case skips with the reason "this host cannot keep a file or folder from being read here". Decision 11 gives the drafting seat's runs of revision03.
8. **The plain sentences and `not_built`.** One sentence per case, nineteen in revision02 and twenty-nine in revision03, in `zh-Hant` (order item 0w, "1A"), each saying what the owner would see when the case passes and no more than its case proves; the nineteen of revision02 are unchanged. `not_built` holds eight entries in revision02 and thirteen in revision03, the five added being the review's notes (above). `owner_words` holds seven quotations, each found in its row: the question "要做到穩定產出還缺什麼" and "1A" of the row of order item 0ac, "T24-1A", "2A" and "3A" of the row of order item 0ae, "A" of the row of order item 0af, and "票87選A" of the row of order item 0ai.
9. **The full-suite cells, the boundary, the tier, the profile and the difficulty.** F0 (base clone, host lock) and F1 (worktree, host lock), as `spec-bundle.md` 5.5 and 5.7 require; F1's failure set is a subset of F0's. The boundary creates the nine paths of the bundle and the script, `modify` names the script and the reference because the gate's grammar needs one `modify` entry (ticket 85, decision 1), and `forbid` holds every published tree, `unreleased/`, the files of tickets 83 to 86 and the root documents; `doc/` is not forbidden as a whole, because a `forbid` entry wins over `create` and this ticket's folder is under it. Tier strict (above). `implementation-standard` with the reviewer `ticket-review` (`doc/runbooks/dispatch-model-profile.md`, selection rule 2); no `HardTicketAssessment`. The manifest's `seat` takes its profile from the registry and its model and effort from `doc/handoffs/2026/workflow-governance/usage-expectation.json`; before the seat starts, the control plane looks up the provider's current model tiers (order item 0x). Difficulty low: one standard-library script that reads JSON and one git listing and prints counts, the pattern of `rework_report.py`.
10. **What must hold at this ticket's dispatch.** Ticket 86 is `INTEGRATED` on `cp/wave3`, and at the dispatch base: `skills/johnny-project-takeover/scripts/spec_bundle_runner.py`, `spec_bundle_lint.py` and `ticket_ownership.py` exist, `unreleased/` holds no file, `doc/handoffs/2026/workflow-governance/release-edits/` holds no folder `87`, `refs/heads/publication-0.6.0` names the commit that `.claude-plugin/marketplace.json` pins and V1 at the base prints `verified` with it, and each kept old text occurs once in its target (`codereview.old` in `CodeReview.md`, `agents-sources.old` in `AGENTS.md`), which the control plane checks again. The control plane fills `base` and `branch`, runs the lint with the leaf, makes the read-back with `spec_bundle_readback.py show`, writes the record after the owner's answer with `record`, and runs RED0.
11. **Revision03, the drafting seat's runs** (statements, as decision 7's are; the evidence is what the cells give at the dispatch base). The seat D87-3 worked in the fixed working copy `.worktrees/slot-01`, detached at `5dc33d81` of `cp/wave3`, and restored it after each run; it made no clone of the project but the runner's own. Its prototype is revision02's candidate script with the corrections of S87-01, S87-02, S87-03 and S87-05; with it, `mypy --strict --python-version 3.11` printed `Success: no issues found in 4 source files` for the script and the three test files, and the two acceptance files gave `29 passed` on Windows. The candidate script of `d8cbcc4b` as it is gave `3 failed, 26 passed`: the cases of S87-01, S87-02 and S87-05 fail, and the seven new cases of S87-04 pass, so those cases describe what the review found. Each of M01 to M29, applied to the prototype, turned its named case red by an assertion. The new cases were run on Windows only; on Linux the fixture of a folder or file that cannot be read uses the mode 000, and the CI run of the implementing seat (C1) is the first run there. R1 pins no number: its cell expects exit 0, and its last line, `TOTAL records=0 integrated=<t> per_integrated=0.000`, is judged with `<t>` the number of `INTEGRATED` leaves at the candidate, which moves as tickets are integrated.

## 實作範圍、依賴與 ticket elements

### 角色指派（必填）

- 流程／Grill／ticket owner：control plane.
- implementation owner：`implementation-standard` seat in the worktree of the Agent Context binding, started with the model and effort of the manifest's `seat`.
- reviewer：`ticket-review` seat in its own worktree.
- **Owner override record**：`N/A`
- `ImplementationHandoff`：this ticket and the bundle `doc/handoffs/2026/workflow-governance/bundle/87-2/` at the digest on the state row, with its confirmation record beside it.
- `ImplementationReturn`：`COMPLETED → ACTION_COMPLETED`／`BLOCKED → HALT`／`CHANGE_DETECTED → REQUIREMENT_CHANGED → Grill`。An acceptance test that cannot pass without contradicting the reference, or the reference contradicting a test, is a `CHANGE_DETECTED` return naming the test and the section; the seat changes neither.

### 前端組合與依賴注入

**N/A reason**：a command-line script; no UI boundary.

- element 路徑：不適用
- 實際原始碼路徑：the paths in the boundary block
- 公開契約／資料模型：the record (reference section 2), the commands, lines and exit codes (sections 3, 6 and 7), the review's line (section 5).

## TDD 設計

The acceptance tests are written; the seat makes them pass and does not change them.

1. 正常行為：`test_a_record_of_the_fixed_form_passes`, `test_every_value_of_each_closed_set_is_accepted`, `test_records_are_counted_per_gate_per_kind_and_per_integrated_ticket`, `test_no_record_gives_zero_counts`, `test_only_leaves_whose_state_is_integrated_are_counted`, `test_only_files_whose_name_ends_in_json_are_read`.
2. 規則違反／輸入錯誤：`test_a_value_outside_its_closed_set_is_refused`, `test_a_missing_or_an_unknown_key_is_refused`, `test_a_file_that_is_not_one_json_object_is_refused`, `test_the_file_name_must_be_the_id`, `test_a_day_that_is_not_a_day_of_the_calendar_is_refused`, `test_a_ticket_that_is_not_a_ticket_leaf_is_refused`, `test_a_text_that_is_blank_or_not_one_line_is_refused`, `test_two_records_with_one_id_are_refused`, `test_every_red_of_a_record_is_listed_in_order`, `test_a_malformed_record_is_listed_and_not_counted`, `test_a_usage_error_exits_3_and_prints_nothing`; revision03: `test_every_value_that_breaks_its_rule_is_listed`, `test_a_red_line_stays_one_line`, `test_a_record_nested_too_deep_is_invalid`, `test_only_the_first_state_row_of_a_leaf_decides`.
3. 外部失敗／fail-closed：`test_a_record_that_cannot_be_read_is_a_fault` (exit 2, and a red still exits 1), `test_a_repository_that_git_cannot_read_is_a_fault` (exit 2, nothing on standard output); revision03: `test_two_records_that_cannot_be_read_are_two_faults`, `test_a_folder_below_the_records_that_cannot_be_listed_is_a_fault`, `test_a_record_that_cannot_be_read_makes_the_count_a_fault`, `test_a_leaf_that_cannot_be_read_is_a_fault`, `test_a_repo_below_the_top_of_its_work_tree_is_a_fault`, `test_the_git_variables_of_the_caller_are_not_used`.
4. 回歸保護：the payload, publication, path-length, release and scripts-README tests that cell P1 runs unchanged, and V1.

### 適用的缺陷類別

| # | 類別 | 是否適用 | 本工單的必要案例 |
| --- | --- | --- | --- |
| 1 | 路徑前綴誤匹配 | 是 | a ticket leaf that is README.md, uses a backslash, holds `..`, lacks the feature folder, ends in .txt, starts with a slash or a drive, or lies outside the ticket tree; a leaf of the index against an untracked one; the template and a README of the ticket tree, which are not leaves; a `--repo` that is a folder inside the work tree; `GIT_DIR` and `GIT_WORK_TREE` of the caller naming another repository |
| 2 | null／空字串／陣列 | 是 | `null` for `introduced_by` and `fixed_by` against a leaf; an empty string as a leaf; a blank or white-space text; a directory without a record; a repository without an integrated ticket (`none`) |
| 3 | 權限繞過 | 是 | a value of `found` for a review note; a reopened ticket's row that holds `INTEGRATED` later in its cell; a state word in a later cell; a second 狀態 row that says `INTEGRATED` after a first that does not; a red record that would otherwise be counted |
| 4 | Token 格式與比較 | 是 | the id `DEF-YYYYMMDD-NNN` with a day of the calendar and `000`; a day `YYYY-MM-DD` and one after the id's day; the closed sets compared exactly, case kept (`missing_values` refused) |
| 5 | 錯誤碼是否一致 | 是 | one code per defect and its order, every `VALUE_INVALID` of one record among them; a red line escaped to one line; `RECORDS FAIL (<k>)` and `RECORDS FAULT (<f>)` with the count; red before fault; usage exit 3 with nothing on standard output |
| 6 | 例外是否會拋出 | 是 | a record that cannot be read, a folder below `--records` that cannot be listed, a leaf of the index that cannot be read, a `--repo` that is not the top of its work tree and a git query that fails are exit 2 with the reason on standard error, never a traceback that exits 1; a record nested too deep for the reader is `RECORD_INVALID`, exit 1, not an unexpected error |

## 完成定義與證據

Before the dispatch, the control plane fills the manifest's two `<AT_DISPATCH>` values (decision 10), makes the read-back with `spec_bundle_readback.py show`, writes the confirmation record after the owner's answer with `record`, and runs **RED0**: the base runner's `red` on the frozen bundle, `RED VALID`.

- **Order**: the dispatch file gives the steps of the seat instruction, with the runner of the worktree, in this order: `check`, `install` and `red` before the first edit, returning `BLOCKED` at the first exit that is not 0; the code until every cell of the group `tests` exits as expected, where the seat may take as its starting material, after `check`, `install` and `red`, the script of revision02's candidate with `git show d8cbcc4b7ad4bdac42d283692a4811f9bccf7f3b:doc/handoffs/2026/workflow-governance/release-edits/87/defect_record.py` (the branch of revision03 is a new branch from the tip that holds this leaf, the manifest's `base`, so the nine paths of D1 are created again on it); the commit; `run` for `base`, `checks` and `final` in manifest order; `verify --candidate` with the last commit; the patches and `mutate`; C1 after the push; `receipt` with the extra cell C1; P9 and E1.
- **CHECK**: five lines, each `OK` or `CLEAN`, the last `EFFORT OK high`. **INSTALL**: the five lines, then `TEST` for the three `tests` entries and `DATA` for the five data files. **RED**: `RED VALID`, 29 cases, every one failed. RED0 at the dispatch base is the evidence. Before it, for revision02, the drafting seat and the rule-only review each ran the moved runner's `red` in a layout after the release, with `base` and `branch` filled in a copy of the manifest: 19 cases collected, `19 failed`, `RED VALID`, each with `AssertionError: the script does not exist`; for revision03 the drafting seat D87-3 ran the runner's `red` of `5dc33d81` the same way: 29 cases collected, `29 failed`, `RED VALID`, each with the same message. Those are statements. The draft with `<AT_DISPATCH>` prints `BAD_VALUE base` and `BAD_VALUE branch` at the lint, as every draft does until the control plane fills them.
- **LOOKUP**: at the dispatch base the control plane runs `ticket_ownership.py lookup` for this leaf, which must print `CANDIDATE` for exactly tickets 18, 65 and 66 and `LOOKUP PASS 3`, and `map --check`, which must pass; a leaf committed after the draft can add a candidate (decision 1). Ticket 83 is not a candidate: its paths do not overlap these and its features have other normal forms; it is the owner of item D (decision 1), which this revision does not build.
- **P1**, **T1**, **V1** (`verified` with the pin of ticket 86), **L1** (`LINT PASS`), **R1**: the manifest's cells, exit 0; R1's last line is `TOTAL records=0 integrated=<t> per_integrated=0.000`, where `<t>` is the number of `INTEGRATED` leaves at the candidate. **F0**, **F1**: F1's failure set is a subset of F0's.
- **D1**: the manifest's cell D1 prints exactly these lines:

```text
A	doc/handoffs/2026/workflow-governance/release-edits/87/agents-sources.new
A	doc/handoffs/2026/workflow-governance/release-edits/87/agents-sources.old
A	doc/handoffs/2026/workflow-governance/release-edits/87/codereview.new
A	doc/handoffs/2026/workflow-governance/release-edits/87/codereview.old
A	doc/handoffs/2026/workflow-governance/release-edits/87/defect-record.md
A	doc/handoffs/2026/workflow-governance/release-edits/87/defect_record.py
A	tests/defect_record_support.py
A	tests/test_defect_record_check.py
A	tests/test_defect_record_count.py
```

- **VERIFY**: `verify --candidate <candidate>`: exit 0.
- **P0 (S87-03)**: T1 passes, and the code review reads that gate, kind and found are named types, that judging gives a typed record which `count` counts, and that no output stream is chosen by a string; no cell checks it.
- **反向突變證據**: the manifest's `mutations` M01 to M29, each patch written by the seat against its last commit, run by `mutate`: each `MUTATION RED`. The STATEMENT lists each with its sentence. **MH**: the reviewer applies at least two patches by hand with `git apply` in its own working copy at the candidate, runs the named test file whole, sees the named case fail, and after each patch restores the file exactly and checks its sha256; it makes no disposable clone and no other copy of the project (order item 0an of `REQ-20261120-044`).
- **A path a person walks** (for the reviewer; words only): write one record by hand as reference section 2 says, at `doc/defects/<year>/<id>.json` below a scratch folder, with one mistake, such as a gate written wrong; run `check` on it and see one line that names the field and `RECORDS FAIL (1)`, exit 1; correct the mistake and see `RECORDS PASS 1`, exit 0; then run `count --records <the folder doc/defects> --repo <the working copy>` and see the record under its gate and its kind and `records=1` in the last line, exit 0.
- **CI evidence** (C1): one run on a commit of this branch with both jobs `success`, the ownership gate step printing `OWNERSHIP PASS`, and `ci/check_registered_failures.py` printing no mismatch line on either job.
- **Receipt**: built by `receipt` from the captures in the out directory (CHECK, INSTALL, RED, the manifest's cells, the mutations, VERIFY), with `--extra-cell` for C1, `--tool` for the three scripts of the ticket 48 checker (`doc/reviews/workflow-governance/evidence/48/receipt_check.py:17-19`), and a `--statement` whose first line is `return:` and which lists each mutation with its sentence, the F0 and F1 failure sets side by side, and the residue removed. It passes P9 (`python -I -X utf8 doc/reviews/workflow-governance/evidence/48/receipt_check.py <receipt> <worktree>`) and then E1 (`evidence_gate.py <receipt> --repo <worktree> --candidate <candidate> --tool skills/johnny-project-takeover/scripts/index_pins.py --tool skills/johnny-project-takeover/scripts/receipt_fence_check.py --evidence-root <out> --require-cell P1 --require-cell T1 --require-cell RED --require-cell M01 --require-cell V1 --require-cell R1 --require-cell F1`), E1 last.

## 正式環境移植 SOP

- None. Nothing is published; the publication commit and the marketplace pin do not change (V1). After the integration the control plane adds to the carried rows of `REQ-20261120-044` what the release of the next version does with the folder `release-edits/87/` (decision 2), and from then on writes the records of this repository under `doc/defects/` and checks each with `check` before it commits it (reference section 4).

## 完成回寫

- 實際檔案：
- commit：
- WorkProgress：不適用
