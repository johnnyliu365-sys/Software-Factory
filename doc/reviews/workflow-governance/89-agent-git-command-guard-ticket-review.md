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

### Token use before the dispatch, so far

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting, revision01 (`D89-1`) | 96 | 27815526 | 227389 | no expectation is recorded for a drafting seat |
