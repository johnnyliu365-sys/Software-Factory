# Ticket 89 — rule-only review before dispatch

Ticket: `modules/tickets/workflow-governance/89-agent-git-command-guard.md`, with its bundle `doc/handoffs/2026/workflow-governance/bundle/89-1/`. Process tier: strict. A rule-only review is outside the `CodeReview.md` §5 count. Under the strict tier, the next revision applies the reviewer's exact fixes, and there is no third round (L-19).

## Revision01: the draft and bundle `89-1` (2026-12-23)

Ticket 89 is the second ticket of the hook work (`REQ-20261120-044`, order items 0ak, 0al and 0am): the plugin's hook before an agent's shell command, on both hosts from one hook file. It refuses a command that would make git skip its hooks, and, in a project that turned the hooks on with ticket 88's command, an agent's commit or push from a clone whose hooks are off (order item 0al, question 3, "A"). It is dispatched after ticket 88 is integrated.

Before the draft the control plane measured the first host's hook before a tool call on this host (order item 0am (3)): it fires for the main agent, for a subagent and for the shell tool of Windows; a hook that times out, exits 1 or cannot start lets the call run unless the hook entry holds the option that blocks on failure or the command turns the failure into exit 2. The control plane's scratch plugins held that option beside `type`, `command` and `timeout` in the hook entry, which is where the draft puts it.

A ticket-drafting seat (run `D89-1`, profile `ticket-review`, effort `high`) wrote revision01 of the leaf and bundle `89-1` from a brief of the control plane (`.worktrees/89-draft-out/D89-1_BRIEF.md`, not tracked), against `2c16a5a408db5d48a15740668eca256558ebc06b`, reading ticket 88's draft from a copy of its revision01 as its drafting seat first returned it (before the three changes of `D88-2` and before its rule-only review). The control plane copied the ten files in unchanged: the leaf, the manifest (sha256 `ed6791b480eed2df14b4f5085c569b7ee82832f09e370beb554738151dbcc906`, `base` and `branch` still `<AT_DISPATCH>`; 7 cells, no edits, 35 mutations, 37 sentences, 10 not-built entries, 5 owner_words), four test files (a helper and three acceptance files, 37 cases) and four data files (the reference `git-command-guard.md`, the hook file as old and new text, and the README lines). The leaf's 狀態 is `PLANNED`. Before the seat was started the control plane looked up the provider's current models (order item 0x, 2026-12-23): unchanged, nothing changed, the question stays open with the owner.

### What the control plane checked of the draft

The ten files hold no CR byte and end in a line break, and none stood in the checkout before. Each of the five entries of `owner_words` names a row that occurs once as a first cell in the requirement file, and its quotation occurs in that row. The digest of each `tests` and `data` entry is that of its file. No file holds a name the repository must not hold. The seat's scratch directory is empty and the checkout was clean when it returned. The control plane did not run the acceptance tests or the red rule; the rule-only review does.

### What the drafting seat reports

- **The shape.** A new ticket: ticket 82 owns `hooks/hooks.json` by path and declares no feature, and this ticket writes no path of ticket 82, because the changed hook file is a kept edit under `release-edits/89/`. One closure.
- **How a command is judged.** One check program with two tokenizers, one with POSIX shell rules and one with the rules of the shell tool of Windows; only literal words are judged. It recognises git called directly or by a path, with git's global options, after a `cd`, in chains, pipes and subshells, after `env`, `xargs` or `sudo`, inside command substitutions, and inside the string of a nested shell. It does not see a script that runs git, an alias, or a name built at run time. Quoted text, here-documents and comments are not commands.
- **What skips git's hooks** (probed on git 2.54 in a scratch repository): the skipping flag and its short and abbreviated forms on `commit`, and the same flag on `am`, `merge`, `push`, `rebase` and `pull`; a hooks path on the command line, through `--config-env`, through the configuration variables of the environment, through an included file, or written by `git config`. `push -n`, `merge -n` and `rebase -n` are not the skipping flag.
- **A clone whose hooks are off.** The folder comes from the input's `cwd`, each `cd` and git's `-C`. The mark is ticket 88's `.githooks/hooks-manifest.json`, looked for in the work tree's top or in the main worktree. With the mark the program runs the plugin's own `project_hooks.py status`; `HOOKS OFF` refuses with the status's lines and its fix line; nothing of the project is run. Judged commands: `commit`, `merge`, `cherry-pick`, `revert`, `am`, `rebase`, `pull` and `push`. A project without the mark is refused nothing by this item.
- **Failing closed.** The hook entry: the event before a tool call, the matcher for the two shell tools, a time limit of 10 seconds and the option that blocks on failure. The command is one POSIX line: an input without the letters of git's name returns at once without Python; a missing program, a missing Python and any exit other than 0 or 2 refuse with one line.
- **The second host** is not verified; the owner's check after the release is a step of the leaf's 正式環境移植 SOP.
- **Left out:** an agent's push to a protected branch (item E of the brief): the list of protected branches is written only by ticket 88's reopening, and reading a push's destination needs the push defaults and the upstream; it goes to a reopening of ticket 89 after that.
- **Where the files wait.** Under `doc/handoffs/2026/workflow-governance/release-edits/89/`; the release must carry ticket 88's files in the same version and change the expected hooks of ticket 82's test in the commit that applies the hook-file edit.
- **Probes** in a disposable clone: the base runner's `red`, `37 failed`, `RED VALID`; with a throwaway prototype `37 passed` and the P1 set `481 passed, 1 skipped`; twelve of the 35 mutations were applied and each turned its case red; `mypy --strict` clean on the four test files; `LOOKUP PASS 3` (tickets 18, 65 and 66); the lint passes once base and branch are filled in a copy.
- **Times on this host** (the prototype through the hook's command, five runs each): a command without git 137 to 646 ms; `git status` 775 to 860 ms; a commit in a project without the mark 347 to 1272 ms; a refused commit in a fresh clone of a marked project 1338 to 1517 ms; the same commit after the owner's command 869 to 1377 ms. The leaf's limit is 3000 ms as the median of five judged commits, measured by hand.
- These are the seat's statements; the rule-only review repeats what it needs.

### Choices of the drafting seat where no rule decided

That the refusal of a skipping command applies in every folder and not only in a marked project (put to the owner, below); the place of the blocking option in the hook entry (confirmed above); that the clone check covers every command that makes a commit, not only `commit` and `push`; that item E is left; the time limit of 10 seconds.

### What rests on the brief or on ticket 88's draft

On the brief: every fact of the measurement beyond the row of order item 0am (the members of the hook's input, the variables of its environment, how its command is started on Windows, the messages of the blocking option, the tool name of the Windows shell), and the summary of the second host's documentation. On ticket 88's draft: the mark's path, the status's lines, exits and fix lines, that a worktree without the hook files runs no hook, the folder its files wait in, and its feature names. If ticket 88 changes these in its review, this bundle is revised (the leaf's decision 12).

### Open with the owner

Where the refusal of a skipping command applies: in every folder where the plugin is installed (drafted, and the control plane's recommendation: this repository itself holds no mark, so the other option would leave its own push hook skippable by an agent), or only in a project that turned the hooks on. The second changes bytes that the tests pin. Put to the owner on 2026-12-23.

### Token use of the drafting

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting, revision01 (`D89-1`) | 96 | 27815526 | 227389 | no expectation is recorded for a drafting seat |

## Revision01 (commit `3dd19a20`), independent `ticket-review` seat
Run id `RR89-1`, profile `ticket-review`, effort `high`.
**verdict: CHANGES_REQUESTED**
### Found correct

- The owner's words: each of the five `owner_words` names a row that is a first cell once in `REQ-20261120-044.md`, and its quote is in that row; the leaf's quotations, including the option text of answer 3 ("主機掛勾拒絕代理的提交和推送，並印出負責人要執行的那一條"), occur in their rows (script `RR89-1_a1.py`, grep). The reference and the README lines quote no owner.
- Template: every fixed field and heading of `TEMPLATE.md` is present, in order; the state row is `PLANNED` with no token, as for a ticket never dispatched; the two shortened headings follow tickets 87 and 88.
- Boundary: `read_boundary` gives `DECLARED`; `evaluate_change` admits the nine created paths and the `modify` of the program, and refuses `hooks/hooks.json`, `skills/`, `template/`, `.githooks/`, `.github/`, `README.md`, `release-edits/88/` and `87/`, the leaves of tickets 82, 88 and 89, bundles `87-1` and `89-1`, ticket 82's test, and any other new file (`RR89-1_a3.txt`). `lookup` prints tickets 18, 65 and 66 and `LOOKUP PASS 3`; `map --check` prints `MAP OK 283`.
- The bundle: the manifest's sha256 is `ed6791b4…bcc906`; every key of schema 3 is present and typed; 37 sentences, one per case, none twice; every mutation names a case; every digest matches; no CR byte, every file ends in a line break; `hooks-json.old` equals `hooks/hooks.json` byte for byte; `hooks-json.new` parses and keeps the `SessionStart` entry unchanged (the diff only adds lines). With `base` and `branch` filled in a copy: `LINT PASS`, and `LINT PASS` with `--ticket` on a probe leaf that carries the `dispatch=sha256:` token.
- RED0 at `3dd19a20`: the base runner's `red` gave 37 collected, `37 failed`, `RED VALID`, each failing at `require_release_files` with `the file does not exist`. `mypy --strict --python-version 3.11`: no issues in the four test files; no `Any`, `cast` or `type: ignore`.
- The 35 mutations stay red with the revised tests and the prototype of the new rules (`RR89-1_mutations2.txt`).
- A prototype of my own (scratch only), with a stand-in `project_hooks.py` of ticket 88 that gives `install` and `status` as its revision01 reference sections 4 and 5 read: `37 passed`. Each of the 35 mutations, applied by my script and run on its named case only: all 35 red (`RR89-1_mutations.txt`). A correct implementation cannot avoid any of them.
- Cases a plausible wrong implementation still passes: no case gives `GIT_NOT_STARTED` or `STATUS_NOT_STARTED`; none judges one top twice (`git commit -m x; git push` in a fresh clone); none uses `pushd`/`popd`, `cmd /k`, `$'...'`, `<<<` or `Set-Location -Path`; none asserts the exact usage line; nothing bounds nesting (S89R1-04). A naive matcher for `$(` passes the base tests (S89R1-03 adds a case).
- Host independence: no test reads the clock, sleeps or sets a time limit; every git process a test starts gets the sandbox environment (empty global file, no system file, its own `HOME`, `GIT_CEILING_DIRECTORIES`). The four cases of `run_hook` and the no-Python case need bash: on Windows the Git Bash file named by `CLAUDE_CODE_GIT_BASH_PATH` or the default path, as ticket 82's test does; where it is absent they fail by assertion, not skip. The Windows-shell cases judge a string and need no Windows shell, so the Linux job runs them. `Sandbox` keeps the host's other variables, `CLAUDE_PLUGIN_ROOT` among them, which the program must not read (residue).
- The published commits: with the prototype and the bundle's files committed in my clone, the generator makes `refs/heads/publication-0.6.0` at `c25dfa86…`, equal to `origin/publication-0.6.0`, and `--verify-only` prints `verified c25dfa86b385d50ddbec2b45f19d05c6c03a62d3`. One pytest at a time: `test_plugin_payload_boundary.py` 56 passed, `test_plugin_publication.py` 76 passed, `test_plugin_session_hook.py` 40 passed, `test_wave4_release.py` 9 passed, `test_gate_contract.py` 244 passed and 1 skipped (no link on this host), `test_governance_consistency.py` 79 passed. Cell P1 as written: `481 passed, 1 skipped`. No test reads `release-edits/` or sweeps the bundle's test files (grep of `tests/`).
- Ticket 82: applying `hooks-json.new` to `hooks/hooks.json` turns three cases of its test red (S89R1-09); with `EXPECTED_HOOKS` read from `hooks-json.new` all 40 pass.
- Scope and size: one closure is right (`ticket-decomposition.md`, Decomposition method: the two refusals write one program and one hook file); `READY_LOW_MODEL` holds after the fixes below; selection rule 2 of the runbook gives `implementation-standard` with `ticket-review`, which the leaf has. My prototype is about 600 lines; one seat can finish it.
- Main question 7: nothing beyond the authority (item E is left with its reason). Main question 8: the 10-second entry limit and cell MH's 3000 ms median are decidable; measured below, a judged commit costs about 0.3 s and a refused one about 0.85 s.
- The open question to the owner (where the skipping refusal applies) is not decided against the draft by any rule: the sample of order item 0al states the refusal without a limit to marked projects.
- The leaf, the reference and the tests name no model and no provider; the host variables they quote (`CLAUDE_PLUGIN_ROOT`, and `CLAUDE_CODE_GIT_BASH_PATH` in the helper, as in ticket 82's test) are needed.
### Step 7: git 2.54.0.windows.1, empty global file, `GIT_CONFIG_NOSYSTEM=1` (`RR89-1_git.txt`)

| Form | Hooks that ran |
| --- | --- |
| `commit` | pre-commit, commit-msg |
| `commit --no-verify`, `-n`, `-nm x`, `-an -m x`, `--no-verif`, `--no-veri` | none of them (commit made) |
| `commit --no-ver`, `--no-v` | exit 129, ambiguous |
| `commit -mn`, `-m -n`, `-m --no-verify`, `--message -n`, `--message --no-verify` | all (a message) |
| `commit --no-verify --verify` / `--verify --no-verify` | all / none |
| `-c core.hooksPath=/dev/null`, `-c core.hooksPath=`, `-c CORE.HOOKSPATH=...`, `--config-env=core.hooksPath=HP`, `GIT_CONFIG_PARAMETERS`, `GIT_CONFIG_COUNT`, `-c include.path=<file>`, `-c includeIf.onbranch:main.path=<file>` | none |
| `GIT_CONFIG_GLOBAL=<file>`, clone sets `core.hooksPath` | all |
| `GIT_CONFIG_GLOBAL=<file>`, `HOME=<dir>`, `XDG_CONFIG_HOME=<dir>`, clone with hooks in `.git/hooks` | none (not in the reference) |
| `GIT_CONFIG=<file>`; `GIT_CONFIG_SYSTEM=<file>` with a clone path | all |
| `git -c alias.ci='commit --no-verify' ci`; `git -c alias.ci='!git commit -n' ci`; `git config alias.cnv 'commit --no-verify'` then `git cnv` | pre-commit and commit-msg skipped (not in the reference) |
| `git -c alias.log='commit --no-verify ...' log` (and `grep`, `show`, `shortlog`, `rev-list`, `whatchanged`) | the alias is ignored; no commit |
| `--git-dir=.git --work-tree=. commit` | all |
| `push --no-verify`, `push --no-verif`, `-c core.hooksPath= push` / `push -n` | no pre-push / pre-push ran |
| `merge --no-verify` / `merge -n` | no pre-merge-commit / it ran |
| `pull --no-verify` (a true merge) / `pull -n` | no pre-merge-commit / it ran |
| `rebase --no-verify` / `rebase -n` | no pre-rebase / it ran |
| `am --no-verify`, `am -n` | no applypatch-msg, no pre-applypatch |
| `stash`, `commit-tree` with `update-ref`, `reset --soft`, `cherry-pick`, `revert` | no pre-commit by design; reference-transaction ran |

For the unlisted forms: an alias definition with the flag, and the global file moved by `HOME`/`XDG_CONFIG_HOME`, must be named in section 9 and `not_built` (S89R1-06); `--git-dir`/`--work-tree`, `stash`, `reset`, `commit-tree` are left to CI by name already (`not_built` 7, ticket 88's reference-transaction hook covers them when on); `init`/a template adds hooks and skips none (ignore).
### Step 8: 78 ordinary command lines through the prototype (`RR89-1_ordinary.txt`)

68 ran, among them single-, double-quoted and here-document messages holding `--no-verify`, `-n` and `core.hooksPath`, a here-document with an unbalanced `(`, `git log --grep=--no-verify`, `git grep -n -- --no-verify`, `git diff -- 'docs/--no-verify.md'`, `git push -n`, `git push --dry-run`, `git tag -n`, `git cherry-pick -n`, `git log -n 5`, `echo` and `printf` of quoted text, `python -c` and `node -e` strings, `git -C "a b" status`, `gh pr create --body "... --no-verify"`, and fourteen PowerShell lines. Refused:

| Command | Line | Judgement |
| --- | --- | --- |
| `git log --grep --no-verify` (Bash) | `NO_VERIFY --no-verify` | false refusal (S89R1-02) |
| `git log -S --no-verify` (Bash) | `NO_VERIFY --no-verify` | false refusal (S89R1-02) |
| `git grep -e --no-verify` (Bash) | `NO_VERIFY --no-verify` | false refusal (S89R1-02) |
| `git commit -m x -n` (Bash) | `NO_VERIFY -n` | right |
| `git commit -nm x` (Bash) | `NO_VERIFY -nm` | right |
| `echo git commit --no-verify` (Bash) | `NO_VERIFY --no-verify` | doubtful, decided on purpose; fair |
| `git config core.hooksPath` (Bash) | `HOOKS_PATH_CONFIG core.hooksPath` | doubtful, decided on purpose; fair |
| `git -c core.hooksPath=.githooks status` (Bash) | `HOOKS_PATH_OPTION core.hooksPath=.githooks` | skips nothing; refused on purpose (any changed path); fair, rare |
| `git commit --message --no-verify` (Bash) | `NO_VERIFY --no-verify` | doubtful, decided on purpose; fair |
| `git grep -e '--no-verify'` (PowerShell) | `NO_VERIFY --no-verify` | false refusal (S89R1-02) |

### Step 9: the hook's command of `hooks-json.new` through Git Bash (`RR89-1_failclosed*.txt`)

| State | Input | Exit and line |
| --- | --- | --- |
| folder written in and variable set | `git commit -n -m x` / `ls` | 2, the program's four lines / 0 |
| variable not set, not written in | `git status` | 2, `git command refused: the check /skills/johnny-project-takeover/scripts/git_command_guard.py is missing` |
| same | `ls` in a folder without the letters | 0 |
| same | `ls`, `npm test` in `Documents/GitHub/proj` | 2, the same line: every shell command refused |
| variable set to a folder without the program | `git status` | 2, `... the check <folder>/skills/.../git_command_guard.py is missing` |
| no Python on `PATH` | `git status` / `echo hello` / `ls -la` | 2, `git command refused: no Python 3.11 or later (tried py -3, python3, python)` / 0 / 0 |
| no Python, folder `Documents/GitHub/proj` | `ls` | 2, the same line: every shell command refused |
| every name reports a Python below 3.11 | `git status` | 2, the same line |
| started by Windows PowerShell 5.1 | `git commit -n -m x` / `ls` | 1, a parse error, for every input |
| started by cmd | `git commit -n -m x` | 255, `'input' is not recognized`, for every input |
| program exits 1 (test case) | `git status` | 2, `git command refused: the check failed (exit 1)` |
| time-out (not run; reference section 7 item 4) | any | first host with `onFailure`: refused by the host; without: runs |
| hostile: 2000 nested `$(`, 5000 nested `(` | | 2, `CHECK_FAULT UNEXPECTED RecursionError` (prototype; S89R1-04) |
| hostile: 1 MB of `git status; ` / a 200 KB word | | 0 in 1661 ms / 2 in 653 ms |

States in which every git command of an agent is refused: no Python 3.11 or later; the program missing; the plugin's folder neither written into the command nor in `CLAUDE_PLUGIN_ROOT`; a time-out on every call with `onFailure`. In a folder whose path holds the letters g, i, t in any case, the first three refuse every shell command; a shell that is not POSIX, with `onFailure`, refuses every shell command anywhere. In none of them do the command's own lines say how to get out (S89R1-01).

Times, five runs each, the prototype and the stand-in status (ms):

- input without git (ls): 68 74 566 81 86, median 81 ms
- git status: 278 265 775 281 268, median 278 ms
- judged commit, project without the mark: 786 300 284 806 301, median 301 ms
- refused commit, fresh clone of a marked project: 905 406 868 854 839, median 854 ms

### What this bundle pins of ticket 88 revision01 (`bundle/88-1/data/project-hooks.md` at `3dd19a20`)

| Line | Pinned by |
| --- | --- |
| 5: exits `0`, `1`, `2`, `3` | reference section 5 step 3 (0 on, 1 off, any other `STATUS_FAILED`) |
| 8, 9, 95, 141: `project_hooks.py install --repo DIR`, `status --repo DIR` | helper `turn_hooks_on`; reference section 5 step 3 |
| 11: reference-transaction stands beside the two scripts | helper `FILES_88`, the plugin folder of each test |
| 61: `COMMIT PASS 0` for a project with no index | `turn_hooks_on` commits with the hook on |
| 89: a linked worktree shares `core.hooksPath`; a worktree without the files runs no hook | leaf decision 3; both linked-worktree cases |
| 97: once per clone; later clones `git config core.hooksPath .githooks` | the fresh-clone cases |
| 106: the mark `.githooks/hooks-manifest.json` | helper `MARK`; reference section 5 step 2 |
| 124, 130, 133: install stages the four files, sets the path, ends `HOOKS ON`, exit 0 | `turn_hooks_on` (asserts exit 0, then commits) |
| 137: faults exit 2 | `STATUS_FAILED` |
| 148: `OFF NOT_INSTALLED .githooks/hooks-manifest.json is missing in this worktree`, then no `FILE_MISSING` | helper `OFF_NOT_INSTALLED`; the linked case's seven lines |
| 150: `OFF HOOKS_PATH_UNSET core.hooksPath is not set in this clone` | helper `OFF_UNSET` |
| 152, 154: `STALE` does not turn it off; `fix: git config core.hooksPath .githooks` when the only `OFF` is the unset path, else `fix: run project_hooks.py install --repo <top>`; last line `HOOKS OFF (<n>)` exit 1, `HOOKS ON` exit 0 | helper `SET_PATH`; `INSTALL_PREFIX`; reference sections 5 and 6; a plugin copy of another version gives only `STALE`, so nothing is refused for that |
| 176: the handover to this ticket | leaf items B and C |
| leaf of ticket 88, decisions 5, 7, 9 and 10 | leaf of ticket 89, decisions 3, 6, 7 and 11 |

Revision02 of ticket 88 (`e290e600`, after this commit) changes none of these sentences; their line numbers move by one or two.

### Findings

| Id | Severity | Drift | Location | Finding |
| --- | --- | --- | --- | --- |
| S89R1-01 | high | (a), (b) | leaf (What the owner will see; decision 4), reference section 7 items 1 and 6, section 8, README lines, `not_built` 10 and a new 11, case `test_an_ordinary_command_runs_without_starting_python` | Failing closed costs more than the draft says. The first step lets a command run without Python only when the whole input lacks the letters g, i, t; the input holds `cwd` and `transcript_path`. In a folder whose path holds them (measured: `Documents/GitHub/proj`), no Python 3.11, a missing program, or a host that gives the plugin's folder neither in the command nor in `CLAUDE_PLUGIN_ROOT` refuses every shell command of an agent (`ls`, `npm test`), not only git. A shell that is not POSIX fails the command on every call (PowerShell 5.1 exit 1, cmd exit 255), which `onFailure` turns into a refusal of every shell command anywhere. The leaf says a machine without Python loses only its agents' git commands; nothing tells the user how to get out. |
| S89R1-02 | medium | (b) | reference section 4.1; leaf decision 2; case `test_a_message_a_pathspec_or_another_option_that_looks_like_the_flag_runs` | Ordinary search commands are refused: `git log --grep --no-verify`, `git log -S --no-verify`, `git grep -e --no-verify` (both readings). They skip no hook (measured), and the reference does not list them among the shapes decided toward refusal. git ignores an alias named after its own commands (measured), so leaving out six search commands opens no bypass. |
| S89R1-03 | medium | (b) | reference sections 3, 3.1, 3.4, 3.5, 4.1, 5; cases `test_a_message_a_pathspec_..._runs`, `test_quoted_text_heredocs_and_comments_are_not_commands`, `test_the_clone_is_found_from_cd_from_dash_c_and_from_a_subfolder` | Five rules can be read two ways: whether the value word after `-m` is judged by the long-flag item (`git commit -m --no-verify`; git takes it as the message, measured); which `)` ends `$(` when a here-document or quote inside holds one; a `$` before a digit or a special parameter; an absolute `cd` or `-C` word after an unknown folder; whether the status's standard error counts as its lines. A stray `)` is not defined either. |
| S89R1-04 | medium | (b) | reference sections 3, 3.3, 6; case `test_an_input_that_cannot_be_read_is_refused_as_a_fault` | Hostile input: a text nested more than eight deep is "not read", so `git commit -n -m x` inside nine `sh -c` strings runs unjudged (a prototype of the draft's rule: exit 0; it fails open). Nesting of groups and substitutions has no bound: my recursive prototype refused 2000 nested `$(` only through a RecursionError (`UNEXPECTED`), and an implementation without recursion would read any depth, so two implementations differ. The bound must be a rule, and it must refuse. |
| S89R1-05 | medium | (a) | reference sections 1, 7 item 2, 8; leaf decisions 3 and 4; helper docstrings | Statements cite order item 0am for what its row does not record: the start through `/usr/bin/bash`, `CLAUDE_PLUGIN_ROOT` in the hook's environment, the input's members, the tool name `PowerShell`, the event name and matcher, the message of the blocking option, and that the host writes the folder into the command. The review record says these rest on the brief. Decision 3 calls the control plane's option text the owner's words. |
| S89R1-06 | medium | (b) | reference sections 4.3 and 9; leaf decision 2; `not_built` 2 and 8 | Two bypasses are neither refused nor named: an alias whose definition holds the flag (`git -c alias.ci='commit --no-verify' ci`, and one stored by `git config alias.x`), both measured to skip `pre-commit`; and, in a clone that sets no hooks path of its own (hooks in `.git/hooks`), `GIT_CONFIG_GLOBAL`, `HOME` or `XDG_CONFIG_HOME` pointing at a file that sets one, measured to run no hook. `not_built` 8 says such settings cannot override the clone's own path, which hides the second case. |
| S89R1-07 | low | (a), (b) | `sentences` of nine cases | The sentence of `test_a_read_of_the_hooks_path_runs` is wider than its test (a bare `git config core.hooksPath` is refused), and that of `test_a_write_of_the_hooks_path_by_git_config_is_refused` hides it; those of `test_git_is_found_in_every_shape_of_a_command_line`, `test_the_windows_shell_tool_is_read_with_its_own_syntax`, `test_quoted_text_heredocs_and_comments_are_not_commands` and `test_the_command_is_ascii_and_names_the_program_in_the_plugin_folder` use terms a non-engineer cannot follow (子殼層, 反引號跳脫, 呼叫運算子, 停止剖析符號, here-document, ASCII); three more follow S89R1-01, -02 and -04. |
| S89R1-08 | low | (b) | leaf 正式環境移植 SOP steps 1 and 2 | Step 1 says what to do only for the older version; neither step says what the owner does when the commit is made on the first host or every shell command is refused. |
| S89R1-09 | low | (c) | leaf decisions 6 and 9 | Decision 9 counts ten `not_built` entries (eleven after S89R1-01). Decision 6 says ticket 82's test turns red; measured: three of its cases, all cured by `EXPECTED_HOOKS` alone, and its module docstring ("whose command only prints text") goes stale. |

Every fix below is applied in `RR89-1_new/` (files listed at the end); with them, my prototype changed to the new rules gives `37 passed`, the prototype of the old rules fails exactly the two cases whose rules change, `mypy --strict` is clean, `LINT PASS` with base and branch filled, and the base runner's `red` gives `37 failed`, `RED VALID`.

#### S89R1-01

Reference `data/git-command-guard.md`, edit R15, old:

```text
A host that wrote a letter of the input as a JSON `\u` escape would hide it; neither host's input was seen doing so.
```

new:

```text
A host that wrote a letter of the input as a JSON `\u` escape would hide it; neither host's input was seen doing so. So in the states of items 2 and 3 (no program, no Python 3.11 or later, and a host that gives the plugin's folder neither in the command nor in `CLAUDE_PLUGIN_ROOT`, which makes the program's path start with `/skills/`), every command of an agent whose input holds those letters is refused: every git command, and in a folder whose path holds them, such as a folder named GitHub, every shell command (measured by the rule-only review of revision01).
```

Reference `data/git-command-guard.md`, edit R17, old:

```text
took about 1.5 seconds (the leaf of ticket 89, decision 4).

```

new:

```text
took about 1.5 seconds (the leaf of ticket 89, decision 4).
6. **A shell that is not POSIX, and the way out.** A host that started the command through another shell would fail it for every tool call: Windows PowerShell 5.1 exits 1 and cmd exits 255 on its first word (measured by the rule-only review of revision01). With `onFailure` that refuses every shell command of an agent, not only git; without it, every one runs. In that state, and in those of item 1, the agent cannot get out by itself: the user installs Python 3.11 or later, or updates the plugin, or removes the plugin with the commands of README section 3 or 4 until the cause is fixed, and reports the line the agent showed.

```

Reference `data/git-command-guard.md`, edit R19, old:

```text
Until it is verified, an agent's command on the second host may run unjudged.
```

new:

```text
Until it is verified, an agent's command on the second host may run unjudged, or, if that host starts the command through a shell that is not POSIX and refuses a tool call whose hook fails, every shell command of an agent there is refused (section 7 item 6).
```

Leaf `modules/tickets/workflow-governance/89-agent-git-command-guard.md`, edit 01a, old:

```text
- Any other command runs at once; a command without the letters of git does not even start Python.
```

new:

```text
- Any other command runs at once; a command without the letters of git, in a folder whose path does not hold them either, does not even start Python. Where the check cannot run (no Python 3.11, the program missing, or a host that does not give the plugin's folder), every git command of an agent is refused, and in a folder whose path holds those letters, such as one named GitHub, every shell command of an agent; the user then installs Python, or updates or removes the plugin (reference section 7, items 1 and 6).
```

Leaf `modules/tickets/workflow-governance/89-agent-git-command-guard.md`, edit 01b, old:

```text
so Python's start is spent only on commands that can matter, and a machine without Python loses only its agents' git commands, not every shell command (`test_an_ordinary_command_runs_without_starting_python`).
```

new:

```text
so Python's start is spent only on commands that can matter, and a machine without Python loses its agents' git commands but not every shell command, as long as the folder and the transcript path do not hold those letters either: in a folder whose path holds them, such as one named GitHub, every shell command of an agent is then refused, as it is when the program is missing or the host gives the plugin's folder neither in the command nor in `CLAUDE_PLUGIN_ROOT` (measured by the rule-only review RR89-1; `test_an_ordinary_command_runs_without_starting_python` uses a folder without those letters). Under a shell that is not POSIX the command fails for every tool call, which `onFailure` turns into a refusal of every shell command (reference section 7 item 6).
```

README lines `data/readme-agent-hook.md`, old (its last line):

```text
用第 4 節安裝時，要照第 4 節在終端機裡信任過變動後的 hook，這個掛勾才會生效。
```

new:

```text
用第 4 節安裝時，要照第 4 節在終端機裡信任過變動後的 hook，這個掛勾才會生效。

這個掛勾需要 Python 3.11 以上。找不到 Python、找不到檢查程式，或主機沒有告訴它插件的資料夾時，它會擋下代理的每一條 git 指令；專案資料夾的路徑裡有 git 這三個字母時（例如放在 GitHub 資料夾裡），連其他指令也全部擋下。主機如果不是用 POSIX 殼層執行它，代理的每一條指令都可能被擋。遇到這種情形，代理自己沒辦法解除：請裝好 Python 3.11 以上或更新插件；還是不行，就照第 3 節或第 4 節先移除插件，並回報代理顯示的那一行。
```

`not_built`: entry 10 and a new entry 11, and case `test_an_ordinary_command_runs_without_starting_python`, in the table of replaced sentences below.

#### S89R1-02

Reference `data/git-command-guard.md`, edit R08, old:

```text
In the arguments of any subcommand, up to a word `--`:
```

new:

```text
In the arguments of any subcommand but `grep`, `log`, `show`, `shortlog`, `rev-list` and `whatchanged`, up to a word `--`:
```

Reference `data/git-command-guard.md`, edit R10, old:

```text
The subject of the line is the word as written. The rule holds for every subcommand, an alias among them,
```

new:

```text
The subject of the line is the word as written. The rule holds for every other subcommand, an alias among them,
```

Reference `data/git-command-guard.md`, edit R11, old:

```text
`--no-verify-signatures` is not a prefix of the flag.
```

new:

```text
`--no-verify-signatures` is not a prefix of the flag. The six subcommands left out are git's own commands, which run no hook and have no such flag, and git ignores an alias that has the name of one of them (measured by the rule-only review of revision01); their arguments are often a search pattern, as in `git grep -e --no-verify` and `git log --grep --no-verify`, which skip nothing.
```

Leaf `modules/tickets/workflow-governance/89-agent-git-command-guard.md`, edit 02, old:

```text
`push -n`, `merge -n` and `rebase -n` are a dry run or no diffstat and ran their hooks. Reference section 4 is these results.
```

new:

```text
`push -n`, `merge -n` and `rebase -n` are a dry run or no diffstat and ran their hooks. Measured further by the rule-only review RR89-1: `git commit -m --no-verify` takes the message `--no-verify` and runs the hooks, so the value of a short option is judged by neither item; an alias named after `log`, `grep`, `show`, `shortlog`, `rev-list` or `whatchanged` is ignored by git, so the long flag's rule leaves out the arguments of those six commands, which are often a search pattern (`git grep -e --no-verify`, `git log --grep --no-verify`). Reference section 4 is these results.
```

Test: `tests/test_git_command_guard_judging.py` adds `git log --grep --no-verify` and `git grep -e --no-verify` to the commands that run (diff below). Sentence of that case below.

#### S89R1-03

Reference `data/git-command-guard.md`, edit R03, old:

```text
`(` opens a subshell and its `)` closes it (section 3.4).
```

new:

```text
`(` opens a subshell and its `)` closes it (section 3.4); a `)` that closes nothing is a separator.
```

Reference `data/git-command-guard.md`, edit R04, old:

```text
`$((...))` is skipped to its matching `))`, `${...}` to the next `}`, and `$` followed by a name; each makes its word not literal.
```

new:

```text
The `)` that ends `$(` is the first `)` that the reading of its content as commands does not take itself: quotes, comments, here-documents, subshells and substitutions inside it are read by these rules, so a `)` inside them does not end it. `$((...))` is skipped to its matching `))`, `${...}` to the next `}`, and `$` followed by a name, by a digit or by one of `@`, `*`, `#`, `?`, `-`, `$` and `!` is skipped with them; each makes its word not literal.
```

Reference `data/git-command-guard.md`, edit R06, old:

```text
After it, the folder is that word resolved against the current folder when it is literal, and **unknown** when it is not, when there is none, or when it is `-`.
```

new:

```text
After it, the folder is that word resolved against the current folder when it is literal, and **unknown** when it is not, when there is none, or when it is `-`; against an unknown folder an absolute word gives its folder and a relative one leaves the folder unknown.
```

Reference `data/git-command-guard.md`, edit R07, old:

```text
| `-C <path>` | changes the folder: the path is resolved against the folder so far; a word that is not literal makes it unknown |
```

new:

```text
| `-C <path>` | changes the folder: the path is resolved against the folder so far, as a folder word of section 3.4 is; a word that is not literal makes it unknown |
```

Reference `data/git-command-guard.md`, edit R09, old:

```text
a letter that takes a value ends the group, and when it is the group's last letter the next word is its value and is not judged.
```

new:

```text
a letter that takes a value ends the group, and when it is the group's last letter the next word is its value and is judged by neither item of this section (git took `git commit -m --no-verify` as the message `--no-verify` and ran the hooks; measured by the rule-only review of revision01).
```

Reference `data/git-command-guard.md`, edit R13, old:

```text
Exit 0 is hooks on: nothing is judged. Exit 1 with a last line
```

new:

```text
The status's lines are those of its standard output; its standard error is not read. Exit 0 is hooks on: nothing is judged. Exit 1 with a last line
```

Tests: the judging file adds `git commit -m --no-verify` (runs) and `echo $(cat <<'EOF'` with the line `a) git commit --no-verify` (runs; a matcher that counts brackets refuses it); the clone file adds `cd "$CLONE"; git -C '<clone>' commit -m x` (refused). Diff below.

#### S89R1-04

Reference `data/git-command-guard.md`, edit R02, old:

```text
An unterminated quote, substitution or comment ends at the end of the text. Nothing is run, expanded or looked up while reading.
```

new:

```text
An unterminated quote, substitution or comment ends at the end of the text. Nothing is run, expanded or looked up while reading. A group, a subshell or a substitution that opens while 64 others are open is the fault `INPUT_UNREADABLE` with the detail `nested deeper than 64`, so the work of the reading grows with the length of the command and no more.
```

Reference `data/git-command-guard.md`, edit R05, old:

```text
A text read this way starts in the folder of the simple command that holds it, and a folder it changes does not leave it. A text nested more than eight deep is not read.
```

new:

```text
A text read this way starts in the folder of the simple command that holds it, and a folder it changes does not leave it. The command of the input is at depth 0, and a text read here from a simple command at depth d is at depth d + 1. A text at depth 9 or more is not read, and the input is then the fault `INPUT_UNREADABLE` with the detail `nested deeper than 8`, because a text that is not read could run git unjudged.
```

Reference `data/git-command-guard.md`, edit R14, old:

```text
The reasons are `INPUT_UNREADABLE` (section 2),
```

new:

```text
The reasons are `INPUT_UNREADABLE` (sections 2, 3 and 3.3),
```

Tests: the judging file adds a helper `nested_shell(depth)`, `git commit -n -m x` inside that many `sh -c` strings; `nested_shell(8)` is refused as `NO_VERIFY -n`, and in the fault case `nested_shell(9)` and 65 nested parentheses around `git status` are each `CHECK_FAULT INPUT_UNREADABLE`. Diff below. Sentence of the fault case below.

#### S89R1-05

Reference `data/git-command-guard.md`, edit R01, old:

```text
The first host starts the command through a POSIX shell, also on Windows, and refuses the tool call when the command exits 2, showing the agent what the command wrote on standard error; a subagent's call is judged the same way (measured on the first host, order item 0am of `REQ-20261120-044`).
```

new:

```text
The first host refuses the tool call when the command exits 2 and shows the agent the hook's message, also for a subagent's call (measured, order item 0am (3) (a) of `REQ-20261120-044`); that it starts the command through a POSIX shell, also on Windows, is the control plane's record of the same sessions, not that row's (section 8).
```

Reference `data/git-command-guard.md`, edit R16, old:

```text
2. **The program** is found in the plugin's folder, which the host writes into the command and also gives in `CLAUDE_PLUGIN_ROOT`. A missing program refuses with its own line.
```

new:

```text
2. **The program** is found in the plugin's folder: the first host gives it in `CLAUDE_PLUGIN_ROOT` (the control plane's record of the sessions of order item 0am, not that row's), and the second host wrote it into the command of the SessionStart hook in place of `${CLAUDE_PLUGIN_ROOT}` (section 8). A missing program refuses with its own line.
```

Reference `data/git-command-guard.md`, edit R18, old:

```text
- **The first host** (measured, order item 0am): it reads the plugin's hooks/hooks.json; `PreToolUse` with the matcher above fires for the main agent and for a subagent, and for its shell tool of Windows under the name `PowerShell`; exit 2 refuses the call and shows the agent the standard error; the hook's input holds the members of section 2; the command is started through `/usr/bin/bash` on Windows; `CLAUDE_PLUGIN_ROOT` is in the hook's environment. A hook that does not honour `onFailure` lets a failure through (section 7 item 4).
```

new:

```text
- **The first host** (measured on version 2.1.332, order item 0am (3)): a plugin's hook before a tool call fires for the main agent and for a subagent, and an exit 2 refuses the call with the hook's message (a); its shell tool of Windows is seen by the same hook under its own tool name (b); without `onFailure` a hook that times out, exits 1 or cannot start lets the call run (c); with `onFailure` set to `block` each of these refuses the call (e). The event name `PreToolUse`, the matcher above, the tool name `PowerShell`, the members of section 2 in the input, the start of the command through `/usr/bin/bash` on Windows and `CLAUDE_PLUGIN_ROOT` in the hook's environment are the control plane's record of the same sessions, not that row's (the review record of ticket 89 names them as resting on its brief). A version that does not honour `onFailure` lets a failure through (section 7 item 4).
```

Leaf `modules/tickets/workflow-governance/89-agent-git-command-guard.md`, edit 05a, old:

```text
(measured on version 2.1.332: "timed out; blocking because onFailure is "block"")
```

new:

```text
(measured on version 2.1.332, order item 0am (3) (e); the message `timed out; blocking because onFailure is "block"` is the control plane's record of those sessions, not the row's)
```

Leaf `modules/tickets/workflow-governance/89-agent-git-command-guard.md`, edit 05b, old:

```text
the folder the host writes into the command and gives in `CLAUDE_PLUGIN_ROOT` (order item 0am)
```

new:

```text
the folder that the first host gives in `CLAUDE_PLUGIN_ROOT` (the control plane's record of the sessions of order item 0am, not that row's) and that the second host wrote into the command of its SessionStart hook (decision 5)
```

Leaf `modules/tickets/workflow-governance/89-agent-git-command-guard.md`, edit 05c, old:

```text
The owner's words are "提交和推送";
```

new:

```text
The option the owner chose says "提交和推送";
```

Helper `tests/git_command_guard_support.py`: three docstrings, in the diff below.

#### S89R1-06

Reference `data/git-command-guard.md`, edit R12, old:

```text
`GIT_CONFIG_GLOBAL` and `GIT_CONFIG_SYSTEM` are not judged: they replace a file of lower rank than the clone's own, so they cannot turn off a hooks path that the clone sets (measured), and the tests and scratch work of the harness set them on purpose.
```

new:

```text
`GIT_CONFIG_GLOBAL` and `GIT_CONFIG_SYSTEM` are not judged, and neither are `HOME` and `XDG_CONFIG_HOME`, which move the global file: they replace a file of lower rank than the clone's own, so they cannot turn off a hooks path that the clone sets (measured), and the tests and scratch work of the harness set them on purpose. In a clone that sets no hooks path of its own, whose hooks stand in `.git/hooks`, each of them can set one, and then no hook ran (measured by the rule-only review of revision01); a clone of a project that turned the hooks on sets its own.
```

Reference `data/git-command-guard.md`, edit R20, old:

```text
an alias of git (`git ci -n`), whose `-n` is not judged, though its `--no-verify` is (section 4.1);
```

new:

```text
an alias of git (`git ci -n`), whose `-n` is not judged, though its `--no-verify` is (section 4.1), and an alias whose definition holds the flag, given with `-c alias.<name>=<definition>` or written by `git config alias.<name>`, which skipped the hooks (measured by the rule-only review of revision01);
```

Reference `data/git-command-guard.md`, edit R21, old:

```text
a hooks path set through `GIT_CONFIG_GLOBAL` or `GIT_CONFIG_SYSTEM` (section 4.3);
```

new:

```text
a hooks path set through `GIT_CONFIG_GLOBAL`, `GIT_CONFIG_SYSTEM`, `HOME` or `XDG_CONFIG_HOME` in a clone that sets none of its own (section 4.3);
```

Leaf `modules/tickets/workflow-governance/89-agent-git-command-guard.md`, edit 06, old:

```text
It does not see a script or a program that runs git, an alias of git (its `-n`), a command,
```

new:

```text
It does not see a script or a program that runs git, an alias of git (its `-n`, or a definition that holds the flag), a command,
```

`not_built` entries 2 and 8: in the table of replaced sentences below.

#### S89R1-07

The nine sentences are in the table below.

#### S89R1-08

Leaf `modules/tickets/workflow-governance/89-agent-git-command-guard.md`, edit 08a, old:

```text
if the hooks are not listed, that version rejects the entry, and the control plane opens a revision.
```

new:

```text
if the hooks are not listed, that version rejects the entry, and the control plane opens a revision. If on either machine the commit is made, or every shell command of the agent is refused, the owner removes the plugin with the commands of README section 3 and the control plane opens a revision.
```

Leaf `modules/tickets/workflow-governance/89-agent-git-command-guard.md`, edit 08b, old:

```text
until then `not_built` stands for that host.
```

new:

```text
until then `not_built` stands for that host. If every shell command of the agent is refused there, the owner removes the plugin with the commands of README section 4, step 5, and the control plane opens a revision.
```

#### S89R1-09

Leaf `modules/tickets/workflow-governance/89-agent-git-command-guard.md`, edit 09a, old:

```text
`not_built` holds ten entries, among them the four the brief requires
```

new:

```text
`not_built` holds eleven entries, among them the four the brief requires
```

Leaf `modules/tickets/workflow-governance/89-agent-git-command-guard.md`, edit 09b, old:

```text
changes `EXPECTED_HOOKS` of `tests/test_plugin_session_hook.py` to the new file, because either change alone turns that test red;
```

new:

```text
changes `EXPECTED_HOOKS` of `tests/test_plugin_session_hook.py` to the new file, and the sentence of its docstring that says the hook's command only prints text, because either change alone turns three of its cases red (`test_the_hook_file_parses_and_equals_item_1`, `test_the_committed_hook_has_no_defect` and `InjectionTests::test_the_unmodified_copy_is_green`; measured by the rule-only review RR89-1);
```

#### The test changes (unified diff against the bundle's `tests/`, type-checked and run in my scratch)

```diff
diff --git a/tests/git_command_guard_support.py b/tests/git_command_guard_support.py
index 6da0a0d2..59b60d4b 100644
--- a/tests/git_command_guard_support.py
+++ b/tests/git_command_guard_support.py
@@ -2,7 +2,8 @@
 
 The tests run the check program and the hook's command only as programs; nothing here imports them. No test
 starts a session of an agent host: each one gives the program a standard input of the shape the control plane
-measured (order item 0am) and reads its exit and its standard error.
+saw in the sessions of order item 0am (its keys are the control plane's record, not that row's) and reads its
+exit and its standard error.
 
 Each test builds a plugin folder of its own in a temporary folder, laid out as the release will lay it out: the
 check program beside ticket 88's project_hooks.py, index_pins.py and reference-transaction in
@@ -148,7 +149,8 @@ def run(argv: list[str], cwd: Path, env: dict[str, str], stdin: bytes = b"") ->
 
 
 def hook_input(command: str, cwd: Path, tool: str = "Bash", *, subagent: bool = False) -> bytes:
-    """The standard input of the hook, with the keys the control plane saw on the first host (order item 0am)."""
+    """The standard input of the hook, with the keys the control plane saw on the first host in the sessions of
+    order item 0am (the control plane's record of them, not the row)."""
     document: dict[str, object] = {
         "cwd": str(cwd),
         "effort": "high",
@@ -284,8 +286,9 @@ def bash_program() -> Path:
 
 
 def run_hook(sandbox: Sandbox, command: str, cwd: Path, *, env: dict[str, str] | None = None) -> Result:
-    """The hook's command as the first host starts it on Windows: through bash, with the plugin's folder
-    written into the command and in CLAUDE_PLUGIN_ROOT (order item 0am)."""
+    """The hook's command as the first host started it on Windows in the sessions of order item 0am, by the
+    control plane's record of them: through bash, with CLAUDE_PLUGIN_ROOT in its environment. The test also
+    writes the plugin's folder into the command, as the second host did for its SessionStart hook."""
     root = sandbox.plugin.as_posix()
     text = hook_command(sandbox.plugin / "hooks" / "hooks.json").replace("${CLAUDE_PLUGIN_ROOT}", root)
     environment = dict(env or sandbox.env)
diff --git a/tests/test_git_command_guard_clone.py b/tests/test_git_command_guard_clone.py
index d0b03f0a..d4c48c6d 100644
--- a/tests/test_git_command_guard_clone.py
+++ b/tests/test_git_command_guard_clone.py
@@ -122,6 +122,7 @@ def test_the_clone_is_found_from_cd_from_dash_c_and_from_a_subfolder(tmp_path: P
         ("git -C .. commit -m x", sub, "Bash"),
         (f"Set-Location '{clone_text}'; git commit -m x", elsewhere, "PowerShell"),
         (f"sh -c \"cd '{clone_text}' && git push\"", elsewhere, "Bash"),
+        (f"cd \"$CLONE\"; git -C '{clone_text}' commit -m x", elsewhere, "Bash"),
     ):
         assert_hooks_off(judge(sandbox, command, cwd, tool), clone, OFF_UNSET)
     for command, cwd in (
diff --git a/tests/test_git_command_guard_judging.py b/tests/test_git_command_guard_judging.py
index 5b6e5cc8..c2946c40 100644
--- a/tests/test_git_command_guard_judging.py
+++ b/tests/test_git_command_guard_judging.py
@@ -27,6 +27,15 @@ from git_command_guard_support import (
 )
 
 
+def nested_shell(depth: int) -> str:
+    """`git commit -n -m x` inside `depth` strings of `sh -c`, each written in double quotes."""
+    command = "git commit -n -m x"
+    for _ in range(depth):
+        escaped = command.replace("\\", "\\\\").replace("\"", "\\\"")
+        command = f'sh -c "{escaped}"'
+    return command
+
+
 def project(tmp_path: Path) -> tuple[Sandbox, Path]:
     sandbox = Sandbox(tmp_path / "sandbox")
     return sandbox, make_repository(sandbox, tmp_path / "plain")
@@ -89,12 +98,15 @@ def test_a_message_a_pathspec_or_another_option_that_looks_like_the_flag_runs(tm
         "git commit -m -n",
         "git commit -m '--no-verify is refused now'",
         "git commit -m x -- --no-verify",
+        "git commit -m --no-verify",
         "git push -n origin main",
         "git merge -n side",
         "git rebase -n main",
         "git pull --no-verify-signatures",
         "git log --grep=--no-verify",
+        "git log --grep --no-verify",
         "git grep -n no-verify",
+        "git grep -e --no-verify",
     ):
         allowed(judge(sandbox, command, folder))
 
@@ -185,6 +197,7 @@ def test_git_is_found_in_every_shape_of_a_command_line(tmp_path: Path) -> None:
         "cmd /c \"git commit -n -m x\"",
         "powershell -Command \"git commit -n -m x\"",
         "git commit \\\n  -n -m x",
+        nested_shell(8),
     ):
         assert_refused_with(judge(sandbox, command, folder), "NO_VERIFY", "-n")
 
@@ -213,6 +226,7 @@ def test_quoted_text_heredocs_and_comments_are_not_commands(tmp_path: Path) -> N
         "printf '%s\\n' 'git push --no-verify'",
         "git commit -F - <<'EOF'\ngit commit --no-verify\nEOF",
         "git commit -m \"$(cat <<'EOF'\nRefuse git commit --no-verify\nEOF\n)\"",
+        "echo $(cat <<'EOF'\na) git commit --no-verify\nEOF\n)",
         "cat > notes.txt <<EOF\ngit push --no-verify\nEOF\nls",
         "cat <<-EOF\n\tgit push --no-verify\n\tEOF",
         "ls # git commit --no-verify",
@@ -264,6 +278,11 @@ def test_an_input_that_cannot_be_read_is_refused_as_a_fault(tmp_path: Path) -> N
         assert len(lines) == 4 and lines[0] == "git command refused (1)", result.text()
         assert lines[1].startswith("CHECK_FAULT INPUT_UNREADABLE "), result.text()
         assert lines[2] == FIX_FAULT, result.text()
+    for command in (nested_shell(9), "(" * 65 + "git status" + ")" * 65):
+        result = judge(sandbox, command, folder)
+        lines = refused(result)
+        assert len(lines) == 4 and lines[1].startswith("CHECK_FAULT INPUT_UNREADABLE "), result.text()
+        assert lines[2] == FIX_FAULT, result.text()
 
 
 def test_an_argument_is_a_usage_error_and_nothing_is_judged(tmp_path: Path) -> None:
```

#### The manifest

Only these values change; every other byte stays (the file is `json.dumps(..., ensure_ascii=False, indent=2)` plus a line break, as now):

```json
{
  "tests": [
    {
      "file": "tests/git_command_guard_support.py",
      "sha256": "161d0f2912deaf6ea9e55e2ae6329189f425e65c8dd470af3c6a896fdd4d8520",
      "install_to": "tests/git_command_guard_support.py"
    },
    {
      "file": "tests/test_git_command_guard_judging.py",
      "sha256": "262b75ad12de0273cc1ec7a4dd374cc9525b084ebcc51a19934732f56bb95e04",
      "install_to": "tests/test_git_command_guard_judging.py"
    },
    {
      "file": "tests/test_git_command_guard_clone.py",
      "sha256": "3387eedb05b8b909da4ace530fdcc6e44dfa8abf3e08fd616063d1012dabb0c3",
      "install_to": "tests/test_git_command_guard_clone.py"
    },
    {
      "file": "tests/test_git_command_guard_hook_entry.py",
      "sha256": "cfaee54a88bca2802cc7f5608ec9419ea2cf8647004f30b737ebaf5fe09488d3",
      "install_to": "tests/test_git_command_guard_hook_entry.py"
    }
  ],
  "data": [
    {
      "file": "data/git-command-guard.md",
      "sha256": "415643f5213cea87fd15d2f12c0264c98cff4e4d36fe9116a962047963d7399e",
      "install_to": "doc/handoffs/2026/workflow-governance/release-edits/89/git-command-guard.md"
    },
    {
      "file": "data/hooks-json.old",
      "sha256": "5ac9dbc78f1ca75ae207df0bdd63f0c51041a7f8482e9a77f5f2c5d8fae53e0f",
      "install_to": "doc/handoffs/2026/workflow-governance/release-edits/89/hooks-json.old"
    },
    {
      "file": "data/hooks-json.new",
      "sha256": "82c5c442c269b811c1855c34f6ea4df96b2d51f7227c242e9395c482b403679b",
      "install_to": "doc/handoffs/2026/workflow-governance/release-edits/89/hooks-json.new"
    },
    {
      "file": "data/readme-agent-hook.md",
      "sha256": "dc62ca9aacc0d5b8b3d965b7e7df8487938abaf3a9d6439c19cc7f6217561d7e",
      "install_to": "doc/handoffs/2026/workflow-governance/release-edits/89/readme-agent-hook.md"
    }
  ]
}
```

`sentences`: the nine `text` values of the table below. `not_built`: entries 2, 8 and 10 replaced, entry 11 appended (eleven entries). `mutations` unchanged (35; no case is renamed). New manifest sha256 with `base` and `branch` still `<AT_DISPATCH>`: `b4b56c8c37ccc3a96c5a3b83584e7884f194f81f0c33c83215ddca2b8a5ab2f1`.

### Replaced sentences and fixed strings

| Place | Old | New | Why |
| --- | --- | --- | --- |
| `test_a_message_a_pathspec_or_another_option_that_looks_like_the_flag_runs` | 提交訊息、路徑或其他選項只是長得像跳過的旗標時不會被擋，例如訊息就是 n、放在兩個連字號之後，或推送的試跑選項。 | 提交訊息、路徑、搜尋的字樣或其他選項只是長得像跳過的旗標時不會被擋，例如訊息就是 n 或就是這個旗標、放在兩個連字號之後、在紀錄裡搜尋這個旗標，或推送的試跑選項。 | S89R1-02, -03: new commands |
| `test_a_write_of_the_hooks_path_by_git_config_is_refused` | 用 git config 寫入、刪除或編輯掛勾位置時被擋下，代理會看到改用讀取的寫法。 | 用 git config 寫入、刪除或編輯掛勾位置時被擋下，只寫設定名稱、沒加讀取選項的寫法也一樣，代理會看到改用讀取的寫法。 | hides the bare read |
| `test_a_read_of_the_hooks_path_runs` | 只讀取掛勾位置或列出設定時不會被擋，改其他設定也不會。 | 用明確的讀取選項讀掛勾位置，或列出設定時不會被擋，改其他設定也不會。 | wider than the test |
| `test_git_is_found_in_every_shape_of_a_command_line` | git 出現在指令列的各種位置都認得出來：cd 之後、串接或管線裡、子殼層、帶路徑或大寫的名稱，以及包在 sh、bash、cmd、eval 或 powershell 的字串裡。 | git 出現在指令列的各種位置都認得出來：切換資料夾之後、串接或管線裡、括號包起來的子指令、帶路徑或大寫的名稱，以及包在另一個殼層要執行的字串裡，包到第八層也一樣。 | terms; depth 8 |
| `test_the_windows_shell_tool_is_read_with_its_own_syntax` | Windows 殼層工具的指令用它自己的語法讀：反引號跳脫、呼叫運算子、引號、區塊、編碼過的指令和停止剖析符號都認得出來。 | Windows 殼層工具的指令照它自己的寫法讀：它特有的跳脫、引號、區塊、呼叫寫法和編碼過的指令都認得出來，夾在裡面的跳過旗標一樣被擋。 | terms |
| `test_quoted_text_heredocs_and_comments_are_not_commands` | 只是文字的內容不會被當成指令：引號裡的字、here-document 的內容、提交訊息裡的字和註解，都不會被擋。 | 只是文字的內容不會被當成指令：引號裡的字、寫在指令裡的多行文字、提交訊息裡的字和註解，都不會被擋，即使裡面有括號。 | term; new case |
| `test_an_input_that_cannot_be_read_is_refused_as_a_fault` | 掛勾的輸入讀不懂時，指令被擋下，代理看到檢查程式無法判斷、所以拒絕。 | 掛勾的輸入讀不懂，或指令一層包一層超過檢查的上限時，指令被擋下，代理看到檢查程式無法判斷、所以拒絕。 | S89R1-04 |
| `test_the_command_is_ascii_and_names_the_program_in_the_plugin_folder` | 新掛勾的指令只有 ASCII 字元，並從插件的資料夾找到檢查程式。 | 新掛勾的指令只用英文字母、數字和標點寫成，並從插件的資料夾找到檢查程式。 | term |
| `test_an_ordinary_command_runs_without_starting_python` | 不含 git 字樣的指令不必啟動 Python 就照常執行，所以電腦沒有 Python 時，一般指令不受影響。 | 在路徑沒有 git 字樣的資料夾裡，不含 git 字樣的指令不必啟動 Python 就照常執行，所以電腦沒有 Python 時，那裡的一般指令不受影響。 | S89R1-01: wider than the test |
| `not_built` 2 | 檢查程式認不出的指令照常執行：執行 git 的腳本或程式、git 的別名、執行時才組出來的指令或資料夾、名稱中間夾了引號或跳脫字元的 git，以及沒列出的殼層或語法。 | 檢查程式認不出的指令照常執行：執行 git 的腳本或程式、git 的別名（包括定義裡帶跳過旗標的別名）、執行時才組出來的指令或資料夾、名稱中間夾了引號或跳脫字元的 git，以及沒列出的殼層或語法。 | S89R1-06 |
| `not_built` 8 | 用替換全域或系統設定檔的環境變數設定掛勾位置，這次不擋；那種設定蓋不過複本自己的掛勾位置。 | 用環境變數換掉全域或系統設定檔，或換掉使用者的主資料夾來設定掛勾位置，這次不擋；複本自己設了掛勾位置時蓋不過它，但掛勾放在 git 預設位置的專案會被這樣跳過。 | S89R1-06 |
| `not_built` 10 | 掛勾的指令是 POSIX 殼層的寫法；主機若用別的殼層啟動它，就算是指令失敗，結果和逾時相同。 | 掛勾的指令是 POSIX 殼層的寫法；主機若用別的殼層啟動它，指令一定失敗：有「失敗就擋下」選項的主機會擋下代理的每一條殼層指令，不只是 git，沒有這個選項的主機則全部照常執行。 | S89R1-01 |
| `not_built` 11 (new) | | 找不到 Python 3.11、找不到檢查程式，或主機沒給插件的資料夾時，代理的 git 指令全被擋；資料夾路徑含 git 字樣時（例如 GitHub），其他指令也全被擋。代理自己解不開，要由使用者裝好 Python、更新或先移除插件。 | S89R1-01: the way out |

### Questions only the owner can answer

None. The question already put on 2026-12-23 (where the skipping refusal applies) is not repeated.

### Residue

- The command's own three lines (no program, no Python, a failed check) carry no way out; S89R1-01 puts it in the reference, the README lines and `not_built` and leaves the command's bytes, which the tests pin, as they are.
- In a fresh clone the refusal tells the agent that the owner runs `git config core.hooksPath .githooks`; item B refuses that command from an agent, so only the owner can run it, as answer 3A says. In a linked worktree on a branch made before the hooks, ticket 88's fix line has the owner run `install` there, which writes and stages four files on that old branch.
- A command with many distinct folders (`git -C dirN commit` many times) runs one `rev-parse` each; past 10 seconds the first host refuses it with `onFailure`, a host without it lets it run.
- The README lines write 掛勾 where README sections 4, 8 and 9 write hook and 掛鉤; the release ticket may align the words.
- `Sandbox` does not remove `CLAUDE_PLUGIN_ROOT` or other host variables from the program's environment; an implementation that found `project_hooks.py` through that variable would pass where a shell sets it.
- The stand-in `project_hooks.py` of ticket 88 runs fewer git commands than the real one; cell MH measures the real one.
- Scratch removed and no process of this run left (final message).

### Files of the fixes

The files under `.worktrees/89-rr-out/RR89-1_new/` equal the bundle's files with the fixes of this section applied:

- `doc/handoffs/2026/workflow-governance/bundle/89-1/data/git-command-guard.md` sha256 `415643f5213cea87fd15d2f12c0264c98cff4e4d36fe9116a962047963d7399e`
- `doc/handoffs/2026/workflow-governance/bundle/89-1/data/hooks-json.new` sha256 `82c5c442c269b811c1855c34f6ea4df96b2d51f7227c242e9395c482b403679b`
- `doc/handoffs/2026/workflow-governance/bundle/89-1/data/hooks-json.old` sha256 `5ac9dbc78f1ca75ae207df0bdd63f0c51041a7f8482e9a77f5f2c5d8fae53e0f`
- `doc/handoffs/2026/workflow-governance/bundle/89-1/data/readme-agent-hook.md` sha256 `dc62ca9aacc0d5b8b3d965b7e7df8487938abaf3a9d6439c19cc7f6217561d7e`
- `doc/handoffs/2026/workflow-governance/bundle/89-1/manifest.json` sha256 `b4b56c8c37ccc3a96c5a3b83584e7884f194f81f0c33c83215ddca2b8a5ab2f1`
- `doc/handoffs/2026/workflow-governance/bundle/89-1/tests/git_command_guard_support.py` sha256 `161d0f2912deaf6ea9e55e2ae6329189f425e65c8dd470af3c6a896fdd4d8520`
- `doc/handoffs/2026/workflow-governance/bundle/89-1/tests/test_git_command_guard_clone.py` sha256 `3387eedb05b8b909da4ace530fdcc6e44dfa8abf3e08fd616063d1012dabb0c3`
- `doc/handoffs/2026/workflow-governance/bundle/89-1/tests/test_git_command_guard_hook_entry.py` sha256 `cfaee54a88bca2802cc7f5608ec9419ea2cf8647004f30b737ebaf5fe09488d3`
- `doc/handoffs/2026/workflow-governance/bundle/89-1/tests/test_git_command_guard_judging.py` sha256 `262b75ad12de0273cc1ec7a4dd374cc9525b084ebcc51a19934732f56bb95e04`

## Revision02: the exact fixes applied (control plane, 2026-12-23)

Under the strict tier the control plane applied the nine fixes of `RR89-1` word for word, and there is no further rule-only round (L-19).

- The files the reviewer left whole under `.worktrees/89-rr-out/RR89-1_new/` were hashed against the digests the section gives and copied in unchanged; six differ from revision01 (the reference, the README lines, the manifest, the helper, the clone test file and the judging test file) and three are the same bytes (the two hook-file texts and the hook-entry test file). None holds a CR byte and each ends in a line break. The control plane read the size of each difference against revision01: the reference changes nineteen lines; the README lines gain one paragraph on what the hook needs and how a user gets out when it cannot run; the judging test file gains nineteen lines (searches that run, a message that is the flag, a here-document that holds a bracket, the bound on nesting); the manifest has new digests, nine sentences replaced, three entries of `not_built` reworded and an eleventh added.
- The reviewer left no whole leaf. The control plane applied the section's eleven leaf edits (01a, 01b, 02, 05a, 05b, 05c, 06, 08a, 08b, 09a, 09b) by a script that takes each old and new text from the section and requires the old text to occur exactly once.
- Then, as the control plane's own part of a new revision: the leaf's rows "Agent Context binding" and "Closure revision" say revision02, the manifest's `ticket.revision` is 2, and the index row says revision02. The manifest's sha256 is now `8ebdfc3ff30bc65bb9b9e99c50164741ee8c4b0123a95609b8e3747491401f22`, with `base` and `branch` still `<AT_DISPATCH>`.
- Checked after the change: the digest of every `tests` and `data` entry is that of its file; each of the five `owner_words` rows occurs once as a first cell in the requirement file and holds its quotation; `lookup` on the leaf and `map --check`. The lint, the red rule at the base and the read-back are run when the base is filled, after ticket 88 is integrated.
- The section's list of what this bundle pins of ticket 88 was compared with ticket 88 revision02 (`e290e600`): none of the pinned sentences changed.
- The reviewer's residue is carried with the ticket's code review.

### What the control plane tells the owner of this review (2026-12-23)

The review's first finding is a cost of failing closed that the draft did not state: where the check cannot run (no Python 3.11, the program missing, a host that does not give the plugin's folder), every git command of an agent is refused, and every shell command in a folder whose path holds the letters of git's name; a host that starts the hook's command with a shell that is not POSIX, and honours the blocking option, refuses every shell command. Revision02 says so in the reference, the README lines and `not_built`, with the way out (install Python, update or remove the plugin). That a missing tool refuses was stated to the owner with the sample of order item 0al and not objected to (its reading, point (5)); the control plane tells the owner what it costs on a machine without Python and puts it in the read-back.

### Token use before the dispatch

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting, revision01 (`D89-1`) | 96 | 27815526 | 227389 | no expectation is recorded for a drafting seat |
| Rule-only review of revision01 (`RR89-1`) | 94 | 24314792 | 181661 | over (110000 output, 23000000 processed): `OVER_OUTPUT`, `OVER_PROCESSED` |

## Revision03: item F, the refusal of a command that copies the project (drafted 2026-12-24)

The owner's instruction of 2026-12-24 (`REQ-20261120-044`, order item 0an): "任何席位下「複製專案」指令時直接被擋下並被導去取固定格" "這個給我加進harness". Ticket 90 builds the fixed slots and no host hook; the refusal before the command runs is this ticket's. Revision02 was never dispatched, so the change is a revision of the same ticket and bundle, not a reopening.

A ticket-drafting seat (run `D89-3`, profile `ticket-review`, effort `high`) wrote the change from a brief of the control plane (not tracked), against `87101ca69a66ce620bc1cb040eab8374fc56c0fc`, in one working copy that the control plane made for it, reading ticket 90's reference at its revision01, before that ticket's rule-only review. The control plane copied seven files in unchanged (the leaf, the manifest, the reference, the kept new hook file, the README lines, the tests' helper and one new test file), then set the leaf's two revision cells and the manifest's `ticket.revision` to 3. Four files of the bundle keep their bytes: the kept old hook file and the three test files of revision02.

### What the control plane checked of the draft

The seven files hold no CR byte and end in a line break; each has the digest the seat reported. Each of the eight entries of `owner_words` names a row that occurs once as a first cell in the requirement file, and its quotation occurs in that row. The digest of each `tests` and `data` entry is that of its file. No file holds a name the repository must not hold. Looked at, not taken from the seat's statement: the seat's working copy printed nothing for `git status --porcelain --ignored` and stood at the commit above; its scratch folder was empty. The control plane did not run the tests or the red rule; the delta review does.

### What the drafting seat reports

- **Item F.** In a project that holds ticket 90's mark (`.worktree-slots.json` at the top of the work tree or of the main worktree; read as a file's existence only), an agent's `git worktree add`, a `git clone` whose source is the project (its top folder, a folder inside it, its git folder, a linked worktree) or the address of one of its remotes, and a recursive copy whose source is a folder that holds a `.git` entry, are refused with one new code, `PROJECT_COPY`, and the fix line of section 8 of ticket 90's reference, byte for byte. A project without the mark is refused nothing by this item.
- **Recognised copy programs**: `cp` with a recursive flag, `rsync`, `robocopy`, `xcopy`, and the copy command of the Windows shell tool with its recursive switch. Not seen: `tar`, `git archive`, `git init` with `git fetch`, a submodule, a script or an alias, a source that is a glob or a variable, an address that is not among the project's remotes.
- **Chosen where no rule decided**: a subfolder as a clone's source is refused; address equality ignores scheme, user, port, case, a trailing `/` and `.git`; `git worktree move` and `repair` run; a copy of the git folder alone runs; a repository of its own inside the project's folder runs.
- **The hook entry changes** in the first step of its command only: an input that holds the words of a copy program now reaches the check program as an input that holds git's name does. So failing closed reaches further: on a machine where the check cannot run, an agent's command that names `cp`, `copy` or `rsync` is refused too.
- **Counts**: 49 cases (12 new, none of revision02 changed), 56 mutations (21 new), 49 sentences, 13 `not_built` entries, 8 `owner_words`.
- **Probes** in the working copy: the base runner's `red`, `49 failed`, `RED VALID`; the 12 new cases passed against a throwaway prototype; each of the 21 new mutations turned its case red; `mypy --strict` clean on five files; `LOOKUP PASS 3`; the lint passes on a copy with base and branch filled.
- **Times** (five runs each, a host that varies between about 0.3 and 0.8 s from run to run): a git command that is not a copy shows no measurable change; a `cp` of one file now starts Python, about 0.2 s more in the median; a refused copy about 0.35 to 0.9 s.
- **Order of dispatch**: after tickets 88 and 90 are both integrated, because the tests run ticket 90's program and pin its section 8.
- These are the seat's statements; the delta review repeats what it needs.

### What rests on ticket 90's draft

The mark's name and place; the sentence on what copying the project is; the fix line and its forward slashes; the names `worktree_slots.py` and `worktree-slots.md` and their folders before and after the release; `make --repo --count`, its staging of the mark and its last line; the slot paths. The leaf's decision 14 lists them. If ticket 90's rule-only review changes any, this revision is corrected before its delta review.

### Open with the owner

Nothing new must be answered before the dispatch. The read-back shows: failing closed now also covers commands that name a copy program; a copy of the git folder alone runs.

### Token use of the drafting of revision03

| Seat | Calls | Processed | Output | Expectation (`ticket-review`) |
| --- | --- | --- | --- | --- |
| `D89-3` | 75 | 18226691 | 164900 | processed 23000000, output 110000: output over |

### Compared with ticket 90 revision02 (control plane, 2026-12-24)

Ticket 90's rule-only review (`RR90-1`) returned `CHANGES_REQUESTED` and its sixteen fixes were applied as ticket 90 revision02. The control plane compared every item of this leaf's decision 14 with the fixed reference `bundle/90-1/data/worktree-slots.md`, by a script that reads the three strings of this bundle's helper (`COPYING_STATEMENT`, `MARK_STATEMENT`, `FIX_SLOTS`) and counts each in the reference: each occurs exactly once. The mark's name, the program's name, the usage line of `make`, its line `MARK .worktree-slots.json count=`, its last line `SLOTS MADE`, the refusal when `.worktrees/` is not ignored, "both with forward slashes" and the sentence "So `make` is not refused by that guard." each occur once. So no byte that this revision pins changed. What changed in the reference's section 8 is one citation in the sentence before that one, which this bundle does not pin. Decision 14 still calls ticket 90 "revision01 ... before its rule-only review" and cites a line number of ticket 90's leaf, which the fifteen leaf edits may have moved: both are put to the delta review.
