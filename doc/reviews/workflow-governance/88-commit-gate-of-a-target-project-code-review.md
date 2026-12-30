# Ticket 88: code review of closure revision04

Ticket: `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, a new ticket, revision04, with bundle `doc/handoffs/2026/workflow-governance/bundle/88-1/`. Process tier: strict. `CodeReview.md` §5 allows one initial review and one correction review for this closure revision.

## Before the review (control plane, 2026-12-29)

The implementing seat (run `JAS88-1`, profile `implementation-standard`, model `claude-sonnet-5-5`, effort high) returned `COMPLETED` with the candidate `ceb8a5daa70db3022716c08c9cd58236269d75f9`, one commit on the base `c24561faf8873264b013db4f20872fd589616d06`, pushed to `cp/wave3-88-commit-gate`. Before the review the control plane looked, by its own commands and by reading:

- The seat's working copy `.worktrees/slot-02` held nothing but one ignored `__pycache__` folder, and its scratch folder was empty. The remote branch points at the candidate. The commit has the dispatch's subject, the identity `Johnny Liu <johnny.liu365@gmail.com>` and a trailer naming the model that worked. The change is fourteen added files, the lines of the leaf's D1.
- `CHECK.txt` (the last line `EFFORT OK high`), `RED.txt` (`62 failed`, `RED VALID`), `C1.txt` (CI run 52490676853, both jobs `success`), X1 and X2 equal byte for byte.
- Each of the 40 mutation patches was read beside its sentence, and each of the 40 captures was read: every patch changes one of the three script files and no test, is the change its sentence names, and every named case fails by an assertion; no capture holds a syntax or an import error. Many hook cases see that Python was started through a path without Python, so several captures show the same refusal line; the review request asked the reviewer to apply some of those by hand.
- P9 on the receipt as the seat returned it (`RETURN.as-returned.md`): `receipt defects: 0`. The `USAGE` cell was then appended to `RETURN.md` from the host's record, and E1 on both copies printed `cells=54 defects=0`. `usage_report.py`: `seat:implementation-standard/JAS88-1 … output=95145 processed=32530524 OVER_PROCESSED` (the expectation is 24000000 processed). The seat waited 41 and 58 minutes for the host's full-suite lock during F0 and F1, and ran 40 mutations; the reviewer found no other cause.
- The seat's statement says it ran `mutate` while F1 was running and before `verify`, against the dispatch's order. The request asked the reviewer to judge it.

The review request named the review as the initial review of closure revision04 (`.worktrees/88-review-out/R88-1_BRIEF.md`, not tracked), in the working copy `.worktrees/slot-01`, detached at the candidate and made by the control plane. Under order item 0an of `REQ-20261120-044` the request forbade the reviewer any clone, worktree or folder copy of the project, the runner's own clones and small fixture repositories in its scratch folder aside, and forbade installing the hook under review anywhere but in those fixtures. Because ticket 87's review had shown that a finding which needs a test leads to a new closure revision, the request asked the reviewer to leave the case of each such finding in its output folder. The provider's models had been looked up on the same day (order item 0x): no change of the review tier. The section below is the review seat's `SECTION.md` (sha256 `ee378336f94d3d16149a3df4f27f7ec5cb842c52727edf124612c6be9656b68a`), copied unchanged.

## Code review of closure revision04 (initial review), independent `ticket-review` seat

- Run id: `R88-1`; profile `ticket-review`; effort high; model `claude-opus-5-5`.
- Ticket: `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, closure revision04, process tier strict; label fixed by the request before the review: initial review of closure revision04 (`CodeReview.md` §5, rule-review-label).
- Candidate: `ceb8a5daa70db3022716c08c9cd58236269d75f9` (branch `cp/wave3-88-commit-gate`); base: `c24561faf8873264b013db4f20872fd589616d06`.
- Working copy: `C:/Users/User/Desktop/Johnny_AI_Skill/.worktrees/slot-01`, detached at the candidate, restored to the candidate after every change (`git status --porcelain --ignored` empty at return).
- Captures: `C:/Users/User/Desktop/Johnny_AI_Skill/.worktrees/88-review-out/`, every file named `R88-1_*`; the cases for the control plane in `R88-1_cases/`.
- References read for this ticket (`CodeReview.md` §2): `review-checks.md`, `adversarial-review.md` (attacks run by the reviewer, no helper), `specification-ticketing.md`, `implementation-authority.md`, `implementation-tdd.md`, `security-boundary.md`, `language-policy.md`. Not applicable: `xss-review.md` (no browser, WebView or DOM input; the leaf's XSS row); `delivery-profile.md` beyond the dispatch's profile line (one seat, no fan-out, no POC or staging); `model-role-routing.md` (no handover, sleep or escalation in this run); `ticket-decomposition.md` (no low-model admission and no convergence replan at an initial review); `ui-design-handoff.md` (no UI); `artifact-tree-routing.md` and `agent-context-lifecycle.md` (no artifact tree or Agent Context changes: the diff is fourteen added files under `release-edits/88/` and `tests/`); `requirement-lineage.md` (no PRD or CHG file changes); `module-catalog-routing.md` (no module card changes).

### Verdict

The candidate does what most of the leaf says, and every cell, the CI run and the 40 mutations read back as the seat reported them. One defect lets a disagreeing commit through the gate it builds: a separator line under a content row hides that row and every row below it from the commit check, from the CI line and from `--check` (S88-01). Two more implementation defects are a red that is reported as a tool fault (S88-03) and the P0 type rule (S88-06). The bundle's frozen tests do not pin four behaviours the leaf requires: under each of my own counter-mutations every bundle case stays green (S88-02). A push into the clone runs no hook and is not named as not built (S88-04). Three smaller ticket and evidence defects follow, and one hardening item. The verdict is `CHANGES_REQUESTED`: S88-01, S88-03 and S88-06 are additive corrections on the original branch; S88-02, S88-04, S88-05 and S88-07 go back to the control plane for a closure revision; S88-08 is corrected in the next return.

```review-verdict
candidate: ceb8a5daa70db3022716c08c9cd58236269d75f9
verdict: CHANGES_REQUESTED
round: initial
closure_revision: revision04
reviewer: ticket-review seat R88-1 (claude-opus-5-5, effort high)
reviewed_at: 2026-12-29
```

```rework-record
candidate: ceb8a5daa70db3022716c08c9cd58236269d75f9
round: 1
kind: INITIAL
verdict: CHANGES_REQUESTED
causes: CONTROL_PLANE_RULE,RETURN_UNTRUE,IMPLEMENTATION_DETAIL
```

### What I checked and found correct

1. Admission. The manifest in the control plane's checkout has sha256 `2742a785…d9d8`, which equals the confirmation record's `manifest_sha256`, the dispatch's `manifest_sha256` and the digest on the leaf's state row at `cp/wave3`. Its `base` and `branch` are the candidate's base and branch. `ticket.revision` is 4, and the leaf's Closure revision row says revision04. Between the base and `origin/cp/wave3` (`6cfa5809`), the bundle and the leaf differ only in `base`, `branch` and the state row (`git diff c24561fa 6cfa5809`). The base is an ancestor of `cp/wave3`. The candidate is one commit whose parent is the base, and the remote branch points at it (`git ls-remote`). The dispatch names seat `JAS88-1`, profile `implementation-standard`, model `claude-sonnet-5-5`, effort high; the commit's identity is the dispatch's, and its trailer names `Claude Sonnet 5.5`.
2. Diff and bytes (`R88-1_D1.txt`). The diff has exactly the fourteen `A` lines of the leaf's D1, all inside the boundary block, with no `modify` of a published path. No file of the commit holds a CR byte (`git grep -lI $'\r'` on the fourteen paths found none). `reference-transaction` is `100644` in the commit, as the leaf's Mode bullet fixes it. The four test files and the eight data files equal the bundle's bytes, and their sha256 equal the manifest's entries.
3. Red at the base by my own run (`R88-1_red/RED.txt`, `R88-1_red/R88-1_red.stdout.txt`). I ran the runner's `red` with `--scratch` and `--run-id R88-1` against the frozen bundle: `62 failed`, `RED VALID`, exit 0, and each of the 62 failures is `AssertionError: the file does not exist`. The runner removed its clone.
4. The cells, run again by me in the working copy (`R88-1_cells.sh`). P1: `563 passed, 1 skipped, 1582 subtests passed`, exit 0, the same counts as the seat's P1 (`R88-1_P1.txt`). T1: `Success: no issues found in 6 source files` (`R88-1_T1.txt`). D1: the leaf's fourteen lines exactly (`R88-1_D1.txt`). L1: `LINT PASS` (`R88-1_L1.txt`). V1: `verified c25dfa86b385d50ddbec2b45f19d05c6c03a62d3`, which is `refs/heads/publication-0.6.0` and the pin in `.claude-plugin/marketplace.json` (`R88-1_V1.txt`). X1 and X2 are equal byte for byte (`drift=0 files=0 defects=1 indexes=2`, exit 1), and they match the seat's X1 apart from the exit line's form (`R88-1_X1.txt`, `R88-1_X2.txt`).
5. F0 and F1, read from the seat's captures. F0: `1 failed, 3659 passed, 8 skipped` (3668 collected). F1: `1 failed, 3721 passed, 8 skipped` (3730 collected). The difference is 62, the ticket's cases, and the failure sets are the same single case, `test_acr2_linux_requires_an_actual_linux_kernel_and_backend`, so F1 ⊆ F0.
6. CI run `52490676853`, read back by me with `gh run view` (`R88-1_C1_view.json`, `R88-1_C1_linux.log`, `R88-1_C1_windows.log`). The head is the candidate, and both jobs succeeded. The ownership step printed `OWNERSHIP PASS` on Linux and on Windows. `Compare failures with the registered list` succeeded on both jobs. The new cases ran on both systems and did not skip. Linux went from `3601 passed, 65 skipped` at `693cd28b` (run `52491115094`, a `cp/wave3` commit without the ticket) to `3663 passed, 65 skipped` at the candidate. Windows went from `3664 passed, 3 skipped` to `3726 passed, 3 skipped`. Each system gained 62 passes and kept its skip count.
7. Receipt. Each of the 54 raw blocks of `RETURN.as-returned.md` equals its capture in the seat's out folder (`R88-1_receipt_blocks.txt`). Every `M01.txt` to `M40.txt` ends with `MUTATION RED` and the case its manifest entry names. My own run of P9 on the as-returned receipt printed `--- receipt defects: 0`, exit 0 (`R88-1_P9.txt`). My run of E1 with the leaf's arguments, against my working copy at the candidate and the seat's out folder, printed `cells=54 defects=0`, exit 0 (`R88-1_E1.txt`).
8. The mutate step ran during F1 and before `verify`, against the dispatch's order. The runner's `mutate` applies each patch in a clone it makes at `--candidate` (`spec_bundle_runner.py`, `clone.ensure(worktree, candidate)`), and the branch holds one commit, so every M capture is of the candidate. No capture is of another commit.
9. The 40 patches (`R88-1_patches.txt`, `R88-1_patches.py`). Each applies to the candidate with `git apply --check`. Each changes exactly one file: `index_pins.py` 17 times, `project_hooks.py` 12 times and `reference-transaction` 11 times, and none changes a test. Each that changes Python parses (`ast.parse`). I compared each patch with its sentence, and each is the change the sentence names; M30 and M34 are as the seat's statement explains them. After the loop the three files had their candidate sha256 and `git status --porcelain` was empty. By hand I applied M30, M34, M02 and M40 in the working copy, ran `tests/test_project_hooks_commit.py` whole for each, then restored the files and checked their sha256 (`R88-1_mutations.txt`). M30 failed the named `test_a_branch_moved_or_made_at_a_commit_the_remote_holds_is_not_checked` and `test_a_pull_of_a_teammates_unchecked_commit_passes…` (2 failed, 19 passed). M34 failed the named `test_a_pull_with_rebase_passes…` (1 failed, 20 passed) with `COMMIT REFUSED (1)`. M02 failed the named `test_only_a_branch_that_moves_is_judged` at `git tag v1`, and three more (4 failed, 17 passed). M40 failed the named case at `git fetch -q origin main:refs/heads/fetched` (1 failed, 20 passed). M02 and M40 fail through the line `commit refused: no Python 3.11 or later`, because those cases run git with no Python on the path and the mutant starts Python where the candidate does not. That line is the intended signal, not a broken environment: the same steps pass at the candidate. Each restore was exact.
10. Attacks on the hook as git runs it, in scratch fixtures with an empty global configuration and `GIT_CONFIG_NOSYSTEM=1` (`R88-1_attack1.txt`, `R88-1_attack2.txt`, `R88-1_attack3.txt`). Each of these was refused with the four lines of the check and git's `fatal: in 'prepared' phase…`, and the branch did not move: a disagreeing `git commit`, `--no-verify`, `-a --no-verify`, `--amend`, `cherry-pick`, `branch`, `branch -f`, `update-ref`, `checkout -b`, `switch -c`, `reset --hard` and `--soft`, `merge --no-ff` and `--ff-only` of a local branch, `rebase`, `worktree add -b`, a branch made from a detached commit, a commit through a symbolic branch (`refs/heads/alias → main`), `update-ref --stdin` with one good and one bad ref (neither ref was written), and `fetch` from a path into a local branch. These passed: `stash`, `tag`, a detached commit, `worktree add --detach`, and a transaction of two agreeing refs. In an object format of sha256, a repository without a commit (install before the first commit, then a first commit refused at 64 zeros and made after `--write`) and a shallow clone of depth 1, the gate refused the disagreeing commit and let the agreeing one through. A fault of the check inside the hook (an index file that is not UTF-8) refused the commit with the script's line and then the `why:` line. A merging pull in which both sides changed the same leaf was refused with the merge kept in progress (3a), as reference section 3 says. The hook passes only hexadecimal values and the transaction's own values to its commands and never uses a ref name in a command line, so ref names with shell characters cannot reach the shell. Paths with spaces and non-ASCII characters worked for `--repo`, for the work tree and for a leaf (attack4 4c, attack3 3c).
11. index_pins.py on its own (`R88-1_attack2.txt` 2g, `R88-1_attack3.txt`). `--tree` with an annotated tag or a tree id gave `COMMIT PASS 1`. A bad name, a blob id, a bad `--moved-from` and a tree given as `--moved-from` each gave exit 2 with nothing on standard output. `--tree -x` and `--moved-from -x` gave exit 3. `--moved-from` with 40 zeros, with `0` or with a commit that is not an ancestor still refused a red tree, exit 1. `--tree <tree id> --moved-from <commit>` with a remote-tracking ref present gave exit 1, not a fault. A CRLF index file was judged, and `--write` kept its CRLF line ends. A symbolic-link leaf was hashed as its link text in both modes. A leaf cell with a repository path was judged. The published behaviour is unchanged for every existing call: cells X1 and X2, P1's `tests/test_gate_index_pins.py`, and `test_the_existing_tests_pass_unchanged_against_the_new_script`.
12. `project_hooks.py` (`R88-1_attack4.txt`). With a global `core.hooksPath` of another value (set through `GIT_CONFIG_GLOBAL`), install refused `HOOKS_PATH_OTHER`. With a global value of `.githooks`, it wrote the files and set the local value. A worktree configuration of `/dev/null` was refused. Install run in a linked worktree wrote that worktree's files and the common setting, and status said `OFF NOT_INSTALLED` in the main worktree and `HOOKS ON` in the linked one. `--repo` as a subdirectory worked. A bare repository gave exit 2. A second run printed `KEPT` for every line (bundle case). With an `index.lock` present, install wrote the files, failed with exit 2 at `git add`, and the next run printed `KEPT` for each file and finished. The configuration diff of an install is the one line `hooksPath = .githooks` in `.git/config` (4i), and the global file stayed 0 bytes.
13. Time, cell MH (`R88-1_MH.txt`, `R88-1_timing.py`). The project had one index of thirty content rows and thirty leaves, and was turned on with the candidate's install. Five judged commits took 1120, 1084, 1085, 1076 and 560 ms, median 1084 ms, which is within the leaf's 1500 ms. Five commits with `-c core.hooksPath=/dev/null` took 64, 57, 523, 60 and 61 ms, median 61 ms. git 2.54.0.windows.1; the hook found `py -3` = Python 3.11.9; `COMMIT PASS 30`.
14. Mergeability. `git merge-tree --write-tree origin/cp/wave3 ceb8a5da` exited 0 with tree `775ea7622f2a3aff88ba0a914fe08f35c92b7ef3`, so there is no conflict.
15. What the scripts may not do. Both scripts import only the standard library. Their only child processes are git (`subprocess.run(["git", …])`, `Popen(["git", …])`), and the hook starts only git and Python. No script names a network address, a model or a provider. `project_hooks.py` writes only under `<top>/.githooks` (`mkdir`, `write_bytes`, `chmod`), stages those files and sets one `--local` value (`R88-1_attack4.txt` 4i). `index_pins.py --check --tree` writes nothing.
16. The kept edits (12). `workflow-ownership.old` occurs once in `Workflow.md`, `agents-ownership.old` once in `AGENTS.md`, and `tickets-index-template.old` once in `template/modules/tickets/README.TEMPLATE.md`, both at the candidate and at `origin/cp/wave3`. Each `.new` adds one exception (the install command writes the hook and its check script into `.githooks/` as the project's own files) or the three pin columns with one paragraph. None of them claims more than the scripts do. The template's paragraph repeats the fix line's form, which S88-07 is about.
17. Seat residue. Nothing under `C:/Temp/claude` carries `JAS88`, no lock file is there, and `.worktrees/88-impl-scratch` is empty (names only). For the cache left in the seat's worktree, see S88-08.
18. The person's path (`R88-1_walk.sh`, `R88-1_walk.txt`). I ran install as section 4 says, using `py -3` because `python` on this host is the Microsoft Store stub, then committed the files. An agreeing commit was made. A disagreeing commit was refused with `COMMIT REFUSED (1)`, the `why:` line, `INDEX_PIN_MISMATCH modules/tickets/billing/README.md row 5` and the `fix:` line. `py -3 .githooks/index_pins.py --write`, staging the index and committing again worked, and `status` then printed `HOOKS ON`. An engineer can follow the refusal. A person who is not an engineer meets two obstacles, which S88-07 describes.

### Findings

| id | severity | class | location | finding | smallest fix |
| --- | --- | --- | --- | --- | --- |
| S88-01 | high | IMPLEMENTATION_DEFECT | `release-edits/88/index_pins.py`, `judge_tree` (its header test `lineno + 1 < len(lines) and is_separator(lines[lineno + 1])`) and `scan` (its header guard `_looks_pinned`, which knows only commit pins) | A separator line under a content row hides that row and every row below it. I committed an index whose two content rows were both stale, with one line `\| --- \| --- \| --- \| --- \| --- \|` under the first row. The commit check printed `COMMIT PASS 0`, the commit was made, the CI line on the tip printed `COMMIT PASS 0`, and `--check` printed `drift=0 files=0 defects=0` (`R88-1_attack5.txt` 5a). Reference section 2 (item B) defines a header as "a header row with a `revision`, a `digest` and a `leaf` cell", but both readers take any row followed by a separator as a header and then skip the rest of the table. This is a way round the gate by an ordinary edit, and it is not in `not_built` (leaf category row 3, 權限繞過). | In both readers, never take a row as a header when its revision cell under the open header is a content cell; this extends the guard `scan` already applies to commit pins. Add the case `test_a_separator_line_under_a_content_row_does_not_hide_the_rows` (`R88-1_cases/test_r88_1_cases.py`, red at the candidate) in a closure revision. |
| S88-02 | medium | TICKET_DEFECT | the bundle's `tests/test_project_hooks_commit.py` and `tests/test_index_pins_content_kind.py` | The bundle pins none of four required behaviours: each of my counter-mutations left every bundle case green (`R88-1_mutations.txt`). CM-A drops the leaf blob from the key of a left-out row; 21 of 21 commit cases pass, yet a merging pull is then let through when this clone's side changed the same leaf, which reference section 3 and revision04's `not_built` say is refused. CM-B removes the repository-path branch of `resolve_in_tree`; 37 of 37 cases pass (leaf category row 1, "a leaf cell resolved as a repository path"). CM-C makes the hook refuse only on exit 1, so a fault of the check lets the commit through; 21 of 21 pass (reference section 3 item 7, decision 16, category row 6). CM-D accepts the kind cell only with backticks; 37 of 37 pass (category row 4, "with and without backticks"). CM-A and CM-C would let through what must be refused (`CodeReview.md` §5 rule B). The leaf's TDD table names these cases, but the frozen tests lack them, and the seat could not add a test (`implementation-tdd.md`: a missing category is a `TICKET_DEFECT`). | Add the four cases in `R88-1_cases/test_r88_1_cases.py` to the bundle's files in a closure revision. Each is built with the bundle's helper, is green at the candidate (`R88-1_cases_at_candidate.txt`) and turns red under its counter-mutation. |
| S88-03 | low | IMPLEMENTATION_DEFECT | `release-edits/88/index_pins.py`, `Repo.staged_digest` | When a content row's leaf is a gitlink (mode `160000`), `--check` and `--write` end in a tool fault, exit 2 (`git cat-file blob <commit id> failed with exit 128`), so the `--write` that a refusal tells the person to run cannot run. For the same leaf the commit kind gives `SKIP_NO_BLOB` (exit 1) and `--tree` gives `INDEX_PIN_NO_LEAF` (exit 1) (`R88-1_attack3.txt` 3d). A row of an index is data, not a failure of the tool. Reading it as a fault takes a red for a fault (R4-2), and reference section 1 says a content row is judged against "the blob that `git ls-files -s` lists". | `staged_digest` keeps only stage-0 entries of a blob mode (`100644`, `100755`, `120000`), and a gitlink is reported with the existing code `SKIP_NO_BLOB`, as the commit kind reports it. Add the case `test_a_content_row_whose_leaf_is_a_gitlink_is_a_red_not_a_fault` (red at the candidate) in a closure revision. |
| S88-04 | medium | TICKET_DEFECT | reference section 3 ("Every other move is judged") and section 7; the leaf's `not_built` and "Not in this ticket" | A push into the clone runs no hook. git runs the hooks of a push in `$GIT_DIR`, where the relative `core.hooksPath .githooks` names no file. `git push . <commit>:refs/heads/self` and a push from a second clone into this non-bare clone each created a branch at a disagreeing commit, exit 0. `GIT_TRACE` showed no `reference-transaction` start for the push, while `git branch` started it for `preparing`, `prepared` and `aborted` (`R88-1_attack1.txt`, the trace in the run log). The reference says every other move is judged, and section 7 does not name this way round. | Add one sentence to section 7 and one `not_built` entry naming a push into the clone, `git push .` included, as not held. No mechanism is needed: decision 6 has already refused an absolute hooks path. |
| S88-05 | low | TICKET_DEFECT | reference section 3, the paragraph on a linked worktree; section 4, the "What to do" sentence | Two sentences of the reference disagree with the scripts. Section 3 says `status` in a worktree whose branch lacks the hook files "says `OFF FILE_MISSING`", but the script, section 5's table, decision 6 and `test_status_in_a_worktree_whose_branch_lacks_the_hook_files` all give `OFF NOT_INSTALLED` and no `FILE_MISSING` there. Section 4 tells `PROJECT_HOOKS` to "add the check … or move them into .githooks", for files that are already in `.githooks`. The script prints `move it elsewhere or set the path yourself first`, and no test pins that wording. | Correct the two sentences to what the scripts print. |
| S88-06 | medium | IMPLEMENTATION_DEFECT | `release-edits/88/index_pins.py`, `_run`, `check_tree`, `leave_out_remote_rows`, `RedRow`; `release-edits/88/project_hooks.py`, `parse`, `write_file` | `AGENTS.md` P0 (source type) is broken in two ways, and the strict checker passes (T1). (1) `--moved-from` travels inward as a raw string whose all-zeros value means "no old commit". `check_tree` resolves it with `git rev-parse` but discards the answer and passes the raw string on to `leave_out_remote_rows`, which tests the convention `_all_zeros(old)` twice and hands the raw name to `rev-list` and `merge-base`. The raw `--tree` name likewise reaches `ls-tree` and `rev-list` instead of the resolved id. (2) The new finite domain states are bare `str`: `RedRow.code` (three codes), `write_file`'s `WROTE`/`UPDATED`/`KEPT`, and `parse`'s command compared in `main`. This is the shape the earlier reviews of this wave found. | At the boundary, resolve REV to its object id and OLD to `str \| None` (`None` for all zeros), and pass only those inward. Give the three codes, the three write states and the command `Literal` or `Enum` types. No mechanism. |
| S88-07 | low | TICKET_DEFECT | reference section 2, the first `fix:` line (and the same words in `tickets-index-template.new`) | A person who is not an engineer cannot follow the refusal as written on this host. Run in Git Bash exactly as written, `.githooks/index_pins.py --write` exited 49 with the Microsoft Store message, because the line names no Python, while the hook itself had found `py -3` (`R88-1_walk.txt`). The line also opens with the clause for a digest cell that has no hash, which is not the usual case (a stale digest). T4 (a) and decision 16 promise a refusal that gives the fix. | In a closure revision, write the line with its interpreter, as section 6 does (for example `run py -3 or python3 .githooks/index_pins.py --write`), and put the rare clause last. The frozen `FIX_MISMATCH` changes with it. |
| S88-08 | low | EVIDENCE_DEFECT | `88-impl-out/RETURN.as-returned.md`, STATEMENT | Two parts of the statement do not match the evidence. It says "VERIFY was run after F1 and is the last capture", but `C1.txt` (17:57:05), `P1.txt` (18:04:57), `T1.txt` (18:05:03), `P9.txt` and `E1.txt` were written after `VERIFY.txt` (17:27:54). The captures are still of the candidate, because the branch has one commit. The residue list also leaves out the cache that the seat's own P1 wrote inside its worktree, `skills/johnny-project-takeover/scripts/__pycache__/` (14:49, still there in `slot-02`), which `implementation-authority.md` rule-seat-residue asks the seat to remove or list. | In the next return, the statement says which captures came after VERIFY, and the seat removes the cache from its worktree. |
| S88-09 | low | OUT_OF_SCOPE_HARDENING | reference section 2, "The rows judged" | The commit check silently leaves out two kinds of row, as the reference allows. A stale content row with one cell more gave `COMMIT PASS 1` where `--check` reports `ROW_SHAPE_MISMATCH`, and a stale row whose revision cell reads `same commit` gave `COMMIT PASS 1` where `--check` reports `STALE` and `SKIP_NO_HASH_IN_CELL` (`R88-1_attack5.txt` 5b, 5c). The CI line does not catch either. | Hand over to the reopening of this ticket for items F and G: at a commit, a row with the header's revision cell but the wrong shape, or a revision cell that is neither kind, becomes a red. |

### Notes (not findings)

- `SOURCE_VERSION = "0.6.0+ticket-88"`. Reference section 4 says the mark's `source` is "the plugin version the files came from, a string". The only case that reads the mark asserts a non-empty string, and decision 10 gives the real value to the release ticket. Until that release, a mark written by the candidate names a version that does not exist. Nothing is published (V1), so this is not a finding now. The release ticket must set it.
- Question for the owner, with my recommendation, on S88-04. Should a push into a clone be judged at all? Judging it would take an absolute `core.hooksPath`, which decision 6 refused. I recommend naming it as not held, as S88-04 says.
- `status` printed `HOOKS ON` after the hook's committed mode was dropped to `100644` (`R88-1_attack4.txt` 4h). On this Windows host the hook still ran. On a POSIX checkout, git ignores a hook file that is not executable, so the gate would be off while `status` says on. I did not measure this, because this host is Windows. It is for the next ticket, which reads `status`.
- Install in a project that ignores `.githooks/` writes the four files, then fails with exit 2 at `git add`, and every later run fails the same way. git's message names the cause, and the clone's setting stays unset (`R88-1_attack4.txt` 4e). This is a fault, as section 4 says.
- `OVER_PROCESSED`. F0 and F1 ran 40:53 and 57:47, and the 40 mutations ran from 16:17 to 17:24 by their capture times. I see no other cause in the captures.
- The time of decision 2 is confirmed: a judged commit costs about 1.0 to 1.1 s on this host against about 60 ms without the hook (item 13). That is above the 0.3 to 0.7 s the owner was first told, which decision 2 already says.

### Residue

- I removed, by full path, every entry I made in `C:/Users/User/Desktop/Johnny_AI_Skill/.worktrees/88-review-scratch/`. These were the fixtures `R88-1_a1`, `R88-1_a1clone`, `R88-1_a1wt2`, `R88-1_b1`, `R88-1_b1.git`, `R88-1_b1mate`, `R88-1_b2`, `R88-1_b3`, `R88-1_b4`, `R88-1_b5`, `R88-1_c1`, `R88-1_c1.git`, `R88-1_c1mate`, `R88-1_c2`, `R88-1_d1` to `R88-1_d9` with `R88-1_d2wt` and the side files `R88-1_d6-lock-moved`, `R88-1_d7-hook-moved` and `R88-1_d9-config-before`, `R88-1_d3 with space`, `R88-1_d4.git`, `R88-1_e1`, `R88-1_walk` and `R88-1_timing`, the files `R88-1_gitconfig` and `R88-1_timing-gitconfig`, the folder `R88-1_home`, and the mypy cache `R88-1_mypy`. The scratch folder is empty. The runner removed its own base clone after `red`.
- I removed `skills/johnny-project-takeover/scripts/__pycache__/` from the working copy. My cell P1 wrote it at 18:19:21. `git status --porcelain --ignored` in `slot-01` is empty, and HEAD is the candidate.
- No process of mine is running. I made no clone, worktree or folder copy of the project, ran no `git config` outside the scratch fixtures, installed the hook nowhere but the scratch fixtures, and pushed and committed nothing outside them. One `git fetch -q origin` in the working copy changed no ref: the reflog of every remote-tracking ref has no entry from it.
- I left the output folder as it is.

### Disposition (control plane, 2026-12-29)

The verdict is recorded as returned. Looked at when the seat returned: its working copy printed nothing for `git status --porcelain --ignored` and stood at the candidate; its scratch folder was empty; `SECTION.md` has the digest the seat reported and no CR byte; this repository's own `core.hooksPath` is the value it had before, and no global value is set.

| Item | Class | Disposition |
| --- | --- | --- |
| S88-01: one separator line under a content row hides that row and every row below it from the commit check, from CI's line and from `--check` | `IMPLEMENTATION_DEFECT` (high; a way round the gate) | Corrected in the next closure revision with the reviewer's smallest fix, pinned by the reviewer's case, which is red at the candidate |
| S88-02: four required behaviours have no case in the bundle | `TICKET_DEFECT` | The control plane's: the next closure revision's bundle carries the reviewer's four cases, each with a mutation |
| S88-03: a content row whose leaf is a gitlink ends `--check` and `--write` in a tool fault | `IMPLEMENTATION_DEFECT` (R4-2) | Corrected in the next closure revision with the reviewer's smallest fix and its case |
| S88-04: a push into the clone runs no hook, and the reference does not say so | `TICKET_DEFECT` | The owner's question (below). The next closure revision is drafted with the reviewer's recommendation, one sentence of the reference and one `not_built` entry, and is not dispatched before the owner has answered |
| S88-05: two sentences of the reference disagree with the scripts | `TICKET_DEFECT` | The two sentences are corrected in the next closure revision |
| S88-06: `--moved-from` and `--tree` travel inward as raw strings, and the new finite states are bare strings | `IMPLEMENTATION_DEFECT` (`AGENTS.md` P0) | Corrected in the next closure revision with the reviewer's smallest fix. It is the third new script of this wave with this defect (tickets 85, 87 and 88): from now on every dispatch of the control plane states the rule in its contracts |
| S88-07: the first `fix:` line names no Python and cannot be run as written on this host | `TICKET_DEFECT` | The line names its interpreter in the next closure revision; the frozen text of the cases and the kept edit change with it, and the owner's read-back shows the new line |
| S88-08: the statement says VERIFY is the last capture, and leaves out a cache in the worktree | `EVIDENCE_DEFECT` (`RETURN_UNTRUE`) | No capture is wrong: the branch holds one commit. The dispatch of the next closure revision tells the seat to say which captures came after `verify` and to leave no cache in its working copy |
| S88-09: at a commit a row of the wrong shape, or with a revision cell that is neither kind, is left out in silence | `OUT_OF_SCOPE_HARDENING` | Not blocking. Handed to this ticket's reopening for items F and G, as the reviewer says; named in the next closure revision's list of what is not built |
| Notes: `SOURCE_VERSION` names a version that does not exist until the release sets it; `status` says on for a hook file that is not executable on a POSIX host (not measured here); `install` in a project that ignores `.githooks/` fails at `git add` every time | Notes | The first is the release ticket's, as decision 10 says. The second and third are named in the next closure revision's list of what is not built and handed to the ticket that reads `status` |
| The seat ran `mutate` before `verify` | Control plane | The reviewer: no capture is affected, the runner's clones are made at the candidate |
| Seat token use | Control plane | The implementation seat: output 95145, processed 32530524, over the 24000000 expected (the waits for the host lock). The review seat (106 calls): input 216, cache write 358371, cache read 26012722, output 118251, processed 26371309, over both expectations (110000 and 23000000): 62 cases, 40 patches, three script files and five attack scripts in one review. Each ran with the model and effort its profile names. Both are facts for T18; neither blocks |

**Why a new closure revision.** As for ticket 87: the acceptance tests of a spec bundle are the control plane's and frozen, the boundary gives the seat no test file, and four findings are defects of the ticket itself. So the control plane writes closure revision05 with bundle `88-2`: the reviewer's six cases, the corrected reference, the three corrections of the code named in the leaf. Its first review is the initial review of revision05. The candidate `ceb8a5da` is not merged; its branch stays, and its three script files are the starting material of revision05's seat.

**The owner's question (S88-04).** A push into a clone, `git push .` among them, moves a branch without the hook running, because git looks for the hooks of a push in the repository folder, where the relative hooks path names nothing. A: say so in the reference and in the list of what is not built, and let the guard of an agent's shell command (ticket 89) refuse such a push by an agent (the reviewer's and the control plane's recommendation; no new mechanism here). B: make the hook run for a push too, which needs an absolute hooks path, the thing decision 6 refused because it breaks when the folder moves and in a second worktree.

## Before the review of revision06 (control plane, 2026-12-30)

Closure revision06 was dispatched with bundle `88-2` (manifest sha256 `9962a3c9c4e83a7aef211f6ea6ab6ad5e8117d0c20629a20480f69b25e4714f5`) by `doc/handoffs/2026/workflow-governance/dispatch/JAS-88-2.yaml`. The implementing seat (run `JAS88-2`, profile `implementation-standard`, model `claude-sonnet-5-5`, effort high) returned `COMPLETED` with the candidate `28b170ad83ca80433c0787fd2d9cdea50127c272`, one commit on the base `5f8737f08cd33e3c31806d136ddfa0fb09e54c09`, pushed to `cp/wave3-88-commit-gate-r5`. Before the review the control plane looked, by its own commands and by reading:

- The seat's working copy `.worktrees/slot-02` printed nothing for `git status --porcelain --ignored`, and its scratch folder was empty. The remote branch points at the candidate. The commit has the dispatch's subject, the identity the dispatch names and a trailer naming the model that worked. The change is fourteen added files, the lines of the leaf's D1.
- `CHECK.txt` (the last line `EFFORT OK high`), `RED.txt` (`69 failed`, `RED VALID`), CI run 52730753815 read back with `gh run view` (both jobs `success`), X1 and X2 equal byte for byte.
- Each of the 49 mutation patches was read beside its sentence, and each of the 49 captures was read: every patch changes one of the three script files and no test, is the change its sentence names, and every named case fails by an assertion; no capture holds a syntax or an import error. M29 changes two lines of the hook where M30 and M32 change one each; M41, M42 and M49 name one case. The request asked the reviewer to judge both.
- P9 on the receipt as the seat returned it (`RETURN.as-returned.md`): `receipt defects: 0`. The `USAGE` cell was then appended to `RETURN.md` from the host's record, and E1 on both copies printed `cells=63 defects=0`. `usage_report.py`: `seat:implementation-standard/JAS88-2 … output=88439 processed=44056485 OVER_PROCESSED` (the expectation is 24000000 processed; 184 calls). Three implementation seats ran at once behind one full-suite lock; this seat's first F1 ended at the runner's lock wait of 3600 s and was run again (F0 46 minutes, F1 56).
- What the seat itself reports as off the dispatch: `verify` and `mutate` ran while F1 waited for the lock; `git push -u` wrote the branch's two upstream values into this repository's configuration. The control plane read the configuration: `core.hooksPath` is `.githooks` as before, no global value is set, the default hooks folder holds only samples, and the hook of this ticket is installed nowhere in this repository.

The review request named the review as the initial review of closure revision06 (`.worktrees/88-review-out/R88-2_BRIEF.md`, not tracked), in the working copy `.worktrees/slot-02`, detached at the candidate. Under order item 0an of `REQ-20261120-044` it forbade the reviewer any clone, worktree or folder copy of the project, the runner's own clones and fixture repositories in its scratch folder aside. While the review ran, another review seat's pytest run, with its temporary folder inside this work tree, ran the program of ticket 90 on this checkout (recorded in `90-fixed-working-copy-slots-code-review.md`); the control plane told this reviewer at once to keep pytest's temporary folder at the host's default and to run the scripts under review only on fixtures with their own `git init`. The reviewer's Residue says what it did.

Looked at when the reviewer returned: its working copy printed nothing for `git status --porcelain --ignored` and stood at the candidate; its scratch folder was empty and nothing with its run id was left in the host's temporary folder; `SECTION.md` has sha256 `2c9adf41…` and no CR byte; this checkout's `git status` is clean, `.githooks` holds only `pre-push`, `core.hooksPath` is `.githooks`, and the worktree list is the main worktree and three slots.

## Code review of closure revision06 (initial review), independent `ticket-review` seat

- Run id: `R88-2`; profile `ticket-review`; effort high; model `claude-opus-5-5`.
- Ticket: `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, closure revision06 with bundle `88-2`, process tier strict. Label fixed by the request before the review: initial review of closure revision06 (`CodeReview.md` §5, rule-review-label). The record already holds round 1 (R88-1 on revision04), so this block is `round: 2`.
- Candidate: `28b170ad83ca80433c0787fd2d9cdea50127c272` (branch `cp/wave3-88-commit-gate-r5`). Base: `5f8737f08cd33e3c31806d136ddfa0fb09e54c09`.
- Working copy: `C:/Users/User/Desktop/Johnny_AI_Skill/.worktrees/slot-02`, detached at the candidate. I restored it to the candidate after every change.
- Captures: `C:/Users/User/Desktop/Johnny_AI_Skill/.worktrees/88-review-out/`, every file named `R88-2_*`. The cases for the control plane are in `R88-2_cases/test_r88_2_cases.py`. The fixture scripts that produced the attack captures were in my scratch folder and are now removed (see Residue). Each capture holds what its script printed.
- References read for this ticket (`CodeReview.md` §2):
  - Applicable: `review-checks.md` (with its reviewer counter-mutation rule), `specification-ticketing.md`, `implementation-authority.md`, `implementation-tdd.md`, `security-boundary.md` (the command writes one git setting in a target clone), `language-policy.md`, and `adversarial-review.md` (I ran the attacks below myself, with no helper).
  - Not applicable, one reason each:
    - `xss-review.md`: there is no browser, WebView or DOM input (the leaf's XSS row).
    - `delivery-profile.md` beyond the profile line: one seat, no fan-out, no POC and no staging.
    - `model-role-routing.md`: this run has no handover, sleep or escalation.
    - `ticket-decomposition.md`: an initial review has no low-model admission and no convergence replan.
    - `ui-design-handoff.md`: there is no UI.
    - `artifact-tree-routing.md` and `agent-context-lifecycle.md`: the diff is fourteen added files under `release-edits/88/` and `tests/`, with no artifact tree or Agent Context change.
    - `requirement-lineage.md`: the diff has no PRD or CHG file.
    - `module-catalog-routing.md`: the diff has no module card.

### Verdict

The candidate does what revision06 asks. Every cell I ran again and the CI run read back as the seat reported them. The corrections of R88-1 are in the code.

The two readers still leave a content row unjudged whenever the row is not inside what they take to be a table. Three kinds of line end the table for both readers: a line that does not start with `|` (Markdown still shows the lines after it as rows of the same table), a blank line, and an HTML comment. Any stale or zero-digest content row after such a line passes the commit, the CI line and `--check` in silence (S88-10). In the same place, a row with a commit pin is reported as `ORPHAN_PINNED_ROW`. The closure does not say what ends a table, and its list of what is not built does not name this. So it goes back to the control plane as a ticket defect: it lets through a commit that must be refused.

Two behaviours that the leaf names have no case. My counter-mutations left every bundle case green for each (S88-11, S88-12). The P0 type rule is applied to REV and OLD but not to the other values git prints that travel inward (S88-13).

Cell MH holds on a quiet host. The median is 1042 ms against the leaf's limit of 1500 ms.

The verdict is `CHANGES_REQUESTED`.

```review-verdict
candidate: 28b170ad83ca80433c0787fd2d9cdea50127c272
verdict: CHANGES_REQUESTED
round: initial
closure_revision: revision06
reviewer: ticket-review seat R88-2 (claude-opus-5-5, effort high)
reviewed_at: 2026-12-30
```

```rework-record
candidate: 28b170ad83ca80433c0787fd2d9cdea50127c272
round: 2
kind: INITIAL
verdict: CHANGES_REQUESTED
causes: CONTROL_PLANE_RULE,IMPLEMENTATION_DETAIL
```

### What I checked and found correct

1. **Admission** (`R88-2_admission.txt`).
   - The manifest in the control plane's checkout has sha256 `9962a3c9…14f5`. The confirmation record's `manifest_sha256` and the dispatch's `manifest_sha256` hold the same value, and so does the leaf's state row at `cp/wave3`.
   - The manifest's `base` (`5f8737f0`), `branch` (`cp/wave3-88-commit-gate-r5`) and `ticket.revision` (6) agree with the candidate's parent, with the remote branch (`git ls-remote` shows it at the candidate) and with the leaf's Closure revision row.
   - Between the candidate and `cp/wave3` (`0d9e1c47`), the bundle and the leaf differ in three things only: `base`, `branch` and the state row.
   - The commit has the dispatch's subject and identity, and a trailer naming the model that worked.
   - The leaf's boundary block and `Acceptance Closure Set` (items A to E) are the ones the dispatch names.
2. **Diff and bytes** (`R88-2_admission.txt`, `R88-2_D1.txt`).
   - The diff is exactly the fourteen `A` lines of the leaf's D1, all `create` paths of the boundary block.
   - No added file holds a CR byte.
   - `release-edits/88/reference-transaction` is `100644`, as the Mode bullet fixes it.
   - The four test files and the eight data files have the manifest's sha256, and they equal the bundle in the control plane's checkout byte for byte.
3. **Red at the base, by my own run** (`R88-2_red/RED.txt`). The runner's `red` with `--scratch` and `--run-id R88-2` collected 69 tests and reported `69 failed` and `RED VALID`, exit 0. Every failure was `AssertionError: the file does not exist`. The runner removed its own clone.
4. **The cells, run again in my working copy.**
   - P1: `570 passed, 1 skipped, 1582 subtests passed`, exit 0, the seat's counts (`R88-2_P1.txt`).
   - T1: `Success: no issues found in 6 source files` with mypy 2.3.0 (`R88-2_T1.txt`).
   - D1: the leaf's fourteen lines exactly.
   - L1: `LINT PASS` (`R88-2_L1.txt`).
   - V1: `verified c25dfa86…62d3`. This is `refs/heads/publication-0.6.0` and the pin in `.claude-plugin/marketplace.json` (`R88-2_V1.txt`).
   - X1 and X2: equal byte for byte, each `drift=0 files=0 defects=1 indexes=2`, exit 1 (`R88-2_X1.txt`, `R88-2_X2.txt`). Their text equals the seat's X1. The seat's file differs only in its line ends.
   - F0 and F1, read from the seat's captures:
     - F0: `1 failed, 3659 passed, 8 skipped` (3668 collected).
     - F1: `1 failed, 3728 passed, 8 skipped` (3737 collected).
     - The difference is the 69 new cases. Both failures are the same case, `test_acr2_linux_requires_an_actual_linux_kernel_and_backend`, a row of `ci/registered-failures.json`, so F1 ⊆ F0.
5. **CI run `52730753815`**, read back with `gh run view` (`R88-2_C1_view.json`, `R88-2_C1_linux.log`, `R88-2_C1_windows.log`).
   - The head is the candidate, and both jobs succeeded. The ownership step printed `OWNERSHIP PASS` on both. `Compare failures with the registered list` succeeded on both and printed no mismatch line.
   - Linux: `4 failed, 3670 passed, 65 skipped`. The four failures are:
     - `test_acr1_windows_movefileex_final_window_qualifies_no`;
     - `test_every_owned_path_derives_from_base`;
     - the two subtests `source='override'` and `source='default'` of `test_override_and_default_resolution`.
     All three test ids are rows of `ci/registered-failures.json`, and none is a case of this ticket.
   - Windows: `1 failed` (`test_acr2_linux…`, registered), `3733 passed, 3 skipped`.
   - Against run `52515514329` at `2364902e` (`R88-2_C1_baseline_runs.txt`) (the base's tests plus the frozen bundle): Linux had `3601 passed, 65 skipped` and Windows `3664 passed, 3 skipped`, with the same failure sets. The base's own run `52515448063` failed on Windows by one unregistered timing case of `test_gate_preflight.py`, which is not a case of this ticket.
   - So each system gained exactly 69 passes and kept its skip count. The three test files and the helper hold no skip or platform condition (`grep` for `skip`, `xfail`, `sys.platform`, `os.name`). All 69 cases ran and passed on Linux and on Windows, and none was skipped.
   - The jobs publish no junit file, so I read this from the counts, not case by case.
6. **Receipt.**
   - P9 on `RETURN.as-returned.md` printed `--- receipt defects: 0`, exit 0 (`R88-2_P9.txt`).
   - E1 with the leaf's arguments on both copies printed `cells=63 defects=0`, exit 0 (`R88-2_E1_RETURN.as-returned.md.txt`, `R88-2_E1_RETURN.md.txt`, run again on a clean working copy).
   - Each of the 63 raw blocks of the as-returned receipt equals its capture in `88-impl-out/` (`R88-2_receipt_blocks.txt`).
7. **The statement's deviations.**
   - (1) `VERIFY.txt` (19:42) is older than `M01.txt` to `M49.txt` (19:45 to 21:20), `F1.txt` (20:40) and `C1.txt` (21:01). The runner's `mutate` builds its own clone at `--candidate`, and the branch holds one commit, so every capture is of the candidate. None is of another commit.
   - (2) `.git/config` of the shared repository holds `[branch "cp/wave3-88-commit-gate-r5"]` with `remote` and `merge` (lines 85 to 87). `core.hooksPath` is `.githooks` (line 9). `.git/hooks` holds no hook, and `slot-02` has no worktree configuration. See Notes.
   - (3) `C1.txt` agrees with my own reading of the run.
   - (4) I read all four Linux failures by name (item 5).
8. **The 49 patches** (`R88-2_patches.txt`).
   - Each applies to the candidate with `git apply --check`.
   - Each changes one file: `index_pins.py` 24 times, `project_hooks.py` 13 times and `reference-transaction` 12 times. None changes a test.
   - Each Python patch, applied to a copy of its file in a plain scratch folder, parses with `ast.parse`.
   - Each capture ends `MUTATION RED`, names its case among the `FAILED` lines, and fails by an assertion with no syntax or import error.
9. **Mutations applied by hand** in the working copy (`R88-2_byhand.txt`). For each I ran the named file whole, then restored the file with `git restore --source=HEAD` and checked that its sha256 equals HEAD's.
   - M29: `6 failed, 20 passed`, the named case among them.
   - M30 (M29's first line alone), run on M29's named case: `1 failed`.
   - M49: `1 failed, 25 passed`, the named case.
   - M47: `1 failed, 16 passed`. The named gitlink case failed with the old fault, `git cat-file blob … failed with exit 128`.
   - M43: `1 failed, 25 passed`, the named case.
   - After each, `git status --porcelain` was empty. Notes say what M29, M41, M42, M49 and the look-alike captures show.
10. **Closure items, one to one.**
    - A: the content pin, the eight cases of `test_index_pins_content_kind.py` beside the usage and fault cases.
    - B: the check of a commit, the code, row, `why:` and `fix:` lines asserted literally by the refusal cases.
    - C: the hook, with the pull, move, rebase, worktree, fault and missing-Python cases.
    - D: `install` and `status`, the 21 cases of `test_project_hooks_install.py`.
    - E: the CI line, `test_the_ci_command_judges_the_tip_in_a_clone_of_depth_one_without_hooks`.
    - Each case asserts what a person sees (exit, lines, the branch tip, the staged files). The seat's 49 mutations and my three counter-mutations below show which assertions bite.
11. **My own counter-mutations**, through doors other than the seat's (`R88-2_counter.txt`, unfiltered pytest summary lines, each file restored exactly).
    - CM-B resolves REV with `^{tree}` instead of `^{}` (S88-06's code). Three pull cases failed, so this is pinned.
    - CM-A and CM-G turned no bundle case red (S88-12, S88-11).
12. **Attacks on the hook as git runs it**, in scratch fixtures, each with its own `git init`, an empty global configuration (`GIT_CONFIG_GLOBAL` a scratch file) and `GIT_CONFIG_NOSYSTEM=1` (`R88-2_attack_hook.txt`, `R88-2_attack_hook2.txt`).
    - **Refused** with `COMMIT REFUSED (1)`, the branch not moved: a disagreeing `commit`, `--no-verify`, `-a --no-verify`, `--amend`, `branch`, `branch -f`, `update-ref`, `checkout -b`, `switch -c`, `checkout -B`, `reset --soft` and `--hard`, `merge --ff-only`, `merge --no-ff` of a local branch, `cherry-pick`, `rebase`, `worktree add -b`, `fetch .` into a local branch, `update-ref --stdin` with a good and a bad ref (neither written), `update-ref` through a symbolic branch, and a branch `refs/heads/-dash`.
    - **Shell characters in ref names**: branches named `x$(id)`, `x;id`, ``x`id` ``, `x&&id` and `x'q` were refused by the check. No shell command ran, because the hook uses a ref name only in `case`. Names with `"`, `|` or `>` are refused by the Windows file system before the hook.
    - **Not judged, as the reference says**: `stash` and `stash pop`, `tag`, a detached commit, `notes`.
    - **sha256 objects, an unborn repository and a shallow clone of depth 1**: each refused the disagreeing commit and made the agreeing one. `--moved-from` with 64 zeros was accepted.
    - **A replace ref** (`git replace <bad> <commit the remote holds>`) does not get a commit past the hook: `git rev-list` still prints the replaced id, and `index_pins.py` ignores replace refs (`--no-replace-objects`).
    - **The states git gave the hook for one commit** were `preparing`, `prepared`, `committed`, `preparing`, `aborted`, `prepared` and `committed`. Only `prepared` is judged.
    - **These pass, and each is named in `not_built`** (entries 15 and 22): a hand-written remote-tracking ref in the same `update-ref --stdin` transaction; a push to a folder remote and then a branch at that commit; `git push .`.
13. **index_pins.py on its own** (`R88-2_attack_pins.txt`).
    - `--tree` with an annotated tag or a tree id: `COMMIT PASS 2`.
    - A blob id, a bad name, a `--moved-from` that is a tree id or a bad name: exit 2 with nothing on standard output.
    - `--tree -x`: exit 3.
    - `--moved-from` with 40 zeros, with `0`, or with a commit that is not an ancestor: still exit 1 on a red tree.
    - With a remote-tracking ref present, `--tree <tree id of a red commit> --moved-from <commit>` gives exit 1, not a fault. So the three exit classes are never taken for one another (R4-2).
    - A CRLF index with a leaf path holding a space and non-ASCII characters was judged in both modes, and `--write` kept CR LF on all 8 lines.
    - A gitlink leaf is `INDEX_PIN_NO_LEAF` at a commit and `SKIP_NO_BLOB` in `--check` (S88-03).
    - The published behaviour is unchanged: X1 and X2, P1's `tests/test_gate_index_pins.py`, and `test_the_existing_tests_pass_unchanged_against_the_new_script`.
14. **project_hooks.py** (`R88-2_attack_install.txt`).
    - A global `core.hooksPath` of `/dev/null` made install refuse `HOOKS_PATH_OTHER` and status print two `OFF` lines. A global `.githooks` gave a full install with the local value set.
    - A worktree configuration value was refused.
    - Install in a linked worktree wrote that worktree's files and the common setting. Status said `OFF NOT_INSTALLED` in the main worktree and `HOOKS ON` in the linked one.
    - A `--repo` that is a subdirectory with spaces and `ä` worked. Running it twice printed `KEPT` on every line.
    - The configuration diff is the one line `hooksPath = .githooks`, and the global file stayed 0 bytes.
    - A hand-changed hook gave `STALE` with `HOOKS ON` from status, and `CHANGED_COPY` from install.
    - A bare repository gave exit 2.
    - With an `index.lock`, install failed at `git add` with exit 2 after writing the files and the mark. The next run printed `KEPT` and finished.
    - A project that ignores `.githooks/` gave exit 2 with the files left and no setting (`not_built` entry 20).
15. **Cell MH** (`R88-2_MH.txt`, the script `R88-2_timing.py` as its capture describes it).
    - Part one, the patches by hand, is item 9.
    - Part two, the time, was measured as the leaf's bullet states it. The scratch project had its own `git init`, an empty global configuration and `GIT_CONFIG_NOSYSTEM=1`, and one index `modules/tickets/billing/README.md` of thirty content rows and thirty leaves. It was turned on with the candidate's `install`, and that commit was made. Then came five commits, each changing one leaf and its row's digest, each timed as the wall time of the `git commit` process.
    - Series 3, with no host lock held: 1042, 1011, 1011, 1214 and 1063 ms, **median 1042 ms**, within 1500 ms. Five commits made the same way with `-c core.hooksPath=/dev/null` took 59, 61, 60, 520 and 68 ms, median 61 ms.
    - Versions: git 2.54.0.windows.1; the hook found `py -3` = Python 3.11.9. The check of the tip printed `COMMIT PASS 30`.
    - Series 1 and 2 ran while another seat held `jas-fullsuite.lock`. Their medians were 2866 ms and 1640 ms, with medians of 508 ms and 520 ms for commits without the hook (eight times series 3). They measure the host's load, not the hook, and I do not count them as the cell.
16. **The S88-01 correction** against the ways round it that a separator line opens (`R88-2_attack_tables.txt`).
    - Both readers judge a stale row after a second header.
    - A row with leading spaces is judged.
    - An escaped bar in the leaf cell makes the row the wrong shape: `ROW_SHAPE_MISMATCH` in `--check`, and at a commit the row is left out as `not_built` entry 18 says.
    - A row with fewer cells, followed by a separator line, makes a header (`not_built` entry 21).
    - The bundle case pins the separator under a content row and under a commit pin (M41, M42, M49).
    - Lines that end the table for reasons other than a separator are S88-10.
17. **The other corrections of R88-1, against the code, the case and the reference.**
    - S88-02: four cases, M43 to M46.
    - S88-03: `Repo.staged_leaf` with `StagedKind.NOT_A_BLOB` gives `SKIP_NO_BLOB` and leaves the index file unchanged in `--check` and `--write`, exit 1 (M47 by hand).
    - S88-04: reference section 7's last bullet and `not_built` entry 22. I measured `git push .` moving a branch.
    - S88-05: reference section 3 says `OFF NOT_INSTALLED`. Section 4 gives the `PROJECT_HOOKS` line as printed. M48 and the case pin it.
    - S88-06: `resolve_revisions` turns REV and OLD into `ObjectId` and `ObjectId | None` at the boundary, and only those reach `judge_tree`, `tree_blobs` and `leave_out_remote_rows`. `RedCode`, `WriteState` and `Command` are Enums and are used as types. `Refusal` and `Off` are Enums used for their values. See S88-13.
    - S88-07: the first `fix:` line names `py -3` and then `python3` or `python`. I ran it word for word in Git Bash (item 21).
    - S88-09 and R88-1's notes: `not_built` entries 18 to 20.
18. **Reference `project-hooks.md` against the three files, sentence by sentence, in both directions.** Sections 1 to 7 say what the scripts and the hook do, apart from the points in Notes. No script behaviour is left unsaid, apart from two:
    - the hook's silent `exit 1` when `git rev-parse --show-toplevel` fails;
    - `index_pins.py` drops `GIT_CEILING_DIRECTORIES` for its git children (existing behaviour).
19. **The kept edits** (`R88-2_kept_edits.txt`).
    - Each `.old` occurs exactly once in its published file at the candidate, at `0d9e1c47` and at the remote tip `f118e27e`: `workflow-ownership.old` in `Workflow.md`, `agents-ownership.old` in `AGENTS.md`, and `tickets-index-template.old` in `template/modules/tickets/README.TEMPLATE.md`.
    - The two ownership `.new` texts add one exception: the hook and its check script written into `.githooks/` by `install`, as the project's own files.
    - The template's `.new` adds the three columns, a row of `same-commit` and 64 zeros, and one paragraph whose steps and interpreter are those of the first `fix:` line. None of them says more than the scripts do.
20. **Mergeability and scope.**
    - Mergeability (`R88-2_merge_tree.txt`): `git merge-tree --write-tree` against `0d9e1c47` and against `f118e27e` exited 0, giving trees `6f910228…` and `8271f89c…`, so there is no conflict.
    - Scope (`R88-2_scope.txt`):
      - Both scripts import only the standard library.
      - Their only children are `git` (five call sites in `index_pins.py`, one wrapper in `project_hooks.py`). The hook starts only `git` and Python.
      - No script, reference or kept edit names a network address, a model or a provider.
      - `project_hooks.py` writes only under `<top>/.githooks`, stages those files and sets one `--local` value.
21. **The path a person walks** (`R88-2_walk.txt`, Git Bash).
    - `python project_hooks.py install`, as section 4 writes it, printed the Microsoft Store message and exit 49 on this host. `py -3` wrote the four files, `SET core.hooksPath .githooks` and `HOOKS ON`.
    - Committing the files worked, and a leaf with its row (after `--write`) was committed.
    - `git commit -a` of a leaf alone was refused with `COMMIT REFUSED (1)`, the `why:` line, `INDEX_PIN_MISMATCH modules/tickets/billing/README.md row 5`, the first `fix:` line and git's `fatal:` line.
    - Doing what the `fix:` line says, word for word, made the next commit: `git add` the leaf, `py -3 .githooks/index_pins.py --write`, `git add` the index named, then commit.
    - `status` printed `HOOKS ON`.
    - A person who is not an engineer can follow the refusal: it names the file to stage, the command with its interpreter and the index file. The one obstacle left is the install line of the reference (Notes).
22. **P0 and the strict checker.** T1 passes. The candidate has no `Any`, `cast` or `type: ignore` (`grep` found none in the two scripts). The finite states of S88-06 are named types (item 17). S88-13 lists what is still a bare string.
23. **Seat residue.**
    - No name under `C:/Temp/claude` carries `JAS88` (names only). `.worktrees/88-impl-scratch` no longer exists.
    - The only lock there is `jas-fullsuite.lock`, which another seat held while I worked.
    - The working copy was clean when I started.
24. **The statement.** Every factual sentence I could check matches the evidence: F0 and F1, the CI run, the patches, the residue, and the configuration values of deviation 2. Two sentences have no capture in `88-impl-out/` and could not be checked:
    - the pre-push gate's `OWNERSHIP PASS` and `PUSH PASS 1` at the push;
    - the seat's `69 passed` before the commit.

### Findings

| id | severity | class | location | finding | smallest fix |
| --- | --- | --- | --- | --- | --- |
| S88-10 | medium | TICKET_DEFECT (item B, reference section 2 "The rows judged"; leaf category row 3, 權限繞過; `not_built` entries 18 and 21 do not cover it) | `release-edits/88/index_pins.py`, `split_row`, `judge_tree` and `scan` (the orphan guard `_looks_pinned`, which knows only commit pins); reference sections 1, 2 and 7 | **Rows outside what the readers take to be a table are never judged.**<br>Both readers end a table at any line that does not start with `|`.<br>(a) Markdown (GFM) keeps a table going across a line of text or a row written without its leading bar, and shows the lines below as rows of the same table. A stale content row there was committed with the hook on, passed the CI line with `COMMIT PASS 1`, and `--check` printed `drift=0 defects=0`. This held for a row without its leading bar, a row after a line of text, and a quoted table (`R88-2_attack_tables.txt`, variants `no-leading-pipe`, `text-line`, `row-without-leading-pipe-then-row`, `blockquote`).<br>(b) A content row after a blank line or an HTML comment is not reported by `--check`. A commit-pinned row in the same place is reported as `ORPHAN_PINNED_ROW` (`R88-2_attack_orphan.txt`). This is the root cause of S88-01 again: a guard of the published script that knows only commit pins.<br>A row that an agent appends at the end of an index laid out like the shipped template (table, blank line, paragraph) lands outside the table. `--write` then leaves its 64 zeros in place, `--check` is silent, and the commit passes.<br>**This lets through a commit that must be refused.** The closure does not say what ends a table or what becomes of a content row outside one. | In a closure revision, choose one:<br>(1) A line that is not a row of a valid table, yet holds a `same-commit` revision cell and a `sha256:` cell, is a red at a commit (a code of the table of section 2) and `ORPHAN_PINNED_ROW` in `--check`. This extends the existing orphan guard to content rows, as S88-01 extended the header guard.<br>(2) Name these lines in `not_built` and reference section 7.<br>Cases in `R88-2_cases/`: `test_r88_2_a_content_row_whose_line_has_no_leading_bar_is_judged` and `test_r88_2_a_content_row_after_a_blank_line_is_reported_by_check`, both red at the candidate. |
| S88-11 | low | TICKET_DEFECT (item C; reference section 3, "when this clone's side also changed that leaf or that row"; leaf category row 4, "row text and leaf blob") | the bundle's `tests/test_project_hooks_commit.py`; `release-edits/88/index_pins.py`, `leave_out_remote_rows` | **The row text in the key of a left-out row is not pinned.**<br>CM-G removes the row text from that key. All 26 commit cases stay green (`R88-2_counter.txt`).<br>With CM-G, a pull that makes a merge commit passes in this case: this clone changed the row (its state cell) and the remote changed the row's leaf. The reference says such a pull is refused. The candidate refuses it.<br>If the code regressed this way, it would let through a merge that must be refused. Under `CodeReview.md` §5 rule B, such a gap is closed at the next change of the same gate. | Add `test_r88_2_a_merging_pull_is_refused_when_this_clones_side_changed_the_row_of_the_leaf_the_remote_changed` (`R88-2_cases/`) to the bundle's file in a closure revision. It is green at the candidate and red under CM-G. |
| S88-12 | low | TICKET_DEFECT (item A; reference section 1, "its mode is not `100644`, `100755` or `120000`", the S88-03 correction) | the bundle's `tests/test_index_pins_content_kind.py`; `release-edits/88/index_pins.py`, `_STAGED_BLOB_MODES` | **The symbolic-link half of the S88-03 correction is not pinned.**<br>CM-A drops `120000`. All 17 cases of the file stay green (`R88-2_counter.txt`).<br>With CM-A, a content row whose leaf is a symbolic link becomes `SKIP_NO_BLOB`, exit 1, in `--check` and `--write`. The commit reader is not affected.<br>A regression would refuse an honest `--check` or `--write`. It would not let anything through. | Add `test_r88_2_a_content_row_whose_leaf_is_a_symbolic_link_is_pinned_to_its_link_text` (`R88-2_cases/`), green at the candidate and red under CM-A, or move the sentence to the commit kind's wording. |
| S88-13 | low | IMPLEMENTATION_DEFECT (`AGENTS.md` P0 原始碼型別; the dispatch's contract that "a line that git prints is turned into a typed value where it enters, so that no bare string … travels inward") | `release-edits/88/index_pins.py`: `tree_blobs` (returns `dict[str, tuple[str, str]]` of mode and blob id), `RedRow.leaf_blob: str \| None`, `BlobReader.read(blob: str)`, `StagedLeaf.mode: str \| None`, `_BLOB_MODES` and `_STAGED_BLOB_MODES` (modes compared as strings), and `leave_out_remote_rows` (`ObjectId(line[1:])` from `git rev-list --boundary`, with no validation) | **P0 is applied at the boundary for REV and OLD only.**<br>The object ids and modes that `git ls-tree`, `git ls-files -s` and `git rev-list --boundary` print travel inward as bare strings. The boundary lines are cast to `ObjectId` without the check `resolve_revisions` applies.<br>The strict checker passes, and no printed line or exit changes. This does not let any commit through and does not refuse any. | Make one parse function of an object id (the regex of `resolve_revisions`) and use it where git prints an id: `tree_blobs`, `staged_leaf` and the boundary lines. Type `RedRow.leaf_blob` and the blob ids as `ObjectId`, and give the git modes a `Literal` alias. No mechanism. |

Weight for the owner: S88-10 lets a disagreeing commit through. S88-11 would let one through if the code regressed. S88-12 would refuse an honest `--check` if the code regressed. S88-13 changes no behaviour.

### Notes (not findings)

- **M29** is not only the change its sentence names. It is M30's line (judge a move that a remote-tracking ref reaches) together with M32's line (drop `--moved-from`). The first line alone, M30, turns M29's named case red (`R88-2_byhand.txt`, and M30's own capture lists the same case). So the property is pinned, and the second line adds nothing to the evidence.
- **M41, M42 and M49** name one case but fail three different assertions of it (`88-impl-out/M41.txt`, `M42.txt`, `M49.txt`):
  - M41: the first commit is made;
  - M42: `--check` exits 0;
  - M49: the commit under a commit pin is made.
  Each is a distinct property.
- **The look-alike captures of M02, M03, M04, M29, M30 and M40** show `commit refused: no Python 3.11 or later`. Those cases run git with no Python on the path, so a mutant that starts Python where the candidate does not is caught by that line. M31 is caught by a refusal. That is the intended signal, not a broken environment.
- **The seat's `git push -u`** wrote `branch.cp/wave3-88-commit-gate-r5.remote` and `.merge` into the repository configuration that the control plane's checkout and every working copy share. It changed no hook setting. A dispatch that forbids `git config` could also say `git push` without `-u`.
- **Cell MH on a shared host**: while another seat holds the full-suite lock, a commit with the hook took 1.5 to 7.5 s here (`R88-2_MH.txt`, series 1 and 2). The control plane may want to schedule MH, and any timing cell, outside a held lock.
- **Reference section 4** writes `python project_hooks.py install` (and section 5's `fix:` line, `run project_hooks.py install --repo <top>`). On this host that is the Microsoft Store stub (exit 49), and the line names neither the interpreter nor the plugin's folder. The release ticket's README section for the command can name `py -3`, as the first `fix:` line does.
- **A row with a malformed pin and a revision cell of neither kind, followed by a separator line**: `--check` reports the separator as `ROW_SHAPE_MISMATCH` (the published guard `_malformed_pin_cells`), while the commit reader takes the row as a header and hides the rows below it (`R88-2_attack_tables.txt`, variant `malformed-pin-then-separator`). `not_built` entry 21 covers the commit side. Reference section 2's last sentence says `--check` hides them too, which is not what `--check` does for this row.
- **`status` with a hook changed by hand** prints `STALE` and `HOOKS ON`, as reference section 5 says. The next ticket's host hook reads only the last line.
- **`index_pins.py --check --tree` in a folder without a `.git` of its own**, nested inside another repository, reads that repository. `git_environment` drops `GIT_CEILING_DIRECTORIES`. The hook always passes the top that git gives it.

### Residue

- **Scratch**: I removed every entry I made in `.worktrees/88-review-scratch/`:
  - the fixture repositories `R88-2-*`;
  - the homes, the empty git configuration and the mypy cache;
  - the scripts `R88-2_*.sh`, `R88-2_*.py` and `R88-2_manifest_dump.txt`, the logs of the two earlier CI runs (their summary lines are kept in `R88-2_C1_baseline_runs.txt`), and the draft.
  The runner removed its own clone of `red`.
- **Working copy**: I removed `skills/johnny-project-takeover/scripts/__pycache__/`, which my pytest runs wrote. The copy of my case file under `tests/` was removed after each run.
- **Processes**: none of mine is left.
- **Files elsewhere**: none outside my two folders.
- **The control plane's checkout**: one run touched it, read-only. `index_pins.py --check --tree HEAD --root <scratch>/R88-2-nogit` (in `R88-2_attack_pins.txt`) found the repository that encloses the scratch folder and read its HEAD. It wrote nothing. No `install`, `--write` or commit ran in a folder without its own `git init`, and pytest used the host's default temporary folder. Afterwards the control plane's `git status` was clean, `.githooks` held only `pre-push`, and `core.hooksPath` was `.githooks`.
- **`git status --porcelain --ignored`** in the working copy at the candidate `28b170ad` prints nothing. The scratch folder `.worktrees/88-review-scratch/` is empty.

### Disposition of the review of revision06 (control plane, 2026-12-30)

The verdict is recorded as returned.

| Item | Class | Disposition |
| --- | --- | --- |
| S88-10: a content row on a line that the two readers do not take for a row of a table (no leading bar, after a line of text, after a blank line or an HTML comment, in a quoted table) is never judged: the commit passes, CI's line passes and `--check` is silent | `TICKET_DEFECT` (medium; lets through a commit that must be refused) | The control plane's. By `CodeReview.md` §4 item 3 the closure revision is rebuilt, and by §5 rule B a ticket defect that breaks the gate's boundary blocks. Closure revision07 with bundle `88-3` is drafted with the reviewer's first fix (such a line is a red at a commit and `ORPHAN_PINNED_ROW` in `--check`, which extends the existing guard to content rows), pinned by the reviewer's two cases, which are red at the candidate. The reviewer's second fix (name it as not built) is put to the owner at the read-back as the other choice. The draft must say what ends a table for each reader and must try every way a row can stand outside one, because this is the root of S88-01 a second time |
| S88-11: the row text in the key of a left-out row has no case | `TICKET_DEFECT` (low) | The reviewer's case goes into bundle `88-3` with a mutation |
| S88-12: the symbolic-link half of the S88-03 correction has no case | `TICKET_DEFECT` (low) | The reviewer's case goes into bundle `88-3` with a mutation |
| S88-13: the object ids and modes that git prints travel inward as bare strings, and the boundary ids are cast without validation | `IMPLEMENTATION_DEFECT` (low; `AGENTS.md` P0) | Corrected in revision07 with the reviewer's smallest fix; the leaf names the places. It is the second review of this ticket that finds the rule applied by half: the dispatch of revision07 names each place where git's output enters |
| Notes: reference section 2's last sentence says `--check` hides rows that it reports; two behaviours the reference does not say (the hook's silent exit 1 when git gives no top; `index_pins.py` drops `GIT_CEILING_DIRECTORIES` for its git children) | Notes | One sentence each in the reference, in revision07 |
| Note: reference section 4 and the `fix:` line of section 5 name `python` and no folder of the plugin, which is the store stub on this host | Note | The release ticket's README section names the interpreter, as the reviewer says. Named in revision07's list of what the release must do |
| Notes: M29 holds M30's and M32's lines together; M41, M42 and M49 fail three different assertions of one case | Notes | No change: the reviewer finds each property pinned |
| Note: `git push -u` writes two values into the shared configuration | Control plane | From now on a dispatch that forbids `git config` says `git push` without `-u`. The two values of this branch stay: a change of the checkout's configuration is the owner's |
| Note: cell MH measured the host's load while another seat held the full-suite lock (medians 2866 and 1640 ms), and 1042 ms with no lock held | Control plane | Revision07's MH line says the time is measured while no full-suite lock is held |
| The reviewer's one read-only run on this checkout (`index_pins.py --check --tree HEAD` in a scratch folder without its own `.git`) | Control plane | It wrote nothing; the checkout was looked at (above) |
| Seat token use | Control plane | The review seat (158 calls): input 322, cache write 419223, cache read 47975280, output 139931, processed 48394825, over both expectations (110000 and 23000000) by a wide margin: 69 cases, 49 patches, three script files, eight attack captures, the CI logs of three runs and three timing series in one review. It ran with the model and effort its profile names. A fact for T18; it does not block, and the request for revision07's review is cut to what revision07 changes plus the hook's decisions |

**Why a new closure revision.** Three of the four findings are defects of the ticket and its bundle, and one of them lets a disagreeing commit through; the rule gives a ticket defect no correction on the frozen bundle. Closure revision07 with bundle `88-3` holds: the definition of what ends a table and the red for a content row outside one, with the reviewer's two cases; the reviewer's cases for S88-11 and S88-12; the typed ids and modes of S88-13; the reference's sentences above. The candidate `28b170ad` is not merged; its branch stays, and its three script files are the starting material of revision07's seat. Its first review is the initial review of revision07.

**The owner's choice (S88-10), put at the read-back of bundle `88-3`.** A row of a ticket index that is written outside its table (below a line of text or a blank line, or without its leading bar) is not checked today, so a ticket and its index row can disagree there and the commit still passes. A: such a row is refused at the commit and reported by the check, like any other row (the reviewer's first fix and the control plane's recommendation; the draft is written this way). B: it stays unchecked and the list of what is not built says so (no code changes, the hole stays until this ticket's reopening).
