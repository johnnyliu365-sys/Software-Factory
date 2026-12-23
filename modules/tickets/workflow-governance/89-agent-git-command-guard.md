# 89｜An agent's shell command is refused before it runs when it would make git skip its hooks, or when it commits or pushes from a clone whose hooks are off: one hook before a shell command in the plugin's hook file

| 欄位 | 內容 |
| --- | --- |
| 對應規格 ID | `SPEC-AI-WORKFLOW-WORKFLOW-GOVERNANCE-20260805-01KZ6T8V2R4Y6B8D0F2H4J6M8P`（`REQ-20261120-044` themes T12 and T22 (5); order items 0n (1), 0ak items 1 to 3, 0al answer 3 and its item (4), and 0am (3)） |
| 規格撰寫 AI | the ticket-drafting seat D89-1, from the control plane's brief; the acceptance tests and the data files of bundle `89-1` by the same seat |
| 第一步排查起點 | `doc/context/workflow-governance/main.md` |
| PRD 索引 | `PRD-20261120-044` |
| 需求變更 | `CHG-20261120-044` |
| Sealed Context binding | 不適用 |
| Agent Context binding | ticket revision02 / receipt under the `out_dir` that the dispatch names / owner implementation seat, a new agent / worktree: a new worktree under `.worktrees/` that the dispatch names / branch: the manifest's `branch` / baseline: the manifest's `base` |
| 實作語言 | Python 3.11 with the standard library only; the hook's command is one POSIX shell line, fixed by the bundle（CONTEXT.md Implementation language; the hook form of `.githooks/pre-push`） |
| Closure revision | revision02, which is revision01 with the exact fixes of the rule-only review RR89-1 (S89R1-01 to S89R1-09); revision01 was never dispatched. It is the closure revision of a new ticket; its first code review is its initial review (`CodeReview.md` §5, rule-review-label) |
| Strict checker | `mypy --strict --python-version 3.11` (mypy 2.3.0): cell T1 of the manifest |
| Profile / resource | the manifest's `seat` (`doc/runbooks/dispatch-model-profile.md`) |
| XSS classification | 不適用：no browser, WebView or DOM input; the program reads one JSON document and git's answers and writes lines |
| 狀態 | `PLANNED` |
| 共同基準 | the manifest's `base` |
| 實作者 | `implementation-standard` seat, a new agent, in the worktree of the Agent Context binding |
| 審閱者 | `ticket-review` seat |
| 責任邊界 | the check program, the reference, the kept edit of the hook file and the README lines, all in the folder `doc/handoffs/2026/workflow-governance/release-edits/89/`; a test helper and three acceptance test files |
| 禁止修改 | every published path, `hooks/`, `unreleased/`, the files of tickets 83 to 88, `library/`, `modules/`, `ci/`, `.github/`, `.githooks/`, the root documents |
| 環境 | `LOCAL` and GitHub Actions on the development repository; nothing is published |

## 邊界宣告（機器可讀，整合前由閘門讀取）

```johnny-boundary
modify = doc/handoffs/2026/workflow-governance/release-edits/89/git_command_guard.py
create = doc/handoffs/2026/workflow-governance/release-edits/89/git_command_guard.py
create = doc/handoffs/2026/workflow-governance/release-edits/89/git-command-guard.md
create = doc/handoffs/2026/workflow-governance/release-edits/89/hooks-json.old
create = doc/handoffs/2026/workflow-governance/release-edits/89/hooks-json.new
create = doc/handoffs/2026/workflow-governance/release-edits/89/readme-agent-hook.md
create = tests/git_command_guard_support.py
create = tests/test_git_command_guard_judging.py
create = tests/test_git_command_guard_clone.py
create = tests/test_git_command_guard_hook_entry.py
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
forbid = tests/spec_bundle_support.py
forbid = tests/spec_bundle_readback_support.py
forbid = tests/ticket_ownership_support.py
forbid = tests/defect_record_support.py
forbid = tests/project_hooks_support.py
forbid = tests/test_defect_record_*
forbid = tests/test_gate_index_pins.py
forbid = tests/test_index_pins_content_kind.py
forbid = tests/test_project_hooks_*
forbid = tests/test_spec_bundle_*
forbid = tests/test_ticket_ownership_*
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
feature = git command guard of an agent
feature = plugin hook before a shell command
```

```johnny-ownership-lookup
candidate = modules/tickets/workflow-governance/18-scrub-before-publication.md | a publication scrub whose boundary covers the whole of doc/ and tests/; it owns no hook of an agent host and no check of a git command
candidate = modules/tickets/workflow-governance/65-retire-engine-and-private-router.md | it retired the router library and may modify any file under tests/ for those deletions; it owns no hook of an agent host and no check of a git command
candidate = modules/tickets/workflow-governance/66-retire-bridge.md | it retired the cross-lifetime bridge and may modify any file under tests/ for those deletions; it owns no hook of an agent host and no check of a git command
```

The lookup block holds what `ticket_ownership.py lookup` printed for this leaf (decision 1).

## 使用者拍板與可觀察結果

Process tier: strict.

The tier is strict because the ticket adds a hook that refuses an agent's commands, which is a confinement boundary, and its refusal lines and exits, and because it holds a kept edit of the plugin's hook file, which the release applies to a published rule-bearing file (`skills/johnny-project-takeover/references/specification-ticketing.md`, section rule-process-tier).

**The owner's words**, each verbatim from `doc/requirements/active/2026/workflow-governance/REQ-20261120-044.md`; the bundle's manifest carries the same quotations in `owner_words`:

- row "Owner instruction 2026-12-22 (hooks join the plugin; five gaps found by comparing with another project, "把掛勾補進工廠", "12345都做")": "把掛勾補進工廠", "不然任何代理都不會遵守規則" and "12345都做" (order item 0ak). Gap 3 of that table, "擋繞道與擋誤推", is the bypass that item B refuses.
- row "Owner answer 2026-12-23 (the four questions of the hook package, "4項都A")": "4項都A" (order item 0al). Answer 3 is option A, in the control plane's words that the owner chose: "主機掛勾拒絕代理的提交和推送，並印出負責人要執行的那一條" (item C). Answer 4 allowed the measurement this ticket rests on.
- row "Owner answer 2026-12-23 (where the commit check binds, "A，已登入"; the host hook measurement)": "A，已登入" (order item 0am). "A" answers where ticket 88's commit check binds; "已登入" let the measurement of order item 0al (4) run, and the row records what it saw (its item (3)).

**The problem.** git's own hooks hold a project's checks, and an agent can go round them: `-c core.hooksPath=` skips every hook and `git push --no-verify` skips the push hook, so both were left to CI (order item 0am); a clone where the project's owner never ran ticket 88's command has no hook, and git says nothing. A text rule does not stop this ("不然任何代理都不會遵守規則"; T22 (5): a reminder is no guard). The host's hook before a tool call is the one place that sees an agent's command before it runs.

**What the owner will see after this ticket** (once the next release carries it):

- An agent's command that would make git skip its hooks (`--no-verify` and its short forms, a hooks path on the command line, through the environment or written by `git config`) does not run. The agent reads what was refused, why, what to do instead, and that the user can run it in their own terminal.
- In a project that turned the hooks on, an agent's commit or push in a clone whose hooks are off does not run, and the agent reads the one command that the project's owner runs once in that clone. After the owner runs it, the same commit runs.
- In a project that never turned the hooks on, an agent's commit and push run, and nothing is said.
- Any other command runs at once; a command without the letters of git, in a folder whose path does not hold them either, does not even start Python. Where the check cannot run (no Python 3.11, the program missing, or a host that does not give the plugin's folder), every git command of an agent is refused, and in a folder whose path holds those letters, such as one named GitHub, every shell command of an agent; the user then installs Python, or updates or removes the plugin (reference section 7, items 1 and 6).
- The published 0.6.0 commit does not change: `--verify-only` still prints `verified` with the pin of ticket 86.

The bundle is `doc/handoffs/2026/workflow-governance/bundle/89-1/`. Its files are the contract; this leaf does not restate them. The input, the reading of a command, the rules, the clone check, the lines and exits, the hook entry and its command are in the reference `data/git-command-guard.md` of the bundle, installed whole to `doc/handoffs/2026/workflow-governance/release-edits/89/git-command-guard.md`.

### Items

- **A. One hook before a shell command** in the plugin's hook file, for both hosts, on the shell tools `Bash` and `PowerShell`, running the check program the plugin ships: reference sections 1, 3 and 7; the kept edit `hooks-json.old` to `hooks-json.new`.
- **B. No bypass of git's hooks by an agent**: reference section 4; codes `NO_VERIFY`, `HOOKS_PATH_OPTION`, `HOOKS_PATH_ENV`, `HOOKS_PATH_CONFIG`.
- **C. No commit or push from a clone whose hooks are off** (answer 3A): reference section 5; code `HOOKS_OFF`, with ticket 88's `status` and its `fix:` line.
- **D. Failing closed where the host allows**: reference sections 6 and 7; `onFailure` `block` beside the wrapper of the command, a time limit of 10 seconds, faults that refuse.
- **E. What ticket 88 hands over**: an agent's push to a protected branch is left, with its reason and its ticket (decision 11).

### Not in this ticket

- Any git hook, and any change of ticket 88's files (its draft's reference, scripts and tests are read, never written).
- A hook after an edit (T3's post-edit hook) and the health check of T4; the refusal lines follow T4 (a)'s four parts and nothing more.
- Items 4 and 5 of the table of order item 0ak and its items 6 to 11.
- An agent's push to a protected branch (decision 11).
- A release: the files wait outside the payload (decision 6).
- A session of an agent host in a test: every test runs the program, or the hook's command through bash, as a process with a standard input of the measured shape.

### Decisions, with their evidence

The drafting seat D89-1 ran each probe below in a disposable clone of `cp/wave3` at `2c16a5a408db5d48a15740668eca256558ebc06b` and in scratch repositories of its own, every git command with an empty global configuration and `GIT_CONFIG_NOSYSTEM=1`. Python 3.11.9, pytest 9.1.1, mypy 2.3.0, git 2.54.0.windows.1, Git Bash. Where it says "the prototype", it means a throwaway implementation of the check program and a stand-in for ticket 88's `project_hooks.py` (`install` and `status` only, as its reference sections 4 and 5 read), written to see that the acceptance tests can pass, and not kept; a prototype result is the seat's statement, not evidence. The evidence is what the cells give at the dispatch base. Where a decision rests on the draft of ticket 88, it names the sentence: that draft (revision01, before its rule-only review) is read from the copy the control plane gave this seat.

1. **A new ticket.** `hooks/hooks.json` is a path of ticket 82 (`create = hooks/hooks.json`), and ticket 82 has no `johnny-ownership` block, so by `ticket-ownership.md` section 4 ("its features are empty until a revision of the leaf adds a `johnny-ownership` block") it owns no feature. The features of items A to D, a guard of an agent's git command and a plugin hook before a shell command, are declared by no leaf, and "a new ticket number is for a feature no ticket owns" (`ticket-ownership.md`, line 3). This ticket changes no path of ticket 82: the changed hook file is a kept edit under `release-edits/89/` (decision 6), and the release that applies it judges that change. Ticket 82's feature, the session hook that points at the index, does not change: the kept edit keeps its entry byte for byte (`test_the_new_hook_file_keeps_the_session_hook_and_adds_one_hook_before_a_shell_command`). Ticket 88's features (its `johnny-ownership` block: "content pin of an index row", "commit check of a target project", "project hooks command") are not changed: this ticket runs its `status` and reads its mark, and writes none of its files (`forbid = doc/handoffs/2026/workflow-governance/release-edits/88/`). So the id is 89, the next after ticket 88. The lookup, run in the scratch clone with the leaf added to the index, printed three candidates, tickets 18, 65 and 66, each through its `modify = tests/` entry (ticket 18 through `modify = doc/` too); with the draft of ticket 88 added to the index as well it printed the same three, because their paths do not overlap; with the block filled it printed `LOOKUP PASS 3`. **How many tickets** (`ticket-decomposition.md`, Decomposition method): items B and C are two refusals of one program that reads the command once; C needs the folder that the reading of B gives (reference section 3.4), and both need the hook entry of A and the failure rules of D. Split, they would be two tickets writing one program and one hook file, which the method keeps with one owner ("If two slices must write the same contract ... keep one owner"). So one closure: `READY_LOW_MODEL`, with the reference fixing every design choice.
2. **How a command is judged** (reference section 3). A tokenizer, one for the POSIX shell tool and one for the Windows shell tool, gives simple commands of words and marks each word literal or not; only a literal word is a program name, a subcommand, a judged option or a folder. It recognises git called directly, by a path, in upper case or with `.exe`; with `-C` and `-c` and every other option of git itself; after `cd ... &&`, in a chain, a pipe, a subshell, an `if`; after `env`, an assignment, `xargs` or `sudo` (any later word named git starts git's words); inside `$(...)` and backticks; inside the string of `sh -c`, `bash -lc`, `cmd /c`, `eval`, `powershell -Command` and `-EncodedCommand`; in the Windows shell tool's syntax with its call operator, backtick escapes, groups and `--%`. It does not see a script or a program that runs git, an alias of git (its `-n`, or a definition that holds the flag), a command, subcommand or folder built at run time, or the name git written with quotes or escapes inside it; each runs, and git's own hook and CI hold them (reference section 9; `test_what_the_program_does_not_see_runs`). Quoted text, here-documents, a commit message built with `$(cat <<'EOF' ...)` and comments are not commands (`test_quoted_text_heredocs_and_comments_are_not_commands`), because an agent writes the flag's name in messages and notes, and a refusal of a message would stop work for nothing. **Doubtful shapes**: the word git as an argument (`echo git commit --no-verify` unquoted), a word after a long option that takes a value, `git config core.hooksPath` without a value and `--no-verify` before `--verify` are refused: a false refusal costs the agent one rewritten command, a miss is a skipped hook that CI finds only after the push. An unknown folder, a clone named by `--git-dir`, and an unlisted commit-making command are not judged by item C: a refusal there would fall on projects that never turned the hooks on. **git itself** (scratch repository, git 2.54.0, every hook writing its name to a log and exiting 1): `commit --no-verify`, `-n`, `-nm x`, `-an -m x`, `--no-verif` and `--no-veri` made the commit with no `pre-commit`; `--no-ver` and `--no-v` exited 129 (ambiguous with `--verbose`); `-mn` ran `pre-commit` (the message `n`); `--no-verify --verify` ran it and `--verify --no-verify` did not; `-c core.hooksPath=/dev/null`, `-c core.hooksPath=` and `-c CORE.HOOKSPATH=/dev/null`, `--config-env=core.hooksPath=HP` and `--config-env core.hooksPath=HP`, `GIT_CONFIG_PARAMETERS="'core.hooksPath'='/dev/null'"`, `GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.hooksPath GIT_CONFIG_VALUE_0=/dev/null`, `-c include.path=<file>` and `GIT_CONFIG_PARAMETERS` with `include.path` each ran no hook; `-c include.path=<file>` ran no hook also with the clone's own `core.hooksPath .githooks`, while `GIT_CONFIG_GLOBAL=<file>` ran none only when the clone set no path of its own; `-c core.hookspath` with no value exited 128 and `-ccore.hooksPath=…` 129. The `-h` of every builtin (`git --list-cmds=builtins`) names `--no-verify` for `am`, `commit`, `merge`, `push` and `rebase`, and `git pull -h` names `--[no-]verify`; measured: `push --no-verify` and `push --no-verif` ran no `pre-push`, `merge --no-verify` and `pull --no-verify` no `pre-merge-commit`, `rebase --no-verify` no `pre-rebase`, `am --no-verify` and `am -n` no `applypatch-msg`; `push -n`, `merge -n` and `rebase -n` are a dry run or no diffstat and ran their hooks. Measured further by the rule-only review RR89-1: `git commit -m --no-verify` takes the message `--no-verify` and runs the hooks, so the value of a short option is judged by neither item; an alias named after `log`, `grep`, `show`, `shortlog`, `rev-list` or `whatchanged` is ignored by git, so the long flag's rule leaves out the arguments of those six commands, which are often a search pattern (`git grep -e --no-verify`, `git log --grep --no-verify`). Reference section 4 is these results.
3. **Item C exactly** (reference section 5). From the folder of the simple command (the input's `cwd`, then each `cd`, `pushd`, `Set-Location` and git's `-C`, a subshell giving its folder back; section 3.4), the program runs one `git -C <folder> rev-parse --show-toplevel --git-common-dir`, which starts no program of the project. No repository, or an exit other than 0: nothing is judged, because git refuses the command itself (`test_a_folder_that_is_not_a_git_repository_is_not_judged`). The mark that a project turned the hooks on is ticket 88's `.githooks/hooks-manifest.json` (its reference section 4: "the mark `hooks-manifest.json`, which lists each file"; section 4's table: "`.githooks/hooks-manifest.json` | the mark of what the command wrote"), read as a file in the top of the work tree or in the main worktree of the clone. The main worktree counts because a linked worktree whose branch predates the hooks holds no mark and runs no hook (ticket 88 reference section 3: "A worktree whose branch does not hold the hook files runs no hook"; `test_a_linked_worktree_whose_branch_lacks_the_hook_files_is_refused`). With the mark, whether the clone has the hooks on is ticket 88's `status` (its reference section 5: the last line `HOOKS ON`, exit 0, or `HOOKS OFF (<n>)`, exit 1, with one `fix:` line; its decision 7: "an agent's commit and push in a clone where `status` does not print `HOOKS ON`, with the `fix:` line of `status`"), run as the plugin's own `project_hooks.py` beside the program, so whether the hooks are on has one home. Its `fix:` line is the one command the owner runs: `git config core.hooksPath .githooks` in a fresh clone, `run project_hooks.py install --repo <top>` where files are missing, and the program then names the absolute path of `project_hooks.py`. The program reads the mark, never the project's copy of index_pins.py or its hooks (`test_the_program_runs_nothing_of_the_project`); ticket 88's status compares the project's copies with its own and reads the clone's setting, which is what its reference says it runs. The commands judged are those that make or send a commit: `commit`, `merge`, `cherry-pick`, `revert`, `am`, `rebase`, `pull` and `push`. The option the owner chose says "提交和推送"; a merge, a pull and the others make commits too, and in a clone without the hook none of them is checked, so the rule takes them; the cost is that the owner runs the one command once per clone, which answer 3A accepts. Each refusal text is in reference section 6.
4. **Item D exactly** (reference section 7). The entry: `matcher` `Bash|PowerShell`, one hook with `type` `command`, the command, `timeout` 10 and `onFailure` `block`, after the unchanged `SessionStart` entry. The two means of order item 0am work together: `onFailure` makes the first host refuse when the command cannot start or runs past its limit (measured on version 2.1.332, order item 0am (3) (e); the message `timed out; blocking because onFailure is "block"` is the control plane's record of those sessions, not the row's), and the command itself turns every failure after its shell starts into exit 2 with its own line: a missing program, no Python 3.11, an exit of the program other than 0 and 2. The placement of `onFailure` beside `type`, `command` and `timeout` follows the brief's table ("the hook entry with `"onFailure": "block"`"); the control plane confirms that this is where it measured it. **Finding Python and the program**: as `.githooks/pre-push`, a POSIX shell tries names in turn, here `py -3`, `python3`, `python`, `py -3` first as ticket 88's hook does (its decision 2: "finding Python costs 97 to 105 ms with `py -3` and 123 to 214 ms for each failing `python3` or `python` on this host"; measured here: `py -3` version probe 96 to 100 ms, the failing `python3` stub 128 to 136 ms, exit 49); the program is `${CLAUDE_PLUGIN_ROOT}/skills/johnny-project-takeover/scripts/git_command_guard.py`, the folder that the first host gives in `CLAUDE_PLUGIN_ROOT` (the control plane's record of the sessions of order item 0am, not that row's) and that the second host wrote into the command of its SessionStart hook (decision 5). **The first step** lets an input without the letters g, i, t (any case) run at once without Python: an agent's shell command that names no git cannot run git or set git's variables, so Python's start is spent only on commands that can matter, and a machine without Python loses its agents' git commands but not every shell command, as long as the folder and the transcript path do not hold those letters either: in a folder whose path holds them, such as one named GitHub, every shell command of an agent is then refused, as it is when the program is missing or the host gives the plugin's folder neither in the command nor in `CLAUDE_PLUGIN_ROOT` (measured by the rule-only review RR89-1; `test_an_ordinary_command_runs_without_starting_python` uses a folder without those letters). Under a shell that is not POSIX the command fails for every tool call, which `onFailure` turns into a refusal of every shell command (reference section 7 item 6). **Time on this host**, the hook's command run through Git Bash with the prototype, five runs each: a command without git 137 to 646 ms (one cold first run 2001 ms); `git status` 775 to 860 ms; `git commit` in a repository without the mark 347 to 1272 ms; a commit refused in a fresh clone of a marked project, with the stand-in status, 1338 to 1517 ms; the same after the owner's command, 869 to 1377 ms. Ticket 88's real `status` runs a few more git commands than the stand-in. So the limit of 10 seconds is reached by no normal judging and stops a hung check within the time an agent waits for a slow command. **The leaf's limit**: in a fresh clone of a project turned on with ticket 88's command, a commit judged through the hook's command takes at most 3000 ms on this host, the median of five (cell MH, by the reviewer). **A host or version without a means**: without `onFailure` (an older first host, which the documentation dates before the field, or the second host if it ignores it) a time-out or a shell that cannot start lets the call run and the agent is told nothing; the wrapper still refuses every other failure; `not_built` says so. If a host rejected the unknown field instead of ignoring it, the plugin's hooks would not load there; that is not measured, and the 正式環境移植 SOP has the owner look.
5. **The second host.** Everything of it here rests on a summary of its documentation that the control plane relayed and that is not checked word for word (the brief; order item 0ak (6)): that it reads `hooks/hooks.json`, has an event before a tool call that refuses by exit 2, gives `cwd`, `tool_name` and `tool_input`, and runs a plugin's hook only after trust, again after each change (README section 4 already sends the user to the terminal for that). Not known: whether the event is named `PreToolUse`, the name of its shell tool and whether the matcher matches it, which shell starts the command, whether it honours `timeout` and `onFailure`. One fact is the owner's own: its SessionStart hook wrote the plugin's folder in place of `${CLAUDE_PLUGIN_ROOT}` (`REQ-20261103-043`, line 54, the owner's finding of 2026-11-26 on trusting the plugin hook). What holds without the host: every case of `test_git_command_guard_judging.py` and `test_git_command_guard_clone.py` gives the program an input with the three documented members, the measured first-host keys beside them, so the judging is proved for an input of that shape. What the owner does after the release: a step of the 正式環境移植 SOP below, one command and its expected refusal.
6. **Where the files stand until the release**, as ticket 87 decided (its decision 2: "So the files wait in a folder outside the payload that no test reads") and as ticket 88's draft does (its decision 10). After ticket 86 every file under `skills/` and `hooks/hooks.json` is published, and `tests/test_plugin_session_hook.py` of ticket 82 holds `hooks/hooks.json` equal to its item 1 byte for byte (`test_the_hook_file_parses_and_equals_item_1`, `check_hook_file`), so a changed hook file now would turn ticket 82's tests red and the publication pin stale. So the program, the reference, the README lines and the hook file wait in `doc/handoffs/2026/workflow-governance/release-edits/89/`: the hook file as an exact edit whose old text is the whole published file (`hooks-json.old`, held equal to `hooks/hooks.json` by `test_the_kept_old_text_is_the_published_hook_file`) and whose new text adds the entry (`hooks-json.new`). The tests reach them through one constant, `RELEASE` of `tests/git_command_guard_support.py`, and reach ticket 88's files through `RELEASE_88`; each test lays out a plugin folder of its own as the release will (the program beside `project_hooks.py`, `index_pins.py` and `reference-transaction`, the new hook file at `hooks/hooks.json`). The release ticket then: moves git_command_guard.py to `skills/johnny-project-takeover/scripts/`, in the same release as ticket 88's `project_hooks.py`, which it needs beside it; moves git-command-guard.md to `skills/johnny-project-takeover/references/`; applies `hooks-json.old` to `hooks-json.new` to `hooks/hooks.json` and, in the same commit, changes `EXPECTED_HOOKS` of `tests/test_plugin_session_hook.py` to the new file, and the sentence of its docstring that says the hook's command only prints text, because either change alone turns three of its cases red (`test_the_hook_file_parses_and_equals_item_1`, `test_the_committed_hook_has_no_defect` and `InjectionTests::test_the_unmodified_copy_is_green`; measured by the rule-only review RR89-1); changes `RELEASE` and `RELEASE_88` to the scripts folder; adds a section for the program to the scripts README with its name and the count (`ReadmeNamesEveryScript` of `tests/test_gate_contract.py`); adds the paragraphs of `readme-agent-hook.md` to the README section of the new version; adds a row for the reference to the 流程索引 of `AGENTS.md`; deletes the folder. Nothing under a published path changes here, so V1 prints `verified` with the pin of ticket 86 (`refs/heads/publication-0.6.0`).
7. **This repository.** Before the release nothing of this ticket acts here: the sessions here run the installed plugin, which is the released 0.6.0 with only the SessionStart hook, and the files of this ticket are outside the payload. After the release, when the owner installs it: item B refuses an agent's skipping flag and hooks path here as anywhere, so a control-plane measurement like that of order item 0am (`-c core.hooksPath=` in a scratch repository) needs the owner's terminal or a script; this repository's procedures use neither in an agent's command line (a search of `doc/runbooks` and the references found the flag only in the text of `ticket-ownership.md` section 7). Item C refuses nothing here: this clone's `core.hooksPath` names `.githooks` for ticket 84's pre-push hook, but this repository holds no mark (ticket 88's decision 9: "This repository does not get the commit hook in this ticket"), so no status is asked and the seats' linked worktrees are not judged.
8. **Which runner, the tests and the mutations.** The runner does not change: the seat runs every step with `skills/johnny-project-takeover/scripts/spec_bundle_runner.py` of its worktree, which is the base's (ticket 85, decision 8). The acceptance tests are three files and a helper, black-box: each runs the program as a process with a standard input of the measured shape, or the hook's command through bash, in scratch repositories the test makes, with an empty global git configuration, no system configuration, a home folder and `GIT_CEILING_DIRECTORIES` in the test's temporary folder; ticket 88's real `install` turns a test project's hooks on; no session of a host is started. They pass `mypy --strict --python-version 3.11` with no `Any`, `cast` or `type: ignore` (`Success: no issues found in 4 source files`). They collect at the base, and every case fails there because the files of the ticket do not exist: `Sandbox` asserts that they do before each run. The base runner's `red`, run in the scratch clone on a copy of the bundle with `base` and `branch` filled: 37 cases collected, `37 failed`, `RED VALID`, each with `AssertionError: the file does not exist`. With the prototype the three files gave `37 passed`. `pass_at_base` is empty: a new ticket (`spec-bundle.md` 5.4). Thirty-five mutations name their case; the seat applied twelve of them to the prototype (M01, M02, M12, M15, M17, M19, M21, M26, M27, M29, M32 and M34) and ran the case: each failed. Mutations M31 to M35 change the kept hook file, a data file, not a test. The implementing seat writes the patches after its commit. The hook entry is pinned by `test_the_new_hook_file_keeps_the_session_hook_and_adds_one_hook_before_a_shell_command` (its fields, its bytes as `json.dumps(indent=2)` plus a line break, the `SessionStart` entry unchanged).
9. **The plain sentences and `not_built`.** One sentence per case, thirty-seven, in `zh-Hant`, each saying what the owner would see when the case passes. `not_built` holds eleven entries, among them the four the brief requires: a person's own terminal; a command the program does not recognise; a time-out on a host or version without the blocking option; the second host, not verified here and run only after trust. `owner_words` holds five quotations, each found in its row by the seat's generator before writing.
10. **The full-suite cells, the boundary, the tier, the profile and the difficulty.** F0 (base clone, host lock) and F1 (worktree, host lock), as `spec-bundle.md` 5.5 and 5.7 require; F1's failure set is a subset of F0's. The boundary creates the ten paths of the ticket; `modify` names the program because the gate's grammar needs one `modify` entry; `forbid` holds every published tree, `hooks/` among them, the files of tickets 83 to 88 and ticket 82's tests (`tests/test_plugin_*`), which must stay unchanged. Tier strict (above). `implementation-standard` with the reviewer `ticket-review` (`doc/runbooks/dispatch-model-profile.md`, selection rule 2); no `HardTicketAssessment`, since decision 1 finds no further split and the reference leaves no design choice open. The manifest's `seat` takes its profile from the registry and its model and effort from `doc/handoffs/2026/workflow-governance/usage-expectation.json`; before the seat starts, the control plane looks up the provider's current model tiers (order item 0x). Difficulty medium: one new standard-library program, two readers whose every rule the reference states, one subprocess call each to git and to ticket 88's status, and fixed data files.
11. **Item E: an agent's push to a protected branch is left.** Ticket 88's draft hands it over (its decision 7: "The host hook of the next ticket takes over ... an agent's `git push` to a protected branch, from the command it sees before it runs"), but the list it names, `.githooks/protected-branches`, is written by the reopening of ticket 88 for items F and G, not by its revision01 (its decision 5: "The list of protected branches and the pre-push hook are not written in this revision (items F and G)"). Drafted here, the check would read a file whose form no ticket has fixed, and it would also need the branch a push goes to, which a command without a refspec leaves to `push.default`, the branch's upstream and `remote.pushDefault`, a reading that is not small. So it is left to a reopening of this ticket after the reopening of ticket 88 is integrated: the program reads that list and refuses an agent's push whose destination it lists.
12. **What must hold at this ticket's dispatch.** Ticket 88 is `INTEGRATED` on `cp/wave3`, so `doc/handoffs/2026/workflow-governance/release-edits/88/` holds `project_hooks.py`, `index_pins.py` and `reference-transaction`, whose `install` and `status` the tests run; ticket 86 is `INTEGRATED`, `refs/heads/publication-0.6.0` names the commit that `.claude-plugin/marketplace.json` pins and V1 at the base prints `verified` with it; `release-edits/` holds no folder `89`; `hooks/hooks.json` at the base is the bytes of `hooks-json.old`. If ticket 88's integrated reference differs from its draft in the mark's path, the status's last lines, its `fix:` lines or the folder of its files, the control plane revises this bundle before the read-back. The control plane fills `base` and `branch`, runs the lint with the leaf, makes the read-back with `spec_bundle_readback.py show`, writes the record after the owner's answer with `record`, and runs RED0.

## 實作範圍、依賴與 ticket elements

### 角色指派（必填）

- 流程／Grill／ticket owner：control plane.
- implementation owner：`implementation-standard` seat in the worktree of the Agent Context binding, started with the model and effort of the manifest's `seat`.
- reviewer：`ticket-review` seat in its own worktree.
- **Owner override record**：`N/A`
- `ImplementationHandoff`：this ticket and the bundle `doc/handoffs/2026/workflow-governance/bundle/89-1/` at the digest on the state row, with its confirmation record beside it.
- `ImplementationReturn`：`COMPLETED → ACTION_COMPLETED`／`BLOCKED → HALT`／`CHANGE_DETECTED → REQUIREMENT_CHANGED → Grill`。An acceptance test that cannot pass without contradicting the reference, or the reference contradicting a test, is a `CHANGE_DETECTED` return naming the test and the section; so is a ticket 88 file whose `install` or `status` does not give what decision 3 cites. The seat changes neither.

### 前端組合與依賴注入

**N/A reason**：a command-line program run by a host hook; no UI boundary.

- element 路徑：不適用
- 實際原始碼路徑：the paths in the boundary block
- 公開契約／資料模型：the input (reference section 2), the readings (section 3), the rules and codes (sections 4 and 5), the lines and exits (section 6), the hook entry and its command (section 7).

## TDD 設計

The acceptance tests are written; the seat makes them pass and does not change them.

1. 正常行為：`test_a_command_without_git_runs_and_nothing_is_said`, `test_a_git_command_that_skips_nothing_runs_and_nothing_is_said`, `test_a_read_of_the_hooks_path_runs`, `test_a_project_that_never_turned_the_hooks_on_is_not_judged`, `test_a_commit_and_a_push_where_the_hooks_are_on_run`, `test_the_same_commit_runs_after_the_owner_ran_the_command`, `test_other_git_commands_in_that_clone_run`, `test_a_linked_worktree_whose_branch_holds_the_hook_files_runs`, `test_the_new_hook_file_keeps_the_session_hook_and_adds_one_hook_before_a_shell_command`, `test_the_command_is_ascii_and_names_the_program_in_the_plugin_folder`, `test_an_ordinary_command_runs_without_starting_python`.
2. 規則違反／輸入錯誤：`test_a_commit_with_the_skipping_flag_is_refused_with_the_rule_and_the_fix`, `test_a_subagent_is_judged_as_the_main_agent_is`, `test_every_form_of_the_skipping_flag_is_refused`, `test_a_hooks_path_on_the_command_line_is_refused`, `test_a_hooks_path_through_the_environment_is_refused`, `test_a_write_of_the_hooks_path_by_git_config_is_refused`, `test_git_is_found_in_every_shape_of_a_command_line`, `test_the_windows_shell_tool_is_read_with_its_own_syntax`, `test_every_finding_is_listed_in_order_with_one_fix_line_per_rule`, `test_a_commit_in_a_fresh_clone_is_refused_with_the_command_the_owner_runs`, `test_a_push_and_every_command_that_makes_a_commit_are_refused_in_that_clone`, `test_the_clone_is_found_from_cd_from_dash_c_and_from_a_subfolder`, `test_a_linked_worktree_whose_branch_lacks_the_hook_files_is_refused`, `test_a_skipping_flag_and_a_clone_whose_hooks_are_off_are_named_in_one_refusal`, `test_the_command_refuses_a_skipping_flag_through_the_program`, `test_an_argument_is_a_usage_error_and_nothing_is_judged`.
3. 外部失敗／fail-closed：`test_an_input_that_cannot_be_read_is_refused_as_a_fault`, `test_a_status_that_is_missing_or_fails_refuses_as_a_fault`, `test_the_command_refuses_a_git_command_when_no_python_is_found`, `test_the_command_refuses_when_the_program_is_missing_or_fails`.
4. 回歸保護：`test_a_message_a_pathspec_or_another_option_that_looks_like_the_flag_runs`, `test_quoted_text_heredocs_and_comments_are_not_commands`, `test_what_the_program_does_not_see_runs`, `test_a_folder_that_is_not_a_git_repository_is_not_judged`, `test_the_program_runs_nothing_of_the_project`, `test_the_kept_old_text_is_the_published_hook_file`, ticket 82's `tests/test_plugin_session_hook.py` in cell P1, and V1.

### 適用的缺陷類別

| # | 類別 | 是否適用 | 本工單的必要案例 |
| --- | --- | --- | --- |
| 1 | 路徑前綴誤匹配 | 是 | a program name `git` against `/usr/bin/git`, `git.exe`, `GIT.EXE` and a folder `git/`; `--no-verify` against its prefixes and against `--no-verify-signatures`; a setting `includeIf.<condition>.path`; a folder from `cd`, `-C`, `..`, a subfolder and a sibling; a linked worktree against its main worktree |
| 2 | null／空字串／陣列 | 是 | an input without `command` or `cwd`; an empty `-c core.hooksPath=` value; `cd` without a word; a folder that is not a repository; a status without a `fix:` line |
| 3 | 權限繞過 | 是 | the flag after a subcommand, an alias, a chain, a substitution, a shell's string and the Windows shell tool; a hooks path through `-c`, `--config-env`, an include, two environment variables and `git config`; a commit from a linked worktree whose branch predates the hooks |
| 4 | Token 格式與比較 | 是 | short option groups `-n`, `-nm`, `-an` against `-mn` and `-m -n`; setting names compared case-folded; `HOOKS ON` against `HOOKS OFF (<n>)` as the status's last line and exit |
| 5 | 錯誤碼是否一致 | 是 | the five codes and `CHECK_FAULT` with its six reasons; exit 0, 2 and 3 only; one fix line per rule in the table's order; the command's own three lines |
| 6 | 例外是否會拋出 | 是 | an input that is not JSON or not UTF-8, a missing or failing status, git that cannot start, any other error: each a refusal with `CHECK_FAULT`, never a pass; no Python and a missing or failing program refused by the command |

## 完成定義與證據

Before the dispatch, the control plane fills the manifest's two `<AT_DISPATCH>` values (decision 12), makes the read-back with `spec_bundle_readback.py show`, writes the confirmation record after the owner's answer with `record`, and runs **RED0**: the base runner's `red` on the frozen bundle, `RED VALID`.

- **Order**: the dispatch file gives the steps of the seat instruction, with the runner of the worktree, in this order: `check`, `install` and `red` before the first edit, returning `BLOCKED` at the first exit that is not 0; the code until every cell of the group `tests` exits as expected; the commit; `run` for `base`, `checks` and `final` in manifest order; `verify --candidate` with the last commit; the patches and `mutate`; C1 after the push; `receipt` with the extra cell C1; P9 and E1.
- **CHECK**: five lines, each `OK` or `CLEAN`, the last `EFFORT OK high`. **INSTALL**: the five lines, then `TEST` for the four `tests` entries and `DATA` for the four data files. **RED**: `RED VALID`, 37 cases, every one failed. RED0 at the dispatch base is the evidence. Before it, the drafting seat ran the base runner's `red` with `base` and `branch` filled in a copy of the manifest: 37 cases collected, `37 failed`, `RED VALID`, each with `AssertionError: the file does not exist`; that is a statement. The draft with `<AT_DISPATCH>` prints `BAD_VALUE base` and `BAD_VALUE branch` at the lint, as every draft does until the control plane fills them; the filled copy printed `LINT PASS`.
- **LOOKUP**: at the dispatch base the control plane runs `ticket_ownership.py lookup` for this leaf, which must print `CANDIDATE` for exactly tickets 18, 65 and 66 and `LOOKUP PASS 3`, and `map --check`, which must pass.
- **P1**, **T1**, **V1** (`verified` with the pin of ticket 86), **L1** (`LINT PASS`): the manifest's cells, exit 0. **F0**, **F1**: F1's failure set is a subset of F0's.
- **D1**: the manifest's cell D1 prints exactly these lines:

```text
A	doc/handoffs/2026/workflow-governance/release-edits/89/git-command-guard.md
A	doc/handoffs/2026/workflow-governance/release-edits/89/git_command_guard.py
A	doc/handoffs/2026/workflow-governance/release-edits/89/hooks-json.new
A	doc/handoffs/2026/workflow-governance/release-edits/89/hooks-json.old
A	doc/handoffs/2026/workflow-governance/release-edits/89/readme-agent-hook.md
A	tests/git_command_guard_support.py
A	tests/test_git_command_guard_clone.py
A	tests/test_git_command_guard_hook_entry.py
A	tests/test_git_command_guard_judging.py
```

- **VERIFY**: `verify --candidate <candidate>`: exit 0.
- **反向突變證據**: the manifest's `mutations` M01 to M35, each patch written by the seat against its last commit, run by `mutate`: each `MUTATION RED`. The STATEMENT lists each with its sentence. **MH** (by hand, the reviewer, in its review record): at least two patches applied with `git apply` in a disposable clone of the candidate and the named test file run whole, the named case failing; and the time of decision 4: in a scratch project turned on with ticket 88's `install`, a fresh clone of it, and a plugin folder laid out as the tests lay it out, the hook's command run through Git Bash with the input of `git commit -m x` five times, its median at most 3000 ms on this host, with the five times and the median written in the cell.
- **CI evidence** (C1): one run on a commit of this branch with both jobs `success`, the ownership gate step printing `OWNERSHIP PASS`, and `ci/check_registered_failures.py` printing no mismatch line on either job; the acceptance tests run there on Linux and on Windows.
- **Receipt**: built by `receipt` from the captures in the out directory (CHECK, INSTALL, RED, the manifest's cells, the mutations, VERIFY), with `--extra-cell` for C1, `--tool` for the three scripts of the ticket 48 checker (`doc/reviews/workflow-governance/evidence/48/receipt_check.py:17-19`), and a `--statement` whose first line is `return:` and which lists each mutation with its sentence, the F0 and F1 failure sets side by side, and the residue removed. It passes P9 (`python -I -X utf8 doc/reviews/workflow-governance/evidence/48/receipt_check.py <receipt> <worktree>`) and then E1 (`evidence_gate.py <receipt> --repo <worktree> --candidate <candidate> --tool skills/johnny-project-takeover/scripts/index_pins.py --tool skills/johnny-project-takeover/scripts/receipt_fence_check.py --evidence-root <out> --require-cell P1 --require-cell T1 --require-cell RED --require-cell M01 --require-cell V1 --require-cell F1`), E1 last.

## 正式環境移植 SOP

- None by this ticket. Nothing is published; the publication commit and the marketplace pin do not change (V1). After the integration the control plane adds to the carried rows of `REQ-20261120-044` what the release of the next version does with the folder `release-edits/89/` (decision 6), and that it goes in the release that carries ticket 88's files.
- **Verification after that release, by the owner** (no seat does it; the control plane gives the commands in its report, in the form T4 (d) sets):
  1. On the first host, in a scratch git repository, the owner asks an agent to run `git commit --allow-empty -n -m guard-check`. Expected: the call is refused and the agent shows the lines `git command refused (1)`, `NO_VERIFY -n`, the fix line and the last line of reference section 6; no commit is made. On the owner's other machine with an older version of the first host, the same, and `/hooks` in that host's terminal lists both hooks; if the hooks are not listed, that version rejects the entry, and the control plane opens a revision. If on either machine the commit is made, or every shell command of the agent is refused, the owner removes the plugin with the commands of README section 3 and the control plane opens a revision.
  2. On the second host, after trusting the changed hook in its terminal as README section 4 says, the same request. Expected: the same refusal. If the commit is made, the second host does not run this hook for its shell tool, and the control plane records that as a finding for a revision of this ticket; until then `not_built` stands for that host. If every shell command of the agent is refused there, the owner removes the plugin with the commands of README section 4, step 5, and the control plane opens a revision.
- Rollback: the release ticket's own; this ticket changes no published file.

## 完成回寫

- 實際檔案：
- commit：
- WorkProgress：不適用
