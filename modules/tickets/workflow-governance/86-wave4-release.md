# 86｜Release 0.6.0: the bundle chain and the ownership gate leave `unreleased/`, and the installed version runs them

| 欄位 | 內容 |
| --- | --- |
| 對應規格 ID | `SPEC-AI-WORKFLOW-WORKFLOW-GOVERNANCE-20260805-01KZ6T8V2R4Y6B8D0F2H4J6M8P`（`REQ-20261120-044` order items 0ab (2), 0ac (1) and 0ad (2); the carried rows of the releases after tickets 83 and 84, and decision 2 of ticket 85） |
| 規格撰寫 AI | control plane; the leaf, the acceptance tests, the sample bundle and the exact edits of bundle `86-1` by the ticket-drafting seat D86-1 |
| 第一步排查起點 | `doc/context/workflow-governance/main.md` |
| PRD 索引 | `PRD-20261120-044` |
| 需求變更 | `CHG-20261120-044` |
| Sealed Context binding | 不適用 |
| Agent Context binding | ticket revision01 / receipt under the `out_dir` that the dispatch names / owner implementation seat, a new agent / worktree: a new worktree under `.worktrees/` that the dispatch names / branch: the manifest's `branch` / baseline: the manifest's `base` |
| 實作語言 | Python 3.11 for the tests; JSON manifests; the moved scripts stay Python 3.11 with the standard library only（CONTEXT.md Implementation language） |
| Closure revision | revision01, the closure revision of a new ticket |
| Strict checker | `mypy --strict --python-version 3.11` (mypy 2.3.0): cell T1 of the manifest |
| Profile / resource | the manifest's `seat` (`doc/runbooks/dispatch-model-profile.md`) |
| XSS classification | 不適用：no browser, WebView or DOM input; files move and two manifests change |
| 狀態 | `PLANNED` |
| 共同基準 | the manifest's `base` |
| 實作者 | `implementation-standard` seat, a new agent, in the worktree of the Agent Context binding |
| 審閱者 | `ticket-review` seat |
| 責任邊界 | the moves out of `unreleased/`, the edits that name the new paths, the version 0.6.0 in the two manifests, the publication commit built locally with the committed generator and its pin, the registered rows of the anchor, one acceptance test file and its sample |
| 禁止修改 | the content of every moved file, `library/`, `template/`, `commands/`, `hooks/`, `AGENTS.md`, `Workflow.md`, the bundles and dispatch files, the requirement and review records, the ticket leaves, the test files of tickets 83, 84 and 85 (their three helpers change one constant each); any push but the seat's own branch |
| 環境 | `LOCAL` and GitHub Actions on the development repository; the publication repository, the anchor ref, the tag and the `marketplace` branch only after the owner confirms each push |

## 邊界宣告（機器可讀，整合前由閘門讀取）

```johnny-boundary
modify = .claude-plugin/plugin.json
modify = .claude-plugin/marketplace.json
modify = .githooks/pre-push
modify = .github/workflows/ci.yml
modify = ci/README.md
modify = ci/registered-failures.json
modify = CodeReview.md
modify = README.md
modify = modules/tickets/TEMPLATE.md
modify = skills/johnny-project-takeover/references/specification-ticketing.md
modify = skills/johnny-project-takeover/scripts/README.md
modify = tests/spec_bundle_support.py
modify = tests/spec_bundle_readback_support.py
modify = tests/ticket_ownership_support.py
modify = tests/test_plugin_publication.py
modify = tests/test_plugin_payload_boundary.py
create = skills/johnny-project-takeover/references/spec-bundle-readback.md
create = skills/johnny-project-takeover/references/spec-bundle-seat-instruction.md
create = skills/johnny-project-takeover/references/spec-bundle.md
create = skills/johnny-project-takeover/references/ticket-ownership.md
create = skills/johnny-project-takeover/scripts/spec_bundle_lint.py
create = skills/johnny-project-takeover/scripts/spec_bundle_readback.py
create = skills/johnny-project-takeover/scripts/spec_bundle_runner.py
create = skills/johnny-project-takeover/scripts/ticket_ownership.py
create = tests/test_wave4_release.py
create = tests/wave4_release_sample/leaf.md
create = tests/wave4_release_sample/requirement.md
create = tests/wave4_release_sample/bundle/manifest.json
create = tests/wave4_release_sample/bundle/case.py
delete = unreleased/README.md
delete = unreleased/skills/johnny-project-takeover/references/spec-bundle-readback.md
delete = unreleased/skills/johnny-project-takeover/references/spec-bundle-seat-instruction.md
delete = unreleased/skills/johnny-project-takeover/references/spec-bundle.md
delete = unreleased/skills/johnny-project-takeover/references/ticket-ownership.md
delete = unreleased/skills/johnny-project-takeover/scripts/spec_bundle_lint.py
delete = unreleased/skills/johnny-project-takeover/scripts/spec_bundle_readback.py
delete = unreleased/skills/johnny-project-takeover/scripts/spec_bundle_runner.py
delete = unreleased/skills/johnny-project-takeover/scripts/ticket_ownership.py
delete = doc/handoffs/2026/workflow-governance/release-edits/84/codereview.new
delete = doc/handoffs/2026/workflow-governance/release-edits/84/codereview.old
delete = doc/handoffs/2026/workflow-governance/release-edits/84/specification-ticketing.new
delete = doc/handoffs/2026/workflow-governance/release-edits/84/specification-ticketing.old
forbid = library/
forbid = template/
forbid = commands/
forbid = hooks/
forbid = AGENTS.md
forbid = Workflow.md
forbid = .gitattributes
forbid = ci/acceptance/
forbid = doc/requirements/
forbid = doc/reviews/
forbid = doc/runbooks/
forbid = doc/HARNESS-CHANGELOG.md
forbid = doc/handoffs/2026/workflow-governance/bundle/
forbid = doc/handoffs/2026/workflow-governance/dispatch/
forbid = modules/spec/
forbid = modules/tickets/workflow-governance/
forbid = modules/tickets/ownership-map.json
forbid = tests/test_spec_bundle_*
forbid = tests/test_ticket_ownership_*
```

### 歸屬宣告與歸屬查核（機器可讀，推送與整合時由閘門讀取）

```johnny-ownership
feature = plugin release 0.6.0
```

```johnny-ownership-lookup
candidate = modules/tickets/claude-code-plugin-distribution/02-the-plugin-ships-the-whole-development-repository.md | its boundary names .claude-plugin/marketplace.json, .claude-plugin/plugin.json, tests/test_plugin_payload_boundary.py; an earlier publication or release ticket; it published an earlier version, and owns no release of version 0.6.0
candidate = modules/tickets/claude-code-plugin-distribution/03-the-pin-and-the-tree-are-unrelated.md | its boundary names .claude-plugin/marketplace.json, tests/test_plugin_payload_boundary.py, tests/test_plugin_publication.py; an earlier publication or release ticket; it published an earlier version, and owns no release of version 0.6.0
candidate = modules/tickets/claude-code-plugin-distribution/04-the-pin-is-not-bound-to-reachability.md | its boundary names .claude-plugin/marketplace.json, tests/test_plugin_publication.py; an earlier publication or release ticket; it published an earlier version, and owns no release of version 0.6.0
candidate = modules/tickets/claude-code-plugin-distribution/05-reachability-measures-the-wrong-thing.md | its boundary names .claude-plugin/marketplace.json, tests/test_plugin_publication.py; an earlier publication or release ticket; it published an earlier version, and owns no release of version 0.6.0
candidate = modules/tickets/claude-code-plugin-distribution/06-publication-repository-closure.md | its boundary names .claude-plugin/marketplace.json; an earlier publication or release ticket; it published an earlier version, and owns no release of version 0.6.0
candidate = modules/tickets/claude-code-plugin-distribution/07-publication-promotion-compare-and-swap.md | its boundary names .claude-plugin/marketplace.json; an earlier publication or release ticket; it published an earlier version, and owns no release of version 0.6.0
candidate = modules/tickets/claude-code-plugin-distribution/08-isolated-publication-live-cutover.md | its boundary names .claude-plugin/marketplace.json, .claude-plugin/plugin.json, README.md, tests/test_plugin_publication.py; an earlier publication or release ticket; it published an earlier version, and owns no release of version 0.6.0
candidate = modules/tickets/claude-code-plugin-distribution/09-pin-carrier-closure-normalization.md | its boundary names tests/test_plugin_publication.py; an earlier publication or release ticket; it published an earlier version, and owns no release of version 0.6.0
candidate = modules/tickets/claude-code-plugin-distribution/11-level-one-payload-topology.md | its boundary names .claude-plugin/plugin.json, tests/test_plugin_payload_boundary.py; an earlier publication or release ticket; it published an earlier version, and owns no release of version 0.6.0
candidate = modules/tickets/claude-code-plugin-distribution/14-synchronous-dispatch-guidance-release.md | its boundary names .claude-plugin/marketplace.json, .claude-plugin/plugin.json, README.md, tests/test_plugin_publication.py; an earlier publication or release ticket; it published an earlier version, and owns no release of version 0.6.0
candidate = modules/tickets/claude-code-plugin-distribution/15-codex-native-same-lifetime-dispatch-release.md | its boundary names .claude-plugin/marketplace.json, .claude-plugin/plugin.json, README.md, tests/test_plugin_publication.py; an earlier publication or release ticket; it published an earlier version, and owns no release of version 0.6.0
candidate = modules/tickets/claude-code-plugin-distribution/17-codex-v0414-fresh-release-readmission.md | its boundary names .claude-plugin/marketplace.json, .claude-plugin/plugin.json, README.md, tests/test_plugin_publication.py; an earlier publication or release ticket; it published an earlier version, and owns no release of version 0.6.0
candidate = modules/tickets/project-authority-integration/07-governance-reference-release.md | its boundary names .claude-plugin/marketplace.json, .claude-plugin/plugin.json, tests/test_plugin_publication.py; an earlier publication or release ticket; it published an earlier version, and owns no release of version 0.6.0
candidate = modules/tickets/review-assurance/01-adversarial-review-and-deployment-readiness-policy.md | its boundary names CodeReview.md; it wrote rules in these files; this ticket changes there only the paths to the moved files, the kept edit of ticket 84 and the sections of the moved scripts, and owns no rule
candidate = modules/tickets/workflow-governance/18-scrub-before-publication.md | its boundary names README.md, doc/, modules/, skills/, tests/; a publication scrub whose boundary covers README.md, doc/, modules/, skills/ and tests/ whole; it owns no release of version 0.6.0
candidate = modules/tickets/workflow-governance/47-gates-first-governance-rewrite.md | its boundary names CodeReview.md, skills/johnny-project-takeover/; it wrote rules in these files; this ticket changes there only the paths to the moved files, the kept edit of ticket 84 and the sections of the moved scripts, and owns no rule
candidate = modules/tickets/workflow-governance/48-port-gate-scripts.md | its boundary names .claude-plugin/plugin.json, skills/johnny-project-takeover/scripts/README.md; it owns the section of its own gate script in the scripts README; this ticket adds the sections of the moved scripts and the count, and changes no section of another script
candidate = modules/tickets/workflow-governance/50-merge-queue-integration.md | its boundary names skills/johnny-project-takeover/scripts/README.md; it owns the section of its own gate script in the scripts README; this ticket adds the sections of the moved scripts and the count, and changes no section of another script
candidate = modules/tickets/workflow-governance/51-evidence-gate.md | its boundary names skills/johnny-project-takeover/scripts/README.md; it owns the section of its own gate script in the scripts README; this ticket adds the sections of the moved scripts and the count, and changes no section of another script
candidate = modules/tickets/workflow-governance/52-requirement-snapshot.md | its boundary names skills/johnny-project-takeover/scripts/README.md; it owns the section of its own gate script in the scripts README; this ticket adds the sections of the moved scripts and the count, and changes no section of another script
candidate = modules/tickets/workflow-governance/53-contract-gate.md | its boundary names skills/johnny-project-takeover/scripts/README.md; it owns the section of its own gate script in the scripts README; this ticket adds the sections of the moved scripts and the count, and changes no section of another script
candidate = modules/tickets/workflow-governance/54-coverage-map-guard.md | its boundary names skills/johnny-project-takeover/scripts/README.md; it owns the section of its own gate script in the scripts README; this ticket adds the sections of the moved scripts and the count, and changes no section of another script
candidate = modules/tickets/workflow-governance/55-preflight-gate.md | its boundary names skills/johnny-project-takeover/scripts/README.md; it owns the section of its own gate script in the scripts README; this ticket adds the sections of the moved scripts and the count, and changes no section of another script
candidate = modules/tickets/workflow-governance/56-tool-repair-guard.md | its boundary names skills/johnny-project-takeover/scripts/README.md; it owns the section of its own gate script in the scripts README; this ticket adds the sections of the moved scripts and the count, and changes no section of another script
candidate = modules/tickets/workflow-governance/58-governance-hardening-row13.md | its boundary names skills/johnny-project-takeover/scripts/README.md; it owns the section of its own gate script in the scripts README; this ticket adds the sections of the moved scripts and the count, and changes no section of another script
candidate = modules/tickets/workflow-governance/60-gate-hardening-carried.md | its boundary names skills/johnny-project-takeover/scripts/README.md; it owns the section of its own gate script in the scripts README; this ticket adds the sections of the moved scripts and the count, and changes no section of another script
candidate = modules/tickets/workflow-governance/62-registered-known-failures.md | its boundary names ci/README.md, ci/registered-failures.json, tests/test_plugin_payload_boundary.py, tests/test_plugin_publication.py; it owns the form of ci/registered-failures.json and its checker; this ticket adds rows in that form and changes the gate's path in ci/README.md, and owns no row of another ticket
candidate = modules/tickets/workflow-governance/63-short-name-containment.md | its boundary names ci/README.md, ci/registered-failures.json; it changed ci/README.md or rows of ci/registered-failures.json for its own work; this ticket changes the gate's path and adds the rows of the 0.6.0 anchor, and owns none of the others
candidate = modules/tickets/workflow-governance/65-retire-engine-and-private-router.md | its boundary names ci/README.md, ci/registered-failures.json, tests/; it retired the router library and may change any file under tests/ and the CI files for that; it owns no release
candidate = modules/tickets/workflow-governance/66-retire-bridge.md | its boundary names ci/README.md, ci/registered-failures.json, tests/; it retired the cross-lifetime bridge and may change any file under tests/ and the CI files for that; it owns no release
candidate = modules/tickets/workflow-governance/67-governance-document-sweep.md | its boundary names CodeReview.md, README.md, skills/johnny-project-takeover/references/, tests/test_plugin_payload_boundary.py, tests/test_plugin_publication.py; it cleared retired surfaces from the documents and their tests; this ticket changes the paths that name the moved files, a version and two declared tokens, and owns no rule or document
candidate = modules/tickets/workflow-governance/68-archive-router-specs-and-adrs.md | its boundary names tests/test_plugin_payload_boundary.py; it archived the router-era specifications and changed the payload-boundary test for that; this ticket changes there the version and two declared tokens, and owns no release before it
candidate = modules/tickets/workflow-governance/69-token-use-per-seat.md | its boundary names skills/johnny-project-takeover/scripts/README.md; it owns the section of its own gate script in the scripts README; this ticket adds the sections of the moved scripts and the count, and changes no section of another script
candidate = modules/tickets/workflow-governance/71-publication-0-5.md | its boundary names .claude-plugin/marketplace.json, .claude-plugin/plugin.json, README.md, ci/registered-failures.json, tests/test_plugin_payload_boundary.py, tests/test_plugin_publication.py; it built and published version 0.5.0, which is never published twice; a new version is a new publication, which the owner gave a ticket of its own (order item 0ab (2))
candidate = modules/tickets/workflow-governance/72-dispatch-lint-one-action-per-line.md | its boundary names skills/johnny-project-takeover/scripts/README.md; it owns the section of its own gate script in the scripts README; this ticket adds the sections of the moved scripts and the count, and changes no section of another script
candidate = modules/tickets/workflow-governance/73-review-rounds-and-rework-cause.md | its boundary names CodeReview.md, skills/johnny-project-takeover/scripts/README.md; it wrote rules in these files; this ticket changes there only the paths to the moved files, the kept edit of ticket 84 and the sections of the moved scripts, and owns no rule
candidate = modules/tickets/workflow-governance/74-wave3-rule-texts.md | its boundary names CodeReview.md, skills/johnny-project-takeover/references/specification-ticketing.md; it wrote rules in these files; this ticket changes there only the paths to the moved files, the kept edit of ticket 84 and the sections of the moved scripts, and owns no rule
candidate = modules/tickets/workflow-governance/75-own-tickets-follow-the-harness.md | its boundary names modules/tickets/TEMPLATE.md, skills/johnny-project-takeover/scripts/README.md; it made this repository's tickets follow the template and wrote the section of dispatch lint R7; this ticket changes in the template only the paths to the moved reference and script
candidate = modules/tickets/workflow-governance/76-seat-model-and-effort-bound.md | its boundary names skills/johnny-project-takeover/scripts/README.md; it owns the section of its own gate script in the scripts README; this ticket adds the sections of the moved scripts and the count, and changes no section of another script
candidate = modules/tickets/workflow-governance/78-retire-level2-live-install.md | its boundary names ci/README.md, ci/registered-failures.json, tests/test_plugin_payload_boundary.py; it changed ci/README.md or rows of ci/registered-failures.json for its own work; this ticket changes the gate's path and adds the rows of the 0.6.0 anchor, and owns none of the others
candidate = modules/tickets/workflow-governance/78b-retire-older-installer-line.md | its boundary names ci/README.md, ci/registered-failures.json; it changed ci/README.md or rows of ci/registered-failures.json for its own work; this ticket changes the gate's path and adds the rows of the 0.6.0 anchor, and owns none of the others
candidate = modules/tickets/workflow-governance/78c-archive-retired-install-lines.md | its boundary names ci/README.md; it changed ci/README.md or rows of ci/registered-failures.json for its own work; this ticket changes the gate's path and adds the rows of the 0.6.0 anchor, and owns none of the others
candidate = modules/tickets/workflow-governance/80-lookup-through-the-index.md | its boundary names .claude-plugin/marketplace.json, ci/registered-failures.json; it changed version 0.5.0 before its release, through the manifests, the README or the registered rows; 0.5.0 is published, and a new version is a new publication that the owner gave a ticket of its own
candidate = modules/tickets/workflow-governance/81-old-and-new-do-not-fight.md | its boundary names .claude-plugin/marketplace.json, README.md, ci/registered-failures.json, tests/test_plugin_payload_boundary.py; it changed version 0.5.0 before its release, through the manifests, the README or the registered rows; 0.5.0 is published, and a new version is a new publication that the owner gave a ticket of its own
candidate = modules/tickets/workflow-governance/82-session-hook-points-to-the-index.md | its boundary names .claude-plugin/marketplace.json, .claude-plugin/plugin.json, README.md, ci/registered-failures.json, tests/test_plugin_payload_boundary.py; it changed version 0.5.0 before its release, through the manifests, the README or the registered rows; 0.5.0 is published, and a new version is a new publication that the owner gave a ticket of its own
candidate = modules/tickets/workflow-governance/83-spec-bundle-format-lint-runner.md | its boundary names tests/spec_bundle_support.py, unreleased/skills/johnny-project-takeover/references/spec-bundle.md, unreleased/skills/johnny-project-takeover/scripts/spec_bundle_lint.py, unreleased/skills/johnny-project-takeover/scripts/spec_bundle_runner.py; it owns the bundle format, the lint and the runner; the carried row of the release after ticket 83 gives their move to the release, which changes their paths and not what they do
candidate = modules/tickets/workflow-governance/84-change-goes-to-the-owning-ticket.md | its boundary names .githooks/pre-push, .github/workflows/ci.yml, ci/README.md, doc/handoffs/2026/workflow-governance/release-edits/84/codereview.new, doc/handoffs/2026/workflow-governance/release-edits/84/codereview.old, doc/handoffs/2026/workflow-governance/release-edits/84/specification-ticketing.new, doc/handoffs/2026/workflow-governance/release-edits/84/specification-ticketing.old, modules/tickets/TEMPLATE.md, tests/ticket_ownership_support.py, unreleased/skills/johnny-project-takeover/references/ticket-ownership.md, unreleased/skills/johnny-project-takeover/scripts/ticket_ownership.py; it owns the ownership map, gate and hook; the carried row of the release after ticket 84 gives their move and the two kept edits to the release, which changes paths and not behaviour
candidate = modules/tickets/workflow-governance/85-read-back-generator.md | its boundary names tests/spec_bundle_readback_support.py, unreleased/skills/johnny-project-takeover/references/spec-bundle-readback.md, unreleased/skills/johnny-project-takeover/scripts/spec_bundle_readback.py; it owns the read-back generator; its decision 2 gives the move of its script and reference to the release of the next version, which changes their paths and not what they do
candidate = modules/tickets/workstation-dispatch/p8r-provider-neutral-executor-routing-r04.md | its boundary names .claude-plugin/marketplace.json; an earlier publication or release ticket; it published an earlier version, and owns no release of version 0.6.0
```

The lookup block holds what `ticket_ownership.py lookup` printed for this leaf (decision 1).

## 使用者拍板與可觀察結果

Process tier: strict.

The tier is strict because the ticket moves rule-bearing references and gate scripts into `skills/johnny-project-takeover/`, changes `CodeReview.md`, `modules/tickets/TEMPLATE.md`, the skill's `specification-ticketing.md` and scripts README, and changes tests that pin the publication (`skills/johnny-project-takeover/references/specification-ticketing.md`, section rule-process-tier).

**The owner's words**, each verbatim from `doc/requirements/active/2026/workflow-governance/REQ-20261120-044.md`; the bundle's manifest carries the same quotations in `owner_words`:

- row "Owner decisions and question 2026-12-20 (a field record from another project, "1A2A3A"; "這有保證產出穩定的軟體嗎?")": "1A2A3A", which the control plane reads as "1A", "2A" and "3A" (order item 0ab). "2A" chose the option "票 85 整合後就發一版，內容是規格包、檢查、執行器、歸屬檢查、讀回產生器" (the control plane's words that the owner chose). The requirement records: the release is a ticket of its own with its own read-back, its version number is confirmed by the owner in that ticket, and the published 0.5.0 commit does not change.
- row "Owner question and decisions 2026-12-20 (what stable output still lacks, "1A", "2A", "3A")": "1A" (order item 0ac (1)): the ticket of T24 comes after this release, and a project on the released version gets its program with the version after it.
- row "Owner remark and decision 2026-12-20 (the pace; layers verified from the bottom up, "A")": "每個階段都要有實際驗證結果，確認可行後才進入下一階段。不能在底層操作尚未穩定時，就開始堆疊上層功能。" and the answer "A" (order item 0ad): the release ends in a measured proof, the new version installed into an isolated directory and the bundle chain run there from the installed paths, and not in a commit alone.

The quotation marks inside the first cells are the requirement file's; the owner's own words are the answers and the quoted sentence.

**The problem.** Wave 4 built the spec bundle format with its lint and runner (ticket 83), the ownership map, gate and hook (ticket 84) and the read-back generator (ticket 85). Each waits under `unreleased/`, because a change under a published path would break the published 0.5.0 commit's match with the payload declaration (`unreleased/README.md`). A project that uses the published plugin has none of them. In this repository two review rounds per ticket were the norm while tickets were prose; the bundle chain is what was built against that, and the owner wants it in field use.

**What the owner will see after this ticket:**

- The plugin's two manifests say version 0.6.0, and the development marketplace pins a new publication commit, built by the committed generator from the declared payload. The published 0.5.0 commit stays `e08e82d3373547a5448040638fb22b1810dc9cf3`, and its ref `refs/heads/publication-0.5.0` does not move.
- The package of that commit holds `spec_bundle_lint.py`, `spec_bundle_runner.py`, `spec_bundle_readback.py` and `ticket_ownership.py` under `skills/johnny-project-takeover/scripts/`, and `spec-bundle.md`, `spec-bundle-seat-instruction.md`, `spec-bundle-readback.md` and `ticket-ownership.md` under `skills/johnny-project-takeover/references/`, each byte for byte as it was under `unreleased/`. Nothing is left under `unreleased/`, and no file of the package names it.
- The proof is measured: the package of the pinned commit is extracted into a new directory, and from there a sample bundle passes the lint, gets its read-back, gets its confirmation record written, and passes the runner's `check`; the ownership lookup runs on a sample ticket from there too.
- The push hook and CI run the ownership gate from its published path. The ticket template, `ci/README.md`, `CodeReview.md` §4 item 5 and the records paragraph of `specification-ticketing.md` name the published reference.
- The scripts README counts sixteen scripts and has a section for each new one.
- README's version line and its roadmap line say 0.6.0.
- After integration and the owner's confirmation of each push, the control plane publishes the commit with tag `plugin-v0.6.0`, adds the new marketplace to the `marketplace` branch, pushes the anchor ref and reads it back, then runs one smoke install by the README's public path (正式環境移植 SOP).

The bundle is `doc/handoffs/2026/workflow-governance/bundle/86-1/`. Its files are the contract: the acceptance tests, the sample bundle and its project, and the exact edits. This leaf does not restate them.

### Items

- **A. The files move** (the carried rows of the releases after tickets 83 and 84; ticket 85 decision 2): decisions 3 and 4.
- **B. A new version** (order item 0ab (2)): decisions 2 and 5.
- **C. A measured proof that the installed version works** (order item 0ad (2)): decision 6.

### Not in this ticket

- Any change of behaviour of a script that moves: a move changes paths only (cell D1 shows each move as `R100`).
- The seat-cost rules ticket, and the reopened ticket 84 (layer (2) of order items 0n and 0r): a dispatch without a confirmation is not yet refused at push and in CI.
- Theme T24 (order item 0ac (1): its ticket comes after this release), T23 stage 1, the installer of T9 and the two directory listings.
- The pushes of the publication commit, the tag, the `marketplace` branch and the anchor ref: they are the owner's commands after integration (正式環境移植 SOP).
- The install lifecycle of ticket 77 with the host CLIs or in the cloud (decision 6; question for the owner).
- A release note for users in `README.md` or `doc/HARNESS-CHANGELOG.md` beyond the version line and the roadmap line (question for the owner).
- A change to the leaves of tickets 83, 84 and 85, whose boundary blocks keep their `unreleased/` paths as the history of what each ticket changed (decision 3).

### Decisions, with their evidence

The drafting seat D86-1 ran each probe below in disposable clones of `cp/wave3` at `92ce7a5c2ae4c7fe95409bc72746a4551e377f08`, with Python 3.11.9, pytest 9.1.1, mypy 2.3.0 and git 2.54.0.windows.1. Ticket 85 was not integrated then: where a probe needed its files, the seat put the bundle `85-1` files at their `install_to` paths and a one-line stub for `spec_bundle_readback.py`, and says so.

1. **A new ticket, one ticket.** The owner's words give the release a ticket of its own with its own read-back (order item 0ab (2)), so this is not a reopening of ticket 71, 83, 84 or 85. Ticket 71 published 0.5.0, which is never published twice (`doc/runbooks/release.md`, "The rule"); a new version is a new publication. Tickets 83, 84 and 85 own the features that move; the carried rows of the releases after tickets 83 and 84 (`REQ-20261120-044`, "Carried from wave 3") and ticket 85's decision 2 give the moves to the release, and a move changes no behaviour. The id is 86, the next after `85-read-back-generator.md`. One ticket (`skills/johnny-project-takeover/references/ticket-decomposition.md`, Closed decision): one observable closure (a user installs 0.6.0 and the chain runs from it); the moves, the version and the proof cannot be accepted apart, because the publication commit is a function of every payload byte (`library/local_orchestration/plugin_publication.py`, `write_publication_commit`) and the proof runs on that commit; one implementation owner; finite cases; deterministic verification. The decision is `READY_LOW_MODEL`. The leaf carries both ownership blocks. The lookup, run in a scratch clone of `cp/wave3` with this leaf added to the index and the base's `unreleased/skills/johnny-project-takeover/scripts/ticket_ownership.py`, printed forty-nine candidates, and with the block filled `LOOKUP PASS 49`. They are many because a release touches files that many tickets name: the two manifests, `README.md` and the publication tests (the earlier publication tickets, 71 and 80 to 82), `CodeReview.md` and the references (the tickets of rules), the scripts README (each gate script's ticket), the CI files (the tickets of registered rows), whole trees (18, 65, 66), and the files of tickets 83, 84 and 85; each line gives the overlapping entries and why that ticket does not own a release. The leaf adds the one feature `plugin release 0.6.0`, which no leaf declares. In the same scratch clone, `map --repo . --write` printed `MAP WRITTEN 280`, and after a commit of the leaf and the map, `gate --base 92ce7a5c --candidate HEAD` printed `OWNERSHIP PASS`. At the dispatch base the script stands at the same place (ticket 85 does not move it) and ticket 85's leaf is among the candidates already; a leaf integrated after this draft can add a candidate, so the control plane runs the lookup again before it commits the leaf, and commits the map with it.
2. **The version is 0.6.0.** The repository's rule is semantic-version order: a version is never published twice, and a new version is greater than every published one (`doc/runbooks/release.md`); tags are `plugin-v<semver>` (`doc/adr/ADR-20260823-015-dedicated-plugin-publication-repository.md` line 67). The release adds features (four scripts and four references) and removes none, and below 1.0 a release that adds features raises the minor number, as 0.5.0 did after the 0.4.x patch releases (`v0.4.6` to `v0.4.9`, `v0.5.0` tags). The owner confirms it with the read-back (order item 0ab (2)); the tests pin it.
3. **The moves and the edits.** From the carried rows and a search of every tracked path that names `unreleased/` (`git grep -n unreleased` outside `doc/reviews/`, `doc/handoffs/` and `doc/requirements/`):
   - moved byte for byte, each from `unreleased/skills/johnny-project-takeover/` to `skills/johnny-project-takeover/`: the four scripts and the four references of the boundary's `create` lines; `unreleased/README.md` is deleted. A move is done with `git mv` and checked by D1, so no content changes.
   - exact edits of the bundle, in manifest order (`edits`): the exec line of `.githooks/pre-push`; the gate line of `.github/workflows/ci.yml`; the gate command of `ci/README.md`; the **Reopening** paragraph and the ownership section of `modules/tickets/TEMPLATE.md`; the two kept edits of `doc/handoffs/2026/workflow-governance/release-edits/84/` (`CodeReview.md` §4 item 5, and the records paragraph of `skills/johnny-project-takeover/references/specification-ticketing.md`, whose edit the bundle carries as the whole line that holds the kept old text, because each file the seat leaves ends in a line break), after which that folder is deleted; the constants `SCRIPTS` of `tests/spec_bundle_support.py` and of `tests/spec_bundle_readback_support.py` and `TOOL` of `tests/ticket_ownership_support.py`, with their comments, which said that the next release moves them; `_RELEASE_VERSION` of the two publication test files and the literal of `test_t6_manifest_and_materialised_payload_carry_the_guidance`; two entries `/` and `//` in `_UNRESOLVED_REFERENCE_TOKENS` of `tests/test_plugin_payload_boundary.py` (decision 3a); the version of `.claude-plugin/plugin.json`; the introduction of `skills/johnny-project-takeover/scripts/README.md` (sixteen scripts, each named, and in the paragraph on an unexpected error), and its four new sections (decision 3b); the version line and the roadmap line of `README.md`; and fourteen rows in `ci/registered-failures.json` (decision 5).
   - the seat's own change, which no exact edit can carry: the version of the plugin entry in `.claude-plugin/marketplace.json` and its pin, which the generator writes (decision 5).
   - mentions that are history and stay: the leaves of tickets 83, 84 and 85 (their boundary blocks are what each ticket was allowed to change, and the gate reads a ticket's own block), `modules/tickets/ownership-map.json` (built from those blocks; the map of the dispatch base is unchanged by this ticket, which changes no leaf), the frozen bundles `83-1` to `85-1` and their records, the dispatch files, the review records, the requirement file and the control-plane work log.

   **3a. Two path-shaped tokens.** With the moves alone, `test_every_path_shaped_token_resolving_nowhere_is_declared` and `test_the_committed_payload_is_closed` failed: "payload content names paths that do not exist: /, //". Both come from `spec-bundle.md` (the `branch` row of section 2: "holds no `..` and no `//`, and does not end in `/`"), which the payload scan now reads. The reference's text does not change; the two tokens are declared `PROSE`, as other prose tokens are. With the stub and the bundle `85-1` reference in place, `spec-bundle-readback.md` added no token (closure report printed nothing new).

   **3b. The scripts README.** `tests/test_gate_contract.py` holds that the introduction names every script in the folder, counts them with a number word, and names each in the paragraph on an unexpected error; with the moves and without the README edits the three tests failed in the probe. The carried row of the release after ticket 83 asks for the sections of the lint and the runner with the content it lists; ticket 85's decision 2 asks for a section of the read-back script. The row of ticket 84 names no README section for `ticket_ownership.py`; the drafting seat added a short one, because the introduction must name it and a script named there without a section would be the only one (a rule that could not be decided; the rule-only review judges it). The sections point to the references for the whole contract and put no file outside the payload in code marks, so the payload scan finds nothing new.
4. **What breaks when the paths move, and what does not.**
   - The frozen bundles `83-1` to `83-4`, `84-1` and `85-1` stay as they are. Their cells and `install_to` values name `unreleased/` paths (T1 and L1 of each, `O1` and `G1` of `84-1`, `R1` of `85-1`; every `install_to` of a reference), and they are run only at their own bases, which hold those paths. The moved lint passes each of them (cells K1 to K6; in the probe each printed `LINT PASS`), because the lint does not resolve an `install_to`.
   - The tests of tickets 83, 84 and 85 find the scripts through the three constants above. In the probe, with the moves and the edits, the fourteen files of ticket 83 gave `356 passed, 1 skipped` and the four of ticket 84 gave `151 passed`, among them the push tests that copy the hook and the script folder (`tests/test_ticket_ownership_push.py`, `hook_repo`). Cell P2 runs them with ticket 85's two files.
   - The pre-push hook runs the script of the worktree it pushes from, at the path its own text names, and CI runs the path that `ci.yml` at the candidate names. The move, the hook line and the CI line are in one commit, so every commit that is pushed holds a hook and a workflow that name a script it has. A commit that held the move without the hook line would make the hook's Python exit 2 on a missing file, which refuses the push (the hook exits with the script's exit); it fails closed. The seat's dispatch names the order. A branch cut before this ticket keeps its own hook, workflow and script, which agree with each other; its merge into `cp/wave3` after this ticket is a merge whose sides moved and changed the same files, and is resolved there.
   - The control plane's own practice: a dispatch after this ticket names the runner and the lint at `skills/johnny-project-takeover/scripts/`; a dispatch at a base before it keeps the `unreleased/` paths.
5. **The publication.**
   - The generator (`python -m library.local_orchestration.plugin_publication --repo . --manifest .claude-plugin/plugin.json --marketplace .claude-plugin/marketplace.json --ref refs/heads/publication-0.6.0`) stages exactly the declared payload in a temporary index, writes the pin carrier with a pin of forty zeros, writes a parentless commit with a fixed author, date and message (`software-factory 0.6.0`), sets the local ref, repins the development marketplace and checks the pin against the declaration. The payload declaration of `plugin.json` does not change: `skills` is a declared tree, so the moved files are published by being there. In the probe two runs gave the same commit, and `--verify-only` printed `verified <that commit>`.
   - The tests that pin it: `tests/test_plugin_publication.py` and `tests/test_plugin_payload_boundary.py` (cell P1), V1, and the acceptance tests.
   - The anchor: `refs/heads/publication-0.6.0`, made locally by the generator in the seat's worktree. The marketplace pin is that commit. Until the owner pushes the anchor to the development repository, CI cannot read the commit: in a probe clone without it, four existing tests and three acceptance tests failed (the same four as before the 0.5.0 anchor was pushed, which commit `b602c87b` unregistered), so the bundle adds fourteen rows to `ci/registered-failures.json`, seven per operating system, with this leaf as their follow-up. The control plane removes them in an additive commit after the anchor is pushed, as release step 9 of ticket 71 did.
   - The seat's steps are local: it runs the generator, commits the repinned marketplace, and pushes only its own branch for CI. It moves no other ref of a publication and pushes none; `refs/heads/publication-0.5.0` stays `e08e82d3373547a5448040638fb22b1810dc9cf3` (cell V0). The steps after integration are the owner's (正式環境移植 SOP).
   - **Never published twice.** The ticket proves it three ways: V0 (the 0.5.0 ref still names its commit), the acceptance case that the pin is not that commit and the manifests say 0.6.0, and, before any push, the check of `doc/runbooks/release.md` that the publication repository lists no tag `plugin-v0.6.0` and no greater version.
6. **The proof of item C.** The acceptance test `tests/test_wave4_release.py` takes the pin from `.claude-plugin/marketplace.json`, writes the tree of that commit with `git archive` into a new directory, and runs the scripts from there as command lines with `-I -X utf8`. The sample bundle is files of this bundle (`tests` entries, so that `red` installs them and `mutate` refuses a patch that changes them): a ticket leaf in the `PLANNED` state with its ownership blocks, a requirement file with the owner's row and the answer's row, and a bundle of schema 3 with one acceptance test, one sentence, one entry of `not_built`, an `effort_variable` of `null` and the base `7a61983192501c6466847ba9d324864c6ee56ac8`. The test builds the sample project from the leaf and the requirement with a fixed identity, date and branch, so its commit is that base on every host; the files are read with CR LF turned into LF, because a Windows checkout writes them with CR LF. The chain, from the package: the lint prints `LINT PASS`; `show` prints `READBACK WRITTEN sha256=<digest of the file>` and the file holds the quotation, the sentence, the entry of `not_built`, the manifest's digest and the base; `record` with the answer file prints `RECORD WRITTEN sha256=<manifest digest>` and writes the record of spec-bundle.md section 6 beside the bundle; the runner's `check` exits 0 with `HEAD OK`, `BRANCH OK sample`, `STATUS CLEAN`, `CONFIRMATION OK <digest>` and `EFFORT NOT_CHECKED`; and `ticket_ownership.py lookup` on the sample leaf prints `LOOKUP PASS 0`, which also shows that the gate imports the runner from its own folder in the package. In the probe, with the moved files and a stub of ticket 85's script, the lint, the lookup and `check` (with a record written by hand) passed from the extracted package; `show` and `record` wait for ticket 85's script. This runs on the development host and, after the anchor is pushed, in CI on Linux and Windows.

   **The install lifecycle of ticket 77** (`ci/acceptance/lifecycle.py`) pins 0.5.0 in its constants and its test (`EXPECTED_VERSION`, `PUBLICATION_REF`), so repeating it in any part needs a change of that script, which is ticket 77's. The draft repeats it not at all and keeps release step 8 of ticket 71 (one smoke install through the README's public path after the pushes) in the SOP, with the sample chain run from the host's installed copy (SOP step 9). What this leaves unproved before the pushes: that the host CLIs accept the new marketplace entry and install 0.6.0 from it, and the upgrade from 0.5.0. The options are a question for the owner.
7. **Which runner runs this ticket's cells.** The runner does not change: it moves. Before the move the seat runs `check`, `install` and `red` with `unreleased/skills/johnny-project-takeover/scripts/spec_bundle_runner.py` of its worktree at the base. After its commit the base's path no longer exists in the worktree, and the seat runs `run`, `verify`, `mutate` and `receipt` with `skills/johnny-project-takeover/scripts/spec_bundle_runner.py`. D1 shows that file and the lint beside it as `R100` renames of the base's, so the runner after the move is the base runner byte for byte, with the lint it runs beside it. Ticket 83's decisions S2 and S3 put a by-hand cell beside a step because that ticket changed the runner; here nothing of the runner changes, so no by-hand cell stands beside a step. Before the dispatch, the control plane runs the base runner's `red` on the frozen bundle (RED0).
8. **The acceptance tests.** One file, six cases, black-box: the scripts are run as command lines and nothing of them is imported. It passes `mypy --strict --python-version 3.11` and holds no `Any`, `cast` or `type: ignore`. It collects at the base, and every case fails there: the probe at `cp/wave3` (see RED in 完成定義) gave `6 failed`, `RED VALID`. `pass_at_base` is empty: the existing tests that change are not acceptance tests of the bundle, and their changes are exact edits that `verify` checks byte for byte and P1 and P2 run. New cases: the six of the test file. Existing tests that move with their files: none move; the tests of tickets 83, 84 and 85 stay where they are and reach the published paths through their constants.
9. **The mutations.** M01 to M12 of the manifest: the hook, the CI step, the template and `ci/README.md` each naming the old path again (M01 to M04); a file under `unreleased/` again, and the runner moved back (M05, M06); version 0.5.0 in either manifest, and the pin of 0.5.0 (M07 to M09); and the pin of 0.5.0 for the package case, the chain case and the lookup case (M10 to M12), since a patch cannot make a commit and the package of the 0.5.0 commit lacks every moved file. In the probe the seat applied the changes of M01, M05 and M09 together and ran the cases they name with the lookup and package cases: each failed.
10. **The plain sentences.** One sentence per case, in `zh-Hant` (order item 0w, "1A"), each saying what the owner would see and no more than its case proves. `not_built` holds seven entries. `owner_words` holds the four quotations above, each found in its row by the drafting seat's script.
11. **The full-suite cells, the boundary and V1.** F0 (base clone, host lock) and F1 (worktree, host lock); F1's failure set is a subset of F0's. The boundary creates the moved paths and the test files, deletes the old paths and the kept-edit folder by exact path, and forbids the tests of tickets 83 and 84 and ticket 85's two acceptance files by `tests/test_spec_bundle_*` and `tests/test_ticket_ownership_*`, which this ticket's own test does not match. V1 is `--verify-only --ref refs/heads/publication-0.6.0`: at the base it printed `verified e08e82d3373547a5448040638fb22b1810dc9cf3`; at the candidate it must print `verified <the new pin>`, and G1, the generator run again at the candidate, must print `publication commit <the new pin>` and `repinned <the new pin> -> <the new pin>`, so the committed pin is what the committed generator builds. Tier strict (above). `implementation-standard` with the reviewer `ticket-review` (`doc/runbooks/dispatch-model-profile.md`, selection rule 2); no `HardTicketAssessment`. The manifest's `seat` takes its model and effort from `doc/handoffs/2026/workflow-governance/usage-expectation.json`; before the seat starts, the control plane looks up the provider's current model tiers (order item 0x). Difficulty low to medium: no new code, exact edits, a generator that exists, and an order of steps that matters (decision 4).
12. **What must hold at this ticket's dispatch.** Ticket 85 is `INTEGRATED` on `cp/wave3`, and its files stand where its D1 list puts them: `unreleased/skills/johnny-project-takeover/scripts/spec_bundle_readback.py`, `unreleased/skills/johnny-project-takeover/references/spec-bundle-readback.md`, `tests/spec_bundle_readback_support.py`, `tests/test_spec_bundle_readback_show.py`, `tests/test_spec_bundle_readback_record.py` and, when the seat wrote it, `tests/test_spec_bundle_readback_unit.py`. `tests/spec_bundle_readback_support.py` equals bundle `85-1`'s file byte for byte, so that the old text of the edit `readback-support` occurs once. V1 at the base prints `verified e08e82d3373547a5448040638fb22b1810dc9cf3`. The control plane fills `base` and `branch`, runs the lint with the leaf, makes the read-back with ticket 85's `show`, writes the record after the owner's answer, and runs RED0.

## 實作範圍、依賴與 ticket elements

### 角色指派（必填）

- 流程／Grill／ticket owner：control plane.
- implementation owner：`implementation-standard` seat in the worktree of the Agent Context binding, started with the model and effort of the manifest's `seat`.
- reviewer：`ticket-review` seat in its own worktree.
- **Owner override record**：the outward pushes wait for the owner's explicit confirmation in chat, each push on its own.
- `ImplementationHandoff`：this ticket and the bundle `doc/handoffs/2026/workflow-governance/bundle/86-1/` at the digest on the state row, with its confirmation record beside it; ticket 71's release order; `library/local_orchestration/plugin_publication.py`.
- `ImplementationReturn`：`COMPLETED → ACTION_COMPLETED`／`BLOCKED → HALT`／`CHANGE_DETECTED → REQUIREMENT_CHANGED → Grill`。An exact edit whose old text does not occur once at the base, a moved file that differs from the base's, or an acceptance test that cannot pass without changing a moved file is a `CHANGE_DETECTED` return naming it; the seat changes neither the bundle nor a moved file.

### 前端組合與依賴注入

**N/A reason**：files move, two manifests change and a commit is built; no UI boundary.

- element 路徑：不適用
- 實際原始碼路徑：the paths in the boundary block
- 公開契約／資料模型：the published paths of the four scripts and four references, the version 0.6.0, and the publication commit of the declared payload.

## TDD 設計

The acceptance tests are written; the seat makes them pass and does not change them.

1. 正常行為：`test_the_package_of_the_pin_holds_the_moved_files_and_names_no_unreleased_path`, `test_the_bundle_chain_runs_from_the_package_of_the_pin`, `test_the_ownership_lookup_runs_from_the_package_of_the_pin`.
2. 規則違反／輸入錯誤：`test_no_file_is_left_under_unreleased`, `test_the_manifests_name_version_0_6_0_and_the_pin_is_a_new_commit`, `test_the_push_hook_and_ci_run_the_gate_from_its_published_path`.
3. 外部失敗／fail-closed：a pin that names no commit here fails the package cases with the pin named (registered in CI until the anchor is pushed); the hook's own refusal when its script is missing is the existing behaviour of ticket 84 (decision 4).
4. 回歸保護：the tests of tickets 83, 84 and 85 through their constants (P2); the publication, payload-boundary, path-length, gate-contract and registered-failure tests (P1); the moved lint on the six frozen bundles (K1 to K6); the map check (O1); V0, V1, G1 and D1.

### 適用的缺陷類別

| # | 類別 | 是否適用 | 本工單的必要案例 |
| --- | --- | --- | --- |
| 1 | 路徑前綴誤匹配 | 是 | `unreleased/` as a whole first segment of a package path; the hook's and CI's lines matched as the whole command with the published path; the forbid wildcards that do not match this ticket's own test |
| 2 | null／空字串／陣列 | 是 | an empty list of files under `unreleased/`, cached and untracked; the sample's `effort_variable` of `null` gives `EFFORT NOT_CHECKED` |
| 3 | 權限繞過 | 是 | the seat pushes only its own branch; no publication ref but the new local anchor is set; the registered rows name this leaf as their follow-up |
| 4 | Token 格式與比較 | 是 | the version string `0.6.0` compared exactly; the pin as 40 hex compared with `e08e82d3373547a5448040638fb22b1810dc9cf3`; the sample base and the digests byte for byte |
| 5 | 錯誤碼是否一致 | 否 | no exit code changes; the moved scripts keep theirs |
| 6 | 例外是否會拋出 | 是 | a pin that cannot be read here fails its case with the reason, not an error in a fixture |

## 完成定義與證據

Before the dispatch, the control plane fills the manifest's two `<AT_DISPATCH>` values (decision 12), makes the read-back with ticket 85's `show`, writes the confirmation record after the owner's answer with `record`, and runs **RED0**: the base runner's `red` on the frozen bundle, `RED VALID`.

- **Order**: the dispatch file gives these steps, in this order. (1) `check`, `install` and `red` with the base runner at `unreleased/skills/johnny-project-takeover/scripts/spec_bundle_runner.py`, before any other change, returning `BLOCKED` at the first exit that is not 0. (2) `git mv` of the eight files to their published paths; `git rm` of `unreleased/README.md` and of the four files of `doc/handoffs/2026/workflow-governance/release-edits/84/`. (3) The version of the plugin entry of `.claude-plugin/marketplace.json` set to `0.6.0`. (4) The generator, as decision 5 gives it, which sets the local ref `refs/heads/publication-0.6.0` and repins the marketplace; it runs again after any later change of a payload file. (5) One commit that holds steps 2 to 4 with the installed files and edits; then the cells of group `tests` until each exits as expected, with additive commits. (6) `run` for `base`, `checks` and `final` in manifest order, `verify --candidate` with the last commit, the patches and `mutate`, the push of the seat's own branch for C1, `receipt` with the extra cell C1, then P9 and E1, each step with the moved runner at `skills/johnny-project-takeover/scripts/spec_bundle_runner.py`.
- **CHECK**: five lines, each `OK` or `CLEAN`, the last `EFFORT OK high`. **INSTALL**: `TEST` for the five `tests` entries and `EDIT OK` for each of the fifteen targets. **RED**: `RED VALID`, six cases, every one failed. The drafting seat's red at `cp/wave3` (`92ce7a5c`): it filled `base` and `branch` of a copy of the manifest with that commit and a branch name, the base's lint printed `LINT PASS`, and the base runner's `red` printed `6 tests collected`, `6 failed`, `RED VALID`. Neither the scratch directory nor any directory above it holds a pytest settings file, a `setup.py` or a `conftest.py` (the carried row S83R10-01).
- **P1**, **P2**, **T1**, **G1**, **V0** (`e08e82d3373547a5448040638fb22b1810dc9cf3`), **V1** (`verified <the new pin>`), **L1** (`LINT PASS`), **K1** to **K6** (`LINT PASS`), **O1** (`MAP OK <n>`): the manifest's cells, exit 0. **F0**, **F1**: F1's failure set is a subset of F0's.
- **D1**: the manifest's cell D1 prints exactly these lines:

```text
M	.claude-plugin/marketplace.json
M	.claude-plugin/plugin.json
M	.githooks/pre-push
M	.github/workflows/ci.yml
M	CodeReview.md
M	README.md
M	ci/README.md
M	ci/registered-failures.json
D	doc/handoffs/2026/workflow-governance/release-edits/84/codereview.new
D	doc/handoffs/2026/workflow-governance/release-edits/84/codereview.old
D	doc/handoffs/2026/workflow-governance/release-edits/84/specification-ticketing.new
D	doc/handoffs/2026/workflow-governance/release-edits/84/specification-ticketing.old
M	modules/tickets/TEMPLATE.md
R100	unreleased/skills/johnny-project-takeover/references/spec-bundle-readback.md	skills/johnny-project-takeover/references/spec-bundle-readback.md
R100	unreleased/skills/johnny-project-takeover/references/spec-bundle-seat-instruction.md	skills/johnny-project-takeover/references/spec-bundle-seat-instruction.md
R100	unreleased/skills/johnny-project-takeover/references/spec-bundle.md	skills/johnny-project-takeover/references/spec-bundle.md
M	skills/johnny-project-takeover/references/specification-ticketing.md
R100	unreleased/skills/johnny-project-takeover/references/ticket-ownership.md	skills/johnny-project-takeover/references/ticket-ownership.md
M	skills/johnny-project-takeover/scripts/README.md
R100	unreleased/skills/johnny-project-takeover/scripts/spec_bundle_lint.py	skills/johnny-project-takeover/scripts/spec_bundle_lint.py
R100	unreleased/skills/johnny-project-takeover/scripts/spec_bundle_readback.py	skills/johnny-project-takeover/scripts/spec_bundle_readback.py
R100	unreleased/skills/johnny-project-takeover/scripts/spec_bundle_runner.py	skills/johnny-project-takeover/scripts/spec_bundle_runner.py
R100	unreleased/skills/johnny-project-takeover/scripts/ticket_ownership.py	skills/johnny-project-takeover/scripts/ticket_ownership.py
M	tests/spec_bundle_readback_support.py
M	tests/spec_bundle_support.py
M	tests/test_plugin_payload_boundary.py
M	tests/test_plugin_publication.py
A	tests/test_wave4_release.py
M	tests/ticket_ownership_support.py
A	tests/wave4_release_sample/bundle/case.py
A	tests/wave4_release_sample/bundle/manifest.json
A	tests/wave4_release_sample/leaf.md
A	tests/wave4_release_sample/requirement.md
D	unreleased/README.md
```

- **VERIFY**: `verify --candidate <candidate>`: exit 0.
- **反向突變證據**: the manifest's `mutations` M01 to M12, each patch written by the seat against its last commit, run by `mutate`: each `MUTATION RED`. The STATEMENT lists each with its sentence. **MH**: the reviewer applies at least two patches by hand with `git apply` in a disposable clone of the candidate and runs the named test file whole; the named case fails.
- **CI evidence** (C1): one run on a commit of this branch with both jobs `success`, the ownership gate step printing `OWNERSHIP PASS` from `skills/johnny-project-takeover/scripts/ticket_ownership.py`, and `ci/check_registered_failures.py` printing no mismatch line on either job (the fourteen rows match the seven failures on each).
- **Receipt**: built by the moved runner's `receipt` from the captures in the out directory (CHECK, INSTALL, RED, the manifest's cells, the mutations, VERIFY), with `--extra-cell` for C1, `--tool` for the three scripts of the ticket 48 checker (`doc/reviews/workflow-governance/evidence/48/receipt_check.py:17-19`), and a `--statement` whose first line is `return:` and which lists each mutation with its sentence, the F0 and F1 failure sets side by side, the new pin, and the residue removed. It passes P9 (`python -I -X utf8 doc/reviews/workflow-governance/evidence/48/receipt_check.py <receipt> <worktree>`) and then E1 (`evidence_gate.py <receipt> --repo <worktree> --candidate <candidate> --tool skills/johnny-project-takeover/scripts/index_pins.py --tool skills/johnny-project-takeover/scripts/receipt_fence_check.py --evidence-root <out> --require-cell P1 --require-cell T1 --require-cell RED --require-cell M01 --require-cell V1 --require-cell F1`), E1 last.

## 正式環境移植 SOP

The release after review approval, integration and the owner's confirmation of each push. Ticket 71's paragraph "**The release, after review approval**" is the order; this SOP names this release's values. `<P>` is the new pin, and the commit `cp/wave3` reaches after integration is `<I>`.

1. Integrate this ticket into `cp/wave3`, read CI back, and rebuild `<P>` there with the generator: it must print `publication commit <P>` and `repinned <P> -> <P>`.
2. The check of `doc/runbooks/release.md`: `git ls-remote --tags https://github.com/johnnyliu365-sys/software-factory-plugin.git "refs/tags/plugin-v*"` lists `refs/tags/plugin-v0.5.0` at `e08e82d3373547a5448040638fb22b1810dc9cf3`, no `refs/tags/plugin-v0.6.0` and no version above 0.6.0. Otherwise HALT.
3. Each push below is shown first with `git push --dry-run` and the same arguments, and its output is given to the owner with the command. None deletes or force-moves a ref (the carried row on a release command written by hand). The owner runs each:
   - `git push https://github.com/johnnyliu365-sys/software-factory-plugin.git <P>:refs/tags/plugin-v0.6.0`; the dry run must show one new tag.
   - one new commit on the `marketplace` branch of the publication repository, whose parent is that branch's tip `bc8a2d2d2155ebcf3f04770c37a4dd41662036d7` (the local branch `publication-marketplace`, and `git ls-remote https://github.com/johnnyliu365-sys/software-factory-plugin.git refs/heads/marketplace` must print that id) and whose tree is only `.claude-plugin/marketplace.json` of `<I>`, made and pushed with:

     ```bash
     blob=$(git rev-parse <I>:.claude-plugin/marketplace.json)
     sub=$(printf '100644 blob %s	marketplace.json
' "$blob" | git mktree)
     top=$(printf '040000 tree %s	.claude-plugin
' "$sub" | git mktree)
     m=$(git commit-tree "$top" -p bc8a2d2d2155ebcf3f04770c37a4dd41662036d7 -m "marketplace: software-factory 0.6.0 at plugin-v0.6.0 (<P8>)")
     git push --dry-run https://github.com/johnnyliu365-sys/software-factory-plugin.git "$m:refs/heads/marketplace"
     ```

     where `<P8>` is the first eight digits of `<P>`; the dry run must show `bc8a2d2d..<m>` for `marketplace` and no `forced update`, and the push is the same line without `--dry-run`, then `git update-ref refs/heads/publication-marketplace "$m" bc8a2d2d2155ebcf3f04770c37a4dd41662036d7` only after it succeeds.
   - `git push origin refs/heads/publication-0.6.0:refs/heads/publication-0.6.0`; the dry run must show one new branch.
4. The publication repository's `main` is the owner's to move, by force-with-lease from the 0.5.0 commit, if the owner wants it to show 0.6.0; it is not a step of this release.
5. Fast-forward the development `main` to `<I>` and tag `v0.6.0` there, each after the owner confirms.
6. Read back from a fresh clone made with `--no-hardlinks`: check out `v0.6.0`, run `git branch publication-0.6.0 origin/publication-0.6.0`, then `--verify-only --ref refs/heads/publication-0.6.0`, which prints `verified <P>`; `git rev-parse origin/publication-0.5.0` prints `e08e82d3373547a5448040638fb22b1810dc9cf3`.
7. Remove the fourteen rows of decision 5 from `ci/registered-failures.json` in an additive commit; the CI run after the anchor push is red with `REGISTERED_NOW_PASSING` until it lands.
8. One smoke install through the public path of README sections (3) and (4), into a new configuration directory. If it fails: hold any announcement and report to the owner.
9. From the copy that step 8 installed, run the chain of decision 6 on the sample of `tests/wave4_release_sample/` and record the lines. This is the proof in real use; the acceptance test is the proof from the commit.

The record holds the pushed commit ids, `git ls-remote` of both repositories, the verify run, and the lines of steps 8 and 9.

## 完成回寫

- 實際檔案：`<paths>`
- commit：`<SHA>`
- WorkProgress：不適用
