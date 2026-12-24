# 92｜An implementation seat is not started without a bundle that the owner confirmed: one hook before a subagent is started, in the plugin's hook file

| 欄位 | 內容 |
| --- | --- |
| 對應規格 ID | `SPEC-AI-WORKFLOW-WORKFLOW-GOVERNANCE-20260805-01KZ6T8V2R4Y6B8D0F2H4J6M8P`（`REQ-20261120-044` themes T12, T16, T20 and T22 (5); order items 0n (1), 0ak items 1 to 3, 0am (3) and 0ap part 3 and (5)） |
| 規格撰寫 AI | the ticket-drafting seat D92-1, from the control plane's brief; the acceptance tests and the data files of bundle `92-1` by the same seat |
| 第一步排查起點 | `doc/context/workflow-governance/main.md` |
| PRD 索引 | `PRD-20261120-044` |
| 需求變更 | `CHG-20261120-044` |
| Sealed Context binding | 不適用 |
| Agent Context binding | ticket revision02 / receipt under the `out_dir` that the dispatch names / owner implementation seat, a new agent / worktree: the working copy that the dispatch names / branch: the manifest's `branch` / baseline: the manifest's `base` |
| 實作語言 | Python 3.11 with the standard library only; the hook's command is one POSIX shell line, fixed by the bundle（CONTEXT.md, the line on `CONTROL_PYTHON`, the only line there on the implementation language; the hook form of ticket 89） |
| Closure revision | revision02, which is revision01 with the exact fixes of the rule-only review RR92-1 (S92R1-01 to S92R1-08); revision01 was never dispatched. It is the closure revision of a new ticket; its first code review is its initial review (`CodeReview.md` §5, rule-review-label) |
| Strict checker | `mypy --strict --python-version 3.11` (mypy 2.3.0): cell T1 of the manifest |
| Profile / resource | the manifest's `seat` (`doc/runbooks/dispatch-model-profile.md`) |
| XSS classification | 不適用：no browser, WebView or DOM input; the program reads one JSON document and a few files and writes lines |
| 狀態 | `PLANNED` |
| 共同基準 | the manifest's `base` |
| 實作者 | `implementation-standard` seat, a new agent, in the worktree of the Agent Context binding |
| 審閱者 | `ticket-review` seat |
| 責任邊界 | the check program, the reference, the kept edit of the hook file and the README lines, all in the folder `doc/handoffs/2026/workflow-governance/release-edits/92/`; a test helper and two acceptance test files |
| 禁止修改 | every published path, `hooks/`, `unreleased/`, the files of tickets 83 to 90, `library/`, `modules/`, `ci/`, `.github/`, `.githooks/`, the root documents |
| 環境 | `LOCAL` and the CI of the development repository; nothing is published |

## 邊界宣告（機器可讀，整合前由閘門讀取）

```johnny-boundary
modify = doc/handoffs/2026/workflow-governance/release-edits/92/subagent_start_guard.py
create = doc/handoffs/2026/workflow-governance/release-edits/92/subagent_start_guard.py
create = doc/handoffs/2026/workflow-governance/release-edits/92/subagent-start-guard.md
create = doc/handoffs/2026/workflow-governance/release-edits/92/hooks-json.old
create = doc/handoffs/2026/workflow-governance/release-edits/92/hooks-json.new
create = doc/handoffs/2026/workflow-governance/release-edits/92/readme-subagent-hook.md
create = tests/subagent_start_guard_support.py
create = tests/test_subagent_start_guard_judging.py
create = tests/test_subagent_start_guard_hook_entry.py
forbid = skills/
forbid = .claude-plugin/
forbid = commands/
forbid = template/
forbid = hooks/
forbid = library/
forbid = modules/
forbid = unreleased/
forbid = ci/
forbid = .github/
forbid = .githooks/
forbid = doc/requirements/
forbid = doc/reviews/
forbid = doc/runbooks/
forbid = doc/handoffs/2026/workflow-governance/bundle/
forbid = doc/handoffs/2026/workflow-governance/dispatch/
forbid = doc/handoffs/2026/workflow-governance/release-edits/87/
forbid = doc/handoffs/2026/workflow-governance/release-edits/88/
forbid = doc/handoffs/2026/workflow-governance/release-edits/89/
forbid = doc/handoffs/2026/workflow-governance/release-edits/90/
forbid = tests/spec_bundle_support.py
forbid = tests/spec_bundle_readback_support.py
forbid = tests/ticket_ownership_support.py
forbid = tests/defect_record_support.py
forbid = tests/project_hooks_support.py
forbid = tests/git_command_guard_support.py
forbid = tests/worktree_slots_support.py
forbid = tests/test_defect_record_*
forbid = tests/test_gate_index_pins.py
forbid = tests/test_index_pins_content_kind.py
forbid = tests/test_project_hooks_*
forbid = tests/test_git_command_guard_*
forbid = tests/test_spec_bundle_*
forbid = tests/test_ticket_ownership_*
forbid = tests/test_worktree_slots_*
forbid = tests/test_wave4_release.py
forbid = tests/wave4_release_sample/
forbid = tests/test_plugin_*
forbid = tests/test_gate_contract.py
forbid = tests/test_entry_read_only_lookup.py
forbid = .gitattributes
forbid = AGENTS.md
forbid = Workflow.md
forbid = CodeReview.md
forbid = README.md
```

### 歸屬宣告與歸屬查核（機器可讀，推送與整合時由閘門讀取）

```johnny-ownership
feature = subagent start guard
feature = plugin hook before a subagent is started
```

```johnny-ownership-lookup
candidate = modules/tickets/workflow-governance/18-scrub-before-publication.md | a publication scrub whose boundary covers the whole of doc/ and tests/; it owns no hook of an agent host and no check of a dispatch
candidate = modules/tickets/workflow-governance/65-retire-engine-and-private-router.md | it retired the router library and may modify any file under tests/ for those deletions; it owns no hook of an agent host and no check of a dispatch
candidate = modules/tickets/workflow-governance/66-retire-bridge.md | it retired the cross-lifetime bridge and may modify any file under tests/ for those deletions; it owns no hook of an agent host and no check of a dispatch
```

The lookup block holds what `ticket_ownership.py lookup` printed for this leaf (decision 1).

## 使用者拍板與可觀察結果

Process tier: strict.

The tier is strict because the ticket adds a hook that refuses an agent's start of a seat, which is a confinement boundary, with its refusal lines and exits, and because it holds a kept edit of the plugin's hook file, which the release applies to a published rule-bearing file (`skills/johnny-project-takeover/references/specification-ticketing.md`, section rule-process-tier).

**The owner's words**, each verbatim from `doc/requirements/active/2026/workflow-governance/REQ-20261120-044.md`; the bundle's manifest carries the same quotations in `owner_words`:

- row "Owner instruction 2026-12-22 (hooks join the plugin; five gaps found by comparing with another project, "把掛勾補進工廠", "12345都做")": "把掛勾補進工廠" and "不然任何代理都不會遵守規則" (order item 0ak).
- row "Owner answer 2026-12-24 (the walked acceptance path, the list of cases, no dispatch without a confirmed bundle, "四項都A"; the measurement of the hook before a subagent is started)": "四項都A" (order item 0ap). Part 3 of the sample it answers is, in the control plane's words: "沒有你確認過的規格包就不能派工": a host hook refuses the start of an implementation seat whose instruction names no bundle with a confirmation record. Answer 4 allowed the measurement this ticket rests on (its item (5)). The same row records the owner's "真的很累", which it does not read as an instruction; nor does this ticket.

**The problem.** The rule on a test that fails first is in the plugin, and a control seat can still dispatch without asking for the evidence (order item 0ap). Since 0.6.0 a ticket is a spec bundle whose tests are proved red before the dispatch and whose read-back the owner confirms (`spec-bundle.md` section 6). The runner's `check` stops a seat that was started without that record (`CONFIRMATION MISSING`), but only a seat that runs `check`: a seat started with a paragraph of the control seat's own never runs it. A text rule does not stop this ("不然任何代理都不會遵守規則"; T22 (5): a reminder is no guard). The host's hook before the tool that starts a subagent is the one place that sees a seat's instruction before the seat exists (order item 0ap (5) (a)).

**What the owner will see after this ticket** (once the next release carries it):

- In a project that holds a spec bundle, a control seat that starts an implementation seat with a paragraph of its own is refused before the seat exists. The agent reads why, and what to do: write the bundle, show the owner the read-back, record the owner's answer.
- The same start with the seat instruction of `spec-bundle-seat-instruction.md`, naming the bundle's manifest and its digest, goes ahead once the owner's answer is recorded; a bundle changed after the confirmation, a missing or other record, a manifest that is not one of the project's bundles, no manifest or two are each refused with their own line.
- A seat that writes no product code (a ticket draft, a review, a decision support, a search) goes ahead when the first line of its instruction says so.
- A start made by a subagent there is judged by the same rules: a paragraph of its own is refused; a declared kind and a confirmed seat instruction go ahead.
- A project without a bundle, and a folder outside any project, is refused nothing, unless the host's input cannot be read (reference section 2), which is refused in every folder.
- Where the check cannot run (no Python 3.11, the program missing, a host that does not give the plugin's folder, a host or a version whose input the program cannot read), no subagent is started at all, in any folder; the user then installs Python, or updates or removes the plugin (reference section 7 item 6).
- The published 0.6.0 commit does not change: `--verify-only` still prints `verified` with the pin of ticket 86.

The bundle is `doc/handoffs/2026/workflow-governance/bundle/92-1/`. Its files are the contract; this leaf does not restate them. The input, the mark, the kinds of a start, the check of an implementation dispatch, the lines and exits, the hook entry and its command are in the reference `data/subagent-start-guard.md` of the bundle, installed whole to `doc/handoffs/2026/workflow-governance/release-edits/92/subagent-start-guard.md`.

### Items

- **A. One hook before a subagent is started**, in the plugin's hook file, on the tool `Agent` (and `Task`), running the check program the plugin ships: reference sections 1 and 7; the kept edit `hooks-json.old` to `hooks-json.new`, whose old text is ticket 89's new hook file.
- **B. An implementation seat is not started without a confirmed bundle**: reference section 5; findings `NO_BUNDLE`, `MANIFEST_NOT_NAMED`, `MANIFEST_OUTSIDE`, `MANIFEST_MISSING`, `MANIFEST_DIGEST` and the runner's own `CONFIRMATION MISSING`, `INVALID` and `MISMATCH`.
- **C. What is an implementation dispatch**: reference section 4; a declared kind from a fixed list on the first line; a start made by a subagent is judged alike. Decision 2.
- **D. When it applies**: reference section 3; the place of a bundle's manifest is the mark. Decision 4.
- **E. Failing closed where the host allows**: reference sections 6 and 7; `onFailure` `block` beside the wrapper of the command, a time limit of 10 seconds, faults that refuse. Decision 5.

### Not in this ticket

- Any change of ticket 89's files, of the runner, of the lint or of the read-back (they are read, never written); any git hook.
- The project's list of cases and the walked acceptance path (parts 1 and 2 of order item 0ap, other tickets).
- A check of what a seat does after it is started.
- A release: the files wait outside the payload (decision 7).
- A session of an agent host in a test: every test runs the program, or the hook's command through bash, as a process with a standard input of the measured shape.

### Decisions, with their evidence

The drafting seat D92-1 ran each probe below in its working copy `.worktrees/slot-02`, detached at `6e9136d058472e16a8e135d4176a4f876871a007` on `cp/wave3`, and in temporary folders of its own. Python 3.11.9, pytest 9.1.1, mypy 2.3.0, git 2.54.0.windows.1, Git Bash. Where it says "the prototype", it means a throwaway implementation of the check program, written to see that the acceptance tests can pass, and not kept; a prototype result is the seat's statement, not evidence. The measurement of the host is the control plane's (order item 0ap (5)); the seat started no session of a host.

1. **A new ticket.** The features, a guard of the start of a subagent and a plugin hook before a subagent is started, are declared by no leaf (`ticket_ownership.py lookup`, below), and "a new ticket number is for a feature no ticket owns" (`ticket-ownership.md`, line 3). Ticket 89 owns `plugin hook before a shell command`, `git command guard of an agent` and `project copy guard of an agent`: a hook on another tool with another program. It is `PLANNED`, so this work could be a revision of it, as its item F was; it is not, because the brief asks that nothing of ticket 89 change and because the two refusals share no reading, no program and no test, so one closure would join two independent verifications (`ticket-decomposition.md`, Decomposition method, item 4). Ticket 83 owns `spec bundle seat instruction` and `confirmation record of a read-back`; this ticket reads both and changes neither: it reads the first line of the seat instruction and calls the runner's `confirmation_line`. Ticket 82 owns the published `hooks/hooks.json` (`create = hooks/hooks.json`) and declares no feature; this ticket changes no published path. **The kept edit stands on ticket 89's.** Its old text, `hooks-json.old`, is byte for byte ticket 89's `hooks-json.new` (`test_the_kept_old_text_is_the_new_hook_file_of_ticket_89` reads `release-edits/89/hooks-json.new`), and its new text adds one entry after ticket 89's. So: ticket 92 is dispatched only after ticket 89 is `INTEGRATED` on `cp/wave3`, and so after tickets 88 and 90, which ticket 89 waits for (its decision 12); a change of ticket 89's new text in its review or integration turns that case red here, and the control plane then revises this bundle before the read-back; the release applies ticket 89's edit and then this one, which is the same as writing this ticket's new text, and both go in one release. **The lookup**, run in the working copy with the leaf added to the index, printed `CANDIDATE` for tickets 18, 65 and 66, each through its `modify = tests/` entry (ticket 18 through `modify = doc/` too), and with the block filled `LOOKUP PASS 3`; ticket 89 is not a candidate (no shared feature, no overlapping `modify`, `create` or `delete` entry). **How many tickets**: items B to D are one reading of one input by one program, and A and E are its hook entry and its failure rules; split, two tickets would write one program. So one closure: `READY_LOW_MODEL`, with the reference fixing every design choice.
2. **Item C exactly** (reference section 4). The measured input gives the instruction whole (`prompt`) and a subagent type (`subagent_type`, seen only as `general-purpose`); which other types exist and what each may write is not measured, and a project can define a type of its own name. So the type is not read, and the firmest rule is the instruction's fixed form: every start in a project that uses bundles is an implementation dispatch unless the first line of its instruction declares one of four kinds, `seat_kind: "<kind>"` with `ticket-drafting`, `review`, `decision-support` or `search`; an implementation dispatch must be the seat instruction of `spec-bundle-seat-instruction.md` (its first line exactly) with a confirmed bundle. The seats of `doc/runbooks/dispatch-model-profile.md`, each as the check tells it: a ticket-drafting seat (profile `ticket-review`) declares `ticket-drafting`; a rule-only review seat and a code review seat (`ticket-review`, `elevated-review`) declare `review`; a `decision-support` seat declares `decision-support`; an `implementation-standard` or `implementation-elevated` seat is started with the seat instruction; a search of the host declares `search`. **Doubtful shapes**: an instruction in the fixed form of the seat instruction is a dispatch, judged by item B; an instruction of free text that tells a seat to change product files has no kind line and is refused (`NO_BUNDLE`), the miss the owner showed; a seat declared as a review that is told to "also fix what it finds" goes ahead, because the program does not read past the first line, and a check of the wording would refuse honest reviews and be dodged by other words (`not_built`, reference section 9); a subagent type that cannot write gets no exemption and declares `search`, at the cost of one line, because the type's tools are not measured; a start made by a subagent (`agent_id` present, order item 0ap (5) (e)) is judged by the same rules, because part 3 asks for a confirmed bundle at every dispatch and the hook sees a subagent's start as it sees the main session's; who may start other agents is the P0 of `AGENTS.md`, which lets the reviewer orchestrate and forbids it to an implementation owner, and the hook cannot tell the two apart, so it does not judge who starts a seat (reference sections 4 and 9; the rule-only review RR92-1, S92R1-02). The direction of each: a false refusal costs the control seat one added line or one rewritten start; a miss lets code be written without a confirmed bundle, which is what the owner asked to stop. There are two wide go-rounds: the kind line itself, by which a control seat can declare a kind and ask for code, and the first line of the seat instruction with the two manifest lines of any confirmed bundle of the project, followed by other work (reference sections 5 and 9; the rule-only review RR92-1, S92R1-01). Both are said plainly in `not_built`, and the runner's `check`, the boundary gate and the review stay the guard of the code that seat writes. `test_a_start_that_is_not_the_seat_instruction_is_refused_whatever_its_wording`, `test_a_declared_seat_that_writes_no_product_code_runs`, `test_a_start_made_by_a_subagent_is_judged_by_the_same_rule`.
3. **Item B exactly** (reference section 5). The manifest's path and digest are the seat instruction's own fields, `manifest: "<path>"` and `manifest_sha256: "<sha256>"`, each on exactly one line, so an instruction that names two manifests, or none, is refused (`MANIFEST_NOT_NAMED`); the control plane's dispatch files hold each once (`doc/handoffs/2026/workflow-governance/dispatch/JAS-86-2.yaml`, lines 7 and 8). A path that is not absolute is taken relative to the top of `cwd`'s work tree; any path, resolved with links and `..`, must be the place of a bundle's manifest (`spec-bundle.md` section 1) below the top or the main worktree, else `MANIFEST_OUTSIDE`; so a linked worktree or a slot of ticket 90 whose branch predates the bundle names the main worktree's file by its absolute path (`test_a_linked_worktree_and_a_slot_are_judged_as_their_project`). The file's sha256 must equal the instruction's (`MANIFEST_DIGEST`), so an instruction written before a change of the bundle is refused. The record is judged by the plugin's own code path: the program puts its own folder first on `sys.path` and imports `spec_bundle_runner` from it, as `ticket_ownership.py` does (`ticket-ownership.md`, the second paragraph; `ticket_ownership.py`, `load_runner`), and calls `confirmation_line` (`spec_bundle_runner.py`, lines 571 to 590), whose line is the finding, word for word that of `check` (`spec-bundle.md` section 5.2). It runs nothing of the project: the runner is the plugin's, the manifest is read as bytes, and no git is started (`test_the_program_runs_nothing_of_the_project`). A manifest of an older schema is judged alike, because the record's rule holds "for a bundle of any schema" (`spec-bundle.md` section 5.2) and the manifest is not parsed (`test_a_bundle_of_an_older_schema_is_judged_by_the_same_rule`). Each refusal text, its code and its fix line are in reference section 6.
4. **Item D exactly** (reference section 3). The mark is the bundle itself: a regular file at `doc/handoffs/<year>/<feature>/bundle/<ticket-id>-<n>/manifest.json` in the top of `cwd`'s work tree or in its main worktree. It is the place every bundle stands (`spec-bundle.md` section 1), so a project that uses bundles cannot forget to set it, and a folder without one is refused nothing (`test_a_folder_or_a_project_that_does_not_use_bundles_is_not_judged`). The marks of the other tickets of the package say something else: ticket 88's `.githooks/hooks-manifest.json` that the project turned the commit hook on, ticket 90's `.worktree-slots.json` that it uses fixed working copies. The top and the main worktree are read from the `.git` entry and git's `gitdir:` and `commondir` files, with no git process: this host's working copy holds `gitdir: C:/Users/User/Desktop/Johnny_AI_Skill/.git/worktrees/slot-02`, and that folder's `commondir` holds `../..` (read by D92-1). The main worktree counts because a linked worktree whose branch predates the first bundle holds none. **A project that has bundles but no mark** cannot exist under this rule; a project whose bundles stand elsewhere than that place, and a project before its first bundle, meet no check, which `not_built` says. Measured by D92-1: a folder that is not a worktree but lies inside this checkout, such as `.worktrees/92-draft-scratch/`, is judged as the checkout, because the nearest `.git` above it is the checkout's.
5. **Item E exactly** (reference section 7). The entry: `matcher` `Agent|Task`, one hook with `type` `command`, the command, `timeout` 10 and `onFailure` `block`, the second entry of `PreToolUse` after ticket 89's, which does not change. The matcher is the one the control plane measured (order item 0ap (5); the brief's table: "matcher `Agent|Task`"); `Task` is kept for an older version, not measured. **The command** follows ticket 89's (its reference section 7 items 2 and 3): it reads its input, refuses when the program is missing, tries `py -3`, `python3` and `python` for a Python 3.11 or later, refuses when none is found, and turns any exit of the program other than 0 and 2 into a refusal with its own line. It has no first step that skips Python, because whether a start is judged depends on the folder, which only the program reads. **Time on this host**, the hook's command run through Git Bash with the prototype, the test helper's `py` stub and the test's own Python, in a temporary folder, five runs each, two rounds: a paragraph refused in a project with a bundle 655 644 929 786 723 and 663 646 646 662 644 ms; a confirmed seat instruction, which imports the runner, 710 660 666 661 678 and 678 665 661 663 664 ms; a declared review 651 647 645 644 647 and 650 641 660 646 644 ms; a folder outside any project 640 651 677 660 649 and 222 648 663 675 645 ms. The program alone, started as the tests start it, took 53 to 95 ms with a first run of about 0.5 s now and then. So the limit of 10 seconds is reached by no normal judging. **The leaf's limit**: a confirmed seat instruction judged through the hook's command takes at most 3000 ms on this host, the median of five (cell MH, by the reviewer). **A host or version without a means**: without `onFailure` (an older first host, or the second host if it ignores the field) a time-out or a shell that cannot start lets the start go ahead and the agent is told nothing (order items 0n (1), 0am (3) (c)); the wrapper still refuses every other failure; `not_built` says so. **What failing closed costs**: where the check cannot run, no subagent of any kind is started, in any folder, the searches of the host included (`test_the_command_refuses_every_start_when_no_python_is_found`); the user installs Python, or updates or removes the plugin.
6. **The second host.** Nothing of it is measured: whether it has a tool that starts a subagent, its name, whether a plugin's hook sees it, what its input holds (the brief, "Not measured"; order item 0ap (5)). What holds without it: every case of `test_subagent_start_guard_judging.py` gives the program an input of the measured first-host shape, and the judging is proved for any host that gives `tool_name`, `cwd` and `tool_input.prompt` in that form; whether it does is a step of the 正式環境移植 SOP. One fact is the owner's own: its SessionStart hook wrote the plugin's folder in place of `${CLAUDE_PLUGIN_ROOT}` (`REQ-20261103-043`, line 54), which the tests imitate (`run_hook`).
7. **Where the files stand until the release**, as ticket 87 decided (its decision 2: "So the files wait in a folder outside the payload that no test reads") and as ticket 89 does (its decision 6): `doc/handoffs/2026/workflow-governance/release-edits/92/` holds the program, the reference, the README lines and the hook file as an exact edit. The tests reach them through one constant, `RELEASE` of `tests/subagent_start_guard_support.py`, and ticket 89's new hook file through `HOOKS_89_NEW`; each test lays out a plugin folder of its own as the release will (the program beside the published `spec_bundle_runner.py`, the new hook file at `hooks/hooks.json`). The release ticket then: moves subagent_start_guard.py to `skills/johnny-project-takeover/scripts/`, beside the runner it imports, and subagent-start-guard.md to `skills/johnny-project-takeover/references/`; writes `hooks-json.new` to `hooks/hooks.json`, after or in place of ticket 89's edit, and in the same commit changes `EXPECTED_HOOKS` of `tests/test_plugin_session_hook.py`, ticket 89's `hook_command` helper, which asserts one `PreToolUse` entry (`tests/git_command_guard_support.py`, `hook_command`), and ticket 89's two cases that read its kept hook files, `test_the_kept_old_text_is_the_published_hook_file` and `test_the_new_hook_file_keeps_the_session_hook_and_adds_one_hook_before_a_shell_command`, the second of which holds the `PreToolUse` list to one entry; changes `RELEASE` to the scripts folder and `HOOKS_NEW` to `hooks/hooks.json`, and takes `HOOKS_OLD` out of `require_release_files`, because the release deletes the files that `HOOKS_OLD`, `HOOKS_NEW` and `HOOKS_89_NEW` name and every case of this ticket would otherwise fail in `Sandbox`; replaces `test_the_kept_old_text_is_the_new_hook_file_of_ticket_89` with a case that holds the published file equal to the new text, and `test_the_new_hook_file_keeps_every_entry_and_adds_one_hook_before_a_subagent_is_started` with one that holds the published `PreToolUse` list to ticket 89's entry followed by this ticket's (the rule-only review RR92-1, S92R1-07); adds a section for the program to the scripts README with its name and the count (`ReadmeNamesEveryScript` of `tests/test_gate_contract.py`); adds the paragraphs of `readme-subagent-hook.md` to the README section of the new version; adds a row for the reference to the 流程索引 of `AGENTS.md`; deletes the folder. Nothing under a published path changes here, so V1 prints `verified` with the pin of ticket 86 (`refs/heads/publication-0.6.0`).
8. **This repository.** Before the release nothing of this ticket acts here: the sessions here run the installed plugin, which is the released 0.6.0 with only the SessionStart hook, and the files of this ticket are outside the payload. After the release, when the owner installs it, this repository holds bundles, so every start of a subagent here is judged. The control plane's own starts must then hold: a drafting seat's instruction starts with `seat_kind: "ticket-drafting"`, a rule-only or code review seat's with `seat_kind: "review"`, a decision-support seat's with `seat_kind: "decision-support"`; an implementation seat's instruction is its dispatch file's text, whose first line is the seat instruction's and which names the manifest by its path relative to the checkout and its digest (as `JAS-86-2.yaml` does), and the record stands beside the bundle in the checkout. A session started in a folder under `.worktrees/` is judged as the checkout or as that slot (decision 4). No seat here starts an agent of its own (each brief says so); a seat that tried would be judged by the same rules as the control plane's own starts.
9. **Which runner, the tests and the mutations.** The runner does not change: the seat runs every step with `skills/johnny-project-takeover/scripts/spec_bundle_runner.py` of its worktree, which is the base's (ticket 85, decision 8). The acceptance tests are two files and a helper, black-box: each runs the program as a process with a standard input of the measured shape, or the hook's command through bash, on scratch projects the test makes, with a bundle and a confirmation record of `spec-bundle.md` section 6 that the test writes; an empty global git configuration, no system configuration, a home folder and `GIT_CEILING_DIRECTORIES` in the test's temporary folder; no session of a host. They pass `mypy --strict --python-version 3.11` with no `Any`, `cast` or `type: ignore` (`Success: no issues found in 4 source files`, run by D92-1 with the prototype). They collect at the base, and every case fails there because the files of the ticket do not exist: `Sandbox` and `require_release_files` assert that they do before each run. The base runner's `red`, run by D92-1 in its working copy on a copy of the bundle with `base` and `branch` filled: 24 cases collected, `24 failed`, `RED VALID`, each with `AssertionError: the file does not exist`. With the prototype, and ticket 89's new hook file placed where its integration leaves it, the two files gave `24 passed`. `pass_at_base` is empty: a new ticket (`spec-bundle.md` 5.4). Twenty-four mutations name their case; D92-1 applied each to its prototype, or to `hooks-json.new` or `hooks-json.old` for M18 to M22 and M24, and ran the case: each failed. Mutations M18 to M22 and M24 change a kept data file, not a test. The implementing seat writes the patches after its commit. The hook entry is pinned by `test_the_new_hook_file_keeps_every_entry_and_adds_one_hook_before_a_subagent_is_started` (its fields, its bytes as `json.dumps(indent=2)` plus a line break, every entry of the old text unchanged).
10. **The plain sentences and `not_built`.** One sentence per case, twenty-four, in `zh-Hant`, each saying what the owner would see when the case passes. `not_built` holds twelve entries (two added by the rule-only review RR92-1: any confirmed bundle as a way round, S92R1-01, and who may start other agents, S92R1-02), among them the six the brief requires: the kind line as a way round the check; a control seat that writes the code itself; what a started seat does; the second host; a failure on a host or version without the blocking option; a person. `owner_words` holds three quotations, each found in its row by the seat's script before writing.
11. **The full-suite cells, the boundary, the tier, the profile and the difficulty.** F0 (base clone, host lock) and F1 (worktree, host lock), as `spec-bundle.md` 5.5 and 5.7 require; F1's failure set is a subset of F0's. The boundary creates the eight paths of the ticket; `modify` names the program because the gate's grammar needs one `modify` entry; `forbid` holds every published tree, `hooks/` among them, the files of tickets 83 to 90 and ticket 82's tests (`tests/test_plugin_*`), which must stay unchanged. Tier strict (above). `implementation-standard` with the reviewer `ticket-review` (`doc/runbooks/dispatch-model-profile.md`, selection rule 2); no `HardTicketAssessment`, since decision 1 finds no further split and the reference leaves no design choice open. The manifest's `seat` takes its profile from the registry and its model and effort from `doc/handoffs/2026/workflow-governance/usage-expectation.json`; before the seat starts, the control plane looks up the provider's current model tiers (order item 0x). Difficulty low: one new standard-library program of one reading and a fixed order of checks, one import of a function the runner already has, and fixed data files.
12. **What must hold at this ticket's dispatch.** Ticket 89 is `INTEGRATED` on `cp/wave3`, so `doc/handoffs/2026/workflow-governance/release-edits/89/hooks-json.new` holds the bytes of this bundle's `hooks-json.old`; if they differ, the control plane revises this bundle before the read-back. Ticket 86 is `INTEGRATED`, `refs/heads/publication-0.6.0` names the commit that `.claude-plugin/marketplace.json` pins and V1 at the base prints `verified` with it; `release-edits/` holds no folder `92`; `skills/johnny-project-takeover/scripts/spec_bundle_runner.py` at the base has `confirmation_line` as reference section 5 item 5 cites it, and `spec-bundle-seat-instruction.md` at the base has the first line that reference section 5 item 1 quotes. The control plane fills `base` and `branch`, runs the lint with the leaf, makes the read-back with `spec_bundle_readback.py show`, writes the record after the owner's answer with `record`, and runs RED0.

## 實作範圍、依賴與 ticket elements

### 角色指派（必填）

- 流程／Grill／ticket owner：control plane.
- implementation owner：`implementation-standard` seat in the worktree of the Agent Context binding, started with the model and effort of the manifest's `seat`.
- reviewer：`ticket-review` seat in its own worktree.
- **Owner override record**：`N/A`
- `ImplementationHandoff`：this ticket and the bundle `doc/handoffs/2026/workflow-governance/bundle/92-1/` at the digest on the state row, with its confirmation record beside it.
- `ImplementationReturn`：`COMPLETED → ACTION_COMPLETED`／`BLOCKED → HALT`／`CHANGE_DETECTED → REQUIREMENT_CHANGED → Grill`。An acceptance test that cannot pass without contradicting the reference, or the reference contradicting a test, is a `CHANGE_DETECTED` return naming the test and the section; so is a runner whose `confirmation_line` does not give what reference section 5 item 5 cites. The seat changes neither.

### 前端組合與依賴注入

**N/A reason**：a command-line program run by a host hook; no UI boundary.

- element 路徑：不適用
- 實際原始碼路徑：the paths in the boundary block
- 公開契約／資料模型：the input (reference section 2), the mark (section 3), the kinds of a start (section 4), the check of a dispatch (section 5), the lines and exits (section 6), the hook entry and its command (section 7).

## TDD 設計

The acceptance tests are written; the seat makes them pass and does not change them.

1. 正常行為：`test_a_folder_or_a_project_that_does_not_use_bundles_is_not_judged`, `test_the_seat_instruction_with_a_confirmed_bundle_runs`, `test_a_bundle_of_an_older_schema_is_judged_by_the_same_rule`, `test_a_declared_seat_that_writes_no_product_code_runs`, `test_another_tool_is_not_judged`, `test_the_new_hook_file_keeps_every_entry_and_adds_one_hook_before_a_subagent_is_started`, `test_the_command_is_ascii_and_names_the_program_in_the_plugin_folder`.
2. 規則違反／輸入錯誤：`test_a_paragraph_of_its_own_is_refused_with_the_code_and_what_to_do`, `test_a_start_that_is_not_the_seat_instruction_is_refused_whatever_its_wording`, `test_a_bundle_without_a_confirmation_record_is_refused`, `test_a_record_that_names_another_digest_or_breaks_the_form_is_refused`, `test_a_manifest_changed_after_the_confirmation_is_refused`, `test_an_instruction_that_names_no_manifest_or_two_is_refused`, `test_a_manifest_outside_the_bundles_of_the_project_is_refused`, `test_a_start_made_by_a_subagent_is_judged_by_the_same_rule`, `test_a_linked_worktree_and_a_slot_are_judged_as_their_project`, `test_the_command_refuses_a_paragraph_through_the_program`, `test_an_argument_is_a_usage_error_and_nothing_is_judged`.
3. 外部失敗／fail-closed：`test_an_input_that_cannot_be_read_is_refused_as_a_fault`, `test_a_runner_that_is_missing_refuses_as_a_fault`, `test_the_command_refuses_every_start_when_no_python_is_found`, `test_the_command_refuses_when_the_program_is_missing_or_fails`.
4. 回歸保護：`test_the_program_runs_nothing_of_the_project`, `test_the_kept_old_text_is_the_new_hook_file_of_ticket_89`, ticket 82's `tests/test_plugin_session_hook.py` and ticket 89's `tests/test_git_command_guard_hook_entry.py` in cell P1, and V1.

### 適用的缺陷類別

| # | 類別 | 是否適用 | 本工單的必要案例 |
| --- | --- | --- | --- |
| 1 | 路徑前綴誤匹配 | 是 | a manifest path relative, absolute with forward slashes and in the host's own form; `../elsewhere/...`; a manifest in another project; a file named manifest.json outside the bundle place, one folder short of it, the bundle folder itself and another file in it; a subfolder of the project, a slot inside it and a linked worktree outside it as `cwd`; a folder inside the checkout that is not a worktree (decision 4) |
| 2 | null／空字串／陣列 | 是 | an empty instruction; an input without `prompt`, `cwd` or `tool_name`, and `tool_input` that is a string; an empty manifest path; an empty record file; a project with `doc/handoffs/` and no bundle |
| 3 | 權限繞過 | 是 | a paragraph, a review told to fix, a seat instruction with a word before it, a blank line or a space before it, a kind outside the list, unquoted, in another case, with a trailing space or on a later line; a start by a subagent; the tool name `Task` and a start in the background; a record of another digest; a manifest changed after the confirmation |
| 4 | Token 格式與比較 | 是 | the first line compared exactly; `manifest_sha256` in upper case and one digit short; the manifest's sha256 against the instruction's and the record's; the tool name `agent` in lower case is not judged |
| 5 | 錯誤碼是否一致 | 是 | the eight findings and `CHECK_FAULT` with its three reasons, each with its one fix line; exit 0, 2 and 3 only; the command's own three lines |
| 6 | 例外是否會拋出 | 是 | an input that is not JSON, not UTF-8 or not an object; a runner that is missing or exits at import; any other error: each a refusal with `CHECK_FAULT`, never a pass; no Python, a missing program and a program that exits 1 or 3, each refused by the command |

## 完成定義與證據

Before the dispatch, the control plane fills the manifest's two `<AT_DISPATCH>` values (decision 12), makes the read-back with `spec_bundle_readback.py show`, writes the confirmation record after the owner's answer with `record`, and runs **RED0**: the base runner's `red` on the frozen bundle, `RED VALID`.

- **Order**: the dispatch file gives the steps of the seat instruction, with the runner of the worktree, in this order: `check`, `install` and `red` before the first edit, returning `BLOCKED` at the first exit that is not 0; the code until every cell of the group `tests` exits as expected; the commit; `run` for `base`, `checks` and `final` in manifest order; `verify --candidate` with the last commit; the patches and `mutate`; C1 after the push; `receipt` with the extra cell C1; P9 and E1.
- **CHECK**: five lines, each `OK` or `CLEAN`, the last `EFFORT OK high`. **INSTALL**: the five lines, then `TEST` for the three `tests` entries and `DATA` for the four data files. **RED**: `RED VALID`, 24 cases, every one failed. RED0 at the dispatch base is the evidence. Before it, the drafting seat D92-1 ran the base runner's `red` with `base` and `branch` filled in a copy of the manifest: 24 cases collected, `24 failed`, `RED VALID`, each with `AssertionError: the file does not exist`; that is a statement. The draft with `<AT_DISPATCH>` prints `BAD_VALUE base` and `BAD_VALUE branch` at the lint, as every draft does until the control plane fills them; the filled copy printed `LINT PASS`, and with `--ticket` also `STATE_DIGEST`, as every leaf does until its dispatch writes the digest.
- **LOOKUP**: at the dispatch base the control plane runs `ticket_ownership.py lookup` for this leaf, which must print `CANDIDATE` for exactly tickets 18, 65 and 66 and `LOOKUP PASS 3`, and `map --check`, which must pass after `map --write` is committed with the leaf.
- **P1**, **T1**, **V1** (`verified` with the pin of ticket 86), **L1** (`LINT PASS`): the manifest's cells, exit 0. **F0**, **F1**: F1's failure set is a subset of F0's.
- **D1**: the manifest's cell D1 prints exactly these lines:

```text
A	doc/handoffs/2026/workflow-governance/release-edits/92/hooks-json.new
A	doc/handoffs/2026/workflow-governance/release-edits/92/hooks-json.old
A	doc/handoffs/2026/workflow-governance/release-edits/92/readme-subagent-hook.md
A	doc/handoffs/2026/workflow-governance/release-edits/92/subagent-start-guard.md
A	doc/handoffs/2026/workflow-governance/release-edits/92/subagent_start_guard.py
A	tests/subagent_start_guard_support.py
A	tests/test_subagent_start_guard_hook_entry.py
A	tests/test_subagent_start_guard_judging.py
```

- **VERIFY**: `verify --candidate <candidate>`: exit 0.
- **反向突變證據**: the manifest's `mutations` M01 to M24, each patch written by the seat against its last commit, run by `mutate`: each `MUTATION RED`. The STATEMENT lists each with its sentence. **MH** (by hand, the reviewer, in its review record): at least two patches applied with `git apply` in the reviewer's own working copy, detached at the candidate, and the named test file run whole, the named case failing, each patch then reverted with `git apply -R`; and the time of decision 5: in a scratch project with one bundle and its record, and a plugin folder laid out as the tests lay it out, the hook's command run through Git Bash with the input of a confirmed seat instruction five times, its median at most 3000 ms on this host, with the five times and the median written in the cell.
- **CI evidence** (C1): one run on a commit of this branch with both jobs `success`, the ownership gate step printing `OWNERSHIP PASS`, and `ci/check_registered_failures.py` printing no mismatch line on either job; the acceptance tests run there on Linux and on Windows.
- **Receipt**: built by `receipt` from the captures in the out directory (CHECK, INSTALL, RED, the manifest's cells, the mutations, VERIFY), with `--extra-cell` for C1, `--tool` for the three scripts of the ticket 48 checker (`doc/reviews/workflow-governance/evidence/48/receipt_check.py:17-19`), and a `--statement` whose first line is `return:` and which lists each mutation with its sentence, the F0 and F1 failure sets side by side, and the residue removed. It passes P9 (`python -I -X utf8 doc/reviews/workflow-governance/evidence/48/receipt_check.py <receipt> <worktree>`) and then E1 (`evidence_gate.py <receipt> --repo <worktree> --candidate <candidate> --tool skills/johnny-project-takeover/scripts/index_pins.py --tool skills/johnny-project-takeover/scripts/receipt_fence_check.py --evidence-root <out> --require-cell P1 --require-cell T1 --require-cell RED --require-cell M01 --require-cell V1 --require-cell F1`), E1 last.

## 正式環境移植 SOP

- None by this ticket. Nothing is published; the publication commit and the marketplace pin do not change (V1). After the integration the control plane adds to the carried rows of `REQ-20261120-044` what the release of the next version does with the folder `release-edits/92/` (decision 7), and that it goes in the release that carries ticket 89's files.
- **Verification after that release, by the owner** (no seat does it; the control plane gives the commands in its report, in the form T4 (d) sets):
  1. On the first host, in a scratch git repository that holds one bundle at `doc/handoffs/2026/demo/bundle/1-1/manifest.json` and no record, the owner asks an agent to start a subagent with the instruction "Implement ticket 1.". Expected: the start is refused and the agent shows the three lines of reference section 6 with `NO_BUNDLE`; no subagent starts. Then the owner asks for a subagent whose instruction's first line is `seat_kind: "search"`: it starts. On the owner's other machine with an older version of the first host, the same, and `/hooks` in that host's terminal lists the three hooks; if they are not listed, that version rejects the entry, and the control plane opens a revision. If on either machine the first subagent starts, or the second is refused, or every subagent is refused in a folder outside the repository, the owner removes the plugin with the commands of README section 3 and the control plane opens a revision.
  2. On the second host, after trusting the changed hook in its terminal as README section 4 says, the same two requests. Expected: the same. If the first subagent starts, or the host has no such tool, the control plane records that as a finding for a revision of this ticket; until then `not_built` stands for that host. If every subagent is refused there, the owner removes the plugin with the commands of README section 4, step 5, and the control plane opens a revision.
- Rollback: the release ticket's own; this ticket changes no published file.

## 完成回寫

- 實際檔案：
- commit：
- WorkProgress：不適用
