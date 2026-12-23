# Ticket 88 — rule-only review before dispatch

Ticket: `modules/tickets/workflow-governance/88-commit-gate-of-a-target-project.md`, with its bundle `doc/handoffs/2026/workflow-governance/bundle/88-1/`. Process tier: strict. A rule-only review is outside the `CodeReview.md` §5 count. Under the strict tier, the next revision applies the reviewer's exact fixes, and there is no third round (L-19).

## Revision01: the draft and bundle `88-1` (2026-12-23)

Ticket 88 is the first ticket of the hook work (`REQ-20261120-044`, order item 0ak: "把掛勾補進工廠", "不然任何代理都不會遵守規則", "12345都做"; order item 0al: "4項都A"; order item 0am: "A，已登入"). It is the git layer: in a target project, one command of the project's owner turns on a git hook that refuses a commit whose ticket index and ticket leaves disagree. The hooks of the agent hosts are ticket 89, drafted beside it after the measurement of order item 0am.

Before the draft the control plane measured git's own hooks on this host (order item 0am): `--no-verify` skips `pre-commit` and does not skip `reference-transaction`; a changed hooks path skips every hook; a push with `--no-verify` is stopped by no hook on the machine. The owner then answered where the commit check binds: "A" (where `--no-verify` does not skip it).

A ticket-drafting seat (run `D88-1`, profile `ticket-review`, effort `high`) wrote revision01 of the leaf and bundle `88-1` from a brief of the control plane (`.worktrees/88-draft-out/D88-1_BRIEF.md`, not tracked), against `50d0696d1d52d2622d67a6b47b63dcc65c721e00`. The same seat, resumed as `D88-2`, made three changes the control plane asked for before any review: a kept edit of the shipped ticket index template (the seat's own question 1, option A, as the control plane's default before the owner's answer), the owner's words of order item 0am, and a limit for the time of a commit that rests on a measured prototype with batched reads. The control plane copied the fourteen files in unchanged: the leaf, the manifest (sha256 `10e2ce94e34eb105b704bbb5c7eb559d4565a266d1c38a12b5b47835512ff93d`, `base` and `branch` still `<AT_DISPATCH>`; 9 cells, no edits, 28 mutations, 54 sentences, 10 not-built entries, 6 owner_words), four test files (a helper and three acceptance files, 54 cases) and eight data files (the reference `project-hooks.md`, the hook file `reference-transaction`, and three kept edits for the next release, each as old and new text). The leaf's 狀態 is `PLANNED`. Before each seat was started the control plane looked up the provider's current models (order item 0x, 2026-12-23): unchanged from 2026-12-22, a newer model in the seat's tier is listed, nothing changed, and the question stays open with the owner.

### What the control plane checked of the draft

The fourteen files hold no CR byte and end in a line break, and none stood in the checkout before. Each of the six entries of `owner_words` names a row that occurs once as a first cell in the requirement file, and its quotation occurs in that row. The digest of each `tests` and `data` entry is that of its file. No file holds a name the repository must not hold. The seat's scratch directory is empty and the checkout was clean when it returned. The control plane did not run the acceptance tests or the red rule; the rule-only review does.

### What the drafting seat reports

- **The shape.** Ticket 88 is new: no leaf declares a feature of an index pin, a commit check or a hook command. Revision01 holds five things: a pin that can be true inside one commit, the check at a commit, its binding at git's own hook, the command that turns it on and says whether it is on, and the same check for CI. The push side of a target project and the protected branches are a second closure at another event and are described as a reopening of ticket 88 after it is integrated. Order item 0n placed the turn-on command with the reopened ticket 84; ticket 88 now builds it, and the reopened ticket 84 keeps the check for an evidence record and the shapes of T22 (5).
- **The pin.** A row whose revision cell holds `same-commit` pins, in its digest cell, the sha256 of the leaf as it stands in the same content as the index: the staged content, or a tree given with `--tree`. Rows of the existing kind are read and judged as before; this repository's own indexes do not change kind.
- **The check.** Bound at `reference-transaction`. It judges a line that moves a branch to a new commit and checks the tree of that commit; every other line returns without starting Python. A refusal prints `COMMIT REFUSED (<k>)`, one line per row with the code, the index file and the row, and the command that fixes it. No `pre-commit` hook stands beside it. git older than 2.29.0 is refused by the command.
- **The command.** `install` writes four files into `.githooks/` of the project (the hook, a copy of the pin script, a `.gitattributes` that keeps LF, and a manifest with a digest per file and the version they came from), stages them, sets the hooks path of that clone, and commits nothing. It refuses in seven named cases, among them a project that has hooks or a hooks path of its own. `status` ends in `HOOKS ON` or `HOOKS OFF`.
- **The rule texts.** `Workflow.md` and `AGENTS.md` forbid copying the plugin's content into a target project. The command's copy is the project's own file, so the bundle holds two kept edits that add this one exception; they wait for the release.
- **Where the files wait.** Under `doc/handoffs/2026/workflow-governance/release-edits/88/`, as ticket 87's do; nothing published changes.
- **Probes** in a disposable clone: the base runner's `red`, `54 failed`, `RED VALID`; with a throwaway prototype `54 passed`, the 97 existing tests of the pin script passed against the new script, nine of the 28 mutations were applied and each turned its case red; `mypy --strict` clean on the four test files; `LOOKUP PASS 3` (candidates: tickets 18, 65 and 66, each through `tests/`); the lint passes once base and branch are filled in a copy.
- **Times on this host** (30-row index, git 2.54.0.windows.1): a commit without the hook, median 104 ms; with a hook that only exits 0, median 301 ms; with the hook and a check that uses four git processes, medians 1040 and 1257 ms; with the first prototype, which started one git process per leaf, 1241 to 2280 ms. `git checkout -b` 1163 to 2036 ms, `git checkout` of a branch 309 to 824 ms, `git tag` 128 to 140 ms, `git stash` 949 to 2844 ms. git calls the hook seven times in one commit. The leaf's limit is 1500 ms as the median of five commits, measured by hand (cell MH).
- These are the seat's statements; the rule-only review repeats what it needs.

### Choices of the drafting seat where no rule decided

That the fix line names `.githooks/index_pins.py`; that `row <n>` is the line number in the index file; that `COMMIT REFUSED` comes first; that the command stages the four files; that the kept edits are in Chinese; that the leaf names the variable that marks a shell of the first host (decision 7), which is close to a provider's name.

### What rests on the brief and not on the owner's words

"Smallest ticket" and "nothing else", which set the cut; that the host hooks are the next ticket; that the release follows the hook tickets; that the push side and the protected branches belong to the package, with the default list `main` and `master` (order item 0al (5) records them as stated and not objected to); the control plane's measured rows.

### Open with the owner

The owner chose A (order item 0am) after being told that a commit takes about 0.3 to 0.8 s with the hook; that figure was a hook that only started Python. The measured figure with the check is about 1.0 to 1.3 s. The control plane told the owner on 2026-12-23 and puts the binding again in the read-back.

Five choices of the draft were put to the owner on 2026-12-23, each with the draft's option as the control plane's recommendation: (1) the shipped index template gains the pin columns (drafted: yes; without it the check refuses nothing in a new project); (2) the index files are found at the fixed place only; (3) the fix line names the `.githooks/` path; (4) the command stages the files; (5) the two kept edits of the rule texts. No answer yet. Answers that differ from the draft change bytes that the tests pin for (2), (3) and (4), and manifest bytes only for (1) and (5).

### Token use before the dispatch, so far

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting, revision01 (`D88-1`) | 101 | 28482073 | 190297 | no expectation is recorded for a drafting seat |
| Drafting, the three changes (`D88-2`, the same seat resumed) | 19 | 8704600 | 24666 | no expectation is recorded for a drafting seat |
