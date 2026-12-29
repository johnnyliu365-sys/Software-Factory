# 93｜What works is pinned before anything broken is fixed: a baseline of the project's own rows that the owner's command builds and a program checks, a mark of the last good version that only the owner sets, and the gate a hook, CI and an integration run

| 欄位 | 內容 |
| --- | --- |
| 對應規格 ID | `SPEC-AI-WORKFLOW-WORKFLOW-GOVERNANCE-20260805-01KZ6T8V2R4Y6B8D0F2H4J6M8P`（`REQ-20261120-044` themes T12, T22 (5) and T24; order items 0ak and 0aq, answers 2 and 3） |
| 規格撰寫 AI | the ticket-drafting seat D93-1, from the control plane's brief; the acceptance tests and the data file of bundle `93-1` by the same seat |
| 第一步排查起點 | `doc/context/workflow-governance/main.md` |
| PRD 索引 | `PRD-20261120-044` |
| 需求變更 | `CHG-20261120-044` |
| Sealed Context binding | 不適用 |
| Agent Context binding | ticket revision01 / receipt under the `out_dir` that the dispatch names / owner implementation seat, a new agent / worktree: the working copy that the dispatch names / branch: the manifest's `branch` / baseline: the manifest's `base` |
| 實作語言 | Python 3.11 with the standard library only（CONTEXT.md Implementation language） |
| Closure revision | revision01, the closure revision of a new ticket; its first code review is its initial review (`CodeReview.md` §5, rule-review-label) |
| Strict checker | `mypy --strict --python-version 3.11` (mypy 2.3.0): cell T1 of the manifest |
| Profile / resource | the manifest's `seat` (`doc/runbooks/dispatch-model-profile.md`) |
| XSS classification | 不適用：no browser, WebView or DOM input; the script reads git objects and files, runs the project's listed commands and prints lines |
| 狀態 | `PLANNED` |
| 共同基準 | the manifest's `base` |
| 實作者 | `implementation-standard` seat, a new agent, in the working copy of the Agent Context binding |
| 審閱者 | `ticket-review` seat |
| 責任邊界 | one script and its reference in the folder `doc/handoffs/2026/workflow-governance/release-edits/93/`; a test helper and two acceptance test files |
| 禁止修改 | every published path, `unreleased/`, the files of tickets 83 to 92, `library/`, `modules/`, `ci/`, `.github/`, `.githooks/`, the root documents |
| 環境 | `LOCAL` and the CI of the development repository; nothing is published |

## 邊界宣告（機器可讀，整合前由閘門讀取）

```johnny-boundary
modify = doc/handoffs/2026/workflow-governance/release-edits/93/baseline.py
create = doc/handoffs/2026/workflow-governance/release-edits/93/baseline.py
create = doc/handoffs/2026/workflow-governance/release-edits/93/baseline.md
create = tests/baseline_support.py
create = tests/test_baseline_build_and_check.py
create = tests/test_baseline_mark_and_gate.py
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
forbid = doc/handoffs/2026/workflow-governance/release-edits/92/
forbid = tests/spec_bundle_support.py
forbid = tests/spec_bundle_readback_support.py
forbid = tests/ticket_ownership_support.py
forbid = tests/defect_record_support.py
forbid = tests/project_hooks_support.py
forbid = tests/test_defect_record_*
forbid = tests/test_index_pins_content_kind.py
forbid = tests/test_project_hooks_*
forbid = tests/test_gate_index_pins.py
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
feature = baseline of a target project
feature = mark of the last good version
```

```johnny-ownership-lookup
candidate = modules/tickets/workflow-governance/18-scrub-before-publication.md | a publication scrub whose boundary covers the whole of doc/ and tests/; it owns no baseline, no mark and no gate of a commit
candidate = modules/tickets/workflow-governance/65-retire-engine-and-private-router.md | it retired the router library and may modify any file under tests/ for those deletions; it owns no baseline, no mark and no gate of a commit
candidate = modules/tickets/workflow-governance/66-retire-bridge.md | it retired the cross-lifetime bridge and may modify any file under tests/ for those deletions; it owns no baseline, no mark and no gate of a commit
```

The lookup block holds what `ticket_ownership.py lookup` printed for this leaf (decision 1).

## 使用者拍板與可觀察結果

Process tier: strict.

The tier is strict because the ticket adds a gate script with its own commands, refusal lines and exit codes, whose refusal of an agent's command is a confinement boundary, and a reference that becomes rule-bearing at the release (`skills/johnny-project-takeover/references/specification-ticketing.md`, section rule-process-tier).

**The owner's words**, each verbatim from `doc/requirements/active/2026/workflow-governance/REQ-20261120-044.md`; the bundle's manifest carries the same quotations in `owner_words`:

- row "Owner instruction 2026-12-22 (hooks join the plugin; five gaps found by comparing with another project, "把掛勾補進工廠", "12345都做")": "把掛勾補進工廠" and "不然任何代理都不會遵守規則" (order item 0ak): what must hold is held by a hook or a script, not by text.
- row "Owner answer 2026-12-29 (pin what works before fixing what is broken: a mark of the last good version, a baseline, tests that nothing runs, roll back first; "都A，五條指令重貼"; the measurement of the hook at the owner's message)": "都A，五條指令重貼" (order item 0aq). Answer 2 is option A, in the control plane's words that the owner chose: "外掛給程式和格式，各專案自己列每條路徑的指令和預期輸出，由你確認過才算基準". Answer 3 is option A: "只有你自己下指令才能動；代理建立或移動這個標記會被掛勾擋下". Answer 1 A orders three tickets; this is the first.

**The problem.** In projects that use this plugin, a defect is answered by a new ticket and not by going back, because nothing says which version was last good; a fix of one thing breaks another, because what works has no baseline that a program compares; and the rule "roll back, pin, fix only what is broken" lived in one conversation and was not kept in the next (order item 0aq).

**What the owner will see after this ticket:**

- A project lists its paths in one file of its own, `doc/baseline.json`: for each, an id, the command and the most seconds it may take. The owner runs `baseline.py build` in the owner's own terminal; it runs each row twice, prints what each printed, and writes it into the file. The owner commits the file alone and pushes it, in the owner's own terminal. Only then is a row baseline.
- `baseline.py check`, run by anyone, prints the last good version on its first line, and for each row that prints something else, the row, what it printed before and what it prints now.
- The owner runs `baseline.py mark`: it runs every row, and when all pass it tags the commit `last-good/<n>`, the next number, and says to push it.
- `baseline.py gate`, the command for a git hook, CI and an integration run to call (this ticket binds none of them), refuses a commit that breaks a row (with the row, what was expected, what came and what to do), a change or a removal of the baseline file beside other paths or from an agent's shell, and every commit of a project without a mark, with the sentence that the owner names the last good version and that no agent guesses it. A baseline whose declared seconds add up to more than 5, or a commit made with a change left unstaged, is not run at the commit, and nothing is shown while the hook passes; `gate --all-rows` runs it where someone runs it: in CI once the project's owner adds its two lines, and by hand.
- `baseline.py guard`, given git's own lines, refuses an agent's creation, move or deletion of a mark, and lets in an agent's fetch of the owner's pushed mark.
- An agent's `build` or `mark` is refused, with the one command line that the owner runs in the owner's own terminal.
- A project without `doc/baseline.json` is refused nothing and told nothing.
- The published 0.6.0 commit does not change (V1).

What the owner does not see yet: the commit, and an agent's tag of a mark, refused on the machine (answer 3A: "代理建立或移動這個標記會被掛勾擋下"). The program gives the commands; binding them at git's hook is the reopening of ticket 88 that follows (decision 1). Until it is integrated, `gate` and `guard` are programs that someone must remember to run: the gate refuses where it is run, in a CI to which the project's owner has added its two lines (reference section 10), before an integration, and by hand.

The bundle is `doc/handoffs/2026/workflow-governance/bundle/93-1/`. Its files are the contract; this leaf does not restate them. The file, the commands, their lines and exits are in the reference `data/baseline.md` of the bundle, installed whole to `doc/handoffs/2026/workflow-governance/release-edits/93/baseline.md`.

### Items

- **A. The mark**: reference sections 4, 7 and 9, check 4 of section 8 and line 1 of section 6; `mark` and `guard`. By decision 1 it is the closure of this ticket's reopening, not of this revision.
- **B. The baseline**: reference sections 2, 3, 5 and 6; the file, `build` and `check`.
- **C. The gate**: reference sections 8 and 10; `gate`, its checks, its limit of 5 seconds and its result.
- **D. When it applies**: reference section 1.

### Not in this ticket

- The binding at the project's git hooks and the project's own copy of the program (decision 1): the reopening of ticket 88.
- A refusal by the host hook, before it runs, of an agent's command that tags a mark or clears the variable of section 4 (decision 2): a later change of ticket 89, a revision while it is not dispatched, else its reopening.
- Test files that no gate runs (the second ticket of order item 0aq); anything at the owner's message, the search for the first bad version, a roll-back and a fixed report (the third).
- A baseline derived from a project's tests (answer 2A: the project lists its rows).
- A change of the files of tickets 88 and 89; a release.
- A baseline of this repository (decision 10).

### Decisions, with their evidence

The drafting seat D93-1 ran each probe below in its working copy, detached at `f95b36fbadc31bbf47d58737f3441cbb6a6433eb`, and in scratch repositories of its own, every git command with an empty global configuration and `GIT_CONFIG_NOSYSTEM=1`. Python 3.11.9, pytest 9.1.1, mypy 2.3.0, git 2.54.0.windows.1, Git Bash. Where it says "the prototype", it means a throwaway implementation of the seat's, written to see that the acceptance tests can pass, and not kept; a prototype result is the seat's statement, not evidence. The evidence is what the cells give at the dispatch base.

1. **The cut: a new ticket, then a reopening of ticket 88, then a change of ticket 89.** The lookup, run in the working copy with the leaf added to the index, printed three candidates, tickets 18, 65 and 66, each through its `tests/` entry, and with the block filled `LOOKUP PASS 3`. No leaf declares a baseline or a mark (`modules/tickets/ownership-map.json` holds neither), so the program, its file and its mark are a new ticket ("a new ticket number is for a feature no ticket owns", `ticket-ownership.md`:3). The binding is not. git runs one file per hook name in `core.hooksPath`; ticket 88's hook `reference-transaction` judges only `refs/heads/` and runs only index_pins.py (bundle `88-1`, `data/reference-transaction`:8 and :23); its `install` writes exactly four files and refuses an entry of `.githooks` it did not write while the path is unset (`PROJECT_HOOKS`, `data/project-hooks.md`:121; decision 5 of ticket 88). Calling `gate` and `guard` from that hook, and writing a copy of baseline.py, change the features `commit check of a target project` and `project hooks command` of ticket 88. Its own decision 1 sets the rule: items that change the command of its item D are "its reopening (`ticket-ownership.md` section 5), not a new ticket" (88 leaf:148). Ticket 88 is `PLANNED` and its rev02 passed its rule-only review; changing it now would open a revision03 and a new review before its dispatch, while the program it would call does not exist yet. So it is dispatched as it stands, and after its integration it is reopened once, for its items F and G and for this binding together. Considered and not chosen: hooks defined in the git configuration, which git 2.54.0 runs beside the hook file (`RelNotes/2.54.0.adoc`:67-69; measured: a configured `reference-transaction` hook ran beside the file of `core.hooksPath`, refused an annotated tag in the state `prepared` with exit 128, and was not skipped by `-c core.hooksPath=`, while `-c hook.<name>.command=true` and an unset variable went round it). It would need git 2.54 in every clone and a second command that turns on hooks in a target project, which is the feature of ticket 88. The reopening may use it; that is its measurement. **The decomposition** (`ticket-decomposition.md`:15-17, :29-33 and :64-65; rule-only review RR93-1, finding S93R1-01): the baseline (items B, C and D: the file, `build`, `check` and the gate's checks of the file and the rows) and the mark (item A: `mark`, `guard`, the gate's check of the mark and the mark line of `check`) are two observable closures, with two effect boundaries (a versioned file, refs under `refs/tags/last-good/`) bound at two events (a branch that moves, a tag that is written), each verifiable on its own: `SPLIT_REQUIRED`, by the reading that split ticket 88 (88 leaf, decision 1). Both write one script and one reference, so they keep one owner: this revision is the baseline, `READY_LOW_MODEL`, and the mark is this ticket's reopening after its integration (`ticket-ownership.md` section 5), whose cases and mutations the review record lists. **Order**: ticket 88 (rev02), this ticket's baseline, this ticket's reopening for the mark, the reopening of ticket 88 (F, G and the binding of `gate` and `guard`), the change of ticket 89 (decision 2: a revision while it is not dispatched, else its reopening), the release after the hook tickets. This ticket is dispatched after ticket 88 (order item 0aq (8)) and needs none of its files: its tests run the program as a process and stand for the hook with a hook file of their own (decision 11).
2. **"The owner's own command" exactly** (reference section 4). The git layer sees the environment of the command that started git; the shell of an agent's tool call on the first host carries `CLAUDECODE=1` (order item 0am (3) (f); this seat's own shell carried it; measured here: a hook started by `git tag` in that shell saw `CC=1`, and saw it unset under `env -u CLAUDECODE`). The host guard of ticket 89 sees every shell command of an agent before it runs (89 leaf:1 and :149), so it could refuse the command itself, but changing it is outside this ticket. This ticket uses the variable only: `build` and `mark` refuse in an agent's shell, `gate` refuses a commit that changes the baseline file there, and `guard` refuses a change of a mark there. What an agent can still do, written in the reference and in `not_built`: unset the variable for one command, start a program that does, write `doc/baseline.json` or a tag file by hand, run git with its hooks off. What still catches it: a later `gate` refuses the baseline file beside other paths wherever it runs, CI included; a hand-written expected value without its digest is `EDITED`; a tag that `mark` did not make in its form is `MARK_INVALID`; CI runs every row; `check` prints the mark with its time for the owner's eye. A complete forgery (a correct digest, an annotated tag with the right message) is not told from the owner's; the leaf claims no more. The second host is not measured: there nothing tells an agent from the owner. **A pull is not an agent's change**: `BASELINE_BY_AGENT` is given only when no ref under `refs/remotes/` contains the commit, so an agent that pulls the owner's pushed commit is not refused (`test_an_agents_pull_of_the_owners_baseline_commit_is_not_refused`); an agent that makes such a ref by hand goes round it, which is the same kind of bypass as the variable. **A fetch of the owner's mark is not an agent's change either**: git gives zeros as the old value of a deletion and of a forced update (rule-only review RR93-1 measured `git tag -d` as `0…0 0…0` on git 2.54.0, and an agent's plain `git fetch` refused whole while the remote held a new mark), so `guard` reads each mark line against the ref's value in the clone, refuses an agent's deletion and move, and lets in a creation whose new value is a valid mark (reference section 9; `test_at_gits_hook_an_agents_deletion_of_a_mark_is_refused_and_its_fetch_of_the_owners_mark_is_not`); an agent's own tag with the right message then passes too, the same kind of forgery as a complete expected value. `gate` judges the shell it runs in, not the shell that made the commit, so an agent's push, branch or integration of the owner's commit of the file is refused until a remote-tracking ref holds it: the owner pushes that commit (reference section 4). The later change of ticket 89 can refuse, before they run, an agent's `git tag`, `git update-ref` or `git push` of `refs/tags/last-good/` and a command that clears the variable; it is said in the report, not drafted.
3. **The mark exactly** (reference section 7). The form is an annotated tag `last-good/<n>`, a new tag with the next number per good version, never one moving tag: a pushed tag that is moved does not move in the clones that fetched it, and this repository never moves a pushed tag; a project's owner who wants one name can read the largest number. The message holds `baseline sha256:<digest>` of the file at the tagged commit, so a lightweight tag or a tag with another digest is `MARK_INVALID` (`test_a_mark_that_mark_did_not_make_is_invalid`). `mark` checks first, in order: the agent variable, the file, its form, a clean work tree, at least one built row, and every row passing at `HEAD`; then `MARK SET` or `MARK KEPT`. It does not push. A clone without the tag meets `MARK_MISSING` at every gate, with the fix line that fetches the marks; the one exception is a commit that changes only the baseline file, which is how the first baseline is committed before any mark can exist (`test_a_project_without_a_mark_is_refused_at_every_commit_but_the_first_baseline_commit`). Chosen by this seat: refusing every other commit without a mark, because the brief's sentence "told so by every check" with no refusal would be a reminder, which T22 (5) counts as no guard.
4. **The baseline's file exactly** (reference sections 2 and 3). `doc/baseline.json`, JSON, which the standard library reads and a person can edit; the rows' `id`, `argv`, `seconds` and `retired` are written by a person, `expected` by `build` only. The value is the exit and the whole lines, with a digest beside them, so that `check` can print the old value. Varying output: `build` runs each row twice and refuses an `UNSTABLE` row; the author makes the command print the same; the program removes only the path of the top, written `{top}`, so that CI and another clone compare; and an argv item may name the interpreter as `{python}` (reference section 2), replaced by the one that runs baseline.py, so that one row runs on a host that has only `py` and on one that has only `python3` (rule-only review RR93-1, finding S93R1-07). A row is retired with `"retired": true` and never removed, so its id is never reused (`test_a_retired_row_is_kept_and_not_run_and_an_unbuilt_row_is_not_baseline`). Chosen by this seat: `seconds` per row rather than one limit per file, because the brief names "the most seconds it may take" as a field of the row.
5. **`build` and `check` exactly** (reference sections 3, 5 and 6). A row runs in the work tree, at its top, as `argv` without a shell, stdin empty, stdout and stderr in one pipe as the runner of ticket 83 reads a cell (`spec-bundle.md` section 5.1), and without the `GIT_` variables, which inside a git hook name the hook's state (measured: `GIT_EDITOR`, `GIT_PREFIX`, `GIT_AUTHOR_*` and `GIT_CONFIG_PARAMETERS` reached a hook during `git commit`). The rows are not run in a copy of a commit: the runner of ticket 83 runs cells in a clone of the repository (`spec-bundle.md`:194 and :250), which is one of the commands that ticket 90 counts as copying the project (`data/worktree-slots.md`:122 of bundle `90-1`); and a path a user takes uses what is installed in the work tree. So a commit is judged by its rows only when the work tree's tracked files equal it (`git diff --quiet REV --`; measured: in the state `prepared` of a fully staged commit this exits 0 against the new commit, and no `index.lock` is held). A command that hangs is ended at its `seconds` with its children; output that is not UTF-8 is kept as `\xhh`. `check` writes a result for the tree of `HEAD` only on a clean work tree.
6. **The gate exactly** (reference sections 8 and 10). At every commit: the file's form, the baseline file alone in its commit and not from an agent's shell, the digests, the mark; the rows only when their declared seconds add up to at most 5 and the work tree is the commit. Above 5 seconds, or when the work tree is not the commit (a commit made with a change left unstaged), the rows are not run at the commit, and nothing is shown while the hook passes; they are run with `--all-rows` wherever someone runs it: in CI once the project's owner adds its two lines, before an integration, and on demand. No push hook runs it before the reopening of ticket 88 adds one. **Measured cost** of the prototype on a scratch project of three rows, five runs each, on this host whose times jump between about 0.25 and 0.9 s from run to run: `python -I` start 41 to 64 ms; `gate` with the rows deferred 231 to 886 ms (median 737 to 787); `gate` that runs three rows of a Python program 255 to 1523 ms (median 779); one such row alone 36 to 518 ms (median 38); `check` of three rows 354 to 1422 ms (median 861). So the program's own cost at a commit is not near that of ticket 88's check (190 to 206 ms alone, its decision 2): it is about 0.75 to 0.85 s at the median on this host. The rule-only review RR93-1 measured, on a scratch project of 1,203 files, five runs each: `gate` with the rows deferred 406 to 992 ms (median 841); with three rows of 1 s run 1054 to 9022 ms (median 1132); a commit through a stand-in hook that starts `guard` at each state `prepared` and `gate` once 2157 to 2706 ms (median 2228), against 64 to 597 ms (median 67) without a hook. The limit of 5 seconds is that of the rows only. The hook of the reopening of ticket 88 starts `guard` only for a line under `refs/tags/last-good/` (reference section 10). **Why 5 seconds**: chosen by this seat, so that a commit is not slowed by more than a few seconds beyond what the owner was told for ticket 88, while a small baseline still runs at every commit; the number is a constant of the script, `COMMIT_SECONDS`. **The result** names the tree and the digest of the baseline file; one of another tree is not used (`test_all_rows_refuses_a_commit_that_is_not_the_work_tree_and_reads_a_result_of_its_tree`). A forged result passes a local `--all-rows`; CI never has one. **Merge, rebase, pull**: a merge that changes the file itself is refused; a merge that takes in the owner's separate commit passes (`test_a_merge_that_changes_the_baseline_file_itself_is_refused`); a fast-forward pull to the owner's commit passes, because a remote-tracking ref holds it; a hook judges a rebase at its last commit (ticket 88, `data/project-hooks.md`:82), so an agent's rebase whose last commit is the owner's baseline commit is refused, and the owner rebases it.
7. **Changing the baseline** (reference section 5): `build --row <id>` in the owner's terminal prints each `CHANGED` row with its old and new value; the owner commits `doc/baseline.json` alone; the gate refuses it beside other paths or from an agent's shell (`test_build_with_a_row_changes_only_that_row_and_prints_its_old_and_new_value`).
8. **Turning it on and off** (reference sections 1 and 8): the file in the judged tree turns it on; a commit that removes it is judged as a change of the file, so an agent's removal beside other paths or from its shell is refused, and only the owner's commit of the removal alone turns it off (`test_removing_the_baseline_file_is_judged_as_a_change_of_it`; rule-only review RR93-1 measured that the reference as drafted let an agent's removal land and printed nothing at `gate --all-rows`). Without it, `gate` and `guard` print nothing and exit 0; `build`, `check` and `mark` say `NOT_ON`, because a person asked them. `status` of ticket 88 says nothing of the baseline in this ticket; its reopening may add a line.
9. **Where the files stand until the release**, as ticket 87 decided (its decision 2): the script and its reference wait in `doc/handoffs/2026/workflow-governance/release-edits/93/`, outside the payload, and the tests reach the script through one constant, `RELEASE` of `tests/baseline_support.py`. The release ticket then moves baseline.py to `skills/johnny-project-takeover/scripts/` and baseline.md to `skills/johnny-project-takeover/references/`, changes `RELEASE`, adds a section for the script to the scripts README with its name and the count (`ReadmeNamesEveryScript` of `tests/test_gate_contract.py`), adds a row for the reference to the 流程索引 of `AGENTS.md`, and adds `doc/baseline.json`, `.git/refs/tags/` and project-hooks.md to the references that leave the payload where the payload tests require it (`_REFERENCES_OUTSIDE_PAYLOAD` of `tests/test_plugin_payload_boundary.py`). Nothing under a published path changes here, so V1 prints `verified` with the pin of ticket 86.
10. **This repository** gets no baseline in this ticket. Its paths are its command-line programs, and their tests already run in CI; a baseline of its own would need rows that the owner lists and confirms (answer 2A), and the hook binding of the reopening of ticket 88, which this repository does not get (ticket 88, decision 9). Before the release nothing of this ticket acts here.
11. **Which runner, the tests and the mutations.** The runner does not change: the seat runs every step with `skills/johnny-project-takeover/scripts/spec_bundle_runner.py` of its working copy. The acceptance tests are two files and a helper, black-box: each test makes its own project in a temporary folder, runs the real git and the program as a process, and imports nothing of the script. Every program they start runs with an empty global git configuration, no system configuration, a home folder in the temporary folder, and the variable `CLAUDECODE` set or removed explicitly, because the test itself may run in an agent's shell. One case, `test_bound_at_gits_hook_a_commit_that_breaks_a_row_and_an_agents_mark_do_not_land`, writes a hook file of its own that runs `gate` and `guard` as reference section 10 says; it stands for the hook of the reopening of ticket 88, which is not at the base, and its red proves that the program refuses through git's real lines, not that a project's hook does. The tests pass `mypy --strict --python-version 3.11` with no `Any`, `cast` or `type: ignore` (`Success: no issues found in 4 source files`, with the prototype). With the prototype the two files gave `36 passed in 146.03s`; with the prototype of the rule-only review RR93-1, changed to the fixed rules, the fixed files gave 38 passed. They collect at the base, and every case fails there because the script does not exist: the helper asserts that it does before each run. `pass_at_base` is empty: a new ticket (`spec-bundle.md`:231). Thirty-seven mutations name their case; the seat applied seven of them to the prototype (M03, M05, M10, M13, M21, M23 and M26) and ran the case: each failed. The rule-only review RR93-1 found that M12 and M28 could not turn their cases red, fixed both cases, added M31 to M37 with its fixes, and applied twelve to its own prototype of the fixed rules: each failed. The implementing seat writes the patches after its commit.
12. **The plain sentences and `not_built`.** One sentence per case, thirty-eight, in `zh-Hant`, each saying what the owner would see when the case passes. `not_built` holds fifteen entries, among them the five the brief requires and the three of the rule-only review RR93-1 (an agent's own valid mark, the deferral at a partly staged commit, the shell that `gate` judges). `owner_words` holds three quotations, each found in its row.
13. **The full-suite cells, the boundary, the tier, the profile and the difficulty.** F0 (base clone, host lock) and F1 (working copy, host lock), as `spec-bundle.md` 5.5 and 5.7 require; F1's failure set is a subset of F0's. The boundary creates the five paths of the bundle; `modify` names the script because the gate's grammar needs one `modify` entry; `forbid` holds every published tree, the files of tickets 83 to 92 and their tests. Tier strict (above). `implementation-standard` with the reviewer `ticket-review` (`doc/runbooks/dispatch-model-profile.md`, selection rule 2); no `HardTicketAssessment`. The manifest's `seat` takes its profile from the registry and its model and effort from `doc/handoffs/2026/workflow-governance/usage-expectation.json`; before the seat starts, the control plane looks up the provider's current model tiers (order item 0x). Difficulty medium: one new standard-library script of five commands, a JSON file, child processes with a time limit, and a fixed set of lines.
14. **What must hold at this ticket's dispatch.** Ticket 88 is `INTEGRATED` on `cp/wave3` (order item 0aq (8)); at the dispatch base `doc/handoffs/2026/workflow-governance/release-edits/` holds no folder `93`, and V1 at the base prints `verified`. The control plane fills `base` and `branch`, runs the lint with the leaf, makes the read-back with `spec_bundle_readback.py show`, writes the record after the owner's answer with `record`, and runs RED0.

## 實作範圍、依賴與 ticket elements

### 角色指派（必填）

- 流程／Grill／ticket owner：control plane.
- implementation owner：`implementation-standard` seat in the working copy of the Agent Context binding, started with the model and effort of the manifest's `seat`.
- reviewer：`ticket-review` seat in its own working copy.
- **Owner override record**：`N/A`
- `ImplementationHandoff`：this ticket and the bundle `doc/handoffs/2026/workflow-governance/bundle/93-1/` at the digest on the state row, with its confirmation record beside it.
- `ImplementationReturn`：`COMPLETED → ACTION_COMPLETED`／`BLOCKED → HALT`／`CHANGE_DETECTED → REQUIREMENT_CHANGED → Grill`。An acceptance test that cannot pass without contradicting the reference, or the reference contradicting a test, is a `CHANGE_DETECTED` return naming the test and the section; the seat changes neither.

### 前端組合與依賴注入

**N/A reason**：a command-line script; no UI boundary.

- element 路徑：不適用
- 實際原始碼路徑：the paths in the boundary block
- 公開契約／資料模型：the baseline file (reference section 2), how a row runs (section 3), the agent variables (section 4), the commands, their lines and exits (sections 5 to 9 and 11), where it runs (section 10).

## TDD 設計

The acceptance tests are written; the seat makes them pass and does not change them.

1. 正常行為：`test_build_writes_each_rows_value_and_digest_and_check_passes`, `test_build_with_a_row_changes_only_that_row_and_prints_its_old_and_new_value`, `test_the_owner_sets_the_mark_after_the_baseline_passes`, `test_check_prints_the_mark_or_says_that_there_is_none`, `test_gate_passes_a_commit_that_keeps_every_row`, `test_an_agents_pull_of_the_owners_baseline_commit_is_not_refused`, `test_a_slow_baseline_is_deferred_at_the_commit_and_run_with_all_rows`, `test_check_writes_a_result_that_names_the_tree_only_on_a_clean_work_tree`, `test_a_retired_row_is_kept_and_not_run_and_an_unbuilt_row_is_not_baseline`, `test_output_that_is_not_utf8_and_the_path_of_the_top_have_one_fixed_value`, `test_rows_run_at_the_top_without_the_git_variables`.
2. 規則違反／輸入錯誤：`test_check_names_the_row_the_old_value_and_the_new_value_of_a_row_that_differs`, `test_gate_refuses_a_commit_that_breaks_a_row_with_the_row_what_was_expected_what_came_and_the_fix`, `test_build_is_refused_in_an_agents_shell_and_writes_nothing`, `test_mark_is_refused_in_an_agents_shell`, `test_guard_refuses_an_agents_change_of_a_mark_and_passes_the_owners`, `test_bound_at_gits_hook_a_commit_that_breaks_a_row_and_an_agents_mark_do_not_land`, `test_a_baseline_change_beside_other_paths_is_refused`, `test_a_baseline_change_in_an_agents_shell_is_refused_and_the_owners_passes`, `test_a_merge_that_changes_the_baseline_file_itself_is_refused`, `test_a_project_without_a_mark_is_refused_at_every_commit_but_the_first_baseline_commit`, `test_a_mark_that_mark_did_not_make_is_invalid`, `test_an_expected_value_changed_by_hand_is_edited`, `test_a_baseline_file_of_the_wrong_form_is_unreadable`, `test_build_refuses_a_work_tree_with_changes_other_than_the_baseline_file`, `test_mark_is_refused_when_a_row_differs_or_the_work_tree_has_changes`, `test_a_row_whose_output_changes_from_run_to_run_is_refused_as_unstable`, `test_all_rows_refuses_a_commit_that_is_not_the_work_tree_and_reads_a_result_of_its_tree`, `test_every_red_line_is_counted_and_followed_by_one_fix_line_per_code_in_order`, `test_usage_errors_exit_3_with_nothing_on_standard_output`, `test_removing_the_baseline_file_is_judged_as_a_change_of_it`, `test_at_gits_hook_an_agents_deletion_of_a_mark_is_refused_and_its_fetch_of_the_owners_mark_is_not`.
3. 外部失敗／fail-closed：`test_a_row_that_runs_past_its_seconds_is_ended_and_never_equals_its_value`, `test_a_folder_outside_git_is_a_fault_and_prints_nothing`, `test_gate_of_a_revision_that_names_no_commit_is_a_fault_and_prints_nothing`, `test_guard_refuses_a_line_of_another_form_as_a_fault`.
4. 回歸保護：`test_a_project_that_has_not_turned_it_on_is_refused_nothing_and_told_nothing`, `test_a_project_without_the_file_is_told_not_on_by_the_commands_a_person_runs`, the files of cell P1 unchanged, and V1.

### 適用的缺陷類別

| # | 類別 | 是否適用 | 本工單的必要案例 |
| --- | --- | --- | --- |
| 1 | 路徑前綴誤匹配 | 是 | `refs/tags/last-good/<n>` against `refs/tags/release-1`, `refs/heads/feature` and a tag name of the mark's prefix that is not a number; the baseline file at `doc/baseline.json` only; a `--repo` in a subfolder resolved to the top; the top's path in both slash forms |
| 2 | null／空字串／陣列 | 是 | a project without the file; `expected` absent or `null` (not built); an empty `rows`; an empty argv item; an agent variable set to the empty string counts as unset; no mark; empty standard input of `guard` |
| 3 | 權限繞過 | 是 | `build` and `mark` in an agent's shell; the baseline file beside other paths, from an agent's shell, in a merge; an expected value written by hand; a lightweight or forged tag; an agent's tag through git's hook with `--no-verify`; a pull of the owner's commit, which is not refused; a removal of the baseline file; a replace ref of a parent; a deletion of a mark that git gives as zeros on both sides; an agent's fetch of the owner's mark, which is not refused |
| 4 | Token 格式與比較 | 是 | `sha256` of 64 lower-case hex over `exit=<n>` and the lines; a row id of the form `[a-z0-9][a-z0-9._-]{0,63}`; an old or new value of zeros; old equal to new |
| 5 | 錯誤碼是否一致 | 是 | the eight codes of `gate` in table order with one `fix:` line per code; `GATE REFUSED (<k>)` counts the red lines only; `REFUSED <CODE>` lines of `build` and `mark` in their order; usage exit 3 with nothing on standard output |
| 6 | 例外是否會拋出 | 是 | a command that cannot start (`NOT_STARTED`) or runs past its seconds (`TIMEOUT`, ended with its children); a folder outside git, a revision that names nothing and a line of `guard` of another form are exit 2 with nothing on standard output, never a pass |

## 完成定義與證據

Before the dispatch, the control plane fills the manifest's two `<AT_DISPATCH>` values (decision 14), makes the read-back with `spec_bundle_readback.py show`, writes the confirmation record after the owner's answer with `record`, and runs **RED0**: the base runner's `red` on the frozen bundle, `RED VALID`.

- **Order**: the dispatch file gives the steps of the seat instruction, with the runner of the working copy, in this order: `check`, `install` and `red` before the first edit, returning `BLOCKED` at the first exit that is not 0; the code until every cell of the group `tests` exits as expected; the commit; `run` for `base`, `checks` and `final` in manifest order; `verify --candidate` with the last commit; the patches and `mutate`; C1 after the push; `receipt` with the extra cell C1; P9 and E1.
- **CHECK**: five lines, each `OK` or `CLEAN`, the last `EFFORT OK high`. **INSTALL**: the five lines, then `TEST` for the three `tests` entries and `DATA` for the one data file. **RED**: `RED VALID`, 38 cases, every one failed. The rule-only review RR93-1 ran the base runner's `red` on the fixed bundle with `base` and `branch` filled: 38 cases, `38 failed in 29.52s`, `RED VALID`. RED0 at the dispatch base is the evidence. Before it, the drafting seat ran the base runner's `red` with `base` and `branch` filled in a copy of the bundle in its working copy: 36 cases collected, `36 failed in 55.96s`, `RED VALID`, each with `AssertionError: the file does not exist`; that is a statement. The draft with `<AT_DISPATCH>` prints `BAD_VALUE base` and `BAD_VALUE branch` at the lint, as every draft does until the control plane fills them; the filled copy printed `LINT PASS`.
- **LOOKUP**: at the dispatch base the control plane runs `ticket_ownership.py lookup` for this leaf, which must print `CANDIDATE` for exactly tickets 18, 65 and 66 and `LOOKUP PASS 3`, and `map --check`, which must pass after `map --write`.
- **P1**, **T1**, **V1** (`verified` with the pin of ticket 86), **L1** (`LINT PASS`): the manifest's cells, exit 0. **F0**, **F1**: F1's failure set is a subset of F0's.
- **D1**: the manifest's cell D1 prints exactly these lines:

```text
A	doc/handoffs/2026/workflow-governance/release-edits/93/baseline.md
A	doc/handoffs/2026/workflow-governance/release-edits/93/baseline.py
A	tests/baseline_support.py
A	tests/test_baseline_build_and_check.py
A	tests/test_baseline_mark_and_gate.py
```

- **VERIFY**: `verify --candidate <candidate>`: exit 0.
- **反向突變證據**: the manifest's `mutations` M01 to M37, each patch written by the seat against its last commit, run by `mutate`: each `MUTATION RED`. The STATEMENT lists each with its sentence. **MH** (by hand, the reviewer, in its review record): at least two patches applied with `git apply` in the reviewer's own working copy, detached at the candidate, and the named test file run whole, the named case failing, each patch then reverted with `git apply -R`; and the time of decision 6: in a scratch project made with an empty global git configuration and `GIT_CONFIG_NOSYSTEM=1`, with three rows of a small program built and marked by the candidate's script, five runs of `gate --commit HEAD` with the rows deferred, each timed as the wall time of the process; the median of the five is at most 1500 ms on this host, and a median above it is a red of the cell. The cell writes the five times, their median and the versions of git and Python.
- **CI evidence** (C1): one run on a commit of this branch with both jobs `success`, the ownership gate step printing `OWNERSHIP PASS`, and `ci/check_registered_failures.py` printing no mismatch line on either job; the acceptance tests run there on Linux and on Windows.
- **Receipt**: built by `receipt` from the captures in the out directory (CHECK, INSTALL, RED, the manifest's cells, the mutations, VERIFY), with `--extra-cell` for C1, `--tool` for the three scripts of the ticket 48 checker (`doc/reviews/workflow-governance/evidence/48/receipt_check.py:17-19`), and a `--statement` whose first line is `return:` and which lists each mutation with its sentence, the F0 and F1 failure sets side by side, and the residue removed. It passes P9 (`python -I -X utf8 doc/reviews/workflow-governance/evidence/48/receipt_check.py <receipt> <worktree>`) and then E1 (`evidence_gate.py <receipt> --repo <worktree> --candidate <candidate> --tool skills/johnny-project-takeover/scripts/index_pins.py --tool skills/johnny-project-takeover/scripts/receipt_fence_check.py --evidence-root <out> --require-cell P1 --require-cell T1 --require-cell RED --require-cell M01 --require-cell V1 --require-cell F1`), E1 last.

## 正式環境移植 SOP

- None. Nothing is published; the publication commit and the marketplace pin do not change (V1). After the integration the control plane adds to the carried rows of `REQ-20261120-044` what the release of the next version does with the folder `release-edits/93/` (decision 9), and drafts the reopening of ticket 88 for its items F and G and the binding of decision 1, and the change of ticket 89 of decision 2.

## 完成回寫

- 實際檔案：
- commit：
- WorkProgress：不適用
