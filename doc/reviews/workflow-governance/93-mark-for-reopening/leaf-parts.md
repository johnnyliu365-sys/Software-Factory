# The mark's part of the leaf, kept for the reopening of ticket 93

Plain text, not a leaf. Every block below is copied byte for byte from `modules/tickets/workflow-governance/93-baseline-and-mark-of-the-last-good-version.md` as it stood after the exact fixes of the rule-only review RR93-1 (sha256 `e41ec59d6636d046b1eee4a83c79e5426a009265a9d189a63c0d0af4995b6c63`, at `f6c02d9882511c8485118faead7349632cab53af`). Each heading says what revision02 holds there instead. The reopening is a new revision of the same leaf (`ticket-ownership.md` section 5); these are the texts it starts from, not texts it must keep.

## A. The title as it stood

Revision02 names the baseline and the gate and says that the mark follows as this ticket's reopening.

````text
# 93｜What works is pinned before anything broken is fixed: a baseline of the project's own rows that the owner's command builds and a program checks, a mark of the last good version that only the owner sets, and the gate a hook, CI and an integration run
````

## B. The owner's words, answer 3

Revision02 keeps the quotation and adds: "After the cut (decision 1), this revision holds answer 2; answer 3 is held by this ticket's reopening."

````text
- row "Owner answer 2026-12-29 (pin what works before fixing what is broken: a mark of the last good version, a baseline, tests that nothing runs, roll back first; "都A，五條指令重貼"; the measurement of the hook at the owner's message)": "都A，五條指令重貼" (order item 0aq). Answer 2 is option A, in the control plane's words that the owner chose: "外掛給程式和格式，各專案自己列每條路徑的指令和預期輸出，由你確認過才算基準". Answer 3 is option A: "只有你自己下指令才能動；代理建立或移動這個標記會被掛勾擋下". Answer 1 A orders three tickets; this is the first.
````

## C. What the owner will see, as it stood

Revision02 removed the mark line of `check`, the bullets of `mark` and `guard`, the clause "and every commit of a project without a mark, with the sentence that the owner names the last good version and that no agent guesses it" of the gate bullet, and "or `mark`" of the agent's bullet; "its two lines" reads "its command line"; the paragraph "What the owner does not see yet" became two bullets, "No mark" and "No binding".

````text
**What the owner will see after this ticket:**

- A project lists its paths in one file of its own, `doc/baseline.json`: for each, an id, the command and the most seconds it may take. The owner runs `baseline.py build` in the owner's own terminal; it runs each row twice, prints what each printed, and writes it into the file. The owner commits the file alone and pushes it, in the owner's own terminal. Only then is a row baseline.
- `baseline.py check`, run by anyone, prints the last good version on its first line, and for each row that prints something else, the row, what it printed before and what it prints now.
- The owner runs `baseline.py mark`: it runs every row, and when all pass it tags the commit `last-good/<n>`, the next number, and says to push it.
- `baseline.py gate`, the command for a git hook, CI and an integration run to call (this ticket binds none of them), refuses a commit that breaks a row (with the row, what was expected, what came and what to do), a change or a removal of the baseline file beside other paths or from an agent's shell, and every commit of a project without a mark, with the sentence that the owner names the last good version and that no agent guesses it. A baseline whose declared seconds add up to more than 5, or a commit made with a change left unstaged, is not run at the commit, and nothing is shown while the hook passes; `gate --all-rows` runs it where someone runs it: in CI once the project's owner adds its two lines, and by hand.
- `baseline.py guard`, given git's own lines, refuses an agent's creation, move or deletion of a mark, and lets in an agent's fetch of the owner's pushed mark.
- An agent's `build` or `mark` is refused, with the one command line that the owner runs in the owner's own terminal.
- A project without `doc/baseline.json` is refused nothing and told nothing.
- The published 0.6.0 commit does not change (V1).
````

````text
What the owner does not see yet: the commit, and an agent's tag of a mark, refused on the machine (answer 3A: "代理建立或移動這個標記會被掛勾擋下"). The program gives the commands; binding them at git's hook is the reopening of ticket 88 that follows (decision 1). Until it is integrated, `gate` and `guard` are programs that someone must remember to run: the gate refuses where it is run, in a CI to which the project's owner has added its two lines (reference section 10), before an integration, and by hand.
````

## D. Not in this ticket, the bullet of ticket 89

Revision02 names only "an agent's command that clears the variable of section 4", and adds a first bullet that puts the mark in this ticket's reopening.

````text
- A refusal by the host hook, before it runs, of an agent's command that tags a mark or clears the variable of section 4 (decision 2): a later change of ticket 89, a revision while it is not dispatched, else its reopening.
````

## E. Decision 2, whole

Revision02 keeps the parts of `build`, `gate`, `BASELINE_BY_AGENT`, the pull and the shell that `gate` judges; it removed `mark` and `guard` from what refuses, "or a tag file" from what an agent can write, `MARK_INVALID` and the mark line of `check` from what catches it, "an annotated tag with the right message" from the complete forgery, the paragraph "A fetch of the owner's mark is not an agent's change either" up to its last sentence (whose last sentence, on the shell that `gate` judges, it keeps), and the tag commands from the change of ticket 89.

````text
2. **"The owner's own command" exactly** (reference section 4). The git layer sees the environment of the command that started git; the shell of an agent's tool call on the first host carries `CLAUDECODE=1` (order item 0am (3) (f); this seat's own shell carried it; measured here: a hook started by `git tag` in that shell saw `CC=1`, and saw it unset under `env -u CLAUDECODE`). The host guard of ticket 89 sees every shell command of an agent before it runs (89 leaf:1 and :149), so it could refuse the command itself, but changing it is outside this ticket. This ticket uses the variable only: `build` and `mark` refuse in an agent's shell, `gate` refuses a commit that changes the baseline file there, and `guard` refuses a change of a mark there. What an agent can still do, written in the reference and in `not_built`: unset the variable for one command, start a program that does, write `doc/baseline.json` or a tag file by hand, run git with its hooks off. What still catches it: a later `gate` refuses the baseline file beside other paths wherever it runs, CI included; a hand-written expected value without its digest is `EDITED`; a tag that `mark` did not make in its form is `MARK_INVALID`; CI runs every row; `check` prints the mark with its time for the owner's eye. A complete forgery (a correct digest, an annotated tag with the right message) is not told from the owner's; the leaf claims no more. The second host is not measured: there nothing tells an agent from the owner. **A pull is not an agent's change**: `BASELINE_BY_AGENT` is given only when no ref under `refs/remotes/` contains the commit, so an agent that pulls the owner's pushed commit is not refused (`test_an_agents_pull_of_the_owners_baseline_commit_is_not_refused`); an agent that makes such a ref by hand goes round it, which is the same kind of bypass as the variable. **A fetch of the owner's mark is not an agent's change either**: git gives zeros as the old value of a deletion and of a forced update (rule-only review RR93-1 measured `git tag -d` as `0…0 0…0` on git 2.54.0, and an agent's plain `git fetch` refused whole while the remote held a new mark), so `guard` reads each mark line against the ref's value in the clone, refuses an agent's deletion and move, and lets in a creation whose new value is a valid mark (reference section 9; `test_at_gits_hook_an_agents_deletion_of_a_mark_is_refused_and_its_fetch_of_the_owners_mark_is_not`); an agent's own tag with the right message then passes too, the same kind of forgery as a complete expected value. `gate` judges the shell it runs in, not the shell that made the commit, so an agent's push, branch or integration of the owner's commit of the file is refused until a remote-tracking ref holds it: the owner pushes that commit (reference section 4). The later change of ticket 89 can refuse, before they run, an agent's `git tag`, `git update-ref` or `git push` of `refs/tags/last-good/` and a command that clears the variable; it is said in the report, not drafted.
````

## F. Decision 3, whole

Revision02 holds one sentence: the mark is not in this revision, it is this ticket's reopening, and its decision stands in these files.

````text
3. **The mark exactly** (reference section 7). The form is an annotated tag `last-good/<n>`, a new tag with the next number per good version, never one moving tag: a pushed tag that is moved does not move in the clones that fetched it, and this repository never moves a pushed tag; a project's owner who wants one name can read the largest number. The message holds `baseline sha256:<digest>` of the file at the tagged commit, so a lightweight tag or a tag with another digest is `MARK_INVALID` (`test_a_mark_that_mark_did_not_make_is_invalid`). `mark` checks first, in order: the agent variable, the file, its form, a clean work tree, at least one built row, and every row passing at `HEAD`; then `MARK SET` or `MARK KEPT`. It does not push. A clone without the tag meets `MARK_MISSING` at every gate, with the fix line that fetches the marks; the one exception is a commit that changes only the baseline file, which is how the first baseline is committed before any mark can exist (`test_a_project_without_a_mark_is_refused_at_every_commit_but_the_first_baseline_commit`). Chosen by this seat: refusing every other commit without a mark, because the brief's sentence "told so by every check" with no refusal would be a reminder, which T22 (5) counts as no guard.
````

## G. Decision 6, the sentences of the mark

Revision02 removed "the mark" from what is judged at every commit and the last sentence below; "its two lines" reads "its command line".

````text
At every commit: the file's form, the baseline file alone in its commit and not from an agent's shell, the digests, the mark; the rows only when their declared seconds add up to at most 5 and the work tree is the commit.
````

````text
The hook of the reopening of ticket 88 starts `guard` only for a line under `refs/tags/last-good/` (reference section 10).
````

## H. Decision 8, the sentence of the commands without the file

````text
Without it, `gate` and `guard` print nothing and exit 0; `build`, `check` and `mark` say `NOT_ON`, because a person asked them.
````

## I. Decisions 11, 12 and 13, the sentences of counts and of the hook case

Revision02: the hook case is `test_bound_at_gits_hook_a_commit_that_breaks_a_row_does_not_land` and runs `gate`; twenty-seven mutations, twenty-nine sentences, thirteen `not_built` entries; a script of three commands.

````text
One case, `test_bound_at_gits_hook_a_commit_that_breaks_a_row_and_an_agents_mark_do_not_land`, writes a hook file of its own that runs `gate` and `guard` as reference section 10 says; it stands for the hook of the reopening of ticket 88, which is not at the base, and its red proves that the program refuses through git's real lines, not that a project's hook does.
````

````text
Thirty-seven mutations name their case; the seat applied seven of them to the prototype (M03, M05, M10, M13, M21, M23 and M26) and ran the case: each failed.
````

````text
One sentence per case, thirty-eight, in `zh-Hant`, each saying what the owner would see when the case passes. `not_built` holds fifteen entries, among them the five the brief requires and the three of the rule-only review RR93-1 (an agent's own valid mark, the deferral at a partly staged commit, the shell that `gate` judges).
````

````text
Difficulty medium: one new standard-library script of five commands, a JSON file, child processes with a time limit, and a fixed set of lines.
````

## J. The TDD lines as they stood

Revision02 removed the nine cases of the mark and renamed the hook case.

````text
1. 正常行為：`test_build_writes_each_rows_value_and_digest_and_check_passes`, `test_build_with_a_row_changes_only_that_row_and_prints_its_old_and_new_value`, `test_the_owner_sets_the_mark_after_the_baseline_passes`, `test_check_prints_the_mark_or_says_that_there_is_none`, `test_gate_passes_a_commit_that_keeps_every_row`, `test_an_agents_pull_of_the_owners_baseline_commit_is_not_refused`, `test_a_slow_baseline_is_deferred_at_the_commit_and_run_with_all_rows`, `test_check_writes_a_result_that_names_the_tree_only_on_a_clean_work_tree`, `test_a_retired_row_is_kept_and_not_run_and_an_unbuilt_row_is_not_baseline`, `test_output_that_is_not_utf8_and_the_path_of_the_top_have_one_fixed_value`, `test_rows_run_at_the_top_without_the_git_variables`.
2. 規則違反／輸入錯誤：`test_check_names_the_row_the_old_value_and_the_new_value_of_a_row_that_differs`, `test_gate_refuses_a_commit_that_breaks_a_row_with_the_row_what_was_expected_what_came_and_the_fix`, `test_build_is_refused_in_an_agents_shell_and_writes_nothing`, `test_mark_is_refused_in_an_agents_shell`, `test_guard_refuses_an_agents_change_of_a_mark_and_passes_the_owners`, `test_bound_at_gits_hook_a_commit_that_breaks_a_row_and_an_agents_mark_do_not_land`, `test_a_baseline_change_beside_other_paths_is_refused`, `test_a_baseline_change_in_an_agents_shell_is_refused_and_the_owners_passes`, `test_a_merge_that_changes_the_baseline_file_itself_is_refused`, `test_a_project_without_a_mark_is_refused_at_every_commit_but_the_first_baseline_commit`, `test_a_mark_that_mark_did_not_make_is_invalid`, `test_an_expected_value_changed_by_hand_is_edited`, `test_a_baseline_file_of_the_wrong_form_is_unreadable`, `test_build_refuses_a_work_tree_with_changes_other_than_the_baseline_file`, `test_mark_is_refused_when_a_row_differs_or_the_work_tree_has_changes`, `test_a_row_whose_output_changes_from_run_to_run_is_refused_as_unstable`, `test_all_rows_refuses_a_commit_that_is_not_the_work_tree_and_reads_a_result_of_its_tree`, `test_every_red_line_is_counted_and_followed_by_one_fix_line_per_code_in_order`, `test_usage_errors_exit_3_with_nothing_on_standard_output`, `test_removing_the_baseline_file_is_judged_as_a_change_of_it`, `test_at_gits_hook_an_agents_deletion_of_a_mark_is_refused_and_its_fetch_of_the_owners_mark_is_not`.
3. 外部失敗／fail-closed：`test_a_row_that_runs_past_its_seconds_is_ended_and_never_equals_its_value`, `test_a_folder_outside_git_is_a_fault_and_prints_nothing`, `test_gate_of_a_revision_that_names_no_commit_is_a_fault_and_prints_nothing`, `test_guard_refuses_a_line_of_another_form_as_a_fault`.
4. 回歸保護：`test_a_project_that_has_not_turned_it_on_is_refused_nothing_and_told_nothing`, `test_a_project_without_the_file_is_told_not_on_by_the_commands_a_person_runs`, the files of cell P1 unchanged, and V1.
````

## K. The defect categories as they stood

Revision02 removed the mark's cases of rows 1 to 6 ("the eight codes" read "the six codes"; `REFUSED <CODE>` lines of `build` only; "an agent's tag through git's hook with `--no-verify`" reads "an agent's commit through git's hook with `--no-verify`", which is what the hook case does; a parent that the clone does not hold is named in row 6).

````text
| # | 類別 | 是否適用 | 本工單的必要案例 |
| --- | --- | --- | --- |
| 1 | 路徑前綴誤匹配 | 是 | `refs/tags/last-good/<n>` against `refs/tags/release-1`, `refs/heads/feature` and a tag name of the mark's prefix that is not a number; the baseline file at `doc/baseline.json` only; a `--repo` in a subfolder resolved to the top; the top's path in both slash forms |
| 2 | null／空字串／陣列 | 是 | a project without the file; `expected` absent or `null` (not built); an empty `rows`; an empty argv item; an agent variable set to the empty string counts as unset; no mark; empty standard input of `guard` |
| 3 | 權限繞過 | 是 | `build` and `mark` in an agent's shell; the baseline file beside other paths, from an agent's shell, in a merge; an expected value written by hand; a lightweight or forged tag; an agent's tag through git's hook with `--no-verify`; a pull of the owner's commit, which is not refused; a removal of the baseline file; a replace ref of a parent; a deletion of a mark that git gives as zeros on both sides; an agent's fetch of the owner's mark, which is not refused |
| 4 | Token 格式與比較 | 是 | `sha256` of 64 lower-case hex over `exit=<n>` and the lines; a row id of the form `[a-z0-9][a-z0-9._-]{0,63}`; an old or new value of zeros; old equal to new |
| 5 | 錯誤碼是否一致 | 是 | the eight codes of `gate` in table order with one `fix:` line per code; `GATE REFUSED (<k>)` counts the red lines only; `REFUSED <CODE>` lines of `build` and `mark` in their order; usage exit 3 with nothing on standard output |
| 6 | 例外是否會拋出 | 是 | a command that cannot start (`NOT_STARTED`) or runs past its seconds (`TIMEOUT`, ended with its children); a folder outside git, a revision that names nothing and a line of `guard` of another form are exit 2 with nothing on standard output, never a pass |
````

## L. The evidence lines of the mark

Revision02: the MH time uses rows "built by the candidate's script and committed"; the mutations are the 27 kept; the contract line names sections 5, 6, 8 and 11.

````text
the manifest's `mutations` M01 to M37, each patch written by the seat against its last commit, run by `mutate`: each `MUTATION RED`.
````

````text
with three rows of a small program built and marked by the candidate's script, five runs of `gate --commit HEAD` with the rows deferred
````

````text
- 公開契約／資料模型：the baseline file (reference section 2), how a row runs (section 3), the agent variables (section 4), the commands, their lines and exits (sections 5 to 9 and 11), where it runs (section 10).
````
