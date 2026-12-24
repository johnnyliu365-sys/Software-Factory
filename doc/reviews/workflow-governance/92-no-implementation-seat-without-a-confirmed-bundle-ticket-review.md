# Ticket 92 — rule-only review before dispatch

Ticket: `modules/tickets/workflow-governance/92-no-implementation-seat-without-a-confirmed-bundle.md`, with its bundle `doc/handoffs/2026/workflow-governance/bundle/92-1/`. Process tier: strict. A rule-only review is outside the `CodeReview.md` §5 count. Under the strict tier, the next revision applies the reviewer's exact fixes, and there is no third round (L-19).

## Revision01: the draft and bundle `92-1` (2026-12-24)

Ticket 92 joins the hook work on the owner's answer of 2026-12-24 (`REQ-20261120-044`, order item 0ap, part 3 of the sample: "沒有你確認過的規格包就不能派工"; "四項都A"): the plugin's hook before a subagent is started refuses the start of an implementation seat that names no bundle the owner confirmed.

Before the draft the control plane measured the first host's hook before a tool call for the tool that starts a subagent (order item 0ap (5)): it fires with the tool name `Agent` and the whole instruction in `prompt`; an exit 2 refuses the start and the agent reads the hook's lines; the blocking option refuses when the hook cannot start; a subagent's own start and a start in the background are seen.

A ticket-drafting seat (run `D92-1`, profile `ticket-review`, effort `high`) wrote revision01 of the leaf and bundle `92-1` from a brief of the control plane (not tracked), against `6e9136d058472e16a8e135d4176a4f876871a007`, in one working copy that the control plane made for it. The control plane copied the nine files in unchanged: the leaf, the manifest (sha256 `93d93294ed87d980393e21847f924b53f272030a6a702ceff7d5d004ae6d186b`, `base` and `branch` `<AT_DISPATCH>`), the reference `subagent-start-guard.md`, the kept edit of the hook file (old and new), the README lines, the tests' helper and two test files.

### What the control plane checked of the draft

The nine files hold no CR byte and end in a line break, and none stood in the checkout before. Each of the three entries of `owner_words` names a row that occurs once as a first cell in the requirement file, and its quotation occurs in that row. The digest of each `tests` and `data` entry is that of its file. No file holds a name the repository must not hold. Looked at, not taken from the seat's statement: the seat's working copy printed nothing for `git status --porcelain --ignored` and stood at the commit above; its scratch folder was empty. The control plane did not run the acceptance tests or the red rule; the rule-only review does.

### What the drafting seat reports

- **The shape.** A new ticket: no leaf declares a feature for a check of a subagent's start. Its kept edit of the hook file stands on ticket 89's (its old text is ticket 89's new text, and a test pins that), so it is dispatched after ticket 89 is integrated and one release applies both.
- **What is judged.** In a project that holds a spec bundle (the mark is the bundle itself: a `manifest.json` at the bundle place, in the work tree's top or the main worktree, found without a git process), every start of a subagent counts as an implementation dispatch unless its first line is exactly `seat_kind: "<kind>"` with one of four kinds (`ticket-drafting`, `review`, `decision-support`, `search`). The type of the subagent is not read.
- **An implementation dispatch** must be the fixed seat instruction, with exactly one `manifest:` line and one `manifest_sha256:` line; the manifest must stand at the bundle place and have that digest; the confirmation record is judged by the bundle runner's own function, and its line is the finding word for word. A paragraph of free text is refused `NO_BUNDLE`.
- **A start made by a subagent** is refused in such a project, whatever it says (`NESTED_START`).
- **Failing closed** as ticket 89 has it: the blocking option and the command's own wrapper, a time limit of 10 seconds. Where the check cannot run, no subagent of any kind is started, in any folder.
- **Probes** in the working copy: the base runner's `red`, `24 failed`, `RED VALID`; with a throwaway prototype `24 passed`; each of the 24 mutations turned its case red; `mypy --strict` clean on four files; `LOOKUP PASS 3` (tickets 18, 65 and 66); the lint passes once base and branch are filled in a copy.
- **Times on this host** through the hook's command: 0.64 to 0.93 s for a refused paragraph, about 0.7 s for a confirmed instruction, about 0.65 s for a declared review; the program alone 53 to 95 ms.
- **The way round that stays open:** a start that declares a kind and asks for code; a control seat that writes the code itself; what a started seat does. `not_built` says so.
- These are the seat's statements; the rule-only review repeats what it needs.

### Choices of the drafting seat where no rule decided

Every start by a subagent is refused, not only a nested implementation dispatch; the list of four kinds, on the first line, quoted and case exact; no exemption by the subagent's type; the mark is the bundle itself; a relative manifest path is resolved against the work tree's top only; the tool name `Task` is kept in the matcher although it was not measured.

### What rests on the brief or on ticket 89's bundle

On the brief: the matcher, the key list of the hook's input, the place of the blocking option, the hook's environment and its start through a POSIX shell. On ticket 89's bundle: the command's search for Python and its wrapper, the release steps, the step of the SOP for the second host and that host's trust behaviour.

### Open with the owner

Nothing must be answered before the dispatch. The read-back shows the defaults whose change would change pinned bytes: a subagent may start no agent in a project with bundles; the four kinds and the form of their line; no exemption by the subagent's type; the mark is the bundle itself; after the release every start of a seat in this repository carries its kind or its bundle.

### Token use of the drafting

| Seat | Calls | Processed | Output | Expectation (`ticket-review`) |
| --- | --- | --- | --- | --- |
| `D92-1` | 70 | 16778730 | 126305 | processed 23000000, output 110000: output over |
