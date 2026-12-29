# Ticket 93 — rule-only review before dispatch

Ticket: `modules/tickets/workflow-governance/93-baseline-and-mark-of-the-last-good-version.md`, with its bundle `doc/handoffs/2026/workflow-governance/bundle/93-1/`. Process tier: strict. A rule-only review is outside the `CodeReview.md` §5 count. Under the strict tier, the next revision applies the reviewer's exact fixes, and there is no third round (L-19).

## Revision01: the draft and bundle `93-1` (2026-12-29)

Ticket 93 is the first of three tickets on the owner's answer of 2026-12-29 (`REQ-20261120-044`, order item 0aq, "都A"): pin what works before fixing what is broken. A project lists its own rows, a command and what it must print for each path a user takes; a row counts as baseline only after the owner has confirmed it; only the owner's own command sets or moves the mark of the last good version.

A ticket-drafting seat (run `D93-1`, profile `ticket-review`, effort `high`) wrote revision01 of the leaf and bundle `93-1` from a brief of the control plane (not tracked), against `f95b36fbadc31bbf47d58737f3441cbb6a6433eb`, in one working copy that the control plane made for it. The control plane copied the six files in unchanged: the leaf, the manifest (sha256 `234a9c5babb5e76cbdfa3fbe709856dc3fd0648f348518c15560ecb774f5c4ea`, `base` and `branch` `<AT_DISPATCH>`), the reference `baseline.md`, the tests' helper and two test files.

### What the control plane checked of the draft

The six files hold no CR byte and end in a line break, and none stood in the checkout before. Each of the three entries of `owner_words` names a row that occurs once as a first cell in the requirement file, and its quotation occurs in that row. The digest of each `tests` and `data` entry is that of its file. No file holds a name the repository must not hold. Looked at, not taken from the seat's statement: the seat's working copy printed nothing for `git status --porcelain --ignored` and stood at the commit above; its scratch folder was empty. The control plane did not run the acceptance tests or the red rule; the rule-only review does.

### What the drafting seat reports

- **The cut.** One new ticket and one closure: the program `baseline.py` with `build`, `check`, `mark`, `gate` and `guard`. Calling `gate` and `guard` from git's own hook, and copying the program into the project, change ticket 88's hook and its `install` command, so the binding is a reopening of ticket 88 after this ticket; refusing an agent's command before it runs is a change of ticket 89. Order: ticket 88 as it stands, this ticket, the reopening of ticket 88, the change of ticket 89, the release.
- **The baseline's file**: `doc/baseline.json` of the project; a row has an id that is never reused, a command (no shell), the most seconds, and its expected exit and whole lines with a digest, which only `build` writes. `build` runs every row twice and refuses a row whose output changes from run to run; the only rewrite is the path of the project's top.
- **`check`** runs every row in the work tree and prints, for each row that differs, the row, the expected exit and lines, and what came.
- **The mark**: an annotated tag `last-good/<n>`, a new number for each good version, never moved; `mark` first runs every row at a clean `HEAD`; its message holds the baseline's digest. It does not push.
- **The owner's own command**: the program reads the variable that the first host sets in an agent's shell (order item 0am); in such a shell it refuses `build`, `mark`, a commit that changes the baseline's file, and a change of a mark. An agent can still unset the variable, use a wrapper, or write the files by hand; what then still catches it is the rule that the baseline's file stands alone in its commit (in CI too), the digests, CI running every row, and the mark on the first line of `check`. A complete forgery is not detectable; the second host is not measured.
- **The gate**: at every commit, the file's form, that the baseline's file is alone and not from an agent's shell, the digests and the mark; the rows are run at the commit only when their declared seconds add up to at most five and the work tree equals the commit; otherwise `--all-rows` runs them at the push, in CI, before the integration and on demand. A project that has turned it on and has no mark has every commit refused, except a commit of the baseline's file alone.
- **Turned on** by the file itself; a project without it is told nothing.
- **Probes** in the working copy: the base runner's `red`, `36 failed`, `RED VALID`; with a throwaway prototype `36 passed`; seven of the 30 mutations applied and each turned its case red; `mypy --strict` clean; `LOOKUP PASS 3` (tickets 18, 65 and 66); the lint passes once base and branch are filled in a copy. Cost of the prototype on this host: the gate with the rows deferred about 0.75 s at the median, the start of Python about 48 ms.
- These are the seat's statements; the rule-only review repeats what it needs.

### Choices of the drafting seat where no rule decided

The file's place; the tag's form with a new number for each version; the limit of five seconds at a commit; that every commit is refused while there is no mark; that a baseline commit which a remote-tracking ref already holds passes in an agent's shell; one field of seconds per row; that no rows are run in a copy of a commit.

### Open with the owner

Nothing must be answered before the dispatch. The read-back shows the four choices whose change would change pinned bytes: the five seconds, the refusal of every commit without a mark, the file's place, the tag's form.

### Token use of the drafting

| Seat | Calls | Processed | Output | Expectation (`ticket-review`) |
| --- | --- | --- | --- | --- |
| `D93-1` | 78 | 19613383 | 170124 | processed 23000000, output 110000: output over |
