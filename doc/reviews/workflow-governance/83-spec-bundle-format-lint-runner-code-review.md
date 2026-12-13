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

## The correction, as returned (control plane, 2026-12-03)

The correction seat (`seat:implementation-elevated/JAS83R3c`, run id `r83s2`) returned `COMPLETED` with one additive commit, `89f21d479d8fd89efb4ef2dda5f8acd5b1786621`, on `cp/wave3-83-bundle`. Before the correction review was requested the control plane checked, by its own commands:

| Check | Result |
| --- | --- |
| P9 on the receipt as returned | `receipt defects: 0` |
| E1 (after the `USAGE` cell was appended) | `cells=15 defects=0` |
| `git diff --name-status 6c83b94e 89f21d47` | the lint, the runner and `tests/test_spec_bundle_unit.py` only; 188 insertions, 4 deletions |
| D1 against the base | the leaf's ten lines and `A tests/test_spec_bundle_unit.py`, as in the first round |
| X1, X2 (the control plane's own script) | the seven installed files equal the bundle byte for byte; `.gitattributes` is the base with the one edit |
| Commit | author and committer `Johnny Liu <johnny.liu365@gmail.com>`; trailer `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`; `6c83b94e` is an ancestor |
| CI run 47049067326 on the candidate | `test (linux)` and `test (windows)` both `success`; no checker line in either log |
| Publication | `refs/heads/publication-0.5.0` unchanged at `e08e82d3373547a5448040638fb22b1810dc9cf3` |
| Residue of `r83s2` | none: no directory, lock or process |

The review request labelled the review before it was sent: correction review of closure revision03, the second and last review of this closure revision, scope `6c83b94e..89f21d47`. It was a new agent with the `ticket-review` profile (run id `R83-2`), for the reason given for the correction seat above. The section below is that seat's `SECTION2.md`, copied unchanged except for one added row in its token table. Its captures stay in `.worktrees/83-bundle-review-out/` and are not tracked.

## Correction review of closure revision03 (code review round 2), independent `ticket-review` seat R83-2

- **Ticket:** `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, revision03, strict tier. Base `72aca4a1f0001ceb9d415c6cf4dca949d7673914`. Frozen bundle `doc/handoffs/2026/workflow-governance/bundle/83-1/` on `origin/cp/wave3`; I re-hashed `manifest.json`: `706b6d10f0219b9d44813c21851feee66656bc15120e6990de31255092339c23`, equal to the state row.
- **Candidate:** `89f21d479d8fd89efb4ef2dda5f8acd5b1786621` on `origin/cp/wave3-83-bundle`. One additive commit on top of `6c83b94e`; `6c83b94e` is its parent and an ancestor (no rewrite).
- **Label:** correction review, second and last of closure revision03 (`CodeReview.md` §5; rule B applies).
- **Reviewer:** `ticket-review` seat, run id `R83-2`, model `claude-opus-5-5`, effort high. Worktree `.worktrees/83-bundle-review`, detached at the candidate.
- **Scope:** new defects were looked for only in `git diff 6c83b94e 89f21d47`. The initial review of code this diff cannot affect is not repeated.
- **Receipt reviewed:** `.worktrees/83-bundle-out/RETURN.md` and `RETURN.as-returned.md` (they differ only by the appended `USAGE` cell, 12 lines, 371 bytes), `STATEMENT.txt` (`items: 62`), and the captures beside them. The first round's copies in `.worktrees/83-bundle-out-round1/` for comparison.
- **Rules read:** `CodeReview.md` §4 and §5 in full; `skills/johnny-project-takeover/references/review-checks.md` (dimensions, categories, reviewer counter-mutation 1 to 5); the leaf's boundary block, 禁止修改, "Not in this ticket" and 完成定義與證據; the reference `unreleased/skills/johnny-project-takeover/references/spec-bundle.md`: the opening (exit codes), section 4 (`MANIFEST_INVALID`, `STATE_DIGEST`, exit 3), 5.1 (captures and escapes), 5.5 (the lock), 5.6 (`verify`); the initial review and its "Disposition and correction handoff" on `origin/cp/wave3`; for form only, "## Revision03 correction review" of the ticket 79 record.
- **Captures** are in `.worktrees/83-bundle-review-out/`, each named `R83-2_*`, each script beside its capture:

  | capture | script | what |
  | --- | --- | --- |
  | `R83-2_X1.txt` | `R83-2_x1.py` (R83-1's, candidate changed, three commits) | digests; X1 and X2 from Git objects; D1 against the leaf; each change judged by the gate's own code; author, committer, trailer, order of the three commits |
  | `R83-2_PROBE.txt` | `R83-2_probe.py` | S83-01: PR1 and PR2 (R83-1's) and PR5 to PR15 (mine) on the lint; G1 to G4 on the new guard in `main`; RN1 the runner on PR1 |
  | `R83-2_CM.txt`, `R83-2_RUN.txt` | `R83-2_cm.py`, `R83-2_run.sh` | counter-mutations CM01, CM02, CM03, CM06, CM11, CM15 (R83-1's, unchanged), CM06b, CM16 to CM19 (mine), unfiltered; then P1, U1, T1, T2, collect-only; host lock |
  | `R83-2_CM2.txt`, `R83-2_RUN2.txt` | `R83-2_cm.py`, `R83-2_run2.sh` | CM20: the removal of the S83-02 fix (the seat's M1 case 22, rerun); host lock |
  | `R83-2_P1.txt`, `R83-2_U1.txt`, `R83-2_T1.txt`, `R83-2_T2.txt`, `R83-2_COLLECT.txt` | `R83-2_run.sh` | the manifest's `argv` in my worktree |
  | `R83-2_E1.txt` | `R83-2_e1.sh` | V1 with the publication refs before and after; L1; VERIFY; P9; E1 on both copies; the receipt rebuilt by the candidate's `receipt` group; USAGE |
  | `R83-2_RAWBLOCKS.txt` | `R83-2_rawblocks.py` | each receipt raw block against its capture (5.1); STATEMENT section against `STATEMENT.txt`; CR census |
  | `R83-2_ci_144056075528.log`, `R83-2_ci_144056075822.log` | `gh run view --job --log` | the two job logs of CI run 47049067326 |
  | `R83-2_MERGE.txt` | `git merge-tree --write-tree` | mergeability into `origin/cp/wave3`, overlap |

**Verdict: `APPROVED`.** S83-01, S83-02 and S83-03 are closed. The diff brings no new defect. S83-04 stays carried to the next bundle revision of the reference.

### Closure of the initial findings

| id | class | status | evidence |
| --- | --- | --- | --- |
| S83-01 | `IMPLEMENTATION_DEFECT` | CLOSED | **Code.** `load_manifest` now turns a `ValueError` or `RecursionError` from `json.loads` into `ManifestInvalid`. `main` maps any other `Exception` to `traceback.print_exc()` and exit 2.<br>**PR1** (5001 digits) and **PR2** (nesting 100000): each exit 1, two lines, `MANIFEST_INVALID manifest.json: not JSON the standard library can read (ValueError: ...)` or `(RecursionError: ...)`, then `LINT FAIL (1)`, no traceback. That is what section 4 asks: a manifest the standard library cannot read is a defect of the bundle, exit 1. **RN1:** the runner on PR1 prints `LINT exit=1` and exits 1.<br>**The guard** comes after `except UsageError`, so a usage error stays 3 (G1, exit 3). It catches `Exception` only: `SystemExit(5)` exits 5 (G2), `KeyboardInterrupt` is not swallowed (G3, exit 3221225786 with its traceback). An `OSError` is exit 2 (G4). It cannot turn a red into 2: `lint` prints its lines only after the whole check, and `return 1` follows the print, so the guard sees only errors that stop the check before any verdict.<br>**`except ManifestInvalid: raise`** is needed because `ManifestInvalid` subclasses `ValueError` (`spec_bundle_lint.py:103`); without it, a hook's reason (repeated key, non-finite constant) would be re-wrapped by the new `ValueError` clause. It stands after `JSONDecodeError` and before the `ValueError` clause, which is the right order. Without it the code stays `MANIFEST_INVALID` and the exit stays 1; only the detail text changes (CM16).<br>**My odd manifests:** invalid UTF-8 (PR5), a lone surrogate as a key (PR6) and as a bundle path (PR7), `1e400` (PR8, read as infinity: `WRONG_TYPE`), a float of 5000 digits (PR9), a repeated key (PR10, and nested 50 deep, PR15), `NaN` (PR11), `-Infinity` (PR12), nesting 990 inside `cells` (PR13), an integer of 4300 digits (PR14): each exit 1 with a `LINT FAIL (n)` line, no traceback, the right code. |
| S83-02 | `IMPLEMENTATION_DEFECT` | CLOSED | **Code.** In `release_lock`, after the rename, `FileNotFoundError` on `moved/owner.txt` gives `still_ours = False`, and the directory is renamed back to the lock path (`spec_bundle_runner.py:605-617`). Nothing is removed in that case.<br>**If the rename back fails** (`except OSError: pass`), the directory stays under the unique name `jas-fullsuite.lock.<run-id>-released-<pid>-<ns>`, and the function returns `True`. Nothing is removed. This is the rule the reference gives a stale lock in 5.5 item 2 ("leaves it under the unique name when that path has been taken again").<br>**Other `OSError` branches:** the read before the rename retries; a rename failure retries; `FileNotFoundError` on the rename returns `True`. Only one branch still removes after the rename without reading the owner: a read error other than `FileNotFoundError` (`except OSError: still_ours = True`). See the notes: it does not break 5.5 item 4, and the seat's STATEMENT states it.<br>**The unit test** loads the runner in a child interpreter and patches `os.rename`, so that the directory moved to a `-released-` name loses `owner.txt`. It asserts `True`, that the lock root holds only `jas-fullsuite.lock`, and that this holds no file. **CM20** (my rerun of the seat's M1 case 22, the two lines removed): `test_a_lock_without_its_owner_file_after_the_rename_is_given_back` red, `assert [] == ['jas-fullsuite.lock']` (the lock was removed). **CM18** (mine: the "not ours" branch returns without renaming back): the same test red, `'jas-fullsuite.lock.t83-released-...' != 'jas-fullsuite.lock'`. |
| S83-03 | `EVIDENCE_DEFECT` | CLOSED | R83-1's mutations, unchanged, on a disposable clone of the candidate, the four test files run whole, no `-x`, output read unfiltered (`R83-2_CM.txt`). Each is now red, `1 failed, 149 passed`, for the intended reason:<br>- CM01 → `test_verify_reads_the_boundary_at_the_base_not_at_the_candidate` (`VERIFY exit=0`, `assert 0 == 1`);<br>- CM02 → `test_verify_refuses_a_deleted_file_under_a_forbidden_path` (same form);<br>- CM03 → `test_verify_refuses_a_change_of_mode_only_outside_the_boundary` (same form);<br>- CM11 → `test_the_state_cell_holds_exactly_one_digest` (`AssertionError: LINT PASS`);<br>- CM15 → `test_verify_refuses_an_added_symbolic_link_inside_the_boundary` (`VERIFY exit=0`).<br>After each: restored byte for byte `True`, porcelain (with ignored files) 0. |
| S83-04 | `OUT_OF_SCOPE_HARDENING` | CARRIED | To the next bundle revision of the reference, with the "write in" notes, as the disposition says. The diff does not touch V7, V1 or the receipt form. |

### New findings in `6c83b94e..89f21d47`

No finding.

The diff does three things:
- the lint: two `except` clauses in `load_manifest`, a guard in `main`, and the docstring line for exit 2;
- the runner: two lines in `release_lock`;
- the unit file: nine cases and three helpers.

Each was read in full and probed (above). My own counter-mutations against the new code: CM17, CM18 and CM19 are red; CM16 is green and is acceptable (see the notes).

### Notes that are not findings

- **The remaining `except OSError: still_ours = True` after the rename.** Reference 5.5 item 4 makes the check on `owner.txt` before the rename, and the code does that check exactly (`owner != run_id`). The read after the rename is an extra guard. `FileNotFoundError` is real evidence that the directory changed, and that case is now given back. Any other read error is not evidence of another owner.
  - On Windows a directory with an open file in it does not rename, so the rename fails and the loop retries.
  - On other hosts an owner write still in progress reads as a short line that does not name this run, so the lock is given back.
  - The initial review's smallest fix kept this branch, and the seat's STATEMENT says so. Not a finding.
- **CM06 as R83-1 wrote it (first read by prefix) stays green, as the seat says** (`150 passed`). The exact read after the rename finds `t830`, not `t83`, and gives the lock back. So the end state is masked.
  - "Harmless" is slightly too strong. Under that mutation, the lock of a run whose id extends this one's would be moved away and back, and for that moment the lock path is free. That can only happen after this run's own lock went stale and was taken over.
  - The property the reference states (release only when `owner.txt` still names the run) holds under it.
  - CM06b (both reads by prefix, the seat's M1 case 23) is red: `test_a_run_id_that_only_starts_with_this_one_is_not_this_run`, `FileNotFoundError` on `owner.txt`. The production choke point, the read that decides removal, is pinned. The initial review already accepted CM06 as a note.
- **CM16 (no `except ManifestInvalid: raise`) stays green** (`150 passed`). The hook's `ManifestInvalid` is then caught by the `ValueError` clause and wrapped as `not JSON the standard library can read (ManifestInvalid: the key ... is given twice ...)`. The code stays `MANIFEST_INVALID`, the count and exit stay `LINT FAIL (1)` and 1.
  - Section 4 fixes the code and the line form `<CODE> <where>: <detail>`, not the detail text.
  - So no gate decision can change, and nothing is let through that should be refused. Review-checks rule 2 is answered here: the property not pinned is wording only.
- **CM17** (a `RecursionError` no longer caught) → `test_a_manifest_the_standard_library_cannot_read_is_manifest_invalid` red, `assert 2 == 1`, `RecursionError` traceback. So both manifests of that case are checked, not only the first.
- **CM19** (the guard moved before the usage handler) → `tests/test_spec_bundle_lint.py::test_usage_errors_exit_3` and `test_a_lint_usage_error_is_passed_on` red, `assert 2 == 3`. The handler order is pinned.
- **The nine new unit tests.**
  - Each asserts an exit, a line or a file state that a mutation turns red (M1 cases 15 to 23, and my CM01, CM02, CM03, CM06b, CM11, CM15, CM17 to CM20).
  - None restates or weakens an acceptance test: the four acceptance files equal the bundle byte for byte (X1).
  - Each works in `tmp_path`. The child interpreter runs with `-I -X utf8` and sets `sys.dont_write_bytecode` before it loads the script. After my U1 run, `find unreleased -name __pycache__` printed 0, and porcelain (with ignored files) was 0.
- **`verify_lines` asserts exit 1 before it reads `VERIFY.txt`.** A mutation that only changes a line still turns the case red, by the line assertion that follows.
- **Host test processes.** At my first lock acquisition, one other test process (not mine) was running on the host, and one after. The second run's count of 5 at its start included my own first run, which still held the lock; that run waited 890 s for it.

### Per-check table

| # | Check | Result | Evidence |
| --- | --- | --- | --- |
| 1 | Scope of the correction | PASS | `git diff --name-status 6c83b94e 89f21d47`: `M` for the lint, the runner and `tests/test_spec_bundle_unit.py` only. `6c83b94e` is the parent; chain `89f21d47` → `6c83b94e` → `68324b19` → `72aca4a1`. Author and committer `Johnny Liu <johnny.liu365@gmail.com>` on all three; last line `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. `72aca4a1..89f21d47` is the leaf's D1 list plus `A tests/test_spec_bundle_unit.py`. X1: the four `tests` and three `data` entries equal the bundle files byte for byte. X2: `.gitattributes` is the base with the one edit (old text once). Leaf, dispatch and bundle not changed. Every change `OK` by the gate's own `evaluate_change`. `R83-2_X1.txt`: 51 `[ok]`, `ALL OK`. |
| 2 | S83-01 | CLOSED | See the closure table; `R83-2_PROBE.txt`. |
| 3 | S83-02 | CLOSED | See the closure table; CM18, CM20 (`R83-2_CM.txt`, `R83-2_CM2.txt`). |
| 4 | S83-03, CM06 | CLOSED | CM01, CM02, CM03, CM11, CM15 red; CM06 green (masked, see notes); CM06b red. All restored byte for byte, porcelain 0. |
| 5 | Nine new unit tests; own counter-mutations | PASS | Read in full. My CM16 to CM20: CM17, CM18, CM19, CM20 red; CM16 green and acceptable (notes). No `__pycache__` beside the scripts after U1. |
| 6 | P0 strong types | PASS | Diff adds `hashlib`, `subprocess`, `sys`, `traceback` (standard library); 0 lines with `Any`, `type: ignore` or `cast(`. T1 `Success: no issues found in 6 source files`, T2 `... in 1 source file`, exit 0, mypy 2.3.0, manifest `argv`, `MYPY_CACHE_DIR` under `.worktrees/83-bundle-review-scratch/R83-2-mypycache`, removed. |
| 7 | P1, U1, collect | PASS | Under the host lock `C:/Temp/claude/jas-fullsuite.lock`, owner `R83-2`, acquired 15:16:24 with no wait, released 15:37:20 by rename to a unique name after checking the owner. P1 `438 passed, 825 subtests passed`, exit 0. U1 `21 passed`, exit 0. `--collect-only` at the candidate: `3217 tests collected`. F1 read from the capture: `1 failed, 3209 passed, 7 skipped` (3217 = 3067 + 129 + 21), failure set `tests/test_atomic_conditional_replace_capability.py::test_acr2_linux_requires_an_actual_linux_kernel_and_backend`, the same one test as F0. Full suite not rerun. |
| 8 | M1 | PASS | `M1.txt` read unfiltered: 23 cases, each names the test it turned red, each `restored byte for byte: True`, clean; cases 15 to 23 keep pytest's own lines; last line `M1 cases=23 not_red_or_not_restored=0`, `exit=0`. Cases 1 to 14 list the failed names and pytest's count line, which the disposition allowed. I reran case 22 (CM20) and the CM06 pair; mine agree. |
| 9 | V1, L1, VERIFY | PASS | V1 `verified e08e82d3373547a5448040638fb22b1810dc9cf3`, exit 0. The 11 publication refs are unchanged before and after (the local `publication-0.5.0` at `e08e82d3`). L1 `LINT PASS`, exit 0, reading the bundle and the leaf in the main checkout through `../../`. `verify --candidate 89f21d47…` exit 0; its `VERIFY.txt` equals the seat's, every line `OK`. `R83-2_E1.txt`. |
| 10 | CI | PASS | Run 47049067326: `headSha` the candidate, `conclusion: success`. `test (linux)` 144056075528 `success` (4 failed, the registered Linux rows, 3150 passed, 65 skipped). `test (windows)` 144056075822 `success` (1 failed, 3213 passed, 3 skipped). Each job log has 0 lines of `UNREGISTERED_FAILURE`, `REGISTERED_NOW_PASSING` and `REGISTERED_NOT_FAILING`. |
| 11 | P9, E1, raw blocks, STATEMENT | PASS | P9 on `RETURN.as-returned.md`: `receipt defects: 0`, exit 0. E1 on both copies: `cells=15 defects=0`, exit 0. Every raw block equals its capture as written (no line needed the 5.1 escapes); the STATEMENT section equals `STATEMENT.txt`; CR 0 in both copies. The candidate's `receipt` group, rerun from copies of the captures with the seat's three tools and `STATEMENT.txt`, rebuilds `RETURN.as-returned.md` byte for byte. `RED.txt` and `F0.txt` equal the first round's. STATEMENT: see below. |
| 12 | USAGE | Recorded | See "Seat token use". |
| 13 | Mergeability | PASS | `git merge-tree --write-tree origin/cp/wave3 89f21d47`: exit 0, tree `33e4c1475d812a8641b27aaa2b3daefde8d57f11`, no conflict. The three control-plane commits since the base (`76870e44`, `dfe7653f`, `a92a4413`) touch eight paths under `doc/` and `modules/`. None of them is in the candidate's diff. |
| 14 | "Not in this ticket" | PASS | The correction touches none of the listed items. No red step, no mutation patches, no ownership, no CI lint, no change to `dispatch_lint.py`, the template or anything published. S83-04 is not attempted in code. |

**STATEMENT, both rounds.** I compared it with the first round's statement and with the captures, and it is true for both rounds.
- Commits, F0 and F1 sets, counts (3067, 3217), U1 21, the C1 numbers, and the 23 M1 cases all match the captures. `items: 62` equals its 62 bullet lines.
- The first round's notes are carried as "First round, kept". The changed sentence on the lint exit ("any other non-zero lint exit but 1 gives exit 2, now including the lint's own exit 2") is true (RN1, G4).
- It states that `release_lock` still takes a non-`FileNotFoundError` read error as this run's.

**The seat's disclosures.**
- **The runner's `--scratch` was `r83s2-run`.** Sound. The runner refuses a scratch directory that holds an entry starting with the run id (5.5), and the seat's own files there carried `r83s2`. No cell of this round runs in `base_clone`, so no clone was made.
- **mypy got its cache through `MYPY_CACHE_DIR`.** Sound. The manifest's `argv` has no `--cache-dir`. The environment kept the cells' `argv` as frozen and wrote nothing in the worktree. I did the same.
- **The first round's `.mypy_cache` is left in `.worktrees/83-bundle`.** True: that worktree is at the candidate and its only ignored entry is `.mypy_cache/`. It carries no run id, so leaving it follows the residue rule. The reference revision that carries the "`--cache-dir` for the mypy cells" note will remove the cause.

```review-verdict
candidate: 89f21d479d8fd89efb4ef2dda5f8acd5b1786621
verdict: APPROVED
round: correction
closure_revision: revision03
reviewer: ticket-review seat R83-2 (claude-opus-5-5)
reviewed_at: 2026-12-03
```

```rework-record
candidate: 89f21d479d8fd89efb4ef2dda5f8acd5b1786621
round: 2
kind: CORRECTION
verdict: APPROVED
causes:
```

### Seat token use (runbook `dispatch-model-profile.md`)

| Seat | Model | Effort | input | cache write | cache read | output | processed | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `seat:implementation-elevated/JAS83R3c` | claude-opus-5-5 | high | 212 | 225749 | 20185095 | 68919 | 20411056 | `WITHIN` |
| `seat:ticket-review/R83-2` (added by the control plane after the review returned) | claude-opus-5-5 | high | 168 | 191357 | 12715252 | 68445 | 12906777 | `WITHIN` |

`usage_report.py --expectation doc/handoffs/2026/workflow-governance/usage-expectation.json` on `RETURN.md` prints `seat:implementation-elevated/JAS83R3c implementation-elevated model=claude-opus-5-5 effort=high output=68919 processed=20411056 WITHIN` and exits 0 (`R83-2_E1.txt`). Against the `implementation-elevated` limits (130000 output, 24000000 processed): 53.0% and 85.0%. The model and effort match the profile. The control plane adds this seat's own row.

### Not done here, and why

- **Full suite (F1).** Not rerun, as the request says. I read F1 from the capture and confirmed the count with one `--collect-only` (check 7).
- **RED and F0.** Not rerun: the base did not change, and both captures equal the first round's byte for byte.
- **The seat's M1 cases 1 to 21.** Not rerun one by one. Rule 1 asks for my own doors. I reran case 22 (CM20) and the CM06 pair, and ran CM16 to CM19 of my own.
- **The initial review's other checks** (code outside the diff, PR3 and PR4, the gate probes): not repeated. The diff cannot affect them.

### Residue

- **My slip, repaired.** My copy of R83-1's X1 script ran with `-I`, which ignores `PYTHONDONTWRITEBYTECODE`. Its import of the gate's module wrote four `.pyc` files under `library/__pycache__/` and `library/local_orchestration/__pycache__/` in my review worktree. Their birth times (15:13:20) fall in my run, after my first X1 call. I removed both directories at 15:14. The script now sets `sys.dont_write_bytecode` before the import, and I reran it. From then on, `git status --porcelain --ignored` in the worktree was 0 after every run, and it is 0 now (HEAD `89f21d47`).
- **Removed:** the clones `.worktrees/83-bundle-review-scratch/R83-2-cm` and `R83-2-cm2`; `R83-2-probe`; `R83-2-verify-out`; `R83-2-rebuild`; the mypy cache `R83-2-mypycache`; two temporary ref lists; the host lock of `R83-2`, released twice by rename to `jas-fullsuite.lock.R83-2-released-<time>` after checking the owner, then removed. No `jas-fullsuite.lock` entry is left in `C:/Temp/claude`.
- **Left:** my scripts and captures `R83-2_*` in `.worktrees/83-bundle-review-out/`, and this file. The scratch directory `.worktrees/83-bundle-review-scratch` is empty and carries no run id, so I left it. pytest's own numbered temporary directories under the user temp folder carry no run id; pytest prunes them itself.
- **Processes:** none of mine is left (no process command line carries `R83-2`).

### Disposition after the correction review (control plane, 2026-12-03)

The verdict is recorded as returned: `APPROVED`, with no new finding. No `convergence-disposition` block applies, because the verdict carries no `CONVERGENCE_REVIEW_REQUIRED` (`CodeReview.md` §5).

| Item | Class | Disposition |
| --- | --- | --- |
| S83-01, S83-02 | `IMPLEMENTATION_DEFECT` | Closed by `89f21d47` (correction review, closure table) |
| S83-03 | `EVIDENCE_DEFECT` | Closed by `89f21d47`: nine unit cases, each turned red by its counter-mutation |
| S83-04: a trailing space after `.bat`, the 8.3 name of `.git`, no `expect_exit` in the receipt | `OUT_OF_SCOPE_HARDENING` | Carried to the next bundle revision of the reference `spec-bundle.md` (`REQ-20261120-044`, "Carried from wave 3", row "ticket 83 code review (S83-04)") |
| The "write in" notes of R83-1, and R83-2's note on the read error after the rename that is not `FileNotFoundError` | Notes | Carried to the same revision of the reference (`REQ-20261120-044`, row "ticket 83 code review (notes)") |
| CM16 stays green (the wording of a `MANIFEST_INVALID` detail is not pinned) | Note | Accepted as the reviewer gives it: no gate decision can change |
| The review seat wrote four `.pyc` files in its review worktree and removed them within a minute | Review-seat slip, repaired | The worktree is clean (the control plane read `git status --porcelain --ignored`: empty, HEAD `89f21d47`). From the next review request on, a script a seat runs with `-I` sets `sys.dont_write_bytecode`, because `-I` ignores `PYTHONDONTWRITEBYTECODE` |
| Seat token use, correction round | Control plane | Both seats are `WITHIN`: the correction seat 20411056 processed and 68919 output; the correction review 12906777 processed and 68445 output. The whole ticket: drafting about 38.6 million processed tokens, the rule-only review about 26.3 million, the implementation 23.6 million, the initial review 24.9 million (`OVER_PROCESSED`), the correction 20.4 million, the correction review 12.9 million; about 146.6 million in all. These go to the T18 measurements |
| Why the initial review was over its expectation | Control plane | Measured from the host transcript: 108 calls, an average context of about 230,000 tokens, from 54,405 at the first call to 320,583 at the last, and 124,887 by the eleventh call, because the review request had the two scripts, the reference and the leaf read in full before the mechanical checks; three files were read twice (about 46,000 characters). The correction review, scoped to the diff, made 83 calls at an average of about 155,000 tokens. The owner decided on 2026-12-03 to make the two remedies dispatch rules (`REQ-20261120-044`, T19 levers (7) and (8)) |
| Residue | Control plane | After each seat returned, the control plane looked for anything carrying its run id (`r83s2`, `R83-2`): temporary directories, the host lock, running processes. It found none, and removed the two empty scratch directories. The first round's `.mypy_cache` in `.worktrees/83-bundle` carries no run id and is ignored by git; it stays until the worktree is removed |

Ticket 83 is `REVIEW_APPROVED` at `89f21d479d8fd89efb4ef2dda5f8acd5b1786621`.

## The reopened ticket: code review of closure revision06 (control plane, 2026-12-11)

The section below is the independent review seat's `SECTION.md`, copied unchanged except for two things. One row is added to its token table: the review seat's own usage, which the seat could not know. In its `rework-record` block, `round: 1` is written `round: 3`: that line is this record's own counter (`CodeReview.md` §3), and the record already holds the two rounds of revision03. The review is round 1 of closure revision06 for the count of `CodeReview.md` §5, as the section's label says. The seat's captures stay in `.worktrees/83-reopen-review-out/` and are not tracked.

Before the review, the control plane checked the return by its own commands: the ten bundle files equal the candidate's files and the manifest's digest is the dispatched one; P9 gives `receipt defects: 0`; E1 gives `cells=35 defects=0`; CI run 48731162658 is on the candidate, with both jobs `success`; the host lock was absent. It appended the seat's `USAGE` cell to `RETURN.md` and kept the receipt as returned beside it (`RETURN.as-returned.md`).

## Initial review of closure revision06 (the reopened ticket, code review round 1), independent `ticket-review` seat R83-3

- **Ticket:** `modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md`, revision06, a reopened ticket (`ticket-ownership.md` section 5). In my worktree the leaf has the state row of the base. On `origin/cp/wave3` (`d7df02ce`) the state row names the manifest's digest. Process tier: strict.
- **Bundle:** `doc/handoffs/2026/workflow-governance/bundle/83-2/` on `origin/cp/wave3`. I re-hashed `manifest.json`: sha256 `87907af63520019024d4baafc03ae7cc5dabcdaa4238985fd0f19ca560ffe060`, equal to the request, the state row and the record. Each of the ten listed files has its listed sha256. The directory holds the manifest and those ten files only. `edits` is an empty list. (`R83-3_A12.txt`)
- **Confirmation record:** `doc/handoffs/2026/workflow-governance/bundle/83-2.confirmation.json`, sha256 `079112d9e4f04e1de35fe2bba36efb415cd63bfdba818b04e9c88a1eaa369339`. Its `manifest_sha256` is the manifest's digest. Its `quote` holds a line feed written as a JSON escape.
- **Dispatch:** `doc/handoffs/2026/workflow-governance/dispatch/JAS-83-2.yaml`, sha256 `7a26e9cbc6718f3375f7aec2be8caebad737a0bdbc8fe3db099703ba2be7b87e`, re-hashed from `origin/cp/wave3`. It equals the request. No CR byte.
- **Candidate:** `6ac8a4e08bbb29247660b724d2526b18d2185e5f` on `origin/cp/wave3-83-reopen`, one commit on base `2cc96dacb7415f62068b3a13f0147c936d7fd310`.
- **Label:** initial review of closure revision06. This is CodeReview §5 round 1 of this closure revision.
- **Reviewer:** `ticket-review` seat, run id `R83-3`, model `claude-opus-5-5`, effort high. My worktree is `.worktrees/83-reopen-review`, detached at the candidate.
- **Receipt reviewed:** `.worktrees/83-reopen-out/RETURN.md` and `RETURN.as-returned.md`. They differ only by the appended `USAGE` cell (12 lines). `STATEMENT-JAS83-2.txt`, the 34 captures and the 19 patches beside them.
- **Rules read:** `CodeReview.md`; `references/review-checks.md`; the ticket leaf (boundary block, 禁止修改, Items A to G, the twelve decisions, "Not in this revision", the TDD list, the defect table, 完成定義與證據); the reference `spec-bundle.md` in full and the seat instruction; the diff of the two scripts and each changed function whole; the ticket-review record on `origin/cp/wave3` from "## Reopening, 2026-12-11" to the end; the dispatch; and, for form only, the first review section of `83-spec-bundle-format-lint-runner-code-review.md`. I found no point where the brief and a rule disagree.
- **Captures** are in `.worktrees/83-reopen-review-out/`. Each file is named `R83-3_*`, and the script that made it sits beside it:

  | capture | script | what |
  | --- | --- | --- |
  | `R83-3_A12.txt` | `R83-3_A12.py` | checks 1 and 2: digests, X1 from Git objects, D1 against the leaf's list and boundary block, commit identity, CR bytes |
  | `R83-3_RED0.txt`, `R83-3_RED0-pytest.txt` | `R83-3_red0.py` | check 3: RED0 by hand at the base, compared with `RED.txt` |
  | `R83-3_CELLS.txt`, `R83-3_{D1,L1,T1,T2,U1,P1}.txt` | `R83-3_cells.py` | check 4: the six cells with the manifest's `argv` in my worktree; collect-only of `tests` at the base and at the candidate |
  | `R83-3_C1-view.json`, `R83-3_C1-log-*.txt` | `gh run view` | check 5 |
  | `R83-3_P9E1V1.txt`, `R83-3_C6.txt`, `R83-3_REBUILT-RETURN.md` | shell lines in the capture; `R83-3_c6.py` | checks 6, 7, 8: P9, E1 on both copies, USAGE, V1; raw blocks, `expect_exit:` lines, CR census, the receipt rebuilt |
  | `R83-3_C9.txt`, `R83-3_C9b-831.txt` | `R83-3_c9.py` | check 9: merge-tree, merge in a clone, `map --check`, `gate`, lint of the three bundles, the candidate's `check` on the real record |
  | `R83-3_C11.txt` | shell lines in the capture | check 11: the seat's scratch names, the lock, refs |
  | `R83-3_P13.txt` | `R83-3_p13.py` | check 13: 51 probes of `check` and `install` |
  | `R83-3_P14.txt` | `R83-3_p14.py` | check 14: 26 probes of `red` |
  | `R83-3_P15.txt` | `R83-3_p15.py` | check 15(c): 22 patches and `mutate` on a schema 1 bundle |
  | `R83-3_MH.txt`, `R83-3_MH-M*.txt` | `R83-3_mhcm.py mh` | check 15(b): MH, three patches applied by hand |
  | `R83-3_P19.txt` | `R83-3_p19.py` | check 19: lint doors and the six names |
  | `R83-3_CM.txt`, `R83-3_CM-13B.txt`, `R83-3_CM-CM*.txt` | `R83-3_mhcm.py cm` | check 20: counter-mutations, unfiltered output of each run |
  | `R83-3_lock.py`, `R83-3_common.py` | — | the host lock and shared helpers of my scripts |

### Findings

The confirmation stop, the part the owner cares about most, holds: in 51 probes no fault and no record that breaks section 6 let `check` or `install` print `CONFIRMATION OK` or let `install` write (check 13). The findings are in how pytest's output is read and in one form of patch. S83R6-01 and S83R6-03 are `IMPLEMENTATION_DEFECT`s against the frozen reference, so the verdict is `CHANGES_REQUESTED`. S83R6-02 is a door in the reference itself, which a conforming runner cannot close alone. S83R6-04 is an `EVIDENCE_DEFECT` from counter-mutations that stayed green; it is cheap to close in the same correction, inside the boundary. None of the three touches this revision's own evidence: no node id of the bundle contains ` - `, no acceptance test prints a raw line, and none of the 19 patches renames a file.

| id | §4 class | severity | location | finding | evidence | smallest fix |
| --- | --- | --- | --- | --- | --- | --- |
| S83R6-01 | IMPLEMENTATION_DEFECT | High (the brief's rule for `red`; it needs a crafted id and a printed line in a test of the bundle) | `spec_bundle_runner.py` `named_case` (`:883-892`) and `read_outcomes` (`:895-904`); reference 5.4 ("A line ... names a case when it is a word, one space and the case's node id, alone or followed by ` - `. The outcomes of a case are the words of the lines that name it") | **`red` gives a line to the first case it names, so a listed case that fails at the base can read as `PASSED`.**<br>One summary line can name two cases: `FAILED tests/test_feature.py::test_t[x] - y] - assert False` names `test_t[x]` and `test_t[x] - y]`, each followed by ` - `. By the reference both get `FAILED`. `named_case` returns only the shorter one. In my probe `test_t[x] - y]` is in `pass_at_base`, fails at the base and prints `PASSED <its own id>`; `test_t[x]` is skipped. The skipped case takes the `FAILED`, the listed case keeps only the printed `PASSED`, and the result is `RED VALID`. Under the reference's reading the listed case has `PASSED+FAILED` and the red is invalid. The acceptance cases on whole node ids use ids that are prefixes without ` - `, so they do not reach this. | `R83-3_P14.txt`, row "prefix id: listed L=...": exit 0, `RED VALID`. | Make `named_case` return every case the line names (the whole rest, and each prefix before a ` - `), and add the word to each in `read_outcomes`. This is the reference as written. One case in `tests/test_spec_bundle_unit.py` with the two ids above. No new mechanism. |
| S83R6-02 | TICKET_DEFECT | High (the brief's rule for `mutate`; it needs a crafted id or a printed line in a test of the bundle) | reference 5.4 (the reading of outcomes) and 5.9 step 4 ("reads the outcomes of the case `<test_file>::<test>` as section 5.4 reads them"); `spec_bundle_runner.py:1136` | **The reading the reference defines can count a skipped case as failed. So `mutate` can print `MUTATION RED` for a named case that did not fail, and `red` can be valid with a skipped case.**<br>Two ways, both by the reference's own words: (1) a line names every case that is followed by ` - ` in it, so the `FAILED` line of `test_t[x] - y]` also names `test_t[x]`; `mutate` reads only the named case, so a patch after which `test_t[x]` is skipped and `test_t[x] - y]` fails gives `MUTATION RED tests/test_feature.py::test_t[x]`. (2) Any line of the output counts, captured output included: a failing test that prints `FAILED <id of a skipped case>` gives that case `FAILED`, and `red` is `RED VALID`. The reference says "A case that is skipped has no outcome, so it is not valid", and its reading defeats that sentence. The code conforms, so the fix starts in the reference. Neither way is open for this bundle (no id with ` - `, no test that prints), and MH shows the named cases failing for their own reason. | `R83-3_P15.txt` row C19: `MUTATION RED tests/test_feature.py::test_t[x]` with `test_t[x]` skipped; `R83-3_P14.txt` row "skipped case, another failing case prints FAILED <skipped id>": `RED VALID`. | In the reference (a new bundle revision, by the control plane): outcome lines are read only after the last line of pytest's `short test summary info` header, and a line is given to the longest collected node id it names. In the runner: `mutate` collects the test file first (`--collect-only -q`) so it knows the other ids. No new script or gate. |
| S83R6-03 | IMPLEMENTATION_DEFECT | Medium | `spec_bundle_runner.py` `patch_paths` (`:1067-1090`); reference 5.9 step 3 ("reads the paths the patch changes, old and new ... a patch that changes the `install_to` of an entry of `tests` ... is `MUTATION CHANGES_TEST`") | **A patch that renames an acceptance test away passes the test guard when it uses git's other header form.**<br>`git apply` takes `rename old <path>` and `rename new <path>` as well as `rename from` and `rename to`. `--numstat -z` gives only the new path, and the seat's addition reads only `rename from `. My patch C08 is the seat's own rename case (C07, refused) with the two header words changed: `CHANGES tests/moved.py` only, the patch is applied and the test file is moved. Here the named case was in the moved file, so the verdict was `NOT_RED`; a patch that moves away a file of `tests` that a named case reads at call time would be `MUTATION RED`, red for a reason the guard should have refused. The guard exists against the implementing seat, which writes the patches. | `R83-3_P15.txt` rows C07 (`CHANGES_TEST`) and C08 (`CHANGES tests/moved.py`, `NOT_RED NONE`). | Read `rename old ` as well as `rename from `. More robust and no larger: after `git apply` in the clone, take the changed paths from `git status --porcelain=v1 -z --no-renames --untracked-files=all` and refuse when one is a test, before pytest runs. One case in `tests/test_spec_bundle_unit.py`. |
| S83R6-04 | EVIDENCE_DEFECT | Medium | `tests/test_spec_bundle_unit.py` (the implementer's file); review-checks counter-mutation rule 2; CodeReview §5 rule B ("would let through a change that should be refused") | **Eight counter-mutations stayed green. The candidate does each property right (my probes), but no case pins it, and four of them are in the confirmation, red and mutate guards.**<br>- CM01: `install` writes after `CONFIRMATION MISMATCH` (only a missing record is tested for `install`).<br>- CM02: the record's digest compared on its first 8 digits.<br>- CM05: `red` counts a case in error as failed.<br>- CM08: `mutate` clones `HEAD` in place of `--candidate` (the tests' candidate is `HEAD`; the rule-only review left this open).<br>- CM13B: a schema 1 manifest with `pass_at_base` or `mutations` is passed by the lint, not refused as `UNKNOWN_KEY` (the broader CM13 was red, for another reason).<br>- CM12: `{tmp}` left when a cell misses its exit; CM17: a clone left after a fault (both fail closed at the next run, by the scratch check).<br>- CM14: the record looked for beside the bundle path without resolving links. | `R83-3_CM.txt` and `R83-3_CM-13B.txt`: each `192 passed`, the eight files run whole, output read unfiltered, restored with porcelain empty. The behaviour is right: `R83-3_P13.txt` (MISMATCH, prefix, junction), `R83-3_P14.txt` (error at setup, fault), `R83-3_P15.txt` (C01 with `HEAD` past the candidate). | Cases in `tests/test_spec_bundle_unit.py`, inside the boundary: `install` with a record of another digest and with an invalid record writes nothing; a digest equal to the manifest's in its first 63 digits is `MISMATCH`; a case in error at setup makes the red invalid; a `HEAD` one commit past the candidate that deletes the file the patch deletes, `MUTATION RED`; a schema 1 manifest with `pass_at_base` is `UNKNOWN_KEY`; `{tmp}` absent after a missed exit; the scratch directory empty after a fault in `red`. CM14 needs a link, which is not portable on Windows; leave it to a note. No new mechanism. |

### Notes that are not findings

- **The manifest read twice inside `install`.** `install` parses manifest.json in `read_manifest` and hashes it again in `confirmation_line`, two reads of the same file. A writer that changes the file between the two reads would get the entries of one manifest written under the confirmation of another. Between two commands there is no gap: `check` passed, I changed the manifest, and `install` printed `CONFIRMATION MISMATCH` and wrote nothing (`R83-3_P13.txt`, last row). The window inside one command needs a concurrent writer, which is outside the record's stated limit. Smallest fix, for a later correction: read the bytes once, hash them and parse the same bytes.
- **A record that is a link.** `confirmation_line` uses `Path.is_file()`, which follows links, so a record that is a link to a file of the right form is read. I could not make a file link on this host (`WinError 1314`, no privilege), so this row is not run. The reference says only "when no regular file is there". A later revision may say whether a link counts.
- **`source` is a form, not a fact.** A record whose `source` names a file that does not exist gives `CONFIRMATION OK` (`R83-3_P13.txt`). The reference asks only for a repository path (V1). This is as decided: the record stops a forgotten read-back, not a forged one.
- **Patches that change a `conftest.py`.** A patch that adds a root `conftest.py` raising in every test gives `MUTATION RED` (C15); one under `tests/` gives `NOT_RED ERROR` (C21). The reference refuses only paths of `tests` entries and leaves the rest to the review. A later revision should say whether a patch may touch `conftest.py`, `pytest.ini`, `pyproject.toml`, `setup.cfg` or `tox.ini`, which change every case without changing a script.
- **The other forms of patch I tried behave as the reference says** (`R83-3_P15.txt`): a patch that does not apply, `NOT_APPLIED`; a change, a deletion, a mode change, a binary change and a `rename from` of a test, `CHANGES_TEST`; a path quoted by git (`tests/test_ü.py`), with a space, or differing only by case, `CHANGES_TEST`; `./tests/...`, `NOT_APPLIED` (git refuses it); the shared helper, `CHANGES_TEST`; a script path first and a test path second in one patch, `CHANGES_TEST`; a copy of a test to a new path, allowed (the source is not changed), `NOT_RED`; a named case that is not collected, `NOT_RED NONE`; a patch after which the file cannot be collected, `NOT_RED NONE` (5.9 needs exactly `FAILED`); two mutations with byte-equal patches, each judged alone, both `RED`. `--candidate` is honoured: `HEAD` was a later commit that deletes the file the patch deletes, and the patch applied. `mutate` on a schema 1 bundle exits 3.
- **What the seat chose where the reference is silent (check 16).**
  - The source of a rename read from the patch text: safe against content lines, because every hunk line starts with a space, `+`, `-` or `\`; a line of free text before the first `diff --git` can only add a path and make the guard stricter. A copy needs no reading, because its source is not changed. It misses `rename old` (S83R6-03). Write in: the reference's "old and new (`--numstat -z`)" is wrong for renames, since `--numstat` gives only the new path.
  - Seven unit cases added and one updated in `tests/test_spec_bundle_unit.py`, as decision 5 foresaw: consistent.
  - CHECK and INSTALL by a script of the seat: the captures have the form of 5.1, X1 shows the installed bytes, and the candidate's own `check` on the real record printed the four lines (check 9c). Consistent.
  - A read-only query of a git setting in a clone of its own: harmless; recorded by the seat as a departure from its instruction.
  - Five scratch entries left without the run id: they break the seat instruction's `scratch_names` ("every entry you make yourself in scratch carries run_id last in its name"). A process slip, not a defect of the code. The control plane may remove them.
- **Lock renewal (check 17, a question of fact).** The runner does not renew the lock's time while a cell runs: nothing touches owner.txt between `try_take` and `release_lock`. A lock held longer than 2700 seconds is stale for every other run (5.5 item 2). F0 held it 70 minutes, so another run could have broken it after 45 minutes and started its own full suite beside F0. F0's result (the one known host failure) does not suggest that happened, but the capture cannot show it. This is as the reference states, not a change of this revision.
- **A leading `-`.** V1 does not refuse a path segment that starts with `-`, and `red` and `mutate` pass test files to pytest without `--`. A test whose `install_to` starts with `-` would be read as an option. Every such path I worked through ends in a pytest usage error or an uncollected file, so `red` is invalid and `mutate` is `NOT_RED`: it fails closed. The `test` value never reaches an argument list; it is only compared with node ids. A later revision may refuse a leading `-` in V1.
- **A refused receipt by usage error or lint.** When `receipt` exits 3 (no `--tool`, an unreadable statement) or stops at the lint, an older RETURN.md stays. The reference's sentence follows the exit-1 refusals, so I read it as covering only those. A later revision may say so.
- **Short names.** `GIT~10`, `x~1.txt` and `a~b` pass V1, as the reference's pattern says; `A~1`, `~1` and `GIT~1` are refused. No ordinary name I tried was refused falsely.
- **My P1 rerun has one failure that is mine.** `tests/test_tracked_path_length.py::FixtureTreeTests::test_a_directory_with_no_git_entry_anywhere_is_the_only_skip` failed because I pointed `TMP` and `TEMP` at my scratch directory, which lies inside the repository, and the test needs a temporary directory outside any git tree. The seat's P1 passed it, and both CI jobs ran the whole suite with no unregistered failure. The other 609 cases passed.
- **P9.txt has CR LF line ends** (37 CR bytes). P9 is not a cell of the receipt, so the receipt and its checkers are not affected.
- **The base's own `conftest.py` decides.** A `conftest.py` at the base can relabel or deselect cases for both pytest commands. That is the repository's own code, outside the runner's reach.

### Per-check table

| # | check | result | evidence |
| --- | --- | --- | --- |
| 1 | D1 and boundary | PASS | 13 lines: the leaf's 12 plus `M tests/test_spec_bundle_unit.py`. Every path is a `modify` or `create` entry of the block; none is under a `forbid` entry. Author and committer `Johnny Liu <johnny.liu365@gmail.com>`, one parent (the base), the dispatch's subject, last line `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>` (the dispatch names `claude-sonnet-5-5`). No CR byte in a changed file. (`R83-3_A12.txt`) |
| 2 | X1, frozen bytes | PASS | My script compared Git blobs: each of the 8 `tests` and 2 `data` entries at its `install_to` in the candidate equals the bundle file, and each sha256 is the manifest's. `edits` is `[]`. |
| 3 | RED0 by hand | PASS | Disposable clone at the base, the 8 test files installed: collection exit 0, 164 cases; `pytest -q -rA -p no:cacheprovider`: `70 failed, 94 passed`; the `PASSED` set equals `pass_at_base`, the `FAILED` set is every other case; no `ERROR`, `SKIPPED`, `XFAIL` or `XPASS` line. The sets equal those of `RED.txt`, which ends `RED VALID`, `exit=0`. (`R83-3_RED0.txt`) |
| 4 | Cells rerun | PASS, with one failure of my own making | D1, L1 (`LINT PASS`), T1 (13 files), T2 (1 file), U1 (`28 passed`) exit 0 as the seat's. P1: `1 failed, 609 passed`; the failure is caused by my `TMP` setting (see Notes). F0 and F1 from the captures: the same one failure (`test_atomic_conditional_replace_capability.py::test_acr2_linux_requires_an_actual_linux_kernel_and_backend`); 3360 and 3460 passed. Collect-only of `tests`: 3368 at the base, 3468 at the candidate, 101 added and 1 removed (`schema-2`, renamed `schema-3`). The 100 more are the 93 acceptance cases that are new (164 less the 71 of revision03's lint file) and 7 new unit cases. (`R83-3_CELLS.txt`) |
| 5 | CI | PASS | Run 48731162658: head the candidate, conclusion success, `test (windows)` and `test (linux)` success; each log has one `OWNERSHIP PASS` in the step "Ownership gate of ticket 84" and 0 lines of `UNREGISTERED_FAILURE`, `REGISTERED_NOW_PASSING`, `REGISTERED_NOT_FAILING`. Matches `C1.txt`. |
| 6 | P9 and E1 | PASS | P9 on `RETURN.as-returned.md`: `receipt defects: 0`. E1: `cells=35 defects=0` on both copies, exit 0. Each of the 35 raw blocks equals its capture byte for byte; each run cell's `exit:` equals the capture's `exit=` lines; each `expect_exit:` is the manifest's value (`null` for F0, F1 and the extra cells, `0` for the steps and the mutations). No CR byte in the receipt or its captures. The receipt rebuilt by the candidate's `receipt` from copies of the same captures, statement, tools and extra cells equals `RETURN.as-returned.md` byte for byte (337732 bytes). (`R83-3_P9E1V1.txt`, `R83-3_C6.txt`) |
| 7 | USAGE | RECORDED | `seat:implementation-standard/JAS83-2 ... output=119359 processed=53488973 OVER_PROCESSED`, exit 1. See "Seat token use". |
| 8 | V1 | PASS | `verified e08e82d3373547a5448040638fb22b1810dc9cf3`; `refs/heads/publication-0.5.0` and `origin/publication-0.5.0` at `e08e82d3`; no changed path under `skills/`, `.claude-plugin/`, `commands/`, `hooks/` or `template/`. |
| 9 | Mergeability and the real record | PASS | (a) `merge-tree --write-tree` exit 0. The control plane's commits since the base touch 8 paths (the leaf, the bundle manifest, the record, the dispatch, the ticket-review record, the REQ file, the work log, the ticket index); none is in the candidate's diff. In a clone of `d7df02ce`, the `--no-ff` merge is clean, `map --check` prints `MAP OK 278` (exit 0), and `gate --base d7df02ce --candidate <merge>` prints `OWNERSHIP PASS` (exit 0). (b) In the merged tree the candidate's lint gives `LINT PASS` for `83-2` with `--ticket` the leaf, and for `84-1` with its leaf. `83-1` with today's leaf gives `STATE_DIGEST` (the state row now names `83-2`), and `LINT PASS` with its own leaf of revision03 (`50b8dacf`). (c) The candidate's `check` at the base on branch `cp/wave3-83-reopen`, on a copy of `83-2` with the real record: `HEAD OK`, `BRANCH OK cp/wave3-83-reopen`, `STATUS CLEAN`, `CONFIRMATION OK 87907af6…`, exit 0. Record removed: `CONFIRMATION MISSING <path>`, exit 1. One hex digit changed: `CONFIRMATION MISMATCH 97907af6… manifest=87907af6…`, exit 1. (`R83-3_C9.txt`) |
| 10 | "Not in this revision" | PASS | D1 is exact, so `evidence_gate.py`, the frozen checker, `ticket_ownership.py` and its tests, `dispatch_lint.py`, `tests/test_spec_bundle_runner.py`, `tests/test_spec_bundle_boundary_parity.py` and every published path are untouched. No read-back generator, no change under `ci/` or `.github/`. |
| 11 | Residue and refs | PASS, with a note | `.worktrees/83-reopen-scratch/` holds exactly the five named entries, none with `JAS83-2`. The seat's lock is absent (the only lock I saw was my own). `cp/wave3-83-reopen` points at the candidate locally and on the remote; `refs/remotes/origin/cp/wave3-83-reopen` is its tracking ref; no other ref points at it. (`R83-3_C11.txt`) |
| 12 | Scripts against the contract | 2 findings | Each statement this revision added or changed is done, except: 5.4's reading of a line that names two cases (S83R6-01), and 5.9 step 3 for the `rename old` form (S83R6-03). Done: section 2 keys and V11, V12 (`check_pass_at_base`, `check_mutations`, the shared id and capture sets); V1 short names; V2 unchanged base behaviour; V7 colon and stripped dots and spaces; `{tmp}` in schema 2 only; `WRONG_TYPE` for a seat value; 5.1 lint exits passed on and LINT.txt always written; 5.2 four lines and exit 1; 5.3 nothing written without the four lines and INSTALL.txt on success; 5.4 clone, commands with `--color=no`, cases before the first empty line, defect lines and verdicts; 5.5 `{tmp}` made and removed; 5.7 `expect_exit:` and removal of an older RETURN.md on an exit-1 refusal; 5.8 six names; 5.9 the capture lines, exits and the clone; section 6 the record's form. Schema 1 bundles stay valid (check 9b); `red` reads one with an empty list; `mutate` on one exits 3. |
| 13 | Confirmation, fail closed | PASS | 51 probes (`R83-3_P13.txt`). No record and a record that is a directory: `MISSING`. Not UTF-8, a byte-order mark, not JSON, text after the JSON, an array, a string, a missing, extra or duplicated key (top or nested), `NaN`, `-Infinity`, each wrong type, `schema_version` `2`, `true`, `1.0` and `"1"`, a digest in upper case, of 63 or 65 digits or with a trailing line feed, an empty or blank `quote`, `row`, `source` or `date`, a date that is not a date or not `YYYY-MM-DD`, a `source` with `..`, a leading slash, a drive letter or `GIT~1`: each `INVALID`, exit 1, and `install` wrote nothing. Another manifest's digest and a digest with the right first 8 digits: `MISMATCH`, exit 1, nothing written. The bundle as a relative path, with a trailing `\` or `/`, as `.`, as `bundle/../bundle` and through a junction: `OK`. The manifest changed after `check` passed: `install` gives `MISMATCH` and writes nothing. No row has exit 0 without `CONFIRMATION OK`. Not run: a record that is a file link (no privilege here; see Notes). Only `check` and `install` read the record, as 5.2 says (`confirmation_line` has one caller, `check_lines`, called only by those two). |
| 14 | The red step | 1 finding (S83R6-01), 1 reference door (S83R6-02) | 26 probes (`R83-3_P14.txt`). The clone is at the base and keeps LF (a listed case that asserts no CR passes); a file untracked in the worktree or committed on `HEAD` after the base is not seen; a scratch entry of the run id is exit 2; a fault after the clone is made is exit 2 with the scratch directory empty. Refused as they should be: a failing case that prints `PASSED <own id>`, a passing unlisted case that prints `FAILED <own id>`, a listed failing case that prints `PASSED <own id>`, a case in error at setup, skipped, `XFAIL`, `XPASS`, failed and in error at teardown, a file with no case, a file that cannot be collected. Ids with a space, ` - `, `]` and `::` are read right. `PY_COLORS=1` and `FORCE_COLOR=1` change nothing (S83R2-10 is closed by `--color=no`). Not refused: the two crafted cases of S83R6-01 and S83R6-02. |
| 15 | Mutate, the patches, MH | 1 finding (S83R6-03), 1 reference door (S83R6-02); MH PASS | (a) I read all 19 patches. Each changes one script and no test (M01 to M13 and M19 the runner, M14 to M18 the lint), each is the change its sentence names, and none breaks the import of its script (M19 renames `BLOCK` and its one use; the contract case fails on the missing name). (b) MH: see below. (c) 22 patches of my own (`R83-3_P15.txt`), see Notes and S83R6-03. |
| 16 | The seat's choices | See Notes | Rename source: safe as far as it goes, misses `rename old` (S83R6-03). The other four: consistent, or a process slip without effect on the code. |
| 17 | Safety | PASS, with notes | No shell anywhere; `subprocess.run` with lists; no `shell=True`, `os.system` or `Popen` in the diff. Git gets 40-hex ids or absolute paths; the patch path is absolute. pytest gets test files without `--` (see Notes: fails closed). Writes go to `--out`, the scratch directory and the install targets only. Clones and `{tmp}` are removed on every path in my probes; CM12 and CM17 show no test pins it (S83R6-04). The release after a failed read is unchanged base behaviour. A refused receipt removes only RETURN.md. Lock renewal: none (see Notes). |
| 18 | P0 strong types | PASS | T1: `spec_bundle_lint.py`, `spec_bundle_runner.py`, `ticket_ownership.py`, `tests/spec_bundle_support.py`, the seven acceptance files, `tests/test_spec_bundle_runner.py` and `tests/test_spec_bundle_boundary_parity.py` (13); T2: `tests/test_spec_bundle_unit.py`. Both clean in my rerun. No `Any`, `type: ignore` or `cast` in the added lines. The record's JSON is checked key by key, with a pairs hook and a constant hook, before its digest is used; the manifest's new keys are read after the lint into the frozen dataclasses `Manifest` and `Mutation`; pytest's and git's output are read as text into `dict[str, set[str]]` and `list[str]`, not named types. That is acceptable for values that never leave the function. |
| 19 | Lint doors, six names | PASS | (`R83-3_P19.txt`) Refused by V7: `probe.bat.`, `probe.bat . `, `probe.cmd `, `CMD.EXE. `, `sh.exe..`, `dir/sub/cmd`, and by its colon rule `C:`, `C:python.exe`, `C:/x/python.exe`, `tools:probe`, `probe.exe:stream`, `probe.bat::$DATA`. Passed: `python`, `{python}`, `my.batch`, `probe-bat`, `{tmp}/tool.exe` (the reference allows `{tmp}` in any item). V1: `A~1`, `~1`, `GIT~1/hooks/post-checkout` refused; `GIT~10`, `x~1.txt`, `a~b`, `file~1.md` passed, as the reference's pattern says. `{tmp}` is refused in schema 1 and in a capture; `pass_at_base` in schema 1 is `UNKNOWN_KEY`. The six names exist with the stated meaning, `ticket_ownership.py` imports and uses them, its four test files passed in P1, and M19 is red. |
| 20 | Counter-mutations | 8 green of 18: S83R6-04 | Disposable clone `R83-3-cm` of the candidate, `-c core.autocrlf=false` on every git command, the seven acceptance files and the unit file whole, no `-x`, output read unfiltered, porcelain `--ignored` empty after each restore. Baseline `192 passed`. Red, as they should be: CM03 digest form in upper case (1 failed), CM04 `check` exits 0 after a refusal (18), CM06 outcomes by prefix (2), CM07 `red` leaves its clone (5), CM09 `mutate` runs only the named case (2), CM10 only the first path of a patch judged (1, the seat's unit case), CM11 `expect_exit: 0` for `null` (1), CM13 schema 2 keys allowed in schema 1 (112, by the keys becoming required), CM15 `source` not checked (1, unit), CM16 `rename from` not read (1, unit). Green: CM01, CM02, CM05, CM08, CM12, CM13B, CM14, CM17 (S83R6-04). The seat's unit cases carry three of the red ones. |

**MH (check 15b).** In a disposable clone of the candidate, each patch applied with `git -c core.autocrlf=false apply`, the named file run whole with `pytest -q -rA -p no:cacheprovider` (no `-x`), output read unfiltered, the clone restored (porcelain `--ignored` empty) after each (`R83-3_MH.txt`, `R83-3_MH-M*.txt`):

| patch | named case | result | reason seen |
| --- | --- | --- | --- |
| M07 (red in the worktree) | `test_red_is_valid_when_every_case_fails_at_the_base` | FAILED (2 failed, 11 passed; the other is `test_red_runs_at_the_base_with_the_tests_only`) | `red` exits 1 where 0 is expected: run in the project's worktree, the work is present and the case passes, so the red is invalid |
| M02 (no record passes) | `test_check_stops_when_no_confirmation_is_on_record` | FAILED (3 failed, 16 passed) | `assert 0 == 1`: `check` exits 0 with no record; `install` then writes (`INSTALL exit=0`) |
| M10 (any failed case counts) | `test_only_the_named_test_counts` | FAILED (1 failed, 8 passed) | `M1 exit=0` where 1 is expected: another failed case of the file was taken as the named case red |

```review-verdict
candidate: 6ac8a4e08bbb29247660b724d2526b18d2185e5f
verdict: CHANGES_REQUESTED
round: initial
closure_revision: revision06
reviewer: ticket-review seat R83-3 (claude-opus-5-5)
reviewed_at: 2026-12-11
```

```rework-record
candidate: 6ac8a4e08bbb29247660b724d2526b18d2185e5f
round: 3
kind: INITIAL
verdict: CHANGES_REQUESTED
causes: CONTROL_PLANE_RULE,IMPLEMENTATION_DETAIL
```

### Seat token use (runbook `dispatch-model-profile.md`)

| Seat | Model | Effort | input | cache write | cache read | output | processed | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `seat:implementation-standard/JAS83-2` | claude-sonnet-5-5 | high | 382 | 343565 | 53145026 | 119359 | 53488973 | `OVER_PROCESSED` |
| `seat:ticket-review/R83-3` (added by the control plane after the review returned) | claude-opus-5-5 | high | 284 | 308101 | 28381785 | 121342 | 28690170 | `OVER_OUTPUT`, `OVER_PROCESSED` |

**The report.** `usage_report.py --expectation doc/handoffs/2026/workflow-governance/usage-expectation.json` on `RETURN.md` prints `seat:implementation-standard/JAS83-2 implementation-standard model=claude-sonnet-5-5 effort=high output=119359 processed=53488973 OVER_PROCESSED` and exits 1 (`R83-3_P9E1V1.txt`). The sum checks: 382 + 343565 + 53145026 = 53488973.

**Against the limits.** The model and effort match the dispatch. Output is 91.8% of 130000. Processed is 222.9% of 24000000; cache reads are 99.4% of it, so the count grew with the number of turns over a large context, not with new text. The statement shows where the turns went: six successive edit scripts for the runner and one for the lint, a separate script and a trial directory for the patches, a by-hand CHECK and INSTALL script, 19 mutations of about 30 seconds each, and F0 (70 minutes) and F1 (48 minutes) under a shared host lock. The captures do not show how often the seat looked at a running command.

### Not done here, and why

- **Full suite.** Not rerun, as the brief says. F0 and F1 are read from their captures and confirmed with collect-only (check 4); CI ran the suite on both systems (check 5).
- **The seat's M01 to M19 runs.** Not rerun through `mutate`. I read all 19 patches, applied three by hand (MH), and used my own doors in checks 15(c) and 20.
- **A record that is a file link.** Not run: this host refuses to make a file link without a privilege I do not have. A directory junction was run.
- **The P1 case that failed under my `TMP` setting.** Not rerun with a temporary directory outside the repository, because I may write only under my out and scratch directories, both inside it.
- **The adversarial, XSS and security-boundary references.** Not loaded: no browser or DOM input, no secret, provider or external effect. Process and file safety are under check 17.
- **Other worktrees.** I read the seat's out directory, the names in its scratch directory, and the bundle and leaf in the main checkout that L1 reads through `../../`. Nothing else.

### Residue

- **In `.worktrees/83-reopen-review-out/`:** `SECTION.md`, the brief, and the `R83-3_*` captures, consoles and scripts listed above (`R83-3_runner.diff` is the diff of the runner I read).
- **Scratch.** The clones `R83-3-red0`, `R83-3-f0col`, `R83-3-c9m`, `R83-3-c9c`, `R83-3-mh`, `R83-3-cm`, the project directories `R83-3-p13`, `R83-3-p14`, `R83-3-p15`, `R83-3-p19`, the copies `R83-3-rebuild`, `R83-3-c9c-bundle`, `R83-3-p15-patches`, the temporary directories `R83-3-tmp` and `R83-3-celltmp`, and the copy `R83-3-tr.md` of the ticket-review record are removed. `.worktrees/83-reopen-review-scratch/` is empty. It does not carry my run id, so I left it.
- **My worktree.** My P1 run left `unreleased/skills/johnny-project-takeover/scripts/__pycache__/` (one `.pyc`, from test subprocesses started with `-I`); I removed it. `git status --porcelain --ignored` is empty.
- **Host lock.** I took `C:/Temp/claude/jas-fullsuite.lock` with owner.txt `R83-3` around each pytest run of mine (RED0, the cells, the collections, probes 14 and 15, MH, each counter-mutation), and released it each time by renaming it to a unique `R83-3` name and removing that. No lock directory is left.
- **Repository.** No commit, push, merge, fetch or moved ref; no `git config` in any worktree of this repository. `git merge-tree --write-tree` in my worktree wrote unreferenced tree objects to the object store, as that command does. The merge commit `99ac6d85…` exists only in the removed clone.
- **Processes.** None of mine is left. `PROCESSES_LEFT=0`.

### Disposition (control plane, 2026-12-11)

The verdict is recorded as returned. One finding, S83R6-02, is a `TICKET_DEFECT`. `CodeReview.md` §4 item 3 sends it to the control plane: the ticket is revised and its closure revision is rebuilt before anything is implemented. The reference `spec-bundle.md` is a data file of bundle `83-2`, which is frozen, so the changed reading of pytest's output needs a new bundle. The next closure revision is revision07, with bundle `83-3`.

The other three findings are not corrected first under revision06. The reviewer's fix of S83R6-01 gives a summary line to every case it names; its fix of S83R6-02 gives a line to the longest collected node id. Both change the same sentence of section 5.4, and the second replaces the first. A correction of S83R6-01 against the reference of revision06 would be undone by revision07. So revision07 takes all four findings, and one implementation run closes them.

| Item | Class | Disposition |
| --- | --- | --- |
| S83R6-01: `red` gives a summary line to the first case it names | `IMPLEMENTATION_DEFECT` | Closed under revision07, against the reading of section 5.4 that revision07 fixes |
| S83R6-02: the reading the reference defines can count a skipped case as failed | `TICKET_DEFECT` | Back to the control plane. Revision07 of the leaf and bundle `83-3` state the reading anew; the reviewer's smallest fix is the starting point. The acceptance tests of bundle `83-3` pin it |
| S83R6-03: a patch with `rename old` and `rename new` headers passes the test guard | `IMPLEMENTATION_DEFECT` | Closed under revision07. The drafting chooses between the reviewer's two fixes, with its evidence. The sentence of section 5.9 on the paths of a patch is corrected in the same revision, because `--numstat` names only the new path of a rename |
| S83R6-04: eight counter-mutations stayed green | `EVIDENCE_DEFECT` | Closed under revision07: the reviewer's cases, except the one for CM14, which needs a link that this host cannot make. The drafting says which cases are acceptance tests of the bundle and which are left to the implementer's unit file |
| The manifest is read twice inside `install` | Note | Carried to a later revision of the runner. The row is appended to `REQ-20261120-044` when the ticket is approved |
| A confirmation record that is a link; a refused receipt by usage error or lint keeps an older `RETURN.md`; a path segment that starts with `-`; a patch that changes `conftest.py` or a pytest settings file | Notes | Carried to a later revision of the reference, in the same row |
| The runner does not renew the host lock while a cell runs. F0 held it for 70 minutes; a lock is stale after 2700 seconds | Note | Carried to a later revision of the runner, in the same row, and told to the owner on 2026-12-11. Until then the control plane runs one seat at a time that takes this repository's host lock |
| `source` of the record is a form and not a fact; the short names that pass V1; the base's own `conftest.py` | Notes | No change. Each is as the reference states it |
| The seat's five scratch entries without the run id | Process slip of the seat | They stay in `.worktrees/83-reopen-scratch/` and go with the worktree when the ticket is integrated. The seat instruction already holds the sentence |
| The seat's read-only query of a git setting in its own clone; its scripted CHECK and INSTALL | Notes | The reviewer found both consistent and without effect on the code. Nothing to change in the candidate |
| The reviewer's P1 rerun failed in one case because it pointed `TMP` at a directory inside the repository | Control-plane note | The next review request says to leave `TMP` and `TEMP` as the host sets them |
| `P9.txt` has CR LF line ends | Note | P9 is not a cell of the receipt. No change |
| Seat token use | Control plane | The implementation seat is `OVER_PROCESSED`: 53488973 processed against 24000000; its output, 119359, is within 130000. The review seat is `OVER_OUTPUT` and `OVER_PROCESSED`: 121342 output against 110000 and 28690170 processed against 23000000. The models and efforts are those of the profiles. All four numbers go to the T18 measurements |
| Residue | Control plane | After the review returned, the control plane looked at the review worktree (clean at the candidate, ignored files included), the review's scratch directory (empty) and the host lock (absent) |

**What stays.** The ticket, the worktree `.worktrees/83-reopen`, the branch `cp/wave3-83-reopen` and the candidate `6ac8a4e08bbb29247660b724d2526b18d2185e5f` stay (`CodeReview.md` §5). Revision07 is built on that commit by additive commits, without reset, amend or force. The receipt and the captures of revision06 are kept as returned.

**The way to revision07.** A drafting seat writes revision07 of the leaf and bundle `83-3`. A rule-only review judges them; it counts in no round. The control plane reads revision07 back to the owner, and a confirmation record for the manifest of bundle `83-3` is written from the owner's answer (T21 rule (0); `REQ-20261120-044` order items 0r and 0t). Only then is the ticket dispatched again. The implementing seat is a new agent.

**The next review** is the initial review of closure revision07 (`CodeReview.md` §5: the first review of a new closure revision is its initial review, and the count starts again).
