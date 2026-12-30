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

## Revision03 (commit `00eb847c`), independent `ticket-review` seat, delta review of the owner's answers of 2026-12-29

Run id `RR88-3`, profile `ticket-review`, effort `high`. Reviewed: `git diff e290e600 00eb847c` of the leaf and of bundle `88-1`, against the rules. Working copy `.worktrees/slot-02` at `d18610f2fe4b129296adf036a33760cd5e4d5e4d`; git 2.54.0.windows.1, Python 3.11.9 (the venv, and `py -3` for the hook), mypy 2.3.0, Git Bash. Every scratch git command ran with an empty global configuration and `GIT_CONFIG_NOSYSTEM=1`. The captures named below are in the seat's out folder.

**Verdict: `CHANGES_REQUESTED`.** Two medium and four low findings. Every fix is a text fix: no test, no case, no mutation and no data file other than the reference changes, and nothing that tickets 89 and 93 rest on changes. One question for the owner remains (the commit after a pull).

### Found correct

- **Form.** A revision of a ticket never dispatched (`PLANNED`, no digest token), still one observable closure: a commit that this clone makes and that disagrees is refused before its branch moves, at one event, in one hook file. The boundary and ownership blocks do not change. The changed fields keep the template's rows. The rows "Agent Context binding" and "Closure revision" are the control plane's.
- **Lint** (`RR88-3_lint.txt`): as committed, `BAD_VALUE base` and `BAD_VALUE branch`, `LINT FAIL (2)`, as every draft. With `base` = `d18610f2fe4b129296adf036a33760cd5e4d5e4d` and `branch` = `cp/wave3-88-commit-gate` in a copy: `LINT PASS`.
- **Manifest** sha256 `0d9206b54502f4f01c84bd74f9c0418c8d192c7d0f71070caf40faeedb744ae9`, as the brief says. The digests of the four `tests` and the eight `data` entries match their files. The seven `owner_words` each name a row of `REQ-20261120-044` whose first cell is the `row` byte for byte, and each quote is in its row; the new one, "都照建議", is in the row of order item 0ar. 40 mutations, 62 sentences, 16 `not_built`, as decision 12 says (`RR88-3_form.txt`).
- **Lookup** (`RR88-3_lookup.txt`): `CANDIDATE` for tickets 18, 65 and 66, `LOOKUP PASS 3`; `map --check`: `MAP OK 286`.
- **Red at the base** (`RR88-3_red.txt`): the base runner's `red` on the filled copy: 62 cases collected, `62 failed`, each at `tests\project_hooks_support.py:92` with `the file does not exist`, `RED VALID`, exit 0.
- **The owner's three answers are carried.** Question 1 B: a fast-forward pull, `git fetch` and `git merge`, `git reset --hard origin/<branch>`, `git switch -c <name> origin/<branch>`, `git checkout <branch>` made from a remote one, a pull from a second remote, a pull in a linked worktree and a pull in a shallow clone all pass, without Python, with a teammate's disagreeing commit (`RR88-3_probe-owner-choice.txt`, items 1 to 9, 11 to 13). A pull that merges, a pull with `--rebase`, an octopus merge of two remote branches and a merge of a local branch that merged the remote pass a disagreement that the remote brought (items 2 and 3; `RR88-3_probe-left-out.txt`, items 4 to 7, 9 and 10). This clone's own disagreeing commit is refused at a commit, a reset, `git branch`, `git merge --ff-only`, a merging pull and a pull with `--rebase` (`RR88-3_probe-owner-choice.txt`, items 15 to 17), and a merge refused for this clone's side lists only that side's row (`RR88-3_probe-left-out.txt`, item 3). Question 3 A: one `why:` line, the same text in the check's refusal, after the hook's two own refusal lines, after a fault of the script, and in the CI line; no line says how to go on anyway (`RR88-3_probe-ways-round.txt`, items 6, 10 to 12). The leaf says the fourth part of T4 (a) is left out on the owner's answer (decision 16 and the list of what is not built). Question 2 A: decision 2 stands.
- **The transaction's shape** (`RR88-3_probe-ways-round.txt`): a transaction that moves two branches, one to this clone's red commit, is refused whole and neither branch is made (item 6); a symbolic update and a deletion of a branch are not judged (item 9); `git fetch --prune origin main:refs/heads/fetched` is one transaction with the new branch and `refs/remotes/origin/main`, and passes (item 7); the hook reads every line before it judges, so the order of lines does not matter; a `prepared` state with no line of `refs/heads/` starts no git process and no Python. A push writes only its line of `refs/remotes/` (item 8).
- **Ticket 89's guard** does not see the ways round: `git update-ref` and `git fetch` are not among the subcommands of its section 5, and in a clone whose hooks are on it judges nothing of a commit (its reference, sections 5 and 9). Decision 15 says so correctly.
- **The rebase** is judged once, at its end: the prepared lines of a `git pull --rebase` of ten own commits hold `HEAD` eleven times and `refs/heads/main` once (`RR88-3_probe-left-out.txt`, item 8). One boundary commit is read, the remote's tip.

### Step 3: the prototype (`RR88-3_prototype.txt`)

RR88-3 wrote, from the reference alone, a copy of the published `index_pins.py` with the content pin, `--tree` and `--moved-from`, a `project_hooks.py` of `install` and `status`, and a hook of its own from section 3. It read `tests/test_project_hooks_commit.py` and the helper before writing, because the brief's reading order put them first; it did not read the other two test files before the first run. Run 1 (its own hook): `61 passed`, 1 failed, `test_install_refuses_when_the_clone_has_active_hooks`, because the prototype wrote the absolute path of the hooks folder where the case pins the path as `git rev-parse --git-path hooks` prints it (revision02 text, not this delta); after that change the case passed. Run 2 (the hook of `data/reference-transaction`): `62 passed`. Run 3 (the fixed bundle, same tests and hook): `62 passed`.

Places where the reference could be read two ways, met while writing:

- Section 3 item 3 does not say whether a deletion or a `ref:` value of a line of `refs/remotes/` is one of `<fetched>`; the hook leaves both out. With them in, `git rev-list` fails on the zeros and the move is judged (finding S88R3-03).
- Section 2: "the same row text" (read as the line without its line end), "all zeros" (read as any run of `0`, as the hook's `*[!0]*`), and "the clone has a remote-tracking ref" (read with `git for-each-ref --count=1 refs/remotes/`). None changes a case; the second and third change nothing a person sees.
- Section 2 does not say what the walk does when `REV` names a tree with `--moved-from`; the hook never gives a tree. Not a finding.

### Step 5: mutations M29 to M40 (`RR88-3_mutations.txt`)

All twelve applied to the prototype (with the data hook), each with the named case run alone: each `MUTATION RED`. Each is possible as its `change` says; M30 needs two places (the hook stops passing a held move, the check passes it), and M34 needs the boundary limited to the parents of `REV`.

### Step 6: the attack (`RR88-3_probe-owner-choice.txt`, `RR88-3_probe-commit-after-pull.txt`, `RR88-3_probe-left-out.txt`, `RR88-3_probe-ways-round.txt`)

- **Where a pull of a teammate's change is still stopped**: `git pull <address> main` and `git pull file:///…`, fast-forward or merging, and any pull in a clone with no remote (owner-choice items 10, 10b, 14): `not_built` says so (its last entry); the leaf's bullet of what the owner sees does not (S88R3-02). A merging pull in which this clone's side also changed the same leaf (pinned) or resolved a conflict in it is refused for the teammate's disagreement (left-out items 1 and 2): decision 15 says so ("It costs"), the reference and `not_built` do not (S88R3-02). After that refusal git keeps `MERGE_HEAD`; `index_pins.py --write`, staging the index and `git commit` made a merge commit with both parents (left-out item 1).
- **The commit after a pull** (commit-after-pull): a teammate changes ticket 03 of the auth feature without its row and pushes; this clone pulls (passes), then commits a billing change. It reads `COMMIT REFUSED (2)`, the `why:` line, `INDEX_PIN_MISMATCH modules/tickets/auth/README.md row 5`, its own billing row, and the one `fix:` line. Nothing says that the auth row came from someone else. `--write` rewrites both indexes; staging only the billing index leaves `COMMIT REFUSED (1)` for the auth row; staging the auth index too ends the refusal, and the billing commit then carries a repin of the auth row that its author did not touch. This is what the draft says ("refused until the row is repinned"), and it is one reading of "只檢查本機新做的提交": the new commit is checked, on its whole tree, as revision02 checks a commit, and order item 0ar (5) does not read the answer as one about anything else. But the owner was told that under B the change "may sit on the shared line until someone fixes it", and was not told that the next commit in every clone with the hook stops until its author repins another person's row, which also turns the CI check green without the teammate's change ever being looked at. Finding S88R3-01 makes the read-back say it; the question below gives the other reading with its bytes.
- **The left-out rule**: two red rows of one index from the remote are both left out (item 4); a remote rename of the index folder, this clone's rename of another folder, and a deleted leaf from the remote pass (items 5 to 7); an octopus merge passes (item 9); a merge of a local branch that merged the remote passes (item 10); a local branch whose own commit is red is refused when it pulls (item 11).
- **The ways round** (ways-round items 1 to 5): a ref written by `git update-ref refs/remotes/…`, a push to a folder remote added for it, `git fetch . bad:refs/remotes/x/y`, one `git update-ref --stdin` that writes a branch and a remote-tracking ref, and one that writes a branch and deletes the only remote-tracking ref that holds its commit: each lets this clone's own red commit pass. `GIT_REFLOG_ACTION` was unset in the `prepared` state of a fetch, a push and `git update-ref` alike; `FETCH_HEAD` named the fetched commit in a fetch's own transaction and a stale value in the others, so it tells a hand update from a fetch but not from a push, and is itself a file (S88R3-04). Not every way is named (S88R3-05).
- **The stop message**: on Windows the check's lines reach the terminal with CR LF and the hook's own lines with LF (ways-round item 11) (S88R3-06). A fault of the script prints its reason, then the `why:` line (item 10).

### Step 6: the time (`RR88-3_time.txt`)

Scratch project of 1,206 tracked files, one index of thirty content rows, the hook with the prototype check, five runs each, ms (exit). This host was noisy during the series (a tag without a hook took 68 to 79 ms, with either hook 175 to 3151 ms).

| Operation | revision03's hook | revision02's hook | no hook |
| --- | --- | --- | --- |
| a judged commit (one leaf and its row) | 1244 to 1284, median 1254 | 650 to 4187, median 1218 | 116 to 225, median 156 |
| a fast-forward pull (agreeing) | 1199 to 10242, median 1370 | 2133 to 12187, median 2644 | 314 to 3567, median 323 |
| a pull that merges, a red row from the remote | 2364 to 14554, median 4938 (all pass) | 1514 to 4925, median 2527 (all refused, exit 128) | 367 to 1469, median 944 |
| a checkout of a branch | 385 to 963, median 861 | 869 to 1462, median 903 | 95 to 1649, median 115 |
| a tag | 681 to 3151, median 1612 | 175 to 2727, median 735 | 68 to 79, median 71 |

Cell MH's limit holds on this host: median 1254 ms against 1500, room 246 ms; with the drafting seat's medians of 888 and 1395 ms the room is 105 to 612 ms. A real script with larger imports could eat the smaller room; no fix is asked here, and the cell judges the candidate. A pull with `--rebase` of ten own commits over a remote that holds a disagreement, three runs each (`RR88-3_rebase-time.txt`): with revision03's hook 10139 to 12497 ms, all passing; without a hook 450 to 2128 ms. The replayed commits are not judged (only `HEAD` moves); the end is judged once with one boundary commit read. Most of the difference is git starting the hook's shell at every state of every transaction of the rebase, as revision02's hook did too (not timed here with revision02's hook); this is not in the owner's time table and is said here for the read-back.

### Findings

| Id | Severity | Drift | Location | Finding |
| --- | --- | --- | --- | --- |
| S88R3-01 | medium | (b) | leaf, What the owner will see; manifest sentence of `test_a_pull_of_a_teammates_unchecked_commit_passes_and_the_next_own_commit_is_checked`; `not_built` entry 13; reference section 7 | After a pull of a teammate's disagreement, the next commit in a clone with the hook is refused until its author repins that row, also a row of another feature; the read-back does not say who has to fix it, and the case's sentence says "直到那一列修正", which the case does not show. |
| S88R3-02 | medium | (c) | leaf, What the owner will see; reference sections 3 and 7; `not_built` | "A pull … passes" is wider than the evidence: a pull by an address, a clone with no remote, and a merging pull whose own side changed the same leaf or row are refused; decision 15 says the last, the reference and `not_built` do not, and none says how the refused merge is finished. |
| S88R3-03 | low | (b) | reference section 3, item 3 | `<fetched>` is "the new values of the transaction's lines for `refs/remotes/`"; the hook leaves out `ref:` values and zeros, and with them in a fetch that prunes in the same transaction would be judged. |
| S88R3-04 | low | (a) | leaf decision 15; reference section 7 | "cannot tell it from a fetch (both without `GIT_REFLOG_ACTION`)": `FETCH_HEAD` does tell a hand update from a fetch; what holds is that nothing tells it from a push or from what a person can write. |
| S88R3-05 | low | (a) | `not_built` entry 16; reference section 7 | The ways round named are a hand-written ref and a folder remote; any remote added for it and `git fetch . <branch>:refs/remotes/<name>/<branch>` work the same. |
| S88R3-06 | low | (a) | leaf decision 16 | "the same bytes in each place a stop is printed": on Windows the check's lines end in CR LF and the hook's own lines in LF. |

#### S88R3-01: the commit after a pull, said plainly

The rule stays (the question below gives the other reading). The read-back must say what the person meets. In `RR88-3_new/`: the sentence of the case becomes "別人在沒有掛勾的複本推送了票檔和索引不一致的提交時，這裡拉取照常完成，也不會啟動檢查程式；之後這裡自己的下一個提交，即使只改了別的檔案，也會因為那一列被拒絕。" (the case's next commit adds only `CHANGELOG.md`); `not_built` entry 13 becomes "別人在沒有掛勾的複本推送了票檔和索引不一致的提交時，這裡拉取不擋，只有推送後的持續整合檢查擋得到；但這裡下一個自己的提交，即使沒改那張票，也會被拒絕，要由提交的人把那一列重新釘好才能提交。"; reference section 7, the bullet of a pushed disagreement, ends "refused until the person who commits repins the row, also a row of another feature that the person did not touch; …". The leaf's bullet is edit `owner-sees-pull` below. Cost: none in bytes the tests pin.

#### S88R3-02: where a pull is still refused, and how the refused merge is finished

In `RR88-3_new/`: reference section 3, after "… and are refused for one of this clone's own side.", the sentence "A red row that the merge changed is this clone's own: when this clone's side also changed that leaf or that row, or a conflict was resolved in it, a pull that makes a merge commit is refused for it; git keeps the merge in progress, and `index_pins.py --write`, staging the index and `git commit` finish the merge with the row repinned."; section 7's bullet of a pushed disagreement adds "a pull that makes a merge commit is refused for it when this clone's side also changed that leaf or that row (section 3)"; `not_built` gains a last entry: "拉取要做合併提交時，若這個複本自己也改了同一張票或同一列，或解決衝突時改到它，別人推送的不一致就算成自己的，合併被拒絕；把那一列重新釘好再提交，合併就完成。" (seventeen entries). The leaf: edits `owner-sees-pull` and `d12-not-built`.

Leaf `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, edit owner-sees-pull, old:

```text
- A pull, and any move of a branch to commits that the shared remote already holds, passes, also when those commits disagree. The project's CI catches such a change after the push, and the next commit made on top of it in a clone with the hook is refused until its row is repinned.
```

new:

```text
- A pull from the clone's remote, and any move of a branch to commits that a remote-tracking ref already reaches, passes, also when those commits disagree. The project's CI catches such a change after the push. Two costs: the next commit made on top of it in a clone with the hook is refused until the person who commits repins that row, also a row of another feature that the person did not touch; and a pull that makes a merge commit is refused for it when this clone's side also changed that leaf or that row, or a conflict was resolved in it, until the row is repinned in the merge (`index_pins.py --write`, stage the index, `git commit`). A pull from an address, or in a clone without a remote, is judged as this clone's own.
```

Leaf `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, edit d12-not-built, old:

```text
`not_built` holds sixteen entries, among them the four the brief requires and the four the rule-only review added; revision03 changes two of them and adds two (decisions 15 and 16).
```

new:

```text
`not_built` holds seventeen entries, among them the four the brief requires and the four the rule-only review added; revision03 changes two of them and adds two (decisions 15 and 16), and revision04 rewrites two and adds one (the rule-only review RR88-3: the commit after a pull, a merging pull whose own side changed the same ticket, the ways round).
```

#### S88R3-03: which lines of `refs/remotes/` count

In `RR88-3_new/`: reference section 3 item 3 reads "where `<fetched>` are the new values of the transaction's lines for `refs/remotes/` that are not `ref:<target>` and not all zeros (a fetch into a local branch writes both in one transaction)". The hook already does this; no test changes.

#### S88R3-04: what the hook cannot tell

In `RR88-3_new/`: reference section 7, second bullet: "The hook sees such an update, but nothing in it tells it from a fetch or a push that a person cannot also write: `GIT_REFLOG_ACTION` is unset in all three, and `FETCH_HEAD` is a file. Only the CI check of section 6 catches the commit, after a push to the shared remote."

Leaf `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, edit d15-fetch-head, old:

```text
but cannot tell it from a fetch (both without `GIT_REFLOG_ACTION`), so it is neither refused nor named;
```

new:

```text
but cannot tell it from a fetch or a push by anything a person cannot also write: `GIT_REFLOG_ACTION` is unset in all three, and `FETCH_HEAD`, which names the fetched commit in a fetch's own transaction and not in a push or a hand update (probed by RR88-3), is a file that `git fetch . <branch>` or a hand writes as well; so it is neither refused nor named;
```

#### S88R3-05: every way round in one sentence

In `RR88-3_new/`: reference section 7, second bullet: "also when the ref was written by hand (`git update-ref refs/remotes/...`, or `git fetch . <branch>:refs/remotes/<name>/<branch>`) or the commit was pushed to any remote added for it, a folder on the same machine among them"; `not_built` entry 16: "遠端追蹤的參照被手動寫成指向某個提交，或提交被推到自己另外加的遠端，例如同一台電腦上的資料夾時，那個提交會被當成遠端已有而不檢查；只有推送到共用遠端後的持續整合檢查擋得到。"

#### S88R3-06: the same text, not the same bytes

Leaf `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, edit d16-same-text, old:

```text
One line, the second of every refusal of the check, the same bytes in each place a stop is printed:
```

new:

```text
One line, the second of every refusal of the check, the same text in each place a stop is printed (on Windows the check's lines reach the terminal with CR LF, as Python writes them, and the hook's own lines with LF; the tests compare lines):
```

### With all fixes applied

In the working copy, the fixed bundle (`RR88-3_new/` copied over the bundle): the lint with `base` and `branch` filled prints `LINT PASS` (`RR88-3_fixed-lint.txt`); the base runner's `red` prints `62 failed`, `RED VALID`, exit 0 (`RR88-3_fixed-red.txt`); `mypy --strict --python-version 3.11` on the four test files: `Success: no issues found in 4 source files` (`RR88-3_mypy.txt`); the prototype with the fixed bundle: `62 passed` (`RR88-3_prototype.txt`, run 3). The fixes change no rule the prototype implements, no test and the hook not at all.

### What changes for tickets 89 and 93

**None of these fixes changes anything either ticket rests on.** The mark's path `.githooks/hooks-manifest.json`, the lines, exits and `fix:` lines of `status`, the folder `release-edits/88/` and its three file names, the hook's judging and the form of a refusal stay byte for byte as revision03 has them.

- **Ticket 89 against revision03.** Its decision 12 names the mark's path, the status's last lines, its `fix:` lines and the folder of the files; its helper pins `RELEASE_88`, `FILES_88` (`project_hooks.py`, `index_pins.py`, `reference-transaction`), `MARK`, the status lines `OFF HOOKS_PATH_UNSET core.hooksPath is not set in this clone` and `OFF NOT_INSTALLED .githooks/hooks-manifest.json is missing in this worktree` (as `status: …`) and `git config core.hooksPath .githooks`. Revision03 changes none of them: reference sections 4 and 5 are not in the diff. Unchanged.
- **Ticket 93 against revision03.** Its reference says the hook runs `gate` for each branch that moves and `guard` with its own lines; that is the binding of a later reopening of ticket 88, not of this revision. Its leaf, decision 1, cites "bundle `88-1`, `data/reference-transaction`:8 and :23" for "judges only `refs/heads/` and runs only index_pins.py": at revision03 those lines are `fetched=` and `fi`; the test of `refs/heads/` is at line 12 and the run of index_pins.py at line 37. The statement still holds for what is judged, but revision03's hook also reads the lines of `refs/remotes/` and passes a move to a commit that a remote-tracking ref reaches before Python starts; the reopening that binds `gate` and `guard` must say whether they run for such a move, and the hook's loop now skips every line that is not of `refs/heads/` or `refs/remotes/`, so `guard`'s `refs/tags/last-good/` lines need a change of the loop. The control plane corrects ticket 93's line numbers in its own revision. The refusal's new `why:` line is ticket 88's message only; ticket 93's `GATE REFUSED` form is its own.

### Questions only the owner can answer

**Q1. The commit after a pull of a teammate's disagreement.** The owner chose "放行，只檢查本機新做的提交". What does this clone's next commit do while a pulled disagreement stands on the branch?

- **A (as drafted, with S88R3-01):** it is checked on its whole tree, as any commit is, and refused until the person who commits repins that row. Gives: the disagreement is fixed at the first commit anywhere a hook is on, and a commit is judged as revision02 judged it. Costs: a person who did not make the change, often in another feature, must repin it to go on; the repin pins the teammate's change without anyone looking at it, and the CI check turns green. No test bytes change.
- **B:** in every judged move, a red row that stands unchanged in a commit a remote holds is left out, so the next commit is refused only when it changes that leaf or that row. Gives: the change sits on the shared line until someone chooses to fix it, as the owner was told; nobody repins another's row to go on. Costs: on this machine nothing stops it at all; every push fails the CI check until someone fixes it; this clone's own commit made with the hooks path changed and then pushed is never judged here again. **Changes bytes the tests pin**: reference section 2, the paragraph of `--moved-from`, uses `git rev-list --boundary REV --not --remotes --` (without `OLD`) and leaves out the red rows of every boundary commit (each is held by a remote), with no `git merge-base`; in `tests/test_project_hooks_commit.py`, `test_a_pull_of_a_teammates_unchecked_commit_passes_and_the_next_own_commit_is_checked` expects the `CHANGELOG.md` commit to pass and then `change_leaf(project, LEAF_TEXT + "\nChanged here as well.\n")` and a commit to be refused with `REFUSED_ONE`; M35's `change` becomes "A red row is also left out when this clone's own commits changed its leaf."; the case's sentence, `not_built` entry 13, the section 7 bullet and the leaf's bullet and decision 15 follow. Ticket 93 rests on what the hook judges and is compared again; ticket 89 is not touched.

### Residue

- The prototype is RR88-3's, not the seat's script; the times are of the data hook with that prototype. This host's single runs varied by up to tenfold during the series.
- Not findings of this delta: a fault of the script inside the hook prints `index_pins.py: tool fault: …` and the `why:` line, and no `commit refused` line (as in revision02); `root=$(git rev-parse --show-toplevel) || exit 1` refuses with git's own line and no `why:` line (as in revision02, and not reached in any probe).
- The scratch folder was emptied, each item by its full path; the working copy was reset and cleaned and left detached at the commit above.

### Files of the fixes

| File | sha256 |
| --- | --- |
| `RR88-3_new/doc/handoffs/2026/workflow-governance/bundle/88-1/manifest.json` (`ticket.revision` left at 3; the digest of `data/project-hooks.md` updated, the digests of `tests` unchanged) | `e180af6a0866aef1438320c958a0180e116d40390d52a061f5cf10f65e848139` |
| `RR88-3_new/doc/handoffs/2026/workflow-governance/bundle/88-1/data/project-hooks.md` | `d3f651200b603be6da66723ddcd6af21de5b028076904e8c5c8e7347aa0eed25` |

The leaf's four edits are above: `owner-sees-pull`, `d12-not-built`, `d15-fetch-head`, `d16-same-text`.

## Revision04: the exact fixes of the delta review applied (control plane, 2026-12-29)

Under the strict tier the control plane applied the six fixes of `RR88-3` word for word, and there is no further rule-only round (L-19). The fixes change text only: no test, case, mutation or byte of the hook.

- The two files the reviewer left whole under its output folder (the manifest and the reference) were hashed, each digest was found in the section, and they were copied in unchanged.
- The section's four leaf edits were applied by a script that takes each old and new text from the section and requires the old text to occur exactly once.
- Then, as the control plane's own part of a new revision: the leaf's rows "Agent Context binding" and "Closure revision" say revision04, the manifest's `ticket.revision` is 4, and the index row says revision04. The manifest's sha256 is now `6bfd76ed6d0288a530ae6792f0a886db54747844edd0eaa21a41e3baaa50786a`, with `base` and `branch` `<AT_DISPATCH>`: 40 mutations, 62 sentences, 17 `not_built` entries.
- Checked after the change: the digest of every `tests` and `data` entry is that of its file; `lookup` on the leaf and `map --check`. The lint, the red rule, the prototype run and mypy on the fixed files are the reviewer's statements; the control plane did not repeat them.
- Looked at when the seat returned: its working copy printed nothing for `git status --porcelain --ignored` and stood at its commit; its scratch folder was empty. Its captures were not committed and were removed with its output folder; a capture name in the section above names a file that no longer exists (order item 0ao). Its working copy was removed too.
- What tickets 89 and 93 rest on does not change with these fixes. Ticket 93 cites two line numbers of this ticket's hook that revision03 moved; its own revision corrects them.

### The review's question, put to the owner with the read-back

While a teammate's disagreement that came in by a pull still stands, this clone's next own commit is judged on its whole tree and refused until its author repins that row (A, as revision04 stands: it is fixed at the first commit anywhere a hook is on; a person who did not make the change must repin it to go on); or a red row that stands unchanged in a commit a remote holds is left out of every judged move (B: nobody repins another's row; nothing on the machine stops it and CI fails on every push until someone fixes it). B changes bytes the tests pin and needs a further revision with its review. The control plane recommends A and says so in the read-back, where the owner's answer counts.

### Token use of revision03 and revision04

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting, revision03 (`D88-3`) | 80 | 20475238 | 136917 | output over (110000 output, 23000000 processed) |
| Delta rule-only review of revision03 (`RR88-3`) | 92 | 21132682 | 123746 | output over |

## Read-back of revision04 (the owner's answer)

Bundle `88-1` was frozen before the read-back: the manifest's `base` is `c24561faf8873264b013db4f20872fd589616d06`, a commit of `cp/wave3` that holds the leaf of revision04 (`PLANNED`) and the bundle, and its `branch` is `cp/wave3-88-commit-gate`; no other byte of the bundle changed (commit `9ab81af7`). The manifest's sha256 is `2742a785ec29c9977a565e03c7e0122515ef6a63d1e7e857f4a31bdaac25d9d8`, and the lint gives `LINT PASS`.

The read-back was made by the released script: `READBACK WRITTEN sha256=757b377b0c407df3d6f7c2fcd29c733b6200ea4569f0d2a362b1b8c9705b9629` (177 lines, 21811 bytes; seven rows of the owner's words, sixty-two of what will be built, seventeen of what will not). The message to the owner (2026-12-29) gave the file, a summary of three sentences written by hand and marked as the control plane's own, the main entries of what is not built, and the one choice the delta review left (entry N11: the next own commit after a pulled disagreement is refused until its row is repinned, A, or such a row is left out, B, which needs a further revision), with the control plane's recommendation of A. The owner answered on 2026-12-29: "A" (`REQ-20261120-044`, order item 0at). It is the confirmation; the bundle stands as A and does not change.

## Dispatch of revision04

**The confirmation record** `doc/handoffs/2026/workflow-governance/bundle/88-1.confirmation.json` was written by the released script (`RECORD WRITTEN sha256=2742a785ec29c9977a565e03c7e0122515ef6a63d1e7e857f4a31bdaac25d9d8`).

**The working copy.** `.worktrees/slot-02` on the new branch `cp/wave3-88-commit-gate` at the base, unchanged by the control plane; the dispatch forbids the seat a clone, a worktree or a copy of the project (order item 0an).

**RED0**: the base runner's `red` on the frozen bundle with that working copy: `62 failed`, each because the file does not exist, `RED VALID`, exit 0; its scratch directory was empty after it. The runner's `check` printed `HEAD OK`, `BRANCH OK cp/wave3-88-commit-gate`, `STATUS CLEAN`, `CONFIRMATION OK` with the manifest's digest and `EFFORT OK high` from the control plane's own shell. The captures were not tracked and were removed after this record was written.

**LOOKUP** at the dispatch: `CANDIDATE` for tickets 18, 65 and 66, `LOOKUP PASS 3`; `map --check` passed.

**The state row** of the leaf is `IN_PROGRESS` with the manifest's digest, and the bundle lint with `--ticket` passes.

**The dispatch file** is `doc/handoffs/2026/workflow-governance/dispatch/JAS-88-1.yaml`, for a new `implementation-standard` seat in `.worktrees/slot-02`, run id `JAS88-1`, out directory `.worktrees/88-impl-out`. Its `steps` are those of the leaf's **Order** bullet. Lines that are the control plane's and not the leaf's: those of ticket 87's dispatch (the review record of ticket 87, "Dispatch of revision02"), and "changing the published `index_pins.py` or any other file under `skills/`", "running git config in your worktree or in the control plane's checkout", and "every scratch repository, scratch remote and scratch clone that a test or you make is of a scratch repository".

## Revision05: the draft and bundle `88-2` (control plane, 2026-12-29)

Revision04 was implemented, and its code review `R88-1` returned `CHANGES_REQUESTED` on the candidate `ceb8a5daa70db3022716c08c9cd58236269d75f9` (`doc/reviews/workflow-governance/88-commit-gate-of-a-target-project-code-review.md`, with the control plane's reason for a new closure revision at its end). Revision05 is revision04 with the corrections that review asks for, pinned by acceptance cases where a black-box case can show them: the same one closure.

A ticket-drafting seat (run `D88-5`, profile `ticket-review`, model `claude-opus-5-5`, effort `high`) wrote the leaf of revision05 and bundle `88-2` from a request of the control plane (`.worktrees/88-draft5-out/D88-5_BRIEF.md`, not tracked) and from the six cases and the counter-mutations the reviewer left. The control plane copied the fourteen files in unchanged: the leaf, the manifest (sha256 `81c9007fc535723be8a10306b7acf0fb74efff14b5bb42b0df619670f0a410e2`, `base` and `branch` `<AT_DISPATCH>`, `ticket.revision` 5; 9 cells, 69 cases with 69 sentences, 48 mutations, 21 `not_built` entries, 7 `owner_words`), four test files and eight data files.

### What revision05 holds beyond revision04

- Seven new cases with their sentences and eight new mutations (M41 to M48): a separator line under a content row hides nothing, at a commit, in CI's line and in `--check` (S88-01, two mutations, one per reader); the four behaviours of S88-02; a content row whose leaf is a gitlink is a red with `SKIP_NO_BLOB` (S88-03); the wording of the refusal `PROJECT_HOOKS` (S88-05).
- The reference `data/project-hooks.md`: where a header is defined (S88-01); the two sentences of S88-05; the first `fix:` line with its interpreter (S88-07), which now reads `fix: in the project's top folder run py -3 .githooks/index_pins.py --write (or python3 .githooks/index_pins.py --write if py is not found), then git add the index file named above and commit again; a digest cell that has no hash first needs sha256: and 64 zeros`; the last bullet of section 7 on a push into the clone (S88-04, choice A, not yet answered by the owner).
- S88-06 (`AGENTS.md` P0) is stated in the leaf with its evidence, the strict checker's cell and the code review's reading; no cell or gate was added.
- Four new `not_built` entries: rows of the wrong shape left out at a commit (S88-09, for the reopening); `status` does not look at whether the hook file can be executed; `install` in a project that ignores the hooks folder; a push into the clone (S88-04, choice A).
- The leaf's MH line without a disposable clone (order item 0an); a path a person walks, in words; the three files of `ceb8a5da` named as starting material, on a new branch from the tip that holds this leaf. Cell L1 names bundle `88-2`.
- Choice A of S88-04 stands in exactly three places, so that it can be replaced: the last bullet of section 7 of the reference, the last `not_built` entry, and the leaf's bullet of S88-04. The seat notes that under A ticket 89 needs a change: as drafted it refuses an agent's push only from a clone whose hooks are off.

### What the control plane checked of the draft

- Each of the fourteen files has a digest that the seat's report gives, holds no CR byte and ends in a line break. Unchanged against bundle `88-1`, byte for byte: `data/reference-transaction`, `data/workflow-ownership.old`, `data/workflow-ownership.new`, `data/agents-ownership.old`, `data/agents-ownership.new`, `data/tickets-index-template.old`.
- The digest of every `tests` and `data` entry is that of its file. Every sentence, mutation and `not_built` entry of bundle `88-1` stands unchanged in `88-2`; `owner_words` and `seat` are equal to those of `88-1`. Each `owner_words` row occurs once as a first cell in the requirement file and holds its quotation.
- The seat's working copy printed nothing for `git status --porcelain --ignored` and its scratch folder was empty when looked at; this repository's own hooks setting is unchanged.
- Not repeated by the control plane (the seat's statements, for the rule-only review to check): the lint on a copy with `base` and `branch` filled (`LINT PASS`), the runner's `red` on that copy (`69 failed`, `RED VALID`), a prototype that passes the 69 cases and the strict checker, the candidate of revision04 failing 15 cases (the cases of S88-01 and S88-03 and thirteen that compare the old first `fix:` line), each of the 48 mutations turning its case red by an assertion, one further wrong script per new case, X1 and X2 equal. The new cases ran on Windows only.
- What the seat did beyond the request: two mutations for S88-01; the case of S88-03 asserts the code exactly; the new `fix:` line also says "git add the index file named above" where the old one said "stage the index". The last is the owner's to see in the read-back.
- What other tickets rest on (the seat's statement, to be read again when ticket 93 is dispatched): the hook file is byte for byte that of `88-1`; lines 85 and 125 of the reference and lines 12 and 37 of the hook file hold the same text at the same numbers; the leaf's decision 1 now stands at line 163, where ticket 93 cites line 150.

### Token use of the draft

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting (`D88-5`) | 97 | 30103537 | 119577 | over both (110000 output, 23000000 processed): two scripts, a hook file, three test files and 48 mutations proved against a prototype |

## Revision05 (commit `eea60271`), independent `ticket-review` seat, review limited to the change

Run `RR88-5`, profile `ticket-review`, model `claude-opus-5-5`, effort high; a rule-only review before the dispatch, outside the count of `CodeReview.md` §5, process tier strict. Reviewed: the leaf `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md` as `git diff 117ac111 eea60271` changes it, bundle `doc/handoffs/2026/workflow-governance/bundle/88-2/` against bundle `88-1`, and the row of ticket 88 in `modules/tickets/workflow-governance/README.md`. Working copy `.worktrees/slot-01`, detached at `dfd9ccba935dc4c4357383f03ac0811dfe03d368`, the tip of `cp/wave3`; between `eea60271` and it only the work log changes. Python 3.11.9, pytest 9.1.1, mypy 2.3.0, git 2.54.0.windows.1, Windows 11, Git Bash and Windows PowerShell 5.1. Rules read: `AGENTS.md`, `spec-bundle.md` (whole), `ticket-decomposition.md`, the test-matrix passages of `specification-ticketing.md` and `review-checks.md`, `modules/tickets/TEMPLATE.md`, the code-review record of R88-1 with its disposition, the draft's account at the end of the ticket-review record, and, for the form, the section of RR87-3. Captures: `.worktrees/88-rr5-out/RR88-5_*`; my prototype builder, prototype, mutation driver, probes and fix scripts are there too (`RR88-5_mkproto.py`, `RR88-5_proto3_index_pins.py`, `RR88-5_proto3_project_hooks.py`, `RR88-5_mut.py`, `RR88-5_probe.py`, `RR88-5_fix.py`, `RR88-5_manifest.py`, `RR88-5_apply.py`).

**Verdict: `CHANGES_REQUESTED`.**

Revision05 is one closure, items A to E, and every change traces to a finding or note of R88-1 or to its disposition; the 62 old test functions, sentences, M01 to M40, the seventeen old `not_built` entries, `owner_words`, `seat`, the hook file and the six data files stand, and the draft's runs repeat. One correction is closed by half: the reference defines the new header rule for content cells only, and the reader of a commit has no guard for a commit pin, so a prototype that follows the reference passes all 69 cases and still lets a separator line under a commit pin hide a stale row at a commit and in CI's line (S88R5-01, High). A separator line under a row of neither kind hides the rows below it in both readers and is named nowhere (S88R5-02). The new first `fix:` line does not work after a refused `git commit -a`, and it says "the index file" where a refusal can name several (S88R5-03). Three Low findings make a `not_built` sentence, the Order bullet and one reference sentence true and safe as written (S88R5-04 to S88R5-06). All fixes are below; with them applied the lint, `red`, my prototype, the candidate and the mutations give what "The state with all fixes applied" says.

### Found correct

1. **One closure, and the three things beyond the review's words.** The leaf's rows, "What revision05 corrects", decisions 11, 12, 16 and 18, the TDD lists, the defect-class rows 3 and 6, the Order bullet, CHECK, RED, P0, the mutation evidence, MH and the path a person walks change; the owner's words, the items, "Not in this ticket" and the boundary and ownership blocks do not. Each new case answers one line of R88-1: S88-01, CM-A to CM-D of S88-02, S88-03, S88-05. The four new `not_built` entries are S88-09, the two notes and S88-04 as the disposition names them. The two mutations for S88-01 stand: R88-1 named both readers, and M42 alone turns the case red when only `--check` is left blind. The case of S88-03 asserting the code stands: R88-1's smallest fix names `SKIP_NO_BLOB`, and the wrong script W07 (`SKIP_UNTRACKED`) shows why. The line's "git add the index file named above" in place of "stage the index" stands as a direction, since a person who is not an engineer does not know "stage"; its words are corrected by S88R5-03.
2. **The cases, run.** The candidate's three files (`git show ceb8a5da…`) against the 69 cases: `15 failed, 54 passed`, the cases of S88-01 and S88-03 and the thirteen that compare the first `fix:` line (`RR88-5_CANDIDATE.txt`); so the cases of S88-02 and S88-05 describe what the candidate does right. My prototype that follows the reference as written (the candidate with the content-cell guard in both readers, the stage-0 mode kept and a gitlink reported as `SKIP_NO_BLOB`, REV and OLD resolved at the boundary, `Literal` and `NewType` types, the new line): `69 passed` (`RR88-5_PROTO.txt`), and `mypy --strict` passes on it. M41 to M48 on my final prototype: each red by an assertion. My own wrong scripts, none of W01 to W08: V1 (a separator line inside a body ends the table at a commit), V2 (a red row is left out when any remote commit had a red row in the same index file), V3 (a repository path accepted only when it starts with `..`), V4 (the hook writes the fault's output without the `why:` line), V5 (bare `same-commit` accepted only without padding), V6 (a gitlink hashed as the text of its commit id), V7 (the `PROJECT_HOOKS` subject without its folder): each red by an assertion (`RR88-5_MUTATIONS.txt`). Each new case proves what its sentence says, except the case of S88-01 (S88R5-01).
3. **The old mutations after the corrections.** The corrections touch the header rule (only rows followed by a separator line, which no old case has), the types of REV, OLD, the codes, the write states and the command, the stage-0 read of a content row, and the text of the first `fix:` line. Written as their sentences read against my final prototype, I ran M05, M07, M10, M14, M16, M24, M28, M32, M33, M35, M36, M38 and M39: each red by an assertion. M01 to M04, M06, M08, M09, M11 to M13, M15, M17 to M23, M25 to M27, M29 to M31, M34, M37 and M40 change the hook file, the installer's refusals or `status`, or a code path no correction touches; the thirteen cases that compare the line compare the helper's constant, so a mutation that changes behaviour, not text, stays red. None is made ambiguous by the change.
4. **Nothing of revision04 lost.** `diff -r` of the bundles: the three acceptance files only gain functions at their end; the helper changes only `FIX_MISMATCH`; `reference-transaction` and the five other kept files are equal byte for byte. In the manifest: `ticket.revision` 5, `base` and `branch` `<AT_DISPATCH>`, L1 names `88-2`, the eight other cells, `seat`, `owner_words`, `pass_at_base` (empty), `edits` (empty) and `sentence_language` are equal; the 62 old sentences are equal and in their old order; M01 to M40 are equal; the seventeen old `not_built` entries are equal and first (`RR88-5_MANIFEST_CMP.txt`). The reference changes in six places, each needed: section 1 (S88-03), section 2's header rule (S88-01) and the first `fix:` line (S88-07), section 3's linked worktree and section 4's `PROJECT_HOOKS` (S88-05), and the last bullet of section 7 (S88-04).
5. **The reference** agrees with the cases and the scripts in each changed sentence, apart from S88R5-01, S88R5-03 and S88R5-06; the line of `PROJECT_HOOKS` is the script's, byte for byte.
6. **The sentences for the owner.** The seven new sentences are plain `zh-Hant` and say no more than their cases, apart from that of S88-01 (S88R5-01). The new `not_built` entries 18 to 20 are true of the candidate and of my prototype (`RR88-5_PROBES_header.txt`, `RR88-5_PROBES_walk.txt`): a stale content row with one cell more and a stale row whose revision cell reads `same commit` were committed; with the hook file at mode `100644` in the index `status` printed `HOOKS ON` and a disagreeing commit was still refused on this host, and entry 19 says "沒有量過" for Linux; in a project that ignores `.githooks/`, `install` exited 2 at `git add` twice and left `core.hooksPath` unset. Entry 21 is S88R5-04.
7. **Choice A as drafted.** Its three sentences say the same thing and are true of the candidate's hook: `git push . <disagreeing commit>:refs/heads/self` exited 0 and made the branch, where `git branch` to the same commit was refused (`RR88-5_PROBES_walk.txt`); the cause (git looks for the hooks of a push in the repository folder) is R88-1's trace, which I did not repeat. They are plain. The `not_built` sentence says more than is true about ticket 89 (S88R5-04).
8. **The leaf.** The template's fields are present; "Closure revision", "Agent Context binding", the TDD lists, `ImplementationHandoff`, the bundle line and L1 name revision05 and `88-2`; the 狀態 row is `PLANNED` without a token. S88-06 is stated with evidence a reviewer can check: T1, and the code review's reading of named things; no black-box case can pin it, because the printed lines and exits are the same (my prototype changes the types and passes the same 69 cases). The Order bullet is right in substance: `install` refuses a dirty worktree, so the starting material comes after it; the candidate's `reference-transaction` equals the data file; at the tip there is no `release-edits/88/`, so D1's fourteen `A` lines hold on a new branch; the Mode bullet still holds. The MH line and the path a person walks follow the disposition. Decision 18's numbers repeat (15 and 2 failed). No line citation of the leaf is stale.
9. **A seat can do it**, once S88R5-05 is applied: `check`, `install` and `red` at a base holding this leaf and `88-2` behave as for revision04 (`red` below); the cells, the mutations as patches against the seat's commit and the starting material need nothing else.
10. **What other tickets rest on.** Tickets 89, 92 and 93 cite nothing that the change or my fixes change: ticket 93 cites lines 85 and 125 of the reference and lines 12 and 37 of the hook file, which hold the same text at the same numbers after my fixes too; ticket 89 rests on `status`'s lines and `fix:` lines, not on the check's; ticket 92 forbids the folder `release-edits/88/`. The leaf's decision 1 stands at line 163, where ticket 93 cites line 150 (its own revision corrects that). Under choice A, ticket 89 needs one change: its item C refuses an agent's commit or push only in a clone whose hooks are off, so it must also refuse an agent's `git push` into a clone (`git push .` or a push whose remote is a folder of a non-bare repository) in a clone whose hooks are on.
11. **The index row** says `PLANNED`, revision05 with bundle `88-2`, the code review that returned `CHANGES_REQUESTED`, the candidate not merged, this review and the owner's answer on a push before the read-back.

### The runs

| Run | Printed | Capture |
| --- | --- | --- |
| Lint of `88-2` as committed | `BAD_VALUE base`, `BAD_VALUE branch`, `LINT FAIL (2)`, exit 1 | `RR88-5_LINT.txt` |
| Lint of a copy with `base` `dfd9ccba…` and `branch` `cp/wave3-88-rr5-probe` (sha256 `41262d9d…`); then with `--ticket` a probe leaf whose 狀態 row carries that digest | `LINT PASS`, exit 0; `LINT PASS`, exit 0 | `RR88-5_LINT.txt`, `RR88-5_LINT_TICKET.txt` |
| Base runner `red` on that copy, `--scratch .worktrees/88-rr5-scratch --run-id RR88-5` | 69 cases, `69 failed`, each `AssertionError: the file does not exist`, `RED VALID`, exit 0; the clone removed | `RR88-5_red_drafted/RED.txt` |
| `mypy --strict --python-version 3.11` on the four test files of `88-2` | `Success: no issues found in 4 source files` | `RR88-5_T1_88-2.txt` |
| The three acceptance files with the candidate's three files | `15 failed, 54 passed` | `RR88-5_CANDIDATE.txt` |
| The three acceptance files with my prototype as the reference reads | `69 passed` | `RR88-5_PROTO.txt` |
| A commit-pin row, a separator line, a stale content row (prototype as the reference reads; with the guard of S88R5-01) | commit made, CI line `COMMIT PASS 0`; refused with `INDEX_PIN_MISMATCH … row 7`, CI line the same | `RR88-5_PROBES_header.txt` |
| A row of neither kind without a pin, a separator line, a stale content row | commit made; `--check` `drift=0 files=0 defects=0`, exit 0, with either prototype | `RR88-5_PROBES_header.txt` |
| Two index files stale in one commit | `COMMIT REFUSED (2)`, two index files named, one `fix:` line | `RR88-5_PROBES_header.txt` |
| The drafted line walked word for word after `git commit` and after `git commit -a`, in Git Bash and in PowerShell; the fixed line the same | drafted: made after `git commit`, after `git commit -a` `--write` prints `rewrote=0` and the commit fails (`no changes added to commit`), then `commit -a` is refused again; fixed: made in all four | `RR88-5_PROBES_walk.txt`, `RR88-5_PROBES_walk2.txt` |
| `git show ceb8a5da…:…/index_pins.py > f` in Git Bash and in PowerShell 5.1; `git restore --source=<commit> --worktree -- <path>` for a path the current commit lacks | Git Bash: the candidate's sha256 `8ee50ad2…`; PowerShell: `275b39b1…`, first bytes `ff fe`; restore: exit 0, the bytes of the commit | (by hand, in the scratch folder, removed) |
| `git push .`, `status` at mode `100644`, `install` with `.githooks/` ignored, wrong-shape rows at a commit | as items 6 and 7 | `RR88-5_PROBES_walk.txt`, `RR88-5_PROBES_header.txt` |
| `ticket_ownership.py lookup --repo . --leaf <leaf>`; `map --repo . --check` | `CANDIDATE` 18, 65, 66, `LOOKUP PASS 3`; `MAP OK 286` | `RR88-5_OWNERSHIP.txt` |
| X1 and X2 with my final prototype at the script's path | equal byte for byte: `drift=0 files=0 defects=1 indexes=2`, exit 1 | `RR88-5_X1.txt`, `RR88-5_X2.txt` |

### Findings

| id | severity | location | finding |
| --- | --- | --- | --- |
| S88R5-01 | High | reference section 2, "The rows judged"; `tests/test_project_hooks_commit.py::test_a_separator_line_under_a_content_row_does_not_hide_the_rows` and its sentence; leaf, S88-01 bullet and 適用的缺陷類別 row 3 | **S88-01 is closed by half.** R88-1 found that both readers take any row followed by a separator line as a header, and its fix extends "the guard `scan` already applies to commit pins". The reference names only a row whose revision cell is a content cell, and the case holds only a content row above the separator. `--check` already has the commit-pin guard; the reader of a commit has none. My prototype that follows the reference passes all 69 cases, and with it a table of a commit-pin row, a separator line and a stale content row was committed, exit 0, and CI's line printed `COMMIT PASS 0`; a table may hold both kinds (reference section 1). With the guard of a commit pin at the commit, both were refused. Fix: the reference names a row that holds a commit pin beside a content row; the case gains that table and asserts the commit and CI's line, and asserts that `--check` reports the separator line as `ROW_SHAPE_MISMATCH`, which the reference states and no case pinned; the sentence names both kinds; mutation M49 is added (M41 and M42 stay and stay red). A case, its sentence and a mutation change. |
| S88R5-02 | Medium | reference sections 2 and 7; `not_built`; leaf, S88-01 bullet and decision 12 | **A separator line under a row of neither kind hides every row below it, in both readers, and nothing says so.** A row whose revision cell is `TBD` and that holds no pin, followed by a separator line, is taken as a header; a stale content row below it was committed, and `--check` printed `drift=0 files=0 defects=0` (both prototypes, and the candidate reads the same way). `not_built` entry 18 says only that such a row is left out. Fixing it in `--check` would change how an index of the commit kind is read, which reference section 1 keeps "exactly as before", so the smallest true fix names it: one sentence of section 2, one bullet of section 7, one `not_built` entry placed before the last, so that the push entry stays last for choice A. The owner's question below. |
| S88R5-03 | Medium | reference section 2, the first `fix:` line; the helper's `FIX_MISMATCH`; `tickets-index-template.new`; leaf, S88-07 bullet | **The new line fails after `git commit -a`, and says "the index file" where a refusal can name several.** After a refused `git commit -a` the leaf is not staged; run word for word, `--write` printed `rewrote=0`, `git add` of the index and `git commit` ended in `no changes added to commit`, and `git commit -a` was refused again, in Git Bash. A refusal of one commit named two index files. The line also omits `python`, the hook's third name. The fixed line, walked word for word after `git commit` and after `git commit -a`, in Git Bash and in PowerShell on Windows, made the commit each time; Linux not measured. The owner reads it in the read-back: `fix: in the project's top folder, git add the ticket files you changed, run py -3 .githooks/index_pins.py --write (if py is not found, python3 or python in place of py -3), then git add each index file named above and commit again; a digest cell that has no hash first needs sha256: and 64 zeros`. No case or sentence changes beyond the constant; the kept edit names `python3` or `python`. |
| S88R5-04 | Low | manifest, the last `not_built` entry; leaf, S88-04 bullet | **The entry promises what ticket 89 does not do.** "代理這樣推送，要由下一張票的代理指令檢查來擋" reads as covered; ticket 89's item C refuses an agent's push only in a clone whose hooks are off. Fix: the entry and the leaf say that ticket 89 needs a change for it. Choice A is not changed. |
| S88R5-05 | Low | leaf, Order bullet | **The starting material needs a shell redirection that PowerShell 5.1 corrupts.** `git show <commit>:<path> > <path>` in Windows PowerShell 5.1 wrote UTF-16 with a byte-order mark (sha256 `275b39b1…` against `8ee50ad2…`); a seat on this host has both shells. `git restore --source=<commit> --worktree -- <path>` writes the commit's bytes with no redirection, also for a path that the branch does not hold (measured). Fix: the bullet names that command. |
| S88R5-06 | Low | reference section 1, the gitlink sentence | **"not a file" can be read to exclude a symbolic link.** R88-1's fix keeps the modes `100644`, `100755` and `120000`, and the candidate hashes a symbolic-link leaf as its link text (R88-1 item 11). Fix: "not a blob (its mode is not `100644`, `100755` or `120000`)". |

### Exact fixes

Leaf `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, edit s88-01-commit-pin, old:

```text
is a content cell is never taken as a header, so a separator line under a content row hides no row
```

new:

```text
is a content cell, or a row that holds a commit pin (the guard `--check` already has), is never taken as a header, so a separator line under such a row hides no row
```

Leaf `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, edit s88-01-m49, old:

```text
because a fix of one reader leaves the other blind.
```

new:

```text
because a fix of one reader leaves the other blind; and M49 (the reader of a commit, under a row that holds a commit pin), added by the rule-only review RR88-5: the reader of a commit had no guard for a commit pin, so a fix that named only content cells let a separator line under a commit pin hide the rows below it at a commit and in CI's line, and the case now asserts that table too. A separator line under a row that holds no pin and whose revision cell is of neither kind still makes that row a header in both readers, so the rows below it are not read; reference sections 2 and 7 and an entry of `not_built` say so, and it is left to this ticket's reopening for items F and G.
```

Leaf `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, edit s88-07-line, old:

```text
fix: in the project's top folder run py -3 .githooks/index_pins.py --write (or python3 .githooks/index_pins.py --write if py is not found), then git add the index file named above and commit again; a digest cell that has no hash first needs sha256: and 64 zeros
```

new:

```text
fix: in the project's top folder, git add the ticket files you changed, run py -3 .githooks/index_pins.py --write (if py is not found, python3 or python in place of py -3), then git add each index file named above and commit again; a digest cell that has no hash first needs sha256: and 64 zeros
```

Leaf `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, edit s88-07-staging, old:

```text
says where to run it and what to stage, and puts the rare clause
```

new:

```text
says where to run it and what to stage (the changed ticket files before `--write`, because after a refused `git commit -a` the leaf is not staged and `--write` then changes nothing; then each index file named, because a refusal can name several; both added by the rule-only review RR88-5, which walked the line in Git Bash and in PowerShell on Windows), and puts the rare clause
```

Leaf `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, edit s88-04-ticket-89, old:

```text
is where an agent's push into a clone is to be refused. No mechanism.
```

new:

```text
is where an agent's push into a clone is to be refused; as drafted, ticket 89 refuses an agent's push only from a clone whose hooks are off, so that needs a revision of ticket 89, as the last entry of `not_built` says. No mechanism.
```

Leaf `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, edit decision-11-m49, old:

```text
the mutations M41 to M48 (decision 18)
```

new:

```text
the mutations M41 to M49 (decision 18; M49 by the rule-only review RR88-5)
```

Leaf `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, edit decision-12-count, old:

```text
revision05 adds four (decision 18), twenty-one in all
```

new:

```text
revision05 adds five (decision 18; the fifth, a separator line under a row of neither kind, by the rule-only review RR88-5), twenty-two in all
```

Leaf `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, edit evidence-m49, old:

```text
the manifest's `mutations` M01 to M48
```

new:

```text
the manifest's `mutations` M01 to M49
```

Leaf `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, edit defect-class-three, old:

```text
a separator line under a content row; a rebase
```

new:

```text
a separator line under a content row and under a row that holds a commit pin; a rebase
```

Leaf `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, edit order-restore, old:

```text
with `git show ceb8a5daa70db3022716c08c9cd58236269d75f9:doc/handoffs/2026/workflow-governance/release-edits/88/<name>`
```

new:

```text
with `git restore --source=ceb8a5daa70db3022716c08c9cd58236269d75f9 --worktree -- doc/handoffs/2026/workflow-governance/release-edits/88/<name>`, which writes the commit's bytes (a `git show` redirected with `>` in Windows PowerShell 5.1 writes UTF-16 instead)
```

Whole files, under `.worktrees/88-rr5-out/RR88-5_new/`:

- `doc/handoffs/2026/workflow-governance/bundle/88-2/data/project-hooks.md`: section 1, "is not a file, such as a gitlink" becomes "is not a blob (its mode is not `100644`, `100755` or `120000`), such as a gitlink" (S88R5-06); section 2, the header sentence names "a row that holds a commit pin (a `git:<40 hex>` and a `sha256:<64 hex>` cell)" beside a content cell and gains the sentence on a row of neither kind without a pin (S88R5-01, S88R5-02); the first `fix:` line is the line of S88R5-03; section 7 gains, before the bullet on a push, the bullet "A separator line under an index row whose revision cell is of neither kind and that holds no pin hides the rows below it, at a commit, in the CI line and in `--check` (section 2)." (S88R5-02). No other byte changes; lines 85 and 125 keep their text and numbers, and the bullet on a push into the clone stays last.
- `doc/handoffs/2026/workflow-governance/bundle/88-2/data/tickets-index-template.new`: "（找不到 py 時改用 `python3 .githooks/index_pins.py --write`）" becomes "（找不到 py 時，以 `python3` 或 `python` 代替 `py -3`）" (S88R5-03).
- `doc/handoffs/2026/workflow-governance/bundle/88-2/tests/project_hooks_support.py`: `FIX_MISMATCH` only, the line of S88R5-03.
- `doc/handoffs/2026/workflow-governance/bundle/88-2/tests/test_project_hooks_commit.py`: `test_a_separator_line_under_a_content_row_does_not_hide_the_rows` gains, after its `STALE` assertion, that `--check` reports the separator line (`<index>:6 ROW_SHAPE_MISMATCH`), and, after its CI assertions, a table of a commit-pin row (`git:<tip>` and the leaf's digest), a separator line and the stale row, whose commit must be refused with the same four lines and the branch unmoved, and whose CI line, after a commit made without hooks, must print the same four lines (S88R5-01). One case changes; no other function changes.
- `doc/handoffs/2026/workflow-governance/bundle/88-2/manifest.json`: the sha256 of the four files above; the sentence of `test_a_separator_line_under_a_content_row_does_not_hide_the_rows` becomes "索引列下面多了一行分隔線時，不論那一列是新種還是舊種釘值，它下面的列照樣被檢查：提交被拒絕，持續整合那一行指令也指出過期的那一列；在新種釘值那一列下面時，檢查程式也指出過期的那一列和那行分隔線。"; mutation M49 is added after M48, on the same case, with the change "The check of a commit takes a row that a separator line follows as a header, also when the row holds a commit pin."; a `not_built` entry is inserted before the last: "索引列的版本那一格既不是舊的一種也不是新的一種釘值、這一列也沒有任何釘值時，它下面若緊接一行分隔線，它下面的列在提交時、持續整合那一行指令和檢查程式裡都不會被檢查；這留到這張票整合後重開它時再做。" (S88R5-02); the last entry becomes "推送到這個複本本身時，包括 git push . 這種推送，分支會移動而不經過檢查，因為 git 在版本庫資料夾裡找推送用的掛勾；要擋代理這樣推送，得改下一張票的代理指令檢查，它現在只擋掛勾沒開的複本裡的推送。" (S88R5-04). `ticket.revision` stays 5 and `base` and `branch` stay `<AT_DISPATCH>`; the control plane sets the revision.

### The state with all fixes applied

Counts: 9 cells, 69 cases with 69 sentences, 49 mutations, 22 `not_built` entries, 7 `owner_words`; `pass_at_base` empty. On that state:

- The ten leaf edits applied by `RR88-5_apply.py`, which reads them from this section and requires each old text once: each applied (`RR88-5_leaf_fixed.md`).
- The lint on a copy of the fixed bundle with `base` `dfd9ccba…` and `branch` `cp/wave3-88-rr5-probe` (sha256 `d697e00d67d4fac2c48c31a86681caff1ea73e2ab419da4425f79cb9e45939bb`): `LINT PASS`; with `--ticket` the fixed leaf with that digest on its 狀態 row: `LINT PASS` (`RR88-5_LINT_TICKET.txt`).
- The base runner's `red` on that copy: 69 cases, `69 failed`, each `AssertionError: the file does not exist`, `RED VALID`, exit 0; the runner removed its clone (`RR88-5_red_fixed/RED.txt`).
- My final prototype (the prototype of item 2 with the commit-pin guard in the reader of a commit and the fixed line): `69 passed` (`RR88-5_FIXED_PROTO.txt`); `mypy --strict --python-version 3.11` on it and the four fixed test files: `Success: no issues found in 6 source files` (`RR88-5_FIXED_T1.txt`). The candidate's files: `15 failed, 54 passed`, the same fifteen cases (`RR88-5_FIXED_CANDIDATE.txt`). X1 and X2 equal.
- Mutations on that prototype with the fixed tests (`RR88-5_MUTATIONS.txt`): M41 to M49 each red by an assertion; V1 to V7 red; M05, M07, M10, M14, M16, M24, M28, M32, M33, M35, M36, M38 and M39 red. The prototype that follows the drafted reference (no commit-pin guard at a commit) is M49, and it now fails the case.

### If the owner chooses B

The hook would have to run for a push into the clone, which needs a `core.hooksPath` that git can find from the repository folder, an absolute path, the thing decision 6 refused because it breaks when the folder moves and in a second worktree. So `install`'s setting line, its `next:` line, `HOOKS_PATH_OTHER` and `status`'s `fix: git config core.hooksPath .githooks`, with reference sections 4 and 5 and the install and status cases that pin the relative value, would change, and ticket 89, which rests on `status`'s lines and `fix:` lines, would be revised with them. The three places of choice A would become a case that `git push .` of a disagreeing commit is refused, with its sentence and a mutation.

### Questions only the owner can answer

- S88R5-02: a separator line under a row of neither kind that holds no pin hides every row below it at a commit, in CI and in `--check`. Name it now and leave it to this ticket's reopening for items F and G (as the fixes above draft it), or fix it in this revision, which changes how `--check` reads a table of the commit kind in this repository and in every project? I recommend naming it now: it needs a row that is neither kind, which S88-09 already hands to the reopening, while the fix of `--check` changes published behaviour that reference section 1 keeps.
- The question on a push into the clone (A or B) stays open as the request says; nothing here decides it.

### Residue

- Not run: Linux (the new and changed cases, the fixed line in a Linux shell, `not_built` entry 19 on Linux); they are judged by reading, and the implementing seat's C1 is their first run there. The cause stated in choice A's sentences is R88-1's trace, not mine.
- Cases a wrong script could still pass, judged not worth a case here: a row with a malformed pin followed by a separator line at a commit (`--check` has the guard, the reader of a commit not); `--write` rewrites rows of the commit kind in index files that the refusal did not name (existing behaviour, harmless to the commit).
- My scratch folder `.worktrees/88-rr5-scratch/` is empty: I removed by full path the candidate's files, the three prototypes, the two bundle copies and the fixed bundle, the probe leaves, the fixture folders `RR88-5_p_proto`, `RR88-5_p_proto2`, `RR88-5_p_walk`, `RR88-5_p_walk2` and the two hand probes, the mypy cache and my scripts (copies kept in the output folder). The runner removed its clones `RR88-5-red`. In my working copy I removed the installed tests, the folder `release-edits/` and every cache; `git status --porcelain --ignored` prints nothing and `HEAD` is `dfd9ccba`. I installed the hook only in fixture repositories in the scratch folder, ran no `git config` outside them, changed nothing elsewhere, and committed and pushed nothing.

### Files of the fixes

| File under `.worktrees/88-rr5-out/RR88-5_new/` | sha256 |
| --- | --- |
| `doc/handoffs/2026/workflow-governance/bundle/88-2/manifest.json` | `fd09bd933f9bce0047babb41223635d95dcd8667b0395a514975c9172369d161` |
| `doc/handoffs/2026/workflow-governance/bundle/88-2/data/project-hooks.md` | `4db5f24113ebf957a4b0cef69d3e4c140e6b2a4bd7e7c866924396a1714a4a35` |
| `doc/handoffs/2026/workflow-governance/bundle/88-2/data/tickets-index-template.new` | `942f2ea30a9d6a1675ee14317f360cd6a5f2a68142134b062b609ba03a1d458f` |
| `doc/handoffs/2026/workflow-governance/bundle/88-2/tests/project_hooks_support.py` | `8bbe4ef975a08b7b6fce05c35278ee23b66b1adbaa8ced98a4c2e3d876a66e9c` |
| `doc/handoffs/2026/workflow-governance/bundle/88-2/tests/test_project_hooks_commit.py` | `46aa8275786e9bdefa4ab3b1daf5bda3031c8f5b72559567b59604588de05849` |

## Revision06: the exact fixes of the review of the change applied (control plane, 2026-12-29)

Under the strict tier the control plane applied the six fixes of `RR88-5` word for word, and there is no further review round before the dispatch (L-19).

- The five files the reviewer left whole under its output folder (the manifest, the reference `data/project-hooks.md`, the kept edit `data/tickets-index-template.new`, the helper `tests/project_hooks_support.py` and `tests/test_project_hooks_commit.py`) were hashed against the digests the section gives and copied in unchanged.
- The section's ten leaf edits (`s88-01-commit-pin`, `s88-01-m49`, `s88-07-line`, `s88-07-staging`, `s88-04-ticket-89`, `decision-11-m49`, `decision-12-count`, `evidence-m49`, `defect-class-three`, `order-restore`) were applied by a script that takes each old and new text from the section and requires the old text to occur exactly once.
- Then, as the control plane's own part of a new revision: the leaf's rows "Agent Context binding" and "Closure revision" say revision06, the manifest's `ticket.revision` is 6, and the index row says revision06. The manifest's sha256 is now `e2d972b6f58cd4321e5532e34de5fd48fb68d9f8fa65ae1f393b02db955f3e62`, with `base` and `branch` `<AT_DISPATCH>`: 9 cells, 69 cases with 69 sentences, 49 mutations, 22 `not_built` entries, 7 `owner_words`.
- Checked after the change, against the manifest of revision05: the sentences that differ are those of `test_a_separator_line_under_a_content_row_does_not_hide_the_rows`; the mutations that differ or are new are M49; the `not_built` entries that are new or changed stand at N21, N22; `owner_words`, `seat` and the cells are equal. The digest of every `tests` and `data` entry is that of its file; each `owner_words` row occurs once as a first cell in the requirement file and holds its quotation; `lookup` on the leaf and `map --check`. The lint on a filled copy, the red rule, the prototype run, the mutations and mypy on the fixed files are the reviewer's statements; the control plane did not repeat them, and the lint runs again when `base` and `branch` are filled.
- Looked at when the seat returned: its working copy printed nothing for `git status --porcelain --ignored` and stood detached at `dfd9ccba`; its scratch folder was empty; this repository's own hooks setting is unchanged. Its captures were not committed and are removed with its output folder; a capture name in the section above names a file that no longer exists (order item 0ao).
- **Two questions are with the owner before the freeze.** (1) A push into the clone, A or B (S88-04; A is drafted). (2) S88R5-02: a separator line under a row of neither kind that holds no pin hides the rows below it; name it now, as the fixes draft it, or fix it in this revision, which changes how `--check` reads a table of the commit kind everywhere. If the owner chooses otherwise than drafted, the leaf and the bundle change again before the freeze.
- The first `fix:` line the owner will read: `fix: in the project's top folder, git add the ticket files you changed, run py -3 .githooks/index_pins.py --write (if py is not found, python3 or python in place of py -3), then git add each index file named above and commit again; a digest cell that has no hash first needs sha256: and 64 zeros`. The reviewer walked it word for word in Git Bash and in PowerShell on this host, after `git commit` and after `git commit -a`; Linux was not measured.

### Token use of the review of the change

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Review limited to the change (`RR88-5`) | 94 | 22937622 | 115147 | processed within (23000000); output over (110000): ten leaf edits and five whole files of fixes |

## Read-back of revision06 (the owner's answer)

Bundle `88-2` was frozen before the read-back (commit `2364902e`): the manifest's `base` is `5f8737f08cd33e3c31806d136ddfa0fb09e54c09`, a commit of `cp/wave3` that holds the leaf of revision06 (`PLANNED`) and the bundle, and its `branch` is `cp/wave3-88-commit-gate-r5`; no other byte of the bundle changed. The manifest's sha256 is `9962a3c9c4e83a7aef211f6ea6ab6ad5e8117d0c20629a20480f69b25e4714f5`, and the lint gives `LINT PASS`.

The read-back was made by the released script: `READBACK WRITTEN sha256=39428c8ca565d4eed97170c7801fa4d7f0fcb97b92a5c78761ef39451ced9daf` (196 lines, 25167 bytes; seven rows of the owner's words, sixty-nine of what will be built, twenty-two of what will not). The control plane gave the owner the file with a short summary marked as its own and wrote that one word is enough. The read-back came with two choices, each drafted as the control plane recommended: a push into the clone runs no hook (A, named as not held, entry N22, with ticket 89 to refuse an agent's command of that kind; or B, an absolute hooks path), and a separator line under a row of neither kind of pin hides the rows below it (named now, entry N21, and fixed in the ticket's reopening; or fixed in this revision). "88兩個選擇照建議" takes both as drafted, so the bundle does not change. The owner answered on 2026-12-30, in one message for the read-backs of tickets 87, 88 and 90: "三張都派，88兩個選擇照建議" (`REQ-20261120-044`, order item 0au). It is the confirmation; the bundle does not change.

## Dispatch of revision06

**The confirmation record** `doc/handoffs/2026/workflow-governance/bundle/88-2.confirmation.json` was written by the released script (`RECORD WRITTEN sha256=9962a3c9c4e83a7aef211f6ea6ab6ad5e8117d0c20629a20480f69b25e4714f5`).

**The working copy.** `.worktrees/slot-02` on the new branch `cp/wave3-88-commit-gate-r5` at the base, made by the control plane and unchanged by it; the dispatch forbids the seat a clone, a worktree or a copy of the project (order item 0an).

**RED0**: the base runner's `red` on the frozen bundle with that working copy: `69 failed`, each because the file of the ticket does not exist, `RED VALID`, exit 0; its scratch directory was empty after it and the working copy printed nothing for `git status --porcelain --ignored`. The runner's `check` printed `HEAD OK`, `BRANCH OK cp/wave3-88-commit-gate-r5`, `STATUS CLEAN`, `CONFIRMATION OK` with the manifest's digest and `EFFORT OK high` from the control plane's own shell. The captures were not tracked and were removed after this record was written.

**LOOKUP** at the dispatch: `CANDIDATE` for tickets 18, 65 and 66, `LOOKUP PASS 3`; `map --check` passed (`MAP OK 286`).

**The state row** of the leaf is `IN_PROGRESS` with the manifest's digest, and the bundle lint with `--ticket` passes.

**The dispatch file** is `doc/handoffs/2026/workflow-governance/dispatch/JAS-88-2.yaml`, for a new `implementation-standard` seat in `.worktrees/slot-02`, run id `JAS88-2`, out directory `.worktrees/88-impl-out`. Its `steps` are those of the leaf's **Order** bullet. It is written from the dispatch files of the first seats of tickets 87 and 88, and three seats work at the same time (tickets 87, 88 and 90, in `.worktrees/slot-01`, `slot-02` and `slot-03`). Lines that are the control plane's and not the leaf's, beside those of the earlier dispatches: "running `project_hooks.py install`, or any command that sets `core.hooksPath`, in your worktree or in the control plane's checkout" (the hook of this ticket is never installed in this repository); and the pointer to the code-review record among `read_first`; and, in every dispatch from now on: the contract on `AGENTS.md` P0 (finite states as named types, an outside value turned into a typed value where it enters), which three new scripts of this wave did not meet; that the STATEMENT names every capture that is not of the last commit and holds only what the seat ran or read (finding S88-08); that a file written outside the seat's folders carries the run id and is removed (the first seat of ticket 87 left two); and, as the last step, that the working copy holds no cache folder.

## Revision07: the draft and bundle `88-3` (control plane, 2026-12-31)

Revision06 was implemented, and its code review `R88-2` returned `CHANGES_REQUESTED` on the candidate `28b170ad83ca80433c0787fd2d9cdea50127c272` with four findings (`doc/reviews/workflow-governance/88-commit-gate-of-a-target-project-code-review.md`, with the control plane's disposition at its end). Three are defects of the ticket and its bundle, and one of them lets a disagreeing commit through (S88-10: a content row written outside its table is never judged). Revision07 is revision06 with the corrections that review asks for, pinned by acceptance cases: the same one closure, items A to E.

A ticket-drafting seat (run `D88-7`, profile `ticket-review`, model `claude-opus-5-5`, effort `high`) wrote the leaf of revision07 and bundle `88-3` from a request of the control plane (`.worktrees/88-draft7-out/D88-7_BRIEF.md`, not tracked) and from the four cases and the counter-mutations the reviewer left. The control plane copied the fourteen files in unchanged: the leaf, the manifest (sha256 `df515edd85b8e124f32c70ea5a213cd3614792568ac710126bcfa561fc1f9b42`, `base` and `branch` `<AT_DISPATCH>`, `ticket.revision` 7; 9 cells, 88 cases with 88 sentences, 68 mutations, 26 `not_built` entries, 7 `owner_words`), four test files and eight data files.

### What revision07 holds beyond revision06

- S88-10, drafted with choice A, which the owner has not yet confirmed. The reference says, for both readers, what a table is and what ends it. A line that is not a row of a valid table and holds, between bars, a `same-commit` cell and a cell with `sha256:` is a red in both readers: at a commit and in CI's line it is the new code `INDEX_PIN_OUTSIDE_TABLE` with a `fix:` line of its own; in `--check` and `--write` it is the existing `ORPHAN_PINNED_ROW`, and `--write` leaves the line as it is. Seventeen new cases with their sentences and seventeen mutations (M50 to M62, M65 to M68): the reviewer's two; eleven ways a content row can stand outside a table (after a blank line, an HTML comment or a line of text, without its leading bar, after a row without one, in a quoted table, after a line of spaces and tabs, under a header without the pin columns, followed by a separator after a blank line, with CR LF line ends, under a header that starts with a byte-order mark); four honest indexes that must still pass (running text that mentions the pin, an example row in a fenced code block of either kind, a table indented under a list item).
- S88-11 and S88-12: the reviewer's cases for the row text in the key of a left-out row and for a content row whose leaf is a symbolic link, each with a sentence and a mutation (M63, M64).
- S88-13 (`AGENTS.md` P0) is stated in the leaf with its evidence, naming each place where git's output enters; no cell or gate was added.
- The reference `data/project-hooks.md`: the paragraphs above; the corrected last sentence of section 2 on a row with a malformed pin followed by a separator; the hook's silent exit 1 when git gives it no top; that `index_pins.py` removes `GIT_CEILING_DIRECTORIES` for its git children.
- Four new `not_built` entries (a row outside a table is named, not compared and not rewritten; a whole table inside a code block is still checked as a table; an example row written between bars in running text is refused; an index file that starts with a byte-order mark is found only by the commit and CI checks), and entry 21 rewritten, because the corrected sentence of the reference made it ambiguous.
- The leaf: "What revision07 corrects"; the MH line says the time is measured while no full-suite lock is held; the three files of `28b170ad` named as starting material, on a new branch from the tip that holds this leaf; where pytest's temporary folder stands. Cell L1 names bundle `88-3`. The boundary block, the ownership blocks and D1 are unchanged.
- Choice A stands in the places the seat's report lists (its section 7), so that it can be replaced by choice B (the readers stay as they are, and the reference and one `not_built` entry say that a row written outside its table is not checked).

### Lines a person reads that are new or changed (the seat's report, word for word)

- `INDEX_PIN_OUTSIDE_TABLE <index file> row <line>`
- `fix: move each row named above into its table, as a line that starts with | directly below the table's other rows, with no blank or other line between, then git add the index file and commit again; a file that starts with a byte-order mark first needs to be saved without one`
- `--check` and `--write` print no new text: such a row gives the published line `ORPHAN_PINNED_ROW  pinned row outside a valid table`.

### What the control plane checked of the draft

- Each of the fourteen files has a digest that the seat's report gives, holds no CR byte and ends in a line break. Unchanged against bundle `88-2`, byte for byte: seven data files (`data/agents-ownership.new`, `data/agents-ownership.old`, `data/reference-transaction`, `data/tickets-index-template.new`, `data/tickets-index-template.old`, `data/workflow-ownership.new`, `data/workflow-ownership.old`) and `tests/test_project_hooks_install.py`.
- The digest of every `tests` and `data` entry is that of its file. Every sentence and every mutation of bundle `88-2` stands unchanged in `88-3`; of the `not_built` entries of `88-2` only entry 21 changed; `owner_words` and `seat` are equal to those of `88-2`. Each `owner_words` row occurs once as a first cell in the requirement file and holds its quotation.
- The seat's working copy printed nothing for `git status --porcelain --ignored` and its scratch folder was empty when looked at; this checkout is clean, its hooks folder holds only `pre-push` and its hooks setting is unchanged.
- Not repeated by the control plane (the seat's statements, for the rule-only review to check): the lint on a copy with `base` and `branch` filled (`LINT PASS`), the runner's `red` on that copy (`88 failed`, `RED VALID`), a prototype that passes the 88 cases and the strict checker, the same 88 with the data files in CR LF, the candidate of revision06 failing exactly the thirteen cases of S88-10, each of the 68 mutations turning its case red by an assertion, nine wrong scripts each failing their new cases, X1 and X2 equal, the shipped template after its kept edit not made a red. The new cases ran on Windows only.
- What the seat did other than the request: a new code at a commit, with its reason (each of the three existing codes compares a leaf named under a header, a line outside a table has no header, and their `fix:` lines end in `--write`, which leaves such a line unchanged); it read the implementing seat's 49 patches to prove M01 to M49 against its prototype, and six of them (M10, M34, M41, M42, M43, M49) no longer apply as written because the lines around them moved, which the next implementing seat will meet too; M41 and M49 stay red by another assertion.
- What other tickets rest on (the seat's statement, to be read again when tickets 89 and 93 are dispatched): no line of `install` or `status`, no exit, the binding, the mark's path and the hook file change; the reference's sections 3 to 7 moved down by 13 lines and the leaf's decisions by 10; ticket 93 cites the leaf's decision 1 as line 150, which was line 163 before this revision and is line 173 now.

### Token use of the draft

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting (`D88-7`) | 130 | 43405920 | 163441 | over both (110000 output, 23000000 processed) by a wide margin: nineteen cases, 68 mutations and nine wrong scripts proved against a prototype, and an enumeration of twenty-two ways a row can be written |

## Revision07 (commit `0b1f2ddf`), independent `ticket-review` seat, review limited to the change

Run `RR88-7`, profile `ticket-review`, model `claude-opus-5-5`, effort high; a rule-only review before the dispatch, outside the count of `CodeReview.md` §5. Reviewed: the leaf `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md` as `git diff cd590f65 0b1f2ddf` changes it, bundle `doc/handoffs/2026/workflow-governance/bundle/88-3/` against `88-2`, and the row of ticket 88 in `modules/tickets/workflow-governance/README.md`. Working copy `.worktrees/slot-02`, detached at `3227a706d57e45aeeea39d4f3662af5eab2b0f05` (its leaf and bundle are those of `0b1f2ddf`). Tools: git 2.54.0.windows.1, Python 3.11.9, pytest 9.1.1, mypy 2.3.0. My prototype is the candidate's `index_pins.py` of `28b170ad` with reference section 2 built in as its words read, made by the script `RR88-7_make_proto.py.txt` (it adds switches that are off unless an environment variable names them, for the wrong scripts and mutations below); the prototype as last run is `RR88-7_prototype_index_pins.py.txt` (sha256 `915df6d7bd6e002ad5bbaa6a830395d45d44fc8e3ba1f6d5ca0bd5924403d0b8`). All captures are in `.worktrees/88-rr7-out/`.

**Verdict: `CHANGES_REQUESTED`.**

The draft closes S88-11, S88-12 and the notes, and its new code and its eleven ways hold. S88-10 is not closed whole. The paragraph on fenced code blocks lets everything below a fence go unlooked at when the fence does not close in the reader's eyes, and under its words a closing line that is indented (a code block in a list item) or ends in a space, both of which Markdown accepts, closes nothing. No case puts a line below a fenced code block, so a script whose fence never closes passed all 88 cases (S88R7-01). The guard also refuses every content row below a row of neither kind that a separator line makes a header, which the definition makes a table that is not valid. Reference section 2, section 7 and `not_built` entry 21 still say that those rows are not read, so the contract contradicts itself where an implementation could leave the old hole open (S88R7-02). Six low findings make the sentences, the fourth `fix:` line and the S88-13 bullet exact. With all fixes applied, my prototype passes all 92 cases, also with every installed data file in CR LF, and every new mutation turns its case red.

### Found correct

- **One closure.** Every change of the leaf, the bundle and the index row traces to S88-10 to S88-13, a note of `R88-2` or the control plane's disposition. Revision06 is not reopened: the boundary block, the ownership blocks, D1, the Mode bullet, the owner's words and the items are unchanged.
- **The fourth code `INDEX_PIN_OUTSIDE_TABLE` stands.** The draft's reason is right: each of the three codes compares the leaf that a leaf cell under a header names, and its `fix:` line would send the person to `--write`, which leaves such a line as it is. Nothing a caller relies on changes. The exit stays 1. The first line `COMMIT REFUSED (<k>)` counts the new lines like the others, and the `why:` line is unchanged. `COMMIT PASS <n>` can count such a row only when `--moved-from` leaves it out. `--moved-from` keys it on code, index file and row text, with leaf blob `None`. The hook passes the output on and acts on the exit alone, and ticket 89 reads only `status`. The helper's `refusal_lines` keeps lines that start with `INDEX_PIN_`, so the cases see the new code.
- **What goes beyond the review's words stands.** The four honest cases bound the guard. Not stripping a byte-order mark leaves `--check`'s published reading as it is, and the commit fails closed. The rewrite of entry 21 was needed because the sentence it rests on was corrected, although S88R7-02 now changes it again.
- **The eleven ways and the reviewer's two cases** are red in both readers of my prototype, and the candidate passes them silently: 13 failed and 75 passed, exactly the 13 cases of S88-10 (`RR88-7_candidate_against_88-3.txt`). My prototype, built from the paragraphs as written, passed all 88 cases (`RR88-7_proto_88.txt`). So the paragraphs agree with the draft's cases, but they leave room that the cases do not close (S88R7-01, S88R7-02).
- **Honest indexes.** On my working copy, X1 (published) and X2 (my prototype) printed the same bytes: `drift=0 files=0 defects=1 indexes=2`, exit 1. My prototype's `--check --tree HEAD` printed `COMMIT PASS 0`. The shipped template with the kept edit applied, used as the index of a fixture, gives what decision 4 says: `--check` reports only the sample row (`SKIP_UNRESOLVED`), the commit check only `INDEX_PIN_NO_LEAF`, and the paragraph is no red. The reference `project-hooks.md` and the leaf, each used as an index file, give `COMMIT PASS 0` and nothing in `--check` or `--write`. A legend table whose rows give `revision` as `same-commit` and `digest` as a `sha256:` value, on separate rows, passes. The four honest cases pass. Entry 25 is acceptable to people who write indexes: the row is refused, never let through, and with S88R7-05 the `fix:` line says to put an example in a fenced code block.
- **S88-11 and S88-12 are closed by true cases.** Each case asserts what the reference states. `test_r88_2_a_merging_pull_is_refused_when_this_clones_side_changed_the_row_of_the_leaf_the_remote_changed` is red under M63 (CM-G) in the draft's runs, and red under my wrong script that keys a left-out row on its line number instead of its text: the pull was made. `test_r88_2_a_content_row_whose_leaf_is_a_symbolic_link_is_pinned_to_its_link_text` is red under my wrong script that follows a staged link to the blob of its target: the digest written is that of the target. It writes an index entry of mode `120000` and no link on disk, so it runs the same on Linux.
- **Old mutations.** M01 to M49 and their sentences are unchanged. I wrote M41, M42 and M49 as their sentences read into my prototype with the corrections and ran `test_a_separator_line_under_a_content_row_does_not_hide_the_rows`. Each turned it red: M41 and M49 at `refusal_lines(…) == hidden`, because the rows below are now refused as `INDEX_PIN_OUTSIDE_TABLE`, as the draft says; M42 at the `STALE` line. The sentences stay exact. I did not run M10, M34 and M43. Their code paths only moved, and their sentences do not name what the corrections changed.
- **Nothing of revision06 is lost.** All 55 old test functions, the 69 old cases, are unchanged by source text (`RR88-7_old_functions.txt`). So are the 69 sentences, M01 to M49, `owner_words` (7), `seat`, the cells apart from L1's path, the `not_built` entries apart from entry 21, the hook file and the seven data files, byte for byte (`RR88-7_manifest_compare.txt`). Every other changed sentence of the reference is a sentence of S88-10 or of a note.
- **The leaf.** Its fields follow the template. The rows of revision07, the Order bullet (the three files by `git restore --source=28b170ad… --worktree` after `check`, `install` and `red`; a new branch from the tip; D1; the Mode bullet) and the MH line are right. So is the bullet on pytest's temporary folder, which point 12 confirms. Decision 1 stands at line 173. Ticket 93 cites it as `88 leaf:150`, which was already stale before this revision (line 163 at `cd590f65`), as the draft's table says. My leaf edits add no line, so no decision moves. My reference edits change section 2 in place and add two bullets at the end of section 7, so the lines that tickets 89 and 93 cite in sections 3 to 5 do not move.
- **What other tickets rest on.** I checked the draft's table of section 9 against the leaf and the bundle: no cited line or text changes. My fixes do not change `install`, `status`, the hook file, the mark, the codes, the first line, the `why:` line or the exits.
- **A seat can do it as written.** `git restore --source=28b170ad83ca80433c0787fd2d9cdea50127c272 --worktree -- <path>` wrote the three files into my working copy. `RED VALID` holds at a base holding this leaf and the bundle. Every new case of the draft and of my fixes writes its index as bytes, reads no data file and holds no platform condition. The output lines they compare come in a fixed order. The byte-order mark and CR LF are written by the test, so a Linux checkout gives the same bytes. I found nothing that would stop a seat or make it return `CHANGE_DETECTED` once S88R7-02 is fixed.

### The runs

| run | printed | capture |
| --- | --- | --- |
| the candidate `28b170ad` against the three acceptance files of `88-3` | `13 failed, 75 passed`, exactly the 13 cases of S88-10 | `RR88-7_candidate_against_88-3.txt` |
| my prototype of revision07's words against `88-3` | `88 passed` | `RR88-7_proto_88.txt` |
| a wrong script: the same prototype, a fenced code block never closes | `88 passed` (S88R7-01) | `RR88-7_wrong_neverclose.txt` |
| the ways of point 2, against the candidate, the prototype of the words and the prototype with the fixes, each in a fixture with its own `git init` | the table below | `RR88-7_ways_candidate.txt`, `RR88-7_ways_prototype.txt`, `RR88-7_ways_fixed_prototype.txt`, `RR88-7_entry21_probe.txt`, `RR88-7_entry27_probe.txt` |
| X1 and X2 on the working copy at `3227a706`; the prototype's `--check --tree HEAD` there | equal bytes, `drift=0 files=0 defects=1 indexes=2`, exit 1; `COMMIT PASS 0` | `RR88-7_X1.txt`, `RR88-7_X2.txt`, `RR88-7_tree_HEAD.txt` |
| the template after the kept edit, the reference and the leaf, each as an index of a fixture | template: `SKIP_UNRESOLVED` and `INDEX_PIN_NO_LEAF` for the sample row only; the reference and the leaf: `COMMIT PASS 0`, nothing reported | `RR88-7_honest_files_cand.txt`, `RR88-7_honest_files_proto.txt` |
| T1 as the cell states it, on my prototype, the candidate's `project_hooks.py` and the four fixed test files | `Success: no issues found in 6 source files` | `RR88-7_T1.txt` |
| the new mutations M69 to M72, M41, M42, M49 as their sentences read, the draft's fence rule, and wrong scripts for S88-11 and S88-12, each on its named case | each red by an assertion; the draft's rule fails `after-an-unclosed-fence` | `RR88-7_mutations_and_wrong_scripts.txt` |
| the fixed bundle's three acceptance files against the prototype with the fixes, every installed data file in CR LF | `92 passed` (an earlier run before `under-a-row-of-neither-kind-and-a-separator` was added: `91 passed`) | `RR88-7_fixed_crlf_data_run_92.txt`, `RR88-7_fixed_crlf_data_run.txt` |
| the same with pytest's temporary folder inside a fixture repository of my own (`--basetemp` there, LF data) | `92 passed`; the fixture unchanged: status only `?? pt/` (pytest's folder), the same hooks folder, configuration, index file and refs | `RR88-7_tmp_in_fixture_run.txt`, `RR88-7_fixture_before.txt`, `RR88-7_fixture_after.txt` |
| the lint on a copy of the fixed bundle with `base` `3227a706…` and branch `cp/wave3-88-rr7-probe`, without and with `--ticket` a probe leaf (the leaf with my edits and a state row carrying the copy's digest); the delivered folder | `LINT PASS`, `LINT PASS`; `BAD_VALUE base`, `BAD_VALUE branch`, `LINT FAIL (2)` | `RR88-7_lint.txt` |
| the runner's `red` on that copy, `--scratch` its own folder, `--run-id RR88-7` | `LINT PASS`, `92 tests collected`, `92 failed`, `RED VALID`, each failure `the file does not exist`; the runner removed its clone | `RR88-7_RED.txt`, `RR88-7_RED_LINT.txt`, `RR88-7_RED_stdout.txt` |
| `ticket_ownership.py lookup` of the leaf and `map --check` | `CANDIDATE` for tickets 18, 65 and 66, `LOOKUP PASS 3`; `MAP OK 286` | `RR88-7_ownership.txt` |

### The ways of writing a row that were tried

Each way was written below the agreed table of a fixture (unless it says otherwise), with a stale content row (`same-commit`, 64 zeros) for ticket 13 whose leaf exists. "Prototype" is my prototype of the words of revision07. "Fixed" is the prototype with the fixes of this section. "Red" means `INDEX_PIN_OUTSIDE_TABLE` at a commit and `ORPHAN_PINNED_ROW` in `--check` and `--write`, exit 1, the file unchanged. "Silent" means the commit passes and `--check` and `--write` report nothing.

| the way | candidate | prototype at a commit | in `--check` | in `--write` | held by |
| --- | --- | --- | --- | --- | --- |
| a row after a fenced code block of backticks that is closed | silent | red | red | red | no case of the draft; `after-a-closed-fence` (M69) |
| the same with a fence of tildes | silent | red | red | red | `after-a-closed-fence` and M67's branch |
| a row after a fence that is never closed | silent | silent | silent | silent | fixed: red; `after-an-unclosed-fence` (M70) |
| a fence closed by the other character, or by fewer characters | silent | silent | silent | silent | fixed: red (the block has no closing line, so it opens none); `after-an-unclosed-fence` |
| a fence whose closing line ends in a space | silent | silent | silent | silent | fixed: closes, the row below is red; `fence-in-a-list-item` (M71) and `after-a-closed-fence` |
| a fence in a list item whose closing line is indented | silent | silent | silent | silent | fixed: as above; `fence-in-a-list-item` (M71) |
| a fence of a CR LF file | silent | red (my reader drops the line end; the words of revision07 do not say so, and a reader that keeps the CR never closes the fence) | red | red | fixed words: "the line end is part of neither line"; a block left open fails closed |
| a fence opened inside a quotation (a line of `>` and three backticks), closed or not | silent | red (a quoted line opens no block) | red | red | M55's branch; an example there is refused, named by entry 25 (fixed) |
| a backtick fence whose info string holds a backtick, a fence indented by four spaces, a fence line inside an HTML comment, a fence after U+0085 inside a line, none of them closed | silent | silent | silent | silent | fixed: red (unclosed); with a later closing line the lines between are hidden: entry 27 (new), reference section 7 |
| a row in an indented code block (four spaces) | silent | red | red | red | the guard (fail closed) |
| a row in an HTML block (`<div>`) or in an HTML comment of several lines | silent | red | red | red | the guard (fail closed, although Markdown hides the comment) |
| a whole table inside `<details>` | judged (`INDEX_PIN_MISMATCH`, `STALE`, `--write` repairs) | judged | judged | judged | revision06 |
| a row after a horizontal rule, a row under a setext heading | silent | red | red | red | the guard |
| a row written with full-width bars `｜` | silent | silent | silent | silent | not a row in Markdown or in the readers (no `\|`); nothing to hold |
| a row preceded by a no-break space, inside the table | judged | judged (the readers strip any white space) | judged | judged | the words said "spaces and tabs": S88R7-06 |
| an agreeing row preceded by U+3000 inside the table | passes | passes | passes | passes | a reader of the words "spaces and tabs" refuses it: S88R7-06 |
| a row preceded by a no-break space, after a blank line | silent | red | red | red | the guard |
| a row with only a trailing bar | silent | red | red | red | `no-leading-bar` (M53) |
| `Same-Commit`, or `` ` same-commit ` `` (spaces inside the backticks), outside a table | silent | silent | silent | silent | entry 28 (new) |
| `SHA256:` in upper case, an empty digest cell, or `sha\|256:` outside a table | silent | silent | silent | silent | entry 28 (new); in a table the same row is `INDEX_PIN_MISMATCH` |
| a row with a commit pin and a content cell at once, outside a table | `--check` one `ORPHAN_PINNED_ROW`, the commit passes | red | one `ORPHAN_PINNED_ROW` line | the same | the guard; the reference does not say whether `--check` prints one line or two for it, and no count depends on it |
| two tables with different column orders | judged | judged | judged | judged | revision06 |
| a table whose separator line is malformed (`\| - \|`) | silent | red | red | red | the guard |
| mixed line ends, no final line break, a line of 200 000 characters | silent | red | red | red | the guard |
| a file whose only table is quoted, or has no table, or has no `revision`/`digest` header | silent | red | silent without an index argument (not found), red when named | silent (not found) | entry 26 named only the byte-order mark: S88R7-04 |
| a row of neither kind and a separator line, then a content row (stale or agreeing); fewer cells and a separator line, then an agreeing row | silent | red, whatever the digest | red | red | the reference and entry 21 said such rows are not read: S88R7-02; `under-a-row-of-neither-kind-and-a-separator` (M72) |
| a row of neither kind with a malformed pin and a separator line, then an agreeing row | `--check`: `ROW_SHAPE_MISMATCH`; the commit passes | red | `ROW_SHAPE_MISMATCH`, the row judged | the same | S88R7-02 (entry 21 rewritten) |
| honest: an example in a fence in a list item, a closing line with a trailing space, a legend table | passes | passes | passes | passes | `fence-in-a-list-item` (M71) |
| honest: an example row in inline code | passes | red | red | red | entry 25 |
| honest: an example row in a fenced code block inside a quotation | passes | red | red | red | not named: S88R7-05 (entry 25) |

With the fixes applied, I found no way through that is neither refused nor named. Without them there are two: a row below a fence that closes with an indented or space-ended line or does not close (S88R7-01), and a row outside a table without a lower-case `sha256:` cell (S88R7-03). A third, a row below a hidden header, is refused by the prototype but contradicted by the contract (S88R7-02).

### Findings

| id | severity | location | finding |
| --- | --- | --- | --- |
| S88R7-01 | medium | reference section 2, the paragraph on fenced code blocks; the bundle's honest and outside cases; leaf S88-10 bullet | **A fence that does not close hides every line below it, and no case puts a line below a fence.** The words "a line of at least as many of the same character and nothing else closes it; one left open runs to the end of the file" mean that a closing line that is indented (a code block in a list item) or ends in a space, both of which Markdown accepts, closes nothing. They do not say whether the line end is part of the line, which matters in a CR LF file. A content row below such a block passed the commit, the CI line and `--check` in silence in my prototype of the words. That is the hole of S88-10 again, for any index that shows an example. All of the draft's fences end the file, so a script whose fence never closes passed all 88 cases (`RR88-7_wrong_neverclose.txt`). Fix: a closing line may have spaces and tabs before and after its characters; the line end is part of neither line; a line that opens a block that no later line closes opens none, so a block left open fails closed. Cases `after-a-closed-fence` (M69), `after-an-unclosed-fence` (M70) and the honest `fence-in-a-list-item` (M71), with sentences. Entry 24 is made exact. Entry 27 names what remains: a line that the readers take for an opening although Markdown does not, with a later closing line. Each new mutation and the draft's own fence rule turn their case red. |
| S88R7-02 | medium | reference section 2 "The rows judged", section 7's separator bullet, `not_built` entry 21; the draft's account (its section 4: "unchanged") | **The guard refuses the rows below a hidden header, and the contract says they are not read.** A separator line under a row of neither kind makes that row a header. Its cells name no `revision`, `digest` and `leaf`, so by "What a table is" the table is not valid, and by "A content row outside a table" every content row below it is red, whatever its digest. My prototype refused stale and agreeing rows there at a commit and in `--check`, also below a row of fewer cells and below a row with a malformed pin (`RR88-7_entry21_probe.txt`). Section 2 still says the rows below such a row "are not read". Section 7 says the separator "hides the rows below it". Entry 21 says they "不會被檢查". A seat that follows those sentences keeps the old hole open with no case to stop it, and one that follows the guard contradicts them: either way the contract gives a `CHANGE_DETECTED` or a silent pass. Fix: the three sentences say what the guard does; case `under-a-row-of-neither-kind-and-a-separator` (M72) with its sentence. |
| S88R7-03 | low | reference section 7; `not_built` | **A content row outside a table without a lower-case `sha256:` cell passes in silence and is not named.** A row with an empty digest cell or with `SHA256:` passes everywhere, and so does one whose revision cell is `Same-Commit` or holds spaces inside its backticks. In a table the first two are `INDEX_PIN_MISMATCH`. The guard follows the reviewer's fix (a `same-commit` cell and a `sha256:` cell), and a legend table makes a wider guard a question for the reopening. Fix: name it in section 7 and as entry 28. |
| S88R7-04 | low | reference section 2, the paragraph on the search for index files; section 7; `not_built` entry 26 | **Not only a byte-order mark hides a file from `--check`.** The existing search finds a file only by a row that starts with `\|` and has `revision` and `digest` cells with a separator line below it. A file whose only table is quoted, has no such header or is no table at all is not found either: `--check` and `--write` without an argument say nothing, and the commit refuses its rows (`only-quoted-table`, `no-table-rows-without-bars`, `header-without-pin-columns-only`). Fix: the paragraph, the bullet and entry 26 say so. |
| S88R7-05 | low | reference section 2, the fourth `fix:` line; the helper's `FIX_OUTSIDE`; `not_built` entry 25; the reference's sentence on examples | **The fourth `fix:` line is not true in every case it is printed for.** "Into its table" names no table when the file has none, or only a quoted one, or only one whose header lacks the pin cells. For an example row in running text (entry 25) it gives a step that is wrong. An example row in a code block inside a quotation is refused, because a quoted line opens no block, and nothing names that. Fix: the line names the ticket table and what to do when there is none, and says that an example goes in a fenced code block; entry 25 and the reference name the quoted block. The line changes in the reference and in `FIX_OUTSIDE`, which every case of `test_a_content_row_outside_a_table_is_a_red_in_both_readers` compares. |
| S88R7-06 | low | reference section 2 "What a table is" | **"With spaces and tabs removed at its start" is not what the readers do.** Both readers strip any white space that Python's `str.isspace` names (a no-break space, U+3000) before they look for `\|`, as the published `--check` does. A seat that follows the words would change the published reading and refuse an agreeing row behind U+3000. Fix: the sentence names that white space. |
| S88R7-07 | low | leaf, bullet S88-13 | **"Wherever git's output enters" is wider than the list after it.** The commit kind's reading in `--check` and `--write` takes the commit id of `git log -1 --format=%H` (`Repo.current_commit_for`) as a bare string, and `--write` writes it into a row. `Repo.is_commit`, `Repo.tree_lists` and `Repo.blob_sha256_at` read git's words the same way. The bullet names four places and says "wherever", so the code review of revision07 could find P0 applied by half a third time. Fix: the bullet says which reading the parse function covers and that the commit kind's reading is the published code, copied unchanged. Whether that code must take typed ids in this ticket is a question for the owner (below). |
| S88R7-08 | low | leaf, the S88-10 bullet's account of choice B | **Under B the honest cases cannot keep all their mutations.** M65 to M67 (and M71) change a guard that B does not build, so under B they cannot be written as patches; only M68 stays. The bullet says "the four honest cases stay". Fix: the bullet says which mutations leave, and names M69, M70, M72, entries 27 and 28 and the two new bullets of section 7 among what leaves. |

### Exact fixes

Leaf `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, edit s88-10-fence, old:

```text
A line inside a fenced code block is not looked at, and the readers read tables exactly as before
```

new:

```text
A line inside a fenced code block that a later line closes is not looked at (a block left open fails closed: its lines are looked at), and the readers read tables exactly as before
```

Leaf `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, edit s88-10-cases, old:

```text
eleven ways a content row stands outside a table, each asserting the check of a commit, `--check` and `--write` (M50 to M60); and `test_an_index_that_mentions_or_shows_a_content_row_outside_a_table_passes`, a sentence that mentions such a row, an example row in a fenced code block of backticks and of tildes, and a table in a list item (M65 to M68).
```

new:

```text
fourteen ways a content row stands outside a table, each asserting the check of a commit, `--check` and `--write` (M50 to M60, and M69, M70 and M72 for a row below a fenced code block that is closed, below one left open and below a row of neither kind that a separator line makes a header, by the rule-only review RR88-7); and `test_an_index_that_mentions_or_shows_a_content_row_outside_a_table_passes`, a sentence that mentions such a row, an example row in a fenced code block of backticks, of tildes, and indented under a list item with a closing line indented and ending in a space, and a table in a list item (M65 to M68 and M71).
```

Leaf `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, edit s88-10-choice-b, old:

```text
M50 to M62 and `not_built` entries 23, 25 and 26 leave the bundle; a bullet of reference section 7 and one entry of `not_built` say that a row written outside its table is not checked; and the four honest cases stay, because the candidate passes them too.
```

new:

```text
M50 to M62, M69, M70 and M72, the two bullets of reference section 7 on a line taken for the opening of a fenced code block and on a row without a lower-case `sha256:` cell, and `not_built` entries 23, 25, 26, 27 and 28 leave the bundle; a bullet of reference section 7 and one entry of `not_built` say that a row written outside its table is not checked; and the five honest cases stay, because the candidate passes them too, with M68, while M65 to M67 and M71, which change a guard that B does not build, leave the bundle.
```

Leaf `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, edit decision-11-count, old:

```text
Revision07 adds nineteen cases and the mutations M50 to M68 (decision 19).
```

new:

```text
Revision07 adds twenty-three cases and the mutations M50 to M72 (decision 19; four of the cases and M69 to M72 by the rule-only review RR88-7).
```

Leaf `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, edit s88-13-scope, old:

```text
and it is used wherever git's output enters: `git rev-parse` of REV and OLD
```

new:

```text
and it is used wherever an object id that git prints enters the check of a commit or the reading of a staged leaf (the reading of a row of the commit kind by `--check` and `--write`, `Repo.current_commit_for` with `git log -1 --format=%H`, `Repo.is_commit`, `Repo.tree_lists` and `Repo.blob_sha256_at`, is the published script's code, which this ticket copies and does not change): `git rev-parse` of REV and OLD
```

Leaf `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, edit decision-12-count, old:

```text
revision07 adds nineteen sentences, eighty-eight in all, makes entry 21 exact and adds four entries, twenty-six in all (decision 19).
```

new:

```text
revision07 adds twenty-three sentences, ninety-two in all, makes entry 21 exact and adds six entries, twenty-eight in all (decision 19; four of the sentences, entries 27 and 28, and the present words of entries 21, 24, 25 and 26 by the rule-only review RR88-7).
```

Leaf `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, edit decision-19-review, old:

```text
`--check` and `--write` report such a row as `ORPHAN_PINNED_ROW`. Tickets 89, 92 and 93 rest on none of the changed ones.
```

new:

```text
`--check` and `--write` report such a row as `ORPHAN_PINNED_ROW`. Tickets 89, 92 and 93 rest on none of the changed ones. **The rule-only review RR88-7** (statements as well) found that no case put a line below a fenced code block, so a script whose fenced code block never closes passed all eighty-eight cases, and that a closing line indented or ending in a space, as Markdown allows, closed no block under the words of revision07's draft, so every line below it went unlooked at. It also found that the guard refuses a content row below a row of neither kind that a separator line makes a header, whatever its digest, because that header begins a table that is not valid, while reference section 2, section 7 and entry 21 said that such rows are not read; it made those sentences say what the guard does and added the case `under-a-row-of-neither-kind-and-a-separator` (M72). It made the fence exact in reference section 2 (a closing line may have spaces and tabs before and after its characters, the line end is part of no line, and a line that opens a block that no later line closes opens none, so a block left open fails closed); added the cases `after-a-closed-fence` and `after-an-unclosed-fence` of `test_a_content_row_outside_a_table_is_a_red_in_both_readers` (M69, M70) and `fence-in-a-list-item` of `test_an_index_that_mentions_or_shows_a_content_row_outside_a_table_passes` (M71); named in `not_built` a line that the readers take for the opening of a block while Markdown does not (entry 27) and a row outside a table that has no lower-case `sha256:` cell or whose revision cell is not exactly `same-commit` (entry 28); made exact what the search for index files does not find (entry 26, reference sections 2 and 7), that an example in a code block inside a quotation is refused (entry 25), that a row is found after any white space (reference section 2), and the fourth `fix:` line (which table, and an example row). Its own prototype, the candidate's index_pins.py with reference section 2 as corrected built in, gave `92 passed` against the three acceptance files with every installed data file in CR LF.
```

Leaf `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, edit tdd-normal-ways, old:

```text
`test_an_index_that_mentions_or_shows_a_content_row_outside_a_table_passes` (four ways)
```

new:

```text
`test_an_index_that_mentions_or_shows_a_content_row_outside_a_table_passes` (five ways)
```

Leaf `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, edit tdd-refusal-ways, old:

```text
`test_a_content_row_outside_a_table_is_a_red_in_both_readers` (eleven ways), `test_r88_2
```

new:

```text
`test_a_content_row_outside_a_table_is_a_red_in_both_readers` (fourteen ways), `test_r88_2
```

Leaf `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, edit category-3, old:

```text
and under a header line that starts with a byte-order mark;
```

new:

```text
under a header line that starts with a byte-order mark, below a fenced code block that is closed and below one left open, and below a row of neither kind that a separator line makes a header;
```

Leaf `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, edit category-4, old:

```text
a fence of backticks with an info string and one of tildes;
```

new:

```text
a fence of backticks with an info string, one of tildes and one whose closing line is indented and ends in a space;
```

Leaf `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, edit red-count, old:

```text
**RED**: `RED VALID`, 88 cases, every one failed.
```

new:

```text
**RED**: `RED VALID`, 92 cases, every one failed.
```

Leaf `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, edit mutation-range, old:

```text
the manifest's `mutations` M01 to M68,
```

new:

```text
the manifest's `mutations` M01 to M72,
```

The other files are delivered whole under `.worktrees/88-rr7-out/RR88-7_new/`:

- `doc/handoffs/2026/workflow-governance/bundle/88-3/data/project-hooks.md`, the reference, changes in section 2:
  - the row sentence of "What a table is" names white space as `str.isspace` takes it (S88R7-06);
  - "The rows judged" says what becomes of the rows below a hidden header (S88R7-02);
  - the paragraph on fenced code blocks is exact, and a block left open fails closed (S88R7-01);
  - an example in a quoted code block is a red (S88R7-05);
  - the paragraph on the search for index files names what that search does not find (S88R7-04);
  - the fourth `fix:` line (S88R7-05).
  In section 7 it changes the separator bullet (S88R7-02) and the byte-order-mark bullet (S88R7-04), and adds two bullets: a line taken for the opening of a fence (S88R7-01) and a row without a lower-case `sha256:` cell (S88R7-03). Nothing else changes; sections 3 to 6 keep their lines.
- `doc/handoffs/2026/workflow-governance/bundle/88-3/tests/project_hooks_support.py`: `FIX_OUTSIDE` is the new fourth `fix:` line; nothing else changes.
- `doc/handoffs/2026/workflow-governance/bundle/88-3/tests/test_index_pins_content_kind.py`: `OUTSIDE` gains `after-a-closed-fence` (row `ROW_LINE + 6`), `after-an-unclosed-fence` (`ROW_LINE + 5`) and `under-a-row-of-neither-kind-and-a-separator` (`ROW_LINE + 3`), and `HONEST` gains `fence-in-a-list-item` (judged 1). These are four new cases; no case, sentence or mutation of the draft changes.
- `doc/handoffs/2026/workflow-governance/bundle/88-3/manifest.json`:
  - the digests of the three files above;
  - four sentences: `[after-a-closed-fence]` 表格下面先有一段收尾完整的程式碼區塊，再寫的新種釘值列，提交檢查會拒絕並指出它寫在表格外，檢查程式和重寫也都指出它，索引檔一個字都不改。 `[after-an-unclosed-fence]` 表格下面有一行開了程式碼區塊卻沒有收尾，之後再寫的新種釘值列，提交檢查會拒絕並指出它寫在表格外，檢查程式和重寫也都指出它，索引檔一個字都不改。 `[under-a-row-of-neither-kind-and-a-separator]` 表格裡一列的版本格既不是舊的也不是新的一種釘值、下面又緊接一行分隔線時，再下面的新種釘值列，提交檢查會拒絕並指出它寫在表格外，檢查程式和重寫也都指出它，索引檔一個字都不改。 `[fence-in-a-list-item]` 清單項目底下縮排的程式碼區塊，收尾那一行也縮排、後面還多了空格時，裡面舉的例子列不算寫在表格外的列，檢查、重寫和提交檢查都照常通過。
  - four mutations:
    - M69: "The check of a commit does not look at the lines below the closing line of a fenced code block for a content row outside a table."
    - M70: "--check takes a line that opens a fenced code block and that no later line closes as the start of a block that runs to the end of the file."
    - M71: "The check of a commit closes a fenced code block only at a line that holds nothing but the fence's characters, so a closing line with spaces before or after them closes nothing."
    - M72: "The check of a commit does not look for a content row outside a table below a separator line that makes a row of neither kind a header."
  - `not_built` entries 21 (S88R7-02), 24 (S88R7-01), 25 (S88R7-05) and 26 (S88R7-04) rewritten, and entries 27 (S88R7-01) and 28 (S88R7-03) added, word for word as in the file. `ticket.revision`, `base`, `branch`, `seat`, the cells, `owner_words` and every other entry are unchanged.

### The state with all fixes applied

- Counts: 9 cells, 92 cases with sentences (69 of `88-2`, 19 of the draft, 4 of this review), 72 mutations (M01 to M72), 28 `not_built` entries, 7 `owner_words`.
- The lint on a copy with `base` and `branch` filled printed `LINT PASS`, and with `--ticket` a probe leaf carrying the thirteen leaf edits and the copy's digest, `LINT PASS`.
- The runner's `red` on that copy collected 92 cases and printed `92 failed` and `RED VALID`.
- My prototype with the fixes passed all 92 cases with every installed data file in CR LF, and again with LF data and pytest's temporary folder inside a fixture repository, which it left unchanged.
- T1: `Success: no issues found in 6 source files`.
- M69 to M72, each written as its sentence reads, turned its named case red by an assertion. So did the draft's own fence rule (an open block runs to the end of the file, a closing line holds nothing else) on `after-an-unclosed-fence`.
- The ways with the fixes: every way of the table is red, judged or named.

### If the owner chooses B

The readers keep revision06's reading, so the guard and everything that exists only for it leave. That is:

- of the reference, the paragraph "A content row outside a table", the guard's sentences of the fence paragraph (with the closing rule of S88R7-01), the paragraph on the search for index files, the row of `INDEX_PIN_OUTSIDE_TABLE` and its `fix:` line, and the bullets of section 7 on the byte-order mark, the fence opening and a row without a lower-case `sha256:` cell;
- of the bundle, `FIX_OUTSIDE`, the reviewer's two cases of S88-10, `test_a_content_row_outside_a_table_is_a_red_in_both_readers` with M50 to M62, M69, M70 and M72, M65 to M67 and M71, and entries 23 and 25 to 28.

The S88R7-02 sentences go back to "the rows below it are not read". The honest cases stay with M68 only. One bullet and one entry say that a row written outside its table is not checked.

### Questions only the owner can answer

1. **S88-13's reach (S88R7-07).** Should the published commit kind's reading in `--check` and `--write` (`Repo.current_commit_for` with `git log -1 --format=%H`, `Repo.is_commit`, `Repo.tree_lists`, `Repo.blob_sha256_at`), which this ticket copies unchanged, also take its object ids through the parse function in this ticket? My recommendation: no, as the fix scopes it. That code is the published script's. Typing it changes no line here, and it would change what `--check` does in a repository with object ids of 64 digits. The ticket that next changes that code applies the rule there.
2. **The wider guard (S88R7-03).** Should a row outside a table that has a `same-commit` cell but no lower-case `sha256:` cell also be refused? My recommendation: name it now, as the fix does, and decide at the reopening for items F and G. A wider guard would also have to tell a legend table from a row.

The choice between A and B stays with the owner, as the request says.

### Residue

- **Working copy** `.worktrees/slot-02`: I removed, each by its full path, the three files placed with `git restore --source=28b170ad… --worktree` (and my prototype written over `index_pins.py`), the eight data files placed there (in LF and in CR LF), the folders `release-edits/88/` and `release-edits/`, the four test files copied into `tests/`, and `skills/johnny-project-takeover/scripts/__pycache__/`, which a run of the repository's scripts wrote. `git status --porcelain --ignored` prints nothing, and `HEAD` is `3227a706`.
- **Scratch** `.worktrees/88-rr7-scratch/`: I removed the fixture repositories `RR88-7-fx-*`, including the one of the temporary-folder run with pytest's folder in it, the candidate's three files, my prototype, the builder and harness scripts (copies kept as captures), the mypy cache, the empty git configuration and the home folder, the filled copy and probe leaf, the runner's scratch and out folders (the runner removed its own clone), the template fixture text and my leaf-edit and manifest scripts. The folder is empty.
- **Processes**: none of mine is running.
- **Files elsewhere**: none outside my two folders and the working copy, apart from pytest's own temporary folders under the host's default temporary folder, which carry no run id and which I left there, as the request says.
- **The control plane's checkout and the other working copies**: not touched. Every git command that wrote ran in my working copy or in a fixture with its own `git init`, checked with `git rev-parse --show-toplevel`. The scripts ran by hand only in fixtures, apart from the read-only `--check` and `--check --tree HEAD` on my working copy that point 3 asks for. Afterwards the control plane's `.githooks` held only `pre-push`, and its `core.hooksPath` was `.githooks`.

### Files of the fixes

| file (under `.worktrees/88-rr7-out/RR88-7_new/`) | sha256 |
| --- | --- |
| `doc/handoffs/2026/workflow-governance/bundle/88-3/data/project-hooks.md` | `64665820247340dc9bc392eee601b24f8ca039185e9e482d1c80cf71796a26d9` |
| `doc/handoffs/2026/workflow-governance/bundle/88-3/manifest.json` | `69032297d7118f4367d79ba0094fca417cd4e7106e54d295db9d4f1d3ab941f8` |
| `doc/handoffs/2026/workflow-governance/bundle/88-3/tests/project_hooks_support.py` | `83154b935ccf9f4c8a32163fa8c92ae17f7efaba332a785abe15967d640b1a15` |
| `doc/handoffs/2026/workflow-governance/bundle/88-3/tests/test_index_pins_content_kind.py` | `332add68a90b6d9b449c61286d99449448bd06e351267cc368d2619efaaa9105` |

Each is UTF-8 and LF, holds no CR byte and ends in a line break. The manifest's `tests` and `data` digests are those of these files and of the unchanged files of `88-3`.

## Revision08: the exact fixes of the review of the change applied (control plane, 2026-12-31)

Under the strict tier the control plane applied the eight fixes of `RR88-7` word for word, and there is no further review round before the dispatch (L-19).

- The four files the reviewer left whole under its output folder (the reference `data/project-hooks.md`, the manifest, the helper and `tests/test_index_pins_content_kind.py`) were hashed against the digests the section gives and copied in unchanged.
- The section's thirteen leaf edits were applied by a script that takes each old and new text from the section and requires the old text to occur exactly once.
- Then, as the control plane's own part of a new revision: the leaf's rows "Agent Context binding" and "Closure revision" say revision08, the manifest's `ticket.revision` is 8, and the index row says revision08. The manifest's sha256 is now `5fef97f77ed8481218afc8aa8567a2e4f8ed52721e980ba19ec23f5fce24dedf`, with `base` and `branch` `<AT_DISPATCH>`: 9 cells, 92 cases with 92 sentences, 72 mutations, 28 `not_built` entries, 7 `owner_words`.
- Checked after the change: the digest of every `tests` and `data` entry is that of its file; each `owner_words` row occurs once as a first cell in the requirement file and holds its quotation; `lookup` on the leaf and `map --check`. The lint, the red rule, the prototype runs, the mutations, the strict checker, the CR LF run and the run with pytest's temporary folder inside a fixture repository on the fixed state are the reviewer's statements; the control plane did not repeat them.
- What the fixes change for a reader. The draft's rule for a fenced code block let every line below a block go unchecked whenever the block did not close in the reader's eyes (S88R7-01, a way through that the draft itself opened): the closing rule is now exact and a block left open fails closed, with a case below a closed block and one below an open one. Below a row of neither kind followed by a separator line every content row is now refused, and the three sentences that said those rows are not read are rewritten, with a case (S88R7-02). The fourth `fix:` line is true for a file without a ticket table and for an example row (S88R7-05). What stays unchecked is named: a row outside a table without a lower-case `sha256:` cell (S88R7-03), and index files that the search for index files does not find (S88R7-04).
- Looked at when the seat returned: its working copy printed nothing for `git status --porcelain --ignored` and stood at `3227a706`; its scratch folder was empty; this checkout was clean, its hooks folder holds only `pre-push` and its hooks setting is unchanged.
- The owner's read-back carries the choice of S88-10 (A, drafted: a content row outside its table is refused; B: it stays unchecked and is named) and the reviewer's two questions: whether the published commit kind's reading also takes typed object ids in this ticket (the reviewer: no), and whether a row outside a table without a lower-case `sha256:` cell is also refused (the reviewer: name it now, decide at the reopening for items F and G).

### Token use of the review of the change

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Review limited to the change (`RR88-7`) | 123 | 34122912 | 168948 | over both (110000 output, 23000000 processed): a prototype built from the reference's paragraphs alone, a table of the ways of writing a row tried in both readers, eight fixes with four new cases and the fixed state run again |
