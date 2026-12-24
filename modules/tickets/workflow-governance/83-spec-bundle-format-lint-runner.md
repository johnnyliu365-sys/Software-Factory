# 83｜A ticket's machine part is a spec bundle: the format, its lint, the runner and the receipt builder

| 欄位 | 內容 |
| --- | --- |
| 對應規格 ID | `SPEC-AI-WORKFLOW-WORKFLOW-GOVERNANCE-20260805-01KZ6T8V2R4Y6B8D0F2H4J6M8P`（`REQ-20261120-044` T20 (3) and (4), T21 rule (0), T22 (3) and (5); order items 0h, 0i, 0k, 0q and 0r; revision08 and revision10 as revision10's leaf names them; revision11: order item 0ak, item 5 of its table, and order item 0ap, part 2 of its sample and question 3） |
| 規格撰寫 AI | revision11: the ticket-drafting seat D91-1, from the control plane's brief, with the acceptance tests and the data files of bundle `83-5`; the bundles `83-2` to `83-4` by the seats D83-2 to D83-4 (owner decision "2B") |
| 第一步排查起點 | `doc/context/workflow-governance/main.md` |
| PRD 索引 | `PRD-20261120-044` |
| 需求變更 | `CHG-20261120-044` |
| Sealed Context binding | 不適用 |
| Agent Context binding | ticket revision12 / receipt under the `out_dir` that the dispatch of revision12 names (the receipts of the earlier revisions stay as returned) / owner implementation seat, a new agent / worktree: the working copy under `.worktrees/` that the dispatch names, not one of an earlier revision / branch: the manifest's `branch` / baseline: the manifest's `base` |
| 實作語言 | Python 3.11; the lint uses the standard library only（CONTEXT.md Implementation language） |
| Closure revision | revision12, which is revision11 with the exact fixes of the rule-only review RR83-11 (S83R11-01 to S83R11-11); revision11 was never dispatched. It is a new closure revision of a ticket reopened from `INTEGRATED` (`skills/johnny-project-takeover/references/ticket-ownership.md` section 5, items 1 and 4); its first code review is its initial review, and the count of reviews starts again (`CodeReview.md` §5, rule-review-label). Closure revision10 was that of the previous reopening |
| Strict checker | `mypy --strict --python-version 3.11` (mypy 2.3.0): cell T1 of the manifest |
| Profile / resource | the manifest's `seat` (`doc/runbooks/dispatch-model-profile.md`) |
| XSS classification | 不適用：no browser, WebView or DOM input; the lint reads a manifest, the files of a bundle and one blob of git, and prints lines |
| 狀態 | `PLANNED`; reopened from `INTEGRATED` at `4c32c3ac6f8a99e07332e696be57b63a8323abdf`; reason: the bundle format gains the key cases, with which a bundle answers the project's list of cases to test, and the lint refuses a bundle that leaves an open row of that list unanswered, as order items 0ak (item 5) and 0ap (question 3) of REQ-20261120-044 ask |
| 共同基準 | the manifest's `base` |
| 實作者 | `implementation-standard` seat, a new agent, in the working copy of the Agent Context binding |
| 審閱者 | `ticket-review` seat |
| 責任邊界 | the new lint and the format's reference as they read after the next release, and two kept release edits, all in the folder `doc/handoffs/2026/workflow-governance/release-edits/83/`; a test helper and three acceptance test files |
| 禁止修改 | every published path, `unreleased/`, the files of tickets 84 to 90, the acceptance tests and helpers of the spec bundle tools, `library/`, `modules/`, `ci/`, `.github/`, `.githooks/`, the root documents |
| 環境 | `LOCAL` and GitHub Actions on the development repository; nothing is published |

## 邊界宣告（機器可讀，整合前由閘門讀取）

```johnny-boundary
modify = doc/handoffs/2026/workflow-governance/release-edits/83/spec_bundle_lint.py
create = doc/handoffs/2026/workflow-governance/release-edits/83/spec_bundle_lint.py
create = doc/handoffs/2026/workflow-governance/release-edits/83/spec-bundle.md
create = doc/handoffs/2026/workflow-governance/release-edits/83/agents-sources.old
create = doc/handoffs/2026/workflow-governance/release-edits/83/agents-sources.new
create = doc/handoffs/2026/workflow-governance/release-edits/83/scripts-readme-lint.old
create = doc/handoffs/2026/workflow-governance/release-edits/83/scripts-readme-lint.new
create = tests/spec_bundle_cases_support.py
create = tests/test_spec_bundle_cases_list.py
create = tests/test_spec_bundle_cases_answers.py
create = tests/test_spec_bundle_cases_kept.py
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
forbid = doc/handoffs/2026/workflow-governance/release-edits/87/
forbid = doc/handoffs/2026/workflow-governance/release-edits/88/
forbid = doc/handoffs/2026/workflow-governance/release-edits/89/
forbid = doc/handoffs/2026/workflow-governance/release-edits/90/
forbid = tests/spec_bundle_support.py
forbid = tests/spec_bundle_readback_support.py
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
feature = spec bundle format
feature = spec bundle lint
feature = spec bundle runner
feature = spec bundle receipt builder
feature = spec bundle seat instruction
feature = confirmation record of a read-back
feature = list of cases to test
```

```johnny-ownership-lookup
candidate = modules/tickets/workflow-governance/18-scrub-before-publication.md | a publication scrub whose boundary covers the whole of doc/ and tests/; it owns no bundle format, lint, list of cases or confirmation record
candidate = modules/tickets/workflow-governance/65-retire-engine-and-private-router.md | it retired the router library and may modify any file under tests/ for those deletions; it owns no spec bundle feature and no list of cases
candidate = modules/tickets/workflow-governance/66-retire-bridge.md | it retired the cross-lifetime bridge and may modify any file under tests/ for those deletions; it owns no spec bundle feature and no list of cases
```

The lookup block holds what `ticket_ownership.py lookup` printed for this leaf (decision U1; for revision10, decision S15 of revision10's leaf).

## 使用者拍板與可觀察結果

Process tier: strict.

The tier is strict because the revision changes a gate script, its verdicts and its exit codes, and the format's reference, and holds a kept edit of `AGENTS.md`, which the release applies to published rule-bearing files (`skills/johnny-project-takeover/references/specification-ticketing.md`, section rule-process-tier).

**Revision11** reopens this ticket. Ticket 83 was `INTEGRATED` with revision10 at `4c32c3ac6f8a99e07332e696be57b63a8323abdf` (`doc/reviews/workflow-governance/wave3-integration-2026-11-18.md`, section "Ticket 83, reopened a second time", the table's last column). The bundle format and its lint are features of this ticket, so a change to them reopens it (`ticket-ownership.md` section 5; decision U1). Revision11 adds the items P and Q below and nothing else. What revisions 03 to 10 built is described by revision10's leaf at `6e9136d058472e16a8e135d4176a4f876871a007` and by the frozen bundles `83-1` to `83-4`.

**The owner's words**, each verbatim from `doc/requirements/active/2026/workflow-governance/REQ-20261120-044.md`; the bundle's manifest carries the same quotations in `owner_words`:

- row "Owner instruction 2026-12-22 (hooks join the plugin; five gaps found by comparing with another project, "把掛勾補進工廠", "12345都做")": "把掛勾補進工廠", "不然任何代理都不會遵守規則" and "12345都做" (order item 0ak). Item 5 of the table the owner answered is "教訓變成機器檢查": one row of a lesson table is one required field, compared by a tool, where here lessons are text that no tool compares.
- row "Owner answer 2026-12-24 (the walked acceptance path, the list of cases, no dispatch without a confirmed bundle, "四項都A"; the measurement of the hook before a subagent is started)": "真的很累" and "四項都A" (order item 0ap). Part 2 of the sample, "情況清單": the project keeps a list of the cases that must be tested; each ticket answers each row with the test that covers it or with why it does not apply; an unanswered row fails the check; a case the owner finds by hand becomes a row. Question 3, option A: "檢查不過，不能派工". "真的很累" is not an instruction (order item 0ap (1)).

**The problem.** A ticket lists the cases its tests cover, and the owner reads each as a sentence before any code (ticket 85), but no program knows a case that the ticket left out, so the owner finds the missing cases by hand. This revision makes each case that was once missed a row of a list that every later bundle must answer, and the lint refuses, before the dispatch, a bundle that does not.

**What the owner will see after this revision:**

- A project may keep a list of cases to test, one file of its own, modules/tickets/CASES.md: a table whose rows each hold an id that never changes, a state (open or closed) and the case in one sentence in the owner's language; a row that no longer applies is closed with its reason and keeps its place.
- Each bundle answers every open row: with the tests of the bundle that cover it, or with "does not apply" and a reason. The answers are keys of the manifest, so the confirmation record covers them, and the bundle names the list it answered by its digest.
- The lint refuses a bundle that leaves an open row unanswered, answers a row the list does not hold or has closed, names a covering test that is not a test of the bundle, gives no reason, or answered another list than the one at its base. Each refusal names the row and says what to do. A list that cannot be read refuses every bundle until it is corrected.
- A case found missing by hand becomes a new row, added at the end of the list; bundles already confirmed or dispatched are not changed by it, and the next bundle must answer it.
- A project without the list is refused nothing and is told nothing new, with two exceptions: a bundle whose base is not a commit of the repository that holds it (a shallow clone that does not reach the base, a bundle copied into another repository) is refused, because the lint cannot tell whether that base holds a list, and the lint of a bundle in a git work tree runs git (reference section 7.5).
- A row added by hand without its first bar, or written with full-width bars, and a list whose name differs from CASES.md only in case, make the list unreadable: they are never passed over in silence (reference sections 7.1 and 7.3).
- Until the next release nothing of this acts: the new lint and its reference wait outside the plugin's payload. The published 0.6.0 commit does not change: `--verify-only` still prints `verified` with the pin of ticket 86 (cell V1).

The bundle is `doc/handoffs/2026/workflow-governance/bundle/83-5/`. Its files are the contract; this leaf does not restate them. The list, the answers, the lines and the rules of a new row are section 7 of the reference `data/spec-bundle.md` of the bundle, installed whole to `doc/handoffs/2026/workflow-governance/release-edits/83/spec-bundle.md`; sections 2 to 4 there name the new key, rules V15 and V16 and the new codes.

### Items

Built by revisions 03 to 10, kept: **A** to **O** (revision10's leaf at `6e9136d0`, section "Items").

Revision11 adds two items:

- **P. The list of cases and the answers** (order item 0ak item 5; order item 0ap part 2): the list's place and form, how a row is added and closed (reference sections 7.1 and 7.5), the key `cases` with `list_sha256` and `answers` (sections 2, 7.2; rules V15 and V16). Decisions U2, U3 and U6.
- **Q. The check before the dispatch** (order item 0ap question 3, "檢查不過，不能派工"): the lint finds the list at the bundle's base and refuses a bundle that does not answer it, with six new codes, each line naming the row and what to do (sections 4, 7.3, 7.4, 7.6). Decisions U4 and U5.

### Not in this revision

- **The read-back's lines for the answers**: each row answered "does not apply" with its reason, and the number of rows the tests cover, shown to the owner before the confirmation. The read-back generator is a feature of ticket 85 (`johnny-ownership` block of `85-read-back-generator.md`: "spec bundle read-back generator"), which is `INTEGRATED`, so this is a reopening of ticket 85, after this revision (decision U1, where its cut is given). The release that moves the new lint over the published one carries that reopening in the same version and does not move the lint without it (decision U7), so no version of the plugin asks a bundle for answers that its read-back does not show the owner. Until that release nothing of this revision acts: the new lint runs only in cell L2, on this bundle, which has no key `cases`.
- The walked acceptance path (order item 0ak item 4, order item 0ap part 1): a later revision, drafted after this one.
- The host hook that refuses a dispatch without a confirmed bundle (order item 0ap part 3): its own ticket.
- Any git hook or host hook; a check that a covering test truly tests its row's case, which no program can make (the rule-only review reads each covering case against its row; reference section 7.6); a change of `modules/tickets/PITFALL-REGISTER.md`; this repository's own list (decision U8); a release (decision U7).
- Any change to the runner, the read-back generator, the seat instruction, `ticket_ownership.py`, `dispatch_lint.py`, `evidence_gate.py` or a published path.

### Decisions of revisions 03 to 10

Decisions 1 to 12 of revision06, R1 to R13 of revision08 and S1 to S17 of revision10 are in revision10's leaf at `6e9136d058472e16a8e135d4176a4f876871a007` (and the first two in revision08's leaf at `9a8674e04cd79a06814ccbdca293c68027c3745a`). They are replaced here by this pointer, as decision S12 of revision10 did for revisions 06 and 08. They hold for revision11 except where a decision U1 to U13 below decides anew.

### Decisions of revision11, with their evidence

The drafting seat D91-1 ran each probe below in its working copy `.worktrees/slot-01`, detached at `6e9136d058472e16a8e135d4176a4f876871a007`, and in scratch folders of its own, with Python 3.11.9, pytest 9.1.1, mypy 2.3.0 and git 2.54.0.windows.1. Where it says "the prototype", it means a throwaway copy of the published lint with section 7 added, written at the new lint's path in the working copy to see that the acceptance tests can pass, and not kept; a prototype result is the seat's statement, not evidence.

U1. **A reopening of this ticket, and the read-back a reopening of ticket 85.** Items P and Q change the manifest's keys and the lint's refusals: those are the features `spec bundle format` and `spec bundle lint` of this ticket's `johnny-ownership` block, and this ticket is `INTEGRATED`. "A change to a feature whose ticket is `INTEGRATED` reopens that ticket as a new closure revision ... It does not open a new ticket" (`ticket-ownership.md` section 5). Two records say the same of this very shape: order item 0ak (5) ("parts that extend the push hook or the bundle's lint reopen the tickets that own them"), and ticket 87's decisions 1 and 4, which the owner decided on 2026-12-22 (order item 0ai (4), "票87選A"): a new key of the manifest with a refusal of the lint is "built later as a reopening of ticket 83". The list itself (item A) is a feature that no leaf declares (`modules/tickets/ownership-map.json` names none), but only the lint reads it, and a list without the check cannot be accepted on its own; "If two slices must write the same contract or cannot be accepted independently, keep one owner" (`ticket-decomposition.md`, Decomposition method). So the list stays with the lint's owner, and this revision adds `feature = list of cases to test` to the block; what the lint does for a project without the list, and what this repository does (decision U8), belong here too. The read-back's lines changes the feature `spec bundle read-back generator` of ticket 85, which is `INTEGRATED`: a reopening of ticket 85. Its lines read the contract of this revision (the key `cases` and the list), so this revision is the "prior contract ticket" and the reopening of ticket 85 follows it (same section). So the rules give two tickets, both reopenings, and no new ticket number; this leaf is the first, drafted whole. The cut of the second: a new revision of `85-read-back-generator.md`, reopened from `INTEGRATED` at `a1ea35d91a492a15b0a84ddbc949b192bfca9bb1`; its script waits as a whole copy at `release-edits/85/spec_bundle_readback.py`, whose acceptance helper runs it beside a copy of this revision's new lint, because the script runs the lint that sits beside it (`spec-bundle-readback.md` section 1); when the manifest has `cases`, `show` reads the list at the base from `--repo`, refuses a list whose sha256 is not `cases.list_sha256`, and adds, between the closing sentence and the heading of the sources, a block with one line of how many open rows the tests cover and how many are answered "does not apply", and one row per "does not apply" answer with the row's id, its case and the reason, in the fixed words of `zh-Hant` and `en`; the block of sources gains one line per covering case; a manifest without `cases` gives the same bytes as today. Decomposition: one observable closure (a bundle that does not answer the list is refused), one implementation owner, one script, a finite matrix of 71 cases, deterministic verification: `READY_LOW_MODEL`. The lookup, run in the working copy with this leaf in place of revision10's (the index already holds the path), printed the candidates in the block above and, with the block filled, `LOOKUP PASS 3` (完成定義, LOOKUP): tickets 18, 65 and 66, each through its `modify = tests/` entry, and ticket 18 through `modify = doc/` too. Ticket 85 is not a candidate: its paths do not overlap these and its features have other normal forms; it owns item D, which this revision does not build.
U2. **The list's file.** Place: modules/tickets/CASES.md of the target project. The ticket tree is the project's own and versioned with it (`AGENTS.md:53-54`, "SPEC、ticket、Context、進度、審閱、程式與測試屬 target project"; `Workflow.md` section governance-document-ownership: tickets and tests "必須 target-owned、target-versioned"), and the standard places list `modules/tickets/<feature>/README.md` and `modules/tickets/<feature>/<ticket>.md` (`AGENTS.md:131-132`). The file stands at the top of the ticket tree, as `modules/tickets/TEMPLATE.md` and `modules/tickets/PITFALL-REGISTER.md` do here, so it is not a ticket leaf (`ticket-ownership.md` section 1) and the ownership map does not read it. The release adds its line to the standard places (kept edit `agents-sources.old` to `agents-sources.new`, the line after `modules/tickets/<feature>/<ticket>.md`; ticket 87's kept edit of the same list changes another line). Form: a Markdown table, because a person edits it by hand and reads it in the repository's viewer, and the standard library reads its rows as the lint already reads a leaf's 狀態 row (reference section 4, `--ticket`). The header and the states are fixed English words; the case and the reason are plain sentences of rule V13 in the owner's language, so a program can set them into a table cell later (the read-back of ticket 85's reopening). Id: `C<k>` for the k-th row, so the ids are stable and a row removed from among the others is seen. A row is closed by its state `closed` and a reason; it keeps its place. A line that holds a bar but does not start with one, as a row typed without its first bar or with the full-width bars of a Chinese input method, makes the list unreadable, so a row added by hand is never read as text and skipped (rule-only review RR83-11, finding S83R11-01). An unreadable list refuses every bundle whose base holds it, with one line that names its first problem (reference 7.1 and 7.4): a list that cannot be read is no answer, and a check that passes when it gets no answer is no guard (T22 (5)).
U3. **The answers, the schema, and the older bundles.** The answers are the key `cases` of the manifest, so that the manifest's digest, which the confirmation record names, covers them (`spec-bundle.md` section 2, the paragraph after the table). They are an optional key of schema 3, not a schema 4: the runner reads every `schema_version` but 2 and 3 as schema 1 (`spec_bundle_runner.py:417`), and the read-back generator refuses every schema but 3 (`spec_bundle_readback.py:54`, `SCHEMA <n>`), so a schema 4 would change both, which ticket 87's decision 4 avoided the same way. With an optional key neither changes: the runner runs the lint beside it and stops when it does not pass (`spec_bundle_runner.py:473-480`), and the read-back reads named keys only (`spec-bundle-readback.md` section 1). Probed at the base on a copy of this bundle with `base` and `branch` filled and the key `cases` added: the published lint printed `UNKNOWN_KEY manifest: the key "cases" is not defined` and `LINT FAIL (1)`, exit 1; `spec_bundle_readback.py show` printed `LINT exit=1` and `READBACK REFUSED (1)`, exit 1; the runner's `check` printed `LINT exit=1`, exit 1. So until the release every published tool refuses a bundle with the key, and a bundle without it is read as today. After the release, a bundle of schema 1, 2 or 3 without the key, whose base holds no list, gets exactly the lines of the published lint (`test_a_bundle_in_a_project_without_a_list_gets_the_lines_of_the_published_lint`, four forms); one whose base holds a list with an open row is refused for each such row, whatever its schema (`test_a_bundle_of_an_older_schema_is_refused_for_each_open_row`). The runner's `check` and `install` run the lint first, so they refuse the same bundles; the read-back generator, until ticket 85's reopening, makes the read-back of a bundle with the key as if it had none.
U4. **The lint's new codes, where it finds the list, and outside a git work tree.** Six codes: `CASES_UNANSWERED`, `CASES_ROW_UNKNOWN`, `CASES_CASE_UNKNOWN`, `CASES_REASON_MISSING`, `CASES_LIST_MISMATCH` and `CASES_LIST_UNREADABLE`, in the line form of the existing codes, `<CODE> <where>: <detail>`, each detail ending in `; to fix: ` and what to do; every line is in the table of reference section 7.4 and pinned word for word by a test or by its start. The form of the key gives the existing codes (`UNKNOWN_KEY`, `MISSING_KEY`, `WRONG_TYPE`, `BAD_VALUE`). The lint finds the repository by going up from the bundle directory to the first directory that holds an entry .git, and reads the list at the manifest's base with `git rev-parse --verify --quiet`, `git ls-tree -z` and `git cat-file blob` (reference 7.3); measured on this host: `git rev-parse --verify --quiet <sha>^{commit}` exits 1 for a sha the repository does not hold and 0 for `HEAD`. Outside any git work tree a bundle without `cases` gets no new line, and one with it gets `CASES_LIST_UNREADABLE cases`. Chosen so because every acceptance test of tickets 83 and 85 writes its bundle outside any git work tree (`tests/spec_bundle_support.py:347-363`, "a bundle outside it"; `tests/test_spec_bundle_lint.py:34-36`), and they all keep their lines: `test_the_lint_cases_of_ticket_83_pass_against_the_new_lint` runs `tests/test_spec_bundle_lint.py` and `tests/test_spec_bundle_sentences.py` with the helper's `LINT` set to the new lint (with the prototype: exit 0). Every bundle of this repository lies in its git work tree (`spec-bundle.md` section 1), so the tools that run the lint on a bundle at its place (the runner, the read-back generator, the cells L1 and L2) always compare it. A base that the repository does not hold is refused with or without `cases`, because the list at it cannot be read. A git that cannot be started or fails is a tool fault, exit 2, nothing on standard output. git runs without the variables that point it at another repository, the set that the runner's git runs without, so a `GIT_DIR` that a caller set is not followed (`test_a_variable_that_points_git_at_another_repository_is_not_followed`). The list's entry is found by listing the folder modules/tickets at the base, so a list whose name differs from CASES.md only in case is unreadable, not absent (`test_a_list_whose_name_differs_only_in_case_is_unreadable`); a list in another folder is not found (`not_built`).
U5. **The read-back** is not in this revision (decision U1 gives its cut); the confirmation record covers the answers now, because they are keys of the manifest. No sentence of the read-back changes in this revision, so the bytes that ticket 85's tests pin do not change.
U6. **A new row after a miss.** By hand: the project's owner or the control plane adds a row at the end with the next number, `open` and the case in one sentence, and commits it (reference 7.5); no command is built, because a row is one line of a table and the lint reads the list at every base. Adding and closing a row are the two changes the list takes, and the reference assigns them to the project's owner and the control plane as records (`specification-ticketing.md`, section rule-process-tier, **Records**); a row is closed only on the owner's word. A bundle already confirmed or dispatched is not changed: its base is fixed and the list at its base does not hold the row (`test_the_list_is_read_at_the_base_and_not_in_the_work_tree`, `test_a_row_added_and_committed_is_asked_of_the_next_bundle_only`). A draft meets the row when its base is filled at its dispatch (`test_a_row_added_after_the_base_is_met_by_a_bundle_given_a_later_base`). A later revision of such a ticket is a new bundle with a new base and answers every row added since.
U7. **Where the changed files stand until the release.** After ticket 86 the lint and the reference are published (`.claude-plugin/plugin.json` `payload`), and a change under `skills/` before a release makes `--verify-only` exit 1 and turns tests of the payload and of the scripts README red (ticket 87, decision 2, which measured it). The way of tickets 87 to 90 is taken: the files wait in `doc/handoffs/2026/workflow-governance/release-edits/83/`, which no published test reads. They are the whole new lint, spec_bundle_lint.py (the published lint with section 7 added, so that the acceptance tests run it as a command line; they reach it through one constant, `NEW_LINT` of `tests/spec_bundle_cases_support.py`), the whole new reference, spec-bundle.md (installed from the bundle), and two kept edits: `agents-sources` (decision U2) and `scripts-readme-lint`, which adds the key and the exit 2 of a git fault to the lint's section of `skills/johnny-project-takeover/scripts/README.md`. `test_each_kept_edit_finds_its_old_text_once_in_its_published_target` pins that each old text occurs once in its target now. The new reference writes the list's place without code marks and adds no inline-code token that ends in a path suffix of `tests/test_plugin_payload_boundary.py` or a slash (the seat's scan of the two files: no token added or removed). Nothing under a published path changes, so V1 prints `verified` with the pin of ticket 86. The release of the next version then: moves the new lint over `skills/johnny-project-takeover/scripts/spec_bundle_lint.py` and the new reference over `skills/johnny-project-takeover/references/spec-bundle.md`; changes `NEW_LINT` to the published path, after which the comparison with the published lint compares the lint with itself, which the release may keep or drop; applies the two kept edits; deletes the folder. It carries the reopening of ticket 85 in the same version and does not move the new lint without it, so that the owner sees the answers in the read-back from the first version that refuses an unanswered row; an answer written when the base is filled at the dispatch, after the rule-only review, is read by no review, and the read-back is then the only place where the owner sees it (reference section 7.6). The control plane adds this to the carried rows of `REQ-20261120-044` for that release.
U8. **This repository.** Before the release nothing of this revision acts here: the installed plugin is the released one, and the control plane's checkout runs the published lint. This revision seeds no list. The pitfall register's families are causes of defects (for example A1, minting authority from caller data, or B2, a reader that blocks a deleter on Windows), not cases a ticket's tests answer one by one, and the template's defect classes already ask each ticket for the cases of six classes (`modules/tickets/TEMPLATE.md`, 適用的缺陷類別). After the release the control plane writes this repository's list once, at its first row: the first case that the owner or a review finds missed after the release; until then the list does not exist and asks nothing. The four bundles drafted and reviewed at schema 3, `87-1`, `88-1`, `89-1` and `90-1`, are not made invalid by this revision: it commits no list, and with no list at the base each passes the new lint once its `base` and `branch` are filled, as every other committed bundle does (`test_every_committed_bundle_passes_once_filled_in_a_project_without_a_list`, which copies each committed bundle without the key `cases` to a project without the list; a bundle with the key answers this repository's own list and is left out, so the two tests over the committed bundles do not turn red when this repository commits its first bundle with the key). A bundle among them that is dispatched after this repository's list is committed meets its open rows at the dispatch (`test_every_committed_bundle_is_asked_the_open_row_of_a_list_that_the_project_turns_on`): it is still a draft, and the control plane adds its answers before its read-back.
U9. **Which runner, the acceptance tests and the mutations.** The runner does not change, so the seat runs every step with `skills/johnny-project-takeover/scripts/spec_bundle_runner.py` of its working copy: `check` (five lines, the last `EFFORT OK high`), `install`, `red`, the code until the group `tests` passes, the commit, `run` for `base`, `checks` and `final` in manifest order, `verify`, the patches and `mutate`, and `receipt`; no by-hand cell stands beside a step (ticket 85, decision 8). The acceptance tests are three files and a helper, black-box: each writes git repositories, bundles and lists in a temporary folder and runs the new lint, and in one case the published lint, as a command line; nothing of the lint is imported. They import the bundle builder of `tests/spec_bundle_support.py`, which they do not change. They pass `mypy --strict --python-version 3.11` and hold no `Any`, `cast` or `type: ignore` (the seat's run with the prototype: `Success: no issues found in 5 source files`). They collect at the base, and every case fails there, because the new lint and the data files do not exist: the base runner's `red`, run in the working copy on a copy of the bundle with `base` set to `6e9136d058472e16a8e135d4176a4f876871a007` and `branch` filled, printed `64 failed` and `RED VALID`, exit 0. With the prototype and the five data files at their `install_to`, the three files gave `64 passed`. `pass_at_base` is empty: every acceptance test file is new. The mutations M01 to M27 each name the case they must turn red; the seat applied each change to the prototype and ran the case: each failed. The rule-only review RR83-11 added seven cases and the mutations M28 and M29; its run of the base runner's `red` on the fixed bundle, with `base` `4fc3b0199bc6afc7f949c94c2970f247ea4d81c1`, printed `71 failed` and `RED VALID`, and its own prototype gave `71 passed`. The implementing seat writes the patches against its last commit.
U10. **The plain sentences and `not_built`.** One sentence per case, seventy-one, in `zh-Hant` (order item 0w, "1A"), each saying what the owner would see when the case passes and no more than its case proves. `not_built` holds eleven entries, among them two that the rule-only review RR83-11 added (an answer written at the dispatch is read by no review; a list in another folder is not found) and the four the brief requires: no program checks that a covering test truly tests its row's case; a case nobody has put on the list is not found; a project without a list is not checked; a control seat that dispatches without a bundle is not stopped by this ticket. `owner_words` holds five quotations, each found in its row: "把掛勾補進工廠", "不然任何代理都不會遵守規則" and "12345都做" of the row of order item 0ak, and "真的很累" and "四項都A" of the row of order item 0ap.
U11. **The full-suite cells, the boundary, the tier, the profile and the difficulty.** F0 (base clone, host lock) and F1 (working copy, host lock), as `spec-bundle.md` 5.5 and 5.7 require; F1's failure set is a subset of F0's. L1 runs the published lint on this bundle with the leaf (`LINT PASS`), L2 the new lint on the same bundle at its place in the control plane's checkout, a git work tree whose base holds no list (`LINT PASS`). The boundary creates the ten paths of the revision; `modify` names the new lint because the gate's grammar needs one `modify` entry (ticket 85, decision 1); `forbid` holds every published tree, the folders of tickets 87 to 90, every acceptance test and helper of the spec bundle tools by name (a `forbid` entry `tests/test_spec_bundle_*` would also forbid the three new files, since `forbid` wins over `create`), and the root documents. Tier strict (above). `implementation-standard` with the reviewer `ticket-review` (`doc/runbooks/dispatch-model-profile.md`, selection rule 2); no `HardTicketAssessment`. The manifest's `seat` takes its profile from the registry and its model and effort from `doc/handoffs/2026/workflow-governance/usage-expectation.json`; before the seat starts, the control plane looks up the provider's current model tiers (order item 0x). Difficulty medium: one standard-library addition to a lint of 894 lines, a reading of a Markdown table and three git commands, with the rule that a bundle outside any git work tree keeps its lines.
U12. **What must hold at this ticket's dispatch.** Ticket 83's leaf at the base is this revision, so the read-back's line on ownership says that it reopens ticket 83: probed at the base, where the leaf is revision10, `show` refused the bundle with `OWNERSHIP_UNSAID ...: the state is INTEGRATED`. At the base `doc/handoffs/2026/workflow-governance/release-edits/` holds no folder `83`; `refs/heads/publication-0.6.0` names the commit that `.claude-plugin/marketplace.json` pins and V1 at the base prints `verified` with it; each kept old text occurs once in its target (the case above). The control plane fills `base` and `branch`, runs the lint with the leaf, makes the read-back with `spec_bundle_readback.py show`, writes the record after the owner's answer with `record`, and runs RED0.
U13. **Rules that could not be decided, and the choice made.** (a) Whether adding and closing a row are records: chosen yes, assigned by the reference to the owner and the control plane, with a close only on the owner's word (U6). (b) Whether the list's rows must stand in id order: chosen yes, so that a row removed from among the others is seen (U2). (c) Whether a covering case may be an entry of `pass_at_base`: chosen yes, a test that already passes and pins kept behaviour covers a case as well as a new one; the rule-only review judges each. (d) Whether a bundle outside any git work tree without `cases` is compared: chosen no, so that the tests of tickets 83 and 85 keep their lines (U4). (e) The list's place and file name (U2). (f) That the release moves the new lint only together with ticket 85's reopening, so that no version refuses an unanswered row whose answers its read-back does not show (decision U7; rule-only review RR83-11, finding S83R11-03). The rule-only review judges each.

## 實作範圍、依賴與 ticket elements

### 角色指派（必填）

- 流程／Grill／ticket owner：control plane.
- implementation owner：`implementation-standard` seat in the working copy of the Agent Context binding, started with the model and effort of the manifest's `seat`.
- reviewer：`ticket-review` seat in its own working copy.
- **Owner override record**：`N/A`
- `ImplementationHandoff`：this ticket and the bundle `doc/handoffs/2026/workflow-governance/bundle/83-5/` at the digest on the state row, with its confirmation record beside it.
- `ImplementationReturn`：`COMPLETED → ACTION_COMPLETED`／`BLOCKED → HALT`／`CHANGE_DETECTED → REQUIREMENT_CHANGED → Grill`。An acceptance test that cannot pass without contradicting the reference, or the reference contradicting a test, is a `CHANGE_DETECTED` return naming the test and the section; the seat changes neither.

### 前端組合與依賴注入

**N/A reason**：a command-line script; no UI boundary.

- element 路徑：不適用
- 實際原始碼路徑：the paths in the boundary block
- 公開契約／資料模型：the list of cases (reference section 7.1), the key `cases` (sections 2 and 7.2, rules V15 and V16), the lint's codes, lines and their order (sections 4 and 7.4), where the lint finds the list and its faults (section 7.3).

## TDD 設計

The acceptance tests are written; the seat makes them pass and does not change them. The lists of revisions 06 to 10 are in revision10's leaf at `6e9136d0`. Revision11 adds, in bundle `83-5`:

1. 正常行為：`test_a_bundle_that_answers_every_open_row_passes`, `test_a_list_whose_rows_are_all_closed_asks_nothing`, `test_a_list_with_no_row_asks_nothing`, `test_a_project_without_a_list_is_refused_nothing`, `test_the_list_is_read_at_the_base_and_not_in_the_work_tree`, `test_a_bundle_in_a_linked_worktree_finds_the_list_of_its_repository`, `test_a_row_covered_by_a_case_that_passes_at_the_base_passes`, `test_a_row_covered_by_several_cases_passes`, `test_the_answers_may_stand_in_any_order`, `test_a_row_added_and_committed_is_asked_of_the_next_bundle_only`.
2. 規則違反／輸入錯誤：`test_an_open_row_without_an_answer_is_refused_with_its_row_and_what_to_do`, `test_a_bundle_without_the_key_is_refused_for_each_open_row`, `test_a_bundle_of_an_older_schema_is_refused_for_each_open_row` (two forms), `test_a_row_added_after_the_base_is_met_by_a_bundle_given_a_later_base`, `test_answers_to_a_list_that_changed_after_they_were_written_are_refused`, `test_answers_to_a_list_that_the_base_does_not_hold_are_refused`, `test_an_unreadable_list_refuses_every_bundle_with_one_line` (fifteen forms), `test_a_list_that_is_not_a_file_at_the_base_is_unreadable`, `test_a_list_whose_name_differs_only_in_case_is_unreadable`, `test_the_lines_of_the_form_of_the_key_stand_before_the_lines_of_the_files`, `test_an_answer_to_a_row_that_is_not_an_open_row_of_the_list_is_refused` (two forms), `test_a_covering_case_that_is_not_a_case_of_the_bundle_is_refused`, `test_an_answer_without_a_covering_case_or_a_reason_is_refused` (three forms), `test_answers_of_the_wrong_form_give_one_line_and_are_not_compared_with_the_list` (twelve forms), `test_the_key_is_not_an_object`, `test_the_key_is_refused_in_schema_two`, `test_the_lines_stand_in_their_order_and_each_says_what_to_do`, `test_a_reason_is_a_plain_sentence_of_up_to_two_hundred_characters`.
3. 外部失敗／fail-closed：`test_a_bundle_outside_any_git_work_tree_is_not_compared`, `test_a_variable_that_points_git_at_another_repository_is_not_followed`, `test_a_base_that_is_not_a_commit_of_the_repository_is_refused`, `test_a_git_that_cannot_read_the_repository_is_a_fault` (exit 2, nothing on standard output).
4. 回歸保護：`test_the_lint_cases_of_ticket_83_pass_against_the_new_lint`, `test_a_bundle_in_a_project_without_a_list_gets_the_lines_of_the_published_lint` (four forms), `test_every_committed_bundle_passes_once_filled_in_a_project_without_a_list`, `test_every_committed_bundle_is_asked_the_open_row_of_a_list_that_the_project_turns_on`, `test_each_kept_edit_finds_its_old_text_once_in_its_published_target` (two forms), `test_the_new_reference_states_the_list_its_header_and_every_new_line`; the payload, publication, path-length, release and scripts-README tests that cell P1 runs unchanged, and V1.

### 適用的缺陷類別

| # | 類別 | 是否適用 | 本工單的必要案例 |
| --- | --- | --- | --- |
| 1 | 路徑前綴誤匹配 | 是 | the list at its one path and not in the work tree; a link at that path (`[not-a-file]`); a bundle in a linked worktree, whose .git is a file; a bundle outside any work tree; a covering case whose test file is not an acceptance test (`[case-of-another-form]`); a list whose name differs only in case (`cases.md`); a `GIT_DIR` of another repository in the environment; a row without its first bar or with full-width bars (`[no-first-bar]`, `[full-width-bars]`) |
| 2 | null／空字串／陣列 | 是 | a list with no row; an empty `covered_by`; a blank `does_not_apply`; an answer with neither key; a bundle without the key; a closed row's empty reason and an open row's filled one |
| 3 | 權限繞過 | 是 | a bundle that answers another list (`list_sha256`); a list changed after the answers; answers to a closed row or to a row the list does not hold; a covering case that the bundle does not hold; a bundle of an older schema, which cannot hold the key, still asked each open row |
| 4 | Token 格式與比較 | 是 | the row id `C<k>` in its place (`C1` then `C3`; `c1`); the states `open` and `closed` exactly (`opened`); the header's four words exactly; the sha256 of 64 lower-case hex digits; 200 against 201 characters |
| 5 | 錯誤碼是否一致 | 是 | one code per defect; a line of the form stops the comparison, so a defect is not reported twice; the order of the comparison's lines; every `CASES_` line ends with what to do; an unreadable list gives one line; a project without the list gets the published lint's lines byte for byte |
| 6 | 例外是否會拋出 | 是 | a git that cannot read the repository is exit 2 with nothing on standard output, never a traceback that exits 1 and never a pass |

## 完成定義與證據

This section is revision11's. Revision10's, under which `f9f7e022` was built, is in revision10's leaf at `6e9136d058472e16a8e135d4176a4f876871a007`.

Before the dispatch, the control plane commits this leaf and bundle `83-5`, fills the manifest's two `<AT_DISPATCH>` values (decision U12), makes the read-back with `spec_bundle_readback.py show`, writes the confirmation record after the owner's answer with `record`, and runs **RED0**: the base runner's `red` on the frozen bundle, `RED VALID`.

- **Order**: the dispatch file gives the steps of the seat instruction, with the runner of the working copy, in this order: `check`, `install` and `red` before the first edit, returning `BLOCKED` at the first exit that is not 0; the code until every cell of the group `tests` exits as expected; the commit; `run` for `base`, `checks` and `final` in manifest order; `verify --candidate` with the last commit; the patches and `mutate`; C1 after the push; `receipt` with the extra cell C1; P9 and E1.
- **CHECK**: five lines, each `OK` or `CLEAN`, the last `EFFORT OK high`. **INSTALL**: the five lines, then `TEST` for the four `tests` entries and `DATA` for the five data files. **RED**: `RED VALID`, 71 cases, every one failed. RED0 at the dispatch base is the evidence; before it, the rule-only review's run of the base runner's `red` on the fixed bundle gave `71 failed` and `RED VALID` (decision U9). The draft with `<AT_DISPATCH>` prints `BAD_VALUE base` and `BAD_VALUE branch` at the lint, as every draft does until the control plane fills them.
- **LOOKUP**: at the dispatch base the control plane runs `ticket_ownership.py lookup` for this leaf, which must print `CANDIDATE` for exactly tickets 18, 65 and 66 and `LOOKUP PASS 3`, and then `map --repo . --write`, because this revision changes the `johnny-ownership` block, and commits the map with the leaf; a leaf committed after the draft can add a candidate (decision U1).
- **P1**, **T1**, **V1** (`verified` with the pin of ticket 86), **L1** (`LINT PASS`), **L2** (`LINT PASS`): the manifest's cells, exit 0. **F0**, **F1**: F1's failure set is a subset of F0's.
- **D1**: the manifest's cell D1 prints exactly these lines:

```text
A	doc/handoffs/2026/workflow-governance/release-edits/83/agents-sources.new
A	doc/handoffs/2026/workflow-governance/release-edits/83/agents-sources.old
A	doc/handoffs/2026/workflow-governance/release-edits/83/scripts-readme-lint.new
A	doc/handoffs/2026/workflow-governance/release-edits/83/scripts-readme-lint.old
A	doc/handoffs/2026/workflow-governance/release-edits/83/spec-bundle.md
A	doc/handoffs/2026/workflow-governance/release-edits/83/spec_bundle_lint.py
A	tests/spec_bundle_cases_support.py
A	tests/test_spec_bundle_cases_answers.py
A	tests/test_spec_bundle_cases_kept.py
A	tests/test_spec_bundle_cases_list.py
```

- **VERIFY**: `verify --candidate <candidate>`: exit 0.
- **反向突變證據**: the manifest's `mutations` M01 to M29, each patch written by the seat against its last commit, run by `mutate`: each `MUTATION RED`. The STATEMENT lists each with its sentence. **MH**: the reviewer applies at least two patches by hand with `git apply` in a disposable clone of the candidate and runs the named test file whole; the named case fails.
- **CI evidence** (C1): one run on a commit of this branch with both jobs `success`, the ownership gate step printing `OWNERSHIP PASS`, and `ci/check_registered_failures.py` printing no mismatch line on either job.
- **Receipt**: built by `receipt` from the captures in the out directory (CHECK, INSTALL, RED, the manifest's cells, the mutations, VERIFY), with `--extra-cell` for C1, `--tool` for the three scripts of the ticket 48 checker (`doc/reviews/workflow-governance/evidence/48/receipt_check.py:17-19`), and a `--statement` whose first line is `return:` and which lists each mutation with its sentence, the F0 and F1 failure sets side by side, and the residue removed. It passes P9 (`python -I -X utf8 doc/reviews/workflow-governance/evidence/48/receipt_check.py <receipt> <worktree>`) and then E1 (`evidence_gate.py <receipt> --repo <worktree> --candidate <candidate> --tool skills/johnny-project-takeover/scripts/index_pins.py --tool skills/johnny-project-takeover/scripts/receipt_fence_check.py --evidence-root <out> --require-cell P1 --require-cell T1 --require-cell RED --require-cell M01 --require-cell V1 --require-cell L2 --require-cell F1`), E1 last.

## 正式環境移植 SOP

- None. Nothing is published; the publication commit and the marketplace pin do not change (V1). After the integration the control plane adds to the carried rows of `REQ-20261120-044` what the release of the next version does with the folder `release-edits/83/` (decision U7), drafts the reopening of ticket 85 (decision U1), and, after that release, writes this repository's list at its first row (decision U8).

## 完成回寫

- 實際檔案：revision11: (empty until the integration). Revision10: `unreleased/skills/johnny-project-takeover/scripts/spec_bundle_lint.py`、`unreleased/skills/johnny-project-takeover/scripts/spec_bundle_runner.py`、`unreleased/skills/johnny-project-takeover/references/spec-bundle.md`、`tests/spec_bundle_support.py`、`tests/test_spec_bundle_lint.py`、`tests/test_spec_bundle_reading.py`、`tests/test_spec_bundle_seat.py`、`tests/test_spec_bundle_sentences.py`、`tests/test_spec_bundle_written_in.py`、`tests/test_spec_bundle_unit.py`（from the base `41b31720d5cfbe265961aa5cb9532475fe0a6fe7`）. Earlier revisions: revision10's leaf at `6e9136d0`.
- commit：revision11: (empty until the integration). Revision10: `f9f7e0227d68622ea90a66d42204626e9c319459`, integrated at `4c32c3ac6f8a99e07332e696be57b63a8323abdf`. Revision08: `a5d022fa8d3154d64c0609be46963c02c7c05e7a`, integrated at `9a8674e04cd79a06814ccbdca293c68027c3745a`
- WorkProgress：不適用
