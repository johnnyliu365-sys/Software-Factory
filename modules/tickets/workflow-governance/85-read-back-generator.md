# 85｜Before a dispatch the owner reads what will be built: the read-back generator and the writer of the confirmation record

| 欄位 | 內容 |
| --- | --- |
| 對應規格 ID | `SPEC-AI-WORKFLOW-WORKFLOW-GOVERNANCE-20260805-01KZ6T8V2R4Y6B8D0F2H4J6M8P`（`REQ-20261120-044` T21 rule (0), T22 (6)(b); order items 0b, 0c, 0h, 0q, 0r, 0t, 0v, 0w and 0x） |
| 規格撰寫 AI | control plane; the acceptance tests and the data file of bundle `85-1` by the ticket-drafting seat D85-1 (owner decision "2B") |
| 第一步排查起點 | `doc/context/workflow-governance/main.md` |
| PRD 索引 | `PRD-20261120-044` |
| 需求變更 | `CHG-20261120-044` |
| Sealed Context binding | 不適用 |
| Agent Context binding | ticket revision01 / receipt under the `out_dir` that the dispatch names / owner implementation seat, a new agent / worktree: a new worktree under `.worktrees/` that the dispatch names / branch: the manifest's `branch` / baseline: the manifest's `base` |
| 實作語言 | Python 3.11; the script uses the standard library only（CONTEXT.md Implementation language） |
| Closure revision | revision01, the first closure revision of a new ticket; its first code review is its initial review (`CodeReview.md` §5, rule-review-label) |
| Strict checker | `mypy --strict --python-version 3.11` (mypy 2.3.0): cells T1 and T2 of the manifest |
| Profile / resource | the manifest's `seat` (`doc/runbooks/dispatch-model-profile.md`) |
| XSS classification | 不適用：no browser, WebView or DOM input; the script writes a text file and a JSON file and renders nothing |
| 狀態 | `PLANNED` |
| 共同基準 | the manifest's `base` |
| 實作者 | `implementation-standard` seat, a new agent, in the worktree of the Agent Context binding |
| 審閱者 | `ticket-review` seat |
| 責任邊界 | one new script and its reference under `unreleased/`, a test helper, two acceptance test files and an optional unit-test file of the implementer |
| 禁止修改 | every published path, the scripts, references and tests of tickets 83 and 84, `unreleased/README.md`, `library/`, `modules/`, `doc/`, `ci/`, `.github/`, `.githooks/`, the root documents |
| 環境 | `LOCAL` and GitHub Actions on the development repository; nothing is published |

## 邊界宣告（機器可讀，整合前由閘門讀取）

```johnny-boundary
modify = unreleased/skills/johnny-project-takeover/scripts/spec_bundle_readback.py
modify = unreleased/skills/johnny-project-takeover/references/spec-bundle-readback.md
create = unreleased/skills/johnny-project-takeover/scripts/spec_bundle_readback.py
create = unreleased/skills/johnny-project-takeover/references/spec-bundle-readback.md
create = tests/spec_bundle_readback_support.py
create = tests/test_spec_bundle_readback_show.py
create = tests/test_spec_bundle_readback_record.py
create = tests/test_spec_bundle_readback_unit.py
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
forbid = unreleased/skills/johnny-project-takeover/scripts/spec_bundle_lint.py
forbid = unreleased/skills/johnny-project-takeover/scripts/spec_bundle_runner.py
forbid = unreleased/skills/johnny-project-takeover/scripts/ticket_ownership.py
forbid = unreleased/skills/johnny-project-takeover/references/spec-bundle.md
forbid = unreleased/skills/johnny-project-takeover/references/spec-bundle-seat-instruction.md
forbid = unreleased/skills/johnny-project-takeover/references/ticket-ownership.md
forbid = tests/spec_bundle_support.py
forbid = tests/test_spec_bundle_lint.py
forbid = tests/test_spec_bundle_confirmation.py
forbid = tests/test_spec_bundle_red.py
forbid = tests/test_spec_bundle_mutate.py
forbid = tests/test_spec_bundle_receipt.py
forbid = tests/test_spec_bundle_notes.py
forbid = tests/test_spec_bundle_contract.py
forbid = tests/test_spec_bundle_sentences.py
forbid = tests/test_spec_bundle_seat.py
forbid = tests/test_spec_bundle_reading.py
forbid = tests/test_spec_bundle_written_in.py
forbid = tests/test_spec_bundle_runner.py
forbid = tests/test_spec_bundle_boundary_parity.py
forbid = tests/test_spec_bundle_unit.py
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
```

### 歸屬宣告與歸屬查核（機器可讀，推送與整合時由閘門讀取）

```johnny-ownership
feature = spec bundle read-back generator
feature = writer of the confirmation record
```

```johnny-ownership-lookup
candidate = modules/tickets/workflow-governance/18-scrub-before-publication.md | a publication scrub whose boundary covers the whole of tests/; it owns no read-back of a bundle and no writer of a confirmation record
candidate = modules/tickets/workflow-governance/65-retire-engine-and-private-router.md | it retired the router library and may modify any file under tests/ for those deletions; it owns no read-back of a bundle and no writer of a confirmation record
candidate = modules/tickets/workflow-governance/66-retire-bridge.md | it retired the cross-lifetime bridge and may modify any file under tests/ for those deletions; it owns no read-back of a bundle and no writer of a confirmation record
```

The lookup block holds what `ticket_ownership.py lookup` printed for this leaf (decision 1).

## 使用者拍板與可觀察結果

Process tier: strict.

The tier is strict because the ticket adds a script under the skill's scripts, with its own commands, lines and exit codes, that writes the record a gate reads (`skills/johnny-project-takeover/references/specification-ticketing.md`, section rule-process-tier).

**The owner's words**, each verbatim from `doc/requirements/active/2026/workflow-governance/REQ-20261120-044.md`; the bundle's manifest carries the same quotations in `owner_words`:

- row "Owner decision 2026-11-26 (T21 gains the read-back and a size limit)": "補，改 REQ-044 和 issue #16／理解錯誤,後面的浪費會指數級放大";
- row "Owner decisions 2026-12-03 (the first tickets of wave 4, "1B", "2B", "3A", "4A")": "1B" (ticket 85 is "讀回產生器＋沒有確認紀錄就拒絕派工＋變異補丁") and "2B" (the seat that drafts the ticket writes its acceptance tests, and the rule-only review judges them);
- row "Owner decision 2026-12-10 (ticket 85's scope, "A")": "A" (the mutation patches and the red step go to the reopened ticket 83; ticket 85 keeps the read-back generator and the refusal);
- row "Owner decision 2026-12-11 (where the refusal of a dispatch without a confirmation binds, "C")": "C" (the refusal binds at the seat's first step in ticket 83 and at push and in CI in the reopened ticket 84; ticket 85 keeps the generator, which writes the form of record that ticket 83 fixes);
- row "Owner decisions 2026-12-11 (ticket 85's read-back sentences, what counts as a confirmation, the place of the reopened ticket 84, "AAA")": "AAA", read as "1A 2A 3A" (order item 0t): the drafting seat writes a sentence per acceptance test, and "產生器是純腳本，把這些句子、你的原話、不做的清單排成三欄。不多花模型費用，同樣輸入永遠得到同樣輸出"; "你對讀回的任何回覆都可以算", quoted word for word;
- row "Owner decisions 2026-12-14 (the read-back sentences are a key of the manifest; ticket 83 is reopened once more before ticket 85, "1A", "2A")": "1A" (the sentences are a key of the manifest, so that the record's digest covers them);
- row "Owner decisions 2026-12-16 (the read-back of ticket 83 revision10, "1A", "2A", "3A", and a remark on model names)": "1A" (the sentences are in Traditional Chinese) and "3A" (a sentence for exactly the cases that the revision adds or changes);
- row "Owner decision 2026-12-16 (the rules hold the standard of assignment only; the provider's current model tiers are looked up before the work starts, "A")": "A 只寫分工標準,開始之前先查自己模型所屬公司目前的最新模型能力分級再用".

The quotations in brackets of the option texts above are the control plane's words that the owner chose, as the requirement file records them; the owner's own words are the answers.

**The problem.** T21 rule (0): before a dispatch, a short plain-language statement of what will be built and what will not is generated, from the tests and data files and not from the ticket's prose, and the owner confirms it; no dispatch without that confirmation on record. Ticket 83 put the inputs into the manifest (`owner_words`, `sentences`, `not_built`, `sentence_language`, and the `seat` entry), fixed the form of the confirmation record, and made `check` stop without a matching record (spec-bundle.md sections 2, 5.2 and 6). Until now the control plane set the read-back and wrote each record by hand (records `83-2`, `83-3` and `83-4`; order item 0r). By hand, a read-back can drop or reword a sentence, can be made of a draft that changes afterwards, and a record can carry a quotation retyped through a shell.

**What the owner will see after this ticket:**

- Before each dispatch, the control plane gives you a read-back made by a script: your words, one plain sentence for each new acceptance test, and what is not built, in three columns, every entry on its own row, in the order of the bundle, with no entry left out or reworded. The same bundle always gives the same text.
- One line of the read-back says whether the revision reopens an `INTEGRATED` ticket (with the integration commit and the reason) or is a new ticket, read from the ticket's 狀態 row at the bundle's base. When the row says neither, no read-back is made.
- The read-back also states the manifest's digest that your confirmation will name, the base, the seat with its model and effort, whether a program checks the seat's effort, and the language of the sentences.
- After you answer, the control plane writes the confirmation record with the same script: your answer quoted byte for byte from a file, the digest of the manifest it read back, and the row of the requirement file that records your answer. It refuses when the read-back it was given is not the read-back of that manifest, when the row is not in the file, or when a record is already there. It does not judge your answer: any answer counts (order item 0t, answer 2).
- The published 0.5.0 commit does not change: `--verify-only` still prints `verified e08e82d3373547a5448040638fb22b1810dc9cf3`.

The bundle is `doc/handoffs/2026/workflow-governance/bundle/85-1/`. Its files are the contract; this leaf does not restate them. The commands, the lines, the layout of the read-back and the record are in the reference `data/spec-bundle-readback.md` of the bundle, installed whole to `unreleased/skills/johnny-project-takeover/references/spec-bundle-readback.md`.

### Items

- **A. The read-back** (order item 0t, answer 1; T21 rule (0)): the command `show` (reference sections 1, 3 and 4).
- **B. The line on ownership** (T22 (6)(b); order item 0c): read from the leaf's 狀態 row at the manifest's base (reference section 2).
- **C. The confirmation record** (order items 0r and 0t, answer 2): the command `record`, in the form of spec-bundle.md section 6 (reference sections 5 and 6).

### Not in this ticket

- Any change to the bundle format, to spec-bundle.md, to the lint or to the runner: ticket 83 (spec-bundle.md section 7; order items 0q and 0v).
- The refusal of a dispatch without a confirmation on record: layer (1), at the seat's first step, is `check` of ticket 83 (order item 0r); layer (2), at push and in CI, is the reopened ticket 84 (order items 0n, 0r and 0t, answer 3).
- Layer (2) of order item 0o and the rest of the seat-cost rules ticket (order items 0j, 0o, 0p, 0w and 0x), a check of the model a seat runs on among them.
- The lint of T21 rule (3) and the drift counter of T21 rule (4): later tickets (order item 0b).
- **The change-record field of T22 (6)(a): open with the owner.** Order item 0c says that it is built with T21 rule (0); order item 0h cut rule (0) into ticket 85 without naming the field, and no later order item names the ticket that carries it. It would be a row of a requirement's change record (the `CHG` record of `skills/johnny-project-takeover/references/discovery-change.md`, change control, step 3, which the "Change record" table of a requirement leaf holds) that gives the result of the ownership lookup run on the request: the owning ticket and "reopen", or "no owner, new ticket", with the settled decisions of that feature. It cannot stand in this ticket without things outside it: the field changes a published reference; `ticket_ownership.py lookup` judges a leaf and has no form for a request, so a lookup on a request changes ticket 84's script; and the settled decisions are the list of T22 (1) and (4), which order item 0c gives to T16 (3). The owner's words do not place it here, so it is not drafted (decision 16).
- How a long read-back is given to the owner: open with the owner. The script writes every entry, in the order of the manifest (decision 4); it groups nothing, and the format has no key that would group sentences.
- Moving the script and the reference out of `unreleased/` and any change to the published 0.5.0 package: the release ticket of the next version (decision 2).

### Decisions, with their evidence

The drafting seat D85-1 ran each probe below in a disposable clone of `cp/wave3` at `b77b99abb6ccb2b832bc0af9e7cb0057424c7bfb`, with Python 3.11.9, pytest 9.1.1, mypy 2.3.0 and git 2.54.0.windows.1. Where it says "the prototype", it means a throwaway script of the seat's, written to see that the acceptance tests can pass and not kept; a prototype result is the seat's statement, not evidence.

1. **The header rows of a new ticket.** The id is 85, the next number after the leaf `84-change-goes-to-the-owning-ticket.md`; the name is the number and a slug of the feature, as `83-spec-bundle-format-lint-runner.md` names its parts. The 狀態 row is `PLANNED` with no `dispatch=sha256:` token, which the dispatch writes (`modules/tickets/TEMPLATE.md`, the 狀態 row) and no reopening note: the owner's words give this work to ticket 85 as its own (order items 0h, 0q, 0r and 0v: "Ticket 85 keeps the read-back generator"; 0r: "ticket 85's generator writes that form"), and the lookup names no ticket that owns it. The Closure revision row names revision01: the template's row has no `不適用` form, unlike its PRD and CHG rows, and a later reopening needs a revision to follow (`unreleased/skills/johnny-project-takeover/references/ticket-ownership.md` section 5, item 1); tickets 83 and 84 wrote `不適用` in their first revision. The leaf carries both ownership blocks (`modules/tickets/TEMPLATE.md`, section 歸屬宣告與歸屬查核). `modify` names the two files this ticket creates, because the gate's grammar requires one `modify` entry (`spec_bundle_runner.py`, `parse_block`; ticket 59's block without one reads `UNPARSABLE`) and this ticket changes no existing file; a later revision of this ticket modifies those two. The lookup, run in a scratch clone of `cp/wave3` with this leaf added to the index, printed three candidates, tickets 18, 65 and 66, each through its `modify = tests/` entry, the same three as for ticket 83; with the block filled it printed `LOOKUP PASS 3`. Ticket 83 is not a candidate: its paths do not overlap these, and its feature "confirmation record of a read-back" (the form of the record and `check`'s reading of it) has another normal form than this ticket's "writer of the confirmation record"; order item 0r gives the writing of that form to this ticket ("ticket 85's generator writes that form"), so the block, which the gate holds to the computed candidates, does not list it. After the leaf is committed, the control plane runs `ticket_ownership.py map --repo . --write` and commits the map with the leaf (reference section 4 of ticket-ownership.md): the map gains this leaf with its paths and the two features.
2. **Where the script lives.** `unreleased/skills/johnny-project-takeover/scripts/spec_bundle_readback.py`, beside the lint, which it runs from its own folder as the runner does; its reference `unreleased/skills/johnny-project-takeover/references/spec-bundle-readback.md`. The published 0.5.0 commit stays `e08e82d3373547a5448040638fb22b1810dc9cf3`, so a new published file waits under `unreleased/` (`unreleased/README.md`), as tickets 83 and 84 did. The release row of the next version must then also name: the move of `spec_bundle_readback.py` and `spec-bundle-readback.md` from `unreleased/skills/` to the same path without `unreleased/`, in the same release as ticket 83's row because the script runs `spec_bundle_lint.py` from its own folder; a section for the script in `skills/johnny-project-takeover/scripts/README.md`, with its count of scripts; and the constant `SCRIPTS` of `tests/spec_bundle_readback_support.py`. The control plane changes that row.
3. **How the script reads the manifest and the record.** Its own reader. The runner's `Manifest` does not hold `owner_words`, the texts of `sentences`, `not_built`, `sentence_language` or the seat's profile and model (`spec_bundle_runner.py`, class `Manifest` and `read_manifest`), and reference 5.8 of spec-bundle.md fixes six names of the runner for `ticket_ownership.py` only; importing another name would make it a contract of ticket 83. The script runs the lint beside it as a command first, without `--ticket` (the state row holds no digest before the dispatch), and reads nothing of a bundle the lint refuses: `LINT exit=<n>` and no read-back. A bundle of schema 1 or 2 has no sentences: `SCHEMA <n>` and no read-back. A manifest that holds `<AT_DISPATCH>` is refused by the lint (`BAD_VALUE base`; seen with the base's lint on a probe bundle), so a read-back is made only after the base and the branch are filled, and its digest is the one the record names and `check` compares. That changes the control plane's order: it fills base and branch before the read-back, not after the answer as for bundle `83-4` (ticket-review record of ticket 83, "Dispatch of revision10"). Beside the five keys that spec-bundle.md sections 2 and 6 name (`owner_words`, `sentences`, `not_built`, `sentence_language`, `seat`) it reads `schema_version`, `ticket` (to name the ticket and find its leaf) and `base` (to read the 狀態 row at a commit that the manifest fixes, decision 5); the three columns come from the first three keys alone, and no other file of the bundle is read. That is wider than the words of section 2, "reads these keys and nothing else of the bundle", because item B needs the leaf and the format puts its path in `ticket`; a point for the rule-only review. It reads the manifest's bytes once; the lint reads them in its own process, as for the runner (code review of closure revision10, note "The lint and the command read the manifest separately").
4. **The read-back, exactly** (reference section 3). Four columns: the row id and the three lists. Each entry has a row of its own and only one of the three cells holds text: all `W` rows, then all `S` rows, then all `N` rows, each list in manifest order, so three lists of different lengths stand in three columns and no sentence stands beside a quotation it might be read as answering. Every entry is shown (open point 2). The header states the ticket and its revision (`ticket`), the line on ownership (decision 5), the manifest's sha256, the base, the seat entry, the effort check (from `seat.effort_variable`; `null` gives "none: no program checks the effort the seat runs on", as spec-bundle.md 5.2 asks the read-back to state) and the language tag. A block at the end gives each `W` row's date, source and row and each `S` row's case, for the review. A quotation, which rule V13 does not bind, is written with each line break as `<br>` and each of V13's eleven characters escaped with a backslash; sentences, which V13 binds, are therefore unchanged. A quotation with an invisible character is refused (`UNSHOWABLE`), because the owner would confirm what the owner cannot see; the 83-4 quotations hold none (probe: the prototype made the read-back of `83-4`). The fixed words of the read-back (the title, the labels, the line on ownership, the column headers) are English, the language of the repository and of the leaf's reopening reason, which the line quotes; the sentences are in the language of `sentence_language`. That is the seat's choice, not the owner's words (order item 0w, answer 1, is about the sentences): a question for the owner. The file is UTF-8 without a byte-order mark, LF only, written to `--out`, and holds nothing of the host; standard output is ASCII written as bytes. Pinned by `test_the_read_back_sets_each_entry_in_its_own_row_of_three_columns` (every byte) and `test_the_same_manifest_gives_the_same_bytes_on_a_console_that_is_not_utf8`; the CI jobs run both on Linux and on Windows.
5. **The line on ownership (item B)** (reference section 2). The script reads the 狀態 row only, at the manifest's base with git, never in the work tree, so the line is fixed by the manifest. The lookup block is not read: its correctness is the ownership gate's at push and at integration, its grammar has one home in `ticket_ownership.py`, which fixes no name for import, and repeating its candidates would restate what the gate checks. A new ticket (`PLANNED`, no note) prints "a new ticket"; a reopened ticket (`PLANNED` or `CONVERGENCE_REPLANNED` with the note of ticket-ownership.md section 5) prints "reopens ticket N, INTEGRATED at <commit>; reason: <reason>"; `CONVERGENCE_REPLANNED` without a note prints "replans ticket N, which is not INTEGRATED". The third form is the seat's choice: ticket 83's bundle `83-3` was made under `CONVERGENCE_REPLANNED` with the note (leaf history at `91bce0a8`), and ticket 57 was rebuilt under `CONVERGENCE_REPLANNED` without one (leaf history at `2f6f01d1`). A leaf absent at the base, not a file, not UTF-8 or without a 狀態 row gives `OWNERSHIP_UNREADABLE`; any other state, a note of another form, or a cell with no state gives `OWNERSHIP_UNSAID`; neither is read as a new ticket (order item 0n (1); T22 (5)). An `INTEGRATED` row that keeps the note of its last reopening, as ticket 83's does now, is refused: a read-back for it means the ticket was not reopened again.
6. **The record (item C)** (reference sections 5 and 6). Inputs: `--bundle`, `--repo`, `--read-back`, `--answer`, `--date`, `--source`, `--row`. The answer reaches the record from a file read as bytes, never through a shell or a command line; a file with a byte-order mark, a carriage return, a line break at the end, bytes that are not UTF-8, or only white space is refused rather than changed. The row is given on the command line and must equal a first cell of a table row of the source in the work tree, so a row that a shell changed is refused. Before it writes, the script runs the lint, makes the read-back again and requires the `--read-back` file to be the same bytes (so a read-back of a draft that changed afterwards is refused), checks the date, rule V1 of the source and that the source holds the row, and refuses when anything is at the record's place; it never writes over a record, and creates the file only when nothing is there. The record is written as the three hand-written records are: `json.dumps(record, ensure_ascii=False, indent=2) + "\n"` (probe: all three equal that form of their own JSON), and `test_the_record_of_bundle_83_4_is_written_again_byte_for_byte` writes `83-4.confirmation.json` again from its inputs. What a program cannot check is stated in reference section 6: that the owner was given that read-back, that the answer was given to it, that the quotation is the owner's, and a record forged or changed afterwards (spec-bundle.md section 6). The script judges no answer (`test_any_answer_is_recorded_without_being_judged`; order item 0t, answer 2).
7. **Who runs it and when.** The control plane runs `show` after it fills the manifest's base and branch and before it gives the owner the read-back, and `record` after the owner's answer and before the dispatch, with the read-back file it gave the owner, which it keeps until then; it commits the record and the row that quotes the answer. The read-back file itself need not be committed: the same manifest and base make it again, byte for byte. No rule text or runbook names the by-hand read-back today (searched in `AGENTS.md`, `Workflow.md`, `CodeReview.md`, `skills/`, `doc/runbooks/`, `modules/tickets/TEMPLATE.md`, the ticket index, `template/` and `unreleased/` for "read-back", "讀回" and "confirmation record"). The only texts are spec-bundle.md section 6 ("written ... by whoever wrote the read-back") and section 7 (the generator is not in the format), both ticket 83's, and both stay true; the practice "by hand until ticket 85 is integrated" is order item 0r of the requirement, which the control plane does not change by itself. Nothing outside this ticket's boundary must change.
8. **Which runner runs this ticket's cells.** The runner at the base reads schema 3 and this ticket does not change it, so the seat runs every step with the runner of its worktree, which is the base's: `check` (the five lines of spec-bundle.md 5.2, the last `EFFORT OK high`), `install`, `red`, then the code until the group `tests` passes, the commit, `run` for `base`, `checks` and `final` in manifest order, `verify`, the patches and `mutate`, and `receipt`, as the seat instruction gives them. No by-hand cell stands beside a step: ticket 83's decisions S2 and S3 (revision10) and revision06's decision 8 put one there because the runner under change could not prove itself; here the runner is not under change. Beside the steps stay C1 (CI, by hand, an extra cell of the receipt), P9 and E1 after the receipt, and MH in the review. Before the dispatch the control plane runs the base runner's `red` on the frozen bundle (RED0), in place of a red rule applied by hand. `seat.effort_variable` is the variable that bundle `83-4` names, so `check` stops a seat started with another effort; bundle `85-1` is the first bundle whose seat's first step is the runner's own `check` with that line.
9. **The base and the branch.** `<AT_DISPATCH>` in the draft; the control plane fills them with the commit of `cp/wave3` that holds this leaf and the bundle, and the seat's new branch. `pass_at_base` is empty: this is a new ticket, and every case fails at the base (spec-bundle.md 5.4, "For a new ticket `pass_at_base` is empty"). The drafting seat's red is in 完成定義 (RED): `55 failed`, `RED VALID`.
10. **The acceptance tests.** Two acceptance files and a helper, black-box: the script, the lint and the runner are run as command lines and nothing of them is imported. They pass `mypy --strict --python-version 3.11` and hold no `Any`, `cast` or `type: ignore`. They collect at the base (55 cases) and every case fails there because the script does not exist: the helper asserts that it exists before each run, so a case that expects exit 2 or 3 cannot pass on Python's own exit for a missing file. No case runs the script in a fixture, so a missing script is a failure and not an error. Two cases read real files of the repository at run time: the frozen bundle `83-4` with its record, the requirement row that records the answer, and the base `41b31720d5cfbe265961aa5cb9532475fe0a6fe7` (CI checks out the whole history, `.github/workflows/ci.yml`, `fetch-depth: 0`). With the prototype the two files gave `55 passed`. The implementer may add unit tests in `tests/test_spec_bundle_readback_unit.py` only.
11. **The mutations.** M01 to M21 of the manifest, one for each property that a regression would let through: the escaping of a quotation, the order and the one-entry rows, the reading at the base, the refusals of the line on ownership, the lint first, the schema, the invisible character, the effort line, a fault kept a fault, and in `record` the record kept, the read-back compared, the answer file kept as it is, the row as a first cell, the form of the JSON, the line breaks of the quotation, no judgement of the answer and the manifest's digest. Each names the case it must turn red; the implementing seat writes the patches after its commit (order item 0s, answer 2).
12. **The plain sentences.** The manifest's `sentences` hold one sentence for each of the 55 cases, in `zh-Hant` (order item 0w, "1A"), each saying what the owner would see when the case passes and no more than the case proves; all cases are new, so every case has one (order item 0w, "3A"). `not_built` holds nine entries. `owner_words` holds the ten quotations above, each found verbatim in its row (probe of the seat).
13. **The script on its own bundle.** The read-back of bundle `85-1` is the ten quotations, the 55 sentences and the nine entries, the line "a new ticket", the digest of the frozen manifest, the base, the seat and its effort check, and `zh-Hant`. Cells R1 and R2 of the manifest show that the built script makes it from the frozen manifest: R1 runs `show` on the bundle read from the control plane's checkout, with the worktree as `--repo`, and R2 prints the file into its capture. The read-back that the owner confirms for bundle `85-1` is made by the control plane before the script exists, so the review compares R2's capture with it entry by entry (RB in 完成定義).
14. **The full suite cells, the boundary and publication.** F0 (base clone, host lock) and F1 (worktree, host lock) as spec-bundle.md 5.5 and 5.7 require; F1's failure set is a subset of F0's. The boundary creates six paths and forbids the files of tickets 83 and 84 by name, because a wildcard such as `tests/test_spec_bundle_*` would forbid this ticket's own tests (a `forbid` entry wins). Cell V1 prints `verified e08e82d3373547a5448040638fb22b1810dc9cf3`: every new path is under `unreleased/` or `tests/`, outside the payload. The reference writes file names without code marks where a later move into `skills/` would make them a path token that resolves nowhere (`tests/test_plugin_payload_boundary.py`, `scan_file_references`).
15. **Decomposition, tier, profile, difficulty.** One ticket (`skills/johnny-project-takeover/references/ticket-decomposition.md`, Closed decision): one observable closure (the owner reads a generated read-back and the answer is recorded against the same manifest), one implementation owner, one boundary (one script), a finite matrix (55 cases) and deterministic verification. `record` depends on `show`, which it runs again, so they are not two independently verifiable closures. Strict (above). `implementation-standard` with the reviewer `ticket-review` (`doc/runbooks/dispatch-model-profile.md`, selection rule 2); no `HardTicketAssessment`. The manifest's `seat` takes its profile from the registry and its model and effort from `doc/handoffs/2026/workflow-governance/usage-expectation.json` for that profile; before the seat starts, the control plane looks up the provider's current model tiers (order item 0x). Difficulty medium: one standard-library script, a Markdown row and a JSON file read exactly, git at one commit, and a byte-exact output.
16. **The change-record field (open point 1).** Not drafted; see "Not in this ticket". This ticket draws only the read-back line of T22 (6)(b) from the leaf; the field of (6)(a) is a question for the owner.

## 實作範圍、依賴與 ticket elements

### 角色指派（必填）

- 流程／Grill／ticket owner：control plane.
- implementation owner：`implementation-standard` seat in the worktree of the Agent Context binding, started with the model and effort of the manifest's `seat`.
- reviewer：`ticket-review` seat in its own worktree.
- **Owner override record**：`N/A`
- `ImplementationHandoff`：this ticket and the bundle `doc/handoffs/2026/workflow-governance/bundle/85-1/` at the digest on the state row, with its confirmation record beside it.
- `ImplementationReturn`：`COMPLETED → ACTION_COMPLETED`／`BLOCKED → HALT`／`CHANGE_DETECTED → REQUIREMENT_CHANGED → Grill`。An acceptance test that cannot pass without contradicting the reference, or the reference contradicting a test, is a `CHANGE_DETECTED` return naming the test and the section; the seat changes neither.

### 前端組合與依賴注入

**N/A reason**：a command-line script; no UI boundary.

- element 路徑：不適用
- 實際原始碼路徑：the paths in the boundary block
- 公開契約／資料模型：the commands, lines and exit codes (reference sections 1 to 7), the layout of the read-back (section 3) and the record in the form of spec-bundle.md section 6.

## TDD 設計

The acceptance tests are written; the seat makes them pass and does not change them.

1. 正常行為：`test_the_read_back_sets_each_entry_in_its_own_row_of_three_columns`, `test_a_sentence_is_set_as_it_is_written`, `test_a_reopened_ticket_is_named_with_its_integration_commit_and_reason`, `test_a_ticket_replanned_after_its_reopening_still_says_that_it_reopens`, `test_a_replanned_ticket_that_was_never_integrated_says_so`, `test_the_effort_check_names_the_variable_of_the_seat_entry`, `test_the_read_back_of_bundle_83_4_lists_every_entry_of_its_manifest_in_order`, `test_the_record_of_bundle_83_4_is_written_again_byte_for_byte`, `test_the_runner_reads_the_written_record_as_the_confirmation_of_the_bundle`, `test_any_answer_is_recorded_without_being_judged`.
2. 規則違反／輸入錯誤：the line on ownership (`test_a_state_row_that_says_neither_new_nor_reopened_refuses_the_read_back`, five forms); the quotation (`test_a_quotation_with_a_character_that_cannot_be_seen_is_refused`, three forms); the bundle (`test_a_bundle_that_the_lint_refuses_gives_no_read_back`, `test_a_bundle_of_schema_two_gives_no_read_back`); the record (`test_an_existing_record_is_not_replaced`, `test_a_read_back_made_from_another_manifest_is_refused`, `test_a_read_back_that_was_not_made_is_refused`, `test_an_answer_file_that_would_change_the_quotation_is_refused` five forms, `test_a_date_that_is_not_a_day_of_the_form_yyyy_mm_dd_is_refused` two forms, `test_a_source_that_is_not_a_repository_path_is_refused` four forms, `test_a_source_that_names_no_file_is_refused`, `test_a_row_that_is_not_the_first_cell_of_a_row_of_the_source_is_refused` three forms, `test_every_defect_is_listed_and_nothing_is_written`, `test_a_bundle_whose_read_back_is_refused_gets_no_record`); the usage errors (`test_a_usage_error_exits_3_and_prints_nothing`, six forms; `test_a_record_command_without_its_answer_is_a_usage_error`).
3. 外部失敗／fail-closed：`test_a_leaf_that_cannot_be_read_at_the_base_refuses_the_read_back` (absent, not UTF-8, no state row); `test_a_base_that_is_not_in_the_repository_is_a_tool_fault` (exit 2, nothing on standard output, no file).
4. 回歸保護：`test_the_state_row_is_read_at_the_base_and_not_in_the_work_tree`, `test_the_same_manifest_gives_the_same_bytes_on_a_console_that_is_not_utf8`, `test_a_quotation_is_shown_as_written_with_its_line_breaks_and_markup_characters`, `test_an_answer_with_line_breaks_and_shell_characters_is_recorded_byte_for_byte`; the files of tickets 83 and 84 that cell P1 runs unchanged (`tests/test_spec_bundle_confirmation.py`, `tests/test_spec_bundle_lint.py`) and the payload boundary, publication and path-length tests; V1.

### 適用的缺陷類別

| # | 類別 | 是否適用 | 本工單的必要案例 |
| --- | --- | --- | --- |
| 1 | 路徑前綴誤匹配 | 是 | a row that is a later cell or only the start of a first cell (`[a-later-cell]`, `[part-of-a-first-cell]`); a source with a leading slash, a `..` segment, a leading `-` or a backslash; a source that names no file; the leaf read at the base and not in the work tree |
| 2 | null／空字串／陣列 | 是 | an `effort_variable` of `null` (the golden case) against a named one; a blank reason in the note; an answer file that is blank; a read-back file that does not exist; `sentences` and `not_built` of schema 2 absent (`SCHEMA 2`) |
| 3 | 權限繞過 | 是 | a read-back of a manifest changed after it was made; a record that is there already; a row that a shell changed (no first cell equals it); an `INTEGRATED` row with an old note read as reopened; a bundle the lint refuses |
| 4 | Token 格式與比較 | 是 | the integration commit of the note, 40 hex against 12; the state as one of eight words in backticks; a date of the calendar in `YYYY-MM-DD`; the read-back and the record compared byte for byte |
| 5 | 錯誤碼是否一致 | 是 | each refusal one code and exit 1, with the count on the last line; a base that names no commit exit 2 and nothing on standard output; usage exit 3 and nothing on standard output |
| 6 | 例外是否會拋出 | 是 | a git failure, a lint exit other than 0, 1 or 3 and a file that cannot be written are exit 2 with the reason on standard error, never a traceback that exits 1 (reference section 7); the base that names no commit is the case that pins it |

## 完成定義與證據

Before the dispatch, the control plane fills the manifest's two `<AT_DISPATCH>` values (decision 9), gives the owner the read-back by hand (the script does not exist yet; order item 0r), writes the confirmation record after the owner's answer, and runs **RED0**: the base runner's `red` on the frozen bundle, `RED VALID`.

- **Order**: the dispatch file gives the steps of the seat instruction, with the runner of the worktree, in this order: `check`, `install` and `red` before the first edit, returning `BLOCKED` at the first exit that is not 0; the code until every cell of the group `tests` exits as expected; the commit; `run` for `base`, `checks` and `final` in manifest order; `verify --candidate` with the last commit; the patches and `mutate`; C1 after the push; `receipt` with the extra cell C1; P9 and E1.
- **CHECK**: five lines, each `OK` or `CLEAN`, the last `EFFORT OK high`. **INSTALL**: the five lines, then `TEST` for the three `tests` entries and `DATA` for the reference. **RED**: `RED VALID`, 55 cases, every one failed. The drafting seat's red at `cp/wave3` (`b77b99ab`): in a scratch clone it committed this leaf, the draft bundle and the rebuilt map (`map --write` printed `MAP WRITTEN 279`; `gate --base b77b99ab` printed `OWNERSHIP PASS`), filled `base` and `branch` of a copy of the manifest with that commit and a local branch, and ran the base runner's `red`, which installs the three test files in a clone at the base and runs the two commands of spec-bundle.md 5.4: the lint passes, `55 tests collected`, `55 failed`, `RED VALID`, and each of the 55 fails with `AssertionError: the script does not exist`. Neither the scratch directory nor any directory above it holds a pytest settings file, a `setup.py` or a `conftest.py` (looked for up to the drive's root; the carried row S83R10-01).
- **P1**, **T1**, **V1** (`verified e08e82d3373547a5448040638fb22b1810dc9cf3`), **L1** (`LINT PASS`), **R1**, **R2**: the manifest's cells, exit 0. **U1**, **T2**: exit 0 when `tests/test_spec_bundle_readback_unit.py` exists; the STATEMENT says when it does not. **F0**, **F1**: F1's failure set is a subset of F0's.
- **D1**: the manifest's cell D1 prints exactly these lines, plus `A	tests/test_spec_bundle_readback_unit.py` when that file exists:

```text
A	tests/spec_bundle_readback_support.py
A	tests/test_spec_bundle_readback_record.py
A	tests/test_spec_bundle_readback_show.py
A	unreleased/skills/johnny-project-takeover/references/spec-bundle-readback.md
A	unreleased/skills/johnny-project-takeover/scripts/spec_bundle_readback.py
```

- **VERIFY**: `verify --candidate <candidate>`: exit 0.
- **反向突變證據**: the manifest's `mutations` M01 to M21, each patch written by the seat against its last commit, run by `mutate`: each `MUTATION RED`. The STATEMENT lists each with its sentence. **MH**: the reviewer applies at least two patches by hand with `git apply` in a disposable clone of the candidate and runs the named test file whole; the named case fails.
- **RB** (the review): R2's capture holds the ten quotations, the 55 sentences and the nine entries of the frozen manifest, each once and in its order, the line "a new ticket", and the manifest's digest on the state row; the review compares it entry by entry with the read-back the owner confirmed, and makes the record of bundle `85-1` again with the candidate's `record` on a copy of the bundle, which equals `85-1.confirmation.json` byte for byte.
- **CI evidence** (C1): one run on a commit of this branch with both jobs `success`, the ownership gate step printing `OWNERSHIP PASS`, and `ci/check_registered_failures.py` printing no mismatch line on either job.
- **Receipt**: built by `receipt` from the captures in the out directory (CHECK, INSTALL, RED, the manifest's cells, the mutations, VERIFY), with `--extra-cell` for C1, `--tool` for the three scripts of the ticket 48 checker (`doc/reviews/workflow-governance/evidence/48/receipt_check.py:17-19`), and a `--statement` whose first line is `return:` and which lists each mutation with its sentence, the F0 and F1 failure sets side by side, and the residue removed. It passes P9 (`python -I -X utf8 doc/reviews/workflow-governance/evidence/48/receipt_check.py <receipt> <worktree>`) and then E1 (`evidence_gate.py <receipt> --repo <worktree> --candidate <candidate> --tool skills/johnny-project-takeover/scripts/index_pins.py --tool skills/johnny-project-takeover/scripts/receipt_fence_check.py --evidence-root <out> --require-cell P1 --require-cell T1 --require-cell RED --require-cell M01 --require-cell R1 --require-cell F1`), E1 last.

## 正式環境移植 SOP

- None. Nothing is published; the publication commit and the marketplace pin do not change (V1).

## 完成回寫

- 實際檔案：`<paths>`
- commit：`<SHA>`
- WorkProgress：不適用
