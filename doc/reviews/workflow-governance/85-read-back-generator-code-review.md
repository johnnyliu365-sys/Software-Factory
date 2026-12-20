# Ticket 85: code review of closure revision04

Ticket: `modules/tickets/workflow-governance/85-read-back-generator.md`, a new ticket, revision04, with bundle `doc/handoffs/2026/workflow-governance/bundle/85-1/`. Process tier: strict. `CodeReview.md` §5 allows one initial review and one correction review for this closure revision.

## Before the review (control plane, 2026-12-20)

The implementing seat (run `JAS85-1`, profile `implementation-standard`) returned `COMPLETED` with the candidate `ec4b41a18d06f1b3d2a96a2c42c0d7b66d0dfe13`, one commit on the base `984196da1dc4fa103ae5a5f288176443a52c6814`, pushed to `cp/wave3-85-readback`. It ran the runner's own `check`, `install` and `red` before its first edit; this is the first bundle whose seat did none of them by hand. Before the review the control plane checked by its own commands:

- the worktree is clean at the candidate, the remote branch points at it, the commit has the dispatch's subject, the identity `Johnny Liu <johnny.liu365@gmail.com>` and a trailer naming the model that did the work, and the change is the five paths of the leaf's D1 and the unit-test file that the leaf allows;
- `CHECK.txt` (five lines, the last `EFFORT OK high`), `RED.txt` (`68 failed`, `RED VALID`), `P9.txt` and `E1.txt` (`cells=47 defects=0`);
- every one of the 31 mutation patches, read beside its sentence in the manifest and its capture: each is the change its sentence names, touches the script only, and turns its named case red; no capture holds a syntax or import error;
- `R2.txt`, the candidate's read-back of the frozen bundle `85-1`, equals the read-back the owner confirmed (`.worktrees/85-readback/READBACK-85-1.md`, not tracked) byte for byte, followed by the capture's `exit=0` line;
- the `USAGE` cell appended from the host's record, E1 run again (`cells=47 defects=0`), and `usage_report.py`: `WITHIN`.

Before the review seat was started the control plane looked up the provider's current models (order item 0x, 2026-12-20): no newer model in the seat's tier, no change proposed. The section below is the review seat's `SECTION.md` (`.worktrees/85-review-out/`, not tracked), copied unchanged except for one added row in its token table, the review seat's own usage, which the seat could not know.

## Code review of closure revision04 (initial review), independent `ticket-review` seat

- **Run id:** `R85-1`. **Profile:** `ticket-review`. **Effort:** high. Model `claude-opus-5-5`.
- **Ticket:** `modules/tickets/workflow-governance/85-read-back-generator.md`, revision04, a new ticket; process tier strict. Label: initial review of closure revision04 (CodeReview §5, round 1).
- **Candidate:** `ec4b41a18d06f1b3d2a96a2c42c0d7b66d0dfe13` on `origin/cp/wave3-85-readback`, one commit on the base.
- **Base:** `984196da1dc4fa103ae5a5f288176443a52c6814` (`cp/wave3`; ancestor of `origin/cp/wave3` at `717c850e035c478240ed801745e92de482012e47`).
- **Worktree:** `.worktrees/85-review`, detached at the candidate; clean before and after my runs.
- **Captures:** `.worktrees/85-review-out/R85-1_*` (each script beside its capture: `R85-1_a2.py`, `R85-1_a6.py`, `R85-1_attack.py`, `R85-1_rb16.py`; shell runs are recorded in the captures they wrote).

### Verdict

`CHANGES_REQUESTED`. The candidate makes the read-back the owner confirmed, byte for byte, and writes the committed record of bundle `85-1` again, byte for byte. Every Part A check passes. Four implementation defects stay: a reopening reason that is silently shortened (S85-01), a P0 source-type gap (S85-04), standard error that is not ASCII (S85-02), and an annotated tag accepted as the base (S85-03). Two more are hardening only (S85-05, S85-06).

```review-verdict
candidate: ec4b41a18d06f1b3d2a96a2c42c0d7b66d0dfe13
verdict: CHANGES_REQUESTED
round: initial
closure_revision: revision04
reviewer: ticket-review seat R85-1 (claude-opus-5-5)
reviewed_at: 2026-12-20
```

```rework-record
candidate: ec4b41a18d06f1b3d2a96a2c42c0d7b66d0dfe13
round: 1
kind: INITIAL
verdict: CHANGES_REQUESTED
causes: IMPLEMENTATION_DETAIL
```

### What I checked and found correct

- **1, D1 and boundary** (`R85-1_A1.txt`: `git diff --name-status --no-renames`, `git log`, `git merge-base --is-ancestor`, CR count per blob). Six added paths: the five of the leaf's D1 and `tests/test_spec_bundle_readback_unit.py`. All six are `create` entries of the boundary block; none is a `forbid` path. Author and committer `Johnny Liu`, the address the dispatch names; one parent, the base; subject equal to the dispatch's; last line `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>`, which matches the dispatch's model `claude-sonnet-5-5`. No CR byte in any changed file. The base is an ancestor of `origin/cp/wave3`. The dispatch re-hashes to `7d304a18…bcfe4`.
- **2, frozen bytes** (`R85-1_a2.py` -> `R85-1_A2.txt`, bundle taken with `git archive origin/cp/wave3`). The manifest re-hashes to `758c6fb6…a8f4d` and the record to `d9ed539b…a48d`. The bundle holds the manifest and its four listed files only. For each of the three `tests` entries and the one `data` entry, the file's sha256 equals the manifest's and the candidate blob at `install_to` is the same bytes. Manifest: base and branch filled, 12 quotations, 68 sentences, 10 entries, 31 mutations, `zh-Hant`.
- **3, RED at the base** (`R85-1_A3.txt`, `R85-1_RED.txt`: the base runner's `red` in a clone at `984196da`). `68 tests collected`, `68 failed`, `RED VALID`; every case fails with `AssertionError: the script does not exist`. The set of failed ids equals the seat's `RED.txt`.
- **4, cells rerun** (`R85-1_A4.txt`, `R85-1_A4b.txt`, `R85-1_{P1,U1,T1,T2,D1,L1,R1,R2}.txt`). All exit 0: P1 `340 passed, 597 subtests passed`; U1 `5 passed`; T1 and T2 `Success: no issues found`; D1 the six lines; L1 `LINT PASS`; R1 `READBACK WRITTEN sha256=45f0bb02…9c105`. My R2 is the owner's read-back byte for byte; the seat's R2 is the same bytes followed by `exit=0`. F0 and F1, read from their captures: one failure each, the same case (`test_acr2_linux_requires_an_actual_linux_kernel_and_backend`); 3575 and 3648 cases. `--collect-only` gives 3575 at the base and 3648 at the candidate; the 73 new cases are 39 in the show file, 29 in the record file and 5 in the unit file.
- **5, CI** (`R85-1_ci.json`, `R85-1_A5.txt`, `gh run view 50601272763`). Head is the candidate; run and both jobs `success`. Each log prints `OWNERSHIP PASS` once and holds 0 lines of `UNREGISTERED_FAILURE`, `REGISTERED_NOW_PASSING` and `REGISTERED_NOT_FAILING`. This agrees with `C1.txt`. The Linux log runs pytest with `-q`, so it does not name files. No `FAILED` line names a new test, and the new files have no skip marker or platform guard, so the new tests ran on Linux and passed.
- **6, P9 and E1** (`R85-1_A6.txt`, `R85-1_A6b.txt`, `R85-1_a6.py`). P9 on `RETURN.as-returned.md`: `receipt defects: 0`, exit 0. E1 on both copies: `cells=47 defects=0`, exit 0. Each of the 47 raw blocks equals its capture file byte for byte (the captures already carry the escapes of 5.1). Every manifest cell's `expect_exit:` line equals the manifest's value, `null` included. There are 0 CR bytes in either receipt or the statement. The two copies differ only by the appended `USAGE` cell.
- **7, USAGE** (`R85-1_A7.txt`). `seat:implementation-standard/JAS85-1 … output=78224 processed=19804047 WITHIN`, exit 0.
- **8, V1** (`R85-1_V1.txt`). `verified e08e82d3373547a5448040638fb22b1810dc9cf3`. `publication-0.5.0` is at `e08e82d3` locally and on the remote. Every changed path is under `unreleased/` or `tests/`, outside the payload.
- **9, mergeability** (`R85-1_A9.txt`, a clone at `717c850e`). `merge --no-ff --no-commit` of the candidate: no conflict. `ticket_ownership.py map --repo . --check` printed `MAP OK 280`, exit 0. I committed the merge (`46598229…`). `gate --base 717c850e… --candidate 46598229…` printed one line, `OWNERSHIP PASS`, exit 0. The lint with `--ticket` the leaf printed `LINT PASS` for `85-1`.
- **10, "Not in this ticket."** The diff adds six new files and modifies none. spec-bundle.md, the lint, the runner, `ticket_ownership.py`, their tests, published paths, rule texts and templates are unchanged.
- **11, residue and refs** (`R85-1_A11.txt`, `R85-1_A11refs.txt`). `.worktrees/85-generator-scratch/` is empty. No name under `C:/Temp/claude` carries `JAS85` (searched to depth 6). `jas-fullsuite.lock` is absent. `cp/wave3-85-readback` points at the candidate locally (`for-each-ref`) and on the remote (`ls-remote`).
- **12, the reference against the code** (read whole: the reference, the script, spec-bundle.md sections 2 and 5.1 to 5.2). These match the reference:
  - The lint runs first, without `--ticket`. Exit 1 or 3 gives `LINT exit=<n>`; any other exit is a fault.
  - The manifest is read once, and only the eight keys named are read. `SCHEMA <n>` for any schema but 3. Exact-tag `LANGUAGE_UNSUPPORTED`.
  - The leaf is read at the base with `ls-tree`/`cat-file`, with the four `OWNERSHIP_UNREADABLE` details and the three `OWNERSHIP_UNSAID` details. The three ownership lines in both languages.
  - The order of the read-back, and every fixed word of both tables. I compared the `Words` constants with the tables: they are equal, the escaped state word of the replanned line excepted, which the tests pin.
  - The escaping and `<br>`; the fence length; `UNSHOWABLE` for quote, row and reason, and the order of refusal lines.
  - `record`: the order of checks; byte comparison of the read-back; the answer rules; date; V1; the row as an exact first cell; `RECORD_EXISTS`; exclusive create; the JSON form.
  - Exits 0 to 3; nothing on standard output for a fault or a usage error.

  Departures are S85-01 to S85-03.
- **13, attacks** (`R85-1_attack.py` -> `R85-1_ATTACK.txt`, projects built with the helper). These all behaved as the reference says:
  - A quotation with every markup character, a typed `<br>` (shown `\<br\>`), a line break at each end, and a run of five backticks is written exactly.
  - Rows and cases with runs of 4 and 6 backticks get fences of 5 and 7.
  - Markup in a sentence or an entry gives `LINT exit=1`. A leaf with a space works; a leaf or segment starting with `-` gives `LINT exit=1`.
  - Second cell and trailing text give a new ticket. Two notes, `integrated` in lower case, a lower-case state, a state not first, and `reason:x` give `OWNERSHIP_UNSAID`. A zero-width space in the reason gives `UNSHOWABLE state`.
  - Sources: drive, leading slash, `..`, `-`, backslash, `.git`, and a directory are each refused.
  - Rows: leading or trailing space, `|`, a prefix and a later cell give `ROW_NOT_FOUND`.
  - A record path that is a directory gives `RECORD_EXISTS`. Of four `record` commands at once, exactly one wrote and three gave `RECORD_EXISTS`.
  - No repository (`GIT_CEILING_DIRECTORIES`) and a tree as base each exit 2 with stdout empty.
  - An ASCII, cp950 or UTF-8 console gives the same stdout bytes and the same file.
  - A read-only `--out` exits 2 and keeps the file. A row value equal to an option name, `--out` twice, and `--out` on `record` exit 3.
  - Symbolic links could not be made on this host (no privilege), so the link cases were judged by reading: `--read-back` and `--answer` follow a link and are compared by content; `--source` refuses a final link and any path that resolves outside the work tree; `--out` writes through a link; a dangling record link is caught by `lexists`.

  Departures: S85-01, S85-02, S85-03, S85-05, S85-06.
- **14, what the script may not do.** The script imports only the standard library: nothing of tickets 83 or 84, no network module. It starts no child process but git and the lint beside it. It names no model or provider, the English fixed words aside. It reads no bundle file but `manifest.json` and writes nothing but `--out` and the record. Time is not read; `datetime` only checks the form of a date. There is no `Any`, `cast` or `type: ignore`; mypy `--strict` is clean (T1, T2). Typing of finite states: S85-04.
- **15, the 31 patches and MH** (`R85-1_A15.txt`; all 31 patches and the first lines of each `M<nn>.txt` read).
  - Each patch touches only `spec_bundle_readback.py` and no test, applies with `git -c core.autocrlf=false apply`, leaves a script that parses, and has no CR. Each is the change its sentence names and no more. M09's six edits are what schema 2 needs to pass the reader (`effort_variable`, `sentences`, `not_built`, language default). M14's two edits are both needed to replace a record.
  - Every side failure is the same mutated behaviour seen by another case. Examples: M05 also reddens the bundle-83-4 case, whose leaf is `INTEGRATED` in the work tree. M12 reddens the English cases that also assert the effort line. M22 reddens every Traditional Chinese byte check.
  - M27 and M31 (22 red each): the named case fails with `RECORD WRITTEN …`, `assert 0 == 1`, a record written where a refusal is required. That is the named reason. The 21 others fail because the remade read-back no longer equals the read-back the test gives (`READBACK_DIFFERS`).
  - **MH** (`R85-1_MH_M14.txt`, `R85-1_MH_M26.txt`; applied by hand in a clone of the candidate, whole file, no `-x`): M14 gave `1 failed, 28 passed`, the failure `test_an_existing_record_is_not_replaced`. M26 gave `2 failed, 37 passed`: `[zh-Hant-TW]` and `[en-GB]`, the named case among them.
- **16, RB and the words** (`R85-1_RB.txt`, `R85-1_rb16.py`).
  - (a) R2 is byte-equal to `READBACK-85-1.md` (sha256 `45f0bb02…`). Entry by entry: 12 W, 68 S and 10 N rows, each equal to its manifest entry in order, and no sentence changed by escaping. The block of sources equals the manifest. The ownership line is `新票（…）` and the digest is on the header. The line on replies is last, with one final LF and no CR.
  - (b) `record` of the candidate, run in the merged clone on a copy of `85-1` with no record beside it, with the read-back of (a), the quotation of the committed record in an answer file, and its date, source and row: `RECORD WRITTEN sha256=758c6fb6…`. The file equals `85-1.confirmation.json` byte for byte (`d9ed539b…`).
  - (c) The English line on replies promises what the Traditional Chinese one promises (any reply, recorded unchanged, as the confirmation) and nothing more. It is true of `record`: no answer is judged, and the answer file is quoted byte for byte; a refused file is not a recorded reply (reference section 3). "You" beside "the owner's words" in the column headers is not a defect. The other English words name what a column holds, while the last line speaks to the reader who will reply, as the Traditional Chinese words do with 你 throughout.
- **17, the unit tests** (file read whole). The five cases are in the one file the leaf allows. They run the script as a command line through the helper and import no private name. They cover the fence, an unshowable row, `show` replacing a file, a bundle given with a trailing separator, and a blank row. The acceptance files are the bundle's bytes (check 2), so nothing is weakened.
- **18, statement** (`R85-1_A18.txt`). One `return: COMPLETED` line. Each of the 31 mutation lines equals the manifest's id, case and change. The F0 and F1 sets agree with the captures. Its "not foreseen" items check out:
  - The escaped `CLAUDE\_EFFORT` is what the reference requires. The by-hand read-back has the same escape, so RB shows no difference, though the statement said one might.
  - The CRLF of its scratch clone left no CR in any patch (checked).

### Findings

| id | severity | class | location | finding | smallest fix |
| --- | --- | --- | --- | --- | --- |
| S85-01 | medium | `IMPLEMENTATION_DEFECT` | `spec_bundle_readback.py` `state_cell` (`splitlines`); reference sections 2 and 3 | A reopening reason holding U+2028 (also U+2029, U+0085, U+000B, U+000C, U+001C to U+001E) is cut at that character. `str.splitlines` ends the row there, so the read-back is written with a shortened reason. Example: the leaf reason `a<U+2028>b` is shown as `…重開的理由：a`, exit 0 (`R85-1_ATTACK.txt`, A6 "reason with LS"). The reference says the reason is copied, and that a reason holding a `Cc`, `Zl` or `Zp` character gives `UNSHOWABLE state`; neither happens. The code copies dispatch lint R7's `splitlines`, so the reference's "read as R7 reads it" does not settle what ends a line. Severity: not high, because only a leaf the control plane writes can carry such a character. | In `state_cell`, split the leaf on LF only (dropping one trailing CR), so the rest of the row reaches `first_unseen`. Add one unit case: a reason with U+2028 gives `UNSHOWABLE state: U+2028`. |
| S85-04 | medium | `IMPLEMENTATION_DEFECT` | `spec_bundle_readback.py` `Ownership.kind`/`state`, `parse_command` -> `command_show`/`command_record` | P0 source type (`AGENTS.md`): finite domain states are passed inward as string conventions. These are `Ownership.kind: str  # "reopened", "new" or "replanned"` and `Ownership.state: str` (eight states), and the options as `dict[str, str]` keyed by `"--bundle"` and the other flag strings. | Make `kind` an `enum.Enum` or `Literal`. Parse the options at the boundary into two frozen dataclasses (`ShowArgs`, `RecordArgs`) with named fields. No behaviour change. |
| S85-02 | low | `IMPLEMENTATION_DEFECT` | `spec_bundle_readback.py` `configure_streams`, `main`; reference section 4 | Standard error is not ASCII. Section 4 says every line on standard error is English and ASCII; the script only sets `errors="backslashreplace"` and keeps the stream's encoding. `show` given the unknown command `票` writes `unknown command '<UTF-8 bytes>'` under `-X utf8`, and cp950 bytes on a cp950 console (A16). A fault message or traceback with a non-ASCII path does the same. | Write standard error through `printable()` as ASCII bytes, or reconfigure it with `encoding="ascii", errors="backslashreplace"`. |
| S85-03 | low | `IMPLEMENTATION_DEFECT` | `spec_bundle_readback.py` `leaf_at_base` (`rev-parse <base>^{commit}`); reference section 2 | An annotated tag's object id as `base` is peeled to its commit, and a read-back is written with that id as the base (A14). Section 2 makes "a base that names no commit" a tool fault, and a tag id is not a commit id. The seat's `check` would later stop it (`HEAD MISMATCH`), but the owner has already confirmed a read-back of it. | Require `git cat-file -t <base>` to print `commit` (or `rev-parse <base>^{commit}` to equal `base`); otherwise fault, exit 2. |
| S85-05 | low | `OUT_OF_SCOPE_HARDENING` | `read_ownership` (`NOTE_MARK in cell`); reference section 2 table | A `PLANNED` row whose note is written `Reopened from …` (another case) gives the line "a new ticket" (A6). That follows the reference's literal text ("no text `reopened from`"), but it is the misreading the reference warns of ("never read as a new ticket"). | Treat `reopened from` in any case as a note that must then be of the exact form, else `OWNERSHIP_UNSAID`. This needs a reference sentence, so it belongs to a later revision. |
| S85-06 | low | `OUT_OF_SCOPE_HARDENING` | `load_object` | A manifest replaced between the lint and the read (the race decision 3 accepts) with deep nesting raises `RecursionError`. That prints a traceback, then exit 2 (A7). The exit is right, but the reason is a traceback, not one fault line. | Add `RecursionError` to the `except` of `load_object`. |

### Seat token use

| Seat | Model | Effort | input | cache write | cache read | output | processed | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `seat:implementation-standard/JAS85-1` | `claude-sonnet-5-5` | high | 204 | 911295 | 18892548 | 78224 | 19804047 | `WITHIN` |
| `seat:ticket-review/R85-1` | `claude-opus-5-5` | high | 160 | 250578 | 11858104 | 71768 | 12108842 | `WITHIN` (110000 output, 23000000 processed) |

### Notes (not findings)

- P9 on `RETURN.md` (with the appended `USAGE` cell) reports 7 defects, all in the `USAGE` cell, which is not a run cell. That is expected: P9 is defined on the as-returned copy.
- The statement says "the 73 cases of the two acceptance files, the five unit tests are among them". The two acceptance files hold 68 cases; the 73 are 68 plus the five unit cases. This is wording only.
- The seat's R2 differs from the owner's read-back only by its trailing `exit=0` line. The difference the statement expected (`CLAUDE\_EFFORT`) does not exist.
- `--row ---` (the table's delimiter row) and `--row Decision` (a header cell) are accepted as first cells of table rows (A10). The reference reads every `|` line as a table row, so this is consistent with it, and only the control plane types the row.
- The race of decision 3 also lets a manifest swapped after the lint give a read-back of values the lint would refuse (a blank quotation, A7). The digest names the bytes read, so `check` holds; this is decided, not a finding.
- On a POSIX host, a read-only `--out` whose write fails would be removed by `remove_quietly`. `show` replaces `--out` anyway; on this host the file stayed.

### Residue

- My clones and copies under `.worktrees/85-review-scratch/` (`base-R85-1`, `merge-R85-1`, `cand-R85-1`, `bundle-R85-1`, `rb16-R85-1`, `atk-R85-1`, `redout-R85-1`, `redscratch-R85-1`, `tmp-R85-1`, CI logs) are removed. The runner's own red clones were removed by the runner.
- My P1 run made one ignored folder in my worktree, `unreleased/skills/johnny-project-takeover/scripts/__pycache__/` (`spec_bundle_runner.cpython-311.pyc`, created during P1). I removed it, and `git status --short --ignored` is now empty. Nothing was committed, pushed or fetched in the checkout or a worktree; the merge commit exists only in the removed clone. No process of mine is left.

### Disposition and correction handoff (control plane, 2026-12-20)

The verdict is recorded as returned. No finding is a `TICKET_DEFECT`: the reference and the acceptance tests stand, and each of the four defects is the code falling short of the reference or of `AGENTS.md` P0. `CodeReview.md` §5 keeps the ticket, the worktree, the branch and the receipt, and asks for an additive correction. No owner decision is needed for the correction.

| Item | Class | Disposition |
| --- | --- | --- |
| S85-01: a reopening reason that holds a line separator other than LF is cut there and the read-back is still written | `IMPLEMENTATION_DEFECT` | Correction, with the reviewer's smallest fix: the leaf is split on LF only, and a unit case pins it |
| S85-04: finite states and the options travel inward as strings and as a dictionary keyed by flag strings | `IMPLEMENTATION_DEFECT` (`AGENTS.md`, P0 source type) | Correction, with the reviewer's smallest fix: named types for the finite states and typed values for the options of each command |
| S85-02: standard error is not kept to ASCII | `IMPLEMENTATION_DEFECT` | Correction: every line on standard error is ASCII, as reference section 4 says, with a unit case |
| S85-03: an annotated tag's id given as the base is peeled and read as a commit | `IMPLEMENTATION_DEFECT` | Correction, with the reviewer's smallest fix: the base must itself be a commit, else the tool fault of reference section 2, with a unit case |
| S85-05: a reopening note written with another case of letters is read as a new ticket | `OUT_OF_SCOPE_HARDENING` | Not blocking (`CodeReview.md` §4). It follows the frozen reference. Carried to a later revision of the reference `spec-bundle-readback.md`; the row is appended to `REQ-20261120-044` when the ticket is approved |
| S85-06: a manifest swapped after the lint for one with deep nesting ends in a traceback, with the right exit | `OUT_OF_SCOPE_HARDENING` | Not blocking. Carried in the same row |
| Notes: the statement's count of 73 cases; `--row` accepts a delimiter row or a header cell; a manifest swapped after the lint can give a read-back of values the lint would refuse, and the digest names the bytes read; a read-only `--out` on a POSIX host | Notes | The count is corrected in the statement of the correction round; the rest is carried in the same row |
| Not checked: links, which this host cannot make without privilege | Control plane | The Linux job of CI runs the acceptance tests; no acceptance case makes a link. Carried in the same row as a case to add |
| Seat token use | Control plane | Both seats are within their expectations: the implementation seat 78224 output and 19804047 processed, the review seat 71768 and 12108842. Each ran with the model and effort its profile names. For T18: this is the first ticket of wave 4 whose implementation and review are both within the expectation |
| Residue | Control plane | After the review returned: the review worktree is clean at the candidate, the review's scratch directory is empty |

**Correction handoff.** The implementing seat of the correction is a new `implementation-standard` seat, run id `JAS85-2`, in the same worktree `.worktrees/85-generator` on the same branch, starting from the candidate `ec4b41a18d06f1b3d2a96a2c42c0d7b66d0dfe13`. A new seat and not the first one resumed: the first seat's context at its last call stood above the mark of REQ-044 T19 lever (1) for a round that runs the groups, the 31 mutations and CI again. The dispatch `doc/handoffs/2026/workflow-governance/dispatch/JAS-85-1.yaml`, bundle `85-1` and its confirmation record still bind it, with one sentence of the dispatch's `contracts` read for this round as follows: after the correction commit every step is run again except `check`, `install` and `red`, which are of the base, and F0, whose capture is of the base and stands. The first round's out directory is kept as returned in `.worktrees/85-generator-out-round1/`. The seat changes the script and its own unit-test file and nothing else; a mutation patch is written again only where it no longer applies or is no longer the change its sentence names. The brief is `.worktrees/85-generator-out/JAS85-2_BRIEF.md`, not tracked.

**The next review** is the correction review of closure revision04, by a new `ticket-review` seat: the one correction review that `CodeReview.md` §5 allows for this closure revision.
