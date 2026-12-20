# Control-plane work log — Software Factory (formerly Johnny_AI_Skill)

Repository: `johnnyliu365-sys/Software-Factory` (private), branch `cp/wave3`. Local checkout: `C:/Users/User/Desktop/Johnny_AI_Skill`.

This file lives in the repository, so it is versioned and the pins are checked by the repository's own `index_pins.py`. Rule for whoever resumes: this log holds pointers and pins. The content of every decision lives in the pinned files. After compaction, run the pin check below first. If any row drifted, read that file before acting, and do not trust a summary's wording.

```text
py -3.11 skills/johnny-project-takeover/scripts/index_pins.py --check --root . doc/handoffs/2026/workflow-governance/control-plane-worklog.md
```

Run it from the repository root.

## Pinned index

| id | kind | state | revision | digest | leaf |
| -- | ---- | ----- | -------- | ------ | ---- |
| agents | governance | open | git:46264b9a55ab50f26f5adb4a869fcfed43266ac3 | sha256:3681fc50dcd086c4a9cac517e8f239ba5f8205d534d1cbc1df98b29a395c647a | AGENTS.md |
| workflow | governance | open | git:c2bccb7c0c8de9719cb48c40e49169bc9a2b777b | sha256:e090c065a26c4131aedf737a0161ce2cd62500bcc33a41b15d706acc8a8dba6e | Workflow.md |
| codereview | governance | open | git:9ae502de5dbbf7e36b39179bcfbbc0a1d380519e | sha256:7665a6e41aba778fb873435841197bd2db2b2fb3a4e062bb78af088d6114dff9 | CodeReview.md |
| req043 | requirement | open | git:a9006f14637b3797e09af1035d2f9bd36ba2216d | sha256:b525b82bfa518c6074ebb808add11b0382a4fff404f01c90ccf98fb0e79dba46 | doc/requirements/active/2026/workflow-governance/REQ-20261103-043.md |
| req044 | requirement | open | git:8db57df63ce8eaed912050092c3e9dff195be789 | sha256:2cbc16d04ef3762355786cab596c02d8e70f89bb66492c346114ba9aa079ad11 | doc/requirements/active/2026/workflow-governance/REQ-20261120-044.md |
| req045 | requirement | open | git:96792d116d414ca618f471d38bf036438cd37622 | sha256:e46179a193a89de0e4e198b275afbcdaedc0acbebdb4a0713ca6cded383505f3 | doc/requirements/active/2026/workflow-governance/REQ-20261120-045.md |
| tickets | index | open | git:7fa2b17fe570d06ab74cb20912b80b8e4516b758 | sha256:b760771a3b52c56db5485b29f96df572a0ba8ef1a924a4a4d63f513d62f9e495 | modules/tickets/workflow-governance/README.md |
| t71 | ticket | open | git:0cfb563b20667af140e21f9d61a8e272aa382466 | sha256:5113d014656bfe1ea805f7edde7a2740699094145abb3213a584bf5a5e77ca41 | modules/tickets/workflow-governance/71-publication-0-5.md |
| t71review | review | open | git:68795ea281ffdb8a6f7b4340bf9bfc9ef949d108 | sha256:9a86b7e900064523ba14dc700d4458bf2ef9337b32df71c594d8b1f7b3761fe5 | doc/reviews/workflow-governance/71-publication-0-5-ticket-review.md |
| t79 | ticket | open | git:efa03a7edd6a1a8a9077959228307fc70ac68fa0 | sha256:06b34754e6f2bd2254d6da8729c94321970b484464754bf2a82344753e47f7e5 | modules/tickets/workflow-governance/79-read-only-lookup-goes-to-the-leaf.md |
| integration | record | open | git:2f11ec6469b1078b139730effdc61a43e4a84600 | sha256:821e8bbf01d4f6ce24efa6175601de4d3a576bd2b178f7012490e89a49234c94 | doc/reviews/workflow-governance/wave3-integration-2026-11-18.md |
| expectation | state | open | git:9ed4ae715cbba28bc3a7d138b389ff99b1c510d3 | sha256:65f3ba13d08cddeae628f5b85bd57618f93f3ff7730af673df7c3421208318d5 | doc/handoffs/2026/workflow-governance/usage-expectation.json |
| t77 | ticket | open | git:fe0b12450eac4a1d13ad018df127ccecedf545ea | sha256:60cff066493b4d3ebfe2e5233a9b4a01d3fd05728254749c94023bc6fe9f1456 | modules/tickets/workflow-governance/77-acceptance-0-5-0.md |
| t77record | record | open | git:2c8626d34f1e196feaef2f6dd74104e0ce21b7ef | sha256:ae3f2fc45ce3553ed770c0a9aa9cd442516981d47ef6c286aabdfc85e76ca2f6 | doc/reviews/workflow-governance/77-acceptance-0-5-0-record.md |
| t80 | ticket | open | git:2a34bce4d267c8655f23e440f0486297ffbb1beb | sha256:fa2668353870a941eb69862250a5acdbaf934a4a2c945510d9fa8dbbc1c86e3b | modules/tickets/workflow-governance/80-lookup-through-the-index.md |
| t81 | ticket | open | git:7bbc28f63541e461eacccb7057f1aac12bba0f1e | sha256:a372e81107b6e95cca035c50cb0861d3f835652ae1b4aa925dc60bd620d2f01a | modules/tickets/workflow-governance/81-old-and-new-do-not-fight.md |
| t82 | ticket | open | git:c08ccc84df233d19fda9ef276d83c429894e02bf | sha256:7478f1f4c5558c206c58e6c8faa8d9121f59297af9b99878102db82944c5f77c | modules/tickets/workflow-governance/82-session-hook-points-to-the-index.md |
| t82ticketreview | review | open | git:b4c4b6b3974aa16f3e2b50d9c0483d7d9cfd9be1 | sha256:1d433de913abc0ebf90089421a9cf0ef0fa776ebed7ce81f0aaf74af5a643e29 | doc/reviews/workflow-governance/82-session-hook-points-to-the-index-ticket-review.md |
| t82review | review | open | git:8f49e10cd6d7895e84191afa9f047a14d5c94474 | sha256:090dc5eb92914c77d431eaca81aaaf7281a7985ba109191b78ee3c95e8cf52e2 | doc/reviews/workflow-governance/82-session-hook-points-to-the-index-code-review.md |
| integration3 | record | open | git:2f11ec6469b1078b139730effdc61a43e4a84600 | sha256:821e8bbf01d4f6ce24efa6175601de4d3a576bd2b178f7012490e89a49234c94 | doc/reviews/workflow-governance/wave3-integration-2026-11-18.md |
| release | runbook | open | git:d7623817149f5625b5998d5f3df00a1fc20f5b2e | sha256:fa666771742b6c84c3c7ca63013f190971d4a128b52a04451ec7e8041f163a6f | doc/runbooks/release.md |
| installguide | runbook | open | git:c593a94511913192f27616748ced26f625f8aab3 | sha256:dd85fa1180fade7f0f16e87fa41ffdec86683920b2891badb76409342f9979a9 | doc/runbooks/install-guide-0.5.0.md |

## Gate script pins

`index_pins.py` pins only `.md` and `.json` leaves, so the gate scripts are pinned here by the same rule: the commit that last changed the file, and the sha256 of its bytes at that commit. To check one, run `git log -1 --format=%H -- <path>` and `git show <commit>:<path> | sha256sum`.

| script | revision | sha256 |
| --- | --- | --- |
| skills/johnny-project-takeover/scripts/dispatch_lint.py | 78810fa6ca29fe6463efadc530547c52d93b4916 | f600bb7e0c51b91e0d52423d39d2976ed94b96fb1456b8e71d962426e135ec1a |
| skills/johnny-project-takeover/scripts/evidence_gate.py | 9ed4ae715cbba28bc3a7d138b389ff99b1c510d3 | 50318e437ad5d1050ffff60ba92a1e0c8e39a2ce39f2baa4a08c33961fd7503a |
| skills/johnny-project-takeover/scripts/usage_report.py | 9ed4ae715cbba28bc3a7d138b389ff99b1c510d3 | 85d7fe4e633699c6bb742d7d5b93cb48fd528aa183798b69b7fbbb661a287bd0 |
| skills/johnny-project-takeover/scripts/rework_report.py | 06667834c7098ba3702cc7da8740ff5336a9ea1d | ef79b719f94958e94a04b76e1d0b145c704b2c88ea37865061695513ea477179 |
| skills/johnny-project-takeover/scripts/integrate.py | 64010e6e88bc6af176f113e86fea615b36ed0b05 | 125573d541c812597c0249d823b8b841f48b67fd283b610f655402a8c288f199 |

## 2026-12-10 stage summary (pointers only)

This section stands above the summary of 2026-11-27, which is kept for history. Every owner decision since then is quoted verbatim in REQ-044 (order items 0e to 0p and the rows of "Owner decisions"). Read them, not this summary.

**State at the end of 2026-12-10**
- **Wave 4 so far:** tickets 78, 78b, 78c, 83 and 84 are `INTEGRATED` (row `integration`, sections "Ticket 78" to "Ticket 84"). Ticket 84 revision03 (`234ba568`) is merged at `47cb9246`; its code-review record is `doc/reviews/workflow-governance/84-change-goes-to-the-owning-ticket-code-review.md` (two rounds: `CHANGES_REQUESTED`, then `APPROVED`).
- **The ownership gate binds in CI.** From `47cb9246` on, every push to any branch runs the step "Ownership gate of ticket 84": a new leaf, or a leaf whose boundary grows, needs its ownership-lookup block, and `modules/tickets/ownership-map.json` must be fresh. Before a push that changes a leaf, run `map --repo . --check` with `unreleased/skills/johnny-project-takeover/scripts/ticket_ownership.py`, and `map --repo . --write` when it exits 1.
- **H1 is done (2026-12-10).** The owner ran `git config core.hooksPath .githooks` in this checkout, and the refused `--dry-run` push is in the integration record (section "Ticket 84", row H1). From now on every `git push` from this checkout runs the ownership gate first. For a new branch the hook judges only the last commit (order item 0m (3)), so a throwaway branch for a C2 or H1 step is one commit. Read `git config --get core.hooksPath` first on resume: `.githooks`.
- **Order after ticket 84** (REQ-044, "Order"; order item 0q, owner "A", 2026-12-10): the reopened ticket 83 first, with the mutation patches, the red step at the base, its carried rows and the runner names; then ticket 85 (the read-back generator and the refusal of a dispatch without a confirmation on record); the seat-cost rules ticket (T19 levers (1), (7), (8), with order items 0o and 0p); T23 stage 1; the installer of T9; T2 with T4 (f); the Claude listing; the Codex listing. Ticket 75's wording follows ticket 84 ("3B"). Ticket 84 is reopened for the push hook's second check and the notes of its code review (order item 0n).

**Open with the owner** (ask before acting)
1. Answered on 2026-12-11 ("C", REQ-044 order item 0r): the refusal of a dispatch without a confirmation binds at the runner's `check` (the reopened ticket 83) and at push and in CI (the reopened ticket 84). The reopened ticket 83 fixes the form of the confirmation record, because it comes before ticket 85. Done since: revision04 and bundle `83-2` drafted (seat D83-2), the rule-only review RR83-2 applied as revision05, the read-back answered by the owner on 2026-12-11 ("AAAA" and "可以的話直接盡量前進到1.0版", order item 0s), revision06, bundle `83-2` frozen, its confirmation record written by hand (`doc/handoffs/2026/workflow-governance/bundle/83-2.confirmation.json`), and the ticket dispatched as `doc/handoffs/2026/workflow-governance/dispatch/JAS-83-2.yaml` to an `implementation-standard` seat in `.worktrees/83-reopen` (run id `JAS83-2`). The seat returned candidate `6ac8a4e08bbb29247660b724d2526b18d2185e5f` on `cp/wave3-83-reopen` (CI 48731162658 green). The initial code review of closure revision06 (seat R83-3) is `CHANGES_REQUESTED` with four findings, S83R6-01 to S83R6-04; S83R6-02 is a `TICKET_DEFECT` in the reference's reading of pytest's output, so `CodeReview.md` §4 item 3 asks for a new closure revision. The record and the disposition are in the ticket's code-review record. Done since: revision07 of the leaf and bundle `83-3` drafted (seat D83-3, commit `99c03430`, 狀態 `CONVERGENCE_REPLANNED`); the rule-only review RR83-3 (`CHANGES_REQUESTED`, eight findings with exact fix texts) applied as revision08. The owner answered the read-back of revision08 on 2026-12-13 ("1B", "2A"; REQ-044 order item 0u): the plain sentences as sent, the base merge by the control plane; no further revision. Dispatched: base `609883fb16728ade6e0768b28188a527c7241332` (branch `cp/wave3-83-3-base`, worktree `.worktrees/83-3-base`, the control plane's, not pushed), RED0 by hand `11 failed, 180 passed`, bundle `83-3` frozen, its confirmation record written by hand, `JAS-83-3.yaml` to a new implementing seat (run id `JAS83-3`, out directory `.worktrees/83-reopen-r08-out`). The seat returned candidate `d264e2a462f20667b6158ef6ddf53d448cf8f0ca` (CI 49142713043 green). The initial code review of closure revision08 (seat R83-4) is `CHANGES_REQUESTED`: two `EVIDENCE_DEFECT` findings (S83R8-01, the patch M27 does not parse; S83R8-02, one unit case for two equal summary headers) and three `OUT_OF_SCOPE_HARDENING` findings carried to a later revision of the reference (S83R8-03 to S83R8-05; `PYTEST_ADDOPTS` among them, told to the owner). The four findings of revision06 are closed. The correction (seat `JAS83-4`, candidate `a5d022fa8d3154d64c0609be46963c02c7c05e7a`) was approved by the correction review (seat R83-5, `APPROVED`), and the reopened ticket 83 is `INTEGRATED` at `9a8674e04cd79a06814ccbdca293c68027c3745a` (CI 49171090236 green; zero new red). From that commit on, `check` and `install` refuse a bundle without a matching confirmation record. Two carried rows were added to REQ-044 (a later revision of the runner; a later revision of the reference, S83R8-03 to S83R8-06). The owner answered on 2026-12-14 ("1A", "2A"; REQ-044 order item 0v): the read-back sentences are a key of the manifest, so ticket 83 is reopened once more before ticket 85, with the two carried rows, and with layer (1) of order item 0o as far as a seat can read its model and effort (measured: the effort yes, by an environment variable; the model only from the host's record files). Done since: revision09 of the leaf and bundle `83-4` drafted (seat D83-4, commit `324bd1a1`, schema 3, 狀態 `PLANNED`, reopened from `INTEGRATED` at `9a8674e0`); the rule-only review RR83-4 (`CHANGES_REQUESTED`, twelve findings with exact fix texts) applied as revision10. The read-back of revision10 was answered on 2026-12-16 ("1A", "2A", "3A" and a remark on model names; REQ-044 order item 0w): nothing changes in the leaf or the bundle. RED0 by hand at the base `41b31720` (267 cases, `63 failed, 204 passed`, the failed set equal to the bundle's sentences); bundle `83-4` frozen, its confirmation record written by hand; dispatched with `JAS-83-5.yaml` to a new implementing seat (run `JAS83-5`) in `.worktrees/83-reopen2` on the branch `cp/wave3-83-reopen2`, 狀態 `IN_PROGRESS`. The seat returned candidate `f9f7e0227d68622ea90a66d42204626e9c319459` (CI 49707660049 green); the control plane verified the return with every one of the 49 mutation patches and captures read. The form of the rule on model names was answered by the owner on 2026-12-16 (order item 0x: the rules hold the standard of assignment only; the provider's current model tiers are looked up before each seat, and a change of model waits for the owner's agreement); the first lookup found no newer model in either seat's tier. The initial code review of closure revision10 (seat R83-6) is `APPROVED`, with two `OUT_OF_SCOPE_HARDENING` findings (S83R10-01, S83R10-02) carried with the residue notes of RR83-4 in one new row of `REQ-20261120-044`; the record's `rework-record` round is 6; 狀態 `REVIEW_APPROVED` (commit `f98e4058`). The second reopening is `INTEGRATED` at `4c32c3ac6f8a99e07332e696be57b63a8323abdf` (full suite `1 failed, 3566 passed, 8 skipped`, zero new red; CI 49736033485 green; row `integration`, section "Ticket 83, reopened a second time"). The two carried rows of closure revisions 06 and 08 are marked done and the release row S83R-17 names what revision10 adds. From that commit on the control plane's checkout holds a lint and a runner that read schema 3, and `check` prints the `EFFORT` line. Ticket 85 (the read-back generator) is drafted: revision01 and bundle `85-1` (schema 3, 55 cases, 55 sentences) by seat `D85-1`, committed at `7f5e4cd9`, 狀態 `PLANNED`; its record is `doc/reviews/workflow-governance/85-read-back-generator-ticket-review.md`. The seat was started before the owner answered the question on long read-backs, which the owner was told. The owner answered its three questions on 2026-12-18 ("1A2A3B", order item 0y, commit `e228afe6`): the change-record field of T22 (6)(a) goes with the reopened ticket 84; a long read-back is the whole generated file with a hand-written summary by groups, marked as not reviewed; the fixed words of the read-back follow `sentence_language`, Traditional Chinese and English first. The owner also wrote "派工後上去git更新issues進度": after ticket 85 is dispatched, update issue #16, and issue #17 where a milestone moved; ask the owner once whether this holds after every dispatch. Seat `D85-2` revised the leaf and bundle `85-1` to revision02 for the third answer (commit `6da4c972`; 65 cases, 65 sentences, 28 mutations; fixed words in `en` and `zh-Hant`; a third language is refused with `LANGUAGE_UNSUPPORTED`, which rests on the brief and not on the owner's words). The rule-only review `RR85-1` returned `CHANGES_REQUESTED` with sixteen findings; all sixteen exact fixes are applied as revision03 (commit `18da59bd`; 67 cases, 67 sentences, 28 mutations; manifest sha256 with `<AT_DISPATCH>` still in: `d69a03eda0f09c24a461fae0ad1ff29ba0d0ce909264952b8ede73ae207209a3`); no further review round (L-19). The owner answered the review's three questions on 2026-12-18 ("1A2A3B", order item 0z, commit `9440e51a`): a third language is refused, as drafted, now by the owner's decision; a row of the owner's words shows the quotation alone, as drafted; the read-back ends with one more line saying that any reply is recorded word for word as the confirmation ("你對這份讀回的任何回覆，都會一字不改地記成你的確認。", and an English line for an English bundle). Seat `D85-3` revised the bundle and the leaf to revision04 (commit `984196da`; 68 cases, 68 sentences, 31 mutations, 12 quotations, 10 not-built entries; the English line on replies is the seat's wording). Bundle `85-1` is frozen at commit `bea4d334`: `base` `984196da1dc4fa103ae5a5f288176443a52c6814`, `branch` `cp/wave3-85-readback`, manifest sha256 `758c6fb6a2cff10b57a282dde20cd64566b0eacd51bd91d361faf50d170a8f4d`, `LINT PASS`. The read-back was made by hand in the reference's layout (`.worktrees/85-readback/READBACK-85-1.md`, not tracked: 192 lines, 24164 bytes, sha256 `45f0bb0263cb3cbf85cf34c39b0bc1ff361ff042acb965a729d8ac9f52c19105`, made by the scratch script `readback85.py`) and given to the owner on 2026-12-18 with a summary by groups and the by-hand table. The owner answered on 2026-12-20: "解決後有進度才更新" (order item 0aa): by order item 0t (2) it is the confirmation; on the issues it means an update when something is settled and there is progress, not at every dispatch; the control plane told the owner its reading and that it updates issue #16 once at this dispatch (the old body is kept in the scratchpad so that the update can be taken back). Ticket 85 revision04 is dispatched at commit `5fa9ec46`: `85-1.confirmation.json` by hand, RED0 `68 failed`, `RED VALID` (`.worktrees/85-cp-out/`), the leaf's state row `IN_PROGRESS` with the manifest's digest, `JAS-85-1.yaml` (`LINT PASS`), the worktree `.worktrees/85-generator` on `cp/wave3-85-readback` at `984196da`, out directory `.worktrees/85-generator-out`, run id `JAS85-1`, an `implementation-standard` seat (the model lookup of order item 0x made on 2026-12-20). Next, when the seat returns: read the receipt, every step line and every mutation patch (not a count of `MUTATION RED` lines); append the `USAGE` cell and rerun E1 only; the code review by a new `ticket-review` seat (model lookup before it; its brief names RB, MH and the English line on replies); the disposition; the integration by hand in a fresh clone (full suite under the host lock); the records; issue #16. Owner decisions 2026-12-20 ("1A2A3A", order item 0ab), from a field record of another project written only in generic form: T23 gains point (10), the running product reports its build commit and environment and a check after each deployment compares them (stage 1); what wave 4 has built is released as a new version once ticket 85 is integrated, before the seat-cost rules ticket (a release ticket of its own, version number confirmed by the owner in it; ticket 85's release row is added to the carried rows at its integration); T16 gains point (4), a statement that something is done names its evidence; T18 holds the field record. The owner asked "這有保證產出穩定的軟體嗎?"; the answer given is no, with what a program does guarantee and what it does not (order item 0ab). Owner decisions 2026-12-20 ("1A", "2A", then "3A", order item 0ac), after the owner asked what stable output still lacks: theme T24 is new (a record for each defect found after integration, a fix that starts from a failing test and is refused by the bundle lint without one, a count per gate), one small ticket after the release; until then the control plane keeps this repository's records by hand (none so far); T23 gains point (11), the owner's main journeys as end-to-end tests at every integration and after each deployment (stage 1); T18 gains point (6): on the next two tickets that add code, ticket 85 the first, run an automatic mutation or branch-coverage tool once on the candidate, outside the evidence and refusing nothing, and record time and findings. The test environment holds no such tool (pip list, 2026-12-20): installing one is a download, so ask the owner first, naming the package and its source. The order of wave 4 from here on: ticket 85, the release, the ticket of T24, the seat-cost rules ticket, the reopened ticket 84, T23 stage 1 (with T23 (10) and (11)), T9 installer, T2 and T4 (f), the two listings. Owner remark and decision 2026-12-20 ("進度有點太慢了"; "A", order item 0ad): practice from now on, no new ticket: measure the least certain thing first in the real environment; show the owner a sample and ask every question in one round before a draft; draft the next ticket while the current one is implemented; after the release, try a probe ticket two or three times on a real project before any gate on layers is built. The release ticket (86) is being drafted by seat `D86-1` in parallel with ticket 85's implementation (brief `.worktrees/86-draft-out/D86-1_BRIEF.md`, not tracked; model lookup of order item 0x made on 2026-12-20): its report holds every owner question at once and a sample release note; put them to the owner in one round before the rule-only review. Seat `D86-1` returned: ticket 86 revision01 (`86-wave4-release.md`, version 0.6.0 proposed) and bundle `86-1` are committed at `7fa2b17f`, with the map rebuilt at `71ab3684` (the map is built from tracked leaves: run `map --write` after `git add` of a new leaf, not before; the first push was refused with `MAP_STALE`). Record: `doc/reviews/workflow-governance/86-wave4-release-ticket-review.md`. Nine questions were put to the owner on 2026-12-20 in one round, with the control plane's recommendations 1A 2B 3C 4 (confirm the line) 5B 6A 7A 8A 9B; after the answer: the REQ row (order item 0ae), one revision by a new drafting run for every answer that changes the draft, then the rule-only review, the read-back, and the dispatch only when ticket 85 is `INTEGRATED`. Ticket 85: seat `JAS85-1` returned `COMPLETED` (candidate `ec4b41a1`, CI run 50601272763 green, usage `WITHIN`); the control plane read all 31 patches; the initial code review `R85-1` returned `CHANGES_REQUESTED` with four `IMPLEMENTATION_DEFECT` findings (S85-01 line separators in the reopening reason, S85-02 standard error not ASCII, S85-03 an annotated tag as the base, S85-04 P0 source type) and two hardening notes (S85-05, S85-06), recorded with the disposition at commit `78937c4e` (`doc/reviews/workflow-governance/85-read-back-generator-code-review.md`). The correction round runs: a new seat `JAS85-2` in `.worktrees/85-generator` (brief `.worktrees/85-generator-out/JAS85-2_BRIEF.md`; the first round's captures kept in `.worktrees/85-generator-out-round1/`). When it returns: read the receipt and every patch that was written again, append its `USAGE` cell, rerun E1; then the correction review by a new `ticket-review` seat (worktree `.worktrees/85-review` moved to the new candidate by the control plane, or a new one; model lookup before it); then the disposition, the carried row for S85-05, S85-06 and the notes, the integration by hand, ticket 85's release row, issue #16. Still open with the owner (asked 2026-12-20): the nine questions of ticket 86; consent to install `cosmic-ray` and `coverage` from PyPI into a throwaway environment for the measurement of T18 (6). Issue #16 gets these decisions at ticket 85's integration (the owner's rule of 2026-12-20: update when something is settled and there is progress). The reviewer's notes (among them: the runner does not renew the host lock while a cell runs) are carried to `REQ-20261120-044` when the ticket is approved. The owner's second line is read as leave to go on towards 1.0 without stopping where no owner decision is needed; it confirms no later ticket's read-back (order item 0s, (b) and (c)).
2. Answered on 2026-12-11 ("AAA", REQ-044 order item 0t): (1) ticket 85's read-back is assembled by a script without a model call, from one plain-language sentence per acceptance test that the drafting seat writes into the bundle and the rule-only review judges; (2) any answer of the owner to a read-back counts as the confirmation, quoted word for word, with the control plane's reading told in the next report; (3) the reopened ticket 84 stands after the seat-cost rules ticket and before T23 stage 1. Ticket 85 is drafted after the reopened ticket 83 is integrated. The behaviour of a host hook that times out is measured on this host before the reopened ticket 84 is drafted.
3. The correction review's note on a bare repository given as `--repo` was reported to the owner on 2026-12-10 and is carried to the reopened ticket 84 (REQ-044, "Carried from wave 3", row "ticket 84 code review (notes)"). No binding reaches the case.

**Practice kept**
- The control plane's commit trailer is `Claude Fable 5.2`; a seat's trailer names the model that did the seat's work.
- Money: until the seat-cost rules ticket is integrated, amounts are given to the owner by hand in reports and are not written into the repository (order item 0p).
- A correction seat and a second review are started as new agents with the same profile, not by continuing the first one. A review request says to read remote refs with `git ls-remote` and not to fetch.
- Each C2 push (a throwaway branch with a bad leaf, pushed with `--no-verify`) waits for the owner's confirmation, and the owner deletes the branch afterwards.
- Session scratchpad tools of this stage (may be cleared by a reboot): `t84_review1.py`, `t84_approved.py`, `t84_integrated.py`, `integ84.sh`, `x84.py`, `seat_usage.py`, `append_usage.py`.

## 2026-11-27 stage summary (pointers only)

This section replaces the "late evening" summary of 2026-11-26 below, which is kept for history. Every owner decision of the day is quoted verbatim in REQ-043 (rows dated 2026-11-27) and REQ-044 (Owner decisions, themes, order notes 0c and 0d). Read them, not this summary.

**State at the end of 2026-11-27**
- **0.5.0 is released.** Publication repository `johnnyliu365-sys/software-factory-plugin` (renamed by the owner): `plugin-v0.5.0` and `main` at `e08e82d3373547a5448040638fb22b1810dc9cf3`, branch `marketplace` at `bc8a2d2d2155ebcf3f04770c37a4dd41662036d7` (one file, the marketplace). Development repository: `publication-0.5.0` at `e08e82d3`, annotated tag `v0.5.0` (object `2c48384a`) on `68afa9e2`, `main` at `4bd07864` (CI 45946467702 green on both jobs). Every push, its readback, the fresh-clone verification and the owner's smoke install on both hosts are in row `integration3`, section "Release of 0.5.0".
- **Ticket 77** was reopened (revision05, revision06) after cloud run 1 failed at `build`, integrated at `34583ba2`; cloud run 2 (45941477324) passed ten of ten (row `t77record`). Rework report over the wave-3 records: 17 tickets, 38 rounds.
- `cp/wave3` is ahead of `main` by record commits only (from `c593a945` to this one). A fast-forward is not urgent; when it is wanted, show it as a runnable block once CI on the tip is green.
- The development repository stays public until three things are done (REQ-043, 2026-11-27 "A"): document-only commits do not run the suite; the two development-repository URLs in `ci/acceptance/lifecycle.py` move or retire (reopens 77); the install guide gets a home an outsider can open.

**Found on 2026-11-27, recorded in REQ-044 and the release record**
- **Codex desktop app and hook trust.** Settings, 程式設計, 掛鉤 lists the plugin's hook with 信任 / 全部信任. The app does not prompt; a trust given in the terminal did not hold for the app (it showed pending), and pressing 信任 rewrote `trusted_content_hash` while the terminal stayed `Completed`. The P0 answers in the desktop app show the answer came from the plugin's rules file, not that the hook ran; no local file records a desktop hook run. The 0.5.0 README section 4 is wrong about this (fixed only in the next version; ticket 82 owns it); the install guide is corrected (rows X0, X1, X3, section 5a).
- **First outside install** (Store version of the Codex desktop app, an old plugin present): installed only with live help, eight obstacles (REQ-044 T18, first data for measurement (3)). The installer's own app has the 掛鉤 page; he should trust the hook there.
- **Hosts' documentation** (looked up, untested; REQ-044 T9): Claude has Customize, Plugins, Add marketplace, and a directory with review; Codex's directory does not accept plugins with lifecycle hooks; `codex plugin list` without `--marketplace` hangs (known issue).
- **Publication layout risk**: the publication repository's default branch carries the package's own marketplace file, pinned to forty zeros; adding the marketplace by repository, or a directory listing, would read it. Fix before any listing (ticket 71 owns the layout).

**Decisions of 2026-11-27 (owner's words in the REQ rows)**
- REQ-044 T4 rule (d) rewritten: a ready command goes in a runnable block and the owner presses it; a waiting one is copy-only with its condition (memory `pending-actions-not-runnable`).
- T22 (ownership map, a guard counts only if it refuses, several lines and sessions, the remote as root, (g1) to (g4) for a separate governance branch); T13 (a cell is bound to the digest of its inputs; CI is the backstop); T9 (installing must not need a terminal: a directory listing and one sentence in the chat; on Codex one marked line in the global instruction file after the user's yes, which changes the decision of 2026-11-26); T2 (two field records, the known-content table and a read-only project check with fixed states) and T4 rule (f); the generic lesson on evidence, corrected by measurement.
- **Wave 4 order** (order notes 0a to 0d): ticket 78 first if still wanted; then (1) the bundle format T20 with T22 (2) refusing; (2) the installer of T9, written as a bundle and compared with ticket 82; (3) the project check of T2; (4) the Claude directory listing, after the publication default-branch fix; (5) the Codex listing (a build without the hook, the global instruction line, a test of whether the Codex desktop AI may run the plugin commands). Then T13 to T15 and the rest.

**Open with the owner** (ask before acting)
1. Issue #16 is not yet updated with the afternoon of 2026-11-27: T9 rewrite, T2 mechanism and both field records, T4 (f), the outside-install data, order 0d, the evidence correction, the Codex desktop trust finding.
2. The test in the owner's Codex desktop app: ask it to run `codex plugin list --marketplace software-factory --json` and `codex plugin marketplace upgrade software-factory`, and report what it asked to approve. It decides item (5) of the order.
3. When wave 4 starts. On "start": look up the owning tickets (T22, by hand until the gate exists), write the ticket, show the read-back (T21 rule (0)), then dispatch.

**Outside the repository, handed to the owner**
- `C:/Temp/claude/sf-known-content.zip`: `known-content.tsv` (every path and version digest of this repository's history, 9,224 rows, digests after line endings are normalised), the read-only `classify.ps1` (tested on a small made-up folder only) and a README in Chinese, for the owner's other project. The list holds 21 old paths of this repository's own history that contain the other project's name in lower case; they were public already.
- Advice only, nothing done there: the other project's evidence (about 8.5 GB, 5.65 GB distinct, about 0.8 GB compressed) and its governance leftovers. Its name and numbers stay out of this repository.

**Practice kept**
- The commit trailer names the model at work: `Claude Opus 5.5` from 2026-12-01 (the owner switched the model); it was `Claude Fable 5.2` on 2026-11-26 and 27.
- Pins: run `index_pins.py --write` after the commit that changes a pinned leaf, then commit the work log alone; a write before the commit pins the previous commit and leaves drift.
- Session scratchpad tools used on 2026-11-27 (may be cleared by a reboot): `make_dispatch_77d.py`, `integ_one.sh` (trailer edited to the current model), `seat_usage.py`, `append_usage.py`, `record_approval.py`, `release_record.py`, the parity report `parity-fe0b1245/report.jsonl`, the cloud reports `cloudrun-45920193720/` and `cloudrun-45941477324/`.

## 2026-11-25 stage summary (pointers only)

**Branch tip:** `cp/wave3` at `fbff6742`, pushed. Nothing is left unpushed. The work is paused at the owner's request ("等等。先暫停。做個階段總結"). No seat is running. The rule-only review of ticket 71 revision03 was stopped mid-way and is to be rerun.

**Wave 3 (需求 1, REQ-043, issue #3):**
- INTEGRATED: 65, 66, 67, 68, 69, 70, 72, 73, 74, 75, 76.
- Ready to dispatch: 79, at revision03, rule-only review done (row `t79`).
- In revision: 71, revision03 (row `t71`; its revision02 review is row `t71review`).
- Not yet written: 77 (acceptance) and 78 (Level 2 code and `.codex-plugin` retirement).
- First rework report over 11 tickets: 21 rounds; CONTROL_PLANE_RULE 5, RETURN_UNTRUE 2, DESIGN_UNFORESEEN 2, IMPLEMENTATION_DETAIL 8.

**Other requirements:**
- Wave 4: 需求 2, REQ-044, issue #16; seven themes T1 to T7, owner-approved.
- 1.0 enterprise: 需求 3, REQ-045, issue #17; owner-approved. The plugin is paired with a service that the enterprise deploys itself; the beta runs on the tester's own computer; the 1.0 adapter is Docker Compose; a SaaS comes later.

**Decisions since 2026-11-19.** All are quoted verbatim in REQ-043. Read its rows dated 2026-11-19 and 2026-11-20 rather than any summary.

**Resume order:**
1. Rerun the rule-only review of ticket 71 revision03.
2. Dispatch 79, review it and integrate it.
3. Dispatch 71, build the local candidate, and let the owner test with the local marketplace.
4. Write and run 77.
5. Release in REQ-043's order, with the owner's confirmation at each push. The owner renames the publication repository to `software-factory-plugin` first.

**Practice:**
- Name the model and effort on every seat.
- Lint each dispatch with `--ticket`.
- Run every exit-0 cell at the base first.
- Name the registered base failures by test id.
- Merge local commits, do not rebase them.
- Batch the record pushes.
- Quote owner decisions verbatim, with the question.

The scratchpad tools are listed in `control-plane-resume-2026-11-20.md`, in the shared side-session notes folder outside the repository.

## 2026-11-26 stage summary, late evening (pointers only)

Replaced by the 2026-11-27 summary above; kept for history. This section replaces the "end of day" summary below, which is kept for history. Every decision is quoted verbatim in REQ-043 (rows dated 2026-11-26) and REQ-044 (Owner decisions; themes T1 to T21). Read them, not this summary.

**Done since the end-of-day summary:**
- Ticket 82 revision06 was integrated at `f0ba4995`, then reopened by owner decision "A" as revision07 and revision08 (the Codex desktop app does not ask to trust a changed hook). Revision08 was integrated at `9f764a88`, merged forward at `3e54da2c`, CI green on both jobs (row `integration3`).
- The publication commit is `e08e82d3373547a5448040638fb22b1810dc9cf3`, named by the local ref `refs/heads/publication-0.5.0`; not pushed. The lifecycle passed all ten verdicts at `3e54da2c` with it, and the owner retested both hosts (row `t77record`).
- `doc/runbooks/install-guide-0.5.0.md` is drafted for an installer other than the owner (row `installguide`); its publication commit line is filled in after the release.
- REQ-044 grew to T21: T18 (five measurements that decide how far the harness is kept), T19 (context per call; resume or fresh by a water mark), T20 (a ticket is an executable spec bundle; first ticket of wave 4), T21 (translation fidelity; a read-back before dispatch). T4, T8 and T17 gained the protection rules. Issue #16 follows it.
- The owner's user-level settings gained two hooks for the memory index cap (memory `user-sessionstart-hook`).

**Resume order** (every push waits for the owner's confirmation):
1. Done: the owner fast-forwarded the development `main` to `f1d04039` on 2026-11-26T15:32:55Z; CI run 45850194264 is green on both jobs. `cp/wave3` is ahead of `main` again by record commits.
2. Cloud run 1 (45920193720, 2026-11-27) is FAIL at `build`: `acceptance.yml` installs no Python package and the generator needs `pydantic`. Reproduced locally with a clean venv (row `t77record`, section "The cloud run"). The owner chose "A" (2026-11-27): ticket 77 was reopened as revision05 and revision06, approved at `c983c6ef` and integrated at `34583ba2` (CI 45935267364 green; row `integration3`). Done on 2026-11-27: the parity run at `fe0b1245` (ten PASS), the owner's second fast-forward of `main` to `fe0b1245`, and cloud run 2 (45941477324), `success` with ten of ten `PASS` (row `t77record`, section "The cloud run"). Steps 3 to 5 below were done on 2026-11-27: the publication repository was renamed, `plugin-v0.5.0`, the publication `main`, the `marketplace` branch, `publication-0.5.0` and `v0.5.0` were pushed by the owner, the fresh-clone readback verified `e08e82d3`, the owner's smoke install from the public path passed on both hosts, and the eight registered rows were removed (row `integration3`, section "Release of 0.5.0"). What is left: the owner hands the install guide to an outside installer (step 6); the three items before the development repository can turn private (REQ-043, 2026-11-27); ticket 78; wave 4 (step 7). The trigger used was `gh workflow run acceptance.yml --ref main -f candidate=<main> -f expected_publication=e08e82d3373547a5448040638fb22b1810dc9cf3`, each pressed by the owner from a runnable block shown only when it can run (REQ-044 T4 rule (d), 2026-11-27). The rule that the cloud run happens once is not yet decided for a third run (REQ-043, decision 2 of 2026-11-27). REQ-044 grew on 2026-11-27: T22 (ownership map, guards that refuse, several lines and sessions, the remote as root), T13 (cells bound to input digests), T4 rule (d) rewritten.
3. The owner renames the publication repository to `software-factory-plugin`. Check its current name first.
4. Release per `doc/runbooks/release.md`. Show each push command with `--dry-run` before running it.
5. Smoke install from the public path by `doc/runbooks/install-guide-0.5.0.md`, fill in its publication commit, then remove the eight registered rows.
6. Give the owner the guide's link for the outside install (T18 measurement (3)).
7. Ticket 78, then wave 4: T20 first, in REQ-044's order.

**Practice kept:**
- Resume or fresh by the water mark of REQ-044 T19 lever (1): after one full round a seat's next round starts fresh unless it is a small fix.
- Model by difficulty until T18 measurement (4) decides.
- A correction dispatch tells the seat to copy the previous receipt first, and the control plane renames the old `RETURN.as-returned.md` before appending USAGE.


## 2026-11-26 stage summary, end of day (pointers only)

This section replaces the earlier 2026-11-26 summary below, which is kept for history. Every decision is quoted verbatim in REQ-043 (rows dated 2026-11-26), REQ-044 (Owner decisions, T8 to T17) and REQ-045 (owner decision 2026-11-26). Read them, not this summary.

**Done today:**
- Tickets 79, 71, 80, 81 and 77 were integrated, each with CI green on both jobs (row `integration3`).
- The final local lifecycle passed all ten verdicts at `e87bc5cb` with `6d04fa6d` (row `t77record`).
- The owner's local tests are in row `t77record`. The written read-only rule was not followed in use. With ticket 82's SessionStart hook, both lookups went through the 流程索引 with no search. The hook runs in the Claude desktop app and in Codex; Codex asks to trust it. The old-plugin guard fires from the hook on a plain question.
- REQ-044 grew from T1–T7 to T1–T17. The order is A (T13–T15) first, then B and C (T12, T16), then the rest. The non-engineer themes are due by 1.0. Generic lessons are in its carried list.
- Issues #3, #16 and #17 were rewritten or updated.

**In flight at this summary:**
- Ticket 82 revision06 correction. Its seat runs dispatch `JAS-82-3` (sha256 `d0eea2ec…`) on `cp/wave3-82-hook`, from `b629db41`. It adds README section 4's trust paragraph and section 5's scope paragraph, rebuilds the publication commit from OLD `9cda3f9e`, and rebuilds the local marketplace. Revision04 was APPROVED at `b629db41` (row `t82review`).
- The shared local ref `refs/heads/publication-0.5.0` names the newest rebuild. Check it with `git rev-parse`.

**Resume order** (every push waits for the owner's confirmation):
1. When the 82 seat returns:
   - append USAGE and rerun E1;
   - send the correction review of revision06 to the same reviewer (it reviewed revision02 and revision04);
   - record the review, integrate with `integ_one.sh`, read CI back, and write the integration record.
2. Rerun ticket 77's lifecycle at the integration commit, with the new publication id, and record it.
3. The owner refreshes both hosts. The cache check is the README line `上面的 uninstall 指令針對裝在 user 範圍的舊版`. The owner retests once: the P0 lookup, the PRD lookup and the two-versions plain question.
4. Repin the `agents` row and run `index_pins --check`.
5. Fast-forward the development `main` (decision "B"). Trigger the one cloud run: `gh workflow run acceptance.yml --ref main -f candidate=<main> -f expected_publication=<newest id>`.
6. The owner renames the publication repository to `software-factory-plugin`. A reviewer reported "Repository not found" for the old name, so check its current name first.
7. Release per `doc/runbooks/release.md`. Show each push command with `--dry-run` before running it.
8. Smoke install from the public path, then remove the eight registered rows.
9. Ticket 78, then wave 4 in REQ-044's order.

**Practice kept today:**
- Every ticket gets a rule-only review before dispatch, and a delta review for each new revision.
- Correction dispatches tell the seat to copy the previous receipt first (S82-01).
- Each report states what runs, how long it usually takes, and whether the owner must act.

## 2026-11-26 stage summary (pointers only)

**Branch tip:** `cp/wave3`, pushed. All 0.5.0 code tickets are INTEGRATED: 65 to 76, 79, 71, 80, 81, 77. Ticket 78 waits until after the release.

**Publication commit:** `6d04fa6d0cf0c1e7134a312894adc219f44bf4a9`. It is named by the local ref `refs/heads/publication-0.5.0` and was never pushed. The final local lifecycle at `e87bc5cb` passed all ten verdicts (row `t77record`).

**Owner decisions of 2026-11-26.** All are in REQ-043 (rows dated 2026-11-26) and REQ-044 (T8 to T15). Read them, not a summary.

**Resume order** (each push waits for the owner's confirmation):
1. The owner retests the final candidate on the desktop: the P0 lookup, the PRD lookup, and two versions installed together. Record the result in `t77record`.
2. Fast-forward the development `main` to `cp/wave3` (decision "B").
3. Trigger the one cloud run: `gh workflow run acceptance.yml --ref main -f candidate=<main> -f expected_publication=6d04fa6d…`.
4. The owner renames the publication repository to `software-factory-plugin`.
5. Release per `doc/runbooks/release.md` and ticket 71's release order, with `6d04fa6d`.
6. Smoke install.
7. Remove the eight registered rows.
8. Tickets 78 and wave 4: T13 to T15 come first.
