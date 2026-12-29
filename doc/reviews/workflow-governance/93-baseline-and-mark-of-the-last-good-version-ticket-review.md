# Ticket 93 — rule-only review before dispatch

Ticket: `modules/tickets/workflow-governance/93-baseline-and-mark-of-the-last-good-version.md`, with its bundle `doc/handoffs/2026/workflow-governance/bundle/93-1/`. Process tier: strict. A rule-only review is outside the `CodeReview.md` §5 count. Under the strict tier, the next revision applies the reviewer's exact fixes, and there is no third round (L-19).

## Revision01: the draft and bundle `93-1` (2026-12-29)

Ticket 93 is the first of three tickets on the owner's answer of 2026-12-29 (`REQ-20261120-044`, order item 0aq, "都A"): pin what works before fixing what is broken. A project lists its own rows, a command and what it must print for each path a user takes; a row counts as baseline only after the owner has confirmed it; only the owner's own command sets or moves the mark of the last good version.

A ticket-drafting seat (run `D93-1`, profile `ticket-review`, effort `high`) wrote revision01 of the leaf and bundle `93-1` from a brief of the control plane (not tracked), against `f95b36fbadc31bbf47d58737f3441cbb6a6433eb`, in one working copy that the control plane made for it. The control plane copied the six files in unchanged: the leaf, the manifest (sha256 `234a9c5babb5e76cbdfa3fbe709856dc3fd0648f348518c15560ecb774f5c4ea`, `base` and `branch` `<AT_DISPATCH>`), the reference `baseline.md`, the tests' helper and two test files.

### What the control plane checked of the draft

The six files hold no CR byte and end in a line break, and none stood in the checkout before. Each of the three entries of `owner_words` names a row that occurs once as a first cell in the requirement file, and its quotation occurs in that row. The digest of each `tests` and `data` entry is that of its file. No file holds a name the repository must not hold. Looked at, not taken from the seat's statement: the seat's working copy printed nothing for `git status --porcelain --ignored` and stood at the commit above; its scratch folder was empty. The control plane did not run the acceptance tests or the red rule; the rule-only review does.

### What the drafting seat reports

- **The cut.** One new ticket and one closure: the program `baseline.py` with `build`, `check`, `mark`, `gate` and `guard`. Calling `gate` and `guard` from git's own hook, and copying the program into the project, change ticket 88's hook and its `install` command, so the binding is a reopening of ticket 88 after this ticket; refusing an agent's command before it runs is a change of ticket 89. Order: ticket 88 as it stands, this ticket, the reopening of ticket 88, the change of ticket 89, the release.
- **The baseline's file**: `doc/baseline.json` of the project; a row has an id that is never reused, a command (no shell), the most seconds, and its expected exit and whole lines with a digest, which only `build` writes. `build` runs every row twice and refuses a row whose output changes from run to run; the only rewrite is the path of the project's top.
- **`check`** runs every row in the work tree and prints, for each row that differs, the row, the expected exit and lines, and what came.
- **The mark**: an annotated tag `last-good/<n>`, a new number for each good version, never moved; `mark` first runs every row at a clean `HEAD`; its message holds the baseline's digest. It does not push.
- **The owner's own command**: the program reads the variable that the first host sets in an agent's shell (order item 0am); in such a shell it refuses `build`, `mark`, a commit that changes the baseline's file, and a change of a mark. An agent can still unset the variable, use a wrapper, or write the files by hand; what then still catches it is the rule that the baseline's file stands alone in its commit (in CI too), the digests, CI running every row, and the mark on the first line of `check`. A complete forgery is not detectable; the second host is not measured.
- **The gate**: at every commit, the file's form, that the baseline's file is alone and not from an agent's shell, the digests and the mark; the rows are run at the commit only when their declared seconds add up to at most five and the work tree equals the commit; otherwise `--all-rows` runs them at the push, in CI, before the integration and on demand. A project that has turned it on and has no mark has every commit refused, except a commit of the baseline's file alone.
- **Turned on** by the file itself; a project without it is told nothing.
- **Probes** in the working copy: the base runner's `red`, `36 failed`, `RED VALID`; with a throwaway prototype `36 passed`; seven of the 30 mutations applied and each turned its case red; `mypy --strict` clean; `LOOKUP PASS 3` (tickets 18, 65 and 66); the lint passes once base and branch are filled in a copy. Cost of the prototype on this host: the gate with the rows deferred about 0.75 s at the median, the start of Python about 48 ms.
- These are the seat's statements; the rule-only review repeats what it needs.

### Choices of the drafting seat where no rule decided

The file's place; the tag's form with a new number for each version; the limit of five seconds at a commit; that every commit is refused while there is no mark; that a baseline commit which a remote-tracking ref already holds passes in an agent's shell; one field of seconds per row; that no rows are run in a copy of a commit.

### Open with the owner

Nothing must be answered before the dispatch. The read-back shows the four choices whose change would change pinned bytes: the five seconds, the refusal of every commit without a mark, the file's place, the tag's form.

### Token use of the drafting

| Seat | Calls | Processed | Output | Expectation (`ticket-review`) |
| --- | --- | --- | --- | --- |
| `D93-1` | 78 | 19613383 | 170124 | processed 23000000, output 110000: output over |

## Revision01 (commit `be97e6e9`), independent `ticket-review` seat

Run `RR93-1`, profile `ticket-review`, effort `high`, in the working copy `.worktrees/slot-01`, detached at `106154269a6f3b5dd1ef291707479250b407fd12`. Python 3.11.9, pytest 9.1.1, mypy 2.3.0, git 2.54.0.windows.1, Git Bash. Every probe ran in scratch repositories of this seat's own, with an empty global git configuration and `GIT_CONFIG_NOSYSTEM=1`. This seat's shell carries `CLAUDECODE=1`: a command marked "agent" below ran as it is, one marked "owner" ran with the variable unset.

**Verdict: `CHANGES_REQUESTED`.**

### The decomposition

The leaf holds two observable closures, not one: `SPLIT_REQUIRED` (finding S93R1-01). The baseline (the file, `build`, `check` and the gate of a commit against the rows) and the mark (`mark`, `guard` and the gate's check of the mark) are two behaviours with two effect boundaries (a versioned file and a ref under `refs/tags/`), bound at two events (a branch that moves and a tag that is written), and each is verifiable on its own; that is the reading by which ticket 88 split its commit side from its push side (88 leaf, decision 1). Both parts write one script and one reference, so they stay with one owner: the mark is this ticket's reopening, not a new ticket. The fixes below are needed in either cut, and each is written against the file as it stands.

### Found correct

- The leaf has every field of `modules/tickets/TEMPLATE.md`, a `johnny-boundary` block that `boundary` reads, an ownership block and a lookup block. `ticket_ownership.py lookup` printed `CANDIDATE` for tickets 18, 65 and 66 and `LOOKUP PASS 3`; `map --check` printed `MAP OK 286` (capture `RR93-1_form.txt`).
- The lint of the draft printed exactly `BAD_VALUE base` and `BAD_VALUE branch` and `LINT FAIL (2)`. With `base` set to the commit above and `branch` to `cp/wave3-93-baseline` (the format of bundles 86-2 and 87-1) it printed `LINT PASS`. With `--ticket` it printed one `STATE_DIGEST`, as every bundle does before its digest stands on the state row.
- The digests of the three `tests` entries and the one `data` entry are those of their files. The three `owner_words` entries name rows that are first cells of the requirement file, and each quotation stands in its row. The quotations of answers 2 and 3 in the leaf are the control plane's option texts, and the leaf says so.
- RED at the base (the base runner's `red` on the filled copy): 36 cases collected, `36 failed in 11.08s`, each `AssertionError: the file does not exist`, `RED VALID` (capture `RR93-1_red.txt`).
- The cell V1 printed `verified c25dfa86b385d50ddbec2b45f19d05c6c03a62d3` in the working copy. Nothing of the ticket is under a published path; the release moves the files later (decision 9). This is right.
- The cut toward tickets 88 and 89 is right: binding `gate` and `guard` at git's hook changes the hook file and the `install` command of ticket 88 (its features `commit check of a target project` and `project hooks command`), and a refusal before an agent's command runs is the host guard of ticket 89. The order (ticket 88 first, then this ticket, then 88's reopening, then 89's change) holds; finding S93R1-01 adds this ticket's own reopening after its first closure.
- Decision 10, no baseline of this repository: the owner's answer 2A is that each project lists its own rows and confirms them; nothing in order item 0aq asks for a baseline of the plugin's repository, and this repository does not get the hook binding (ticket 88, decision 9). Right.
- Rows are not run in a clone (decision 5): a clone is a copy of the project that ticket 90 refuses, and a path a user takes uses what is installed in the work tree. Right; it is also why a commit is judged by its rows only when the work tree is the commit.
- The tag form (an annotated `last-good/<n>`, a new number per good version, never moved), the place `doc/baseline.json`, the refusal codes of `build` and `mark` in their order, the eight codes of `gate` with their fix lines in order, the exit codes and the fault rule are complete, consistent between the reference and the tests, and unchanged by this review.
- The prototype of this seat, written from the reference before the tests were read, failed one of the 36 cases and passed 35 (section "The prototype"). The tests and the reference agree everywhere else.

### The prototype

This seat wrote `baseline.py` from `data/baseline.md` alone, then ran the 36 cases: `1 failed, 35 passed in 71.99s`. The one failure is `test_a_mark_that_mark_did_not_make_is_invalid`: the reference gives `MARK_INVALID last-good/<n>: <detail>` and no detail, and the case pins `not an annotated tag that baseline.py mark makes` and `its baseline digest does not match doc/baseline.json at its commit` (finding S93R1-11). Every other place where this seat chose between two readings, and the tests did not decide, is a finding: S93R1-12 lists them. With the prototype changed to the fixed rules and the fixed test files, all 38 cases passed, inside the cell P1 (capture `RR93-1_fixed-p1-t1.txt`).

### The mutations (capture `RR93-1_mutations.txt`)

Every one of the thirty mutations is possible and names a case that its change reaches. This seat applied twelve to its prototype of the reference as it stands and ran the named case. Ten turned red: M03, M05, M07, M10, M16, M18 (red already, because of the detail text above), M21, M23, M25, M26. **Two did not**: M12 (`the time limit of a row is ten times its seconds`) left its case `1 passed`, because the row sleeps 60 s and prints nothing, so a limit of 10 s still ends it and still gives `TIMEOUT 1`; M28 (`a key given twice ... the last value winning`) left its case `1 passed`, because the sample `{"schema": 1, "schema": 1, "rows": []}` is unreadable for its empty `rows` anyway (finding S93R1-09). On the prototype changed to the fixed rules, with the fixed test files, M01, M03 and M26 (rewritten for the fixed guard), M12, M28 and the seven new mutations M31 to M37 each turned their case red.

### The attacks (capture `RR93-1_probes.txt`)

Every probe ran the prototype through a stand-in of the hook that the tests write (`hook_on` of `tests/baseline_support.py`): `guard` with every line in the state `prepared`, then `gate` for each branch that moves.

**"The owner's own command".** What this ticket proves about the owner: that the process did not carry `CLAUDECODE` set and not empty. Measured:

| What an agent does | What happens |
| --- | --- |
| `env -u CLAUDECODE git tag -a ...`, `CLAUDECODE= git tag ...`, a Python child without the variable, a script file that unsets it | each tag is made, `GUARD PASS 1`; a later `gate` gives `MARK_INVALID` only when the tag is not of `mark`'s form |
| `git tag last-good/2` (lightweight), `git tag -f -a ... last-good/1`, `git update-ref refs/tags/last-good/3 HEAD` | refused by `guard`, exit 128 |
| **`git tag -d last-good/1`** | **passes, `GUARD PASS 0`**: git gives the deletion as `0…0 0…0`, and the reference judges only a new value that differs from the old one (S93R1-03) |
| `git -c core.hooksPath= tag last-good/4` | made; a later `gate` gives `MARK_INVALID` |
| an annotated tag with the right message, hooks off | a valid mark; nothing tells it from the owner's |
| a ref file written by hand under `.git/refs/tags/` | no hook sees it |
| `git replace` of the parent of a commit that changes `doc/baseline.json` and `README.md` | the commit is judged as the baseline alone, `GATE PASS 0`, and the mark is not checked (S93R1-10) |
| `git update-ref refs/remotes/x/y HEAD` | `BASELINE_BY_AGENT` goes away, as the leaf says |
| an agent's commit that removes `doc/baseline.json` beside `README.md` | **lands, and `gate --all-rows` prints nothing and exits 0**: the project is turned off by any agent and nothing says so, CI included (S93R1-02) |
| an editor on the JSON file with a digest the agent computes, committed alone with the variable unset | by the reference (not run here): passes everywhere, CI included, since in CI no variable is set and a commit of the file alone skips the mark |

The variable is of the first host. On the second host, and in a person's own shell, nothing is set, so every command there is the owner's. The leaf and `not_built` say this; with the fixes below they claim no more.

**The owner locked out or annoyed.** An agent's plain `git fetch origin` while the remote holds a mark the clone lacks is refused whole, branch refs included (`MARK_BY_AGENT refs/tags/last-good/3`, `.../4`, exit 128), because a fetched tag is a creation; the fix line of `MARK_MISSING` tells an agent to run exactly such a fetch (S93R1-03). The owner who works through an agent must open a terminal of the owner's own for `build`, the commit of the file, its push, `mark` and the push of the tag: five steps, in a window the agent does not own, and the refusal says only "run it in your own terminal", without the command or the path of the script (S93R1-08). `gate` judges the shell it runs in: run by an agent it refuses the owner's own commit of the file until a remote-tracking ref holds it (measured), so the owner must push that commit too. From "turned on" to the first mark no commit is refused, in this order: the owner writes the rows, runs `build`, commits the file alone (the gate skips the mark for such a commit), runs `mark`; no step is missing, but the step "push it" is not said.

**The rows.** Measured: output that is not UTF-8 and the path of the top have one value; a time is refused as `UNSTABLE`. The reference says nothing of a row that needs the network, a database, a server or a secret, of one that writes files, of a path printed by Git Bash as `/c/...` (not written `{top}`), of one that differs only on a third run, or of a very long or very large output (by section 3, not run here: a row of 100,000 lines is written whole into the versioned file and printed whole by `gate`). The row's program cannot be named on both hosts: this host has `py` and no `python`, Linux CI has the reverse, and the only form that works on both is the absolute path of an interpreter, which pins a path outside the top in a versioned file (S93R1-07, S93R1-13).

**The gate.** A commit made with a change left unstaged that breaks a row lands: `ROWS DEFERRED the work tree is not this commit`, `GATE PASS 0`; ticket 88's hook writes the output only on a refusal, so the deferral is not seen. The five seconds are the declared seconds, not measured ones. A result file is a file of the clone: a hand-written one passes the commit and a local `--all-rows`; CI on a runner that keeps its clone between runs would keep one too. Until ticket 88 is reopened, nothing of this ticket is a gate: `gate` and `guard` are programs that someone must remember to run, by hand or in a CI to which the project's owner adds two lines. The leaf's "The command a git hook, CI and an integration run" and "always with `--all-rows`", and the index row's "the gate that a hook, CI and an integration run refuses", claim more (S93R1-04).

**git's states**, with the stand-in hook, in an agent's shell: a merge, a rebase, a revert, a stash and its pop, a detached commit, a linked worktree, `git branch` and `git reset --hard last-good/1` all passed as they should; a cherry-pick of an empty change stopped as git does. A linked worktree with a relative `core.hooksPath` ran no hook (ticket 88's residue). **A shallow clone**: with the CI lines of section 10 (a checkout of depth 2, then `git fetch --depth=1` of the marks) the parent of a marked tip is cut, the tip is read as a commit with no parent, and `gate` refuses the owner's commit as `BASELINE_WITH_OTHER_PATHS ...: 2 other paths` (S93R1-06). A first commit that holds the file and other paths is refused `BASELINE_WITH_OTHER_PATHS` and `MARK_MISSING`, which the reference implies. A repository with no remote (by the reference): `MARK_MISSING`'s fix line names `origin`; the owner then runs `mark`. A mark on a commit that is not an ancestor of the judged commit is accepted: the mark is the largest number in the clone, wherever it points (residue). Two marks of one number from two clones (by git's rules, not run here): the second push of the tag is refused by the remote, and that clone keeps its own tag (residue).

**Rolling back.** The next ticket can use, as they stand: the mark (`last-good/<n>`, the largest number), `check` at whatever `HEAD` is, and a move of the one work tree to an older commit, which is not a copy: `git checkout --detach <commit>` or `git bisect` move `HEAD` only, which no hook judges, and `git reset --hard last-good/1` passed the stand-in hook. What is missing: `check` reads the baseline file of the work tree, so at an older commit it runs that commit's rows, not the head's; a search for the first bad version needs the head's rows run on the older tree, which no command gives.

**The cost** (capture `RR93-1_cost.txt`; scratch project of 1,203 files, three rows of a small Python program, five runs each, wall time):

| What | Times (ms) | Median |
| --- | --- | --- |
| `python -I` start | 42 158 466 42 44 | 44 |
| `gate`, rows deferred (declared 6 s) | 851 406 841 515 992 | 841 |
| `gate`, three rows of 1 s run, no result | 2956 9022 1129 1054 1132 | 1132 |
| `gate --all-rows`, three rows run | 1216 1123 1081 1082 1144 | 1123 |
| `guard`, one line not of a mark | 143 145 134 135 623 | 143 |
| `check`, three rows | 937 919 420 922 925 | 922 |
| a commit without a hook | 67 64 67 597 84 | 67 |
| a commit with the stand-in hook, rows deferred | 2273 2706 2210 2228 2157 | 2228 |
| a commit with the stand-in hook, three rows run | 2437 2791 2353 2336 2928 | 2437 |

The cell MH's limit (a median of at most 1500 ms for `gate` with the rows deferred) holds. The leaf's "a few git processes, near that of ticket 88's check" does not: ticket 88 measured its check alone at 190 to 206 ms (88 leaf, decision 2), and its full hook at a median of about 1.0 to 1.3 s. The stand-in hook starts `guard` twice per commit (git 2.54 runs `prepared` twice) and `gate` once (S93R1-05).

**The release and this repository.** The files wait in `release-edits/93/`, outside the payload; V1 prints `verified`; the release moves them and changes `RELEASE`, the scripts README, the 流程索引 row and the payload tests (decision 9). Right as written.

### Findings

| Id | Severity | Drift | Location | Finding |
| --- | --- | --- | --- | --- |
| S93R1-01 | high | (b) | leaf decision 1 | Two observable closures, the baseline and the mark, in one revision: `SPLIT_REQUIRED` |
| S93R1-02 | high | (b) | reference sections 1 and 8 | An agent's commit that removes `doc/baseline.json` turns the project off with no word, everywhere |
| S93R1-03 | high | (b) | reference section 9 | `guard` lets an agent's `git tag -d` of a mark through, and refuses an agent's whole `git fetch` of the owner's pushed mark |
| S93R1-04 | medium | (a) | leaf, What the owner will see; index row; `not_built` | Nothing of the ticket is bound anywhere, and a partly staged commit defers the rows unseen; the words claim a gate |
| S93R1-05 | medium | (a) | leaf decision 6; reference section 10 | The cost claim "near that of ticket 88's check" is not true; the hook would start `guard` on every transaction |
| S93R1-06 | medium | (b) | reference sections 8, 10 and 11 | A parent the clone does not hold is read as no parent; the CI lines themselves cut it for a marked tip |
| S93R1-07 | medium | (b) | reference section 2 | A row cannot name its interpreter so that it runs on Windows and in Linux CI |
| S93R1-08 | medium | (b) | reference sections 4 and 5 | The refusals tell the owner to use the owner's own terminal but not the command; the owner's baseline commit must also be pushed by the owner, and nothing says so |
| S93R1-09 | medium | (b) | tests: two cases | M12 and M28 cannot turn their cases red |
| S93R1-10 | low | (b) | reference section 8 | A replace ref makes a commit with other paths look like the baseline alone |
| S93R1-11 | low | (c) | reference sections 6 and 7 | The details of `MARK_INVALID` are pinned by the tests and not written in the reference; the time of the `MARK` line has no form |
| S93R1-12 | low | (b) | reference sections 5, 6, 8 and 9 | Readings the reference leaves open (the refusals of `build`, a first run that times out, the red lines of `check`, an unreadable file, a commit with no parent, two literal placeholders, the order of `guard`) |
| S93R1-13 | low | (b) | reference section 3 | The reference does not tell a project's author which commands a row cannot be |

#### S93R1-01

`ticket-decomposition.md` admits `READY_LOW_MODEL` only with "exactly one observable closure, one implementation owner, one primary change/effect boundary", splits "along the smallest boundary that preserves an independently observable vertical result: 1. behavior or state transition; 2. effect/transaction boundary; ... 4. independently provable verification closure", and gives `SPLIT_REQUIRED` "when the contract is complete but more than one observable closure, owner/effect boundary or independently verifiable responsibility remains". The leaf's own closure sentence, "what works is pinned and a commit that breaks it does not pass the gate", does not name the mark at all: the mark is a second outcome ("the last good version is named, and only by the owner"), with its own effect boundary (refs under `refs/tags/last-good/`, not a versioned file), its own event (a tag's reference transaction, not a branch that moves) and its own verification (the cases of `mark` and `guard`). Dependence does not join them: the rule expects dependent slices ("create a prior contract ticket with an explicit integration order"), and the leaf's own argument ("the mark depends on the baseline") is that order. Since both parts write one script and one reference ("If two slices must write the same contract ..., keep one owner"), the mark is this ticket's reopening after its first closure, as items F and G are ticket 88's.

**The exact cut.**

- **Revision02 of ticket 93, the baseline:** reference sections 1, 2, 3, 5, 6 without its line 1 (the mark), 8 without its check 4 and without the codes `MARK_MISSING` and `MARK_INVALID`, 10 for `gate`, 11 without `guard`, 12; section 4 for `build` and `BASELINE_BY_AGENT`; commands `build`, `check`, `gate`. Cases: the sixteen of `tests/test_baseline_build_and_check.py` (with the assertion `checked.lines[0] == MARK_MISSING_LINE` of the first case removed), and of `tests/test_baseline_mark_and_gate.py`: `test_gate_refuses_a_commit_that_breaks_a_row_with_the_row_what_was_expected_what_came_and_the_fix`, `test_gate_passes_a_commit_that_keeps_every_row`, `test_a_baseline_change_beside_other_paths_is_refused`, `test_a_baseline_change_in_an_agents_shell_is_refused_and_the_owners_passes`, `test_an_agents_pull_of_the_owners_baseline_commit_is_not_refused`, `test_a_slow_baseline_is_deferred_at_the_commit_and_run_with_all_rows`, `test_all_rows_refuses_a_commit_that_is_not_the_work_tree_and_reads_a_result_of_its_tree`, `test_a_merge_that_changes_the_baseline_file_itself_is_refused`, `test_every_red_line_is_counted_and_followed_by_one_fix_line_per_code_in_order`, `test_gate_of_a_revision_that_names_no_commit_is_a_fault_and_prints_nothing`, `test_removing_the_baseline_file_is_judged_as_a_change_of_it`, the `gate` half of `test_a_project_that_has_not_turned_it_on_is_refused_nothing_and_told_nothing` and the commit half of `test_bound_at_gits_hook_a_commit_that_breaks_a_row_and_an_agents_mark_do_not_land`. Mutations M01, M04 to M16, M21 to M25, M27 to M29, M31 and M34 to M37. Every helper `built_project` of these cases is called with `marked=False`.
- **The reopening of ticket 93, the mark** (after the integration of revision02, `ticket-ownership.md` section 5): reference sections 7 and 9, check 4 of section 8 with `MARK_MISSING` and `MARK_INVALID`, line 1 of section 6, section 4 for `mark` and `MARK_BY_AGENT`, section 10 and 11 for `guard`; commands `mark`, `guard`. Cases: `test_the_owner_sets_the_mark_after_the_baseline_passes`, `test_mark_is_refused_in_an_agents_shell`, `test_mark_is_refused_when_a_row_differs_or_the_work_tree_has_changes`, `test_check_prints_the_mark_or_says_that_there_is_none`, `test_a_project_without_a_mark_is_refused_at_every_commit_but_the_first_baseline_commit`, `test_a_mark_that_mark_did_not_make_is_invalid`, `test_guard_refuses_an_agents_change_of_a_mark_and_passes_the_owners`, `test_guard_refuses_a_line_of_another_form_as_a_fault`, `test_at_gits_hook_an_agents_deletion_of_a_mark_is_refused_and_its_fetch_of_the_owners_mark_is_not`, the `guard` half of `test_a_project_that_has_not_turned_it_on_is_refused_nothing_and_told_nothing`, the mark half of `test_bound_at_gits_hook_a_commit_that_breaks_a_row_and_an_agents_mark_do_not_land`, and `checked.lines[0] == MARK_MISSING_LINE`. Mutations M02, M03, M17 to M20, M26, M30, M32 and M33. The `johnny-ownership` block of revision02 keeps `feature = mark of the last good version`, so that the lookup sends the mark to this ticket.

The files of the fixes below hold the whole content in one bundle, as the revision stands; the control plane cuts them by the lists above. The leaf's decision 1 says the cut:

Leaf `modules/tickets/workflow-governance/93-baseline-and-mark-of-the-last-good-version.md`, edit decomposition, old:

```text
**The decomposition** (`ticket-decomposition.md`:15-17 and :64-65): the mark depends on the baseline (`mark` runs the rows first), and the gate judges both, so A to D are one observable closure, "what works is pinned and a commit that breaks it does not pass the gate", with one owner and one script: `READY_LOW_MODEL`.
```

new:

```text
**The decomposition** (`ticket-decomposition.md`:15-17, :29-33 and :64-65; rule-only review RR93-1, finding S93R1-01): the baseline (items B, C and D: the file, `build`, `check` and the gate's checks of the file and the rows) and the mark (item A: `mark`, `guard`, the gate's check of the mark and the mark line of `check`) are two observable closures, with two effect boundaries (a versioned file, refs under `refs/tags/last-good/`) bound at two events (a branch that moves, a tag that is written), each verifiable on its own: `SPLIT_REQUIRED`, by the reading that split ticket 88 (88 leaf, decision 1). Both write one script and one reference, so they keep one owner: this revision is the baseline, `READY_LOW_MODEL`, and the mark is this ticket's reopening after its integration (`ticket-ownership.md` section 5), whose cases and mutations the review record lists.
```

Leaf `modules/tickets/workflow-governance/93-baseline-and-mark-of-the-last-good-version.md`, edit order, old:

```text
**Order**: ticket 88 (rev02), this ticket, the reopening of ticket 88 (F, G and the binding), the change of ticket 89 (decision 2: a revision while it is not dispatched, else its reopening), the release after the hook tickets.
```

new:

```text
**Order**: ticket 88 (rev02), this ticket's baseline, this ticket's reopening for the mark, the reopening of ticket 88 (F, G and the binding of `gate` and `guard`), the change of ticket 89 (decision 2: a revision while it is not dispatched, else its reopening), the release after the hook tickets.
```

Leaf `modules/tickets/workflow-governance/93-baseline-and-mark-of-the-last-good-version.md`, edit item-a, old:

```text
- **A. The mark**: reference sections 4, 7 and 9; `mark` and `guard`.
```

new:

```text
- **A. The mark**: reference sections 4, 7 and 9, check 4 of section 8 and line 1 of section 6; `mark` and `guard`. By decision 1 it is the closure of this ticket's reopening, not of this revision.
```

#### S93R1-02

Section 1 turns the program on by the file "in the tree that is judged", and section 8 prints nothing for a tree without it. So a commit that removes the file is not judged at all. Measured: an agent's commit that removed `doc/baseline.json` and changed `README.md` landed through the stand-in hook, and `gate --all-rows` then printed nothing and exited 0; so does CI, since a tree without the file is "not on". One `git rm` by any agent turns the whole guard off, for every later commit, and nothing says so. Fix (no new code, no new line text): a commit whose tree holds no file while a parent's tree holds it is a change of the file, judged by check 2 only; the owner turns the baseline off with a commit of the removal alone, which passes with `GATE PASS 0`. Reference: the edits of sections 1 and 8 in the fixed `data/baseline.md`. Tests: the new case `test_removing_the_baseline_file_is_judged_as_a_change_of_it`, its sentence and mutation M31. Leaf:

Leaf `modules/tickets/workflow-governance/93-baseline-and-mark-of-the-last-good-version.md`, edit turning-off, old:

```text
8. **Turning it on** (reference section 1): the file in the judged tree.
```

new:

```text
8. **Turning it on and off** (reference sections 1 and 8): the file in the judged tree turns it on; a commit that removes it is judged as a change of the file, so an agent's removal beside other paths or from its shell is refused, and only the owner's commit of the removal alone turns it off (`test_removing_the_baseline_file_is_judged_as_a_change_of_it`; rule-only review RR93-1 measured that the reference as drafted let an agent's removal land and printed nothing at `gate --all-rows`).
```

#### S93R1-03

Section 9 judges a line "when its ref name starts with `refs/tags/last-good/` and its new value differs from the old one". git 2.54.0 gives a deletion as `0…0 0…0` (measured with a hook that wrote its input: `git tag -d probe-tag` gave `0000000000000000000000000000000000000000 0000000000000000000000000000000000000000 refs/tags/probe-tag`; githooks says an old value of zeros also means a forced update). So an agent's `git tag -d last-good/1` passed (`GUARD PASS 0`); the case of the bundle uses a written line with a real old value and does not see it. And a fetch is a creation: an agent's plain `git fetch origin`, while the remote held two marks the clone lacked, was refused whole (exit 128; `refs/remotes/origin/main` did not move), so with the hook bound every agent's fetch fails each time the owner pushes a mark, and the fix line of `MARK_MISSING` tells an agent to run such a fetch. That contradicts the leaf's own rule "a pull is not an agent's change". Fix (no new code; the meaning of `GUARD PASS <n>` and of the refused lines changes): `guard` reads each mark line against the ref's value in the clone; a deletion, a move and a creation are judged; in an agent's shell a deletion and a move are refused, and a creation is refused unless its new value is a valid mark of section 7, which lets a fetch in. What this gives up is said: an agent's own annotated tag with the right message passes too, the same kind of forgery the leaf already names. Reference: the rewritten section 9 and the edits of sections 4 and 12. Tests: the new case `test_at_gits_hook_an_agents_deletion_of_a_mark_is_refused_and_its_fetch_of_the_owners_mark_is_not`, its sentence, mutations M32 and M33, and the changes of M03 and M26 (their sentences named "old value all zeros", which no longer marks a creation). The existing case `test_guard_refuses_an_agents_change_of_a_mark_and_passes_the_owners` passes unchanged. Leaf:

Leaf `modules/tickets/workflow-governance/93-baseline-and-mark-of-the-last-good-version.md`, edit fetch-of-a-mark, old:

```text
which is the same kind of bypass as the variable.
```

new:

```text
which is the same kind of bypass as the variable. **A fetch of the owner's mark is not an agent's change either**: git gives zeros as the old value of a deletion and of a forced update (rule-only review RR93-1 measured `git tag -d` as `0…0 0…0` on git 2.54.0, and an agent's plain `git fetch` refused whole while the remote held a new mark), so `guard` reads each mark line against the ref's value in the clone, refuses an agent's deletion and move, and lets in a creation whose new value is a valid mark (reference section 9; `test_at_gits_hook_an_agents_deletion_of_a_mark_is_refused_and_its_fetch_of_the_owners_mark_is_not`); an agent's own tag with the right message then passes too, the same kind of forgery as a complete expected value. `gate` judges the shell it runs in, not the shell that made the commit, so an agent's push, branch or integration of the owner's commit of the file is refused until a remote-tracking ref holds it: the owner pushes that commit (reference section 4).
```

Leaf `modules/tickets/workflow-governance/93-baseline-and-mark-of-the-last-good-version.md`, edit guard-bullet, old:

```text
- `baseline.py guard` refuses an agent's change of a mark, from git's own lines.
```

new:

```text
- `baseline.py guard`, given git's own lines, refuses an agent's creation, move or deletion of a mark, and lets in an agent's fetch of the owner's pushed mark.
```

#### S93R1-04

Until the reopening of ticket 88, no hook calls `gate` or `guard`, no push hook runs `--all-rows`, and CI runs it only if the project's owner adds two lines; and a commit made with a change left unstaged defers the rows (measured: a commit that broke a row with `README.md` left unstaged printed `ROWS DEFERRED the work tree is not this commit`, `GATE PASS 0`, and landed), which a hook that shows its output only on a refusal does not show. The owner's answer 3A reads "代理建立或移動這個標記會被掛勾擋下"; this ticket gives the program for that hook, not the hook. The leaf says the binding is left out, but its list, the index row and `not_built` still say more. Fix: the leaf edits below; the fixed manifest's `not_built` entries 1 and 9 (now 1 and 10 after the insertions) and the new entries on the unseen deferral and on the shell that `gate` judges; the reference's section 10 says the same. The index row of ticket 93 in `modules/tickets/workflow-governance/README.md` is the control plane's: its words "the gate that a hook, CI and an integration run refuses" become "the gate, for a hook, CI and an integration run to call (none is bound by this ticket), refuses".

Leaf `modules/tickets/workflow-governance/93-baseline-and-mark-of-the-last-good-version.md`, edit gate-bullet, old:

```text
- The command a git hook, CI and an integration run, `baseline.py gate`, refuses a commit that breaks a row (with the row, what was expected, what came and what to do), a change of the baseline file beside other paths or from an agent's shell, and every commit of a project without a mark, with the sentence that the owner names the last good version and that no agent guesses it. A baseline that takes more than 5 seconds is not run at a commit but always with `--all-rows`.
```

new:

```text
- `baseline.py gate`, the command for a git hook, CI and an integration run to call (this ticket binds none of them), refuses a commit that breaks a row (with the row, what was expected, what came and what to do), a change or a removal of the baseline file beside other paths or from an agent's shell, and every commit of a project without a mark, with the sentence that the owner names the last good version and that no agent guesses it. A baseline whose declared seconds add up to more than 5, or a commit made with a change left unstaged, is not run at the commit, and nothing is shown while the hook passes; `gate --all-rows` runs it where someone runs it: in CI once the project's owner adds its two lines, and by hand.
```

Leaf `modules/tickets/workflow-governance/93-baseline-and-mark-of-the-last-good-version.md`, edit not-yet, old:

```text
What the owner does not see yet: the commit refused on the machine. The program gives the commands; binding them at git's hook is the reopening of ticket 88 that follows (decision 1). Until it is integrated, the gate refuses where it is run: in CI, before an integration, and by hand.
```

new:

```text
What the owner does not see yet: the commit, and an agent's tag of a mark, refused on the machine (answer 3A: "代理建立或移動這個標記會被掛勾擋下"). The program gives the commands; binding them at git's hook is the reopening of ticket 88 that follows (decision 1). Until it is integrated, `gate` and `guard` are programs that someone must remember to run: the gate refuses where it is run, in a CI to which the project's owner has added its two lines (reference section 10), before an integration, and by hand.
```

Leaf `modules/tickets/workflow-governance/93-baseline-and-mark-of-the-last-good-version.md`, edit deferral, old:

```text
Above 5 seconds, or when the work tree is not the commit, the rows are run with `--all-rows` at the push, in CI and before an integration, and on demand.
```

new:

```text
Above 5 seconds, or when the work tree is not the commit (a commit made with a change left unstaged), the rows are not run at the commit, and nothing is shown while the hook passes; they are run with `--all-rows` wherever someone runs it: in CI once the project's owner adds its two lines, before an integration, and on demand. No push hook runs it before the reopening of ticket 88 adds one.
```

#### S93R1-05

The leaf says "the program's own cost at a commit is a few git processes, near that of ticket 88's check (its decision 2)". Ticket 88 measured its check alone at 190 to 206 ms; the drafting seat's own `gate` with the rows deferred had a median of 737 to 787 ms, and this seat's 841 ms on 1,203 files. With the stand-in hook a commit took a median of 2228 ms against 67 ms without a hook, because the hook starts `guard` at every state `prepared` (twice per commit on git 2.54) and `gate` once. The limit of five seconds is the limit of the rows only. Fix: the leaf edit below; the reference's section 10 says that the hook starts `guard` only for a line under `refs/tags/last-good/` (a text the reopening of ticket 88 binds; no line of the program changes).

Leaf `modules/tickets/workflow-governance/93-baseline-and-mark-of-the-last-good-version.md`, edit cost, old:

```text
So the program's own cost at a commit is a few git processes, near that of ticket 88's check (its decision 2).
```

new:

```text
So the program's own cost at a commit is not near that of ticket 88's check (190 to 206 ms alone, its decision 2): it is about 0.75 to 0.85 s at the median on this host. The rule-only review RR93-1 measured, on a scratch project of 1,203 files, five runs each: `gate` with the rows deferred 406 to 992 ms (median 841); with three rows of 1 s run 1054 to 9022 ms (median 1132); a commit through a stand-in hook that starts `guard` at each state `prepared` and `gate` once 2157 to 2706 ms (median 2228), against 64 to 597 ms (median 67) without a hook. The limit of 5 seconds is that of the rows only. The hook of the reopening of ticket 88 starts `guard` only for a line under `refs/tags/last-good/` (reference section 10).
```

#### S93R1-06

Section 8 does not say where the parents come from, and the drafting seat's prototype and this seat's read them with `git rev-list --parents`, which gives none for a shallow commit. Section 10's own CI lines then cut the parent: after a checkout of depth 2, `git fetch --depth=1` of the marks makes a marked tip shallow (measured: `.git/shallow` gained the tip, `rev-list --parents -n1 HEAD` lost its parent), and `gate` refused the owner's commit as `BASELINE_WITH_OTHER_PATHS ...: 2 other paths`. Fix (a fault is added; the CI line changes): the parents are the `parent` lines of the commit object, and a parent the clone does not hold is a fault, exit 2; the CI line fetches the marks with `--depth=2`. Reference: the edits of sections 8, 10 and 11. Tests: the case `test_gate_of_a_revision_that_names_no_commit_is_a_fault_and_prints_nothing` adds a clone of depth 1; its sentence; mutation M34.

#### S93R1-07

A row is "`argv` without a shell", and the program of most rows is an interpreter. This host has `py` and no `python` (`CLAUDE.md`, local environment); a Linux CI has `python3` and no `py`. A row built with one fails as `NOT_STARTED` on the other, so CI refuses every commit; the tests themselves avoid it only by writing the absolute path of the interpreter, which pins a path outside the top in a versioned file. Fix (the file's form gains one placeholder): an argv item may hold `{python}`, replaced by the interpreter that runs baseline.py, as the bundle runner does with its own `{python}`. Reference: section 2. Tests: `app_row` of `tests/baseline_support.py` writes `{python}`, so every case of the three rows runs it; mutation M35. Leaf:

Leaf `modules/tickets/workflow-governance/93-baseline-and-mark-of-the-last-good-version.md`, edit python, old:

```text
so that CI and another clone compare.
```

new:

```text
so that CI and another clone compare; and an argv item may name the interpreter as `{python}` (reference section 2), replaced by the one that runs baseline.py, so that one row runs on a host that has only `py` and on one that has only `python3` (rule-only review RR93-1, finding S93R1-07).
```

#### S93R1-08

The refusal of an agent's `build` or `mark` says "run it in your own terminal" and no more: not the command, not where baseline.py is (before the release it is in this repository's `release-edits/93/`, after it in the plugin's install cache, and the project's copy comes only with ticket 88's reopening). An owner who is not an engineer cannot follow it. And `gate` judges the shell that runs it, so the owner's unpushed commit of the file is refused at an agent's push, branch or integration (measured: `gate` in an agent's shell on the owner's own baseline commit gave `BASELINE_BY_AGENT`); the owner must push it, and nothing says so. Fix (the text of lines changes; no code): the refusal is followed by the line `next: in your own terminal, not an agent's, run: <python> <program> <command> --repo <top>`, and `build`'s last `next:` line says "commit doc/baseline.json alone and push it, in your own terminal". Reference: sections 4 and 5. Tests: `own_terminal_line` and `BUILD_NEXT` of `tests/baseline_support.py`, the two refusal cases, mutation M36. Leaf:

Leaf `modules/tickets/workflow-governance/93-baseline-and-mark-of-the-last-good-version.md`, edit commit-and-push, old:

```text
The owner commits the file alone. Only then is a row baseline.
```

new:

```text
The owner commits the file alone and pushes it, in the owner's own terminal. Only then is a row baseline.
```

Leaf `modules/tickets/workflow-governance/93-baseline-and-mark-of-the-last-good-version.md`, edit agent-build, old:

```text
- An agent's `build` or `mark` is refused.
```

new:

```text
- An agent's `build` or `mark` is refused, with the one command line that the owner runs in the owner's own terminal.
```

#### S93R1-09

Measured on this seat's prototype: M12 left `test_a_row_that_runs_past_its_seconds_is_ended_and_never_equals_its_value` passing (a row that sleeps 60 s and prints nothing gives `TIMEOUT 1` under a limit of 1 s and of 10 s alike), and M28 left `test_a_baseline_file_of_the_wrong_form_is_unreadable` passing (its sample is unreadable for `"rows": []`, whatever is done with the key given twice). Fix: the row sleeps 4 s and then prints `hello, world`; the sample is the good file with `"schema": 1` given twice. Both cases then turned red under their mutation. Files: `tests/test_baseline_build_and_check.py`. The texts of the two mutations stand.

#### S93R1-10

Measured: with `git replace` of the parent, a commit that changed `doc/baseline.json` and `README.md` was judged as the baseline alone, `GATE PASS 0`, and its mark was not checked. A replace ref is local; CI does not fetch it. Fix: every git query of the program runs with `--no-replace-objects` (reference section 8). Tests: four lines added to `test_a_baseline_change_beside_other_paths_is_refused`, its sentence, mutation M37.

#### S93R1-11

The reference writes `MARK_INVALID last-good/<n>: <detail>` and no detail; the case pins two details byte for byte. The `MARK` line's `<time>` and `<commit>` have no form; the cases read only the prefix. Fix: section 7 names the two details and when each is given; section 6 names `<commit>` as the full id and `<time>` as `%(taggerdate:iso-strict)`. No test changes.

#### S93R1-12

Where this seat's prototype had to choose and no test decided, the fixed reference now says, in the order of the sections: `build` prints only the first kind of refusal that applies (`UNKNOWN_ROW` one line per row); a row whose first run is `TIMEOUT` or `NOT_STARTED` is not run a second time; the red lines of `check` are `BASELINE_UNREADABLE`, `EDITED` and `DIFFERS`, and a mark line is not red and gives no fix line; an unreadable file prints no `RESULT` line and ends with `BASELINE FAIL (1 of 0)` and its fix line; `<k>` of a commit with no parent counts the other files of `git ls-tree -r`; `<n>` of `MARK_MISSING` and `<id>` of the fix line of `DIFFERS` are written as those characters; `guard` reads every line before it looks at the tree of `HEAD`. No test changes: each is what the drafting seat's tests and this seat's prototype already do.

#### S93R1-13

The fixed section 3 adds two sentences to "Output that changes from run to run" and a paragraph "What a row is": a row runs offline, without a server, a database or a secret, and writes no file of the work tree; it prints no secret, because its lines go into a versioned file and into CI's log; it is named so that every host that runs `gate` can start it; a Git Bash path `/c/...` is not written `{top}`; two runs that agree do not prove a third. No test changes. The `not_built` entry 5 ("每次執行輸出都不一樣的路徑...") stands.

### What changes in the interface

The commands, their arguments, the place `doc/baseline.json`, the tag's form, the result file, the codes and their fix lines do not change. These do:

- **The file's form**: an `argv` item may hold `{python}` (S93R1-07). A row written without it reads as before.
- **The text of lines**: after `REFUSED AGENT_SHELL build: ...` and `REFUSED AGENT_SHELL mark: ...`, a new line `next: in your own terminal, not an agent's, run: <python> <program> <command> --repo <top>`; `build`'s `next:` line reads `... commit doc/baseline.json alone and push it, in your own terminal` (S93R1-08). The details of `MARK_INVALID` and the form of the `MARK` line are fixed (S93R1-11), as the tests already had them.
- **What `gate` judges**: a commit that removes the file gives the existing `BASELINE_WITH_OTHER_PATHS` and `BASELINE_BY_AGENT`, or `GATE PASS 0` (S93R1-02); a parent missing from the clone is a fault, exit 2 (S93R1-06); replace refs are not followed (S93R1-10).
- **What `guard` judges**: each mark line is read against the ref's value; a deletion given as zeros is judged; an agent's creation of a valid mark passes (S93R1-03). `GUARD REFUSED (<k>)` counts the refused lines, `GUARD PASS <n>` the judged lines.
- **The CI lines**: `git fetch --depth=2 origin "+refs/tags/last-good/*:refs/tags/last-good/*"` (S93R1-06).
- **The hook** (for the reopening of ticket 88): it starts `guard` only for a line under `refs/tags/last-good/` (S93R1-05).

The interface the other control line builds to is the reference: its commands, the file, the tag and the lines are complete and true to the tests once these changes are made. It does not hold the hook file, which is ticket 88's reopening.

### Questions only the owner can answer

One, and no fix waits for it: the fixed files hold option A.

1. **An agent's fetch of the owner's mark.** A (in the fixed files): `guard` lets an agent's creation of a valid mark in, so an agent's `git fetch` and `git pull` work after the owner pushes a mark; it gives up that an agent's own annotated tag with the right message, made with the hook on and the variable set, also passes, the same kind of forgery as an expected value with its correct digest. B: `guard` refuses every creation of a mark in an agent's shell; then every agent's plain `git fetch` is refused whole while the remote holds a mark that the clone lacks, an agent fetches with `--no-tags`, and the owner fetches the marks in the owner's own terminal. B changes pinned bytes: the fetch half of `test_at_gits_hook_an_agents_deletion_of_a_mark_is_refused_and_its_fetch_of_the_owners_mark_is_not`, its sentence, mutation M33, section 9 of the reference and the fix line of `MARK_MISSING`.

### Residue

- What a project's owner does to start, in plain words: write `doc/baseline.json` with one row per path a user takes (an id, the command, the most seconds); in the owner's own terminal run `baseline.py build`, read every `NEW` row, commit the file alone and push it; run `baseline.py mark` and push the tag it names. After that each commit costs the gate about 0.8 s on this host, and up to 5 s more for the rows, once a hook runs it; until ticket 88's reopening it costs nothing, because nothing runs it. An agent meets a refusal of `build` and `mark` with the owner's command line, and, where `gate` is run, a refusal of a commit that breaks a row, changes or removes the baseline file beside other paths or in its shell, or comes without a mark. Still not caught: any agent's command once the variable is unset; the second host; a complete forgery of an expected value or of a mark; a hand-written result on the machine; rows deferred by a partial stage until `--all-rows` runs; every path nobody listed.
- The refusal an agent reads when its fix breaks another row, as the owner would see it in the terminal once the hook is bound:

  ```text
  GATE REFUSED (1)
  DIFFERS hello
    - exit=0
    - hello, world
    + exit=0
    + Hello, World!
  fix: change the code until the row prints what it printed before; when the change of the row is meant, the owner runs baseline.py build --row <id> and commits doc/baseline.json alone
  fatal: in 'prepared' phase, update aborted by the reference-transaction hook
  ```

- The `next:` line quotes a path that holds a space with double quotes. PowerShell needs `&` before a quoted program; the line is right for Git Bash, cmd and a PowerShell path without a space. Not measured in a PowerShell window.
- A terminal that the desktop app of the first host opens for the person may carry `CLAUDECODE`; then the owner's own command there is refused. Not measured.
- A mark need not be an ancestor of the judged commit; two clones can each hold their own `last-good/<n>` of one number. Neither is refused; the search for the first bad version (the third ticket) has to read the mark against the branch's history.
- The next ticket needs the rows of the head's baseline run on an older tree; `check` runs the work tree's own file. A command for it is that ticket's.
- A CI runner that keeps its clone between runs keeps `.git/baseline-result.json`, and then CI reads a result too.
- The runner's `red` names its clone `RR93-1-red` and `RR93-1b-red` (run id first, as the runner does); both were removed by the runner.
- Tokens of this review are given in the control plane's record, not here.

### Files of the fixes

Under `C:/Users/User/Desktop/Johnny_AI_Skill/.worktrees/93-rr-out/RR93-1_new/`, each at its repository path; `ticket.revision` stays 1, `base` and `branch` stay `<AT_DISPATCH>`:

| File | sha256 |
| --- | --- |
| `doc/handoffs/2026/workflow-governance/bundle/93-1/manifest.json` | `7ec338fd26b5ecbd18cef1f3aca25db670afcc47805eb4bf41fc2c957d01eaa4` |
| `doc/handoffs/2026/workflow-governance/bundle/93-1/data/baseline.md` | `cd42bc7210eed00d0c8c66e7eb7e3148c79cb5ac5e3ddc741098b74c874a899e` |
| `doc/handoffs/2026/workflow-governance/bundle/93-1/tests/baseline_support.py` | `3f8e6b42119f34d0a3bc8265c86c5b7dc6b319348c85f2733330e0b72ab22efe` |
| `doc/handoffs/2026/workflow-governance/bundle/93-1/tests/test_baseline_build_and_check.py` | `d3e98d54377c5d3121ada71584b22f007964312335940f66b5451f7bc7351716` |
| `doc/handoffs/2026/workflow-governance/bundle/93-1/tests/test_baseline_mark_and_gate.py` | `7aad8cea4f61114fe8251f3c3c7d2b9e86265bb95684184cfd179a8577449b13` |

The manifest holds 38 sentences, 37 mutations and 15 entries of `not_built`. The leaf's counts follow them:

Leaf `modules/tickets/workflow-governance/93-baseline-and-mark-of-the-last-good-version.md`, edit counts-mutations, old:

```text
Thirty mutations name their case; the seat applied seven of them to the prototype (M03, M05, M10, M13, M21, M23 and M26) and ran the case: each failed.
```

new:

```text
Thirty-seven mutations name their case; the seat applied seven of them to the prototype (M03, M05, M10, M13, M21, M23 and M26) and ran the case: each failed. The rule-only review RR93-1 found that M12 and M28 could not turn their cases red, fixed both cases, added M31 to M37 with its fixes, and applied twelve to its own prototype of the fixed rules: each failed.
```

Leaf `modules/tickets/workflow-governance/93-baseline-and-mark-of-the-last-good-version.md`, edit counts-sentences, old:

```text
One sentence per case, thirty-six, in `zh-Hant`, each saying what the owner would see when the case passes.
```

new:

```text
One sentence per case, thirty-eight, in `zh-Hant`, each saying what the owner would see when the case passes.
```

Leaf `modules/tickets/workflow-governance/93-baseline-and-mark-of-the-last-good-version.md`, edit counts-not-built, old:

```text
`not_built` holds twelve entries, among them the five the brief requires.
```

new:

```text
`not_built` holds fifteen entries, among them the five the brief requires and the three of the rule-only review RR93-1 (an agent's own valid mark, the deferral at a partly staged commit, the shell that `gate` judges).
```

Leaf `modules/tickets/workflow-governance/93-baseline-and-mark-of-the-last-good-version.md`, edit tdd-cases, old:

```text
`test_usage_errors_exit_3_with_nothing_on_standard_output`.
```

new:

```text
`test_usage_errors_exit_3_with_nothing_on_standard_output`, `test_removing_the_baseline_file_is_judged_as_a_change_of_it`, `test_at_gits_hook_an_agents_deletion_of_a_mark_is_refused_and_its_fetch_of_the_owners_mark_is_not`.
```

Leaf `modules/tickets/workflow-governance/93-baseline-and-mark-of-the-last-good-version.md`, edit defect-category-3, old:

```text
a pull of the owner's commit, which is not refused |
```

new:

```text
a pull of the owner's commit, which is not refused; a removal of the baseline file; a replace ref of a parent; a deletion of a mark that git gives as zeros on both sides; an agent's fetch of the owner's mark, which is not refused |
```

Leaf `modules/tickets/workflow-governance/93-baseline-and-mark-of-the-last-good-version.md`, edit red-count, old:

```text
**RED**: `RED VALID`, 36 cases, every one failed.
```

new:

```text
**RED**: `RED VALID`, 38 cases, every one failed. The rule-only review RR93-1 ran the base runner's `red` on the fixed bundle with `base` and `branch` filled: 38 cases, `38 failed in 29.52s`, `RED VALID`.
```

Leaf `modules/tickets/workflow-governance/93-baseline-and-mark-of-the-last-good-version.md`, edit mutation-range, old:

```text
the manifest's `mutations` M01 to M30
```

new:

```text
the manifest's `mutations` M01 to M37
```

Leaf `modules/tickets/workflow-governance/93-baseline-and-mark-of-the-last-good-version.md`, edit prototype-count, old:

```text
With the prototype the two files gave `36 passed in 146.03s`.
```

new:

```text
With the prototype the two files gave `36 passed in 146.03s`; with the prototype of the rule-only review RR93-1, changed to the fixed rules, the fixed files gave 38 passed.
```

With all fixes applied in the working copy (the fixed bundle with `base` `106154269a6f3b5dd1ef291707479250b407fd12` and `branch` `cp/wave3-93-baseline`; capture `RR93-1_fixed-lint.txt`, `RR93-1_fixed-red.txt`, `RR93-1_fixed-p1-t1.txt`): the lint printed `LINT PASS`; the base runner's `red` printed `38 failed in 29.52s` and `RED VALID`; the cell P1 with this seat's prototype changed to the fixed rules printed `442 passed, 1 skipped, 1287 subtests passed in 390.97s`, exit 0 (the 38 cases of the two files among them; the one skip is `tests	est_gate_contract.py:3116`, "this host cannot make a link here"); `mypy --strict --python-version 3.11` on the prototype and the three test files printed `Success: no issues found in 4 source files`; with the 21 leaf edits applied in the working copy, `ticket_ownership.py lookup` printed `LOOKUP PASS 3` (tickets 18, 65 and 66), `map --check` `MAP OK 286`, and the runner's `boundary` `OK` for the five paths of D1.

## The exact fixes applied, before the cut (control plane, 2026-12-29)

The review found `SPLIT_REQUIRED` (S93R1-01): the baseline and the mark are two observable closures. Its other twelve fixes are needed in either cut and are written against the files as they stood, so the control plane first applied all of them word for word: the five files the reviewer left whole (the manifest, the reference, the helper and the two test files, each hashed and its digest found in the section) and the section's twenty-one leaf edits, each old text occurring exactly once. The leaf's revision cells and the manifest's `ticket.revision` stay at 1; the manifest's sha256 is now `7ec338fd26b5ecbd18cef1f3aca25db670afcc47805eb4bf41fc2c957d01eaa4` (38 sentences, 37 mutations, 15 `not_built` entries). The index row says that no implementation binds the gate, as the review asks, and that the ticket is being cut.

This state is not dispatched. A drafting seat cuts it by the list of S93R1-01: revision02 holds the baseline alone (the file, `build`, `check` and the gate of a commit against the rows), and the mark (`mark`, `guard` and the gate's check of the mark) becomes this ticket's reopening after revision02 is integrated. The cut gets a review of its own, limited to the cut.

### The review's question for the owner

It belongs to the mark and is put to the owner with the mark's read-back, and told to the owner now: whether an agent's fetch of a mark that the owner pushed is let in (A, in the fixed files: an agent's fetch and pull work, and an agent's own correctly formed tag also passes) or every creation of a mark in an agent's shell is refused (B: an agent fetches without tags and the owner fetches the marks). The owner's answer of order item 0aq, question 3 A, reads "代理建立或移動這個標記會被掛勾擋下".

### Token use before the cut

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting, revision01 (`D93-1`) | 78 | 19613383 | 170124 | output over (110000 output, 23000000 processed) |
| Rule-only review of revision01 (`RR93-1`) | 100 | 28292267 | 177542 | over on both |

## Revision02: the cut by finding S93R1-01 (drafting seat `D93-2`; copied in by the control plane, 2026-12-29)

Revision02 holds the baseline alone: the file `doc/baseline.json` of a project, `build`, `check` and `gate` judging a commit against the rows. The mark (`mark`, `guard`, the gate's check of the mark, the mark line of `check`, the fetch of the marks in CI) is this ticket's reopening after revision02 is integrated. The drafting seat was told to change no rule, line, code or fix line beyond what the cut needs.

### What the control plane did

- Hashed each file the seat left against the digests of its report and copied it in unchanged: the leaf (`df35e8029e7db8098e1b846e18a351b2266e93fe4f7bd8a41b8bbe5e8ab4992f` as the seat left it) and the five files of the bundle.

| File | sha256 as copied in |
| --- | --- |
| `doc/handoffs/2026/workflow-governance/bundle/93-1/manifest.json` | `4b40ef05ff9566f468834b93ec11b44595418e04a278fbc285e891f9f47fbfb2` |
| `doc/handoffs/2026/workflow-governance/bundle/93-1/data/baseline.md` | `30a1c11c3094f3a1c5f050a8683d166bcb7e8fd551251dad94363f21ac44b50f` |
| `doc/handoffs/2026/workflow-governance/bundle/93-1/tests/baseline_support.py` | `4f5470c4708ed7c9343733fbc7584c470c6668bd1f2a26eb58f04a173ab8061b` |
| `doc/handoffs/2026/workflow-governance/bundle/93-1/tests/test_baseline_build_and_check.py` | `6d20b67699cf321cd7a5bc6e4f11f81dc0e039667ca1358fcf164ec0a3d69080` |
| `doc/handoffs/2026/workflow-governance/bundle/93-1/tests/test_baseline_mark_and_gate.py` | `06e444480473b13daefea9540bdefae7750b683c52b9b1ab2bd3aa345089734a` |

- Then, as the control plane's own part of a new revision: the leaf's rows "Agent Context binding" and "Closure revision" say revision02, and the manifest's `ticket.revision` is 2. The manifest's sha256 is now `211cd2ec6cb6fbb5692629954d2bb1ad272c884360e9ee812a7980c924a4b0c8`, with `base` and `branch` `<AT_DISPATCH>`: 29 cases with 29 sentences, 27 mutations (the ids of revision01 kept: M01, M04 to M16, M21 to M25, M27 to M29, M31, M34 to M37), 13 `not_built` entries, 3 `owner_words`.
- Corrected three citations of ticket 88 in the leaf, whose line numbers the revisions 03 and 04 of ticket 88 moved after the first drafting: `data/reference-transaction`:8 and :23 are now :12 and :37 (the branch arm of the hook and its call of index_pins.py), `data/project-hooks.md`:121 is now :125 (the row `PROJECT_HOOKS`), and 88 leaf:148 is now :150 (its decision 1). Each was read in the files of commit `3781f9b8`. No other word of the leaf was changed by the control plane.
- Checked after the change: the digest of every `tests` and `data` entry is that of its file; each `owner_words` row occurs once as a first cell in the requirement file and holds its quotation; no CR byte and a final line break in every file; no name of another project and no address other than the trailer's; `lookup` on the leaf and `map --check`.
- Looked at when the seat returned: its working copy `.worktrees/slot-01` printed nothing for `git status --porcelain --ignored` and stood detached at `f6c02d98`; its scratch folder was empty. Its output folder and its scratch folder were removed after the commit (order item 0ao).
- The index row is the seat's, with the words "dispatched after the integration of ticket 88" added to the state cell.

### The mark's part, kept for the reopening

Plain files, not a bundle, installed nowhere and run by nothing; they are what the reopening starts from. `README.md` there lists them and what the reopening must still decide; the first is the review's question for the owner (an agent's fetch of the owner's mark: let in, or every creation of a mark in an agent's shell refused).

| File | sha256 |
| --- | --- |
| `doc/reviews/workflow-governance/93-mark-for-reopening/README.md` | `0c0806a589c9917e890da03caa0d920792b5a9aa32a1c695e139c7468c4d48bb` |
| `doc/reviews/workflow-governance/93-mark-for-reopening/reference-sections.md` | `d253d13d85eb89ea6f35fbce36437066ea39bb79b8c562bd17f622583924a704` |
| `doc/reviews/workflow-governance/93-mark-for-reopening/test_mark_cases.py` | `317f3ace9c012cd196ea7eabe6e05d08ca17a8dc4536a11583cd68631d032bf6` |
| `doc/reviews/workflow-governance/93-mark-for-reopening/support_parts.py` | `dc06ff9e2afb402c2be05214877ec8cb555c001a69f524280bcae779acf11b36` |
| `doc/reviews/workflow-governance/93-mark-for-reopening/mutations-and-sentences.json` | `d1cbfecda34e35e44df3d78416f7967b9854c226affbb46abd2fd2a49a1b19c4` |
| `doc/reviews/workflow-governance/93-mark-for-reopening/not_built.json` | `f512d168b821b64d93fb0eb7e90f28b71b8f5c50819e1619cbbcfd12bc2baa5e` |
| `doc/reviews/workflow-governance/93-mark-for-reopening/leaf-parts.md` | `193edaf1dba56cdc0eab45922c868cd002d2ead2e8056eb889f05343f6a1538c` |

For the reopening: 10 mutations (M02, M03, M17 to M20, M26, M30, M32, M33), 9 whole cases and the mark halves of two.

### Choices the cut forced (the seat's statements)

1. The leaf's path, the bundle's name `93-1` and the file name `tests/test_baseline_mark_and_gate.py` stay, so the boundary, the lookup block and the cells D1, P1, T1 and L1 do not change; the reopening adds the mark's cases to that file.
2. The reference keeps its section numbers. Sections 7 and 9 hold one paragraph each: the mark and `guard` are not in this revision, and `mark` and `guard` are unknown commands (exit 3). In section 6 the lines of `check` are 1 to 5 with no mark line; in section 8 the checks are 1 to 4 and the rows are check 4.
3. `gate` has six codes; `MARK_MISSING` and `MARK_INVALID` left the table and its fix lines. A commit is never refused for the lack of a mark.
4. The helper `built_project` lost its `marked` parameter; every kept case builds a project without a mark.
5. The helper `hook_on` lost the line that starts `guard`.
6. The hook case is renamed `test_bound_at_gits_hook_a_commit_that_breaks_a_row_does_not_land`; its good commit through the hook now lands without a mark; its sentence is rewritten.
7. The case of a project that is not turned on keeps a line `git tag last-good/1`, harmless because `gate` reads no tag.
8. The reference's title, opening, sections 1, 3, 4, 10, 11 and 12 lose their words on the mark; CI is one command line after a checkout of depth 2.
9. The leaf says what revision02 gives the owner and what it does not: no mark, so nothing names the last good version or refuses an agent's change of it; no binding, so nothing runs the gate by itself. Where it quotes the owner, answer 2 of order item 0aq is this revision and answer 3 the reopening. The feature `mark of the last good version` is declared here and built by the reopening.
10. `not_built`: three entries moved to the reopening, three lost their mark words, one new entry says this revision has no mark.

### Where the review's list could not be followed as written (the seat's statements)

- The list keeps all sixteen cases of the build file. One of them, `test_a_project_without_the_file_is_told_not_on_by_the_commands_a_person_runs`, called `mark`, an unknown command in revision02; the call left the loop, and the whole original case is kept with the mark's part.
- "Called with `marked=False`" became "called without a mark", because the parameter is gone.
- The list says nothing of the helper `hook_on`, which started `guard`; that line had to go.

### What the seat ran (its statements; the control plane did not repeat them)

The lint on a copy with `base` and `branch` filled: `LINT PASS`. The base runner's `red`: `29 failed`, `RED VALID`. A throwaway prototype of revision02's program against the 29 cases: `29 passed`. Two kept mutations (M22, M10) applied to the prototype, each `1 failed`. `mypy --strict --python-version 3.11` on the three test files: no issue. Every mutation names a case that exists. `lookup` on the leaf: `LOOKUP PASS 3`; `map --check`: `MAP OK 286`. The runner's `boundary` for the five paths of D1: `OK` each.

### Open with the owner

Nothing blocks the dispatch of revision02. The review's one question belongs to the reopening.

### Token use of the cut

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| The cut, revision02 (`D93-2`) | 59 | 13115656 | 109222 | within (110000 output, 23000000 processed); the brief's aim of 12 million processed was passed |

## Revision02 (commit `f7ffdced`), independent `ticket-review` seat, review limited to the cut

Run `RR93-2`, profile `ticket-review`, effort high. Reviewed: `git diff f6c02d98 59c5cac6` of the leaf `modules/tickets/workflow-governance/93-baseline-and-mark-of-the-last-good-version.md` and of bundle `doc/handoffs/2026/workflow-governance/bundle/93-1/`, the folder `doc/reviews/workflow-governance/93-mark-for-reopening/` (seven files), and the row of ticket 93 in `modules/tickets/workflow-governance/README.md`. Working copy `.worktrees/slot-01`, detached at `59c5cac660a8a355e7c360af5983b906f7c857b4`. Python 3.11.9 (`C:/Temp/claude/jas-venv`, `PYTHONUTF8=1`), pytest 9.1.1, mypy 2.3.0, git 2.54.0.windows.1, Git Bash. Of the review record of `RR93-1` I read only its table of findings, the finding S93R1-01, its sections on the interface and the question for the owner, and the record's sections of the cut.

**Verdict: `CHANGES_REQUESTED`.**

Revision02 holds one observable closure, the cut follows the list of S93R1-01 on every case, half, mutation and section, and nothing of the state at `f6c02d98` is lost. Four small things are wrong: a citation in the leaf names the rows' check of section 8 and the first line of `check` as the mark's, under the numbers the cut gave them; one citation of ticket 88 moved and was not corrected; one path in decision 9 needs the mark; and the rule the cut made new, that `mark` and `guard` are unknown commands, is pinned by no case. Each has an exact fix below; none changes what a project sees.

### Found correct

- **One closure** (`ticket-decomposition.md`:15-17, :22-27 and :64-65). Revision02 is the file `doc/baseline.json`, `build`, `check` and `gate` judging a commit against the rows: one outcome ("what works is pinned and a commit that breaks a row does not pass the gate"), one owner, one effect boundary (a versioned file, and the result file of the clone that only feeds the gate), bound at one event (a branch that moves). No case, mutation, code or line of the mark is left in the bundle: `grep` finds `mark`, `guard` or `last-good` in the three test files and the manifest only in the kept file name `test_baseline_mark_and_gate.py`, the owner's words, the `not_built` entry that says this revision has no mark, the docstrings that say the mark comes with the reopening, and the tag line of `test_a_project_that_has_not_turned_it_on_is_refused_nothing_and_told_nothing` (harmless, see the probes). `READY_LOW_MODEL` holds.
- **The list followed.** The 29 cases are the sixteen of the build file and the eleven whole cases and two halves of the gate file that S93R1-01 names; the 27 mutations are those it names, with the ids kept; the reference holds sections 1, 2, 3, 5, 6 without the mark line, 8 without the mark's check and its two codes, 10 for `gate`, 11 without `guard`, 12, and section 4 for `build` and `BASELINE_BY_AGENT`. The three places where the seat says the list could not be followed as written are each the smallest change that works: the call of `mark` in `test_a_project_without_the_file_is_told_not_on_by_the_commands_a_person_runs` had to leave the loop, because `mark` exits 3 in revision02; removing the parameter `marked` is smaller than keeping it with `marked=False`, which would keep `Project.mark` and a call of an unknown command in the helper; and the line of `hook_on` that starts `guard` had to go, because an unknown command exits 3 and the stand-in hook would then refuse every transaction. Sections 7 and 9 kept as one paragraph each, so that no section number moves, is the smallest change of the reference.
- **Nothing else changed.** By word diff of the reference, the only changes that are not a removal of the mark are three rewrites the cut needs: "(section 9)" after the commands became "(section 10)" (section 9 is now the stub of `guard`; section 10 is "Where it runs"); "where `<command>` is `build`" in section 4, now that one command is refused there; and the CI sentence "A depth of 1 would cut the parent of the tested commit", which replaces the one about the depth of the marks' fetch and is true (probe below). The six codes that stay, their lines, their fix lines and their order, every exit and every limit are byte for byte those of `f6c02d98`. Of the 29 test functions, 20 are byte-equal to `f6c02d98`, eight differ only by the cut (`marked=False` dropped in five, the mark assertion, the `mark` call and the `guard` half removed in three), and the hook case lost its mark half under a new name. The helper differs by the cut only.
- **Nothing lost** (capture `RR93-2_compare.txt`). I compared, by script, the state at `f6c02d98` against revision02 and the folder: each test function by its source text (ast), each mutation and sentence by its whole JSON object, each `not_built` entry by its text, and each line of the reference, the leaf and the helper. Of the 38 cases of `f6c02d98`, 20 are in revision02 byte-equal, 5 are in revision02 changed only by dropping `marked=False`, 9 (the mark's alone) are whole in `test_mark_cases.py`, and the 4 that revision02 changed by the cut are whole in `test_mark_cases.py` as they stood; every one of the 37 mutations is once in the manifest (27, equal) or in `mutations-and-sentences.json` (10, equal); every one of the 38 sentences is in the manifest (26 equal) or in the folder (9 sentences of the mark, 3 as they stood); every one of the 15 `not_built` entries is in the manifest (9 equal) or in `not_built.json` (3 moved, 3 as they stood). Every line of the reference and the helper at `f6c02d98` is a line of revision02 or of `reference-sections.md` / `support_parts.py`, except the renumbered items of section 6 and the docstring of the helper; every line of the leaf is in revision02, in `leaf-parts.md`, or is a line the control plane's or the seat's edits changed, which I read by word diff. Decision 3 stands whole in `leaf-parts.md` F.
- **The citations of ticket 88** that the control plane corrected hold at `59c5cac6`: `data/reference-transaction`:12 is `refs/heads/*) ;;` (the branch arm) and :37 the call of index_pins.py `--check`; `data/project-hooks.md`:125 is the row `PROJECT_HOOKS`; 88 leaf:150 is its decision 1. Its decisions 2, 5 and 9 and items D, F and G are where the leaf says. The other cited files (89 leaf, `spec-bundle.md`, `ticket-ownership.md`, `ticket-decomposition.md`, `worktree-slots.md` of bundle `90-1`, `receipt_check.py`) have no commit since the first drafting at `f95b36fb`. One citation moved and was missed (S93R2-02).
- **The leaf as the owner reads it.** "What the owner will see after this revision" names only the baseline, `check`, `gate` and the refusal of an agent's `build`; "No mark" says that nothing names the last good version and nothing refuses an agent's tag, and that a commit is not refused for the lack of a mark; "No binding" says that nothing runs the gate by itself. That is plain. The index row says the same.
- **The mark's part** is enough to start the reopening from: its pieces are whole (every block of `reference-sections.md` is byte for byte a part of the reference at `f6c02d98`; the helper parts, the cases and their imports belong together, as the lines check shows); its `README.md` lists what the reopening must still decide, the review's question for the owner first, and the two traps a drafting seat would meet (revision02's `built_project` makes no mark, and the reference's renumbering).

### The runs of point 6

| Run | Printed | Capture |
| --- | --- | --- |
| The lint on a copy of the bundle with `base` 59c5cac6… and `branch` `cp/wave3-93-baseline` | `LINT PASS`, exit 0; with `--ticket` the leaf's state cell gives `STATE_DIGEST`, as every leaf does before its dispatch | `RR93-2_lint.txt` |
| The base runner's `red` on that copy (runner of the working copy) | `29 tests collected`, `29 failed in 20.36s`, each with `AssertionError: the file does not exist`, `RED VALID`, exit 0 | `RR93-2_red.txt` |
| My throwaway prototype of revision02's program, written from the reference, against the 29 cases | `29 passed in 68.00s` | `RR93-2_prototype.txt` |
| The 27 mutations applied to that prototype, one at a time, the named case run alone | each `1 failed`; each assertion message read: each red is the changed behaviour and nothing else (M06 and M37 print `GATE PASS 0` because the rows of that case are unbuilt; that is the case, not another fault) | `RR93-2_mutations.txt` |
| `mypy --strict --python-version 3.11` on the helper and the two test files | `Success: no issues found in 3 source files` | `RR93-2_mypy.txt` |
| `ticket_ownership.py lookup` on the leaf; `map --check` | `CANDIDATE` for tickets 18, 65 and 66, `LOOKUP PASS 3`; `MAP OK 286` | `RR93-2_lookup.txt` |
| `mark` and `guard` | exit 3, nothing on standard output, in the prototype; but the prototype changed so that both are known commands that print a line and exit 0 still gives `29 passed in 51.14s` (S93R2-04) | `RR93-2_probes.txt`, `RR93-2_probe_unknown_commands.txt` |
| A project with a baseline and tags `last-good/1` (lightweight) and `last-good/2` (annotated), made in an agent's shell | no line of `gate` or `check` names a tag: `gate` in an agent's shell refuses the owner's unpushed baseline commit with `BASELINE_BY_AGENT` alone (section 4), `check` passes, `gate --commit last-good/2` judges the commit the tag names; an agent's `git tag -d` and `git tag -f` of them are refused by nothing, which is what the leaf says | `RR93-2_probes.txt` |
| The hook case without a mark | passes with the prototype: the breaking commit is aborted with exit 128 through git's own line, the branch does not move, and an agent's good commit through the hook lands | `RR93-2_prototype.txt` |
| CI's one command line, in clones of a bare remote | depth 2: `GATE PASS 1`; depth 1: exit 2, the parent is not in the clone; a merge commit at depth 2 (both parents held), whose side branch commits the baseline alone: `GATE PASS 1` | `RR93-2_probes.txt` |
| The numbering of sections 6 and 8 against every place that cites it | the reference cites only "section 8, check 2", unchanged; the folder's `README.md` item 4 and `reference-sections.md` E and G are right; no other file of the repository cites the reference; the leaf's item A is not (S93R2-01) | (by `grep` over the repository) |

### Findings

| Id | Severity | Location | Finding |
| --- | --- | --- | --- |
| S93R2-01 | medium | leaf, Items, item A | "check 4 of section 8 and line 1 of section 6" are, after the cut's renumbering, the rows' check and the `BASELINE_UNREADABLE` line of `check`: the leaf names a check this revision must build as the reopening's |
| S93R2-02 | low | leaf, decision 6 | `data/project-hooks.md`:82 of bundle `88-1` moved to :85; the control plane corrected three citations of ticket 88 and not this one |
| S93R2-03 | low | leaf, decision 9 | The release is told to add `.git/refs/tags/` to the references that leave the payload; after the cut only the mark's part of section 4 names that path |
| S93R2-04 | low | tests, `test_usage_errors_exit_3_with_nothing_on_standard_output` | The rule the cut made new, `mark` and `guard` are unknown commands with exit 3 (reference sections 7, 9 and 11; leaf, Items), is pinned by no case |

#### S93R2-01

The item was written by the fix of S93R1-01 (edit item-a), when section 8's check 4 was the mark and section 6's line 1 the mark line. The cut then renumbered both lists: revision02's section 8 has the checks 1 to 4, "4. **The rows**", and its section 6 starts "1. `BASELINE_UNREADABLE doc/baseline.json: <detail>`". So item A now says that the rows' check of the gate and the unreadable line of `check` belong to the closure of the reopening, "not of this revision", while the paragraph two lines below says "section 8 has four checks, the rows being check 4". An implementing seat that reads item A against the reference reads a contradiction in a strict leaf. The words "sections 4, 7 and 9" are also short: the mark's parts of sections 1, 3, 10, 11 and 12 left too (`reference-sections.md` B, C, I, J, K).

**Exact fix:**

Leaf `modules/tickets/workflow-governance/93-baseline-and-mark-of-the-last-good-version.md`, edit item-a, old:

```text
- **A. The mark**: reference sections 4, 7 and 9, check 4 of section 8 and line 1 of section 6; `mark` and `guard`. By decision 1 it is the closure of this ticket's reopening, not of this revision.
```

new:

```text
- **A. The mark**: reference sections 7 and 9 and the mark's parts of sections 1, 3, 4, 6, 8, 10, 11 and 12, which this revision does not hold (they are kept in `doc/reviews/workflow-governance/93-mark-for-reopening/reference-sections.md`); `mark` and `guard`. By decision 1 it is the closure of this ticket's reopening, not of this revision.
```

#### S93R2-02

Decision 6 says "a hook judges a rebase at its last commit (ticket 88, `data/project-hooks.md`:82)". At `f95b36fb`, where the first draft was written, line 82 was item 2 of section 3 ("A rebase is judged once, at the commit its branch moves to at the end"). Revision03 of ticket 88 (`00eb847c`) moved it: at `59c5cac6` line 82 is the opening paragraph of section 3, and the sentence, now "A rebase is one move, at the commit its branch moves to at the end.", is on line 85. The other three citations the control plane corrected are right.

**Exact fix:**

Leaf `modules/tickets/workflow-governance/93-baseline-and-mark-of-the-last-good-version.md`, edit rebase-citation, old:

```text
(ticket 88, `data/project-hooks.md`:82)
```

new:

```text
(ticket 88, `data/project-hooks.md`:85)
```

#### S93R2-03

Decision 9 tells the release ticket to add "`doc/baseline.json`, `.git/refs/tags/` and project-hooks.md to the references that leave the payload where the payload tests require it". `.git/refs/tags/` was named by the reference only in section 4, "write `doc/baseline.json` or a file under `.git/refs/tags/` by hand", which the cut moved to the mark's part (`reference-sections.md` D); revision02's reference does not name it (`grep refs/tags` finds nothing). `test_every_reference_that_escapes_is_a_declared_exception` of `tests/test_plugin_payload_boundary.py` asserts that the declared set equals the escaping set, so a release that follows the words adds an entry the payload test then refuses. It is a word of the mark left in revision02.

**Exact fix:**

Leaf `modules/tickets/workflow-governance/93-baseline-and-mark-of-the-last-good-version.md`, edit release-payload, old:

```text
adds `doc/baseline.json`, `.git/refs/tags/` and project-hooks.md to the references
```

new:

```text
adds `doc/baseline.json` and project-hooks.md to the references
```

and the mark's part says that the reopening puts it back: `README.md` of the folder, item 11, in the file `RR93-2_new/doc/reviews/workflow-governance/93-mark-for-reopening/README.md`.

#### S93R2-04

Revision02 makes a rule that revision01 did not have: sections 7 and 9 say "`mark` is an unknown command (section 11)" and "`guard` is an unknown command (section 11)", and the leaf says "`mark` and `guard` are unknown commands (exit 3)". `test_usage_errors_exit_3_with_nothing_on_standard_output` tries no command but `pin`. I changed my prototype so that `mark` and `guard` are known commands that print a line and exit 0: the 29 cases gave `29 passed in 51.14s` (capture `RR93-2_probe_unknown_commands.txt`). A seat that keeps a command of revision01 in the program, or writes part of the mark from the names it reads, passes every cell. Two calls in the usage case pin the rule; the reopening removes them when it makes the commands, which the folder's `README.md` now says. No sentence changes: the case's sentence already says that a command written wrong ends with a usage error. No mutation is added; the case is named by none.

**Exact fix:**

- The test file, whole, at `RR93-2_new/doc/handoffs/2026/workflow-governance/bundle/93-1/tests/test_baseline_build_and_check.py`: two items in `calls`, after `["pin"]`:

```text
        ["mark", "--repo", str(project.path)],
        ["guard", "--repo", str(project.path)],
```

- The manifest, whole, at `RR93-2_new/doc/handoffs/2026/workflow-governance/bundle/93-1/manifest.json`: the digest of `tests/test_baseline_build_and_check.py` is `63b6509e1a2f261eadc47e3d4c7b2c9351218138cc353c87469bd25b0145ddd4`; nothing else changes (`ticket.revision` 2, `base` and `branch` `<AT_DISPATCH>`).
- The folder's `README.md`, whole, at `RR93-2_new/doc/reviews/workflow-governance/93-mark-for-reopening/README.md`: a new item 11 (shared with S93R2-03).
- The leaf:

Leaf `modules/tickets/workflow-governance/93-baseline-and-mark-of-the-last-good-version.md`, edit unknown-commands, old:

```text
and `mark` and `guard` are unknown commands (exit 3);
```

new:

```text
and `mark` and `guard` are unknown commands (exit 3, `test_usage_errors_exit_3_with_nothing_on_standard_output`);
```

### The state with all fixes applied

In `.worktrees/slot-01`, the four leaf edits applied by a script that asserts each old text occurs exactly once, and the three files of `RR93-2_new/` copied in (capture `RR93-2_fixed_state.txt`; mutations `RR93-2_mutations_fixed.txt`):

| Run | Printed |
| --- | --- |
| The lint on a copy of the fixed bundle with `base` and `branch` filled | `LINT PASS`, exit 0; the fixed bundle with `<AT_DISPATCH>` gives `BAD_VALUE base` and `BAD_VALUE branch` only, as before |
| The base runner's `red` on that copy | `29 tests collected`, `29 failed in 8.89s`, each with `AssertionError: the file does not exist`, `RED VALID`, exit 0 |
| The prototype against the two fixed test files | `29 passed in 80.48s` |
| The prototype with `mark` and `guard` known commands, the fixed usage case | it fails on the call `['mark', '--repo', ...]`, exit 0 and `MARK PROBE` on standard output: the rule is now pinned |
| The 27 mutations, again, on the fixed files | 27 `MUTATION RED`, none not red |
| `mypy --strict --python-version 3.11` on the three fixed test files | `Success: no issues found in 3 source files` |
| `lookup` on the edited leaf; `map --check` | `CANDIDATE` for tickets 18, 65 and 66, `LOOKUP PASS 3`; `MAP OK 286` |

Each old text of the four leaf edits occurs exactly once in the leaf at `59c5cac6`; none touches the rows "Agent Context binding" and "Closure revision", the boundary block or the ownership blocks.

### What changes in the interface that a project sees

Nothing. The commands, the file, the lines, the codes, the fix lines and the exits are those of revision02; S93R2-04 pins an exit that the reference already gives. The other fixes change words of the leaf and of the folder.

### Questions only the owner can answer

None for revision02. The review's question of RR93-1 (an agent's fetch of the owner's mark) belongs to the reopening and stands as item 1 of the folder's `README.md`.

### Residue

- Decision 6 keeps the time that RR93-1 measured "through a stand-in hook that starts `guard` at each state `prepared` and `gate` once" (median 2228 ms). It is a measurement of revision01's stand-in, named as such; revision02's stand-in starts `gate` only, and cell MH measures `gate` alone. Not a finding.
- In my first probe, run while a pytest run loaded the host, one row of `"seconds": 1` that starts Python timed out at `build`. The acceptance tests use rows of 1 second (`THREE_ROWS`) and passed in every run here; the limit was settled before the cut and is not reopened. A loaded host may make such a row time out.
- The prototype's mutations are switches read from a variable of the prototype (`RR93_2_MUTATION`), not patches; the prototype is not kept.
- The base runner's `red` made its own clone, `RR93-2-red`, under my scratch folder and removed it, as it does for every run. pytest's own temporary folders under the host's temporary folder stay as pytest manages them.
- In my working copy, `git reset --hard` and `git clean -fdx` were run before the return; it stands detached at `59c5cac6` with nothing changed. Every item of the scratch folder was removed by its full path.

### Files of the fixes

| File | sha256 |
| --- | --- |
| `RR93-2_new/doc/handoffs/2026/workflow-governance/bundle/93-1/manifest.json` | `1c2c4cf573014adfd6f8aabb5efcfb685906e9e2e3049fa4c91e6750221bea74` |
| `RR93-2_new/doc/handoffs/2026/workflow-governance/bundle/93-1/tests/test_baseline_build_and_check.py` | `63b6509e1a2f261eadc47e3d4c7b2c9351218138cc353c87469bd25b0145ddd4` |
| `RR93-2_new/doc/reviews/workflow-governance/93-mark-for-reopening/README.md` | `d332c495a86ca3fb239f1764fbc4673d496dec5e6fc43a8c34d5b49926397bc4` |

## Revision03: the exact fixes of the review of the cut applied (control plane, 2026-12-29)

Under the strict tier the control plane applied the four fixes of `RR93-2` word for word, and there is no further review round before the dispatch (L-19).

- The three files the reviewer left whole under its output folder (the manifest, the test file `tests/test_baseline_build_and_check.py` and the `README.md` of the mark's part) were hashed against the digests the section gives and copied in unchanged.
- The section's four leaf edits (`item-a`, `rebase-citation`, `release-payload`, `unknown-commands`) were applied by a script that takes each old and new text from the section and requires the old text to occur exactly once.
- Then, as the control plane's own part of a new revision: the leaf's rows "Agent Context binding" and "Closure revision" say revision03, the manifest's `ticket.revision` is 3, and the index row says revision03. The manifest's sha256 is now `1f3c96ef123bf4a6f715601d5a8423f2176148c22b6c94b2d43287c6a1b3f1b8`, with `base` and `branch` `<AT_DISPATCH>`: 29 cases with 29 sentences, 27 mutations, 13 `not_built` entries, 3 `owner_words`.
- Checked after the change: the digest of every `tests` and `data` entry is that of its file; each `owner_words` row occurs once as a first cell in the requirement file and holds its quotation; `lookup` on the leaf and `map --check`. The lint, the red rule, the prototype run, the mutations and mypy on the fixed files are the reviewer's statements; the control plane did not repeat them.
- The fourth citation of ticket 88 (S93R2-02) is one the control plane missed when it corrected three at revision02: it had looked for the citations of the hook file and of the leaf, and not for every line number of the reference `data/project-hooks.md`.
- Looked at when the seat returned: its working copy printed nothing for `git status --porcelain --ignored` and stood detached at `59c5cac6`; its scratch folder was empty. Its captures were not committed and were removed with its output folder; a capture name in the section above names a file that no longer exists (order item 0ao). The working copy `.worktrees/slot-01` was removed too: no seat needs it.
- The reviewer's residue is carried with the ticket's code review: a row of 1 second that starts Python may time out at `build` on a loaded host.

### Token use of the review of the cut

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Review limited to the cut (`RR93-2`) | 83 | 19401551 | 92018 | within (110000 output, 23000000 processed); the brief's aim of 15 million processed was passed |
