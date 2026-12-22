# Ticket 86 — code review

Ticket: `modules/tickets/workflow-governance/86-wave4-release.md`. Process tier: strict. One ticket per record (`CodeReview.md` §3).

## Closure revision03 returned CHANGE_DETECTED before review (control plane, 2026-12-21)

Closure revision03 was dispatched with bundle `86-1` (manifest sha256 `ffe85e4a705c4e293e22183ccd0a851fab2035130ce86f0001a09b26bba355b3`) by `doc/handoffs/2026/workflow-governance/dispatch/JAS-86-1.yaml`, base `c9605a36ad70bf0a5c01df7125e79d126f771f8a`. The implementing seat (run `JAS86-1`, profile `implementation-standard`, model `claude-sonnet-5-5`, effort `high`) returned `CHANGE_DETECTED` with one commit, `ed45441aa613ed2f1f4c1fa2f4e2bea6720b862d`, on `cp/wave3-86-release`, before any review. Under `CodeReview.md` §3 that return is a round, and the control plane writes its block.

**What the seat returned.** The runner's `check`, `install` and `red` passed at the base (`9 failed`, `RED VALID`). After the eight moves, the deletions, the version, the generator and one commit: P1 `528 passed, 1 skipped`, P2, T1, G1, V1 (`verified c25dfa86b385d50ddbec2b45f19d05c6c03a62d3`), V0 (`e08e82d3373547a5448040638fb22b1810dc9cf3`), D1 (the leaf's 36 lines, eight of them `R100`), L1, K1 to K6, O1 (`MAP OK 280`) and `verify` exited 0, F0 gave the one known failure of the host, and each of the sixteen mutations printed `MUTATION RED`. CI run 50740408185 on the commit failed on both jobs. The seat did not run F1, the receipt, P9 or E1, and wrote no receipt: the captures are in `.worktrees/86-release-out/`, not tracked.

**Why.** With the moves, `skills/johnny-project-takeover/references/ticket-ownership.md` stands in the set that `tests/test_governance_consistency.py` sweeps, and that test's rule R3-07 matches one clause of the reference ("in a repository that integrates by pushing the integration branch, it is the CI run of that push") as a sentence that names who executes integration without naming the integration script. Four tests of that file fail. The test file is outside the boundary of revision03 and the moved file must stay byte for byte, so the seat could not close it and returned, as its dispatch says.

**What the control plane checked.** The worktree is clean at the commit, which is one commit on the base and equals the remote branch. `gh run view 50740408185`: head `ed45441a…`, both jobs `failure`; each job's log names exactly four `UNREGISTERED_FAILURE` lines, the four tests of `tests/test_governance_consistency.py` that the seat names. In a disposable clone of the commit the control plane ran that file: `11 failed, 76 passed, 265 subtests passed` (the failures counted with their subtests); with one alternative of the pattern narrowed (the edit of revision04), `79 passed, 273 subtests passed`. F0's capture ends `1 failed, 3650 passed, 8 skipped`; V1 and V0 print the two commits above; each of the sixteen mutation captures holds `MUTATION RED`.

**Class and route.** `TICKET_DEFECT` (`CodeReview.md` §4 item 3): the closure should have named the test that sweeps the tree the files move into, and did not; neither drafting seat nor the rule-only review ran that test, because the control plane's briefs kept them from the full suite and no cell named the file. The ticket goes back to the control plane and the closure revision is rebuilt: revision04 with bundle `86-2` (the leaf's decision 15), a rule-only review of the change, a new read-back and a new dispatch at a new base. The branch `cp/wave3-86-release` at `ed45441a` is kept and is not merged.

**Seat token use.** `seat:implementation-standard/JAS86-1`: input 144, cache write 1103725, cache read 8216443, output 31710, processed 9352022, against 130000 output and 24000000 processed: within both. The seat wrote no receipt, so no `USAGE` cell exists and `usage_report.py` was not run; the numbers are the host's record, summed per unique message id.

**Notes of the seat.** It pushed its branch for CI right after its first commit, while F0 ran, and not after the mutations: no capture depends on it. It used `git push -u`, which wrote an upstream entry for its branch into the repository's configuration; it ran no `git config` command. The runner refuses two runs of one run id at once, so the group `checks` was run after F0.

```rework-record
candidate: ed45441aa613ed2f1f4c1fa2f4e2bea6720b862d
round: 1
kind: RETURN
verdict: CHANGE_DETECTED
causes: DESIGN_UNFORESEEN
```

## Closure revision05: the return of seat `JAS86-2` (control plane, 2026-12-22)

Revision05 with bundle `86-2` was dispatched on 2026-12-22 (`doc/handoffs/2026/workflow-governance/dispatch/JAS-86-2.yaml`, base `5308af344368c8ca2591af842973dbf8a5cd7517`) to a new `implementation-standard` seat in the new worktree `.worktrees/86-release2`. The seat returned `COMPLETED`: candidate `586b90b10637d8c3bfb29e4ac5d219519660f91c` on `cp/wave3-86-release2`, one commit on the base, new pin `c25dfa86b385d50ddbec2b45f19d05c6c03a62d3`, CI run 50881989973.

What the control plane checked before the review, by reading and not by counting: the worktree is clean and holds one commit by the dispatch's identity with a trailer naming the seat's model; `git diff --name-status -M100%` of base and candidate is the leaf's 37 lines with eight `R100`; no file is left under `unreleased/`; both manifests say 0.6.0 and the marketplace pins `c25dfa86`; `refs/heads/publication-0.5.0` is still `e08e82d3373547a5448040638fb22b1810dc9cf3`; every step capture ends with the exit the manifest expects (F0 `1 failed, 3650 passed`, F1 `1 failed, 3659 passed`, the same known host case); each of the sixteen patches is the change its sentence names, and each capture ends `MUTATION RED` on its named case; `gh run view` gives the candidate as head and both jobs `success`. It appended the `USAGE` cell from the host's record (`RETURN.as-returned.md` is the seat's copy), ran E1 again on the appended receipt (`cells=38 defects=0`) and `usage_report.py` (`WITHIN`: output 35509, processed 16194420).

The review request named this review as the initial review of closure revision05 (`.worktrees/86-review-out/R86-1_BRIEF.md`, not tracked), in a new worktree detached at the candidate. Before the seat was started the control plane looked up the provider's current models (order item 0x, 2026-12-22): no newer model in the seat's tier, no change proposed. The section below is the seat's, as returned; the control plane added only the second row of its token table.

## Code review of closure revision05 (initial review), independent `ticket-review` seat

- **Run id:** `R86-1`. **Profile:** `ticket-review`. **Effort:** high. Model `claude-opus-5-5`.
- **Ticket:** `modules/tickets/workflow-governance/86-wave4-release.md`, revision05, a new ticket; process tier strict. Label: initial review of closure revision05 (`CodeReview.md` §5, rule-review-label). The round before this one is the `RETURN` round of closure revision03 in this record.
- **Candidate:** `586b90b10637d8c3bfb29e4ac5d219519660f91c` on `origin/cp/wave3-86-release2`, one commit on the base.
- **Base:** `5308af344368c8ca2591af842973dbf8a5cd7517` (`cp/wave3`; an ancestor of `origin/cp/wave3` at `0353a5a0bc28f37e57244e14110fbdde40b6a1e9`).
- **Worktree:** `.worktrees/86-review`, detached at the candidate; clean before and after my runs.
- **Captures:** `.worktrees/86-review-out/R86-1_*`, each script beside its capture (`R86-1_A12.py`, `R86-1_cells.py`, `R86-1_A6.py`, `R86-1_A8.sh`, `R86-1_A9.sh`, `R86-1_B12.py`, `R86-1_B14hook.sh`, `R86-1_B14pkg.py`, `R86-1_B15.py`, `R86-1_PT.sh`).

### Verdict

`CHANGES_REQUESTED`. The candidate is what the bundle asks for, byte for byte. Every Part A check passes, every cell I reran gives the seat's output, the committed generator builds the committed pin, and the chain runs from the package of the pin with no file of the development repository. I found no implementation or evidence defect. Two defects are in the leaf's 正式環境移植 SOP, which the release runs after integration. Step 6 cannot run as written: the pre-push hook refuses the push of the development `main`, the dry run included (S86-01). Step 10 cannot show what it says on this host: an install made by the host's git is CRLF, and the acceptance test refuses it byte for byte (S86-02). Both are `TICKET_DEFECT`. They go back to the control plane (`CodeReview.md` §4 item 3). The fixes change only the leaf's SOP text, which no test, cell or payload file reads. One `OUT_OF_SCOPE_HARDENING` belongs to ticket 84 (S86-03).

```review-verdict
candidate: 586b90b10637d8c3bfb29e4ac5d219519660f91c
verdict: CHANGES_REQUESTED
round: initial
closure_revision: revision05
reviewer: ticket-review seat R86-1 (claude-opus-5-5)
reviewed_at: 2026-12-22
```

```rework-record
candidate: 586b90b10637d8c3bfb29e4ac5d219519660f91c
round: 2
kind: INITIAL
verdict: CHANGES_REQUESTED
causes: CONTROL_PLANE_RULE
```

### What I checked and found correct

- **1, D1 and boundary** (`R86-1_A12.py` -> `R86-1_A12.txt`). `git diff --name-status -M100% 5308af34 586b90b1` gives exactly the 37 lines of the leaf's D1, eight of them `R100`. All 45 changed paths are `modify`, `create` or `delete` entries of the boundary block. Every block entry is used, and no path is under a `forbid` entry, so `Workflow.md` is untouched. Author and committer are `Johnny Liu`, with the address the dispatch names. The commit has one parent, the base, and the dispatch's subject. Its last line is `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>`, the model of the manifest's seat. No changed blob holds a CR byte. The base is an ancestor of `origin/cp/wave3`. `git ls-tree` lists nothing under `unreleased/`, and the worktree holds no untracked or ignored file there.
- **2, frozen bytes** (same script; bundle from `git archive origin/cp/wave3`). Hashes: the manifest `a4f013a1…7a0ba`, the record `51bb6dfe…383fd`, the dispatch `802c8882…21f6fd`. The bundle holds 68 files, all listed. Each of the 5 `tests` entries has the manifest's sha256 and equals the candidate blob at `install_to`. For each of the 31 edits, in manifest order, both hashes are the manifest's. The old text occurs once at the base and the new text 0 times. At the candidate the new text occurs once. The old text is gone except in five edits, where it is a substring of the new text (`payload-tokens`, `scripts-readme-sections`, `agents-index`, `lookup-rows`, `governance-ci-run-pin`). For each of the 18 targets, the base with its edits applied in order equals the candidate blob byte for byte, so nothing else changed. This agrees with `VERIFY.txt`. Each moved file's blob id at the candidate equals its id at the base path. `marketplace.json` differs only in the version and the pin. The kept edits of `release-edits/84/` are carried: `codereview.*` equal the bundle files, and the `specification-ticketing` texts lie within the bundle's whole-line edit.
- **3, RED at the base** (`R86-1_RED.txt`, `R86-1_RED.capture.txt`). In a disposable clone of the base I ran the base runner's `red` on the frozen bundle. It printed `LINT PASS`, 9 collected, `9 failed`, `RED VALID`, exit 0. The FAILED set equals the seat's `RED.txt`. Each case fails on an assertion of its own defect, except `test_an_installed_copy_is_used_only_when_it_equals_the_pin`, which fails with `FileNotFoundError` on a moved file that does not exist at the base.
- **4, cells rerun** (`R86-1_cells.py` -> `R86-1_<id>.txt`, summary `R86-1_cells-all.txt`). I ran P1, P2, T1, V1, V0, D1, L1, K1 to K6 and O1 in my worktree with the manifest's `argv`, one at a time. `WAVE4_RELEASE_INSTALLED` was unset, and `TMP` and `TEMP` were the host's. Each exited 0 as expected: P1 `607 passed, 1 skipped, 1613 subtests passed`, P2 `591 passed, 1 skipped`, T1 `no issues found in 10 source files`, V1 `verified c25dfa86…`, V0 `e08e82d3…`, L1 and K1 to K6 `LINT PASS`, O1 `MAP OK 281`. Leaving out timings and paths, each output equals the seat's capture. F0 and F1 were read from the captures. Each has one failure, the same known host case (`test_acr2_linux_requires_an_actual_linux_kernel_and_backend`): `1 failed, 3650 passed, 8 skipped` and `1 failed, 3659 passed, 8 skipped`. `--collect-only` collects 3659 cases at the base and 3668 at the candidate. The difference is exactly the nine cases of `tests/test_wave4_release.py` (`R86-1_COLLECT-*.txt`), and it matches both sums.
- **5, CI** (`R86-1_C1.json`, `R86-1_C1-windows.log`, `R86-1_C1-linux.log`). Run 50881989973 has the candidate as head and conclusion `success`, and both jobs succeeded. In each log the gate step ran `python -I -X utf8 skills/johnny-project-takeover/scripts/ticket_ownership.py gate --repo . --base "$base" --candidate HEAD` and printed `OWNERSHIP PASS`. Neither log has an `UNREGISTERED_FAILURE`, `REGISTERED_NOW_PASSING` or `REGISTERED_NOT_FAILING` line, and the compare step prints nothing after its command. In `tests/test_wave4_release.py`, 6 cases passed on each job and 3 failed: the package, chain and lookup cases, with "the pinned publication commit c25dfa86… cannot be read here". The tests that need the new commit failed on both jobs, as the leaf says: these three, plus `CommittedPinTests::test_the_pinned_sha_exists`, `test_l5_stale_candidate_pin_is_named_before_generation`, and two `PublicationReachabilityTests` cases. That is seven tests, and the bundle registers exactly these seven per system (14 rows). The other failures are registered rows of the base: Windows 8 failed (the seven and `acr2`), Linux 11 failed (the seven, `acr1`, `test_every_owned_path_derives_from_base`, and the two subtests of `test_override_and_default_resolution`). This agrees with `C1.txt`.
- **6, P9 and E1** (`R86-1_P9.txt`, `R86-1_E1-*.txt`, `R86-1_A6.py` -> `R86-1_A6.txt`). P9 on `RETURN.as-returned.md` gives `--- receipt defects: 0`, the same output as the seat's. E1 gives `cells=38 defects=0`, exit 0, on both copies. The two copies differ only by the appended `USAGE` section, which follows the last line of the as-returned copy. Each of the 38 run cells' raw blocks equals its capture file. Each cell carries `candidate:` = the candidate and an `expect_exit:` equal to the manifest's value: `null` for F0, F1 and C1, `0` for the others, CHECK, INSTALL, RED, VERIFY and the mutations among them. Both receipts and every capture have 0 CR bytes.
- **7, USAGE** (`R86-1_USAGE.txt`). `usage_report.py` prints `seat:implementation-standard/JAS86-2 … output=35509 processed=16194420 WITHIN`, the same values as the control plane's run.
- **8, the publication commit** (`R86-1_G1.txt`, `R86-1_A8.txt`, `R86-1_V05.txt`). In a disposable clone of the candidate, I first deleted the remote-tracking `publication-0.6.0`, expired the reflog and ran `gc --prune=now`, so `c25dfa86` was absent. The generator then printed `publication commit c25dfa86b385d50ddbec2b45f19d05c6c03a62d3` and `repinned c25dfa86… -> c25dfa86…`, and left the tree clean. The commit has no parent and 158 files. It holds the eight moved files with the candidate's blob ids, and both manifests say `0.6.0`. No path is under `unreleased/`, and `git grep unreleased` finds nothing in it. At the base, `--verify-only --ref refs/heads/publication-0.5.0` prints `verified e08e82d3373547a5448040638fb22b1810dc9cf3`. With the candidate's marketplace it refuses (unreachable anchor), which is what decision 11 expects. `ls-remote origin` shows `publication-0.5.0` at `e08e82d3` and no `publication-0.6.0` and no `v0.6.0`. The publication repository has `marketplace` at `bc8a2d2d2155ebcf3f04770c37a4dd41662036d7`, `main` at `e08e82d3`, and no `plugin-v0.6.0`. In the checkout, `refs/heads/publication-0.6.0` is at `c25dfa86` and `publication-0.5.0` is at `e08e82d3`.
- **9, mergeability** (`R86-1_A9.sh` -> `R86-1_A9.txt`). I merged the candidate into `0353a5a0` with `--no-ff --no-commit`: no conflict. `map --check` printed `MAP OK 281`, exit 0, before and after the commit. After the commit (`3431dd14`), `gate --base 0353a5a0 --candidate 3431dd14` printed `OWNERSHIP PASS`, exit 0. In the merged tree the lint with `--ticket` the leaf printed `LINT PASS`; the state row there is `IN_PROGRESS` with the manifest's digest. The generator printed the same publication commit. In the merged tree the moved `spec_bundle_readback.py show` on bundle `86-2` wrote `READBACK WRITTEN sha256=60ffd26e…`, byte for byte the read-back the owner confirmed.
- **10, not in this ticket.** D1 shows every moved file as `R100`. No path of `Workflow.md`, of `library/` (the generator) or of `tests/test_spec_bundle_*` and `tests/test_ticket_ownership_*` changed. The three helpers changed only by their bundle edits (check 2). `ls-remote` of both repositories shows no pushed publication ref or tag.
- **11, residue of the seat and refs.** `.worktrees/86-release2-scratch/` is empty. No name under `C:/Temp/claude` holds `JAS86` (the only `86-2` matches are `386-2` files of other work). The host lock `jas-fullsuite.lock` is absent. `cp/wave3-86-release2` is at the candidate locally and on `origin`.
- **12, no stale path** (`git grep unreleased 586b90b1`, `R86-1_B12.py` -> `R86-1_B12.txt`). Most hits are records: the leaves of tickets 83 to 87 and the feature index, `ownership-map.json` (built from those leaves; decision 3), the frozen bundles and dispatch files, review records, requirement files and the work log. The other two are `tests/test_wave4_release.py`, which asserts the absence, and a registered row that names that test. No rule text, script, hook, CI file, template, README or reference names a path under `unreleased/`. The moved references hold no markdown link. The only links to them are the two new index rows, and all four resolve.
- **13, the words for the reader** (read against the pin and `ticket-ownership.md`).
  - README section 9: the three things, the four references and the two scripts are in the pin under `skills/johnny-project-takeover/`. The cited sections exist and say what the README promises. Sections 2 and 3 give the two blocks' grammar. Section 6 gives `lookup` and `map`, and that `lookup` fails without a readable `johnny-boundary` (`BOUNDARY_UNREADABLE`). Section 7 gives the hook, `git config core.hooksPath` and the CI step. The pin holds no `.githooks/`, no `.github/` and no ownership or boundary block in `template/modules/tickets/TEMPLATE.md`, which is why the README calls these steps by hand. The missing boundary grammar is said, and `not_built` names it.
  - The claim that a project needs only `ticket_ownership.py` with `spec_bundle_runner.py` holds. With only those two files copied, `lookup` printed `LOOKUP PASS 0` and `map --write` printed `MAP WRITTEN 1` (`R86-1_B14pkg.txt`).
  - Section 10 (the roadmap) and section 11 are renumbered, and sections 1 to 8 keep their numbers.
  - `AGENTS.md`: the two rows stand directly above the SPEC row. Their second column links `Workflow.md#tickets`, not a section of `AGENTS.md`, so the read-only-lookup paragraph sends the reader to the third column, which reaches all four references.
  - `CodeReview.md` §4 item 5, the records paragraph of `specification-ticketing.md` and the TEMPLATE's Reopening paragraph cite section 5 of `ticket-ownership.md`, which is the reopening rule. TEMPLATE also cites sections 2 to 4 and 6, which exist.
  - `ci/README.md` names the gate's published path.
  - The scripts README counts 16 scripts, as many as the folder holds. Its four new sections agree with the scripts' usage lines, exit codes and defaults (pytest timeout 1800, lock renewal 60, the `EFFORT` lines).
- **14, hook, CI and gate, attacked** (`R86-1_B14hook.sh` -> `R86-1_B14hook.txt`, `R86-1_B14pkg.txt`, `R86-1_PT.sh` -> `R86-1_ATT-*.txt`).
  - Hook: in a clone with `core.hooksPath=.githooks` and a local bare remote, the hook ran `"$root/skills/johnny-project-takeover/scripts/ticket_ownership.py" pre-push`. The pushes of the base and of the candidate onto it printed `OWNERSHIP PASS`, `PUSH PASS 1`. A commit adding a leaf without its lookup block (map rebuilt) was refused with `LOOKUP_MISSING …`, `PUSH FAIL (1)`, and the remote did not move. With the block, the same leaf passed. With the hook line set back to `unreleased/`, the push was refused because the file is missing.
  - Package: the package of the pin was extracted into my scratch with `GIT_CEILING_DIRECTORIES` set, so no repository is found above it (`git rev-parse` exit 128). Run from there with `-I -B` on the sample project built at `7a619831…`: lint `LINT PASS`; `show` `READBACK WRITTEN sha256=03b83bf8…` (the digest of the file); `record` `RECORD WRITTEN sha256=9a91dde7…`, with the record of section 6; `check` exit 0 with the five lines `HEAD OK`, `BRANCH OK sample`, `STATUS CLEAN`, `CONFIRMATION OK …`, `EFFORT NOT_CHECKED`; `lookup` `LOOKUP PASS 0`. No `__pycache__` was written into the package.
  - The acceptance test with `WAVE4_RELEASE_INSTALLED` refused each copy that is not the pin: one changed byte (`changed ['…/spec-bundle.md']`), a missing `LICENSE`, and an extra file. Each made the three package cases fail and named the path. The good copy, and the good copy with a host `.in_use/` folder, gave `9 passed`. A pin naming a commit the clone lacks fails the three package cases ("cannot be read here"), with or without the variable.
  - I found no way to get a green release test for a package that is not the pin's. Two junctions to pristine extractions passed: the variable naming a junction, and a copy whose `skills/` is a junction. Their bytes are the pin's (notes).
- **15, the consistency test** (`R86-1_B15.py` -> `R86-1_B15.txt`, the test's own `execution_defects`). The file differs from the base by the two bundle edits only (check 2). With the candidate's pattern, ten sentences stay red: the bundle's "Integration is the CI run by the maintainer on duty.", the three of the test, and six of mine. Mine include "Integration is run by the release owner.", "Integration is CI run by the release owner.", "Integration is run of course by the maintainer." and "Integration is the CI  run by the maintainer." (two spaces). The clause of the moved reference is green, and the whole `ticket-ownership.md` gives 0 hits; at the base it gives 1 hit, line 140. P1 ran the whole file green.
- **16, the 16 patches and MH** (`M01.patch` to `M16.patch` read; `R86-1_MH-*.txt`, `R86-1_CM*.txt`).
  - Scope: each patch is the change its sentence names and no more. M09 to M12 are the same patch, each named for a different case. No patch changes a test file or the content of a Python file; M06 is a rename only.
  - Why M06 turns three cases red: `test_no_file_is_left_under_unreleased` (the runner is under `unreleased/`); `test_an_installed_copy…`, which copies `MOVED` from the work tree and gets `FileNotFoundError`; and the README case, because `spec_bundle_runner.py` "is not a published file" at its path.
  - Why M09 to M12 turn four cases red: the manifests case ("still pins the published 0.5.0 commit"), the package case (the 0.5.0 package lacks the eight files), the chain case (no `spec_bundle_lint.py`) and the lookup case (no `ticket_ownership.py`). Each named case is red for its own reason in its capture.
  - MH: I applied M06, M14 and M09 by hand with `git -c core.autocrlf=false apply` in a clone of the candidate, and ran the file whole without `-x`. M06 gave the three cases above, M14 the README case (`does not say 'pre-push'`), and M09 the four cases above.
  - Counter-mutations of my own:
    - CM1: the hook's exec line keeps the published path as text but runs `-c "import sys; sys.exit(0)"`. The acceptance test stays green, and four push tests of ticket 84 turn red, so the property is pinned there.
    - CM2: the index rows in place, but with the anchor `#ticket`. The index case is red (`resolves to 0 anchor lines`).
    - CM3: `continue-on-error: true` on the CI gate step. Nothing turns red (S86-03).
- **17, the release procedure** (read as its operator; `R86-1_B17gate.txt`). Every value the steps need exists or is made by an earlier step: `refs/heads/publication-0.6.0` at `c25dfa86`, the local `publication-marketplace` at `bc8a2d2d`, and the remote facts of check 8.
  - Step 2: `tar -x -C C:/…` works from Git Bash, and every variable it passes to `env -i` is set under `set -u` (`PROGRAMDATA` falls back to `ProgramData`). It names the right file (`installed_plugins.json`, with the fields `installPath` and `version`) and writes only under `R`. Its trap compares the owner's record. I did not run it.
  - Steps 3, 4 and 7: I simulated `pre-push` for each ref. The tag `plugin-v0.6.0` and `v0.6.0` give `SKIP … not a branch`, and the anchor gives `SKIP … no ticket tree`. The marketplace commit needs `--no-verify`, as step 4 says. No step moves `e08e82d3` or publishes 0.5.0 again.
  - Steps 6 and 10 fail as written: S86-01 and S86-02.
- **18, statement and receipt.** I checked the statement's claims against the captures:
  - the `return: COMPLETED` line, the run id, model and effort;
  - one commit with no additive commit, and the new pin with the G1 and V1 lines;
  - V0, and that nothing was pushed but the branch (check 8);
  - the F0 and F1 sets, sums and durations (37:58 and 37:43);
  - P1 `607 passed 1 skipped`;
  - each mutation with the manifest's sentence, and each `MUTATION RED` for its named case;
  - that no patch changes a test file;
  - C1;
  - the residue, which is removed (check 11).

  "Nothing the bundle did not foresee" is consistent with the captures.

### Findings

| id | severity | class | location | finding | smallest fix |
| --- | --- | --- | --- | --- | --- |
| S86-01 | medium | `TICKET_DEFECT` | leaf, 正式環境移植 SOP step 6; `ticket-ownership.md` sections 6.5 and 7 | The step's dry run and push of the development `main` cannot run as written. The checkout has `core.hooksPath=.githooks`, and `git push --dry-run` runs the pre-push hook: in a clone, a red push was refused under `--dry-run` with exit 1, and passed with `--no-verify`. The hook judges the whole range from the remote `main` `4bd07864` to `<I>`. In a merge of the candidate into `0353a5a0` (`3431dd14`), `pre-push` prints `OWNERSHIP FAIL (16)`, `PUSH FAIL (1)`. The reds are `OWNERSHIP_MISSING` and `LOOKUP_MISSING` for the leaves 78, 78b and 78c, integrated before ticket 84's rule, and `CANDIDATE_EXTRA` for 84 and 86, whose lookup blocks were computed at later bases. So the dry run cannot show `<old>..<I>`. The CI run of that push runs the same gate from `PUSH_BEFORE`, so its jobs fail before the tests. The SOP says neither. | In step 6, write the main push as `git push --dry-run --no-verify origin <I>:refs/heads/main` (the push is the same line without `--dry-run`). Say that the owner's confirmation covers `--no-verify` as in step 4. Say that the hook without it prints `OWNERSHIP FAIL (16)` for leaves integrated before ticket 84's rule. Say that the CI run of the push to `main` fails at the ownership gate step for the same leaves and is expected. The tag line `git push --dry-run origin refs/tags/v0.6.0` passes the hook (`SKIP … not a branch`) and needs no change. |
| S86-02 | medium | `TICKET_DEFECT` | leaf, 正式環境移植 SOP steps 2, 9 and 10; decision 6 ("The installed copy") | Step 10 cannot show `9 passed` on this host. Git's system configuration here has `core.autocrlf=true`. The owner's installed 0.5.0 copy, which its record says the host CLI installed from `gitCommitSha` `e08e82d3`, holds all 150 files of the pin with CR LF. Every file differs from the pin byte for byte and is equal after CR LF -> LF; the only extra entry is `.in_use/` (4 files). `installed_copy` compares bytes, so an install made by the host's git, which is what step 9's public path makes, gives `changed [<every text file>]`, and the three package cases fail. Step 2's `iso()` empties `GIT_CONFIG_GLOBAL` but not the system file, so the same applies there if the host CLI copies a local source with git. | Add `GIT_CONFIG_NOSYSTEM=1` to `iso()` in step 2. In step 9, run the smoke install through the same `iso()` with a new `R`, and say so in step 10. Add one sentence to step 10: an install made with this host's own git settings is CR LF and is refused by the byte-for-byte check, so step 10 proves an install whose git does not convert line ends. |
| S86-03 | low | `OUT_OF_SCOPE_HARDENING` | `.github/workflows/ci.yml` gate step (ticket 84, `INTEGRATED`) | Zero red. With `continue-on-error: true` added to the step "Ownership gate of ticket 84", `tests/test_wave4_release.py`, `tests/test_ticket_ownership_push.py` and `tests/test_ticket_ownership_gate.py` give `95 passed` (`R86-1_CM3.txt`). So no test pins that a red or faulting gate fails the CI job. Ticket 86 changes only the path, and its sentence holds. | Hand to ticket 84 by reopening (`ticket-ownership.md` section 5), or to the next ticket that changes that step. One assertion in ticket 84's CI-step test: the gate step has no `continue-on-error`, and its run line ends with the gate command. |

### Seat token use

| Seat | Model | Effort | input | cache write | cache read | output | processed | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `seat:implementation-standard/JAS86-2` | `claude-sonnet-5-5` | high | 180 | 238769 | 15955471 | 35509 | 16194420 | `WITHIN` (130000 output, 24000000 processed) |
| `seat:ticket-review/R86-1` (added by the control plane after the review returned) | `claude-opus-5-5` | high | 250 | 359175 | 27193255 | 101959 | 27654639 | `OVER` on processed (110000 output, 23000000 processed) |

### Notes (not findings)

- **The R3-07 exemption.** After the edit, "Integration is the CI run of the maintainer on duty." and "Integration, in this repository, is the CI run of whoever holds the release." are green, and at the base they were red. This is the decided scope of the exemption (`RR86-2`, S86R4-01).
- **Junctions as installed copies.** The test accepts a variable that names a junction, and a copy whose `skills/` is a junction, when the bytes behind them are the pin's. That is no false green. Step 2's check that the resolved `installPath` lies under `$R/config` guards the root.
- **The link attack.** Symbolic links cannot be made on this host (WinError 1314), so I used directory junctions. My first attempt with `cmd //c mklink` made none; the junctions were then made with PowerShell and both runs repeated.
- **README section 9, step 1.** It sends a Codex user to section 4, which has no update command. The upgrade from 0.5.0 is named in `not_built`.
- **A docstring of moved content.** `spec_bundle_readback.py` says its reference lies "beside spec_bundle_lint.py and spec_bundle_runner.py", but it is in `references/`. A move changes no byte, so this is for a later revision of ticket 85's script.
- **CI counts.** The Linux count "11 failed" is 9 FAILED lines plus the two registered subtests of `test_override_and_default_resolution`.
- **My own slip.** In the hook clone I ran two `git add` commands without `-c core.autocrlf=false`. They gave LF warnings only, in a disposable clone. All other git commands in my clones carried it.
- **The seat's worktree.** `.worktrees/86-release2` holds an ignored `skills/johnny-project-takeover/scripts/__pycache__/`. I left it, because it is not mine.

### Residue

- Removed:
  - every clone and copy under `.worktrees/86-review-scratch/`: `bundle-R86-1`, `base-R86-1`, `cand-R86-1`, `merge-R86-1`, `hook-R86-1`, `bare-R86-1.git`, `att-R86-1`, `mh-R86-1`, `pkgrun-R86-1` and the `inst-*-R86-1` copies (junctions removed first), `redout-R86-1`, `redscr-R86-1`, `tmp-R86-1`, `tartest-R86-1`, and the read-back copy. The scratch directory is empty.
  - my P1 and P2 runs left an ignored `skills/johnny-project-takeover/scripts/__pycache__/` in my worktree (a subprocess with `-I` ignores `PYTHONDONTWRITEBYTECODE`). I removed it, and `git status --porcelain --ignored` is now empty.
- Left as it was: nothing was committed, pushed, fetched or configured in the checkout or in a worktree. Refs and configuration changed only inside my clones, and pushes went only to my bare repository. I installed, updated and removed no plugin. I read the owner's `installed_plugins.json` and the installed 0.5.0 copy, and wrote to neither.
- No process of mine is left.

## After the initial review of closure revision05 (control plane, 2026-12-22)

**The verdict stands as returned.** No finding asks for a change of the candidate. S86-01 and S86-02 are `TICKET_DEFECT` in the leaf's release procedure, which runs after integration and which no test, cell or published file reads. S86-03 is `OUT_OF_SCOPE_HARDENING` of ticket 84 and becomes a carried row when this ticket is approved, with the reviewer's notes.

**The route.** `CodeReview.md` §4 item 3 sends a `TICKET_DEFECT` back to the control plane for a new closure revision before any implementation. By the rules that is revision06, a new bundle directory (a frozen bundle is not rewritten, and its manifest names revision 5), the rule-only review before a dispatch of the strict tier, a read-back, a seat that runs every cell again on the new base, and a new initial review, for a change of the procedure's text that leaves every byte of the candidate as it is. The control plane does not choose between the rule and an exception: it puts the choice to the owner (the requirement file records the question and the answer).

**What S86-01 asks of the owner in any case.** The fix runs the push of the development `main` with `--no-verify`. The owner's "A" of order item 0ag covers one push of this release only, the `marketplace` branch, so a second push that skips the check needs the owner's own word.

**A measurement of the control plane for S86-02** (2026-12-22, in its scratch directory, with the reviewer's script of check 14 pointed at a copy of the package of the pin in which all 158 files were rewritten with CR LF, as this host's git writes an install): the lint `LINT PASS`, `show` `READBACK WRITTEN`, `record` `RECORD WRITTEN`, the runner's `check` exit 0 with its five lines, `lookup` `LOOKUP PASS 0`, each line equal to the reviewer's run from the unconverted package. So the tools of 0.6.0 run from an install with CR LF; what such an install fails is only the byte-for-byte proof of step 10. The scratch copy is removed.

**The reviewer's token use** is over the expectation on processed tokens (27654639 against 23000000; output 101959 against 110000). The brief asked for eighteen checks, among them the hook, the package and the release procedure attacked by running them; the two blocking findings came from those.

## The owner's answer and the correction of the release procedure (control plane, 2026-12-22)

**The owner's answer.** The control plane put the route and the push of the development `main` to the owner in one message, with ticket 87's open question. The owner answered "派，票87選A" and then "問題1.2照建議" (`REQ-20261120-044` order item 0ai, which quotes the questions, the options and both answers). Question 1 as recommended is a recorded exception of the owner to `CodeReview.md` §4 item 3 for S86-01 and S86-02 only: the control plane corrects the procedure's text in the leaf, no closure revision is rebuilt and no implementing seat runs again, and a new independent `ticket-review` seat checks the corrected text as the correction review of closure revision05. Question 2 as recommended: the push of the development `main` is run with `--no-verify`, after the owner has seen its dry run, by the owner's own command, that one push of this release only.

**What the control plane changed**, in the leaf only and in the commit that holds this section:

- Step 2 (S86-02): `GIT_CONFIG_NOSYSTEM=1` is added to `iso()`, and one sentence says why (this host's system configuration sets `core.autocrlf=true`).
- Step 6 (S86-01): the dry run and the push of the development `main` carry `--no-verify`; the step says what the hook prints without it and for which leaves, that the owner's confirmation of this push covers `--no-verify` for this one push, that the CI run of the push to `main` fails at the ownership gate step and is expected, and that the tag line passes the hook.
- Step 9 (S86-02): each host CLI command of the smoke install runs through the `iso()` of step 2 with a new `R`.
- Step 10 (S86-02): the copy is the one installed through `iso()`; one sentence says that an install made with this host's own git settings is CR LF and is refused by the byte-for-byte check, so the step proves an install whose git does not convert line ends.
- The leaf's account of its revisions gains two sentences on this correction. The leaf stays revision05.

Nothing else changed: bundle `86-2` (manifest sha256 `a4f013a12d6cd35ab128207c794559b2de7277bd46f69fe0a4cf0ffbef17a0ba`), its confirmation record, the dispatch file and the candidate `586b90b10637d8c3bfb29e4ac5d219519660f91c` are as the initial review saw them. After the change, in the checkout: the lint on bundle `86-2` with `--ticket` the leaf prints `LINT PASS`; `map --check` prints `MAP OK 281`; `lookup` on the leaf prints `LOOKUP PASS 50`.

**A measurement for the change of step 2** (control plane, 2026-12-22, in its scratch directory, removed afterwards): two clones of the local ref `refs/heads/publication-0.6.0` (`c25dfa86b385d50ddbec2b45f19d05c6c03a62d3`), both with an empty home and an empty `GIT_CONFIG_GLOBAL`. Without `GIT_CONFIG_NOSYSTEM`, 158 of 158 files hold CR, and `git config --show-origin` names the system file as the source of `core.autocrlf=true`. With `GIT_CONFIG_NOSYSTEM=1`, no file holds CR and `core.autocrlf` is not set. The measurement is of git alone; whether the host CLI passes the variable on to the git it starts is shown by step 2 itself, whose byte-for-byte check stops the release before any push if the copy differs.

**The next review and its label** (`CodeReview.md` §5): the correction review of closure revision05, by a new independent `ticket-review` seat, run id `R86-2`. It judges whether S86-01 and S86-02 are closed by the corrected text, whether the correction broke anything else of the procedure, and that the candidate is the one the initial review saw. It is the one correction review that closure revision05 has.

## Code review of closure revision05 (correction review), independent `ticket-review` seat

- **Run id:** `R86-2`. **Profile:** `ticket-review`. **Effort:** high.
- **Ticket:** `modules/tickets/workflow-governance/86-wave4-release.md`, revision05; process tier strict. Label: correction review of closure revision05 (`CodeReview.md` §5, rule-review-label), the one correction review of that revision.
- **Candidate:** `586b90b10637d8c3bfb29e4ac5d219519660f91c` on `origin/cp/wave3-86-release2`.
- **Base:** `5308af344368c8ca2591af842973dbf8a5cd7517`.
- **Corrected leaf:** commit `deac49681a917ba4900fd7e6f14fbe4448abd8bc` on `cp/wave3`.
- **Scope:** whether the corrected steps close S86-01 and S86-02, and whether the correction broke or left untrue anything else of the SOP or the leaf. What the initial review found correct stands.
- **Captures:** `.worktrees/86-review2-out/R86-2_*`, each script beside its capture (`R86-2_C1.sh`, `R86-2_C23.sh`, `R86-2_C3b.sh`, `R86-2_C4.sh`; the hook's and the gate's output of step 6 in `R86-2_C3-6a.txt` and `R86-2_C3-6g.txt`; the leaf read at `deac4968` in `R86-2_leaf.md`).

### Verdict

`CHANGES_REQUESTED`. The candidate is unchanged, and nothing but the leaf's text changed. S86-01 is closed: I ran the corrected step 6 against a bare repository, and it shows what it says. S86-02 is closed for what it asked: `iso()` now reads no git configuration, a clone under it has no CR byte, and steps 9 and 10 run the install through it. One new defect is in the corrected step 9. It sends the Codex commands through `iso()`, but `iso()` gives Codex no configuration directory of its own (`CODEX_HOME`), so the step's claim that the install "reads nothing of the owner's configuration" is not assured for Codex. Step 10 also does not say which of the two installs it checks (S86C-01). One sentence of decision 6 still describes step 2's environment without `GIT_CONFIG_NOSYSTEM=1` (S86C-02). Both are `TICKET_DEFECT` in the leaf's text. The fixes change no byte of the candidate, the bundle or any test.

```review-verdict
candidate: 586b90b10637d8c3bfb29e4ac5d219519660f91c
verdict: CHANGES_REQUESTED
round: correction
closure_revision: revision05
reviewer: ticket-review seat R86-2
reviewed_at: 2026-12-22
```

```rework-record
candidate: 586b90b10637d8c3bfb29e4ac5d219519660f91c
round: 3
kind: CORRECTION
verdict: CHANGES_REQUESTED
causes: CONTROL_PLANE_RULE
```

Finding classes (§4): S86C-01 `TICKET_DEFECT`; S86C-02 `TICKET_DEFECT`.

### S86-01 and S86-02

- **S86-01: `CLOSED`.** In a merge of the candidate into `deac4968` (`2c9677e3…`), with `core.hooksPath=.githooks` set in that clone only and `origin` set to my bare repository, whose `main` I first set to `4bd07864`:
  - `git push --dry-run --no-verify origin <I>:refs/heads/main`: `4bd07864..2c9677e3 … -> main`, no `forced update`, exit 0. The push, the same line without `--dry-run`: the same line, exit 0, and the bare `main` moved to `<I>`.
  - `git tag v0.6.0 <I>`, then `git push --dry-run origin refs/tags/v0.6.0`: `SKIP refs/tags/v0.6.0: not a branch`, `PUSH PASS 0`, `* [new tag] v0.6.0 -> v0.6.0`, exit 0. The push printed the same, exit 0.
  - Before those, the same dry run without `--no-verify` was refused, exit 1, and the bare `main` did not move. It printed `REF refs/heads/main 4bd07864… 2c9677e3…`, then `OWNERSHIP_MISSING` and `LOOKUP_MISSING` for 78, 78b and 78c, and `CANDIDATE_EXTRA` lines for the leaves 84 and 86 only. It ended `OWNERSHIP FAIL (16)` and `PUSH FAIL (1)`. Every statement of the step about that refusal is true of this run, and the count equals the first review's.
- **S86-02: `CLOSED`.**
  - Step 2: the leaf's `iso()` line, copied byte for byte (`ISO LINE EQUAL`), runs under `set -eu -o pipefail`.
  - Inside it, from a directory outside any repository, `git config --list --show-origin --show-scope` prints 0 lines.
  - `iso git ls-remote https://github.com/johnnyliu365-sys/software-factory-plugin.git refs/heads/marketplace` prints `bc8a2d2d… refs/heads/marketplace`, exit 0.
  - Two clones of `c25dfa86` (158 files, no blob with CR): through `iso()`, 0 of 158 files hold CR. With the same environment without `GIT_CONFIG_NOSYSTEM`, 158 of 158 hold CR, and the source is `system file:C:/Program Files/Git/etc/gitconfig true`.
  - Steps 9 and 10 now run the Claude Code install through `iso()` and say what step 10 proves.
  - The Codex half of step 9 is the new finding S86C-01, not a reopening of S86-02.

### What I checked and found correct

- **1, nothing but the leaf's text changed** (`R86-2_C1.sh` -> `R86-2_C1.txt`).
  - `ls-remote` prints the candidate on `cp/wave3-86-release2`.
  - The `diff --stat` of bundle `86-2`, its confirmation record and `JAS-86-2.yaml` from `0353a5a0` to `deac4968` is empty (0 bytes), and the manifest's sha256 is `a4f013a1…7a0ba`.
  - Four files changed: the work log, the requirement file, the review record and the leaf.
  - In the leaf, 6 lines changed (6 removed, 6 added): the account of revisions (line 210, two sentences added at its end), the `iso()` line (`GIT_CONFIG_NOSYSTEM=1` added), the paragraph below step 2's script (one sentence added), and steps 6, 9 and 10.
  - Each is a change named in the record's section "The owner's answer and the correction of the release procedure", and every change that section names is in the diff. The leaf holds 0 CR bytes.
- **2, the merged tree** (`R86-2_C23.sh` -> `R86-2_C23.txt`).
  - A disposable clone at `deac4968` merged the candidate with `--no-ff --no-commit`: `Automatic merge went well`, exit 0, no unmerged path.
  - `map --repo . --check`: `MAP OK 281`, exit 0.
  - Merge commit `2c9677e3c910a5c5b8a84ddf0230c3209b09d5c3` (parents `deac4968`, `586b90b1`).
  - `gate --repo . --base deac4968 --candidate 2c9677e3`: `OWNERSHIP PASS`, exit 0.
  - `spec_bundle_lint.py … bundle/86-2 --ticket …86-wave4-release.md`: `LINT PASS`, exit 0. The tree stayed clean.
- **3, step 6 run** (same capture, and `R86-2_C3b.sh` -> `R86-2_C3b.txt`).
  - S86-01 above. Also `gate --base 4bd07864 --candidate <I>` prints the same 16 red lines and `OWNERSHIP FAIL (16)`, exit 1. So the hook judges the range from the remote `main`.
  - `.github/workflows/ci.yml`: `on: push: branches: ["**"]`. The step "Ownership gate of ticket 84" runs `gate --base "$PUSH_BEFORE" --candidate HEAD` as its last command, before "Install development requirements" and "Run the whole test suite". So the CI run of the push to `main` (before `4bd07864`) fails at that step for the same leaves, before the tests: the step's sentence is true.
  - Every branch push runs CI, so `<I>` gets its run when it is pushed to `cp/wave3`. With the bare `cp/wave3` at `deac4968`, the push of `<I>` there through the hook printed `OWNERSHIP PASS`, `PUSH PASS 1`, exit 0: that sentence is true too. A tag push starts no run, because the trigger has only a `branches` filter.
  - Nothing else that step 6 or a later step needs is refused by the hook:
    - the anchor push of step 4 prints `SKIP refs/heads/publication-0.6.0: no ticket tree`;
    - the additive commit of step 8 (14 rows removed, the rows whose `follow_up` is this leaf), pushed onto `<I>` on `cp/wave3`, prints `OWNERSHIP PASS`, `PUSH PASS 1`;
    - steps 7, 9 and 10 push nothing.
- **4, step 2** (`R86-2_C4.sh` -> `R86-2_C4.txt`).
  - S86-02 above. Inside `iso()`, the environment holds only the listed variables, plus `MSYSTEM`, which the shell's runtime adds. None is a `GIT_*` variable other than the three that `iso()` sets.
  - Other sources of configuration on this host:
    - `C:/ProgramData/Git/config` is absent, and the publication commit has no `.gitattributes`.
    - The global and XDG files are replaced by the empty `GIT_CONFIG_GLOBAL`, and `core.attributesFile` would default under `$R/home`, which is empty.
    - The system attributes file `C:/Program Files/Git/etc/gitattributes` is still read, because only `GIT_ATTR_NOSYSTEM` turns it off. It holds only `diff=astextplain` lines for document types, with no `text` or `eol`, and `git check-attr -a` in the clone made under `iso()` prints nothing.
    - So nothing else converts line ends inside `iso()`.
  - Not proved, because I ran no host CLI command:
    - whether the host CLI copies a local marketplace source with git at all;
    - whether it passes its environment on to the git it starts;
    - whether it changes line ends itself.
  - Step 2 as written stops the release before any push if the installed copy differs: the byte-for-byte check fails the three package cases, pytest exits non-zero, `set -e` stops the script, and the text says the release stops before step 3.
- **5, steps 9 and 10 by reading.**
  - For Claude Code, the operator can follow step 9: a new `R`, with `config`, `home` and `home/empty.gitconfig` made as step 2 makes them, `iso()` defined again, and the commands of README section 3 run through it.
  - Step 10 says truthfully what it proves: an install whose git converts no line ends. It also says what it does not prove: an install made with this host's own git settings, which the byte check refuses.
  - For Codex, step 9 cannot be followed as its sentence claims (S86C-01).
  - The other sentences hold: line 181 (a smoke install by the public path, and the chain from that install); line 198 and line 238 of decision 6 (the public path and the other host CLI stay unproved before the pushes); the record line; the rollback paragraph.
  - The manifest's `not_built` entry 4 (from the public repositories and the other host after the pushes, upgrade and session unproved) is still true. No entry of `not_built` and no sentence of the manifest is made untrue.
  - Decision 6's list of step 2's environment is now one variable short (S86C-02).
- **6, the SOP as its operator** (steps 1 to 10, the record line, the rollback paragraph).
  - Every value a step needs exists or is made by an earlier step. `<I>` comes from step 1. `<P>` and `refs/heads/publication-0.6.0` are at `c25dfa86`, and the public `marketplace` branch is at `bc8a2d2d`. The remote `main` is `4bd07864`, as step 6 names it (`ls-remote`).
  - No step contradicts another. Step 6's "as in step 4" covers the dry run first, and its `--no-verify` is said for that one push.
  - No step publishes a version twice, moves `e08e82d3` or deletes or force-moves a ref. Step 5's conditional move of the publication `main` is stated as not a step of this release.
  - The only pushes that skip the hook are step 4's `marketplace` push and step 6's `main` push.

### Findings

| id | severity | class | location | finding | exact fix |
| --- | --- | --- | --- | --- | --- |
| S86C-01 | medium | `TICKET_DEFECT` | leaf, 正式環境移植 SOP steps 9 and 10 | Step 9 runs "each host CLI command" of README sections 3 and 4 through step 2's `iso()`, "so that the install reads nothing of the owner's configuration". `iso()` sets `CLAUDE_CONFIG_DIR` and no `CODEX_HOME`. Ticket 77's isolation, which decision 6 cites, gives Codex its own directory through `CODEX_HOME` (`ci/acceptance/README.md`, "Isolation"; `lifecycle.py` `HOST_VARIABLE`). Nothing in the repository shows that Codex on this host falls back to `HOME` or `USERPROFILE`, so `codex plugin marketplace add` may write the owner's own Codex configuration. Step 10 names "the copy that step 9 installed" and its `installPath`, a field of Claude Code's record, while step 9 makes two installs. | See fix S86C-01 below. |
| S86C-02 | low | `TICKET_DEFECT` | leaf, decision 6, "The installed copy" | The sentence lists the environment of SOP step 2 as ticket 77's isolation: the allow-list, `HOME`, `USERPROFILE`, `GIT_CONFIG_GLOBAL`, `GIT_TERMINAL_PROMPT=0`, `DISABLE_AUTOUPDATER=1` and `CLAUDE_CONFIG_DIR`. Step 2 now also sets `GIT_CONFIG_NOSYSTEM=1`, which ticket 77 did not set, so the sentence no longer describes the step. | See fix S86C-02 below. |

**Fix S86C-01.** In step 9, old:

```text
9. One smoke install through the public path of README sections (3) and (4), into a new configuration directory: each host CLI command of this step runs through the `iso()` of step 2 with a new `R` (a directory that does not exist yet, with its `config` and `home` made as step 2 makes them), so that the install reads nothing of the owner's configuration and its git converts no line ends. If it fails: hold any announcement and report to the owner.
```

new:

```text
9. One smoke install through the public path of README sections (3) and (4), into a new configuration directory: each host CLI command of this step runs through the `iso()` of step 2 with a new `R` (a directory that does not exist yet, with its `config` and `home` made as step 2 makes them, and an empty `$R/codex`), each Codex command as `iso env CODEX_HOME="$R/codex" codex …` (for Codex the configuration directory is `CODEX_HOME`: `ci/acceptance/README.md`, "Isolation"), so that the install reads nothing of the owner's configuration and its git converts no line ends. If it fails: hold any announcement and report to the owner.
```

In step 10, old:

```text
10. From the copy that step 9 installed through `iso()`, run the acceptance test
```

new:

```text
10. From the copy that the Claude Code commands of step 9 installed through `iso()`, run the acceptance test
```

and, in the same step, old:

```text
and step 2 the proof from a local install.
```

new:

```text
and step 2 the proof from a local install. The Codex install of step 9 is checked only by its `plugin list` line of README section 4, not byte for byte.
```

**Fix S86C-02.** In decision 6, old:

```text
`GIT_TERMINAL_PROMPT=0`, `DISABLE_AUTOUPDATER=1`) and `CLAUDE_CONFIG_DIR` a new directory
```

new:

```text
`GIT_TERMINAL_PROMPT=0`, `DISABLE_AUTOUPDATER=1`), with `GIT_CONFIG_NOSYSTEM=1` added (SOP step 2 says why), and `CLAUDE_CONFIG_DIR` a new directory
```

Each old text occurs once in the leaf at `deac4968`.

### Notes (not findings)

- **My first `iso()` run read a repository's configuration.** My first run of check 4 called `iso git config --list` from inside my scratch. The scratch lies inside the checkout, and `iso()` drops `GIT_CEILING_DIRECTORIES`, so git found the checkout and listed its local configuration (read only). I removed that capture and ran the line again from `C:/`. In step 2, `R` lies outside any repository, so this does not apply there. The clones' measurement was not affected: the clone made without `GIT_CONFIG_NOSYSTEM` got CR in every file.
- **A hook pass on an ordinary rejection.** On a push that git rejects as non-fast-forward, the hook printed `PUSH PASS 0` before git's rejection, because git gives the hook no ref. This came from my first step-1 probe, with the bare `cp/wave3` at the work-log commit `48293433`. It is git's order, not a defect.
- **Explicit scope reads the system file.** Inside `iso()`, `git config --system --list` still prints the system file, because an explicit `--system` reads it. A plain read does not.
- **Step 9 does not compare the owner's record.** Step 9 does not repeat step 2's before-and-after check of the owner's `installed_plugins.json`. The fix of S86C-01 keeps the install out of the owner's directories; a check is not required by the brief's question.
- **S86-03 is carried.** S86-03 and the initial review's notes are carried by the control plane, not by this review.

### Residue

- Removed: `merge-R86-2`, `bare-R86-2.git`, `iso-R86-2`, `clnosys-R86-2`, `clsys-R86-2` and two temporary output files under `.worktrees/86-review2-scratch/`, which is now empty.
- Left as it was:
  - Nothing was committed, pushed, fetched or configured in the checkout or in a worktree. `.worktrees/86-review` is at the candidate and clean.
  - Refs and configuration changed only inside my clones. Pushes went only to my bare repository.
  - I ran no host CLI command and installed, updated or removed no plugin.
- No process of mine is left.

## After the correction review of closure revision05 (control plane, 2026-12-22)

**The verdict stands as returned.** S86-01 and S86-02 are closed, and the reviewer ran the corrected step 6 against a repository of its own. No finding asks for a change of the candidate, the bundle or a test. Two new findings are `TICKET_DEFECT` in the leaf's text, each with its exact fix. S86C-01 is in the text the control plane wrote in its correction: it sent the commands of both host CLIs through `iso()` and gave the second one no configuration directory of its own. This is the control plane's slip; it had seen that `iso()` sets only the first host's directory and left the point to the review instead of checking ticket 77's isolation first. S86C-02 is a sentence of decision 6 that the correction left behind.

**What the control plane checked of the section.** `ci/acceptance/README.md` line 79 and `HOST_VARIABLE` of `ci/acceptance/lifecycle.py` name `CODEX_HOME` as the second host's configuration directory. README section 4 of the candidate ends its install with a `plugin list` line. Each of the four old texts of the two fixes occurs exactly once in the leaf at `deac4968`. `rework_report.py` on this record: three rounds, `CONTROL_PLANE_RULE=2`, `DESIGN_UNFORESEEN=1`.

**The route.** `CodeReview.md` §5 gives a closure revision one initial and one correction review, and both are used. §4 item 3 sends a `TICKET_DEFECT` to a new closure revision. The owner's exception of order item 0ai covers S86-01 and S86-02 only. So the control plane integrates nothing and applies nothing: it puts the choice to the owner (the requirement file records the question and the answer).

**Token use of the correction review.**

| Seat | Model | Effort | input | cache write | cache read | output | processed | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `seat:ticket-review/R86-2` | `claude-opus-5-5` | high | 66 | 170176 | 3731725 | 45100 | 3947067 | `WITHIN` (110000 output, 23000000 processed) |

## Disposition by the owner's exception (control plane, 2026-12-22)

**The owner's answer.** The control plane put the two new findings to the owner with three options; the owner answered "A" (`REQ-20261120-044` order item 0aj, which quotes the question, the options and the answer): the reviewer's replacement texts are applied word for word, no further review is run, and the candidate is integrated on this recorded disposition. It is the owner's exception for S86C-01 and S86C-02 only. The reviewer's `review-verdict` block above stays as returned. This section holds no `convergence-disposition` block: the conditions of `CodeReview.md` §5 rule B do not hold, and the control plane does not claim them.

**What the control plane applied**, in the leaf only and in the commit that holds this section: the four replacements of "Fix S86C-01" and "Fix S86C-02", each old text found exactly once and replaced by the reviewer's new text byte for byte (step 9; two places of step 10; one sentence of decision 6). Nothing else of the leaf changed. After the change, in the checkout: the lint on bundle `86-2` with `--ticket` the leaf prints `LINT PASS`; `map --check` prints `MAP OK 281`; `lookup` on the leaf prints `LOOKUP PASS 50`.

**A measurement for S86C-01** (control plane, 2026-12-22, in its scratch directory, removed afterwards): `iso env CODEX_HOME="<dir>/codex" codex --version`, with `iso()` as the leaf has it, exits 0, and the host CLI names the given directory as its home in its own output; the listing of the owner's own directory of that host CLI is the same before and after. Only the version command was run; no marketplace and no plugin was added.

**Findings and where each goes.**

| finding | class | disposition |
| --- | --- | --- |
| S86-01 | `TICKET_DEFECT` | closed by the corrected step 6 (correction review) |
| S86-02 | `TICKET_DEFECT` | closed by the corrected steps 2, 9 and 10 (correction review) |
| S86C-01 | `TICKET_DEFECT` | the reviewer's exact fix applied word for word; not reviewed again (the owner's exception, order item 0aj) |
| S86C-02 | `TICKET_DEFECT` | the reviewer's exact fix applied word for word; not reviewed again (the owner's exception, order item 0aj) |
| S86-03 | `OUT_OF_SCOPE_HARDENING` | carried to the requirement file at integration, for ticket 84 |

**What admits the candidate.** Candidate `586b90b10637d8c3bfb29e4ac5d219519660f91c`, unchanged since the initial review, with no finding of either review on it. Integration is by hand, as for tickets 83 to 85; it is admitted by the owner's answers of order items 0ai and 0aj and by nothing else. The release procedure of the leaf starts after it, and every push of it stays the owner's own command after its dry run.
