# Ticket 83: code review of closure revision03

The section below is the independent review seat's `SECTION.md`, copied unchanged except for one added row in its token table (the review seat's own usage, which the seat could not know). Its captures stay in `.worktrees/83-bundle-review-out/` and are not tracked.

## Initial review of closure revision03 (code review round 1), independent `ticket-review` seat R83-1

- **Ticket:** `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, revision03, as at base `72aca4a1`. On `origin/cp/wave3` (`dfe7653f`) only its state row differs: `IN_PROGRESS` with `dispatch=sha256:706b6d10…` naming the bundle's manifest. Process tier: strict.
- **Bundle:** `doc/handoffs/2026/workflow-governance/bundle/83-1/` on `origin/cp/wave3`. I re-hashed `manifest.json`: sha256 `706b6d10f0219b9d44813c21851feee66656bc15120e6990de31255092339c23`, equal to the request and to the state row. Every file the manifest lists has its listed sha256, and the directory holds the manifest and those nine files only (`R83-1_X1.txt`).
- **Dispatch:** `doc/handoffs/2026/workflow-governance/dispatch/JAS-83-1.yaml`, sha256 `3b2e1ba5147228c6f8893bef3df4a8a1a85b463d057d980a28ef4ce6037ee072`, re-hashed by me from `origin/cp/wave3`. It equals the request.
- **Candidate:** `6c83b94eb16a8b21b6d4dd0c16b0aa3d67e4cf01` on `origin/cp/wave3-83-bundle`: two commits on base `72aca4a1f0001ceb9d415c6cf4dca949d7673914` (`68324b19` the work, `6c83b94e` the Linux clone-removal fix).
- **Label:** initial review of closure revision03. This is CodeReview §5 round 1.
- **Reviewer:** `ticket-review` seat, run id `R83-1`, model `claude-opus-5-5`, effort high. My worktree is `.worktrees/83-bundle-review`, detached at the candidate. `git status --porcelain --ignored` was empty before and after every run in it.
- **Receipt reviewed:** `.worktrees/83-bundle-out/RETURN.md` and `RETURN.as-returned.md`. `RETURN.md` is `RETURN.as-returned.md` plus 371 appended bytes, the `USAGE` cell, and nothing else. `STATEMENT.txt` and the sixteen captures beside them.
- **Rules read:** `CodeReview.md`; `references/review-checks.md`; the ticket leaf (boundary block, 禁止修改, items 1 to 9, the six decisions, "Not in this ticket", TDD 1 to 4, the defect table, 完成定義與證據); the reference `unreleased/skills/johnny-project-takeover/references/spec-bundle.md` in full; `83-spec-bundle-format-lint-runner-ticket-review.md` on `origin/cp/wave3`; the dispatch; and, for form only, `78c-archive-retired-install-lines-code-review.md`. One point where the request and the rules differ: the request names `evidence_gate.py` as the home of the boundary grammar. The leaf (item 6) names `library/local_orchestration/document_mutation_gate.py` (`read_boundary`, `evaluate_change`), and the runner's grammar is compared with that file. The leaf wins.
- **Captures** are in `.worktrees/83-bundle-review-out/`. Each file is named `R83-1_*` or `R83-1-*`, and the script that made it sits beside it:

  | capture | script / command | what |
  | --- | --- | --- |
  | `R83-1_X1.txt` | `R83-1_x1.py` | digests of the manifest, the dispatch and every bundle file; X1 and X2 by my own script from Git objects; D1 against the leaf's list; every change judged by the gate's own `read_boundary` and `evaluate_change`; commit identity, trailers and order |
  | `R83-1_RED.txt`, `R83-1-redcollect.txt`, `R83-1-redrun.txt`, `R83-1-collect-{72aca4a1,6c83b94e}.txt` | `R83-1_red.sh` | RED at the base in a disposable clone; collect-only of the whole suite at the base and at the candidate |
  | `R83-1_LOCK.txt`, `R83-1_P1.txt`, `R83-1_U1.txt`, `R83-1_T1.txt`, `R83-1_T2.txt` | `R83-1_p1.sh` | P1, U1, T1 and T2 with the manifest's `argv` in my worktree, under the host lock |
  | `R83-1_V1.txt` | V1 `argv` | `--verify-only` at the candidate; the 0.5.0 refs before and after; the payload check |
  | `R83-1_C1.json`, `R83-1_ci_*.log`, `R83-1_C1old.json`, `R83-1_ci_old_144005839576.log` | `gh run view` | CI read-back of run 47037093045 and the failed Linux job of run 47034092070 |
  | `R83-1_E1.txt`, `R83-1-verify-out/`, `R83-1-rebuild/` | `R83-1_e1.sh` | L1 and VERIFY rerun with the candidate's scripts; P9; E1 on both copies; the receipt rebuilt by the candidate's `receipt` group; USAGE |
  | `R83-1_RAWBLOCKS.txt` | `R83-1_rawblocks.py` | CR census and capture form of every file in the seat's out directory |
  | `R83-1_GATE.txt` | `R83-1_gate.sh` | receipt and evidence-gate probes G1 to G5 on copies of the captures |
  | `R83-1_PROBE.txt` | `R83-1_probe.py` | lint and runner probes PR1 to PR4 on the candidate's scripts (no mutation) |
  | `R83-1_CM.txt` | `R83-1_cm.py` | counter-mutations CM01 to CM15, unfiltered |
  | `R83-1_CM-first-attempt.txt` | `R83-1_cm.py` | a first attempt, discarded (see "Not done here") |
  | `R83-1_MERGE.txt` | `git merge-tree --write-tree` | mergeability into `origin/cp/wave3` and the overlap check |

### Findings

S83-01 and S83-02 are `IMPLEMENTATION_DEFECT`s against the frozen reference, so the verdict is `CHANGES_REQUESTED`. Both are small. S83-03 is an `EVIDENCE_DEFECT` from counter-mutations that stayed green; it is cheap to close in the same correction, inside the boundary (`tests/test_spec_bundle_unit.py`). S83-04 is `OUT_OF_SCOPE_HARDENING` for the reference, which is a frozen bundle file.

| id | §4 class | severity | location | finding | evidence | smallest fix |
| --- | --- | --- | --- | --- | --- | --- |
| S83-01 | IMPLEMENTATION_DEFECT | Low | `spec_bundle_lint.py` `load_manifest` (`:218-232`) and `main` (`:681-688`); the reference's opening ("both use the exit codes of every gate script ... `2` tool fault"), section 4 (`MANIFEST_INVALID`) | **An unexpected error in the lint exits 1, which reads as red.**<br>`load_manifest` catches only `JSONDecodeError`, and `main` catches only `UsageError`. A manifest whose integer has 5001 digits raises `ValueError` (the 3.11 integer-string limit). A manifest nested 100000 deep raises `RecursionError`. Both end in a traceback and exit 1, with no `LINT FAIL` line. The runner then prints `LINT exit=1` and exits 1, so a fault is reported as a red (the R4-2 confusion). The runner's own `main` already maps any unexpected error to 2; the lint has no such guard. No acceptance test reaches this. | `R83-1_PROBE.txt` PR1 and PR2: exit=1, last lines `ValueError: Exceeds the limit (4300 digits)` and `RecursionError: maximum recursion depth exceeded`. | In `load_manifest`, also catch `ValueError` and `RecursionError` from `json.loads` as `MANIFEST_INVALID` (the standard library cannot read it). In `main`, add `except Exception: traceback.print_exc(); return 2`, as in the runner. One case in `tests/test_spec_bundle_unit.py` with the two manifests. No new mechanism. |
| S83-02 | IMPLEMENTATION_DEFECT | Low | `spec_bundle_runner.py` `release_lock` (`:605-608`); reference 5.5 item 4 ("releases the lock ... only when owner.txt still names its run id") | **After the rename, an unreadable owner.txt is taken as this run's.**<br>`release_lock` reads owner.txt, renames the lock, and reads owner.txt again. If that second read fails, `still_ours = True` and the moved directory is removed. After a successful rename nobody holds a handle inside it, so the likely failure is `FileNotFoundError`: the directory is a fresh lock of another run, made between its `mkdir` and its owner write. That happens only after this run's lock went stale and was taken over, so the window is narrow. But the reference says "only when owner.txt still names its run id", and here the run removes a lock whose owner it never read. No test reaches this branch. | Code reading of `:597-615`; counter-mutation CM06 (the same function) shows the release path is pinned only by `test_a_lock_whose_owner_file_names_another_run_is_not_released`. | Two lines: `except FileNotFoundError: still_ours = False` before the existing `except OSError`, so a lock without owner.txt is renamed back. A unit test can patch `os.rename` in-process to swap in a directory without owner.txt. |
| S83-03 | EVIDENCE_DEFECT | Medium | `tests/test_spec_bundle_unit.py` (the implementer's file); reference 5.6 and section 4 `STATE_DIGEST`; review-checks counter-mutation rule 2 | **Five properties of `verify` and the lint are not pinned. A regression in any of them lets through a change that should be refused.**<br>The candidate does each of them right. But each counter-mutation below stayed green (141 passed each, all four test files run whole):<br>- CM01: `verify` reads the boundary block from the candidate's leaf, not the base's. A candidate could then widen its own boundary.<br>- CM02: `verify` drops every deletion. A deleted forbidden file passes.<br>- CM03: `verify` drops a change of mode only. A `+x` on a file outside the boundary passes.<br>- CM15: `verify` judges an addition with mode `100644`. An added symbolic link (`120000`) passes. The acceptance case `type-change` covers `M` only.<br>- CM11: the lint accepts a state cell with two `dispatch=sha256:` tokens if the first is right (first match). The reference says "exactly one".<br>`verify` is how a documents-only ticket is checked without a seat (owner decision "3A"), so these are gaps of a gate. | `R83-1_CM.txt` CM01, CM02, CM03, CM11, CM15 (each `141 passed`, pytest exit 0, restored byte for byte, porcelain 0). | Five cases in `tests/test_spec_bundle_unit.py`, inside the boundary: a candidate that edits the leaf's block to admit its own change (red at `verify`); a deleted `secret/` file (`PATH_FORBIDDEN D`); `--chmod=+x` on a base file outside the boundary (`MODIFICATION_OUTSIDE_BOUNDARY M`); an added `120000` entry (`REDIRECTION_ENTRY_NOT_ADMISSIBLE A`); a state cell with the right digest twice, or right then wrong (`STATE_DIGEST`). No new mechanism. |
| S83-04 | OUT_OF_SCOPE_HARDENING | Low | the reference (a frozen bundle file), V1, V7, 5.7 | **Three doors the reference leaves open. The code does what the reference says, so they go to the next bundle revision of the reference.**<br>- V7: a first `argv` item `probe.bat ` (trailing space) passes the lint, and `subprocess` starts it through `cmd.exe` (`REACHED-CMD` printed). The arguments were quoted, so nothing was injected here.<br>- V1: on this host `GIT~1` in a clone root is the 8.3 name of `.git`. The lint passes `install_to: GIT~1/hooks/post-checkout`. In a linked worktree `.git` is a file, so install would fail there; in a plain clone it would write a hook.<br>- 5.7: the receipt carries a cell's exits but not its `expect_exit`. A receipt whose required cell `P1` says `exit=1` is built and passes E1 (`cells=15 defects=0`). | `R83-1_PROBE.txt` PR3, PR4; `R83-1_GATE.txt` G1. | The next revision of the reference: V7 strips trailing dots and spaces (and refuses `:`) before comparing; V1 refuses a segment matching `[^/]*~[0-9]`; 5.7 adds an `expect_exit:` line per run cell, so the gate (a later ticket) can refuse a missed exit. |

### Notes that are not findings

- **What the seat chose where the reference is silent (check 6).** Each choice is consistent with the reference and safe. The ones marked "write in" should go into the next revision of the reference, which is a frozen bundle file:
  - `verify` writes `BOUNDARY BOUNDARY_UNDECLARED <leaf>` or `BOUNDARY BOUNDARY_UNPARSABLE <leaf>` and exits 1. This fails closed, like `boundary` in 5.8. Write in.
  - `LINT exit=3` is passed on as exit 3, and any other non-zero lint exit as 2. This keeps the exit classes. Write in. (A lint crash exits 1 and is passed on as red: S83-01.)
  - `LINT.txt` is written on a pass too, with no step line. Harmless. Write in.
  - A seat value that is not a string is `WRONG_TYPE`. This matches `WRONG_TYPE` ("a value of the wrong JSON type") and "one defect gives one code". V4's "a list is not a seat value" is pinned by the comma case `high,low`. Write in, to remove the doubt.
  - Captures, step captures and install targets are compared without case. This matches V8 and V9 and is right on Windows.
  - `INSTALL.txt` holds the three check lines on success too. Harmless. Write in.
  - An old text is counted with overlapping occurrences. This is stricter than a plain count, so "exactly once" holds.
  - An install target that is not a blob is `INSTALLED DIFFERS`; an edit target absent at the candidate is `EDIT MISSING`. Both use the reference's words and fail closed.
  - The leaf is decoded with replacement characters. This is what the gate does (`document_mutation_gate.py` `_decode`), so it is needed for parity.
  - `receipt` exits 3 for an unreadable statement or no `--tool` (usage errors). It leaves an older `RETURN.md` in place when a later build is refused. A reader could take that older file. E1 with `--evidence-root` would catch it only if a capture changed since. Write in: a refused build removes or renames `RETURN.md`.
  - `--lock-root` is created when absent. Harmless; every seat passes the same directory.
  - Release is tried 30 times, a second apart, then is a tool fault. This is the B2 retry, bounded.
- **The seat's M1 (check 7).** Fourteen cases. Each turned its named test red, was restored byte for byte, and left the clone clean. Case 1 left one of the seven `test_shell_string` parameters green (the string `argv`, which another branch refuses). The capture lists the failed test names, not pytest's own lines. So I could check which test turned red, not why. Mutation patches and their output are ticket 85's. I did not rerun the seat's cases; I ran my own doors.
- **Counter-mutations that turned red:** CM04 (`verify` accepts a file that starts with the bundle bytes; `test_verify_refuses[test-changed]`), CM05 (the lock taken without owner.txt; three lock tests), CM08 (a cell's `argv` through a shell; only `test_a_missed_exit_is_red_and_the_later_cells_still_run`, because the missing program no longer gives `NOT_STARTED`/127; the Python cells still passed through `cmd.exe`, so the shell is pinned by that one assertion), CM13 (placeholders checked in the first item only; `test_schema_refusals[unknown-placeholder]`).
- **Counter-mutations that stayed green, and why each is acceptable** (those not in S83-03):
  - CM06: release compares the owner by prefix. It matters only after this run's lock was taken over by a run whose id starts with this one's. Exact comparison is in the code. A unit test can go with S83-02's.
  - CM07: install skips its own digest re-check. The lint runs first and refuses a changed file (`test_every_group_runs_the_lint_first`), so the re-check only guards the moment between the lint and the read (overlap masking, by design).
  - CM09: the fix of `6c83b94e` reverted. Windows ignores the search bit, so all 141 pass here. On Linux three tests turn red, as CI run 47034092070 shows (environment-scoped, but CI runs Linux on every candidate). The fix is right: it keeps the entry's mode, adds the write bit, and skips links (`os.lstat`, `S_ISLNK`).
  - CM10: the clone made beside the scratch directory. It still carries the run id and is still removed. A cell that prints its working directory would pin it.
  - CM12: the lint does not check that a bundle path resolves inside the bundle. Creating a link needs a privilege on Windows, and the file's digest stays pinned. Leave it to the next bundle revision.
  - CM14: the lint accepts a `..` segment. It stays refused, because V1's "ends in a dot" rule also catches `..` (overlap masking that is wanted).
- **Safety of the runner (check 8).**
  - No shell: every `subprocess.run` takes a list and no `shell` argument. A `.bat` file is refused by V7, except the trailing-space form in S83-04.
  - Environment: a cell gets `os.environ` as it is (reference 5.1). Git calls drop `GIT_DIR`, `GIT_WORK_TREE` and six more binding variables, so a caller's `GIT_DIR` cannot redirect a git query.
  - Deletion: `make_writable_and_remove` is called on three paths only. These are `<scratch>/<run-id>-base` (only when this command made it; the run id is checked as one V4 item, so it cannot leave the scratch directory), and the lock moved to `jas-fullsuite.lock.<run-id>-stale-…` or `…-released-…`. The stale lock removed is another run's, as reference 5.5 item 2 requires. On Python 3.11 under Windows `os.walk` can descend into a junction a cell made, and then add the write bit to files outside the clone; `shutil.rmtree` itself does not follow junctions. Only a cell can make a junction, and cells are the manifest's programs anyway.
  - Writes: the worktree (`install`), `--out`, `--scratch` and `--lock-root`. Install writes `worktree / install_to`; V1 keeps that inside the worktree, apart from links already in the base tree and S83-04's 8.3 name.
  - A cell that hangs blocks the runner: no time limit (already left for a later ticket by RR83-1).
- **Boundary grammar (check 5).** `normalize_change_path`, `pattern_components`, `_component_matches`, `_matches`, `parse_boundary_block`, the block regex and `evaluate_change` of `document_mutation_gate.py` are copied rule for rule, messages aside, and the parity test judges one table with the gate's own functions. `raw_changes` differs from the gate's `parse_raw_diff` only where `--no-renames` makes it moot (no `R`/`C`) and for an empty path, which git never prints.
- **P0 strong types (check 9).** Standard library only. `mypy --strict` is clean on both scripts and the unit file (T1, T2, my rerun). No `Any`, no `cast`, no `type: ignore`. The runner turns the manifest into frozen dataclasses after the lint. It drops a non-string `argv` item or a non-integer `expect_exit` silently instead of refusing it, which is safe only because the lint has just passed. The lint works on `dict[str, object]` with `isinstance` checks at each value.
- **Unit tests (check 10).** Twelve cases. Each asserts an observable result: an exit, a capture's bytes, a line or a directory listing. Each can fail (CM05 turned `test_a_lock_without_an_owner_file_is_judged_by_the_directory_time` red). None restates an acceptance test: the non-ASCII verify case overlaps `not-authorised` but adds the `100755` mode. None weakens one, because X1 shows the four acceptance files unchanged.
- **Seat disclosures (check 15).**
  - The first F1, stopped at `68324b19`, and its lock released by hand: accepted. owner.txt named the seat's run id, and the F1 in the receipt is one complete run at the candidate.
  - Full suites of 28 to 35 minutes against the 45-minute stale time: accepted. A margin of 10 minutes on this host. That owner.txt is never refreshed during a cell is already on RR83-1's list.
  - `.mypy_cache` left in the implementation worktree: accepted. The manifest's T1 and T2 `argv` have no `--cache-dir`, and the dispatch forbids removing what does not carry the run id. The next bundle can give T1 and T2 `--cache-dir` under the scratch directory.
- **Other observations.**
  - The request lists six control-plane changes since the base. There is a seventh, the work log (`dfe7653f`). None overlaps the candidate.
  - CI's Linux count reads `4 failed`, which includes two `SUBFAILED` lines. The failing ids are the registered Linux rows. The Windows job collects 1 + 3204 + 3 = 3208, equal to F1.
  - One other pytest process tree (two processes) of another checkout was running on the host during my counter-mutations. My P1, U1, T1 and T2 ran under the lock with no other pytest or mypy on the host at acquisition.

### Per-check table

| # | check | result | evidence |
| --- | --- | --- | --- |
| 1 | D1, boundary, commits | PASS | **D1.** `git diff --name-status 72aca4a1 6c83b94e` is the leaf's ten lines plus `A tests/test_spec_bundle_unit.py`, as a set, nothing more or less.<br>**Boundary.** The gate's own `read_boundary` reads the base leaf's block as `DECLARED`, and its `evaluate_change` admits all eleven changes (mode `100644`). No path is under a `forbid` line. The candidate changes neither the leaf, the bundle nor the dispatch.<br>**Commits.** Both are authored `Johnny Liu <johnny.liu365@gmail.com>`, single-parent and linear on the base. The first subject is the dispatch's. The last line of each is `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`, matching `model: claude-opus-5-5`. No CR in any changed file. (`R83-1_X1.txt`) |
| 2 | Frozen bytes X1, X2 (my script) | PASS | All seven `tests` and `data` entries: the candidate blob at `install_to` equals the bundle file byte for byte, and each bundle file has its manifest digest. `.gitattributes`: the old text occurs once at the base, and the candidate equals the base with old replaced by new. (`R83-1_X1.txt`) |
| 3 | RED at the base | PASS | In a clone at `72aca4a1` with the four test files installed: `--collect-only` gives 129 for the three acceptance files; the run gives `129 failed`, exit 1, 0 passed, 0 skipped, 0 errors. The failures come from the two scripts being absent (`can't open file`, then the wrong exit or no step line). (`R83-1_RED.txt`, `R83-1-redrun.txt`) |
| 4a | P1, U1, T1, T2 (rerun, host lock) | PASS | Manifest `argv`, `jas-venv`, `PYTHONUTF8=1`, in my worktree, under `C:/Temp/claude/jas-fullsuite.lock` (owner `R83-1`, no other pytest at acquisition). P1 `438 passed, 825 subtests passed`, exit 0. U1 `12 passed`, exit 0. T1 `Success: no issues found in 6 source files`, T2 `... in 1 source file`, mypy 2.3.0, cache under `C:/Temp/claude/R83-1-mypycache`, removed. (`R83-1_LOCK.txt`) |
| 4b | F0, F1 (captures) and collect-only | PASS | **F0:** `1 failed, 3059 passed, 7 skipped` (3067). **F1:** `1 failed, 3200 passed, 7 skipped` (3208). Both fail only `test_acr2_linux_requires_an_actual_linux_kernel_and_backend`, so F1's set is a subset of F0's.<br>**Collect-only in my clone:** 3067 at the base, 3208 at the candidate. No id lost; 141 gained: 71 lint, 34 runner, 24 parity, 12 unit. (`R83-1_RED.txt`) |
| 5 | Scripts against the contract | 2 FINDINGS (S83-01, S83-02) | I read both scripts in full and checked every statement of reference sections 2 to 5.8: each lint code and when it fires, the one-code rules, `--ticket` by R7's reading (the code is R7's), exits 0/1/3 of the lint; exits 2 and 3 of the runner; each group; the step-line forms and `capture=-`; the capture form of 5.1 (streams on one pipe, empty stdin, runner's environment, 128 + signal, `NOT_STARTED`/127, the two escapes); the lint run first; the lock rules 1 to 4; the receipt order, fields and five refusals; `boundary` with the gate's grammar. All are done, except an unexpected lint error (S83-01) and the post-rename branch of the release (S83-02). |
| 6 | Choices where the reference is silent | ACCEPTED | All twelve are consistent and safe; six should be written into the reference. See the notes. |
| 7a | Seat's M1 | PASS | Fourteen cases, each named test red, each restored byte for byte, clone clean. The capture lists test names, not pytest output (see the notes). |
| 7b | My counter-mutations | S83-03 recorded | **Setup.** CM01 to CM15 in one `git -c core.autocrlf=false clone --no-hardlinks` of the candidate (`R83-1-cm`), each with all four spec-bundle test files run whole, without `-x`, output kept unfiltered in `R83-1_CM.txt`. After each, the file equals its blob and porcelain (with ignored files) is 0.<br>**Red:** CM04, CM05, CM08, CM13.<br>**Green:** CM01, CM02, CM03, CM11, CM15 are S83-03. CM06, CM07, CM09, CM10, CM12, CM14 are acceptable, as the notes say.<br>**Probes without mutation:** PR1 and PR2 are S83-01. PR3 and PR4 are S83-04. (`R83-1_PROBE.txt`) |
| 8 | Safety of the runner | PASS, S83-04 noted | No shell; GIT binding variables dropped for git; deletions only of `<scratch>/<run-id>-base` and of the lock under a name with the run id; writes only to the worktree, out, scratch and lock root. No time limit (already left for later). See the notes. |
| 9 | P0 strong types | PASS | Standard library only; `mypy --strict` clean; no `Any`, `cast` or `type: ignore`; the manifest becomes frozen dataclasses after the lint. |
| 10 | Unit tests | PASS | Twelve real assertions, none a restatement, none weakening. |
| 11 | V1 | PASS | `verified e08e82d3373547a5448040638fb22b1810dc9cf3`, exit 0. `refs/heads/publication-0.5.0` and `origin/publication-0.5.0` are `e08e82d3` before and after, and `git ls-remote` agrees. None of the eleven changed paths is under a `payload.trees` entry or is a `payload.files` entry, and none is under `skills/`, `.claude-plugin/`, `commands/`, `hooks/` or `template/`. (`R83-1_V1.txt`) |
| 12 | L1 and VERIFY (rerun) | PASS | The candidate's lint on the frozen bundle with `--ticket` on the main checkout's leaf, through `../../`: `LINT PASS`, exit 0. The candidate's `verify --candidate 6c83b94e…`: exit 0, and its `VERIFY.txt` is byte-equal to the seat's. A tool does not prove itself: checks 1 and 2 stand beside these, made from Git objects by my own script. (`R83-1_E1.txt`) |
| 13 | CI | PASS | **Run 47037093045:** head `6c83b94e…`, conclusion `success`; `test (windows)` and `test (linux)` both `success`, with "Compare failures with the registered list" `success`. In both job logs `UNREGISTERED_FAILURE`, `REGISTERED_NOW_PASSING` and `REGISTERED_NOT_FAILING` each appear 0 times.<br>**Run 47034092070** (on `68324b19`): the Linux job failed. Three base-clone tests ended in `tool fault: the clone … cannot be removed`, and each was an `UNREGISTERED_FAILURE`; Windows passed. The seat's explanation holds. |
| 14 | E1, P9, raw blocks, rebuild | PASS | **P9** on `RETURN.as-returned.md`: fifteen `[ok]`, `receipt defects: 0`, exit 0.<br>**E1** on both copies: `cells=15 defects=0`, exit 0.<br>**Raw blocks.** E1's `--evidence-root` compares each block with its file. Altering one capture after the build gives `BLOCK_MISMATCH P1`, exit 1 (`R83-1_GATE.txt` G2). Every capture ends in its only `exit=` line, and CR bytes are 0 in every capture and both receipts (`R83-1_RAWBLOCKS.txt`).<br>**Rebuild.** The candidate's `receipt` group, run on copies of the seat's captures with the seat's three tools, the four extra cells and `STATEMENT.txt`, gives a `RETURN.md` byte-equal to `RETURN.as-returned.md`. |
| 15 | Seat disclosures | ACCEPTED | See the notes. |
| 16 | USAGE | RECORDED | See "Seat token use". |
| 17 | Mergeability | PASS | The merge base is `72aca4a1`. Since then `76870e44` and `dfe7653f` change seven control-plane paths (the bundle manifest, the work log, the dispatch, the REQ, the ticket-review record, the leaf's state row, the ticket index). None is in the candidate's diff. `git merge-tree --write-tree origin/cp/wave3 6c83b94e` gives tree `5d697d13`, exit 0. (`R83-1_MERGE.txt`) |
| 18 | "Not in this ticket" | PASS | D1 is exact, so `dispatch_lint.py`, `evidence_gate.py`, the template, ticket 75's wording and every published path are untouched. The runner has no red step: `RED` appears only as a reserved name and as a capture the receipt takes. V1 shows nothing published changed. |
| — | Full suite | NOT RERUN | Per the request, F0 and F1 are read from their captures, confirmed with collect-only, and CI ran the suite on both operating systems. |

```review-verdict
candidate: 6c83b94eb16a8b21b6d4dd0c16b0aa3d67e4cf01
verdict: CHANGES_REQUESTED
round: initial
closure_revision: revision03
reviewer: ticket-review seat R83-1 (claude-opus-5-5)
reviewed_at: 2026-12-03
```

```rework-record
candidate: 6c83b94eb16a8b21b6d4dd0c16b0aa3d67e4cf01
round: 1
kind: INITIAL
verdict: CHANGES_REQUESTED
causes: IMPLEMENTATION_DETAIL
```

### Seat token use (runbook `dispatch-model-profile.md`)

| Seat | Model | Effort | input | cache write | cache read | output | processed | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `seat:implementation-elevated/JAS83R3` | claude-opus-5-5 | high | 218 | 1791807 | 21796881 | 120500 | 23588906 | `WITHIN` |
| `seat:ticket-review/R83-1` (added by the control plane after the review returned) | claude-opus-5-5 | high | 220 | 287565 | 24597498 | 103605 | 24885283 | `OVER_PROCESSED` |

**The report.** `usage_report.py --expectation doc/handoffs/2026/workflow-governance/usage-expectation.json` on `RETURN.md` prints `seat:implementation-elevated/JAS83R3 implementation-elevated model=claude-opus-5-5 effort=high output=120500 processed=23588906 WITHIN` and exits 0 (`R83-1_E1.txt`). The sum checks: 218 + 1791807 + 21796881 = 23588906.

**Against the limits.** The model and effort match the dispatch and the `implementation-elevated` entry. Processed tokens are 98.3% of the 24000000 limit, and output is 92.7% of the 130000 limit. Both are within, but close. A correction round adds to this seat's use.

### Not done here, and why

- **Full suite.** Not rerun, as the request says. See check 4b.
- **The seat's M1 cases.** Not rerun. Rule 1 asks for my own doors, so I read M1 and ran CM01 to CM15.
- **A first counter-mutation attempt was discarded** (`R83-1_CM-first-attempt.txt`). My driver restored each file with a plain `git checkout`, which took the host's `core.autocrlf=true` and wrote CRLF. CM01 had run on the LF file (green, as in the kept run). Every later case found no exact text and was skipped. I stopped the driver, put both files back as LF blobs (checked with `git hash-object --no-filters`), added `-c core.autocrlf=false` to the driver's git calls, and ran all fifteen cases again. Only the second run is judged.
- **The adversarial, XSS and security-boundary references.** Not loaded. The ticket has no browser or DOM input (XSS N/A) and no secret, provider or external effect. The runner's process and file safety is reviewed under check 8 instead.
- **Other worktrees.** I did not read the implementation worktree or the main checkout, apart from the bundle directory and the leaf that L1 and VERIFY read through `../../`.
- **Mergeability.** Checked with `git merge-tree` only. I merged, pushed and moved nothing.

### Residue

- **In `.worktrees/83-bundle-review-out/`:** `SECTION.md`, the `R83-1_*` and `R83-1-*` captures and scripts listed above, and the directories `R83-1-verify-out/` (the VERIFY rerun) and `R83-1-rebuild/` (copies of the seat's captures and the rebuilt receipt). The probe directories `R83-1-g-*` and their statement files are removed.
- **Scratch.** The clones `R83-1-red` and `R83-1-cm` and the probe directory `R83-1-probe` under `.worktrees/83-bundle-review-scratch/` are removed. The directory is now empty. It does not carry my run id, so I left it for the control plane.
- **Temp.** The mypy cache `C:/Temp/claude/R83-1-mypycache` is removed.
- **Host lock.** Acquired `C:/Temp/claude/jas-fullsuite.lock` at 13:31:41 with owner.txt `R83-1`, for P1, U1, T1 and T2 only. Released at 13:34:14 by renaming it to `jas-fullsuite.lock.R83-1-released-1796276054` and removing that. No lock directory is left.
- **Repository.** No commit, no ref moved, no `git config` run. My worktree's `git status --porcelain --ignored` is empty.
- **Processes.** None of mine is left. `PROCESSES_LEFT=0`.

### Disposition and correction handoff (control plane, 2026-12-03)

The verdict is recorded as returned. `CodeReview.md` §5 keeps the ticket, the owner, the worktree, the branch and the receipt, and asks for an additive correction. No owner decision is needed for it.

| Item | Class | Disposition |
| --- | --- | --- |
| S83-01: an unexpected error in the lint exits 1 | `IMPLEMENTATION_DEFECT` | Correction on this branch, with the reviewer's smallest fix |
| S83-02: after the rename, an unreadable `owner.txt` is taken as this run's | `IMPLEMENTATION_DEFECT` | Correction on this branch, with the reviewer's smallest fix |
| S83-03: five properties of `verify` and the lint are not pinned | `EVIDENCE_DEFECT` | Correction on this branch: the reviewer's five cases in `tests/test_spec_bundle_unit.py` |
| S83-04: three doors the reference leaves open (a trailing space after `.bat`, the 8.3 name of `.git`, no `expect_exit` in the receipt) | `OUT_OF_SCOPE_HARDENING` | Carried to the next bundle revision of the reference `spec-bundle.md`. The row is appended to `REQ-20261120-044` when the ticket is approved |
| The reviewer's "write in" notes (six choices of the seat, a refused receipt build that leaves an older `RETURN.md`, and `--cache-dir` for the mypy cells) | Notes | Carried with S83-04 to the same revision of the reference |
| The seat's M1 capture lists the red test names, not pytest's own lines | Note | The correction's M1 capture keeps pytest's own lines for the new cases |
| The review request named `evidence_gate.py` as the home of the boundary grammar | Control-plane slip | The leaf (item 6) names `library/local_orchestration/document_mutation_gate.py`. The reviewer followed the leaf and said so. Nothing to change in the candidate |
| Seat token use | Control plane | The implementation seat is `WITHIN` (98.3% of the processed limit). The review seat is `OVER_PROCESSED`: 24885283 processed against 23000000; its output, 103605, is within 110000. Both go to the T18 measurements |
| Residue | Control plane | After each seat returned, the control plane looked for anything carrying its run id (`r83s1`, `R83-1`): temporary directories, the host lock, running processes. It found none, and removed the two empty scratch directories |

**The correction seat.** The owner stays the `implementation-elevated` seat in `.worktrees/83-bundle` on `cp/wave3-83-bundle` (model `claude-opus-5-5`, effort `high`; run id `r83s2`). The control plane starts it as a new agent with the same profile, and not by continuing the first one: the first agent's context holds about 316,000 tokens, and every further step would read all of it again. Its token use is a row of its own (`seat:implementation-elevated/JAS83R3c`).

**What the correction must show.**

- Additive commits on `cp/wave3-83-bundle` on top of `6c83b94e`, without reset, amend or force. Only `unreleased/skills/johnny-project-takeover/scripts/spec_bundle_lint.py`, `unreleased/skills/johnny-project-takeover/scripts/spec_bundle_runner.py` and `tests/test_spec_bundle_unit.py` change. No acceptance test, helper or data file changes by one byte.
- **S83-01.** `load_manifest` treats a `ValueError` and a `RecursionError` from `json.loads` as `MANIFEST_INVALID`. The lint's `main` maps any other unexpected error to exit 2, as the runner's does. One unit case with the reviewer's two manifests (an integer of 5001 digits; nesting 100000 deep).
- **S83-02.** In `release_lock`, a lock whose `owner.txt` is missing after the rename is not this run's, and is renamed back. One unit case.
- **S83-03.** Five unit cases: a candidate that edits the leaf's block to admit its own change is red at `verify`; a deleted file under a forbidden path; a change of mode only on a base file outside the boundary; an added entry of mode `120000`; a state cell with two digest tokens.
- **M1, extended.** The fourteen cases again at the new candidate, and one case per new unit test: the reviewer's CM01, CM02, CM03, CM11 and CM15, and the removal of each fix of S83-01 and S83-02. Each must turn its new test red. The capture keeps pytest's own lines for the new cases.
- **Cells at the new candidate.** P1, U1, T1, T2, V1, D1, L1, X1, X2, VERIFY, M1, C1 (one CI run on the new head, both jobs `success`, no checker line) and F1 under the host lock. RED and F0 stand, because the base did not change. The receipt is rebuilt by the new candidate's own `receipt` group, with a true STATEMENT that covers both rounds; then P9, then E1.

**The next review** is the correction review of closure revision03: the second and last review of this closure revision (`CodeReview.md` §5; rule B applies). It looks for new defects only in the diff from `6c83b94e` to the new candidate.
