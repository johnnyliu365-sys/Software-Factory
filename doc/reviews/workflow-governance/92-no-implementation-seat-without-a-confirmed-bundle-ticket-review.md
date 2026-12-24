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

## Revision01 (commit `b959ab12`), independent `ticket-review` seat

**Verdict: `CHANGES_REQUESTED`.** Two findings are medium and six are low. Each has an exact fix below. With all of them applied in my working copy, the lint passes, the base runner's `red` is valid, my prototype passes all 24 cases, and mypy is clean (`RR92-1_fixed.txt`).

Run id `RR92-1`, profile `ticket-review`, effort `high`. Working copy `.worktrees/slot-02`, detached at `05aeb93463161fd8dc3aebd5afbdda6c40f7564e`. Python 3.11.9 of the venv, pytest 9.1.1, mypy 2.3.0, Git Bash. Captures are in `.worktrees/92-rr-out/`, each named `RR92-1_<name>.txt`. I started no agent and no session of a host, and asked the owner nothing.

### Found correct

- **The leaf's form.** I checked the leaf against `modules/tickets/TEMPLATE.md` field by field. Every row of the table is present and filled. The `johnny-boundary` block parses, and so do the two ownership blocks. The process tier is the first line of 使用者拍板與可觀察結果. The role list, the N/A reason, the four TDD groups, the six defect rows, the completion section and the SOP are all there. The 狀態 row is `PLANNED` and carries no digest, which is right for a ticket that has never been dispatched. One row cites a section that does not exist (S92R1-08).
- **The manifest's form.** With `base` filled with the commit above and `branch` with `cp/wave3-92-subagent-guard`, the lint printed `LINT PASS`. With `--ticket` it printed only `STATE_DIGEST`, as it does for every leaf before its dispatch. The committed draft printed `BAD_VALUE base` and `BAD_VALUE branch` and nothing else (`RR92-1_lint.txt`).
- **The owner's words.** All three `owner_words` quotations appear verbatim in the rows they name. The row on line 242 of `REQ-20261120-044.md` holds 把掛勾補進工廠 and 不然任何代理都不會遵守規則, and the row on line 247 holds 四項都A. Each row's first cell is the manifest's `row` byte for byte.
- **The digests.** The sha256 of every `tests` and `data` file matches the manifest. The manifest's own sha256 is `93d93294…186b`, as the brief says. No file of the bundle holds a CR byte.
- **The kept old text.** `data/hooks-json.old` is byte for byte the `data/hooks-json.new` of bundle `89-1`, revision04 (both `02bb8ad8…1709`).
- **Ownership and the cut** (`RR92-1_ownership.txt`). `lookup` printed `CANDIDATE` for tickets 18, 65 and 66 and then `LOOKUP PASS 3`, and `map --check` printed `MAP OK 285`. The new ticket follows `ticket-ownership.md` line 3, because no leaf owns either feature. It shares no path entry with ticket 89. The kept edit stands on ticket 89's new text, and `ticket-decomposition.md` allows that with an explicit integration order. Decisions 1 and 12 give that order: dispatch only after ticket 89 is `INTEGRATED`, and revise this bundle before the read-back if ticket 89's text changes. For the release, both edits go together, and ticket 89's must be applied first. This ticket can never be released without ticket 89. The release paragraph does have a gap (S92R1-07).
- **Red at the base.** The base runner's `red` ran on the filled copy and printed `RED VALID`: 24 cases, `24 failed`, each failing with `AssertionError: the file does not exist` (`RR92-1_red.txt`).
- **The sentences.** I read each of the 24 sentences against its test. Each says what its case shows. None claims more than its case, except the nested-start sentence, which S92R1-02 replaces.
- **The 24 mutations.** I applied all 24 to my prototype or to the kept data files, and each turned its named case red (`RR92-1_mutations.txt`). M16 can be written only for one way of importing the runner (S92R1-06).
- **Time.** On this host, a start judged through the hook's command takes about 0.2 to 0.35 s at the median. The worst single run was 3.4 s, in one attempt while the host was busy. This is far below the 10 s limit and the leaf's 3000 ms limit (`RR92-1_time.txt`).
- **This repository after the release.** Decision 8 holds. The control plane's dispatch files already start with the seat instruction's first line and name the manifest relative to the checkout (`JAS-86-2.yaml`, lines 1, 7 and 8). The records stand beside the bundles. Every hand check of this ticket and of the package can still be done: MH is a run of the hook's command through Git Bash, not a start of a subagent, and the owner's SOP checks run in sessions of their own. The control plane's own drafting, review, decision-support and search starts each need their kind line on the first line, as the leaf says.

### Form, ownership and red (`RR92-1_lint.txt`, `RR92-1_ownership.txt`, `RR92-1_red.txt`)

The lint, the lookup, `map --check` and `red` are summarized above. `red` made its own clone, `RR92-1-red`, in my scratch and removed it again.

### My prototype from the reference alone (`RR92-1_prototype_v1.txt`)

I wrote the check program from the reference before I read the two test files. I had read the helper, which holds only the reference's fixed lines. The first version passed all 24 cases. So every choice below is one the tests leave open, and each is a place where two seats could build different programs:

1. Whether `<ticket-id>-<n>` must hold a hyphen. I took any name (S92R1-04).
2. Whether the `gitdir:` line loses its trailing CR and spaces, and how `commondir` is joined. `../..` gives the last segment `..` unless the path is normalized (S92R1-05). The tests do pin normalization, because the slot case fails without it, but they do not pin which kind.
3. How the runner is imported. I first used `importlib.util.spec_from_file_location`. Under that design, M16's wording ("put before the program's own folder on the import path") names nothing (S92R1-06).
4. Whether a runner with no `confirmation_line`, or one that exits while it is imported, is `RUNNER_MISSING` or `UNEXPECTED`. The tests pin only a deleted runner and `raise SystemExit(0)` (S92R1-06).
5. The `<detail>` of `INPUT_UNREADABLE` and `RUNNER_MISSING`. It is free text, and the tests read only the prefix. This is harmless and is not a finding.
6. Whether section 2's input checks come before the mark, so that an unreadable input is refused in a folder outside any project. Section 2 says they do, and a test pins it. The leaf's bullet says the opposite (S92R1-03).

### The attacks (`RR92-1_probes.txt`), probes of my prototype

- **The way round.** Each of these goes ahead with no confirmed bundle for the work asked:
  - A kind line followed by a request for code (A1).
  - A kind line followed by the whole seat instruction of an unconfirmed bundle (A2).
  - The seat instruction's first line, then a free paragraph, then the two manifest lines of any confirmed bundle of the project, of another ticket (A3). In this repository, bundles `83-2` to `86-2` already have records, so every control seat has one at hand. `not_built` does not say this, and the reference's section 5 says the instruction must be "the seat instruction" (S92R1-01).

  These are refused, always in the safe direction (`NO_BUNDLE`): a byte-order mark before either line; single quotes, typographic quotes, a tab, CR-only line ends, a different case, or a trailing space in the kind line.

  For manifest paths:
  - Refused as `MANIFEST_OUTSIDE`: a manifest of another project, given absolute or through `..`; a junction that points to another project's bundle folder; the Git Bash form `/c/...` of an absolute path. The last is refused because Python 3.11 reads it as rooted on the current drive. That is safe, but the fix line does not explain it.
  - Accepted: a path through `..` that comes back into the project, and a path in upper case.

  A record that the control seat writes itself goes ahead (A7), even uncommitted and naming a `source` that does not exist. What a record proves is only this: a regular file of the record's form stands beside the bundle and names the manifest's digest. It does not prove that the owner saw the read-back or answered it. It does not prove that the record was committed, that `source` exists, or that the row or the quote is in it. `spec_bundle_readback.py record` checks the source and the row when it writes, but neither `check` nor this hook reads them again. Reference section 9 and `not_built` say this. It is not a finding.
- **False refusals.**
  - A search or planner of the host, started without the kind line, is refused with the three lines (B1). The fix line holds the exact form `seat_kind: "<kind>"` and the four kinds, so one retry repairs the call. The line leads with "write the ticket's spec bundle", but that is the right first step for the miss the owner wants stopped. Meanwhile the user sees one refused tool call carrying the hook's three lines, once per session per model that has not seen the line. The same happens to a host feature or a skill that starts subagents.
  - A project that holds one old bundle and no longer uses the factory is judged on every start, as long as the plugin is installed.
  - A folder inside the project that is not a work tree is judged as the project (B3, as decision 4 says). My own probe folders under `.worktrees/92-rr-scratch/` were judged as this checkout.
  - A session in a parent folder of several projects is not judged (B4), as `not_built` says.
- **A subagent may start no agent.** `AGENTS.md` P0 says that the reviewer is the only orchestrator and that an implementation owner controls no agent. `implementation-authority.md` and the runbook's same-lifetime lane have the reviewer dispatch the owner directly. The hook refuses every start a subagent makes (C1, a search and a review). That refuses a reviewer that is a subagent, a review seat that fans out, and a skill that runs in a subagent and starts agents. Part 3 does not need the rule, because a nested start is seen and judged like any other (order item 0ap (5) (e)). The owner did not ask for it either (S92R1-02).
- **The mark.**
  - A plain clone is judged by its own `.git` folder.
  - A linked worktree and a slot are judged as their main worktree (`gitdir:` and `commondir` `../..`, read from this host's `slot-02`).
  - A submodule is judged as itself, so its superproject's bundles are not seen (D1).
  - A worktree of a bare repository is judged as itself, because the common folder's last segment is not `.git` (D2).
  - A `.git` file that points nowhere, or an empty `.git` folder, makes its folder a top of its own, even inside a project. That folder is then not judged (D3), which is a way round of the folder kind; see Residue.
  - This host refused my write of a file named `.git`, so the CR LF `.git` probe (D4) did not run.
  - For a start in an unrelated folder, the program reads no file. It makes two `stat` calls per folder level (four levels from the Desktop) and then exits.
- **Parsing.**
  - Manifest lines count inside a fenced block (E1) and after a long text (E3).
  - The instruction given twice is `MANIFEST_NOT_NAMED 2 manifest lines` (E2).
  - Two spaces after `manifest:`, and quotes other than `"`, are refused. An indented line is not counted.
  - CR LF line ends go ahead (the test).
  - A 5 MB instruction through the hook's command took 1370 ms (E7).
  - An input whose `tool_input` holds no `prompt` is `CHECK_FAULT INPUT_UNREADABLE` in every folder, the one outside any project included (B5, E8; S92R1-03).
- **The import of the runner.**
  - The program runs only the plugin's runner. A planted `spec_bundle_runner.py`, `sitecustomize.py` or `git` in the project never runs (the test).
  - A runner with no `confirmation_line` is `RUNNER_MISSING` in my reading (F1).
  - A runner whose function takes other arguments is `UNEXPECTED TypeError` (F2).
  - A runner that exits 1 while it is imported is `RUNNER_MISSING` (F3).
  - Each of these refuses.
  - Importing the runner adds about 15 to 20 ms (the program alone: 73 ms for a confirmed instruction, 55 ms otherwise).
- **Failing closed.** Without Python 3.11, without the program, without the plugin's folder, or with an input the program cannot read, every subagent of every kind is refused in every folder. Reference section 7 item 6, README paragraph 3 and `not_built` say so for the first three, with the way out (install Python, update the plugin, or remove it with README section 3 or 4). They do not say it for the fourth (S92R1-03). On a time-out, `onFailure` refuses, and a host without that option lets the start go ahead silently (said). The command's own lines name neither the plugin nor the way out (Residue).
- **The hook file.** The second `PreToolUse` entry follows ticket 89's, which is left unchanged, and its matcher is `Agent|Task`. Decision 7 names ticket 82's `EXPECTED_HOOKS` and ticket 89's `hook_command`. It does not name ticket 89's two cases that pin the hook file, or this ticket's `HOOKS_OLD`, `HOOKS_NEW` and `HOOKS_89_NEW`, which every case asserts through `require_release_files` and which the release deletes (S92R1-07).

### Mutations (`RR92-1_mutations.txt`)

I applied all 24 mutations, at least ten as the brief requires, to my prototype or to the kept data files. Each turned its named case red, and each file was restored and checked by sha256 afterwards. M16 needed care:
- With the runner loaded by file location, M16 cannot be written.
- A first patch that put `cwd` on the path before the loader was `NOT_RED`, because the loader then put its own folder in front again.
- Only the patch that puts `cwd` in front at the moment of the import is red.

Under the fixed rules, the replaced M11 is red, and so are the other 23 (`RR92-1_fixed.txt`).

### Time (`RR92-1_time.txt`), five runs each, through the hook's command in Git Bash, milliseconds

| Start | stub `py` (venv), round 1 | round 2 | the host's own `py -3`, round 1 | round 2 |
| --- | --- | --- | --- | --- |
| a refused paragraph | 229 653 236 352 839 (median 352) | 236 223 649 237 235 (236) | 223 634 240 225 221 (225) | 224 632 221 221 221 (221) |
| a confirmed instruction | 378 267 741 266 269 (269) | 663 269 252 689 252 (269) | 672 235 235 237 662 (237) | 665 253 238 237 669 (253) |
| a declared kind | 708 237 222 665 238 (238) | 238 659 234 236 663 (238) | 219 221 222 648 222 (222) | 221 219 221 646 220 (221) |
| a folder outside any project | 222 670 220 222 659 (222) | 220 234 645 219 234 (234) | 220 221 646 217 221 (221) | 220 220 647 224 223 (223) |

An earlier attempt of the same script, a few minutes before, ran while the host was busy. It gave medians of 1726 ms (refused paragraph) and 1589 ms (confirmed instruction), with a worst run of 3362 ms. The program alone runs in 55 to 75 ms, and about 0.5 s on its first run.

### The owner's words

The ticket gives what part 3 says: a host hook refuses an implementation seat whose instruction names no bundle with a confirmation record.

- **What the drafter added that part 3 does not ask for, but needs.** The hook cannot know which seat writes code (order item 0ap (5) names that as a design matter). So every start in a project with a bundle counts as an implementation dispatch unless its first line declares one of four kinds.
- **What the drafter added that the owner did not ask for.** The refusal of every start that a subagent makes (`NESTED_START`). S92R1-02 removes it.

What the owner pays:
- Every start of a subagent, in every folder, starts Python: about 0.2 to 0.35 s at the median on this host, up to 1.7 s at the median and 3.4 s at worst when the host is busy.
- Every start in a project with a bundle that is not an implementation dispatch carries the line `seat_kind: "<kind>"`. A model or a host feature that does not know the line has one refused call, then repairs it.
- Where the check cannot run, no subagent starts anywhere until the user installs Python, updates the plugin or removes it. That covers no Python 3.11, no program, no plugin folder, or an input the program cannot read.
- In this repository, every start by the control plane needs its kind line or the seat instruction.

What is still not stopped:
- A kind line followed by a request for code.
- The seat instruction's first line with any confirmed bundle of the project, followed by other work.
- A record that the control seat writes without the owner. The hook stops a forgotten read-back, not a forged one.
- A control seat that writes the code itself.
- A start whose folder is outside the project, or in a folder of the project that has a `.git` of its own.
- A project before its first bundle.
- The second host, which is not measured.
- A host or version without `onFailure`, on a time-out.
- A person, or a script that starts a host.

### Findings

| Id | Severity | Drift | Location | Finding |
| --- | --- | --- | --- | --- |
| S92R1-01 | medium | (a) | reference section 5 lead and section 9; `not_built`; leaf decision 2 | The check reads only the first line and the two manifest lines, but section 5 says the instruction must be "the seat instruction". Any confirmed bundle of the project, of any ticket, names a dispatch that asks for other work, and nothing says so. |
| S92R1-02 | medium | (c) | reference section 4 item 1 and section 6; test `test_a_start_made_by_a_subagent_is_refused_whatever_its_kind`; M11; its sentence; README; leaf item C, decisions 2 and 8, a bullet | `NESTED_START` refuses every start by a subagent. This is stricter than `AGENTS.md` P0, which lets the reviewer orchestrate, and than the same-lifetime lane of `implementation-authority.md`. Part 3 does not need it, because nested starts are seen and judged anyway, and the owner did not ask for it. It stops a fanning review and a skill run in a subagent. |
| S92R1-03 | low | (a) | leaf bullets "refused nothing" and "Where the check cannot run"; reference section 7 item 6; README paragraph 3; `not_built` | An input the program cannot read is refused in every folder, which the test pins in a plain folder. The leaf says a folder outside any project is refused nothing, and the lists of what blocks every subagent leave this case out. |
| S92R1-04 | low | (b) | reference section 3 item 3 | "each `<...>` one folder of any name" can be read as requiring a hyphen in `<ticket-id>-<n>` or not. |
| S92R1-05 | low | (b) | reference section 3 item 2 | The `gitdir:` path's trailing white space, and the normalization of the `commondir` join, are not stated. Without normalization the last segment of `../..` is `..`. |
| S92R1-06 | low | (b) | reference section 5 item 5; M16 | How the runner is imported is not fixed, and M16 is possible only for the `sys.path` form. Whether a runner without `confirmation_line` is `RUNNER_MISSING` or `UNEXPECTED` is not said. |
| S92R1-07 | low | (b) | leaf decision 7 | The release paragraph omits ticket 89's two cases that read its kept hook files. It also omits that this ticket's `HOOKS_OLD`, `HOOKS_NEW` and `HOOKS_89_NEW` name files the release deletes, so that every case fails in `Sandbox` after the release as written. |
| S92R1-08 | low | (c) | leaf row 實作語言 | It cites "CONTEXT.md Implementation language", which does not exist. The only such fact there is the line on `CONTROL_PYTHON`. |

#### S92R1-01

The fix states plainly what is read, adds the second way round to reference section 9, adds an entry to `not_built`, and corrects decision 2 and the count in decision 10. It changes no test and no exit.

Reference `data/subagent-start-guard.md`: the lead of section 5 now says "the first line of its instruction is the first line of the seat instruction" and "The rest of the instruction is not read …". Section 9 gains the bullet **A way round with any confirmed bundle.** The whole fixed file is under `RR92-1_new/`. In `not_built`, a new second entry: 控制面也可以照固定第一行，指名專案裡任何一份已確認的規格包（不論是哪張票、多舊），再在指示裡要求別的工作；這個掛勾只看第一行和指名規格包的那兩行，不看其他內容。 README paragraph 2 now says that the hook reads only the first line and the two manifest lines.

Leaf `modules/tickets/workflow-governance/92-no-implementation-seat-without-a-confirmed-bundle.md`, edit s01-decision-2-go-rounds, old:

```text
The one wide go-round is the kind line itself: a control seat can declare a kind and ask for code; it is said plainly in `not_built`, and the runner's `check`, the boundary gate and the review stay the guard of the code that seat writes.
```

new:

```text
There are two wide go-rounds: the kind line itself, by which a control seat can declare a kind and ask for code, and the first line of the seat instruction with the two manifest lines of any confirmed bundle of the project, followed by other work (reference sections 5 and 9; the rule-only review RR92-1, S92R1-01). Both are said plainly in `not_built`, and the runner's `check`, the boundary gate and the review stay the guard of the code that seat writes.
```

Leaf `modules/tickets/workflow-governance/92-no-implementation-seat-without-a-confirmed-bundle.md`, edit s01-decision-10-count, old:

```text
`not_built` holds ten entries, among them the six the brief requires:
```

new:

```text
`not_built` holds twelve entries (two added by the rule-only review RR92-1: any confirmed bundle as a way round, S92R1-01, and who may start other agents, S92R1-02), among them the six the brief requires:
```

#### S92R1-02

The fix removes `NESTED_START`. A start that a subagent makes is judged by the same rules as any other. Reference section 4 says so, and states that the hook does not judge who may start agents, which `AGENTS.md` P0 rules. Section 9 gains the bullet **Who starts a seat.** In section 2, `agent_id` moves to the ignored members. Section 4's items are renumbered (1 the kinds, 2 every other start), and section 9's first bullet now cites section 4 item 1. The `NESTED_START` row of the section 6 table is removed. In the helper, `FIX_NESTED` and `NESTED` are removed. The test case becomes `test_a_start_made_by_a_subagent_is_judged_by_the_same_rule`: a paragraph from a subagent is refused `NO_BUNDLE` with its three lines, while a declared search and a confirmed seat instruction go ahead.

In the manifest:
- M11 names that case, with the change "A start whose input has agent_id goes ahead whatever its instruction."
- Its sentence becomes 在使用規格包的專案裡，子代理再去啟動代理時照同一條規則判斷：自己寫一段話的實作派工被擋下，宣告種類的席位和確認過的規格包照常啟動。
- `not_built` gains 誰可以啟動其他代理（例如實作席位不得再派別的代理）仍是規則，這個掛勾不擋；子代理啟動代理時只照同一條規則判斷。

In the README, the sentence 在這樣的專案裡，子代理不能再啟動其他代理。 becomes 子代理再去啟動代理時，也照同一條規則判斷。

The count of cases stays 24. The defect table's "the eight findings" is right after this fix, though it was one short before.

Leaf `modules/tickets/workflow-governance/92-no-implementation-seat-without-a-confirmed-bundle.md`, edit s02-observable-nested, old:

```text
- A subagent that starts another agent there is refused.
```

new:

```text
- A start made by a subagent there is judged by the same rules: a paragraph of its own is refused; a declared kind and a confirmed seat instruction go ahead.
```

Leaf `modules/tickets/workflow-governance/92-no-implementation-seat-without-a-confirmed-bundle.md`, edit s02-item-c, old:

```text
a declared kind from a fixed list on the first line, `NESTED_START`. Decision 2.
```

new:

```text
a declared kind from a fixed list on the first line; a start made by a subagent is judged alike. Decision 2.
```

Leaf `modules/tickets/workflow-governance/92-no-implementation-seat-without-a-confirmed-bundle.md`, edit s02-decision-2-nested, old:

```text
a start made by a subagent (`agent_id` present, order item 0ap (5) (e)) is refused whatever it says (`NESTED_START`), because `AGENTS.md` P0 lets only the reviewer control other agents and the hook cannot tell the reviewer from other subagents.
```

new:

```text
a start made by a subagent (`agent_id` present, order item 0ap (5) (e)) is judged by the same rules, because part 3 asks for a confirmed bundle at every dispatch and the hook sees a subagent's start as it sees the main session's; who may start other agents is the P0 of `AGENTS.md`, which lets the reviewer orchestrate and forbids it to an implementation owner, and the hook cannot tell the two apart, so it does not judge who starts a seat (reference sections 4 and 9; the rule-only review RR92-1, S92R1-02).
```

Leaf `modules/tickets/workflow-governance/92-no-implementation-seat-without-a-confirmed-bundle.md`, edit s02-decision-2-test-name, old:

```text
`test_a_declared_seat_that_writes_no_product_code_runs`, `test_a_start_made_by_a_subagent_is_refused_whatever_its_kind`.
```

new:

```text
`test_a_declared_seat_that_writes_no_product_code_runs`, `test_a_start_made_by_a_subagent_is_judged_by_the_same_rule`.
```

Leaf `modules/tickets/workflow-governance/92-no-implementation-seat-without-a-confirmed-bundle.md`, edit s02-tdd-name, old:

```text
`test_a_manifest_outside_the_bundles_of_the_project_is_refused`, `test_a_start_made_by_a_subagent_is_refused_whatever_its_kind`,
```

new:

```text
`test_a_manifest_outside_the_bundles_of_the_project_is_refused`, `test_a_start_made_by_a_subagent_is_judged_by_the_same_rule`,
```

Leaf `modules/tickets/workflow-governance/92-no-implementation-seat-without-a-confirmed-bundle.md`, edit s02-decision-8, old:

```text
No seat here starts an agent of its own (each brief says so), so `NESTED_START` refuses nothing in that practice; a seat that tried would be refused.
```

new:

```text
No seat here starts an agent of its own (each brief says so); a seat that tried would be judged by the same rules as the control plane's own starts.
```

#### S92R1-03

Reference section 7 item 6 adds "a host or a version whose input is not the input of section 2, which is the fault `INPUT_UNREADABLE` before any folder is read". README paragraph 3 reads 找不到 Python、找不到檢查程式、主機沒有告訴它插件的資料夾，或主機給的輸入它讀不懂時. In `not_built`, the entry on failing closed reads 找不到 Python 3.11、找不到檢查程式、主機沒給插件的資料夾，或主機給的輸入讀不懂時，任何資料夾裡都啟動不了任何子代理；代理自己解不開，要由使用者裝好 Python、更新或先移除插件。 No test changes.

Leaf `modules/tickets/workflow-governance/92-no-implementation-seat-without-a-confirmed-bundle.md`, edit s03-observable-no-bundle, old:

```text
- A project without a bundle, and a folder outside any project, is refused nothing.
```

new:

```text
- A project without a bundle, and a folder outside any project, is refused nothing, unless the host's input cannot be read (reference section 2), which is refused in every folder.
```

Leaf `modules/tickets/workflow-governance/92-no-implementation-seat-without-a-confirmed-bundle.md`, edit s03-observable-fail-closed, old:

```text
(no Python 3.11, the program missing, a host that does not give the plugin's folder)
```

new:

```text
(no Python 3.11, the program missing, a host that does not give the plugin's folder, a host or a version whose input the program cannot read)
```

#### S92R1-04

Reference section 3 item 3 now reads "where `<year>`, `<feature>` and `<ticket-id>-<n>` are each one folder of any name, the last one with or without a hyphen". This is the reading that every case already passes. No leaf edit is needed.

#### S92R1-05

Reference section 3 item 2 now reads "the path, with white space at its end removed (a carriage return among it) and taken relative to the top when it is not absolute", and "taken relative to the git folder and normalized with `os.path.normpath`". No leaf edit is needed.

#### S92R1-06

Reference section 5 item 5 now reads "The program puts its own folder first on `sys.path`, unless it is there already, imports the module `spec_bundle_runner` from it, as ticket_ownership.py does, and calls its `confirmation_line` …". Its last sentence now reads "A runner that cannot be imported from the program's folder, that raises or exits while it is imported, or that has no callable `confirmation_line`, is the fault `RUNNER_MISSING`; an error raised by `confirmation_line`, a record that cannot be read among them, is the fault `UNEXPECTED`." M16 is then possible as it is worded, and I made it red.

Leaf `modules/tickets/workflow-governance/92-no-implementation-seat-without-a-confirmed-bundle.md`, edit s06-decision-3-import, old:

```text
the program imports `spec_bundle_runner.py` from its own folder, as `ticket_ownership.py` does
```

new:

```text
the program puts its own folder first on `sys.path` and imports `spec_bundle_runner` from it, as `ticket_ownership.py` does
```

#### S92R1-07

Leaf `modules/tickets/workflow-governance/92-no-implementation-seat-without-a-confirmed-bundle.md`, edit s07-decision-7-release, old:

```text
writes `hooks-json.new` to `hooks/hooks.json`, after or in place of ticket 89's edit, and in the same commit changes `EXPECTED_HOOKS` of `tests/test_plugin_session_hook.py` and ticket 89's `hook_command` helper, which asserts one `PreToolUse` entry (`tests/git_command_guard_support.py`, `hook_command`); changes `RELEASE` to the scripts folder, and replaces `test_the_kept_old_text_is_the_new_hook_file_of_ticket_89`, whose two files the release deletes, with a case that holds the published file equal to the new text;
```

new:

```text
writes `hooks-json.new` to `hooks/hooks.json`, after or in place of ticket 89's edit, and in the same commit changes `EXPECTED_HOOKS` of `tests/test_plugin_session_hook.py`, ticket 89's `hook_command` helper, which asserts one `PreToolUse` entry (`tests/git_command_guard_support.py`, `hook_command`), and ticket 89's two cases that read its kept hook files, `test_the_kept_old_text_is_the_published_hook_file` and `test_the_new_hook_file_keeps_the_session_hook_and_adds_one_hook_before_a_shell_command`, the second of which holds the `PreToolUse` list to one entry; changes `RELEASE` to the scripts folder and `HOOKS_NEW` to `hooks/hooks.json`, and takes `HOOKS_OLD` out of `require_release_files`, because the release deletes the files that `HOOKS_OLD`, `HOOKS_NEW` and `HOOKS_89_NEW` name and every case of this ticket would otherwise fail in `Sandbox`; replaces `test_the_kept_old_text_is_the_new_hook_file_of_ticket_89` with a case that holds the published file equal to the new text, and `test_the_new_hook_file_keeps_every_entry_and_adds_one_hook_before_a_subagent_is_started` with one that holds the published `PreToolUse` list to ticket 89's entry followed by this ticket's (the rule-only review RR92-1, S92R1-07);
```

#### S92R1-08

Leaf `modules/tickets/workflow-governance/92-no-implementation-seat-without-a-confirmed-bundle.md`, edit s08-language-row, old:

```text
（CONTEXT.md Implementation language; the hook form of ticket 89）
```

new:

```text
（CONTEXT.md, the line on `CONTROL_PYTHON`, the only line there on the implementation language; the hook form of ticket 89）
```

### Questions only the owner can answer

None. S92R1-02 removes a rule the owner did not ask for and that part 3 does not need. Its fix follows from `AGENTS.md` P0, `implementation-authority.md` and order item 0ap part 3, so no owner choice is involved. If the control plane wants to keep a refusal of starts that subagents make, that would be a new requirement, and only the owner can ask for it. It would change the bytes of one test case, its sentence, M11, the reference and the README.

### Residue

- **The command's own refusal lines** (missing program, no Python, a failed check) name neither the plugin nor the way out. The user reads the way out in README paragraph 3, at install time. Ticket 89's command has lines of the same form, so a change belongs to both tickets in one revision. It is not a fix here.
- **The matcher `Agent|Task`.** If the first host matches it unanchored, it also fires for tools whose names hold `Task`, such as a `TaskStop` tool. Each such call would then start Python, and without Python it would be refused. This is not measured.
- **A `.git` of its own inside the project.** A folder in the project that holds a `.git` entry is its own top and is not judged unless it holds a bundle (D3). Whether the host's `cwd` follows an agent's `cd` is not measured (reference section 9).
- **The same gaps in ticket 89.** Ticket 89's 實作語言 row cites the same missing section (S92R1-08). Its release paragraph has the same gap for its `HOOKS_OLD` and `HOOKS_NEW` (S92R1-07). Those are for ticket 89's own revision.
- **The runner's line numbers.** Decision 3 cites runner lines 571 to 590. `confirmation_line` is lines 577 to 590, and line 571 starts `confirmation_path`, which it calls. Nothing to fix.
- **The time.** The drafting seat measured about 650 ms through the hook's command. I measured about 220 to 350 ms at the median, and up to 1.7 s when the host was busy. Both are within the limits.
- **What I removed from scratch** (each by its full path): the copy of the committed bundle `bundle-committed-RR92-1`, the `red` output folders `red-out-RR92-1`, the probe and timing projects `probe-tmp-RR92-1` and `time-tmp-RR92-1`, the mypy cache `mypy-RR92-1`, the scripts `probe-RR92-1.py`, `mutate-RR92-1.py` and `leaf-edits-RR92-1.py`, the leaf copies, `before-RR92-1.txt` and this template. pytest wrote its own `tmp_path` folders under the host's temporary folder, as every test run does.

### Files of the fixes

All under `RR92-1_new/`, at their repository-relative paths. The manifest keeps `base` and `branch` as `<AT_DISPATCH>` and `ticket.revision` 1.

| File | sha256 |
| --- | --- |
| `doc/handoffs/2026/workflow-governance/bundle/92-1/manifest.json` | `3546d683b43d649ca5153ae9b4ddd340fcbc85ac293c0db4110f7e9579861b6d` |
| `doc/handoffs/2026/workflow-governance/bundle/92-1/data/subagent-start-guard.md` | `4fae75be5599406fdfe162e1281423996b09e4010263900ff41582b09189b51b` |
| `doc/handoffs/2026/workflow-governance/bundle/92-1/data/readme-subagent-hook.md` | `73f192812800049da55a55bf9f4d36ff4f70e1d77c1948b17ec399bd44e2b5c0` |
| `doc/handoffs/2026/workflow-governance/bundle/92-1/tests/subagent_start_guard_support.py` | `3ce11313783a4d4620dfddecfd6c428d456c89b7830caab633cb54f10c52669a` |
| `doc/handoffs/2026/workflow-governance/bundle/92-1/tests/test_subagent_start_guard_judging.py` | `5094815103948e3d5cd6ce94ece8e1ddfffd84811eda2db415e41af247a5d9bc` |

The files that no fix changes are not copied: `data/hooks-json.old`, `data/hooks-json.new` and `tests/test_subagent_start_guard_hook_entry.py`.

I applied all the fixes in my working copy, with `base` and `branch` filled and the leaf edited (`RR92-1_fixed.txt`):
- The lint printed `LINT PASS`. With `--ticket` it printed only `STATE_DIGEST`, as before a dispatch.
- The base runner's `red` printed `RED VALID`: 24 cases, `24 failed`, each failing with `the file does not exist`.
- My prototype under the fixed rules passed all 24 cases.
- `mypy --strict --python-version 3.11` on the prototype and the three test files printed `Success: no issues found in 4 source files`.
- All 24 mutations were red.
- `lookup` on the edited leaf printed `LOOKUP PASS 3`, and `map --check` printed `MAP OK 285`.

## Revision02: the exact fixes applied (control plane, 2026-12-24)

Under the strict tier the control plane applied the eight fixes of `RR92-1` word for word, and there is no further rule-only round (L-19).

- The five files the reviewer left whole under its output folder (the reference, the README lines, the manifest, the helper and one test file) were hashed, each digest was found in the section, and they were copied in unchanged.
- The reviewer left no whole leaf. The control plane applied the section's thirteen leaf edits by a script that takes each old and new text from the section and requires the old text to occur exactly once.
- Then, as the control plane's own part of a new revision: the leaf's rows "Agent Context binding" and "Closure revision" say revision02, the manifest's `ticket.revision` is 2, and the index row says revision02 and that a start made by a subagent is judged by the same rules (finding S92R1-02 dropped the refusal of every such start). The manifest's sha256 is now `f12297961480fa1a32423ad069747f0a17d9c2eed5e4071f69def7206b13a100`, with `base` and `branch` `<AT_DISPATCH>`: 7 cells, 24 mutations, 24 sentences, 12 `not_built` entries.
- Checked after the change: the digest of every `tests` and `data` entry is that of its file; each `owner_words` row occurs once as a first cell in the requirement file and holds its quotation; `lookup` on the leaf and `map --check`. The lint, the red rule, the prototype run and mypy on the fixed files are the reviewer's statements; the control plane did not repeat them.
- Looked at when the seat returned: its working copy printed nothing for `git status --porcelain --ignored` and stood at its commit; its scratch folder was empty. Its captures were not committed and were removed with its output folder; a capture name in the section above names a file that no longer exists (order item 0ao). Its working copy was removed too.
- The reviewer's residue is carried with the ticket's code review.

### What the control plane tells the owner of this review (2026-12-24)

What the check proves and what it does not, in the reviewer's words: a confirmation record proves only that a file of the right form stands beside the bundle and names its digest; it does not prove that the owner saw or answered the read-back. So a control seat that writes the record itself is not stopped, and neither is a start that names any confirmed bundle of the project and then asks for other work, or a declared kind followed by a request for code. The draft's refusal of every start made by a subagent was dropped: it was stricter than the rules on who may start agents, the owner had not asked for it, and such a start is judged by the same rules anyway. The cost: about 0.2 to 0.35 s on every start of a subagent in every folder on this host, a kind line on every start that is not an implementation dispatch in a project with a bundle, and, where the check cannot run, no subagent of any kind anywhere.

### Token use before the dispatch

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting, revision01 (`D92-1`) | 70 | 16778730 | 126305 | output over (110000 output, 23000000 processed) |
| Rule-only review of revision01 (`RR92-1`) | 86 | 19884365 | 129785 | output over |
