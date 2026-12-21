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
