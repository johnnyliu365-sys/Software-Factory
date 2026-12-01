# Ticket 78b: initial review of closure revision02

The section below is the independent review seat's `SECTION.md`, copied unchanged except for one added row in its token table (the review seat's own usage, which the seat could not know). Its captures stay in `.worktrees/78b-installer-review-out/` and are not tracked.

## Initial review of closure revision02 (code review round 1), independent `ticket-review` seat R78b-1

- **Ticket:** `modules/tickets/workflow-governance/78b-retire-older-installer-line.md`, revision02 (as at `665679b3`). On `origin/cp/wave3` (`6089c3ab`) only the state row differs, and it carries the dispatch digest (`git diff 665679b3 origin/cp/wave3 -- <leaf>`). Process tier: strict.
- **Dispatch:** `doc/handoffs/2026/workflow-governance/dispatch/JAS-78b-1.yaml`, sha256 `0541f2d1becfa695c2854373ac5225b204565950a7978fb23d80d9668af9a87e` (re-hashed by me).
- **Candidate:** `c950f4a49c4d08514bb1c26747fa24c2371df9b5` on `origin/cp/wave3-78b-installer` (`git ls-remote` agrees). It is one commit on base `665679b3`.
- **Label:** initial review of closure revision02. This is CodeReview §5 round 1.
- **Reviewer:** `ticket-review` seat, run id `R78b-1`, model `claude-opus-5-5`. My worktree is `.worktrees/78b-installer-review`, detached at the candidate. `git status --porcelain` was empty before and after.
- **Receipt reviewed:** `.worktrees/78b-installer-out/RETURN.md` and `RETURN.as-returned.md`. `diff` shows they differ only by the appended `USAGE` cell.
- **Rules read:** `CodeReview.md`, `references/review-checks.md`, the ticket leaf, `78b-retire-older-installer-line-ticket-review.md`, the dispatch, and the form of `78-retire-level2-live-install-code-review.md`.
- **Captures** are in `.worktrees/78b-installer-review-out/`. Each file is named `R78b-1_*`, and the script that produced each one sits beside it:

  | capture | script / command | what |
  | --- | --- | --- |
  | `R78b-1_D1TEXTS.txt` | `R78b-1_d1texts.py` | D1 against the boundary block, the forbid lines, commit identity, the exact texts of items 2 to 8 and the whole-file reconstructions, read from git objects only |
  | `R78b-1_IMPORTS.txt` | `R78b-1_imports.py` | AST import graph over every tracked `.py` at the candidate, the exported-name check, and the string and dynamic-load sweep |
  | `R78b-1_R1.txt` | `git grep` | the ticket's R1, plus the four generic stems without `\b` and with `-P` |
  | `R78b-1_CM.txt` | `R78b-1_cm.sh` | counter-mutations CM01 to CM09 (unfiltered), and the collect-only runs |
  | `R78b-1_COLLECT.txt`, `R78b-1-collect-{base,cand,deleted}.txt` | `R78b-1_collect.py` (collect output from `R78b-1_cm.sh`) | collected test ids at the base, at the candidate, and of the 32 deleted files |
  | `R78b-1_P1.txt`, `R78b-1_T1.txt`, `R78b-1_LOCK.txt` | `R78b-1_p1t1.sh` | dispatch P1 and T1 under the host lock |
  | `R78b-1_V1.txt` | dispatch V1 and the two TDD 1 probes | `--verify-only` at the candidate |
  | `R78b-1_C1.json`, `R78b-1_ci_*.log` | `gh run view` | CI read-back and both job logs |
  | `R78b-1_E1.txt` | dispatch E1 | on both receipt copies |
  | `R78b-1_RAWBLOCKS.txt` | `R78b-1_rawblocks.py` | each receipt raw block against its capture, byte for byte, and a CR census |
  | `R78b-1_USAGE.txt` | `usage_report.py` | the seat's USAGE cell |
  | `R78b-1_MERGE.txt` | `git merge-tree --write-tree` | mergeability into `origin/cp/wave3` |

### Findings

No finding blocks approval. Both rows are `OUT_OF_SCOPE_HARDENING`. Both come from counter-mutations that stayed green (counter-mutation rule 2), and each names its smallest fix, as §4 asks.

| id | §4 class | severity | location | finding | evidence | smallest fix |
| --- | --- | --- | --- | --- | --- | --- |
| S78b-01 | OUT_OF_SCOPE_HARDENING | Low | `tests/test_wayfinder_gap.py::RemovedRouterLibraryTests`; ticket TDD 1 first bullet and TDD 2 first two cases | **No test that runs in the suite or in CI pins the property item 2 states: the package exports nothing and loads nothing.**<br>`test_no_removed_name_is_in_either_all` checks two things: that `__all__` exists and that every exported name is an attribute of the package. It does not check that `__all__` is empty. `_REMOVED_MODULES` does not name the 24 modules this ticket deleted, and the ticket deliberately does not extend that list.<br>Three counter-mutations stayed green:<br>- CM01: `ports.py` was put back and `__init__.py` imported `LedgerAbsent` from it. The four test files passed with 226 tests green. The TDD 1 probe also passed, because `__all__` stayed empty.<br>- CM02: `__all__ = ["InstallRoot"]`, with the name imported from the kept `contracts.py`. The test was green.<br>- CM03: `__all__ = ["contracts"]` with no import. The test was red when run alone, but green when any kept module that imports `contracts` was collected first. In a full suite run (CI) that is always the case, because collection imports every test module before any test runs. This is the *environment-scoped* door: the guard fires only where nobody runs it.<br>Only the TDD 1 probe `assert p.__all__ == []` catches CM02 and CM03. That probe is a command run by hand. It is neither a test nor a receipt cell.<br>For this candidate the property holds: item 2's text is in place byte for byte, and my own run of the probe exits 0. At the integration gate, putting a module back is a creation, and changing `__init__.py` needs a `modify` line, so neither can pass the gate unnoticed. | `R78b-1_CM.txt` CM01 (exit 0; probe exit 0), CM02 (exit 0; probe exit 1), CM03a (exit 1, `SUBFAILED(... exported='contracts')`), CM03b (exit 0). `R78b-1_V1.txt` probe1 exit 0. `R78b-1_D1TEXTS.txt` "item2 `__init__.py` == block + newline". | Carry it to the next ticket that edits `tests/test_wayfinder_gap.py` or the package. That ticket adds one ordinary test, with no new mechanism. The test asserts `local_orchestration.__all__ == []`, and it checks in a fresh `-I` subprocess that `import library.local_orchestration` adds no `library.local_orchestration.*` entry to `sys.modules`. Adding the 24 deleted module names to `_REMOVED_MODULES` would also work. |
| S78b-02 | OUT_OF_SCOPE_HARDENING | Low | `tests/test_governance_consistency.py` (retired-surface sweep); `library/local_orchestration/README.md` | **The retired-surface sweep does not know the older line's names.**<br>In CM07 I added a README bullet that presents `codex_cli_adapter.py` as a current module. It stayed green (78 passed).<br>The sweep does catch the surfaces it already lists:<br>- CM06 (`telemetry_cli` called current) is red with 24 failed, as the seat's M1-d was.<br>- CM05 (`telemetry_cli` in a completed-retirement sentence) is green, as `test_the_kept_words_and_a_completed_retirement_stay_green` intends. That green is correct.<br>The ticket does not ask for the sweep to learn the new names. The README at the candidate is exactly item 3's text and names no deleted module as current. | `R78b-1_CM.txt` CM05 (exit 0), CM06 (exit 1, 24 failed), CM07 (exit 0). | Carry it to the documents-only ticket that archives the older line's specs, contexts and records (owner decision 2026-12-01, question 3). That ticket adds the line's module and staging-package names to the sweep's retired surfaces, together with the archive. |

### Notes that are not findings

- **Disclosure (a): CR bytes converted to LF in the pytest and mypy captures.**
  - **The raw blocks still equal the files.** Each of the twelve raw blocks equals its capture file byte for byte, in both receipt copies. No capture and no receipt holds a CR byte (`R78b-1_RAWBLOCKS.txt`). The rule "raw block equal to the file" is met for the files as they stand.
  - **What the conversion could hide.** The seat's regular expression replaced only runs of CR directly before an LF. A lone CR, such as a progress line overwritten in place, would have survived it. None is left, so every CR the seat removed was part of a line terminator, and no text was removed or revealed.
  - **The same thing happens on my runs.** My own unconverted P1 capture holds 9 CR bytes and T1 holds 1, and each one sits directly before an LF.
  - The conversion hides nothing, and this is not a finding. The receipt rule could say in future whether line-ending normalisation is allowed.
- **Disclosure (b): another project's tests were running on the host during F1.**
  - **Nothing is shared.** That process uses no checkout, venv or runtime root of this repository. At my own lock acquisition, 13 other `pytest` command lines were on the host. None named this repository or `jas-venv`. The one match was my own process query, which matched its own command line (`R78b-1_LOCK.txt`).
  - **The effect could only be extra failures.** The only possible effect is CPU load on timing-sensitive tests, and that can only add failures. F1's failure set equals F0's, and CI is green on both operating systems.
  - It could not have affected this repository's result.
- **Disclosure (c): the seat discarded its first M1 run.** That run reported `porcelain lines: 1` because the seat's own untracked scratch file was in the clone. The capture in the receipt is the second run.
  - Every mutation in it shows its diff, unfiltered output and `porcelain lines: 0` after restore.
  - I read all of it and checked each red reason (see check 3a).
  - Discarding a run whose only defect was the restore count hides no red-or-green result.
- **Disclosure (d): a local `publication-0.5.0` branch in the seat's disposable clone.**
  - It was used for the base half of V1.
  - The seat's scratch directory `.worktrees/78b-installer-scratch` no longer exists.
  - In the repository, `refs/heads/publication-0.5.0` and `origin/publication-0.5.0` are still `e08e82d3`.
  - No publication ref was touched. This is not a finding.
- **The seat's fourth disclosure (autocrlf in its F0 clone)** does not affect anything. Both full runs have the same failure set, and my collect-only comparison ran in a clone with `core.autocrlf=false`.
- **Counter-mutations that stayed green, and why each is acceptable.**
  - **CM04 (a kept Linux row removed from `registered-failures.json`).** `tests/test_ci_registered_failures.py` stays green (39 passed), because it checks the schema, not the content. On the path that actually decides, the CI checker, the same mutation is red. `ci/check_registered_failures.py --os linux` on a junit with the three failing ids of CI job 142510931457 prints `UNREGISTERED_FAILURE tests/test_atomic_conditional_replace_capability.py::test_acr1_windows_movefileex_final_window_qualifies_no` and exits 1. The unmutated list exits 0.
  - **CM05.** It is green by design; see S78b-02.
  - **CM08 (`__all__ = []` without its annotation).** mypy `--strict` stays clean, because mypy types `__all__` itself. The mutation is equivalent for type safety, and the exact text is pinned by D1 and by the text check.
- **Tool digests.** Every cell lists `dispatch_lint.py`, which E1 does not name. This is the same three-line set as the receipts of tickets 76, 77 and 78, and the gate accepts it.
- **F0's `candidate:` line** names the candidate although F0 ran at the base. The `cells_rule` and the gate require this, and the STATEMENT says where F0 ran.
- **The receipt's R1 command** drops the `\b` from the ticket's second pattern, which makes it broader than the ticket's. My reruns with the ticket's pattern, without `\b`, and with `-P` all match nothing except `tests/test_publication_promotion.py:31` (`runtime_contracts`, a kept module), and that line appears only in the run without `\b`.
- **CI's Linux pytest line** reads `4 failed`. That count includes two `SUBFAILED` lines of `test_override_and_default_resolution`. The failing test ids are exactly the three registered Linux rows. The checker printed nothing, and the step succeeded.
- **T1 cache.** I used `--cache-dir C:/Temp/claude/R78b-1-mypycache` for T1 so that no cache lands in a checkout. The checked file and the flags are the dispatch's.

### Per-check table

| # | check | result | evidence |
| --- | --- | --- | --- |
| 1a | D1: 82 `D`, only `modify` paths as `M`, no `A`, no forbid path | PASS | **`git diff --name-status --no-renames 665679b3 c950f4a4`:** the 82 `D` paths equal the 82 `delete` lines, and the 7 `M` paths equal the 7 `modify` lines. There is no other status. No path matches any of the 28 forbid entries. With `-M`, the statuses are still only D and M. The trees differ by 82 removed and 0 added paths. |
| 1b | Items 2 to 8: exact texts, and nothing else changed | PASS | Every check reads git blobs (`R78b-1_D1TEXTS.txt`, all PASS).<br>**Item 2.** `__init__.py` equals the fenced block plus one newline. It has no CR and no BOM, and its AST is a docstring plus one `AnnAssign`.<br>**Item 3.** The README equals its block plus one newline. It lists every kept module and package, 17 in all.<br>**Item 5.** `ci/README.md` equals the base with exactly the two replacements, and each old text occurred once.<br>**Item 6.** The 06G0P leaf equals the base with exactly the state-row replacement. The leaf has no `johnny-status` block that could disagree.<br>**Item 7.** In the installer index, exactly one line differs: line 119, the 06G0P row. Within that line, only the state cell changed.<br>**Item 8.** The change log equals the base with the row inserted at line 23, directly below the last row of the first table. |
| 1c | `ci/registered-failures.json` | PASS | **Rows.** It parses. The base holds 1 Windows and 181 Linux rows; the candidate holds 1 and 3.<br>**Removed rows.** The 178 removed rows are exactly those whose file, up to the first `::`, is one of the 32 deleted test files. The match is on the whole file name. No kept row shares a deleted file's stem.<br>**Kept rows.** The 3 kept Linux rows are item 4's, in their base order. The Windows rows and the keys are unchanged.<br>**Format.** The base and the candidate each equal `json.dumps(indent=2, ensure_ascii=False) + "\n"` of themselves, so the indentation is unchanged and the last row has no trailing comma. |
| 1d | Author, trailer, model | PASS | **Commit.** The author is `Johnny Liu <johnny.liu365@gmail.com>`, as the dispatch's `identity` says. The parent is `665679b3`. The subject is the dispatch's.<br>**Trailer.** The last line is `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>`. This matches `model: claude-sonnet-5-5` and the USAGE cell. |
| 2a | AST import graph | PASS | **Every kept file.** I scanned the imports of all 135 tracked `.py` files at the candidate. None imports a deleted module or anything under `tests.staging`. No `from library.local_orchestration import X` uses any of the 171 names the base `__init__.py` exported. Every `library.`/`tests.` import resolves.<br>**Closure.** The closure from the package, the publication route, the three gates, `refusal_guidance` and `ci.acceptance.lifecycle` holds no deleted module. |
| 2b | R1 | PASS | All 29 greps of the ticket print nothing (`exit=1` each). For the broader variants, see the notes. |
| 2c | Dynamic loads and string paths outside `doc/` and `modules/` | PASS | **Deleted paths.** The only literal deleted path is `ci/README.md:70`, item 5's own new sentence.<br>**Dynamic-load sites.** I read every `importlib`, `__import__`, `spec_from_file_location` and `-m` site:<br>- `test_wayfinder_gap.py:522` imports only `_REMOVED_MODULES`;<br>- `test_managed_artifact_recovery_contracts.py:99` loads a temporary copy of `target_document_contracts.py`;<br>- the rest are deny-lists inside AST checks.<br>**Staging and stems.** No string names `tests/staging` or any deleted stem. |
| 3a | Seat's M1 | PASS | **Five mutations.** I read `M1.txt` unfiltered. M1-a is red through an `AttributeError` on `__all__`. M1-b is red through `SUBFAILED(exported='fakes')`. M1-c is red through two collection `ModuleNotFoundError`s on `runtime_contracts`. M1-d is red with 24 failed, including the named test. M1-e is red through `SUBFAILED(file='library/local_orchestration/README.md')`.<br>**Control and restores.** The control run gives 182 passed. Porcelain is 0 after each restore. |
| 3b | My counter-mutations | PASS (S78b-01, S78b-02 recorded) | **Setup.** I ran nine mutations in a `git clone --no-hardlinks` copy (`core.autocrlf=false`) of the candidate. Each ran with its full test file(s), without `-x`, and I read the output unfiltered. Porcelain was 0 after each restore; the one untracked junit file of CM04 was removed afterwards.<br>**Red:**<br>- CM03a: `__all__ = ["contracts"]`, run alone;<br>- CM04 on the CI path: `UNREGISTERED_FAILURE`;<br>- CM06: 24 failed;<br>- CM09: `contracts.py` deleted, so three publication test files fail at collection;<br>- the TDD 1 probe on CM02.<br>**Green:** CM01, CM02, CM03b, CM04 local, CM05, CM07 and CM08. Each is explained in a finding or a note. |
| 3c | The 404 tests no longer collected are those of the deleted files | PASS | **Collect-only in the clone.** It gives 3470 ids at the base and 3066 at the candidate. The ids lost are 404, and the ids gained are 0.<br>**Where they come from.** The lost set equals the 404 ids that collect-only yields for the 32 deleted test files at the base, and it spans exactly those 32 files. This matches F0 − F1 (3470 − 3066). |
| 4a | P1 (rerun, host lock) | PASS | I ran the dispatch's 15 files in my worktree with `jas-venv` and `PYTHONUTF8=1`: `550 passed, 1581 subtests passed`, exit 0. This is the same count as the seat's P1. With no failure there was nothing to compare with F0. |
| 4b | T1 (rerun, host lock) | PASS | `mypy --strict --python-version 3.11 library/local_orchestration/__init__.py`: `Success: no issues found in 1 source file`, exit 0. |
| 4c | F0 against F1 (captures, not rerun) | PASS | **F0:** `1 failed, 3462 passed, 7 skipped, 8254 subtests`. **F1:** `1 failed, 3058 passed, 7 skipped, 6082 subtests`.<br>**Failure sets.** Both sets are `{test_atomic_conditional_replace_capability.py::test_acr2_linux_requires_an_actual_linux_kernel_and_backend}`, so there is no new red.<br>**Counts.** 3470 − 3066 = 404 (see 3c). |
| 5 | V1 | PASS | **Where it ran.** `refs/heads/publication-0.5.0` resolves in my worktree (`e08e82d3`, equal to `origin/publication-0.5.0`), so I used no clone.<br>**Result.** At the candidate, `verified e08e82d3373547a5448040638fb22b1810dc9cf3`, exit 0.<br>**TDD 1 probes.** The package import probe and `plugin_publication --help` both exit 0. |
| 6 | CI | PASS | **Run.** `gh run view 46609548079` gives head `c950f4a4…`, conclusion `success`, and `test (linux)` and `test (windows)` both `success`, including the step "Compare failures with the registered list".<br>**Logs.** In both job logs, `UNREGISTERED_FAILURE`, `REGISTERED_NOW_PASSING` and `REGISTERED_NOT_FAILING` each appear 0 times. |
| 7 | E1 and P9 | PASS | **E1.** The dispatch's E1, run from my worktree with `--candidate c950f4a4…`, gives `cells=12 defects=0`, exit 0, on `RETURN.md` and again on `RETURN.as-returned.md`.<br>**P9.** The capture reads `receipt defects: 0`, exit 0, with ten `[ok]` cells.<br>**Candidates.** All 12 run cells name `c950f4a49c4d08514bb1c26747fa24c2371df9b5`. The STATEMENT and USAGE cells carry no candidate line. |
| 8 | Seat disclosures (a) to (d) | ACCEPTED | See the notes above. No disclosure weakens a conclusion, and none is a finding. |
| 9 | USAGE cell | RECORDED | See "Seat token use" below. |
| 10 | Merge into `origin/cp/wave3` | PASS | **Changes since the base.** `origin/cp/wave3` is `6089c3ab`, and the merge base is `665679b3`. The control-plane commits since then touch six files under `doc/` and `modules/tickets/workflow-governance/`. None of them is in the candidate's diff.<br>**Merge.** `git merge-tree --write-tree` writes tree `3aa20604`, exit 0, with no conflict. |
| P0 | Strong types | PASS | The only Python change is `__init__.py`, which holds a typed `__all__: list[str] = []`. mypy `--strict` is clean. There is no `Any` and no `type: ignore`. |
| — | Full suite | NOT RERUN | Per the request, F0 and F1 are read from their captures. CI ran the full suite on both operating systems. |

```review-verdict
candidate: c950f4a49c4d08514bb1c26747fa24c2371df9b5
verdict: APPROVED
round: initial
closure_revision: revision02
reviewer: ticket-review seat R78b-1 (claude-opus-5-5)
reviewed_at: 2026-12-01
```

```rework-record
candidate: c950f4a49c4d08514bb1c26747fa24c2371df9b5
round: 1
kind: INITIAL
verdict: APPROVED
causes:
```

### Seat token use (runbook `dispatch-model-profile.md`)

| Seat | Model | Effort | input | cache write | cache read | output | processed | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `seat:implementation-standard/JAS78bR2` | claude-sonnet-5-5 | high | 210 | 169769 | 12507896 | 51184 | 12677875 | `WITHIN` |
| `seat:ticket-review/R78b-1` (added by the control plane after the review returned) | claude-opus-5-5 | high | 148 | 208971 | 10688479 | 56195 | 10897598 | `WITHIN` |

**The report.** `usage_report.py --expectation doc/handoffs/2026/workflow-governance/usage-expectation.json` prints this line and exits 0 (`R78b-1_USAGE.txt`). The sum checks: 210 + 169769 + 12507896 = 12677875.

**Against the limits.** The model and effort match both the dispatch and the `implementation-standard` entry. Processed tokens are 52.8% of the 24000000 limit, and output is 39.4% of the 130000 limit.

### Not done here, and why

- **Full suite.** I did not rerun it. The request says to read F0 and F1 from their captures, and CI ran it on both operating systems.
- **The seat's M1 cases.** I did not rerun them. Rule 1 asks for doors of my own, so I read M1 unfiltered and ran CM01 to CM09 instead.
- **Mergeability.** I did not merge, push or move any ref. I checked mergeability only with `git merge-tree`.
- **Adversarial, XSS and security-boundary references.** I did not load them:
  - **XSS:** not applicable. There is no browser, WebView or DOM input, as the ticket says.
  - **Security-boundary:** not applicable. There are no secrets, logs, providers or external effects; nothing is published, and V1 is verify-only.
  - **Adversarial:** not applicable. This is not a deployment-readiness review.

### Residue

- **Run id `R78b-1`, in this directory:** `SECTION.md`, plus the `R78b-1_*` captures and scripts and the `R78b-1-collect-*.txt` files listed above.
- **Scratch.** The candidate clone `.worktrees/78b-installer-review-scratch/R78b-1-cm`, used for CM01 to CM09 and for collect-only, is removed. So are its mypy cache `R78b-1-mypycache` and the scratch directory itself, which I created and which was then empty.
- **Temp.** The T1 cache `C:/Temp/claude/R78b-1-mypycache` is removed.
- **Host lock.** I acquired `C:/Temp/claude/jas-fullsuite.lock` with `owner.txt` = `R78b-1` for P1 and T1. I released it at 17:40:25 by renaming it to `jas-fullsuite.lock.R78b-1-released` and removing that. No pytest or mutation worker of mine ran while I held it.
- **Repository metadata.**
  - One `git fetch origin` rewrote `.git/FETCH_HEAD`. No reflog entry shows a remote-tracking ref moved by it. `origin/cp/wave3`, `origin/cp/wave3-78b-installer` and `refs/heads/publication-0.5.0` are as named above.
  - `git merge-tree --write-tree` left unreachable objects in the object store. No ref points at them, and `git gc` prunes them.
- **Processes.** The `tail` of my own progress monitor outlived the monitor, and I stopped it. None of my processes is left. `PROCESSES_LEFT=0`.

### Disposition (control plane)

| Item | Class | Disposition |
| --- | --- | --- |
| S78b-01: no test in the suite or CI checks that the package exports nothing and loads nothing | Low, `OUT_OF_SCOPE_HARDENING` | Carried: the next ticket that edits `tests/test_wayfinder_gap.py` or `library/local_orchestration/__init__.py` adds one test, `__all__ == []`, and a fresh subprocess import that loads no `library.local_orchestration.*` module |
| S78b-02: the retired-name check of `tests/test_governance_consistency.py` does not know the deleted line's module names | Low, `OUT_OF_SCOPE_HARDENING` | Carried to the documents-only archive ticket, which adds those names to the retired list |
| Residue | Control plane | After the implementation seat returned, the control plane looked for anything carrying its run id `r78bs1` (temporary directories, worktrees, the host lock, running processes) and found none; it removed the empty scratch directory the dispatch had named. This is the first use of the reap of REQ-20261120-044 (generic lesson of 2026-12-01) |
| Seat launch | Control plane | Both seats ran with the model and the effort their dispatch and profile name; both are `WITHIN` |
