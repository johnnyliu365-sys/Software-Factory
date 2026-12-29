# Ticket 88 — rule-only review before dispatch

Ticket: `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, with its bundle `doc/handoffs/2026/workflow-governance/bundle/88-1/`. Process tier: strict. A rule-only review is outside the `CodeReview.md` §5 count. Under the strict tier, the next revision applies the reviewer's exact fixes, and there is no third round (L-19).

## Revision01: the draft and bundle `88-1` (2026-12-23)

Ticket 88 is the first ticket of the hook work (`REQ-20261120-044`, order item 0ak: "把掛勾補進工廠", "不然任何代理都不會遵守規則", "12345都做"; order item 0al: "4項都A"; order item 0am: "A，已登入"). It is the git layer: in a target project, one command of the project's owner turns on a git hook that refuses a commit whose ticket index and ticket leaves disagree. The hooks of the agent hosts are ticket 89, drafted beside it after the measurement of order item 0am.

Before the draft the control plane measured git's own hooks on this host (order item 0am): `--no-verify` skips `pre-commit` and does not skip `reference-transaction`; a changed hooks path skips every hook; a push with `--no-verify` is stopped by no hook on the machine. The owner then answered where the commit check binds: "A" (where `--no-verify` does not skip it).

A ticket-drafting seat (run `D88-1`, profile `ticket-review`, effort `high`) wrote revision01 of the leaf and bundle `88-1` from a brief of the control plane (`.worktrees/88-draft-out/D88-1_BRIEF.md`, not tracked), against `50d0696d1d52d2622d67a6b47b63dcc65c721e00`. The same seat, resumed as `D88-2`, made three changes the control plane asked for before any review: a kept edit of the shipped ticket index template (the seat's own question 1, option A, as the control plane's default before the owner's answer), the owner's words of order item 0am, and a limit for the time of a commit that rests on a measured prototype with batched reads. The control plane copied the fourteen files in unchanged: the leaf, the manifest (sha256 `10e2ce94e34eb105b704bbb5c7eb559d4565a266d1c38a12b5b47835512ff93d`, `base` and `branch` still `<AT_DISPATCH>`; 9 cells, no edits, 28 mutations, 54 sentences, 10 not-built entries, 6 owner_words), four test files (a helper and three acceptance files, 54 cases) and eight data files (the reference `project-hooks.md`, the hook file `reference-transaction`, and three kept edits for the next release, each as old and new text). The leaf's 狀態 is `PLANNED`. Before each seat was started the control plane looked up the provider's current models (order item 0x, 2026-12-23): unchanged from 2026-12-22, a newer model in the seat's tier is listed, nothing changed, and the question stays open with the owner.

### What the control plane checked of the draft

The fourteen files hold no CR byte and end in a line break, and none stood in the checkout before. Each of the six entries of `owner_words` names a row that occurs once as a first cell in the requirement file, and its quotation occurs in that row. The digest of each `tests` and `data` entry is that of its file. No file holds a name the repository must not hold. The seat's scratch directory is empty and the checkout was clean when it returned. The control plane did not run the acceptance tests or the red rule; the rule-only review does.

### What the drafting seat reports

- **The shape.** Ticket 88 is new: no leaf declares a feature of an index pin, a commit check or a hook command. Revision01 holds five things: a pin that can be true inside one commit, the check at a commit, its binding at git's own hook, the command that turns it on and says whether it is on, and the same check for CI. The push side of a target project and the protected branches are a second closure at another event and are described as a reopening of ticket 88 after it is integrated. Order item 0n placed the turn-on command with the reopened ticket 84; ticket 88 now builds it, and the reopened ticket 84 keeps the check for an evidence record and the shapes of T22 (5).
- **The pin.** A row whose revision cell holds `same-commit` pins, in its digest cell, the sha256 of the leaf as it stands in the same content as the index: the staged content, or a tree given with `--tree`. Rows of the existing kind are read and judged as before; this repository's own indexes do not change kind.
- **The check.** Bound at `reference-transaction`. It judges a line that moves a branch to a new commit and checks the tree of that commit; every other line returns without starting Python. A refusal prints `COMMIT REFUSED (<k>)`, one line per row with the code, the index file and the row, and the command that fixes it. No `pre-commit` hook stands beside it. git older than 2.29.0 is refused by the command.
- **The command.** `install` writes four files into `.githooks/` of the project (the hook, a copy of the pin script, a `.gitattributes` that keeps LF, and a manifest with a digest per file and the version they came from), stages them, sets the hooks path of that clone, and commits nothing. It refuses in seven named cases, among them a project that has hooks or a hooks path of its own. `status` ends in `HOOKS ON` or `HOOKS OFF`.
- **The rule texts.** `Workflow.md` and `AGENTS.md` forbid copying the plugin's content into a target project. The command's copy is the project's own file, so the bundle holds two kept edits that add this one exception; they wait for the release.
- **Where the files wait.** Under `doc/handoffs/2026/workflow-governance/release-edits/88/`, as ticket 87's do; nothing published changes.
- **Probes** in a disposable clone: the base runner's `red`, `54 failed`, `RED VALID`; with a throwaway prototype `54 passed`, the 97 existing tests of the pin script passed against the new script, nine of the 28 mutations were applied and each turned its case red; `mypy --strict` clean on the four test files; `LOOKUP PASS 3` (candidates: tickets 18, 65 and 66, each through `tests/`); the lint passes once base and branch are filled in a copy.
- **Times on this host** (30-row index, git 2.54.0.windows.1): a commit without the hook, median 104 ms; with a hook that only exits 0, median 301 ms; with the hook and a check that uses four git processes, medians 1040 and 1257 ms; with the first prototype, which started one git process per leaf, 1241 to 2280 ms. `git checkout -b` 1163 to 2036 ms, `git checkout` of a branch 309 to 824 ms, `git tag` 128 to 140 ms, `git stash` 949 to 2844 ms. git calls the hook seven times in one commit. The leaf's limit is 1500 ms as the median of five commits, measured by hand (cell MH).
- These are the seat's statements; the rule-only review repeats what it needs.

### Choices of the drafting seat where no rule decided

That the fix line names `.githooks/index_pins.py`; that `row <n>` is the line number in the index file; that `COMMIT REFUSED` comes first; that the command stages the four files; that the kept edits are in Chinese; that the leaf names the variable that marks a shell of the first host (decision 7), which is close to a provider's name.

### What rests on the brief and not on the owner's words

"Smallest ticket" and "nothing else", which set the cut; that the host hooks are the next ticket; that the release follows the hook tickets; that the push side and the protected branches belong to the package, with the default list `main` and `master` (order item 0al (5) records them as stated and not objected to); the control plane's measured rows.

### Open with the owner

The owner chose A (order item 0am) after being told that a commit takes about 0.3 to 0.8 s with the hook; that figure was a hook that only started Python. The measured figure with the check is about 1.0 to 1.3 s. The control plane told the owner on 2026-12-23 and puts the binding again in the read-back.

Five choices of the draft were put to the owner on 2026-12-23, each with the draft's option as the control plane's recommendation: (1) the shipped index template gains the pin columns (drafted: yes; without it the check refuses nothing in a new project); (2) the index files are found at the fixed place only; (3) the fix line names the `.githooks/` path; (4) the command stages the files; (5) the two kept edits of the rule texts. No answer yet. Answers that differ from the draft change bytes that the tests pin for (2), (3) and (4), and manifest bytes only for (1) and (5).

### Token use of the drafting

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting, revision01 (`D88-1`) | 101 | 28482073 | 190297 | no expectation is recorded for a drafting seat |
| Drafting, the three changes (`D88-2`, the same seat resumed) | 19 | 8704600 | 24666 | no expectation is recorded for a drafting seat |

## Revision01 (commit `3dc85536`), independent `ticket-review` seat

Run id `RR88-1`, profile `ticket-review`, effort `high`. Read-only on the checkout. Every probe ran in `.worktrees/88-rr-scratch/` (removed before return), every git command there with `-c core.autocrlf=false`, and the step 7 and 8 projects with an empty global git configuration and `GIT_CONFIG_NOSYSTEM=1`. Host: git 2.54.0.windows.1, Python 3.11, pytest 9.1.1, mypy 2.3.0.

**verdict: CHANGES_REQUESTED**

### What I found correct

- Owner words (step 1): each of the six `owner_words` names a row that is the first cell of exactly one table row of `REQ-20261120-044.md`, and its quote is in that row. Every owner quotation of the leaf is in the requirement file; the one quotation of the reference not there ("Target project 正式來源") is the heading of `AGENTS.md`, not an owner quotation. "Answer 2 is option A" and the option text of 0am agree with their rows. Script `RR88-1_step1.py`.
- Template (step 2): every fixed field of `TEMPLATE.md` is present and in order; no field is invented; the section layout equals ticket 87's. The 狀態 row is `PLANNED` with no token, as a ticket never dispatched.
- Boundary (step 3): `read_boundary` gives `DECLARED`. `evaluate_change` admits the fourteen paths of D1 and the two scripts as `modify`; it refuses `skills/`, `template/`, `hooks/`, `.githooks/`, `.github/`, `Workflow.md`, `AGENTS.md`, `README.md`, leaves of tickets 83 to 87, bundles 87-1 and 88-1, `release-edits/87/`, `tests/test_gate_index_pins.py`, `tests/conftest.py`, an extra file under `release-edits/88/`, and a change of the data files. `lookup` prints the candidates 18, 65, 66 and `LOOKUP PASS 3`; `map --check` prints `MAP OK 282`.
- Bundle (step 4): manifest sha256 `10e2ce94…ff93d` as stated. With base and branch filled in a copy: `LINT PASS` without `--ticket`, and with `--ticket` on a probe leaf that carries the token. Every `tests` and `data` digest matches; no CR byte; every file ends in a line break. 54 sentences, 54 distinct cases, each a collected case; 28 mutations, each naming a case of `sentences`; every text and `not_built` entry within V13 (longest 62 code points).
- RED0 (step 5): the base runner's `red` gives `RED VALID`, `54 failed`, every failure `AssertionError: the file does not exist: …/release-edits/88/index_pins.py` from the helper. `mypy --strict --python-version 3.11` gives `Success: no issues found in 4 source files`; no `Any`, `cast` or `type: ignore`. No test reads the clock, sleeps or sets a time limit. Every git process a test starts runs with the sandbox environment (empty global file, `GIT_CONFIG_NOSYSTEM=1`, home in the temporary folder). The one exception is stated in the leaf: index_pins.py removes the `GIT_CONFIG*` variables from its own git children, which then read the host's system file (read only). One install case and one commit case, run with `--basetemp` in scratch: the clone's `.git/config` digest unchanged, the sandbox global file 0 bytes, the sandbox home empty, no git or sh process left.
- Prototype (step 6): my own two scripts (about 230 lines added to a copy of the published index_pins.py, and a 200-line project_hooks.py) give 14 + 15 + 25 = 54 passed. The 97 tests of `tests/test_gate_index_pins.py` against the new script: `97 passed, 295 subtests passed`, no skip.
- Mutations (step 6): each of M01 to M28, applied by `RR88-1_mutate.py` and run on its named case only, turned that case red. No correct implementation can avoid a red: the prototype passes all 54 and each patch breaks a stated rule. Wrong implementations that would still pass are under the residue.
- Publication and tests (step 9): with the fourteen files committed in a scratch clone, D1 prints exactly the fourteen lines of the leaf; the generator made `refs/heads/publication-0.6.0` at `c25dfa86…`, and `--verify-only` prints `verified c25dfa86b385d50ddbec2b45f19d05c6c03a62d3`. P1 as written: `555 passed, 1 skipped, 1582 subtests passed` (the skip is the link case of `test_gate_contract.py` on this host). `tests/test_governance_consistency.py`: 79 passed. No test sweeps `release-edits/88/` or the four test files at this ticket.
- Kept edits (step 10): each old text occurs once in its target. Applied in a scratch clone: `test_governance_rule_texts`, `test_governance_consistency`, `test_entry_read_only_lookup`, `test_document_mutation_gate`, `test_plugin_session_hook` and `test_wave4_release` pass; `test_plugin_payload_boundary` fails four cases (S88R1-07). This repository's `index_pins.py --check`, published and new script alike, then reports the template's sample row as `SKIP_UNRESOLVED NN-<slug>.md`, as decision 4 says. The two rule edits are the smallest exception that makes the command's copy lawful: they allow only the files `install` writes into `.githooks/`, and the hook runs only those copies, so no runtime, CI or hook dependency on the plugin cache forms.
- Scope and size (step 18): `ticket-decomposition.md` does not count files, lines or cases. A to E give one observable closure: a disagreeing commit is refused. F and G are bound at another event, so splitting them off is right. Selection rule 2 of the runbook gives `implementation-standard` with `ticket-review`; no `HardTicketAssessment` is needed.
- 完成定義 (step 19): the steps are runnable in their order; INSTALL (the five lines of `check`, then four `TEST` and eight `DATA` lines) is complete by spec-bundle 5.3; E1 requires cells that the receipt holds. MH is the reviewer's record, not a receipt cell, and the leaf says so.

### Step 7: what the hook does beyond a commit

Prototype installed in clone A at commit c3; c1 is an older commit of A that disagrees and does not hold `.githooks/`; the B tip is a disagreeing commit pushed from clone B, where the command never ran (it holds `.githooks/`). git 2.54.0.windows.1. Each row starts from A's `main` at c3.

| Operation in A | What git printed | Exit | Branch moved | Work tree and index after |
| --- | --- | --- | --- | --- |
| `git pull --ff-only` (B tip) | `COMMIT REFUSED (1)`, `INDEX_PIN_MISMATCH … row 5`, the fix line, `fatal: in 'prepared' phase, update aborted by the reference-transaction hook` | 128 | no | B's leaf staged (`M  …/12-invoice.md`) |
| `git pull --no-ff` (merge commit) | the same four lines | 128 | no | B's leaf staged |
| `git merge origin/main` | the same four lines | 128 | no | B's leaf staged |
| `git fetch origin main:main` (detached) | the same four lines | 128 | no | clean |
| `git switch -c fromb origin/main` | the same four lines | 128 | no | B's leaf staged |
| `git reset --hard <B tip>` | the same four lines | 128 | no | B's leaf staged |
| `git checkout -B tmpb <B tip>` | the same four lines | 128 | no | B's leaf staged |
| `git branch old c1` | the same four lines | 128 | no | clean |
| `git branch -f tmp2 c1` | the same four lines | 128 | no | clean |
| `git worktree add -b wt <dir> c1` | the same four lines | 255 | no | clean |
| `git update-ref refs/heads/upd c1` | the same four lines | 128 | no | clean |
| `git pull --rebase` (end of a rebase) | the same four lines | 128 | no | left mid-rebase, detached |
| `git reset --hard c1` (no `.githooks/` in c1) | nothing | 0 | **yes** | `.githooks/` removed from the work tree |
| `git checkout -B tmp c1` | nothing | 0 | **yes** (new branch at c1) | `.githooks/` removed |
| `git reset --hard HEAD` on a disagreeing tip | nothing | 0 | no (old equals new) | clean |
| `git merge --no-ff --no-commit origin/main`, `--write`, `git add`, `git commit` | `Automatic merge went well; stopped before committing as requested` | 0 | yes | clean: the repair takes B's commit in |
| `git clone` (first checkout), with and without `-c core.hooksPath=.githooks` | nothing | 0 | n/a | no hook runs: the hook file is not there yet |

So a user whose shared branch holds a disagreeing commit cannot take it in with a plain pull, merge or switch; the files of that commit are already in the work tree and the index after the refusal. The user is not stuck: a repair inside the merge, or a later agreeing commit on top, takes it in. Neither the leaf, the reference nor the sentences say any of this (S88R1-01).

### Step 8: times (prototype, this host, 30-row index, five runs each)

| What | Times (ms) | Median |
| --- | --- | --- |
| commit with the hook, first five | 1066, 1022, 1094, 1045, 1048 | 1048 |
| commit with the hook, second five | 1045, 1059, 1021, 1174, 1440 | 1059 |
| commit without the hook | 58, 59, 61, 71, 59 / 62, 60, 61, 62, 61 | 59 / 61 |
| `git checkout` of a branch, with the hook | 1179, 1139, 1190, 751, 1153 | 1153 (about 49 without) |
| `git tag`, with the hook | 612, 108, 520, 530, 108 | 520 |

The limit of cell MH (1500 ms) is met by the prototype with about 440 ms to spare; it is fair to a correct implementation that batches its git reads. A checkout calls the hook about a dozen times (GIT_TRACE), so a checkout costs about 1.1 s with the hook against 0.05 s without (S88R1-12).

### Findings

| Id | Severity | Kind (T21) | Location | Finding |
| --- | --- | --- | --- | --- |
| S88R1-01 | high | (b) | reference section 3 and 7; leaf decision 2, Not in this ticket; `not_built`; sentence of `test_a_branch_created_or_reset_…` | The hook refuses a pull, a merge, a fetch into a branch, a switch, a reset and the end of a rebase to any disagreeing commit, whoever made it, and leaves that commit's files in the work tree and index; a reset or `checkout -B` to a commit without `.githooks/` runs no hook. Nothing says so. |
| S88R1-02 | high | (b) | reference section 4; tests `test_install_writes_…`, `test_an_install_updates_…`; leaf decision 5 | On the Windows runner of CI (`core.autocrlf=true`) the files beside the command are checked out with CR LF. The two tests then demand both "equal to the source bytes" and "no CR": no implementation passes, so C1 cannot be met. Measured in a scratch clone with `core.autocrlf=true`: `2 failed, 23 passed`; with the fix `25 passed`. |
| S88R1-03 | medium | (a) | reference section 2; `FIX_MISMATCH` of the helper | For a content row whose digest cell has no hash (`—`, `` `sha256:` ``) the check says `INDEX_PIN_MISMATCH` and the fix "run --write", but `--write` gives `SKIP_NO_HASH_IN_CELL` (reference section 1) and writes nothing; the next commit is refused again. Measured with the prototype. |
| S88R1-04 | medium | (b) | leaf, Not in this ticket; reference section 7; `not_built` | T3 says a pin edited together with its leaf makes the check agree with itself, and asks for a trace to an approval record. The content pin is exactly that: an agent that edits a leaf and runs `--write` passes. Not said. |
| S88R1-05 | medium | (b) | leaf, Not in this ticket; `not_built` | T4 (a) asks four parts of every refusal. The refusal has three: what was stopped, the rows, the fix. It lacks what the check protects and how to go on if the user insists. Not said. |
| S88R1-06 | medium | (a) | leaf decision 7 | Decision 7 designs item G of a later revision (a file of protected branches, a pre-push hook that reads the variable that marks one host's shell). It is beyond this ticket, and a shipped hook that names one host's variable breaks order item 0x (b): a rule names no provider. |
| S88R1-07 | medium | (b) | leaf decision 10 | The release list misses the payload test: with the kept edits applied, four cases of `tests/test_plugin_payload_boundary.py` fail (`.githooks/` leaves the payload; the reference path names nothing until it moves). It attributes the T22 (5) text change to this release, which order item 0n gives to the reopened ticket 84, and it leaves T3's "a pre-commit hook blocks drift", which order item 0am made untrue. |
| S88R1-08 | low | (a) | reference section 3; leaf decision 2 | "On an older git it never runs" is not shown by anything; the 2.29.0 notes show a fix, not when the hook began. The leaf cites a file of this host's git installation, which is not a repository source. |
| S88R1-09 | low | (b) | reference section 1 | "content, leaf not staged at stage 0 → SKIP_UNTRACKED" also reads as an untracked leaf, which index_pins.py reports as `SKIP_UNRESOLVED`. Two codes fit one case. |
| S88R1-10 | low | (a) | 18 sentences | Thirteen usage and fault sentences say the program "只提示正確用法" or "不改任何東西"/"不寫任何檔案"; the tests prove only exit 3 or 2, nothing on standard output, no hook file and no hook setting. The rebase sentence says the last commit is checked; the test proves only that the middle one is not. The empty-repository sentence says the first commit passes; the test never commits. The branch-move sentence uses "暫存修改" for a stash, the same word as "已暫存" for staged. |
| S88R1-11 | low | (b) | leaf, cell MH | MH does not say what each commit changes, how a time is taken, the environment, what else is written down, or that a median over the limit is a red. |
| S88R1-12 | low | (b) | leaf decision 2 | The owner was told other operations become "也變慢一點". Measured: a checkout of a branch goes from about 0.05 s to about 1.1 s. The read-back needs those times beside the commit time. |
| S88R1-13 | low | (b) | reference sections 4 and 5 | `SET` or `KEPT` of the setting line does not say which configuration it reads; the order of several `STALE` lines is not given. |

### S88R1-01: the fix

Owner question 1 asks whether a pull of other people's commits should pass. The fixes below state the drafted behaviour (option A) plainly; under option B the hook rule changes instead.

Reference `data/project-hooks.md`, section 3:

```text
Every refusal says `commit refused`, also for a branch that is created or reset to such a commit.
```

```text
Every refusal says `commit refused`, also when another command moves the branch. The hook judges the commit a branch moves to, not who made it, so these are refused as well when that commit disagrees: `git pull` and `git merge` (a fast-forward or a merge commit), `git fetch` into a local branch, `git branch`, `git branch -f`, `git checkout -b` and `-B`, `git switch -c`, `git worktree add -b`, `git update-ref`, `git reset` and the end of a rebase. So while a shared branch holds a disagreeing commit made in a clone without the hook, a plain pull of it is refused until a commit that agrees is on top of it; `git merge --no-ff --no-commit <commit>`, then `index_pins.py --write`, staging the index and committing, takes it in with the repair. `git pull`, `git merge`, `git reset --hard`, `git checkout -B` and `git switch -c` write the target commit's files into the work tree and the index before git moves the branch: after their refusal the branch stays where it was, the work tree and the index hold the target's files, and `git reset --hard` puts back those of the branch; a refused rebase stops before its end, and `git rebase --abort` ends it. `git reset --hard` and `git checkout -B` to a commit that does not hold `.githooks/` remove the hook files from the work tree before git moves the branch, so no hook runs and the branch moves.
```

Reference section 7, after the bullet "A worktree whose branch does not hold the hook files (section 3).", add:

```text
- A `git reset --hard` or `git checkout -B` to a commit that does not hold `.githooks/`: it runs no hook (section 3).
- A pull that takes in other people's commits without a repair while the shared branch holds a disagreeing commit: it is refused like a commit (section 3).
```

Leaf, decision 2:

```text
So the hook judges a line of `refs/heads/` whose new value is not zeros, not `ref:` and not equal to the old one, and nothing else, and starts Python only then (reference section 3).
```

```text
So the hook judges a line of `refs/heads/` whose new value is not zeros, not `ref:` and not equal to the old one, and nothing else, and starts Python only then (reference section 3). So it also refuses a pull, a merge, `git fetch` into a local branch, `git branch`, `git branch -f`, `git checkout -b` and `-B`, `git switch -c`, `git worktree add -b`, `git update-ref`, a reset and the end of a rebase to a commit that disagrees, whoever made that commit; after a refused pull, merge, reset or switch the work tree and the index already hold that commit's files, and a reset or `git checkout -B` to a commit without `.githooks/` runs no hook and moves the branch (reference sections 3 and 7). The rule-only review measured each of these with a prototype in a scratch project.
```

Leaf, "Not in this ticket", after "- This repository's own indexes and hooks (decisions 3 and 9).", add:

```text
- Taking in a disagreeing commit that a clone without the hook pushed: a plain pull of it is refused until a commit that agrees is on top of it, or it is taken in with the repair of reference section 3. A reset or `git checkout -B` to a commit without `.githooks/` runs no hook.
```

Leaf, decision 12 (also for S88R1-04 and S88R1-05):

```text
`not_built` holds ten entries, among them the four the brief requires.
```

```text
`not_built` holds fourteen entries, among them the four the brief requires and the four the rule-only review added.
```

Manifest: append to `not_built` (the first two of the four new entries):

```json
"別人在沒有掛勾的複本推送了票檔和索引不一致的提交時，這裡直接拉取或合併會被拒絕，資料夾裡的檔案卻已換成對方的內容；要等有人補上一致的提交，或合併時自己重寫索引再提交。",
"把分支退回到還沒放進掛勾檔案的舊提交時，掛勾檔案會先從資料夾消失，檢查不會執行，分支照樣移動。"
```

and replace the sentence of `test_a_branch_created_or_reset_to_a_commit_that_disagrees_is_refused` (table below).

### S88R1-02: the fix

Test diff (type-checked: `Success: no issues found in 4 source files`; in a scratch clone with `core.autocrlf=true` and a prototype that writes LF: before `2 failed, 23 passed`, after `25 passed`; on the LF clone `25 passed`):

```diff
--- a/tests/project_hooks_support.py
+++ b/tests/project_hooks_support.py
@@ -74,6 +77,11 @@
     return sha256(text.encode("utf-8"))
 
 
+def as_written(data: bytes) -> bytes:
+    """The bytes the command writes for a file beside it: a checkout with core.autocrlf=true holds CR LF there."""
+    return data.replace(b"\r\n", b"\n")
+
+
 def require_release_files() -> None:
--- a/tests/test_project_hooks_install.py
+++ b/tests/test_project_hooks_install.py
@@ -20,6 +20,7 @@
     MARK,
     WRITTEN,
     Project,
+    as_written,
     change_leaf,
     git_program,
     installed_project,
@@ -79,8 +80,8 @@
     assert result.code == 0, result.text()
     assert result.lines == success("WROTE", "WROTE", "WROTE", "WROTE", "SET"), result.text()
     assert project.read_bytes(ATTRIBUTES) == b"* text eol=lf\n"
-    assert project.read_bytes(COPY) == INDEX_PINS.read_bytes()
-    assert project.read_bytes(HOOK) == HOOK_SOURCE.read_bytes()
+    assert project.read_bytes(COPY) == as_written(INDEX_PINS.read_bytes())
+    assert project.read_bytes(HOOK) == as_written(HOOK_SOURCE.read_bytes())
     mark = json.loads(project.read_bytes(MARK).decode("utf-8"))
@@ -107,7 +108,7 @@
     assert result.lines == success("KEPT", "UPDATED", "KEPT", "UPDATED", "KEPT"), result.text()
-    assert project.read_bytes(COPY) == INDEX_PINS.read_bytes()
+    assert project.read_bytes(COPY) == as_written(INDEX_PINS.read_bytes())
```

(The helper diff of S88R1-03 is in the same file; the whole files are under `RR88-1_new/`.)

Reference section 4, the table:

```text
| `.githooks/index_pins.py` | the bytes of index_pins.py beside the command |
| `.githooks/reference-transaction` | the bytes of the hook file beside the command |
```

```text
| `.githooks/index_pins.py` | the bytes of index_pins.py beside the command, each CR LF written as LF |
| `.githooks/reference-transaction` | the bytes of the hook file beside the command, each CR LF written as LF |
```

Leaf, decision 5:

```text
The command writes four files at the fixed place `.githooks/`: the hook, a copy of index_pins.py, an attributes file
```

```text
The command writes four files at the fixed place `.githooks/`: the hook and a copy of index_pins.py, each with CR LF written as LF (a checkout with `core.autocrlf=true`, as on the Windows runner of CI, holds the files beside the command with CR LF), an attributes file
```

No sentence changes: the two sentences say what the owner sees.

### S88R1-03: the fix

Helper `tests/project_hooks_support.py`:

```diff
-FIX_MISMATCH: Final[str] = "fix: run .githooks/index_pins.py --write, stage the index, commit again"
+FIX_MISMATCH: Final[str] = (
+    "fix: write sha256: and 64 zeros in a digest cell that has no hash, run .githooks/index_pins.py --write, "
+    "stage the index, commit again"
+)
```

Reference section 2:

```text
    fix: run .githooks/index_pins.py --write, stage the index, commit again
```

```text
    fix: write sha256: and 64 zeros in a digest cell that has no hash, run .githooks/index_pins.py --write, stage the index, commit again
```

The commit and pin files pass with it (15 and 13 passed, prototype with the new line). No case, mutation or sentence changes.

### S88R1-04 and S88R1-05: the fix

Leaf, "Not in this ticket", after the bullet of S88R1-01, add:

```text
- T3's trace of a pin change to an approval record: the check shows that a leaf and its row agree in a commit, not that the change was approved; an agent that edits a leaf and runs `--write` passes.
- Two of the four parts of T4 (a): the refusal names what was stopped, the rows and the fix, and not what the check protects the user from or how to go on if the user insists. A line that tells how to go on would tell an agent how to skip the check (order item 0ak); the read-back puts this to the owner.
```

Reference section 7, last bullet added:

```text
- Whether a pin change was approved: a content pin is written in the same commit as its leaf, so the check shows that they agree, not that the change was approved (the trace of T3 to an approval record is not built).
```

Manifest: append to `not_built` (the last two of the four new entries):

```json
"這道檢查只確認同一個提交裡票檔和索引一致；代理改了票再重寫索引就能提交，它不判斷這次修改有沒有被核准。",
"提交被拒絕時，畫面寫出擋下什麼、是哪一列和修正方法，但不寫這道檢查保護什麼，也不寫堅持要提交時怎麼做。"
```

### S88R1-06: the fix

Leaf, decision 7, the part before "an agent's command that carries":

```text
7. **Item G, exactly, and what the next ticket takes over.** git's pre-push hook sees the refs of a push and not who pushes. The only measured sign of an agent's shell is the variable `CLAUDECODE=1`, seen in the control plane's session and in this drafting seat's shell, both of the first host; nothing is measured for the second host. So the git layer can hold this much, in the reopening of this ticket: the pre-push hook that the command writes refuses a push whose remote ref is a branch listed in a file of the project (`.githooks/protected-branches`, one name per line, written by the command with `main` and `master`) when its environment holds `CLAUDECODE=1`. That is an early message, not a guard: an agent can remove the variable, the second host is not covered, and `--no-verify` skips the hook. The host hook of the next ticket takes over:
```

```text
7. **Item G, and what the next ticket takes over.** git's pre-push hook sees the refs of a push and not who pushes, so how the git layer tells a seat's push from a person's is decided by the reopening of this ticket for items F and G, with its own measurement; this revision writes no list of protected branches and no pre-push hook. The host hook of the next ticket takes over:
```

### S88R1-07: the fix

Leaf, decision 10:

```text
and the control plane changes the text of T3 ("the plugin installs no git hook in a target project" becomes "by itself") and of T22 (5), as order item 0n says.
```

```text
adds `.githooks/` and the paths under it that the reference and the kept edits name to the references that leave the payload (`_REFERENCES_OUTSIDE_PAYLOAD` of `tests/test_plugin_payload_boundary.py`: with the kept edits applied and no such entry, four of its tests fail); and the control plane changes the text of T3: "the plugin installs no git hook in a target project" becomes "by itself", as order item 0n says, and "a pre-commit hook blocks drift" becomes "a hook that git runs before a branch moves blocks drift", as order item 0am decided. T22 (5) changes with the reopened ticket 84 (order item 0n), not here.
```

### S88R1-08: the fix

Reference section 3:

```text
The hook needs git 2.29.0 or later: the release notes of 2.29.0 list a fix to how git finds this hook, so it exists there. On an older git it never runs; `install` refuses there and `status` says `OFF GIT_TOO_OLD`.
```

```text
The hook needs git 2.29.0 or later: the release notes of 2.29.0 list a fix to how git finds this hook, so it works there; what an older git does with it is not measured. `install` refuses an older git and `status` says `OFF GIT_TOO_OLD`.
```

Leaf, decision 2:

```text
the release notes of git 2.29.0 list a fix to how git finds "the ref transaction hook script" (`RelNotes/2.29.0.adoc:280-284` of the git documentation installed on this host), so the hook exists there;
```

```text
the release notes of git 2.29.0 list a fix to how git finds "the ref transaction hook script" (the topic `ps/ref-transaction-hook`), so the hook works there, and what an older git does is not measured;
```

### S88R1-09: the fix

Reference section 1, the table:

```text
| content, leaf not staged at stage 0 | `SKIP_UNTRACKED` | `SKIP_UNTRACKED` |
```

```text
| content, leaf cell names no tracked path | `SKIP_UNRESOLVED`, as for the commit kind | `SKIP_UNRESOLVED` |
| content, leaf tracked but with no entry at stage 0 (a path in a merge conflict) | `SKIP_UNTRACKED` | `SKIP_UNTRACKED` |
```

### S88R1-10: the fix

The eighteen replacements are in the sentence table below; the manifest under `RR88-1_new/` holds them.

### S88R1-11: the fix

Leaf, cell MH:

```text
and the time of decision 2: in a scratch project with one ticket index of thirty content rows, turned on with the candidate's command, the median of five commits with the hook is at most 1500 ms on this host, with the five times and the median written in the cell.
```

```text
and the time of decision 2: in a scratch project made with an empty global git configuration and `GIT_CONFIG_NOSYSTEM=1`, with one ticket index `modules/tickets/<folder>/README.md` of thirty content rows and their thirty leaves, turned on with the candidate's `project_hooks.py install` and that commit made, five commits that each change one leaf and the digest of its row, each timed as the wall time of the `git commit` process from its start to its exit; the median of the five is at most 1500 ms on this host, and a median above it is a red of the cell. The cell writes the five times and their median, five commits made the same way with `-c core.hooksPath=/dev/null` and their median, and the versions of git and of the Python the hook found.
```

### S88R1-12: the fix

Leaf, decision 2:

```text
`git stash` 949 to 2844 ms; `git checkout -b`, which is judged, 1163 to 2036 ms.
```

```text
`git stash` 949 to 2844 ms; `git checkout -b`, which is judged, 1163 to 2036 ms. The rule-only review measured with its prototype on the same host, five runs each: a commit with the hook 1021 to 1440 ms (medians 1048 and 1059) against 58 to 71 ms without; `git checkout` of a branch 751 to 1190 ms (median 1153) against about 50 ms without; `git tag` 108 to 612 ms (median 520). The read-back gives the owner the times of a checkout and a tag beside the time of a commit, because the owner was told only that other operations become "也變慢一點".
```

### S88R1-13: the fix

Reference section 4:

```text
`WROTE` is a file that did not exist, `UPDATED` a file of the command whose bytes change, `KEPT` a file whose bytes stay.
```

```text
`WROTE` is a file that did not exist, `UPDATED` a file of the command whose bytes change, `KEPT` a file whose bytes stay. The setting line is `KEPT` when `git config --local --get core.hooksPath` already reads `.githooks`, else `SET`.
```

Reference section 5, the `STALE` row's second cell:

```text
| a file of the three that exists and whose bytes differ from what `install` would write now |
```

```text
| a file of the three that exists and whose bytes differ from what `install` would write now, in the order of the table of section 4 |
```

### The revised files

The files under `C:/Users/User/Desktop/Johnny_AI_Skill/.worktrees/88-rr-out/RR88-1_new/` equal the section's fixes applied; each is UTF-8, LF, with a final line break.

| File (repository-relative) | sha256 |
| --- | --- |
| `doc/handoffs/2026/workflow-governance/bundle/88-1/tests/project_hooks_support.py` | `d685a660c106d122626f1d92df8a00f050629e6b278962fcf147da24b6c21286` |
| `doc/handoffs/2026/workflow-governance/bundle/88-1/tests/test_project_hooks_install.py` | `731450053853cffc0a675184711f174cda13c298d3f98f715791edc23bbf47da` |
| `doc/handoffs/2026/workflow-governance/bundle/88-1/data/project-hooks.md` | `e7d0099cd92ac873fa89de911e013f57b3ab877e29a8acd14b57c865b8d9e63b` |
| `doc/handoffs/2026/workflow-governance/bundle/88-1/manifest.json` (base and branch still `<AT_DISPATCH>`) | `8796b6c1621643be61eb3b22babe1680b9e298b75b37bb0321e79b567c8fd016` |
| `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md` (the leaf fixes, for convenience) | `e691148f122c4a51234262eda8dbf4c0e671761f99b658f75db9ee9df555f6b6` |

The new manifest keeps 54 sentences, 28 mutations, 9 cells and 6 owner_words; `not_built` has 14 entries; the `tests` and `data` digests are those of the files above, the other ten unchanged. With base and branch filled: `LINT PASS`, also with `--ticket` on the revised leaf carrying the token; every text within V13 (longest 83); `red` at the base: `RED VALID`, `54 failed`.

### Sentences and fixed strings replaced

| Case or place | Old | New | Reason |
| --- | --- | --- | --- |
| `test_a_repository_without_a_commit_pins_its_staged_leaf` | 一個還沒有任何提交的新專案，也能替已暫存的票檔寫好新種釘值，讓第一個提交就能過檢查。 | 一個還沒有任何提交的新專案，也能替已暫存的票檔寫好新種釘值。 | the test never commits |
| `…tree_check_usage_error…[no-value]` | 提交檢查少了要檢查哪個提交時，程式只提示正確用法，不印任何結果。 | 提交檢查少了要檢查哪個提交時，算是用法錯誤，結果一行都不印。 | no usage text is tested |
| `…tree_check_usage_error…[twice]` | 提交檢查指定了兩次要檢查的提交時，程式只提示正確用法，不印任何結果。 | 提交檢查指定了兩次要檢查的提交時，算是用法錯誤，結果一行都不印。 | same |
| `…tree_check_usage_error…[with-write]` | 提交檢查不能和重寫一起用；一起用時程式只提示正確用法，不改任何檔案。 | 提交檢查不能和重寫一起用；一起用時算是用法錯誤，結果一行都不印。 | no file is compared |
| `…tree_check_usage_error…[with-json]` | 提交檢查不能另外輸出報告檔；這樣用時程式只提示正確用法，也不寫出報告檔。 | 提交檢查不能另外輸出報告檔；這樣用時算是用法錯誤，結果一行都不印，也不寫出報告檔。 | no usage text is tested |
| `…tree_check_usage_error…[with-an-index]` | 提交檢查只讀固定位置的票索引，不接受另外指定索引檔；指定時程式只提示正確用法。 | 提交檢查只讀固定位置的票索引，不接受另外指定索引檔；指定時算是用法錯誤，結果一行都不印。 | same |
| `test_only_a_branch_that_moves_is_judged` | 只有分支前進或新建時才檢查；打標籤、暫存修改、刪除分支、從遠端抓取、不在分支上的提交都不會啟動檢查程式。 | 只有分支前進或新建時才檢查；打標籤、把修改先收起來再取回、刪除分支、從遠端抓取、不在分支上的提交都不會啟動檢查程式。 | stash, not staging |
| `test_a_rebase_is_judged_once_at_its_last_commit` | 重新整理一串提交時，只檢查分支最後停在的那個提交；中間某個提交不一致、最後一致時，整理照常完成。 | 重新整理一串提交時，中間的提交不會一個一個被檢查；中間某個提交不一致、最後一致時，整理照常完成。 | the end is not proven checked |
| `test_a_branch_created_or_reset_to_a_commit_that_disagrees_is_refused` | 把分支新建或退回到一個票檔和索引不一致的提交時，一樣被拒絕，分支留在原地；退回到一致的提交則照常。 | 把分支新建或退回到一個票檔和索引不一致、而且帶有掛勾檔案的提交時，一樣被拒絕，分支留在原地；退回到一致的提交則照常。 | false for a commit without hooks (S88R1-01) |
| `…usage_error…[nothing]` | 什麼參數都沒給時，啟用和查詢的程式只提示正確用法，不改任何東西。 | 什麼參數都沒給時，啟用和查詢的程式算是用法錯誤，結果一行都不印，也不寫掛勾檔案、不改掛勾設定。 | the test checks stdout, `.githooks` and the setting only |
| `…usage_error…[unknown-command]` | 指令名稱寫錯時，程式只提示正確用法，不改任何東西。 | 指令名稱寫錯時，程式算是用法錯誤，結果一行都不印，也不寫掛勾檔案、不改掛勾設定。 | same |
| `…usage_error…[no-repo]` | 沒有指定專案資料夾時，程式只提示正確用法，不改任何東西。 | 沒有指定專案資料夾時，程式算是用法錯誤，結果一行都不印，也不寫掛勾檔案、不改掛勾設定。 | same |
| `…usage_error…[no-value]` | 專案資料夾的選項後面沒寫資料夾時，程式只提示正確用法，不改任何東西。 | 專案資料夾的選項後面沒寫資料夾時，程式算是用法錯誤，結果一行都不印，也不寫掛勾檔案、不改掛勾設定。 | same |
| `…usage_error…[twice]` | 專案資料夾指定了兩次時，程式只提示正確用法，不改任何東西。 | 專案資料夾指定了兩次時，程式算是用法錯誤，結果一行都不印，也不寫掛勾檔案、不改掛勾設定。 | same |
| `…usage_error…[extra]` | 多給了一個用不到的參數時，程式只提示正確用法，不改任何東西。 | 多給了一個用不到的參數時，程式算是用法錯誤，結果一行都不印，也不寫掛勾檔案、不改掛勾設定。 | same |
| `…usage_error…[not-a-directory]` | 指定的專案資料夾其實是一個檔案時，程式只提示正確用法，不改任何東西。 | 指定的專案資料夾其實是一個檔案時，程式算是用法錯誤，結果一行都不印，也不寫掛勾檔案、不改掛勾設定。 | same |
| `…usage_error…[unknown-option]` | 給了程式不認得的選項時，程式只提示正確用法，不改任何東西。 | 給了程式不認得的選項時，程式算是用法錯誤，結果一行都不印，也不寫掛勾檔案、不改掛勾設定。 | same |
| `test_a_folder_outside_git_is_a_fault_and_prints_nothing[install]` | 在不是 git 專案的資料夾執行啟用指令時，算是工具故障，結果一行都不印，也不寫任何檔案。 | 在不是 git 專案的資料夾執行啟用指令時，算是工具故障，結果一行都不印，也不在那裡寫掛勾檔案。 | only `.githooks` there is checked |
| `not_built`, entries 11 to 14 | (none) | the four entries of S88R1-01, -04 and -05 | left out |
| `FIX_MISMATCH` and reference section 2 | `fix: run .githooks/index_pins.py --write, stage the index, commit again` | `fix: write sha256: and 64 zeros in a digest cell that has no hash, run .githooks/index_pins.py --write, stage the index, commit again` | the old fix does not converge |

The other 36 sentences and the ten old `not_built` entries are true of their tests or of "Not in this ticket", no wider, and readable; the four entries the brief requires are N01, N02, N03 and N04, and N05 covers the push side and protected branches.

### Questions only the owner can answer

1. **A teammate's unchecked change, and your own pull.** When someone works in a copy of the project where the check was never turned on and pushes a ticket change whose index was not updated, what should happen when you pull it? A (as drafted): your pull is stopped too, with the same message as a commit. The shared line stays clean on your machine, but you cannot take in anyone's later work until someone pushes a fix or you repair it inside your merge, and after the stop your folder already holds their files. B: a pull of work that is already on the shared server passes; only your own new commits are checked, and the project's automatic check after a push catches the bad change. You can always pull; the bad change can sit on the shared line until someone fixes it. B adds one rule to the hook, a test and its sentence.
2. **What the stop message tells.** The rule for stop messages (T4 (a)) asks for four parts: what was stopped, what it protects, what to do, and how to go on anyway. The commit stop shows the first and the third. A: leave out "how to go on anyway", because it would tell an agent how to skip the check, and add one plain line on what it protects. B: add both lines, so a person knows how to go on, and accept that an agent reads it too. C: keep the three parts as drafted, as a stated exception to the rule.

### Residue

- Wrong implementations the tests would still pass (step 6): a tree check that lists the tree without `-z` (a leaf with a quote, a tab or a backslash in its name; `core.quotepath=false` already covers non-ASCII names, which the prototype resolved); a tree check that judges a content row of a wrong cell count silently (the reference says such rows are not judged, unlike `ROW_SHAPE_MISMATCH` without `--tree`); a status that ignores the executable bit of the hook on a POSIX clone; a hook that judges in `preparing` as well (the hook is a fixed data file, so the seat cannot write it). None of these is asked by a source; none is a finding.
- A ticket index made from the shipped template has no `state` column (its column is 交接狀態), so no row of it is ever sealed and `INDEX_PIN_SEALED` never fires in such a project. No source asks for sealed rows there.
- `HOOKS_PATH_OTHER` also fires for a hooks path set in the global configuration; its "what to do" text speaks of the project's own hooks. The `status` fix line names `project_hooks.py` without its folder. Both are decidable as written.
- The first prototype run of M07 had a patch of mine that did not parse; the second, correct patch turned the case red. The step 7 run was repeated after the mutations, because the first run had copied a mutated script.
- Linux CI by reading: separators are `/` in every fixture; fixtures are written as bytes with LF; the hook's mode is set by the command (`--chmod=+x`), not by git, and the data file stays `100644`; identity comes from the sandbox variables; ubuntu and windows runners carry git far above 2.29.0. In the no-Python environment of the tests, `/usr/bin` leaves PATH on Linux; the hook's `git rev-parse` then relies on git's own exec path, which git puts first on PATH. Not run here.
- Drafting seat statements the leaf uses as more than statements: the 1040 and 1257 ms medians (decision 2) derive the limit; MH re-measures, which is enough.
- Scratch and processes: `.worktrees/88-rr-scratch/` emptied; out files `RR88-1_*` and `RR88-1_new/` stay in `.worktrees/88-rr-out/`.

## Revision02: the exact fixes applied (control plane, 2026-12-23)

Under the strict tier the control plane applied the thirteen fixes of `RR88-1` word for word, and there is no further rule-only round (L-19).

- The five files the reviewer left whole under `.worktrees/88-rr-out/RR88-1_new/` were copied in unchanged, after each was hashed against the digest the section gives (the helper `d685a660…`, the install test file `73145005…`, the reference `e7d0099c…`, the manifest `8796b6c1…`, the leaf `e691148f…`); none holds a CR byte and each ends in a line break. The control plane read the diff of each against revision01: the helper gains `as_written` and the longer fix line; the install test file compares with `as_written` in three places; the reference changes eight lines and gains three bullets in section 7; the manifest has two new test digests, one new data digest, eighteen sentences replaced and four more entries of `not_built`; the leaf changes six lines and gains three bullets under "Not in this ticket".
- Then, as the control plane's own part of a new revision: the leaf's rows "Agent Context binding" and "Closure revision" say revision02, the manifest's `ticket.revision` is 2, and the index row says revision02. The manifest's sha256 is now `639cceacfc796bf7e979d880750b0b151507d69cc89cec4c80a4be4efb811149`, with `base` and `branch` still `<AT_DISPATCH>`.
- Checked after the change: the digest of every `tests` and `data` entry is that of its file; each of the six `owner_words` rows occurs once as a first cell in the requirement file and holds its quotation; `lookup` on the leaf and `map --check`. The lint, the red rule at the base and the read-back are run when the base is filled.
- The reviewer's residue is carried with the ticket's code review.

### Open with the owner after the review (2026-12-23)

- **The review's question 1**: whether a pull of other people's commits that are already on the shared remote is stopped when one of them disagrees (as drafted, and as revision02 says plainly), or passes, with only new commits of this clone checked. The second adds one rule to the hook, a test and its sentence: a revision03 and a review of that change.
- **The review's question 2**: what the stop message tells of the four parts of T4 (a).
- **The times**: the review measured a `git checkout` of a branch at about 1.1 s with the hook against about 0.05 s without, and a `git tag` at about 0.5 s; a commit at about 1.05 s. The owner chose the binding (order item 0am) before these were known; the control plane gives them to the owner and asks again.
- The five choices of the draft (above) are still unanswered.

### Token use before the dispatch

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting, revision01 (`D88-1`) | 101 | 28482073 | 190297 | no expectation is recorded for a drafting seat |
| Drafting, the three changes (`D88-2`) | 19 | 8704600 | 24666 | no expectation is recorded for a drafting seat |
| Rule-only review of revision01 (`RR88-1`) | 124 | 29419677 | 157731 | over (110000 output, 23000000 processed): `OVER_OUTPUT`, `OVER_PROCESSED` |

## Revision03: the owner's answers of 2026-12-29 (drafted 2026-12-29)

The owner answered the review's questions on 2026-12-29 with "都照建議" (`REQ-20261120-044`, order item 0ar): question 1 B, a pull of work that is already on the shared server passes and only this clone's own new commits are checked; question 2 A, the binding stays at the hook that the skipping flag does not skip, with the measured times known; question 3 A, the stop message gains one plain line on what the check protects and no line on how to go on anyway.

A ticket-drafting seat (run `D88-3`, profile `ticket-review`, effort `high`) wrote the change from a brief of the control plane (not tracked), against `250ef4d46ee0c6b2154fb04a7d030dc5969978a3`, in one working copy that the control plane made for it. Revision02 was never dispatched, so the change is a revision of the same ticket and bundle. The control plane copied seven files in unchanged (the leaf, the manifest, the reference, the hook, the tests' helper and two test files), then set the leaf's two revision cells and the manifest's `ticket.revision` to 3. The manifest's sha256 is now `0d9206b54502f4f01c84bd74f9c0418c8d192c7d0f71070caf40faeedb744ae9`. One test file and the six kept-edit data files keep their bytes.

### What the control plane checked of the draft

The seven files hold no CR byte and end in a line break; each has the digest the seat reported. Each entry of `owner_words` names a row that occurs once as a first cell in the requirement file, and its quotation occurs in that row. The digest of each `tests` and `data` entry is that of its file. No file holds a name the repository must not hold. Looked at, not taken from the seat's statement: the seat's working copy printed nothing for `git status --porcelain --ignored` and stood at the commit above; its scratch folder was empty. The control plane did not run the tests or the red rule; the delta review does.

### What the drafting seat reports

- **The rule.** For each move of a branch, the hook first asks git whether the new commit is reached by a remote-tracking ref of the clone (those that the same transaction writes included); if so the move passes before Python starts. So a fast-forward pull, a fetch with a fast-forward merge, a reset to a remote branch and a branch made from a remote one pass. Every other move is judged; where a row is red and the clone has a remote, a red row that stands unchanged in a commit the remote holds is left out, so a merge or a rebase that a pull makes is not stopped by a teammate's disagreement and is stopped by this clone's own. A commit, an amend, a cherry-pick and a merge of a local branch are judged as revision02 judges them. A clone with no remote behaves exactly as revision02.
- **The message.** A second line: `why: this check keeps the ticket index and the tickets saying the same thing, so that no one who reads the index is misled`; in CI too; no line on how to go on anyway.
- **Not caught then**, and said in `not_built` and the reference: the disagreement that came in sits on the shared line until someone fixes it, and CI fails on every push until then; a remote-tracking ref written by hand, and a remote that is a local folder, let this clone's own commit pass; a pull by address writes no remote-tracking ref and stays judged.
- **Chosen where no rule decided**: the next commit made on top of a pulled disagreement is refused until its row is repinned; a rebase that a pull makes gets the same left-out rule as a merge; every remote counts.
- **What ticket 89 pins of this ticket** (the mark's path, the lines, exits and fix lines of `status`, the folder of the files) does not change. What changes: what the hook judges, the form of a refusal (the new second line), and one new option of the check script.
- **Probes** in the working copy: the base runner's `red`, `62 failed`, `RED VALID`; with a throwaway prototype `62 passed`; each of the twelve new mutations turned its case red; `mypy --strict` clean; `LOOKUP PASS 3`, `MAP OK`; the lint passes on a copy with base and branch filled.
- **Times** (a scratch project of about 1,200 files, five runs, two series; the host varies widely): a checked commit, medians 888 and 1395 ms (the limit of cell MH is 1500 ms); a fast-forward pull that passes about 1.5 s against about 2.5 s with revision02's hook; a merge with a red row, median about 2.4 s with its fetch.
- These are the seat's statements; the delta review repeats what it needs.

### Open with the owner

Nothing must be answered before the dispatch. The read-back shows, beside the five choices of the first draft: that the next own commit on top of a pulled disagreement is refused until its row is repinned, and that a pull by address is still judged.

### Token use of the drafting of revision03

| Seat | Calls | Processed | Output | Expectation (`ticket-review`) |
| --- | --- | --- | --- | --- |
| `D88-3` | 80 | 20475238 | 136917 | processed 23000000, output 110000: output over |
