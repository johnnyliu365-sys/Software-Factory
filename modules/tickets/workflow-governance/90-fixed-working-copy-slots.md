# 90｜A project's working copies are a fixed, numbered set made once: a seat takes a free slot, works in it and gives it back clean, no new copy is made, and a stray copy is refused

| 欄位 | 內容 |
| --- | --- |
| 對應規格 ID | `SPEC-AI-WORKFLOW-WORKFLOW-GOVERNANCE-20260805-01KZ6T8V2R4Y6B8D0F2H4J6M8P`（`REQ-20261120-044` themes T12 and T22 (5); order item 0an (5) and (6), beside order items 0ak, 0al and 0am） |
| 規格撰寫 AI | the ticket-drafting seat D90-1, from the control plane's brief; the acceptance tests and the data files of bundle `90-1` by the same seat |
| 第一步排查起點 | `doc/context/workflow-governance/main.md` |
| PRD 索引 | `PRD-20261120-044` |
| 需求變更 | `CHG-20261120-044` |
| Sealed Context binding | 不適用 |
| Agent Context binding | ticket revision02 / receipt under the `out_dir` that the dispatch names / owner implementation seat, a new agent / worktree: the slot under `.worktrees/slot-NN` that the dispatch names (decision 8) / branch: the manifest's `branch` / baseline: the manifest's `base` |
| 實作語言 | Python 3.11 with the standard library only（CONTEXT.md Implementation language） |
| Closure revision | revision02, which is revision01 with the exact fixes of the rule-only review RR90-1 (S90R1-01 to S90R1-16); revision01 was never dispatched. It is the first closure revision of a new ticket; its first code review is its initial review (`CodeReview.md` §5, rule-review-label) |
| Strict checker | `mypy --strict --python-version 3.11` (mypy 2.3.0): cells T1 and T2 of the manifest |
| Profile / resource | the manifest's `seat` (`doc/runbooks/dispatch-model-profile.md`) |
| XSS classification | 不適用：no browser, WebView or DOM input; the program reads git's answers and two small JSON files and prints lines |
| 狀態 | `IN_PROGRESS`; dispatch=sha256:dabb94c071525e771a159f838389d4d4371d89bbbdc29680e557b0bcacbe3728 (`doc/handoffs/2026/workflow-governance/bundle/90-1/manifest.json`)（the token pins the bundle's manifest; revision02 dispatched by `doc/handoffs/2026/workflow-governance/dispatch/JAS-90-1.yaml` after the owner's answer to the read-back, "三張都派，88兩個選擇照建議", 2026-12-30） |
| 共同基準 | the manifest's `base` |
| 實作者 | `implementation-standard` seat, a new agent, in the slot of the Agent Context binding |
| 審閱者 | `ticket-review` seat |
| 責任邊界 | one program and its reference, and four kept release edits, all in the folder `doc/handoffs/2026/workflow-governance/release-edits/90/`; a test helper and three acceptance test files |
| 禁止修改 | every published path, `hooks/`, `unreleased/`, the files of tickets 83 to 89, `library/`, `modules/`, `ci/`, `.github/`, `.githooks/`, the root documents |
| 環境 | `LOCAL` and GitHub Actions on the development repository; nothing is published |

## 邊界宣告（機器可讀，整合前由閘門讀取）

```johnny-boundary
modify = doc/handoffs/2026/workflow-governance/release-edits/90/worktree_slots.py
create = doc/handoffs/2026/workflow-governance/release-edits/90/worktree_slots.py
create = doc/handoffs/2026/workflow-governance/release-edits/90/worktree-slots.md
create = doc/handoffs/2026/workflow-governance/release-edits/90/agents-worktree.old
create = doc/handoffs/2026/workflow-governance/release-edits/90/agents-worktree.new
create = doc/handoffs/2026/workflow-governance/release-edits/90/authority-lane.old
create = doc/handoffs/2026/workflow-governance/release-edits/90/authority-lane.new
create = doc/handoffs/2026/workflow-governance/release-edits/90/authority-correction.old
create = doc/handoffs/2026/workflow-governance/release-edits/90/authority-correction.new
create = doc/handoffs/2026/workflow-governance/release-edits/90/authority-residue.old
create = doc/handoffs/2026/workflow-governance/release-edits/90/authority-residue.new
create = tests/worktree_slots_support.py
create = tests/test_worktree_slots_make.py
create = tests/test_worktree_slots_take.py
create = tests/test_worktree_slots_give.py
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
forbid = tests/spec_bundle_support.py
forbid = tests/spec_bundle_readback_support.py
forbid = tests/ticket_ownership_support.py
forbid = tests/defect_record_support.py
forbid = tests/project_hooks_support.py
forbid = tests/git_command_guard_support.py
forbid = tests/test_defect_record_*
forbid = tests/test_gate_index_pins.py
forbid = tests/test_index_pins_content_kind.py
forbid = tests/test_project_hooks_*
forbid = tests/test_git_command_guard_*
forbid = tests/test_spec_bundle_*
forbid = tests/test_ticket_ownership_*
forbid = tests/test_wave4_release.py
forbid = tests/wave4_release_sample/
forbid = tests/test_plugin_*
forbid = tests/test_gate_contract.py
forbid = tests/test_entry_read_only_lookup.py
forbid = .gitattributes
forbid = .gitignore
forbid = AGENTS.md
forbid = Workflow.md
forbid = CodeReview.md
forbid = README.md
```

### 歸屬宣告與歸屬查核（機器可讀，推送與整合時由閘門讀取）

```johnny-ownership
feature = fixed working-copy slots
feature = worktree slot command
feature = stray copy check
```

```johnny-ownership-lookup
candidate = modules/tickets/workflow-governance/18-scrub-before-publication.md | a publication scrub whose boundary covers the whole of doc/ and tests/; it owns no working-copy slot, no slot command and no stray check
candidate = modules/tickets/workflow-governance/65-retire-engine-and-private-router.md | it retired the router library and may modify any file under tests/ for those deletions; it owns no working-copy slot, no slot command and no stray check
candidate = modules/tickets/workflow-governance/66-retire-bridge.md | it retired the cross-lifetime bridge and may modify any file under tests/ for those deletions; it owns no working-copy slot, no slot command and no stray check
```

The lookup block holds what `ticket_ownership.py lookup` printed for this leaf (decision 1).

## 使用者拍板與可觀察結果

Process tier: strict.

The tier is strict because the ticket adds a program with its own commands, lines and exit codes that refuses a seat's take while a stray copy exists, which is a confinement boundary, and holds kept edits of `AGENTS.md` and of `implementation-authority.md` (its residue rule among them), which the release applies to published rule-bearing files (`skills/johnny-project-takeover/references/specification-ticketing.md`, section rule-process-tier).

**The owner's words**, each verbatim from `doc/requirements/active/2026/workflow-governance/REQ-20261120-044.md`, row "Owner instruction 2026-12-24 (copies left after the work is done; a seat's command that copies the project is refused and sent to a fixed slot; "代理做事情永遠不清垃圾", "這個給我加進harness")" (order item 0an); the bundle's manifest carries the same quotations in `owner_words`:

- "代理做事情永遠不清垃圾" and "第三次了";
- "為什麼做完事情副本永遠不刪", "到底什麼原因" and "要講幾次";
- "任何席位下「複製專案」指令時直接被擋下並被導去取固定格", "這個給我加進harness" and "我不想再處理這種事情".

The control plane's reading in that row, which this ticket follows: "固定格" is "a fixed, numbered set of working copies that is made once and used again, so that the number of copies cannot grow with the tickets"; the fixed slots get a ticket, and the refusal of a seat's copy command belongs to the host guard of ticket 89; "我不想再處理這種事情" means no round of questions before the draft, and the defaults are put in the read-back.

**The problem.** The residue rule (`skills/johnny-project-takeover/references/implementation-authority.md:92-99`) binds the seat only: the seat hands its worktree back (line 97), and no sentence says what happens to a worktree handed back, to a review copy or to an integration clone; no script reads them. `AGENTS.md:58` tells an agent to make a worktree per ticket at `.worktrees/<ticket-id>`. So a copy was made for every piece of work and removing it was left to memory: on 2026-12-24 the control plane found 86 registered worktrees of tickets 50 to 86 in this checkout and removed them (order item 0an (3)).

**What the owner will see after this ticket:**

- In a project, its owner runs one command once: `worktree_slots.py make`. The project then has four working copies at `.worktrees/slot-01` to `slot-04` and a small tracked file `.worktree-slots.json` that says so. The number can be changed later by the same command.
- A seat, or the control plane for it, takes a free slot with `take`, at a named commit, on a branch or detached. It is clean: no file of anyone before is in it.
- When every slot is held, `take` refuses, names each holder and since when, and makes no copy.
- While any other registered worktree of the project exists, `take` refuses and prints the command that removes it, on every host; for a copy that still holds changes or commits on no branch, or that is locked, it says so and prints first how to keep them. The program removes no copy itself.
- `give` takes the slot back and cleans it. `give` never removes uncommitted work or commits on no branch: it refuses and lists them. `take` cleans a free slot whatever it holds, so work is done only in a slot taken with `take`. A holder that never comes back is dealt with by `reclaim`, which first shows what the slot holds.
- `report` prints each slot, its holder and since when, and every stray copy, and says by its exit whether there is one.
- After the release, the rules say this: the kept edits of `AGENTS.md` and `implementation-authority.md`.

The bundle is `doc/handoffs/2026/workflow-governance/bundle/90-1/`. Its files are the contract; this leaf does not restate them. The model, the commands, their lines and exits, and what ticket 89 reads are in the reference `data/worktree-slots.md` of the bundle, installed whole to `doc/handoffs/2026/workflow-governance/release-edits/90/worktree-slots.md`.

### Items

- **A. A fixed set of slots**: reference sections 1 and 3; `make`.
- **B. Taking a slot**: reference section 4; `take`, with the stray check of item D and the lock.
- **C. Giving a slot back**: reference sections 5 and 6; `give` and `reclaim`.
- **D. Reporting**: reference section 7; `report`, and the stray check of `take`.
- **E. The rules follow**: four kept edits (decision 7).
- **F. What ticket 89 needs**: reference section 8, pinned by `test_the_reference_states_what_the_guard_of_ticket_89_reads` (decision 6).

### Not in this ticket

- Any host hook, any change of ticket 89 or of `hooks/hooks.json`, and any git hook. The refusal of a seat's copy command before it runs is ticket 89's, in a revision (decision 6).
- The seats' output folders and scratch folders, and where captures are kept.
- Removing clones outside the repository, such as the integration clones in a temporary folder: they are not in the clone's worktree list, and the program cannot find them (reference section 7).
- A release, and any session of an agent host in a test.
- A person's own terminal.

### Decisions, with their evidence

The drafting seat D90-1 ran each probe below in its working copy, the slot `.worktrees/slot-01` of this checkout detached at `4cb780e7ae159119ee66ad46a328bffdae0177d3`, and in scratch repositories of its own made with `git init`, every git command of a scratch repository with an empty global configuration and `GIT_CONFIG_NOSYSTEM=1`. Python 3.11.9, pytest 9.1.1, mypy 2.3.0, git 2.54.0.windows.1, Git Bash. Where it says "the prototype", it means a throwaway implementation of the program by the drafting seat, written to see that the acceptance tests can pass, and not kept; a prototype result is the seat's statement, not evidence. The evidence is what the cells give at the dispatch base.

1. **A new ticket.** The features of items A to D are declared by no leaf: the map built from the leaves names no feature of a slot, a slot command or a stray check (`modules/tickets/ownership-map.json`). The rule files of item E, `AGENTS.md` and `skills/johnny-project-takeover/references/implementation-authority.md`, are paths of earlier tickets (among them 11, 14, 47, 67, 74 and 79 to 82 of the map), but this ticket changes neither: their new sentences wait as kept edits under `release-edits/90/` (decision 7), and the release ticket that applies them judges that change. No ticket owns those sentences as a feature: of the leaves whose boundary names the two paths only ticket 86 declares a feature, `plugin release 0.6.0`, which is the release and not these rules; the others have no `johnny-ownership` block, so by `ticket-ownership.md` section 4 their features are empty, and "a new ticket number is for a feature no ticket owns" (`ticket-ownership.md:3`). One sentence would have been a reopening: the seat instruction is the feature `spec bundle seat instruction` of ticket 83 (`modules/tickets/ownership-map.json`), so a line added to it would change a feature of an integrated ticket and reopen it (section 5). It is not needed (decision 7), so this ticket holds no edit of it and stays a new ticket only. Ticket 89 is `PLANNED`, not `INTEGRATED`, so the refusal of a copy command is a new revision of ticket 89, not a reopening (decision 6). The lookup, run in the working copy with the leaf added to the index, printed three candidates, tickets 18, 65 and 66, each through its `modify = tests/` entry; with the block filled it printed `LOOKUP PASS 3`. The control plane runs it again before it commits the leaf, because a leaf committed after this draft can add a candidate. **How many tickets** (`ticket-decomposition.md`, Decomposition method): the four commands act on one table and one lock and are accepted together (a take is only proved by a give and a report), so they are one closure, `READY_LOW_MODEL`.
2. **The slot model** (reference section 1). **Place and name**: `<top>/.worktrees/slot-NN`, two digits, because `AGENTS.md:58-61` already gives `.worktrees/` to an agent's worktrees and this repository ignores it (`.gitignore:2`), and because the control plane already named this seat's working copy `slot-01`. **Default 4**: work that runs at once today is one implementation seat, its review, an integration run that needs a work tree, and a second ticket in parallel (the brief); a project that needs more runs `make --count N`, from 1 to 99. **The table of holders** is the file `worktree-slots.json` in git's common folder of the clone: every linked worktree of the clone shares that folder (measured: `git rev-parse --git-common-dir` in a linked worktree of a scratch repository printed the main repository's `.git`), it is never tracked, and git ignores files it does not know there. **The mark** is the tracked file `.worktree-slots.json` at the top of the project, `{"count": N, "schema": 1}` and a line feed: tracked so that a fresh clone and the guard of ticket 89 can tell (`test_make_in_a_fresh_clone_reads_the_number_from_the_mark`); at the top, beside `.gitignore`, and not under `.githooks/`, whose files ticket 88's `install` owns through its own mark. `make` stages it and does not commit, as ticket 88's `install` does. **Run again**: the same number keeps every slot and the files in it (`test_make_run_again_with_the_same_number_keeps_every_slot`); a larger number adds slots; a smaller one removes the free slots above it with `git worktree remove` without force and refuses, changing nothing, while one of them is held (`SLOT_HELD`). **A slot whose folder was removed by hand** is listed by git as `prunable gitdir file points to non-existent location` (measured); `report` prints it `MISSING`, `take` passes over it, and `make` makes it again with `git worktree add --force --detach` and frees it (`test_make_remakes_a_slot_whose_folder_was_removed_by_hand_and_frees_it`), unless the head that git lists for it has commits on no branch: then `make` refuses `COMMITS_ON_NO_BRANCH`, because making it again leaves them unreachable (measured by the rule-only review RR90-1; `test_make_refuses_to_remake_a_held_slot_with_commits_on_no_branch`). A folder at a slot path that is not a registered worktree, such as a clone or a folder left after a failed removal, is refused (`SLOT_PATH_TAKEN`). **Measured**: when a file inside the worktree is held open by another process, `git worktree remove` exited 255 with `error: failed to delete '<path>': Invalid argument`, removed the worktree's other files and its registration, and left the folder with the held file. So `make` reports `NOT_DONE` for such a slot and the next `make` refuses its path until the folder is moved away; this is stated in reference section 3.
3. **Taking a slot** (reference section 4). Arguments: `--holder` (a run id), `--commit` and an optional `--branch`. The lowest-numbered free slot is chosen, so the same slots are used again first. The state it is left in: detached at the commit without `--branch`, as a review needs; with `--branch`, on that branch at the commit, because the runner's `check` reads `HEAD OK`, `BRANCH OK` and `STATUS CLEAN` and says "A detached `HEAD` is a branch mismatch" (`skills/johnny-project-takeover/references/spec-bundle.md:162-169`). An existing branch must point at the commit and must not be checked out elsewhere (measured: `git switch main` in a linked worktree printed `fatal: 'main' is already used by worktree at '<path>'`, exit 128). The cleaning is `git reset --hard`, `git clean -fdx`, `git switch --detach --discard-changes <commit>`, then `git status --porcelain --ignored` must print nothing (`test_take_leaves_no_file_of_anyone_before_it_in_the_slot`), and only then is a branch set, so that a slot that cannot be cleaned is left free and on no branch (`test_take_that_cannot_clean_the_slot_makes_no_branch_and_leaves_it_free`). A branch name is valid when `git check-ref-format --branch <name>` prints the name itself, because that command expands `@{-1}` to the branch checked out before (measured by the rule-only review RR90-1). The control plane measured on this host: a switch 0.37 to 0.61 s, a reset 0.75 s, a clean 1.19 s, a `git worktree add` 0.96 s and a `git worktree remove` 1.10 s (the brief). With the prototype, a test that makes two slots, takes one and reports ran in about 2.4 s on average (46 cases in 111 s). **Two takes at the same moment**: an exclusive lock file in the common folder, created with `O_CREAT | O_EXCL`; the second waits and then gets the next slot or `NO_FREE_SLOT` (`test_two_takes_at_the_same_moment_get_two_different_slots`); a lock held past `--lock-wait` is the fault `LOCK_BUSY` with the lock's content and what to do (`test_a_take_that_finds_the_lock_held_waits_and_then_stops_as_a_fault`). The refusals, codes and fix lines are reference section 4's table. **The stray check** is made by `take` under the lock, before anything changes; the host's own worktree folder `.claude/worktrees/` that `AGENTS.md:59-60` recognises is exempt, compared component by component (`test_only_the_slots_and_the_first_hosts_own_worktree_folder_are_not_strays`).
4. **Giving back** (reference sections 5 and 6). `give --holder` gives back the one slot the holder holds; any caller that names the holder may, and the program says plainly that a name is not proof (reference section 1). Before anything is removed it refuses `UNCOMMITTED` (every line of `git status --porcelain`, untracked files included, because a new file never added is work) and `COMMITS_ON_NO_BRANCH` (`git rev-list --count HEAD --not --branches --tags --remotes <commit taken at>`; measured in a scratch repository: one commit made detached after the take counted 1, and 0 once a branch held it). Then it detaches the slot, so its branch can be taken in another slot (`test_a_branch_given_back_can_be_taken_again_in_a_slot`), and runs `git clean -fdx`. **A file held open on Windows**, measured in a scratch repository: `git clean -fdx` exited 1 with `warning: failed to remove held.cache: Invalid argument`, removed the other files and left that one; `git status --porcelain --ignored` then printed `!! held.cache`. So `give` reads the status after the clean, refuses `NOT_CLEANED` with each entry left, and keeps the slot held by the same holder; after the process ends the same `give` passes (`test_give_with_a_file_that_cannot_be_removed_says_what_is_left_and_keeps_the_slot_held`; on a POSIX host the test makes a folder it cannot write in, a branch the drafting seat could not run, having only this Windows host; CI runs it on Linux). **A holder that never comes back**: `reclaim --slot` first shows the holder, the commit, the branch, every status line and the count of commits on no branch, and without `--holder` changes nothing; with `--holder` naming the holder it shows it does what `give` does, with the same refusals. So work is never removed by either.
5. **Reporting** (reference section 7): one `SLOT` line per slot, `STRAY` lines with their fix, the last line `SLOTS PASS <N>` (exit 0) or `SLOTS FAIL (<k>)` (exit 1). A stray is a registered worktree outside the slots and the exempt folder; a clone or a folder copy is not in the worktree list and is not found (`test_a_copy_outside_the_worktree_list_is_not_found`), and folders under `.worktrees/` that are not registered worktrees, the seats' output folders among them, are not read.
6. **What ticket 89 needs** (reference section 8): (a) what counts as copying the project, (b) the mark, and (c) the exact fix line a refused seat reads, with the `take` command. The three are pinned byte for byte by `test_the_reference_states_what_the_guard_of_ticket_89_reads`, so a change is found. Ticket 89's revision must pin all three in its own tests, read from this reference after the release: (a) is what its tokenizer must recognise (`git clone` with this project's folder, git folder or a remote's address as source; any `git worktree add`; a recursive copy of the top folder), (b) is read as ticket 89 already reads ticket 88's mark, "in the top of the work tree or in the main worktree of the clone" (`modules/tickets/workflow-governance/89-agent-git-command-guard.md:141`), and (c) follows its refusal form: a `fix:` line after the finding line, before its last line `if the user insists: ...` (its reference section 6). The program's own `git worktree add` is not refused by that guard: a hook before a tool call is given the command of that call, not the commands that a program started by it runs.
7. **Item E: the sentences that change**, each a kept edit under `release-edits/90/`, because every file they change is published (after ticket 86, `AGENTS.md` and every file under `skills/` are in the payload; `.claude-plugin/plugin.json` `payload`): `agents-worktree` adds one bullet after `AGENTS.md:61`, in Chinese, the file's language, so the existing bullet on `.worktrees/<ticket-id>` stays for a project without slots; `authority-lane` changes the allocation sentence of `implementation-authority.md:52-53`; `authority-correction` adds to `:77-78` that a correction keeps the branch and takes a slot at its tip, because the seat's slot is given back when the seat returns; `authority-residue` adds to the residue rule's hand-back sentence (`:97`) that the worktree is a slot and no other copy is made, and adds the control plane's side in one sentence: "The control plane gives each slot of a ticket back with `worktree_slots.py give`: the seat's when the seat returns, the reviewer's when the review returns, and any other the ticket holds when the ticket is integrated." Each old text is whole lines, occurs once in its target at `4cb780e7`, and each new text occurs once after all four are applied (checked by the drafting seat with a script). **The seat instruction does not change**: it tells the seat nothing about making a worktree; its `worktree:` field (`spec-bundle-seat-instruction.md:4`) then names the slot the control plane took, and a seat that makes a copy is refused by `take`'s stray check and, after ticket 89's revision, by the guard. A line added there would reopen ticket 83 (decision 1) for no rule the slots need. No sentence of the dispatch runbook tells an agent to make a worktree: it names "the repository-contained worktree/branch binding" (`doc/runbooks/dispatch-model-profile.md:55-56`), which a slot is, so the runbook does not change; it is not published either (`tests/test_plugin_payload_boundary.py:86`). `commands/johnny-project-takeover.md:25` says "reviewer-created worktree"; with slots the reviewer takes it, which that phrase does not contradict, so it stays. Nothing under a published path changes here, so V1 prints `verified` with the pin of ticket 86.
8. **This repository.** Before the release nothing of this ticket acts here: the program waits outside the payload and the installed plugin is the released one. The control plane already works by this rule by hand: this seat's working copy is `.worktrees/slot-01`, made by the control plane. For this ticket's own seat the control plane takes the seat's working copy as a slot by hand in the same way, on the manifest's branch, so the seat's `check` prints `BRANCH OK`. After the release, at a time when no seat works in a working copy of this checkout, the control plane runs once, in this checkout, `worktree_slots.py make --repo . --count 4` (it keeps each of `slot-01` to `slot-04` that is registered, free and as it stands, and makes the others; `make` records no holder, so a slot in use at that moment would be cleaned by the next `take`), then `report`, which lists every other registered worktree as a stray (before `make` it prints only `NOT_MARKED` and `SLOTS FAIL (1)`, measured by the rule-only review RR90-1), removes the strays it lists as order item 0an (5) already says, and commits `.worktree-slots.json`. **The gate scripts with a slot as the worktree**: a slot is an ordinary linked worktree two folders below the main checkout, as `.worktrees/<ticket-id>` was, so every script that takes `--worktree` or `--repo` reads it the same way (`spec_bundle_runner.py`, `evidence_gate.py`, `ticket_ownership.py`). The drafting seat ran, in this slot, the base runner's `red` on the bundle with `base` and `branch` filled (`RED VALID`, decision 10) and `ticket_ownership.py lookup` (decision 1); the paths the runner's `L1` cell uses, `../../doc/...`, resolve from a slot as from `.worktrees/<ticket-id>`.
9. **Windows and paths.** A slot folder or `.worktrees` reached through a link, a junction or another reparse point is refused (`REPARSE_POINT`), as `AGENTS.md:61` refuses such a path; the test makes a junction on Windows and a symbolic link elsewhere (`test_make_refuses_a_folder_of_the_slots_reached_through_a_link`). **Long paths**: a slot adds `.worktrees/slot-NN/`, 19 characters, to the path of every file, no more than `.worktrees/<ticket-id>/` did; this checkout's top is 37 characters, the longest tracked path 120 characters and the tracked-path cap 120 characters (`tests/test_tracked_path_length.py:27`), so a slot's longest path stays far below 260. **Line ends**: a slot is a worktree of the same clone and reads the clone's `core.autocrlf`: in `slot-01`, `git config --show-origin --get core.autocrlf` printed `file:C:/Users/User/Desktop/Johnny_AI_Skill/.git/config false`. The program sets no git setting.
10. **Which runner, the tests and the mutations.** The runner does not change: the seat runs every step with `skills/johnny-project-takeover/scripts/spec_bundle_runner.py` of its worktree (ticket 85, decision 8). The acceptance tests are three files and a helper, black-box: each makes its own project with `git init` in a temporary folder, runs the real git and the program as a process, and imports nothing of it. Every program they start runs with an empty global git configuration, no system configuration and a home folder in the temporary folder. They pass `mypy --strict --python-version 3.11` with no `Any`, `cast` or `type: ignore`, on Windows and with `--platform linux` (`Success: no issues found in 5 source files`, twice, with the prototype). They collect at the base, and every case fails there because the files of the ticket do not exist: the helper asserts that they do before each run. With the prototype the three files gave `46 passed in 111.00s`. The drafting seat ran the base runner's `red` on the bundle with `base` and `branch` filled, in its working copy: see 完成定義與證據. `pass_at_base` is empty: a new ticket (`spec-bundle.md` 5.4). Thirty-one mutations name their case (M29 to M31 added by the rule-only review RR90-1 for the three cases it added); the drafting seat applied nine of them to the prototype (M02, M03, M05, M10, M12, M13, M17, M22 and M24) and ran the case: each failed, for the reason its sentence gives. The implementing seat writes the patches after its commit.
11. **The plain sentences and `not_built`.** One sentence per case, forty-nine, in `zh-Hant`, each saying what the owner would see when the case passes. `not_built` holds eleven entries, among them the four the brief requires and the three that the rule-only review RR90-1 added: a stray is not removed by the program, no program gives a slot back when a seat returns, and a free slot is cleaned whatever it holds. `owner_words` holds the eight quotations of order item 0an, each found in the row named above.
12. **The full-suite cells, the boundary, the tier, the profile and the difficulty.** F0 (base clone, host lock) and F1 (worktree, host lock), as `spec-bundle.md` 5.5 and 5.7 require; F1's failure set is a subset of F0's. The boundary creates the fourteen paths of the ticket; `modify` names the program because the gate's grammar needs one `modify` entry; `forbid` holds every published tree, the files of tickets 87 to 89, `.gitignore` and the root documents. Tier strict (above). `implementation-standard` with the reviewer `ticket-review` (`doc/runbooks/dispatch-model-profile.md`, selection rule 2); no `HardTicketAssessment`. The manifest's `seat` takes its profile from the registry and its model and effort from `doc/handoffs/2026/workflow-governance/usage-expectation.json`; before the seat starts, the control plane looks up the provider's current model tiers (order item 0x). Difficulty medium: one new standard-library program of five commands over git's worktree list, one table and one lock; no change of an existing script.
13. **What must hold at this ticket's dispatch.** At the dispatch base `doc/handoffs/2026/workflow-governance/release-edits/` holds no folder `90`; `refs/heads/publication-0.6.0` names the commit that `.claude-plugin/marketplace.json` pins and V1 at the base prints `verified` with it; each kept old text occurs once in its target, and, when tickets 88 and 89 are integrated before this one, their kept edits of `AGENTS.md` do not touch the lines of `agents-worktree.old` (ticket 88's `agents-ownership.old` is the first bullet of the same list, lines 51 and 52), which the control plane checks again. The control plane fills `base` and `branch`, runs the lint with the leaf, makes the read-back with `spec_bundle_readback.py show`, writes the record after the owner's answer with `record`, and runs RED0.

## 實作範圍、依賴與 ticket elements

### 角色指派（必填）

- 流程／Grill／ticket owner：control plane.
- implementation owner：`implementation-standard` seat in the slot of the Agent Context binding, started with the model and effort of the manifest's `seat`.
- reviewer：`ticket-review` seat in its own slot.
- **Owner override record**：`N/A`
- `ImplementationHandoff`：this ticket and the bundle `doc/handoffs/2026/workflow-governance/bundle/90-1/` at the digest on the state row, with its confirmation record beside it.
- `ImplementationReturn`：`COMPLETED → ACTION_COMPLETED`／`BLOCKED → HALT`／`CHANGE_DETECTED → REQUIREMENT_CHANGED → Grill`。An acceptance test that cannot pass without contradicting the reference, or the reference contradicting a test, is a `CHANGE_DETECTED` return naming the test and the section; the seat changes neither.

### 前端組合與依賴注入

**N/A reason**：a command-line program; no UI boundary.

- element 路徑：不適用
- 實際原始碼路徑：the paths in the boundary block
- 公開契約／資料模型：the slots, the mark, the table and the lock (reference section 1), the lines and exits (section 2), the five commands (sections 3 to 7), what ticket 89 reads (section 8).

## TDD 設計

The acceptance tests are written; the seat makes them pass and does not change them.

1. 正常行為：`test_make_makes_four_slots_by_default_and_stages_the_mark`, `test_make_run_again_with_the_same_number_keeps_every_slot`, `test_make_with_a_larger_number_adds_slots`, `test_make_with_a_smaller_number_removes_the_free_slots_above_it`, `test_make_in_a_fresh_clone_reads_the_number_from_the_mark`, `test_make_remakes_a_slot_whose_folder_was_removed_by_hand_and_frees_it`, `test_take_hands_the_lowest_free_slot_detached_at_the_commit`, `test_take_with_a_new_branch_leaves_the_slot_on_it_at_the_commit`, `test_take_with_an_existing_branch_at_the_commit_switches_to_it`, `test_take_leaves_no_file_of_anyone_before_it_in_the_slot`, `test_two_takes_at_the_same_moment_get_two_different_slots`, `test_take_passes_over_a_slot_whose_folder_is_missing`, `test_give_cleans_the_slot_and_frees_it`, `test_a_branch_given_back_can_be_taken_again_in_a_slot`, `test_reclaim_with_the_holder_takes_back_a_slot_whose_work_is_safe`, `test_report_lists_each_slot_with_its_holder_and_since_when`.
2. 規則違反／輸入錯誤：`test_make_with_a_smaller_number_refuses_while_a_slot_above_it_is_held`, `test_make_refuses_a_folder_at_a_slot_path_that_is_not_a_slot`, `test_make_refuses_when_the_folder_of_the_slots_is_not_ignored`, `test_make_refuses_a_folder_of_the_slots_reached_through_a_link`, `test_make_refuses_in_a_repository_without_a_commit`, `test_make_refuses_a_mark_it_cannot_read_unless_a_number_is_given`, `test_take_refuses_a_branch_that_points_at_another_commit`, `test_take_refuses_a_branch_checked_out_in_another_worktree`, `test_take_refuses_when_every_slot_is_held_and_names_each_holder`, `test_take_refuses_while_a_stray_copy_exists_and_prints_the_command_that_removes_it`, `test_a_stray_whose_folder_is_gone_is_named_with_prune`, `test_only_the_slots_and_the_first_hosts_own_worktree_folder_are_not_strays`, `test_take_refuses_a_holder_that_already_holds_a_slot`, `test_take_refuses_a_commit_that_this_clone_does_not_have`, `test_take_in_a_project_without_the_mark_refuses_and_names_the_command_that_makes_the_slots`, `test_a_stray_with_work_or_a_lock_is_named_with_what_keeps_it`, `test_make_refuses_to_remake_a_held_slot_with_commits_on_no_branch`, `test_give_refuses_uncommitted_work_and_says_what_is_there`, `test_give_refuses_commits_on_no_branch_until_they_are_kept`, `test_give_refuses_a_holder_that_holds_no_slot`, `test_reclaim_first_shows_what_the_slot_holds_and_changes_nothing`, `test_reclaim_refuses_work_that_would_be_lost`, `test_reclaim_refuses_a_holder_that_is_not_the_slots`, `test_report_finds_a_stray_copy_and_says_so_by_its_exit`, `test_report_in_a_project_without_the_mark_says_so`, and the usage cases of `make` and `take`.
3. 外部失敗／fail-closed：`test_a_folder_outside_git_is_a_fault_and_prints_nothing`, `test_a_take_that_finds_the_lock_held_waits_and_then_stops_as_a_fault`, `test_give_with_a_file_that_cannot_be_removed_says_what_is_left_and_keeps_the_slot_held`, `test_take_that_cannot_clean_the_slot_makes_no_branch_and_leaves_it_free`.
4. 回歸保護：`test_the_reference_states_what_the_guard_of_ticket_89_reads`, `test_a_copy_outside_the_worktree_list_is_not_found`, the files of cell P1 unchanged, and V1.

### 適用的缺陷類別

| # | 類別 | 是否適用 | 本工單的必要案例 |
| --- | --- | --- | --- |
| 1 | 路徑前綴誤匹配 | 是 | the seven boundaries of the template, all in `test_only_the_slots_and_the_first_hosts_own_worktree_folder_are_not_strays` unless said: equal, `.claude/worktrees/first-host-run` exempt and `.worktrees/slot-01` a slot; one character more or less, `.claude/worktrees-old/run`, `.worktrees/slot-01-old` and `.worktrees/slot-1`; trailing separator, not applicable, because every path compared is the one git's worktree list prints, after normalisation; case, ignored when the program runs on Windows and kept elsewhere (reference section 1), pinned by no case; URL encoding, not applicable, because no path comes from a URL; traversal, `../sibling`, a worktree beside the project; empty, not applicable, because git lists no empty path. Also `.claude/run` and a slot number above the count, `.worktrees/slot-03` |
| 2 | null／空字串／陣列 | 是 | no mark against an unreadable mark; an empty `--holder` or `--commit`; a repository without a commit; an empty table (every slot free); a slot whose folder is gone |
| 3 | 權限繞過 | 是 | a stray registered worktree, also one whose folder is gone; a folder at a slot path that is not a slot; `.worktrees` reached through a link or junction; a holder taking a second slot; a holder name that is not the slot's at `reclaim` |
| 4 | Token 格式與比較 | 是 | a holder as a run id (`-A`, `A 1` and an empty one refused); `slot-NN` with two digits; a count from 1 to 99 (`0`, `100`, `four` refused); the mark's exact bytes; a commit the clone does not have |
| 5 | 錯誤碼是否一致 | 是 | every refusal as `<CODE> <subject>: <detail>`, its detail lines and one `fix:` line, the last line `<COMMAND> REFUSED (<k>)`, exit 1; `SLOTS PASS <N>` against `SLOTS FAIL (<k>)`; usage exit 3 with nothing on standard output |
| 6 | 例外是否會拋出 | 是 | a folder outside git, a lock held past the wait: exit 2 with nothing on standard output, never a pass; a file that cannot be removed: `NOT_CLEANED`, the slot stays held |

## 完成定義與證據

Before the dispatch, the control plane fills the manifest's two `<AT_DISPATCH>` values (decision 13), makes the read-back with `spec_bundle_readback.py show`, writes the confirmation record after the owner's answer with `record`, and runs **RED0**: the base runner's `red` on the frozen bundle, `RED VALID`.

- **Order**: the dispatch file gives the steps of the seat instruction, with the runner of the worktree, in this order: `check`, `install` and `red` before the first edit, returning `BLOCKED` at the first exit that is not 0; the code until every cell of the group `tests` exits as expected; the commit; `run` for `base`, `checks` and `final` in manifest order; `verify --candidate` with the last commit; the patches and `mutate`; C1 after the push; `receipt` with the extra cell C1; P9 and E1.
- **CHECK**: five lines, each `OK` or `CLEAN`, the last `EFFORT OK high`. **INSTALL**: the five lines, then `TEST` for the four `tests` entries and `DATA` for the nine data files. **RED**: `RED VALID`, 49 cases, every one failed. RED0 at the dispatch base is the evidence. Before it, the drafting seat ran the base runner's `red` in its working copy with `base` and `branch` filled in a copy of the manifest: 46 cases collected, `46 failed`, `RED VALID`, each with `AssertionError: the file does not exist`; that is a statement. With the fixes of revision02 applied, the rule-only review RR90-1 ran the same in its working copy at `87101ca69a66ce620bc1cb040eab8374fc56c0fc`: 49 cases, `49 failed`, `RED VALID`. The draft with `<AT_DISPATCH>` prints `BAD_VALUE base` and `BAD_VALUE branch` at the lint, as every draft does until the control plane fills them; the filled copy printed `LINT PASS`.
- **LOOKUP**: at the dispatch base the control plane runs `ticket_ownership.py lookup` for this leaf, which must print `CANDIDATE` for exactly tickets 18, 65 and 66 and `LOOKUP PASS 3`, and `map --check`, which must pass.
- **P1**, **T1**, **T2**, **V1** (`verified` with the pin of ticket 86), **L1** (`LINT PASS`): the manifest's cells, exit 0. **F0**, **F1**: F1's failure set is a subset of F0's.
- **D1**: the manifest's cell D1 prints exactly these lines:

```text
A	doc/handoffs/2026/workflow-governance/release-edits/90/agents-worktree.new
A	doc/handoffs/2026/workflow-governance/release-edits/90/agents-worktree.old
A	doc/handoffs/2026/workflow-governance/release-edits/90/authority-correction.new
A	doc/handoffs/2026/workflow-governance/release-edits/90/authority-correction.old
A	doc/handoffs/2026/workflow-governance/release-edits/90/authority-lane.new
A	doc/handoffs/2026/workflow-governance/release-edits/90/authority-lane.old
A	doc/handoffs/2026/workflow-governance/release-edits/90/authority-residue.new
A	doc/handoffs/2026/workflow-governance/release-edits/90/authority-residue.old
A	doc/handoffs/2026/workflow-governance/release-edits/90/worktree-slots.md
A	doc/handoffs/2026/workflow-governance/release-edits/90/worktree_slots.py
A	tests/test_worktree_slots_give.py
A	tests/test_worktree_slots_make.py
A	tests/test_worktree_slots_take.py
A	tests/worktree_slots_support.py
```

- **VERIFY**: `verify --candidate <candidate>`: exit 0.
- **反向突變證據**: the manifest's `mutations` M01 to M31, each patch written by the seat against its last commit, run by `mutate`: each `MUTATION RED`. The STATEMENT lists each with its sentence. **MH** (by hand, the reviewer, in its review record): at least two patches applied with `git apply` in the reviewer's own working copy, detached at the candidate, and the named test file run whole, the named case failing, each patch then reverted with `git apply -R`, so that no copy of the project is made beside the working copies; and, in a scratch project made with an empty global git configuration and `GIT_CONFIG_NOSYSTEM=1`, the candidate's `make`, `take`, `give` and `report` run once by hand, with the wall time of the `take` and of the `give` written down.
- **CI evidence** (C1): one run on a commit of this branch with both jobs `success`, the ownership gate step printing `OWNERSHIP PASS`, and `ci/check_registered_failures.py` printing no mismatch line on either job; the acceptance tests run there on Linux and on Windows.
- **Receipt**: built by `receipt` from the captures in the out directory (CHECK, INSTALL, RED, the manifest's cells, the mutations, VERIFY), with `--extra-cell` for C1, `--tool` for the three scripts of the ticket 48 checker (`doc/reviews/workflow-governance/evidence/48/receipt_check.py:17-19`), and a `--statement` whose first line is `return:` and which lists each mutation with its sentence, the F0 and F1 failure sets side by side, and the residue removed. It passes P9 (`python -I -X utf8 doc/reviews/workflow-governance/evidence/48/receipt_check.py <receipt> <worktree>`) and then E1 (`evidence_gate.py <receipt> --repo <worktree> --candidate <candidate> --tool skills/johnny-project-takeover/scripts/index_pins.py --tool skills/johnny-project-takeover/scripts/receipt_fence_check.py --evidence-root <out> --require-cell P1 --require-cell T1 --require-cell RED --require-cell M01 --require-cell V1 --require-cell F1`), E1 last.

## 正式環境移植 SOP

- None. Nothing is published; the publication commit and the marketplace pin do not change (V1). After the integration the control plane adds to the carried rows of `REQ-20261120-044` what the release of the next version does with the folder `release-edits/90/`: it moves `worktree_slots.py` to `skills/johnny-project-takeover/scripts/` and `worktree-slots.md` to `skills/johnny-project-takeover/references/`, changes `RELEASE` of `tests/worktree_slots_support.py`, applies the four kept edits, adds a section for the program to the scripts README with its name and the count in the introduction, and adds a row for the reference to the 流程索引 of `AGENTS.md`. Then it runs the steps of decision 8 in this checkout, and drafts the revision of ticket 89 that refuses a seat's copy command (decision 6).

## 完成回寫

- 實際檔案：
- commit：
- WorkProgress：不適用
