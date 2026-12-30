# Ticket 87 — rule-only review before dispatch

Ticket: `modules/tickets/workflow-governance/87-defect-after-integration.md`, with its bundle `doc/handoffs/2026/workflow-governance/bundle/87-1/`. Process tier: strict. A rule-only review is outside the `CodeReview.md` §5 count. Under the strict tier, the next revision applies the reviewer's exact fixes, and there is no third round (L-19).

## Revision01: the draft and bundle `87-1` (2026-12-21)

Ticket 87 is the ticket of theme T24 (`REQ-20261120-044`, order item 0ac (1), "1A"): a defect found after its ticket was integrated is recorded, and the records are counted per gate. The owner answered its three questions before the draft, with a sample of a record (order item 0ae (3): "T24-1A", "2A", "3A"), and kept it among the few tickets built before field numbers exist (order item 0af, "A"). It was drafted while ticket 86 is being implemented (order item 0ad (2)), against the layout after that release; the leaf says what must hold at its dispatch (ticket 86 `INTEGRATED`).

A ticket-drafting seat (run `D87-1`, profile `ticket-review`, effort `high`) wrote revision01 of the leaf and bundle `87-1` from a brief of the control plane (`.worktrees/87-draft-out/D87-1_BRIEF.md`, not tracked). The control plane copied the ten drafted files in unchanged: the leaf, the manifest (sha256 `07ad1475e5eec6d431b00786465cd01f81f057711a986d37dde2a8d70a7a2848`, `base` and `branch` still `<AT_DISPATCH>`; 8 cells, no edits, 19 mutations, 19 sentences, 8 not-built entries, 6 owner_words), three test files (a helper and two acceptance files, 19 cases) and five data files (the reference `defect-record.md` and two kept edits for the next release, each as old and new text). The leaf's 狀態 is `PLANNED`. Before the seat was started the control plane looked up the provider's current models (order item 0x, 2026-12-21): no newer model in the seat's tier, no change proposed.

### What the control plane checked of the draft

The ten files hold no CR byte and end in a line break, and none stood in the checkout before. Each of the six entries of `owner_words` names a row that occurs once as a first cell in the requirement file, and its quotation occurs in that row. The digest of each `tests` and `data` entry is that of its file. The seat's scratch directory is empty and the checkout was clean when it returned. The control plane did not run the acceptance tests or the red rule; the rule-only review does.

### What the drafting seat reports

- **The shape.** Ticket 87 is new and holds the record, its checker, who checks the gate entry, and the count (items A, B, C and E of the brief). Item D, the refusal by the bundle lint of a fix ticket that names a record and has no failing case, changes the bundle format and the lint, which ticket 83 owns (`ticket-ownership.md` section 5), so by the rules it is a reopening of ticket 83; the leaf's decision 4 describes it exactly (an optional key `defect_record` of schema 3 with an id and a case, one new lint line `DEFECT_CASE_MISSING`) and this bundle does not build it.
- **The record.** One JSON object per defect at `doc/defects/<year>/DEF-YYYYMMDD-NNN.json` with eleven required keys: the schema number, the id, the day it was seen, how it was found (in use, after a deployment, while a later ticket was worked on: no value for a review, which holds answer "2A" as far as a program can), where, what, the ticket that introduced it or null, the gate that should have refused it (the acceptance tests, the rule-only review, the code review, the floor, the read-back, or no gate), its kind (the twelve defect categories of `review-checks.md` and one for an unlisted kind), why it was missed, and the ticket that fixes it or null. The checker prints one line per defect of form and ends in `RECORDS PASS`, `RECORDS FAIL` or `RECORDS FAULT`.
- **The count.** `count --records DIR --repo DIR` prints one line per gate and per kind, a `REPEAT` line for each gate and kind that two or more records share, and a total with the number of records per integrated ticket.
- **Who checks the gate entry.** The review request of a fix ticket carries one line per record, and the reviewer writes one line that confirms or corrects the gate before its verdict block. The rule text is the reference's, and one bullet of `CodeReview.md` §3 is a kept edit for the next release. No program checks that the line exists.
- **Where the files wait.** `unreleased/` is closed by ticket 86's own acceptance test, and a new file under a published path breaks the match of the published commit (probed: the generator's `--verify-only` exits 1 and four kinds of test fail or skip). So the script, the reference and the two kept edits wait in `doc/handoffs/2026/workflow-governance/release-edits/87/`, as ticket 84's kept edits did, and the next release moves them.
- **Probes** in a disposable clone with bundle `86-1` applied by the seat's own script: the base runner's `red`, `19 failed`, `RED VALID`; with a throwaway prototype `19 passed`, each of the 19 mutations turned its case red, P1 `423 passed, 1 skipped`, V1 verified the clone's own pin; `mypy --strict` clean on the three test files; `LOOKUP PASS 3`, `MAP WRITTEN 281`, `OWNERSHIP PASS`; the lint passes once base and branch are filled in a copy.
- These are the seat's statements; the rule-only review repeats what it needs.

### Choices of the drafting seat where no rule decided

The folder the files wait in; the list of kinds; that only `INTEGRATED` counts as integrated; that the day a defect was seen is not after the day of its id; a limit of 500 characters for a free text; that a missing records directory is a usage error; an optional key of schema 3 for item D in place of a schema 4; the review line of item C in `CodeReview.md` §3.

### What rests on the brief and not on the owner's words

That only ticket 87 is drafted and item D is described; that no program checks the reviewer's line; that past defects are not recorded backwards; "small" and "smallest".

### The question the drafting seat leaves for the owner

How item D is built: as a reopening of ticket 83, by the rules, drafted after ticket 87 (the bundle of ticket 87 does not change); or inside ticket 87 by a recorded override of the owner, as tickets 82 and 77 were once reopened by override (the manifest, the leaf and the tests of ticket 87 grow). The control plane puts it to the owner with the three samples the seat made (a record, the lint's refusal, the count's output) before the rule-only review, because one answer changes bytes that the tests pin.

### Token use before the dispatch, so far

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting, revision01 (`D87-1`) | 97 | 24031853 | 124888 | no expectation is recorded for a drafting seat |

## The owner's answer on item D (2026-12-22)

The control plane put the drafting seat's question to the owner on 2026-12-21 with the three samples, and again in more detail on 2026-12-22 at the owner's request. The owner answered on 2026-12-22: "票87選A" (`REQ-20261120-044` order item 0ai, point (4) of the control plane's reading). Ticket 87 stays as drafted and builds the record, its checker, the reviewer's line on the gate entry and the count. The refusal by the bundle lint of a fix ticket that names a record and holds no failing case is built later as a reopening of ticket 83; until that reopening is integrated the control plane checks by hand, when it freezes the bundle of such a ticket, that the bundle holds a case that fails at the base. The paragraph above, "The question the drafting seat leaves for the owner", is answered by this section.

Before the review seat was started the control plane looked up the provider's current models (order item 0x, 2026-12-22): the overview now lists a newer model in the seat's tier than the host data file names. Nothing was changed; the change is put to the owner, and the seat ran on the model the file names.

## Revision01 (commit `deac4968`), independent `ticket-review` seat

Run id `RR87-1`, profile `ticket-review`, effort `high`. Rule-only review before dispatch; outside the `CodeReview.md` §5 count.

**verdict: CHANGES_REQUESTED**

The release clone: a `--no-hardlinks` clone of the checkout at `deac49681a917ba4900fd7e6f14fbe4448abd8bc`, with `586b90b10637d8c3bfb29e4ac5d219519660f91c` merged `--no-ff` (clean merge, `f5400ebc` in the clone); the moved scripts stand under `skills/johnny-project-takeover/scripts/` and `unreleased/` does not exist. Captures are in `.worktrees/87-rr-out/RR87-1_*`.

### What is correct

- Owner words: each of the six `owner_words` names a row that occurs once as a first cell of a table row, and its quote is in that row (script `RR87-1_a1.py`). Every Chinese quotation of the leaf is verbatim in the requirement file, the 2A option text in full included. Items A, B and C state answers T24-1A, 2A and 3A as the option texts of order item 0ae's row give them; reference sections 1 and 4 agree with 2A and 3A.
- Template: every fixed field and section of `modules/tickets/TEMPLATE.md` of the release clone is present, in order, as ticket 86's leaf has them; none is invented. The 狀態 row is `PLANNED` with no token, as for a ticket never dispatched.
- Boundary: `read_boundary` gives `DECLARED`. `evaluate_change` admits the nine paths as `CREATE` (and the script and reference as `MODIFY`) and refuses `skills/` paths, `.claude-plugin/`, `commands/`, `Workflow.md`, `CodeReview.md`, `AGENTS.md`, `README.md`, the leaves of tickets 83 and 86, `bundle/86-2/` and `bundle/87-1/` (`PATH_FORBIDDEN`), and another file of `release-edits/87/`, `release-edits/86/`, `doc/defects/` and `tests/conftest.py` (`CREATION_NOT_AUTHORIZED`).
- Ownership in the release clone: `lookup` prints `CANDIDATE` for tickets 18, 65 and 66 and `LOOKUP PASS 3`; `map --check` prints `MAP OK 281`; `gate --base deac4968 --candidate <merge>` and `gate` from the merge to a commit of the seat's nine files both print `OWNERSHIP PASS`.
- Lint of the release clone: the draft gives `BAD_VALUE base` and `BAD_VALUE branch` only; a copy with both filled gives `LINT PASS`; with `--ticket` and a probe leaf carrying `dispatch=sha256:` of that copy, `LINT PASS`, and with a wrong digest `STATE_DIGEST`, so the cell L1 check is live.
- Manifest by my own script against spec-bundle.md sections 2 and 3: schema 3 keys and types; 19 cases in the two acceptance files and 19 sentences, none twice, none missing; the 19 mutations name 17 distinct existing cases; all 27 texts within V13; every `tests` and `data` digest true; no CR byte, every file ends in LF, no byte-order mark.
- RED0 in the release clone with the bundle filled: `19 failed`, `RED VALID`; each failure is `AssertionError: the script does not exist` (19 of 19). `mypy --strict --python-version 3.11` clean on the three files; no `Any`, `cast` or `type: ignore`.
- Host independence by reading and running: no clock, sleep, date, locale, network, `CI` or `CLAUDE_EFFORT`; the helper drops every `GIT_` variable; no fixture commits, so no git identity is needed. Two tests set time limits: `run` (`timeout=300`, `tests/defect_record_support.py` line 112) and `git` (`timeout=120`, line 143). No test depends on order.
- Prototype (`RR87-1_proto.py`, written from the reference only): `19 passed`; each of M01 to M19 made by hand turns its case red (`RR87-1_mut.txt`), and none can be avoided by a correct implementation.
- Layout after the release with the seat's files committed: the generator makes `refs/heads/publication-0.6.0` at `c25dfa86b385d50ddbec2b45f19d05c6c03a62d3`, equal to `origin/publication-0.6.0` and to the pin in `.claude-plugin/marketplace.json`; `--verify-only` prints `verified c25dfa86…`. P1 as written: `423 passed, 1 skipped` (skip: no link on this host). `tests/test_governance_consistency.py`: `79 passed`; `test_ticket_status_pipeline.py` and `test_gate_index_pins.py`: `121 passed`. No test other than the ticket's own reads `release-edits/87/` (grep of `tests/`), so no further file has to be named before the dispatch.
- Kept edits: each old text occurs once in its target. Applied together with the two moves, `test_plugin_payload_boundary.py`, `test_governance_consistency.py` and `test_wave4_release.py` give `144 passed`. The new `CodeReview.md` bullet points to the reference and adds no fence; `integrate.py` and `rework_report.py` read only fenced blocks (`FENCE_OPEN` in both), so a plain `defect-gate:` line before `review-verdict` changes neither. The `AGENTS.md` line adds one standard place to the target sources.
- The record's sets: the gates are the five of T24 (1) plus `NO_GATE`; the twelve kinds are the rows of "Defect categories" of `review-checks.md` in order, plus `UNLISTED`. Keys kept with a reason: `where` (the fix's reviewer must find the defect to check its gate, 3A), `seen_on` (lets that reviewer compare with the integration, 2A), `schema` (as the manifest), `found` (2A), `kind` (T24 (3)).
- The count: cell R1's command on the release clone prints `TOTAL records=0 integrated=40 per_integrated=0.000`, exit 0 (ticket 86 still `IN_PROGRESS` there). `{tmp}` is a fresh empty directory per `run` command (spec-bundle.md 5.5) and only R1 of group `checks` uses it, so R1 reads no mypy cache.
- Linux CI by reading: all paths in tests are built with `pathlib`, names on the command line use `/`, fixtures are written as bytes with LF, the git fault test sets `GIT_CEILING_DIRECTORIES` to `tmp_path`, files are mode 100644 and run through `python`.
- Decomposition and profile: `ticket-decomposition.md` gives `READY_LOW_MODEL` (one closure, one owner, one script, a finite matrix, no open design decision once item D is decided); selection rule 2 of the runbook gives `implementation-standard` with `ticket-review`; effort `high` matches `usage-expectation.json` and bundles `85-1` to `86-2`.
- Decision 10's precondition: the checkout already has `refs/heads/publication-0.6.0` at `c25dfa86…`.
- Drafting choices where no rule decided: the folder (in effect decided by ticket 86's `test_no_file_is_left_under_unreleased` and the payload tests, with ticket 84's precedent); the kinds (`TEMPLATE.md` cites the table and names an unlisted class); only `INTEGRATED` (the template's eight states); `seen_on` not after the id's day (the id is the day of writing); 500 characters, a missing directory as a usage error, the review line in §3. None changes what the owner gets, so none is a question. The optional schema 3 key belongs to the reopening of ticket 83, which this ticket does not build.

### Findings

| Id | Severity | Drift (T21) | Location | Finding |
| --- | --- | --- | --- | --- |
| S87R1-01 | major | (c) | leaf header row, owner words, decisions 1 and 8, Not in this ticket; manifest `owner_words` | The leaf still words item D as a question to the owner; the owner decided it on 2026-12-22 (order item 0ai (4)), and neither the leaf nor `owner_words` quotes that answer. |
| S87R1-02 | minor | (c), (a) | leaf decisions preamble, 4 and 6, What the owner will see, 完成定義 RED and LOOKUP | Stale bundle numbers (`86-1`) and the drafting seat's probe results written where the evidence belongs; one owner line says every count is 0 with no record, which the number of integrated tickets is not. |
| S87R1-03 | minor | (b) | reference sections 2, 3, 6 and 7 | Five points are not decidable from the reference alone: where `ID_REPEATED` stands, whether `seen_on` is compared when the id is invalid, whether `true` or non-ASCII digits are valid, whether the state cell is trimmed, and what `count` prints when a leaf cannot be read. |
| S87R1-04 | minor | (b) | `tests/test_defect_record_check.py` | Plausible wrong implementations pass every case: `found` holding a review value other than `REVIEW_NOTE`, `schema` `true`, an id with a fourth digit, a day in full-width digits (my first prototype accepted the last one). |
| S87R1-05 | major | (a), (b) | manifest `sentences` and `not_built` | Sentence of `test_no_record_gives_zero_counts` is untrue; one suggests money is screened; seven use terms a non-engineer cannot follow; no `not_built` entry says that the refusal of a fix ticket without a failing case is checked by hand until ticket 83 is reopened. |
| S87R1-06 | minor | (b) | leaf 完成定義, E1 | E1 does not require V1, the cell that proves the owner-visible promise that 0.6.0 does not change; ticket 86's E1 requires it. |
| S87R1-07 | minor | (b) | leaf decision 2 | The next release must apply the `CodeReview.md` edit and move the reference in one commit; the leaf does not say so, and applied alone the edit turns two payload tests red (measured). |

### S87R1-01: item D is decided

Order item 0ai (4) ("票87選A"): ticket 87 stays as drafted; item D is built later as a reopening of ticket 83; until then the control plane checks it by hand. Leaf, exact replacements:

1. Old:

```text
order items 0ac (1), 0ae (3) and 0af）
```

   New:

```text
order items 0ac (1), 0ae (3), 0af and 0ai (4)）
```

2. Old:

```text
of the harness's own tickets only T23 stage 1 and the ticket of T24 are built, "因為它小，而且就是量穩定度的工具" (the option's words).
```

   New:

```text
of the harness's own tickets only T23 stage 1 and the ticket of T24 are built, "因為它小，而且就是量穩定度的工具" (the option's words).
- row "Owner answer 2026-12-22 (after the initial code review of ticket 86: the route of the two ticket defects, the push of the development `main`, ticket 87; "派，票87選A", "問題1.2照建議")": "票87選A" (order item 0ai (4)): ticket 87 stays as drafted and builds the record, its checker, the reviewer's line on the gate entry and the count; the refusal by the bundle lint of a fix ticket that names a record and holds no failing case is built later as a reopening of ticket 83, and until then the control plane checks that by hand.
```

3. Old:

```text
The owner asked for "one small ticket" (order item 0ac (1)); the brief directs that the first one is drafted, the one that gives the record, its checker and the count, and that the rest is described exactly; decision 4 is that description, and the choice is a question to the owner.
```

   New:

```text
The owner's answer "1A" chose one small ticket (order item 0ac (1)); the brief directs that the first one is drafted, the one that gives the record, its checker and the count, and that the rest is described exactly; decision 4 is that description. The owner decided so on 2026-12-22 (order item 0ai (4), "票87選A"): this ticket stays as drafted, and item D is built later as a reopening of ticket 83.
```

4. Old:

```text
a change of the bundle format and of its lint, which ticket 83 owns (decisions 1 and 4).
```

   New:

```text
a change of the bundle format and of its lint, which ticket 83 owns (decisions 1 and 4). The owner decided so (order item 0ai (4)); until that reopening is integrated, the control plane checks by hand, when it freezes the bundle of a ticket that fixes a recorded defect, that the bundle holds a case that fails at the base.
```

5. Old:

```text
`owner_words` holds six quotations, each found in its row by the seat's script: the question "要做到穩定產出還缺什麼" and "1A" of the row of order item 0ac, "T24-1A", "2A" and "3A" of the row of order item 0ae, and "A" of the row of order item 0af.
```

   New:

```text
`owner_words` holds seven quotations, each found in its row: the question "要做到穩定產出還缺什麼" and "1A" of the row of order item 0ac, "T24-1A", "2A" and "3A" of the row of order item 0ae, "A" of the row of order item 0af, and "票87選A" of the row of order item 0ai.
```

Manifest: append this object to `owner_words` (the row is the first cell of the table row, byte for byte; checked once and quote in row):

```json
{
  "date": "2026-12-22",
  "source": "doc/requirements/active/2026/workflow-governance/REQ-20261120-044.md",
  "row": "Owner answer 2026-12-22 (after the initial code review of ticket 86: the route of the two ticket defects, the push of the development `main`, ticket 87; \"派，票87選A\", \"問題1.2照建議\")",
  "quote": "票87選A"
}
```

The `not_built` entry is in S87R1-05.

### S87R1-02: stale numbers and statements used as evidence

The leaf was drafted against bundle `86-1`; the dispatch base carries `86-2`. The probe narratives are the drafting seat's statements; 完成定義 should name what the seat and the control plane must produce. Leaf, exact replacements:

1. Old:

```text
so the frozen bundles `83-1` to `86-1` pass the lint unchanged
```

   New:

```text
so the frozen bundles `83-1` to `86-2` pass the lint unchanged
```

2. Old:

```text
a prototype result is the seat's statement, not evidence.
```

   New:

```text
a prototype result is the seat's statement, not evidence. The rule-only review RR87-1 repeated the checks it needed in a clone of `deac4968` with ticket 86's candidate `586b90b10637d8c3bfb29e4ac5d219519660f91c` merged, whose bundle is `86-2`; its results are its statements too, and the evidence is what the cells give at the dispatch base.
```

3. Old:

```text
The drafting seat's red, in the layout after the release: in the scratch clone it committed this leaf, the draft bundle and the map on top of the commit of bundle `86-1` (`map --write` printed `MAP WRITTEN 281`), filled `base` and `branch` of a copy of the manifest with that commit, `e56de5cf95e329ff4d544b2510007056968ae8a7` of the clone, and a branch name, and ran the moved runner's `red` from `skills/johnny-project-takeover/scripts/`: the lint passed, 19 cases were collected, `19 failed`, `RED VALID`, each with `AssertionError: the script does not exist`. The copy with `base` and `branch` filled printed `LINT PASS`; the draft with `<AT_DISPATCH>` prints `BAD_VALUE base` and `BAD_VALUE branch`, as every draft does until the control plane fills them.
```

   New:

```text
RED0 at the dispatch base is the evidence. Before it, the drafting seat and the rule-only review each ran the moved runner's `red` in a layout after the release, with `base` and `branch` filled in a copy of the manifest: 19 cases collected, `19 failed`, `RED VALID`, each with `AssertionError: the script does not exist`; those are statements. The draft with `<AT_DISPATCH>` prints `BAD_VALUE base` and `BAD_VALUE branch` at the lint, as every draft does until the control plane fills them.
```

4. Old:

```text
- **LOOKUP**: in the same clone, with this leaf in the index, `ticket_ownership.py lookup` printed `CANDIDATE` for tickets 18, 65 and 66 and, with the block filled, `LOOKUP PASS 3`; after the commit of the leaf and the map, `gate --base <the commit of bundle 86-1> --candidate HEAD` printed `OWNERSHIP PASS`.
```

   New:

```text
- **LOOKUP**: at the dispatch base the control plane runs `ticket_ownership.py lookup` for this leaf, which must print `CANDIDATE` for exactly tickets 18, 65 and 66 and `LOOKUP PASS 3`, and `map --check`, which must pass; a leaf committed after the draft can add a candidate (decision 1).
```

5. Old:

```text
shows its number of integrated tickets; with the prototype in the probe layout (ticket 86 still `IN_PROGRESS` there) its last line was `TOTAL records=0 integrated=40 per_integrated=0.000`.
```

   New:

```text
shows its number of integrated tickets, the `INTEGRATED` leaves of the index at the candidate (40 in the rule-only review's release clone, where ticket 86 is still `IN_PROGRESS`).
```

6. Old:

```text
gives the number of such defects per integrated ticket; with no record every count is 0.
```

   New:

```text
gives the number of such defects per integrated ticket; with no record every count of records is 0.
```

### S87R1-03: the reference, made decidable

Changes: `schema` row (`true` and `1.0` are not `1`); `id` and `seen_on` rows (ASCII digits; the comparison only when the id is valid); section 3 (`ID_REPEATED` after the lines of all records, in record order); section 6 (state cell trimmed); section 7 (a leaf that cannot be read prints nothing on standard output, as a git fault). My prototype follows the new text and passes the revised tests. Full new content of `data/defect-record.md` (installed to `doc/handoffs/2026/workflow-governance/release-edits/87/defect-record.md`), sha256 `b6ee57c510ea3f08d23bd38f562b13f7aae65abb4df6b017bda6030ced7bf071`:

```markdown
# Defect record

Every gate acts before a ticket is integrated. A defect record keeps a wrong behaviour that was seen after the ticket that brought it in was integrated, and the gate that should have refused it, so that how stable the output is can be counted and a gate that keeps missing one kind of defect can be found.

One script does this: defect_record.py, in the scripts folder of this skill. It is Python 3.11 with the standard library only. Exit codes are those of every gate script: `0` pass, `1` red, `2` tool fault, `3` usage error.

    python defect_record.py check RECORD...
    python defect_record.py count --records DIR --repo DIR

## 1. What counts

A record is written for wrong behaviour that was seen after the ticket that brought it in was integrated: in use, after a deployment, or while a later ticket was worked on. A finding of a review that asks for a stronger guard where the behaviour is right (a hardening note) is not a defect: it stays a carried row of the requirement, and it gets no record. Neither does a finding that a review or a gate made before the integration of the ticket it is about, because the gate then did its work.

A program holds this line only in part. The field `found` has one value for each of the three ways above and none for a review, so a record cannot say that a review found it. Whether the behaviour is wrong, and whether it was seen after the integration, are judged by whoever writes the record and checked by the review of the ticket that fixes it (section 5).

## 2. The record

A record is one file. In a project it stands at

    doc/defects/<year>/<id>.json

where `<year>` is the four digits of the date in its id. The command `count` reads every record below one directory, so another place works the same way.

The file is one JSON object, UTF-8 without a byte-order mark. A key given twice, and the constants `NaN`, `Infinity` and `-Infinity`, make the file invalid. It has exactly these keys:

| Key | Type | Value |
| --- | --- | --- |
| `schema` | integer | `1`; `true` and `1.0` are not `1` |
| `id` | string | `DEF-YYYYMMDD-NNN` in ASCII digits: the day the record is written, a day of the calendar, then a number from `001` to `999`; the file's name is the id followed by .json |
| `seen_on` | string | the day the behaviour was seen, `YYYY-MM-DD` in ASCII digits, a day of the calendar and, when the id is valid, not after the day of the id |
| `found` | string | `IN_USE`, `AFTER_DEPLOYMENT` or `LATER_TICKET` (section 1) |
| `where` | string | a text: where it was seen, such as a commit, a deployment, a page or a ticket |
| `what` | string | a text: the wrong behaviour that was seen |
| `introduced_by` | string or `null` | the ticket leaf of the ticket that brought the defect in, or `null` when that is not known |
| `gate` | string | the gate that should have refused it: `ACCEPTANCE_TESTS`, `RULE_ONLY_REVIEW`, `CODE_REVIEW`, `FLOOR`, `READ_BACK`, or `NO_GATE` when no gate covers this kind of defect |
| `kind` | string | the kind of defect (below) |
| `missed_because` | string | a text: why the gate did not refuse it |
| `fixed_by` | string or `null` | the ticket leaf of the ticket that fixes it, or `null` until that ticket is written |

`FLOOR` is the ordinary floor of a website that a skeleton ticket sets (requirement theme T23); `READ_BACK` is the read-back that the owner confirms before a dispatch.

**The kinds** are the rows of the table "Defect categories" of review-checks.md, in its order, and one more: `PATH_IDENTITY`, `MISSING_VALUES`, `AUTHORIZATION_BYPASS`, `TOKEN_PARSING`, `ERROR_CODE_CONSISTENCY`, `EXCEPTION_BEHAVIOR`, `TEST_TRUTHFULNESS`, `XSS_PRIVILEGED_JS`, `UI_CRAFT`, `TASK_WORKTREE_BINDING`, `ADAPTIVE_PROFILE`, `POC_STAGING_ANCESTRY`, and `UNLISTED` for a defect of no row.

**A text** is a string that is not blank, has no white space at either end, is at most 500 characters (Unicode code points) long, and holds no character of the Unicode general categories `Cc`, `Cf`, `Co`, `Cs`, `Cn`, `Zl` and `Zp`, so no line break, tab or invisible format character. It is written in the language the project's owner reads; no program reads it.

**A ticket leaf** is a string that is not empty, whose only separator is the forward slash, that holds no backslash, no control character and no `:`, that does not start with a slash, that has no empty, `.` or `..` segment, whose first two segments are `modules` and `tickets`, that has at least one more segment between them and the last one, and whose last segment ends in .md and is not README.md. The script does not look for the file.

**What a record does not hold**: an amount of money, a secret or personal data, and, in a repository that is not the project itself, the name of another project. No program checks this; whoever writes the record does, and the review checks it.

## 3. check

Judges each RECORD, a path to one record file, in the order given. For each it prints, in this order, one line per red:

    RECORD_INVALID <record>: <reason>
    KEY_UNKNOWN <record>: <key>
    KEY_MISSING <record>: <key>
    VALUE_INVALID <record>: <key>: <reason>
    NAME_MISMATCH <record>: the file name is not <id>.json

`RECORD_INVALID` is a file that is not UTF-8, starts with a byte-order mark, is not JSON, repeats a key, holds a non-finite constant, or is not one object; it is then the only line of that record. `KEY_UNKNOWN` comes once per key that the table does not define, in the order of the file, and `KEY_MISSING` once per key of the table that is absent, in the order of the table. `VALUE_INVALID` comes once per key of the table that is present and breaks its rule, in the order of the table; `seen_on` after the day of the id is such a line. `NAME_MISMATCH` comes only when the id is valid. When every record has been judged, after the lines above of all the records, each record whose valid id is the id of an earlier record of the same run gives one more line, in the order of the records:

    ID_REPEATED <record>: <id> is also the id of <earlier record>

The last line is `RECORDS PASS <n>`, where `<n>` is the number of records (exit 0), or `RECORDS FAIL (<k>)`, where `<k>` is the number of red lines (exit 1). A record that cannot be read is a fault (section 7).

A record is named as it was given on the command line. In a line, each character that Python's `str.isprintable` refuses is written as its `unicode_escape` form, so a line is always one line.

## 4. When records are written

The control plane writes a record when it learns of a defect of section 1, and fills in every key but `fixed_by`, which stays `null`. It fills in the gate itself; the owner does not confirm each record. A change goes to the ticket that owns the feature (ticket-ownership.md section 5), so the ticket that fixes a defect is usually a reopening of the ticket that owns the feature. When the control plane writes that ticket, it sets `fixed_by` to its leaf. Writing a record, setting `fixed_by` and correcting the gate after the review (section 5) are changes of the record that this rule gives to the control plane. Each record is checked with `check` before it is committed.

## 5. Who checks the gate

The independent review seat of the ticket that fixes a defect checks the record's `gate`.

1. The request of the first code review of that ticket's closure revision holds one line for each record whose `fixed_by` names the ticket:

        defect_record: <repository path of the record>

2. The reviewer reads the record, the defect and the gates that the ticket in `introduced_by` passed, and writes in its review section, before the section's `review-verdict` block, one line for each record of the request:

        defect-gate: <id> CONFIRMED
        defect-gate: <id> CORRECTED <gate>

   `CONFIRMED` says that the record's gate is the gate that should have refused the defect. `CORRECTED` names the gate that should have, one value of the table.
3. After a `CORRECTED` line the control plane sets the record's `gate` to that value and runs `check` again.

A program holds the form of the record and the closed set of gates. Whether the gate is right is the reviewer's judgement, and no program checks that the request or the section holds the line.

## 6. count

Counts the records per gate and per kind, and the records per integrated ticket.

`--records` is a directory. Every entry below it, at any depth, whose name ends in .json and that is a file is a record; no other file is read. The records are judged as `check` judges them, `ID_REPEATED` included, in code-point order of their paths below the directory, written with forward slashes; a record is named by that path.

`--repo` is the work tree of a git repository. Its integrated tickets are the ticket leaves of `git ls-files -z -s -- modules/tickets` whose mode is `100644` or `100755` (the leaves of ticket-ownership.md section 1), read from the work tree as UTF-8 with each undecodable byte replaced, whose 狀態 row says `INTEGRATED`: the first table row whose first cell is exactly `狀態` has a second cell that, with the white space at both ends removed, starts with `` `INTEGRATED` ``.

It prints, on standard output, in this order:

    GATE <gate> records=<n>              one line per gate, in the order of the table
    KIND <kind> records=<n>              one line per kind, in the order of the list
    REPEAT <gate> <kind> records=<n>     one line per gate and kind that two or more records share
    TOTAL records=<n> integrated=<t> per_integrated=<r>
    <one line per red>

Only the records without a red are counted. `REPEAT` lines stand in the order of the gates, then of the kinds; a gate that missed the same kind twice is the one to strengthen. `<t>` is the number of integrated tickets and `<r>` is `<n>` divided by `<t>`, written with three decimals (Python's `format(n / t, ".3f")`), or `none` when `<t>` is `0`. The red lines are those of section 3, without the last line of `check`.

A directory without a record gives every count `0`, no `REPEAT` line, and exit 0.

## 7. Faults and usage

Exit 2, with the reason on standard error as one line `input fault: <reason>`: a record that cannot be read; a git query that fails, among them a `--repo` that is not in a git repository; a leaf that cannot be read; and any unexpected error. A fault is never a red and never a pass. `check` judges every other record and, when it found no red, ends with `RECORDS FAULT (<f>)`, where `<f>` is the number of faults; a red before or after a fault still exits 1. `count` with a git fault or a leaf that cannot be read prints nothing on standard output; with a record that cannot be read it prints its lines and exits 2 when it found no red.

Exit 3, with a line that starts with `usage:` on standard error and nothing on standard output: no command or an unknown command; `check` without a record, or with an argument that starts with `-` or is blank; `count` with an option that is missing, unknown, given twice or without its value, an extra argument, or a `--records` or `--repo` that is not a directory.

## 8. Not here

- A key of the spec bundle by which the ticket that fixes a defect names its record, and the lint's refusal of such a bundle that has no acceptance case failing at the base: they change the bundle format and its lint, spec-bundle.md and spec_bundle_lint.py.
- The floor of requirement theme T23 and its tools.
- A check that the review request or the review section holds the lines of section 5.
```

### S87R1-04: four more refusals in the check tests

Unified diff of `tests/test_defect_record_check.py` (new sha256 `4622826b8e039a17c30103ac7998186c9217b99a77695edc60a514dfb4082ec5`). Type-checked (`mypy --strict --python-version 3.11`: `Success: no issues found in 3 source files`) and run in the release clone: with my first prototype (`\d` in its patterns) `test_a_day_that_is_not_a_day_of_the_calendar_is_refused` failed; with the corrected prototype `19 passed`; each of M01 to M19 still turns its case red; a prototype that accepts `schema` `true` or `found` `CODE_REVIEW` fails `test_a_value_outside_its_closed_set_is_refused`. The revised bundle filled in a copy: `LINT PASS` with and without `--ticket`; `red`: `19 failed`, `RED VALID`.

```diff
--- a/doc/handoffs/2026/workflow-governance/bundle/87-1/tests/test_defect_record_check.py
+++ b/doc/handoffs/2026/workflow-governance/bundle/87-1/tests/test_defect_record_check.py
@@ -46,6 +46,8 @@
         write_record(tmp_path, record(2, kind="missing_values")).name,
         write_record(tmp_path, record(3, found="REVIEW_NOTE")).name,
         write_record(tmp_path, record(4, schema=2)).name,
+        write_record(tmp_path, record(5, found="CODE_REVIEW")).name,
+        write_record(tmp_path, record(6, schema=True)).name,
     ]
     result = run(["check", *names], tmp_path)
     assert result.code == 1, result.stdout
@@ -54,7 +56,9 @@
         f"VALUE_INVALID {names[1]}: kind",
         f"VALUE_INVALID {names[2]}: found",
         f"VALUE_INVALID {names[3]}: schema",
-        "RECORDS FAIL (4)",
+        f"VALUE_INVALID {names[4]}: found",
+        f"VALUE_INVALID {names[5]}: schema",
+        "RECORDS FAIL (6)",
     ]
 
 
@@ -110,6 +114,8 @@
         write_record(tmp_path, record(4, seen_on="2026-12-22")).name,
         write_record(tmp_path, record(5, seen_on="20261220")).name,
         write_record(tmp_path, record(6, seen_on="2026-12-21")).name,
+        write_record(tmp_path, record(7, id="DEF-20261221-0071")).name,
+        write_record(tmp_path, record(8, seen_on="２０２６-12-20")).name,
     ]
     result = run(["check", *names], tmp_path)
     assert result.code == 1, result.stdout
@@ -119,7 +125,9 @@
         f"VALUE_INVALID {names[2]}: seen_on",
         f"VALUE_INVALID {names[3]}: seen_on",
         f"VALUE_INVALID {names[4]}: seen_on",
-        "RECORDS FAIL (5)",
+        f"VALUE_INVALID {names[6]}: id",
+        f"VALUE_INVALID {names[7]}: seen_on",
+        "RECORDS FAIL (7)",
     ]
 
 
```

Manifest: `tests[1].sha256` and `data[0].sha256` become:

```json
{
  "tests[1].sha256": "4622826b8e039a17c30103ac7998186c9217b99a77695edc60a514dfb4082ec5",
  "data[0].sha256": "b6ee57c510ea3f08d23bd38f562b13f7aae65abb4df6b017bda6030ced7bf071"
}
```

`mutations` do not change: each names the same case and its change still turns it red.

### S87R1-05: sentences and not_built

Manifest: these entries of `sentences` get these texts (the cases do not change):

```json
[
  {
    "case": "tests/test_defect_record_check.py::test_a_missing_or_an_unknown_key_is_refused",
    "text": "紀錄少了一個規定的欄位，或多了一個規定以外的欄位，檢查程式各印一行指出來，並拒絕這筆紀錄。"
  },
  {
    "case": "tests/test_defect_record_check.py::test_a_file_that_is_not_one_json_object_is_refused",
    "text": "檔案的文字編碼不對、開頭多了看不見的記號、格式寫壞、同一個欄位寫了兩次、含有無效的數值，或內容不是單獨一筆紀錄時，檢查程式都拒絕。"
  },
  {
    "case": "tests/test_defect_record_check.py::test_the_file_name_must_be_the_id",
    "text": "檔名和紀錄編號不一致時，檢查程式拒絕，並寫出檔名應該是什麼。"
  },
  {
    "case": "tests/test_defect_record_check.py::test_a_day_that_is_not_a_day_of_the_calendar_is_refused",
    "text": "編號裡的日期不是日曆上的一天、序號是 000 或編號寫法不對，或看到的日期不是日曆上的一天、寫法不對、晚於寫紀錄的那天，檢查程式都拒絕；看到和記錄是同一天則通過。"
  },
  {
    "case": "tests/test_defect_record_check.py::test_a_ticket_that_is_not_a_ticket_leaf_is_refused",
    "text": "帶進缺陷的票或修正的票，若寫的不是某個功能資料夾裡一張票的檔案位置，例如寫成說明檔、位置寫法不對、少了功能資料夾、不在票的資料夾裡、空白或寫成數字，檢查程式拒絕；程式不去找那張票在不在。"
  },
  {
    "case": "tests/test_defect_record_check.py::test_a_usage_error_exits_3_and_prints_nothing",
    "text": "指令或參數寫錯時，例如紀錄資料夾不存在，程式不印出任何結果，只提示正確的用法。"
  },
  {
    "case": "tests/test_defect_record_count.py::test_no_record_gives_zero_counts",
    "text": "一筆紀錄都沒有時，各關卡、各種類和總筆數都是 0，已整合的票數照實列出；沒有已整合的票時，平均那一欄寫 none，表示無法平均。"
  },
  {
    "case": "tests/test_defect_record_count.py::test_only_leaves_whose_state_is_integrated_are_counted",
    "text": "只有狀態寫著已整合的票才算已整合；重開的票、其他狀態的票、說明檔、範本、還沒加入版本庫的草稿，以及票資料夾以外的檔案都不算。"
  },
  {
    "case": "tests/test_defect_record_count.py::test_a_malformed_record_is_listed_and_not_counted",
    "text": "格式有問題的紀錄不算進數字，它的問題列在統計數字之後，程式也回報這次沒有通過。"
  },
  {
    "case": "tests/test_defect_record_count.py::test_only_files_whose_name_ends_in_json_are_read",
    "text": "紀錄資料夾裡只讀副檔名是 json 的紀錄檔；說明檔、筆記這類其他檔案和資料夾不會被讀，也不影響統計。"
  }
]
```

`not_built` becomes (entries 0, 1 and 2 changed, 3 to 7 unchanged):

```json
[
  "修正票指名一筆缺陷紀錄卻沒有一個先失敗的測試時，這次還不會被自動拒絕：這件事之後重開票 83 來做，在那之前由控制面逐張用人工檢查。",
  "這次不發佈：程式和說明先放在開發版本庫裡一個等待發佈的資料夾，等 0.6.0 之後的下一版發佈時才搬進插件；已發佈的 0.6.0 不變。",
  "這次不改審查規則和專案入口檔的文字：要加的兩段先寫好放著，下一版發佈時才套用；在那之前，控制面照這次寫好的說明，把要核對的缺陷紀錄寫進修正票的審查要求。",
  "這次沒有程式檢查審查要求和審查紀錄裡有沒有核對關卡的那一行；關卡填得對不對，由修正票的獨立審查判斷。",
  "一筆缺陷是不是真的錯誤行為、是不是整合後才看到，程式不判斷；由寫紀錄的控制面判斷，修正票的審查核對。",
  "紀錄裡不能寫金額、秘密、個人資料或其他專案的名字，程式不檢查，由寫紀錄的人和審查把關。",
  "這次不做第 23 條的普通底線和它的工具，也不做席位成本規則那張票和重開的票 84。",
  "這個版本庫目前沒有任何缺陷紀錄，這次也不補記過去的缺陷；整合以前照舊由控制面手動記。"
]
```

All 27 texts pass V13 (my script). Revised manifest: `doc/handoffs/2026/workflow-governance/bundle/87-1/manifest.json`, sha256 `ed2eea5976f404c6a628068667ffdf46fcaf996ef32e1d8506034d0af375d9ba`, with `base` and `branch` still `<AT_DISPATCH>`; it equals the original with S87R1-01, S87R1-04 and S87R1-05 applied and nothing else.

### S87R1-06: E1 requires V1

1. Old:

```text
--require-cell M01 --require-cell R1 --require-cell F1`
```

   New:

```text
--require-cell M01 --require-cell V1 --require-cell R1 --require-cell F1`
```

### S87R1-07: what the next release does in one commit

1. Old:

```text
the paragraph on an unexpected error (the three tests above); deletes the folder.
```

   New:

```text
the paragraph on an unexpected error (the three tests above); deletes the folder. The two moves and the edit of `CodeReview.md` go in one commit: that edit names the reference at its new path, and applied alone it turns `test_every_path_shaped_token_resolving_nowhere_is_declared` and `test_the_committed_payload_is_closed` of `tests/test_plugin_payload_boundary.py` red (measured by the rule-only review).
```

### Revised files

The files under `.worktrees/87-rr-out/RR87-1_new/` equal the section's fixes applied to the files of `deac4968`, and nothing else:

- `doc/handoffs/2026/workflow-governance/bundle/87-1/manifest.json`: sha256 `ed2eea5976f404c6a628068667ffdf46fcaf996ef32e1d8506034d0af375d9ba`
- `doc/handoffs/2026/workflow-governance/bundle/87-1/data/defect-record.md`: sha256 `b6ee57c510ea3f08d23bd38f562b13f7aae65abb4df6b017bda6030ced7bf071`
- `doc/handoffs/2026/workflow-governance/bundle/87-1/tests/test_defect_record_check.py`: sha256 `4622826b8e039a17c30103ac7998186c9217b99a77695edc60a514dfb4082ec5`
- `modules/tickets/workflow-governance/87-defect-after-integration.md`: sha256 `addf4ba5c3f1e8d129f104859c79f32e31d708b07b67b62b9568ccf0ec8461ca`

The leaf there is given whole for convenience (prose fixes S87R1-01, -02, -06, -07); its two blocks are unchanged. No CR byte; each ends in LF.

### Sentences and fixed strings replaced

| Case or place | Old | New | Reason |
| --- | --- | --- | --- |
| `test_a_missing_or_an_unknown_key_is_refused` | 紀錄少了一個欄位，或多了一個沒有定義的欄位（例如金額），檢查程式各印一行指出來，並拒絕這筆紀錄。 | 紀錄少了一個規定的欄位，或多了一個規定以外的欄位，檢查程式各印一行指出來，並拒絕這筆紀錄。 | the example suggests money is screened; it is not |
| `test_a_file_that_is_not_one_json_object_is_refused` | 檔案不是 UTF-8、開頭有位元組順序記號、不是 JSON、同一個欄位寫了兩次、含有 NaN，或不是一個物件，檢查程式都拒絕。 | 檔案的文字編碼不對、開頭多了看不見的記號、格式寫壞、同一個欄位寫了兩次、含有無效的數值，或內容不是單獨一筆紀錄時，檢查程式都拒絕。 | UTF-8, JSON, NaN and byte-order mark are engineer terms |
| `test_the_file_name_must_be_the_id` | 檔名不是紀錄編號加上 .json 時，檢查程式拒絕，並寫出檔名應該是什麼。 | 檔名和紀錄編號不一致時，檢查程式拒絕，並寫出檔名應該是什麼。 | file extension removed |
| `test_a_day_that_is_not_a_day_of_the_calendar_is_refused` | 編號裡的日期不是日曆上的一天、序號是 000，或看到的日期不是日曆上的一天、寫法不對、晚於寫紀錄的那天，檢查程式都拒絕；看到和記錄是同一天則通過。 | 編號裡的日期不是日曆上的一天、序號是 000 或編號寫法不對，或看到的日期不是日曆上的一天、寫法不對、晚於寫紀錄的那天，檢查程式都拒絕；看到和記錄是同一天則通過。 | covers the added id case of S87R1-04 |
| `test_a_ticket_that_is_not_a_ticket_leaf_is_refused` | 帶進缺陷的票或修正的票，若不是 modules/tickets 底下某個功能資料夾裡的 .md 票檔，例如是 README、用反斜線、含 ..、少一層資料夾、開頭是斜線或磁碟代號、空字串或數字，檢查程式拒絕。 | 帶進缺陷的票或修正的票，若寫的不是某個功能資料夾裡一張票的檔案位置，例如寫成說明檔、位置寫法不對、少了功能資料夾、不在票的資料夾裡、空白或寫成數字，檢查程式拒絕；程式不去找那張票在不在。 | paths and symbols a non-engineer cannot follow; adds that the ticket is not looked up, which the case proves |
| `test_a_usage_error_exits_3_and_prints_nothing` | 指令或參數寫錯時，程式的結束碼是 3，一般輸出什麼都不印，只在錯誤輸出印出用法。 | 指令或參數寫錯時，例如紀錄資料夾不存在，程式不印出任何結果，只提示正確的用法。 | exit code and output streams are engineer terms |
| `test_no_record_gives_zero_counts` | 一筆紀錄都沒有時，每個數字都是 0；沒有已整合的票時，平均那一欄寫 none。 | 一筆紀錄都沒有時，各關卡、各種類和總筆數都是 0，已整合的票數照實列出；沒有已整合的票時，平均那一欄寫 none，表示無法平均。 | untrue: the number of integrated tickets is not 0 |
| `test_only_leaves_whose_state_is_integrated_are_counted` | 只有狀態列寫 INTEGRATED 的票檔算已整合；重開的票、其他狀態、README、範本、不在版本庫索引裡的草稿和票資料夾以外的檔案都不算。 | 只有狀態寫著已整合的票才算已整合；重開的票、其他狀態的票、說明檔、範本、還沒加入版本庫的草稿，以及票資料夾以外的檔案都不算。 | INTEGRATED, README and index are engineer terms |
| `test_a_malformed_record_is_listed_and_not_counted` | 格式有問題的紀錄不算進數字，它的問題列在統計之後，結束碼表示有問題。 | 格式有問題的紀錄不算進數字，它的問題列在統計數字之後，程式也回報這次沒有通過。 | exit code is an engineer term |
| `test_only_files_whose_name_ends_in_json_are_read` | 紀錄資料夾裡檔名不是 .json 結尾的檔案不會被讀，也不影響統計。 | 紀錄資料夾裡只讀副檔名是 json 的紀錄檔；說明檔、筆記這類其他檔案和資料夾不會被讀，也不影響統計。 | a folder is not read either; the rule is by the file's type |
| `not_built[0]` | 這次不改規格包的格式和它的檢查工具：修正票在規格包裡指名缺陷紀錄、沒有對應的先失敗測試就被拒絕，這兩件屬於票 83，要重開票 83 來做，票裡寫好了做法。 | 修正票指名一筆缺陷紀錄卻沒有一個先失敗的測試時，這次還不會被自動拒絕：這件事之後重開票 83 來做，在那之前由控制面逐張用人工檢查。 | must say that the refusal is checked by hand until ticket 83 is reopened (order item 0ai (4)) |
| `not_built[1]` | 這次不發佈：程式和說明先放在開發版本庫的 release-edits 87 資料夾，等 0.6.0 之後的下一版發佈時才搬進插件；已發佈的 0.6.0 不變。 | 這次不發佈：程式和說明先放在開發版本庫裡一個等待發佈的資料夾，等 0.6.0 之後的下一版發佈時才搬進插件；已發佈的 0.6.0 不變。 | folder name removed |
| `not_built[2]` | 這次不改 CodeReview 和入口檔 AGENTS 的規則文字：要加的兩句先寫好放著，下一版發佈時才套用；在那之前，修正票的審查要求由控制面照說明第 5 節寫進去。 | 這次不改審查規則和專案入口檔的文字：要加的兩段先寫好放著，下一版發佈時才套用；在那之前，控制面照這次寫好的說明，把要核對的缺陷紀錄寫進修正票的審查要求。 | file names and section number removed |

The other nine sentences and five `not_built` entries are true of their tests or of the leaf's "Not in this ticket", no wider than the test proves, and readable; `none` and `git` stay because the owner sees them printed or knows them.

### Questions only the owner can answer

None. Item D is decided (order item 0ai (4)); no drafting choice changes what the owner gets.

### What no program checks (stated in the leaf and kept)

- whether a behaviour is wrong and was seen after integration (2A beyond the closed set of `found`);
- whether the gate is right, and whether the review request and the review section hold the lines (3A);
- the content of a record (money, secrets, personal data, other projects' names);
- until ticket 83 is reopened, that a fix ticket's bundle holds a case that fails at the base (by hand, order item 0ai (4)).

### Residue

- Cases a plausible wrong implementation still passes after S87R1-04, each judged too costly for its risk: a leaf with a control character; a text with a character of `Zl`, `Zp`, `Co`, `Cs` or `Cn` (only `Cc` and `Cf` are tested); the placement of `ID_REPEATED` among other reds (decided by the new text, not tested); a leaf entry of mode `120000`; records not sorted, which a Windows file system hides and Linux may show.
- The fixture texts speak of a cart total that shows no `0`; that is no amount of money (order item 0p).
- The review record's paragraph "The question the drafting seat leaves for the owner" is the control plane's file and is stale after order item 0ai; I did not change it.
- The manifest's `seat.model` names a model because schema 3 requires it; no fix text names one.
- Scratch removed; no process of this run left.

## Revision02: the exact fixes applied (control plane, 2026-12-22)

Under the strict tier the control plane applied the seven fixes of `RR87-1` word for word, and there is no further rule-only round (L-19).

- The four files the reviewer left whole under `.worktrees/87-rr-out/RR87-1_new/` were copied in unchanged, after each was hashed against the digest the section gives (the manifest `ed2eea59…`, the reference `b6ee57c5…`, the test file `4622826b…`, the leaf `addf4ba5…`); none holds a CR byte and each ends in a line break. The control plane read the diff of each against revision01: the test file gains four refusals in two cases; the reference changes six lines; the manifest gains a seventh entry of `owner_words` ("票87選A"), two new digests, ten sentences and three entries of `not_built`; the leaf changes thirteen lines.
- Then, as the control plane's own part of a new revision: the leaf's rows "Agent Context binding" and "Closure revision" say revision02, the manifest's `ticket.revision` is 2, and the index row says revision02. The manifest's sha256 is now `1fb41cb64917efd2cd8dd8c4c0fdd2aa7a7b9624d1823af646a028b8b4f43aec`, with `base` and `branch` still `<AT_DISPATCH>`.
- Checked after the change: the digest of every `tests` and `data` entry is that of its file; each of the seven `owner_words` rows occurs once as a first cell in the requirement file and holds its quotation; `lookup` on the leaf prints `LOOKUP PASS 3` and `map --check` prints `MAP OK 281`. The lint, the red rule at the base and the read-back are run when the base is filled, after ticket 86 is integrated.
- The reviewer's residue (cases a wrong implementation could still pass, judged too costly for their risk) is carried with the ticket's code review.

### Token use before the dispatch

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting, revision01 (`D87-1`) | 97 | 24031853 | 124888 | no expectation is recorded for a drafting seat |
| Rule-only review of revision01 (`RR87-1`) | 81 | 12877600 | 98683 | within (110000 output, 23000000 processed) |

## Read-back of revision02 (the owner's answer)

Bundle `87-1` was frozen before the read-back, after the release of 0.6.0 was closed (ticket 86's SOP step 8): the manifest's `base` is `250ef4d46ee0c6b2154fb04a7d030dc5969978a3`, a commit of `cp/wave3` that holds the leaf of revision02 (`PLANNED`) and the bundle, and its `branch` is `cp/wave3-87-defect-record`; no other byte of the bundle changed (commit `f541ca67`). The manifest's sha256 is `213788f689a985d252e16448c3c6b45ebbc4a83c2367775ab36c553e99c1df36`, and the lint gives `LINT PASS`.

The read-back was made by the released script, the first made by it and not by hand: `spec_bundle_readback.py show` printed `READBACK WRITTEN sha256=8b50c366e3bca9870d202790821db2402a3dbeac2cecb77bd8840d08f9c4c8e4` (82 lines, 9124 bytes; seven rows of the owner's words, nineteen of what will be built, eight of what will not; the line on ownership "新票（基準提交裡票的狀態列寫 PLANNED，沒有重開註記）"). The message to the owner (2026-12-29) held the file's rows as the script wrote them and said first that any reply counts as the confirmation. The owner asked what a read-back was; the control plane answered in a few lines with a summary of three sentences written by hand and marked as its own. The owner answered on 2026-12-29: "派" (`REQ-20261120-044`, order item 0as). It is the confirmation and asks for no change of the bundle.

## Dispatch of revision02

**The confirmation record** `doc/handoffs/2026/workflow-governance/bundle/87-1.confirmation.json` was written by the released script: `spec_bundle_readback.py record` printed `RECORD WRITTEN sha256=213788f689a985d252e16448c3c6b45ebbc4a83c2367775ab36c553e99c1df36`; it quotes the owner's answer whole and names the row that records it.

**The working copy.** The control plane made `.worktrees/slot-03` on the new branch `cp/wave3-87-defect-record` at the base and changed nothing in it. It is one working copy for the seat; the dispatch forbids the seat a clone, a worktree or a copy of its own (order item 0an), and the runner makes and removes the clones its own steps need.

**RED0** (the control plane, before the dispatch): the base runner's `red` on the frozen bundle, with that working copy: `19 failed`, each with `AssertionError: the script does not exist`, and `RED VALID`, exit 0; its scratch directory was empty after it. The runner's `check` on the working copy printed `HEAD OK`, `BRANCH OK cp/wave3-87-defect-record`, `STATUS CLEAN`, `CONFIRMATION OK` with the manifest's digest and `EFFORT OK high` from the control plane's own shell; the seat's own `check` is the one that counts. The captures were not tracked and were removed after this record was written.

**LOOKUP** at the dispatch: `CANDIDATE` for tickets 18, 65 and 66, `LOOKUP PASS 3`; `map --check` printed `MAP OK 286`.

**The state row** of the leaf is `IN_PROGRESS` with the manifest's digest, and the bundle lint with `--ticket` passes.

**The dispatch file** is `doc/handoffs/2026/workflow-governance/dispatch/JAS-87-1.yaml`: the fields of the bundle's seat instruction with this host's values, for a new `implementation-standard` seat in `.worktrees/slot-03`, run id `JAS87-1`, out directory `.worktrees/87-impl-out`. Its `steps` are those of the leaf's **Order** bullet. Lines that are the control plane's and not the leaf's: "after a commit that follows a run of any other step, run that step again"; "each patch is checked by you to apply before mutate runs it, and to parse where it changes a Python file" (ticket 83, S83R8-01); among the prohibitions "starting an agent of your own" (`AGENTS.md`, P0), "making a clone, a worktree or a folder copy of the project yourself" (order item 0an), "naming a model or a provider in the script, the reference or a test" (order items 0w and 0x) and "pushing or moving a tag".

## Revision03: the draft and bundle `87-2` (control plane, 2026-12-29)

Revision02 was implemented, and its code review `R87-1` returned `CHANGES_REQUESTED` on the candidate `d8cbcc4b7ad4bdac42d283692a4811f9bccf7f3b` (`doc/reviews/workflow-governance/87-defect-after-integration-code-review.md`, with the control plane's reason for a new closure revision at its end). Revision03 is revision02 with the corrections that review asks for, pinned by acceptance cases: the same one closure (items A, B, C and E).

A ticket-drafting seat (run `D87-3`, profile `ticket-review`, model `claude-opus-5-5`, effort `high`) wrote the leaf of revision03 and bundle `87-2` from a request of the control plane (`.worktrees/87-draft3-out/D87-3_BRIEF.md`, not tracked) and from the reviewer's probes and counter-mutations. The control plane copied the ten files in unchanged: the leaf, the manifest (sha256 `045b1fde6a4632ab6d01208c92f4ccbb39d88f9fcb47b4c56b9624f51676988d`, `base` and `branch` `<AT_DISPATCH>`, `ticket.revision` 3; 8 cells, 29 cases with 29 sentences, 29 mutations, 13 `not_built` entries, 7 `owner_words`), three test files and five data files.

### What revision03 holds beyond revision02

- Ten new cases with their sentences and ten new mutations (M20 to M29): a folder below the records that cannot be listed is a fault (S87-01); a `--repo` below the top of its work tree is a fault (S87-02); git is run without the caller's `GIT_*` variables (S87-05); the six properties of S87-04 and one `check` of two unreadable records.
- The reference `data/defect-record.md` gains the three sentences of S87-01, S87-02 and S87-05.
- S87-03 (`AGENTS.md` P0) is stated in the leaf with its evidence: the strict checker's cell and the code review's reading. No black-box case can pin it, because the printed lines do not change; no cell or gate was added.
- Five new `not_built` entries from the reviewer's notes; the leaf's MH line without a disposable clone (order item 0an); a path a person walks, in words; the script of `d8cbcc4b` named as starting material, on a new branch from the tip that holds this leaf.
- The test helper gained a way to pass environment variables to the script and a fixture for a path that cannot be read. Cell L1 names bundle `87-2`.

### What the control plane checked of the draft

- Each of the ten files has the digest the seat's report gives, holds no CR byte and ends in a line break; the four `.old` and `.new` data files equal those of bundle `87-1` byte for byte.
- The digest of every `tests` and `data` entry is that of its file. Every sentence, mutation and `not_built` entry of bundle `87-1` stands unchanged in `87-2`; `owner_words` and `seat` are equal to those of `87-1`. Each `owner_words` row occurs once as a first cell in the requirement file and holds its quotation.
- The seat's working copy printed nothing for `git status --porcelain --ignored` and its scratch folder was empty when looked at.
- Not repeated by the control plane (the seat's statements, for the rule-only review to check): the lint on a copy with `base` and `branch` filled (`LINT PASS`), the runner's `red` on that copy (`29 failed`, `RED VALID`), a prototype that passes the 29 cases and the strict checker, the candidate of revision02 failing exactly the three cases of S87-01, S87-02 and S87-05 (`3 failed, 26 passed`), each of the 29 mutations turning its case red by an assertion. The new cases ran on Windows only; the fixture for a path that cannot be read uses mode 000 elsewhere and skips for a superuser.
- The request told the seat to name no model in a delivered file, which a manifest cannot meet: its `seat.model` is a required value. That was the control plane's slip in the request; the value stands as in `87-1`.

### Token use of the draft

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting (`D87-3`) | 62 | 13260791 | 80539 | within (110000 output, 23000000 processed) |

## Revision03 (commit `56a2de29`), independent `ticket-review` seat, review limited to the change

Run `RR87-3`, profile `ticket-review`, model `claude-opus-5-5`, effort high; a rule-only review before the dispatch, outside the count of `CodeReview.md` §5, process tier strict. Reviewed: the leaf `modules/tickets/workflow-governance/87-defect-after-integration.md` as `git diff 7dc78a0f 56a2de29` changes it, bundle `doc/handoffs/2026/workflow-governance/bundle/87-2/` against bundle `87-1`, and the row of ticket 87 in `modules/tickets/workflow-governance/README.md`. Working copy `.worktrees/slot-01`, detached at `3a07e6173c140d94afc1261800b16ee43c2ca3cd`, the tip of `cp/wave3`; the leaf and the bundle do not differ between `56a2de29` and it. Python 3.11.9, pytest 9.1.1, mypy 2.3.0, git 2.54.0.windows.1, Windows 11. Rules read: `AGENTS.md`, `spec-bundle.md` (whole), `ticket-decomposition.md`, the test-matrix passages of `specification-ticketing.md` and `review-checks.md`, `modules/tickets/TEMPLATE.md`, `CodeReview.md` §4 and §5, `Workflow.md` §7, the code-review record of R87-1 with its disposition, and the draft's account at the end of the ticket-review record. Captures: `.worktrees/87-rr3-out/RR87-3_*`; my prototype, mutation driver and fix scripts are there too (`RR87-3_proto.py`, `RR87-3_mut.py`, `RR87-3_fix.py`, `RR87-3_leaf.py`, `RR87-3_nbprobe.py`, `RR87-3_probe_test.py`).

**Verdict: `CHANGES_REQUESTED`.**

Revision03 is one closure, items A, B, C and E, and every change traces to R87-1 or its disposition; the reference changes only by its three sentences, the nineteen old test functions, sentences and mutations and the eight old `not_built` entries stand, and the runs give what the draft says. Two cases do not yet close what R87-1 asked: the case of S87-04's first 狀態 row passes a script in which the last row decides (S87R3-01), and the reference and the case of S87-01 leave out a `--records` that cannot itself be listed, which the candidate passes with exit 0 and which R87-1 named in S87-01 (S87R3-02). Three Low findings make a mutation sentence, an entry of `not_built` and a helper sentence true after the change (S87R3-03 to S87R3-05). All fixes are below; with them applied the lint, `red`, the prototype and the mutations pass as reported in "The state with all fixes applied".

### Found correct

1. **One closure, nothing more than the review asked.** The leaf's rows, its "What revision03 corrects", the TDD lists, the defect-class rows, the MH line, P0 (S87-03), RED, the Order bullet and decisions 1, 7, 8 and 11 change; items, owner's words and "Not in this ticket" do not. Each new case answers one line of R87-1: S87-01, S87-02, S87-05, the six properties of S87-04 (CM1, CM2, CM3, CM4, CM6, CM12) and the two unreadable records of S87-04's fix column. The five new `not_built` entries are the notes the disposition names. The MH line follows the disposition row on order item 0an. The starting material follows the disposition ("its script is the starting material of revision03's seat"). The path a person walks is the walk of R87-1 item 17 in words, adds no cell, field or rule, and is what the control plane's drafting request asked.
2. **S87-05 stands.** `CodeReview.md` §4 item 5 hands an `OUT_OF_SCOPE_HARDENING` note to the ticket that owns the feature; the feature `defect count per gate` is ticket 87's own (`johnny-ownership` block), ticket 87 is not `INTEGRATED`, and its next closure revision is written anyway. `Workflow.md` §7 ("另開後續票") states the routing in short and names `CodeReview.md` as the one entry for finding routing, so §4 item 5 decides. The fix adds no mechanism (rule-smallest-fix), stays inside item E, adds one reference sentence, and the owner sees its sentence in the read-back of `87-2`. Nothing must be cut.
3. **Nothing of revision02 lost.** `diff` of the two bundles: the check file only gains four functions at its end; the count file gains two imports (`git`, `unreadable`) and six functions at its end; the nineteen old functions are the same text. The helper changes its module docstring, gains `stat`, `Iterator`, `contextmanager`, `pytest`, the `added` parameter and the two functions `can_read` and `unreadable`; an old call of `run` behaves as before. The four `.old` and `.new` files are equal byte for byte. The reference changes three lines, each only by the sentence named. In the manifest: `ticket.revision` 3, `base` and `branch` `<AT_DISPATCH>`, L1 names `87-2`, the other seven cells, `seat`, `owner_words`, `pass_at_base` (empty) and `sentence_language` are equal; the nineteen old sentences and M01 to M19 are equal; the first eight `not_built` entries are equal and in order.
4. **The cases of S87-01, S87-02, S87-05 and S87-04.** The candidate script of `d8cbcc4b` gives `3 failed, 26 passed`, failing exactly the cases of S87-01, S87-02 and S87-05 (`RR87-3_CANDIDATE.txt`); so the seven S87-04 cases describe what the candidate does right. My prototype (the candidate with an `onerror` on the walk, `git rev-parse --show-prefix` before the listing, git run without `GIT_*` variables, `Gate`, `Kind`, `Found` as enums, a frozen `Record`, one write function per stream) gives `29 passed` and passes `mypy --strict` with the three test files (`RR87-3_PROTO.txt`). Each of M20 to M29, applied to the prototype, failed its named case by an assertion (`RR87-3_MUTATIONS.txt`); M27 also fails the S87-01 case and M29 the old unreadable-record case, which the sentences allow. Of the old mutations I ran M01, M02, M10, M12, M13, M14, M17 and M18 on the prototype (S87-03 touches the closed sets, the judged record and the counting): each red. M16 is S87R3-03. Apart from S87R3-01 and S87R3-02, each case proves what its sentence says.
5. **The fixtures.** By running on Windows and by reading for Linux (I cannot run Linux here): `unreadable` restores the path in a `finally` that runs on a pass, on a failed assertion inside the block and on a skip, because `pytest.skip` is raised inside the `try`; the Windows handle is closed by the process's end in the worst case, and on Linux a mode 000 left by a killed run is one that pytest's removal of old temporary folders tries to make readable and writable before it removes (`on_rm_rf_error` in `_pytest/pathlib.py` of pytest 9.1.1, read, not run); the runner's clones never hold such a path, because `tmp_path` is outside them. The skip comes only where the path stays readable: a superuser, or a file system without modes. GitHub's `ubuntu-latest` runs the job as a user who is not a superuser and the Windows runner keeps the share mode, so CI runs the cases; a host where they skip makes `red` invalid (`RED UNEXPECTED NONE`), which fails closed. `added` updates a dictionary that `run` builds fresh for each call from `os.environ` minus `GIT_*`, so nothing leaks into another case. No fixture writes outside `tmp_path`.
6. **The reference.** The three sentences agree with their cases and with each other: a folder below `--records` that cannot be listed is a record that cannot be read, so `count` prints its lines on standard output and exits 2 when it found no red and 1 when it found one, the fault on standard error; a `--repo` below the top of its work tree is a fault with the exact line `input fault: --repo is not the top of its work tree`, nothing on standard output and exit 2, as for any git fault, so a red that is never printed does not change the exit; git runs without `GIT_*`, so the caller's variables choose nothing. The one gap is S87R3-02.
7. **The sentences for the owner.** The ten new sentences are plain `zh-Hant`, say what the owner sees and no more than the case, except the two of S87R3-01 and S87R3-02. Of the five new `not_built` entries, probed against the candidate and the prototype (`RR87-3_NOTBUILT.txt`): the usage line is the one generic line, also when `--repo` is forgotten; a 5000-digit integer and an object nested 100000 deep are `RECORD_INVALID`; a junction below `--records` is followed (two records counted where one is below the folder); `count --records -d` counts the records of a folder named `-d`; a 狀態 row in a fence before the table is read as the row (by reading `state_is_integrated`, and R87-1's probe A12). The entry on links is S87R3-04.
8. **The leaf.** The template's fields are all present; the rows of revision03 say revision03 and bundle `87-2`. S87-03 is stated with evidence a reviewer can check: T1, and the code review's reading of three named things; a black-box case cannot pin it, because the printed lines and exits are the same before and after, and decision 7 makes the tests black-box. The Order bullet is right: `install` refuses a worktree that is not clean, so the starting material must come after it; `git show d8cbcc4b…:<path>` reads an object every worktree of this repository shares, and the commit is on `cp/wave3-87-defect-record` and its remote. At the tip there is no `release-edits/87/` folder and no defect test, so D1's nine `A` lines hold on a new branch, and each kept old text occurs once in its target. The boundary block is unchanged and still admits the nine paths (`boundary` prints `OK` for the script and a test file on the fixed probe leaf). Decision 11 is the drafting seat's statement and my runs repeat it, but for M16. No line citation is stale.
9. **A seat can do it as written**, once S87R3-03 is applied: `check`, `install` and `red` at a base holding this leaf and `87-2` behave as for revision02; R1's `--repo .` is the top of the seat's worktree, so the new fault does not touch it.
10. **The index row** says `PLANNED`, revision03 with bundle `87-2`, the review that returned `CHANGES_REQUESTED`, the candidate not merged and this review before the read-back.

### The runs

| Run | Printed | Capture |
| --- | --- | --- |
| Lint of `87-2` as committed | `BAD_VALUE base`, `BAD_VALUE branch`, `LINT FAIL (2)`, exit 1 | `RR87-3_LINT.txt` |
| Lint of a copy with `base` `3a07e617…` and `branch` `cp/wave3-87-rr3-probe` (sha256 `24b9a2f6…`); then with `--ticket` a probe leaf whose 狀態 row carries that digest | `LINT PASS`, exit 0; `LINT PASS`, exit 0 | `RR87-3_LINT.txt` |
| Base runner `red` on that copy, `--scratch .worktrees/87-rr3-scratch --run-id RR87-3` | 29 cases, `29 failed`, each `AssertionError: the script does not exist`, `RED VALID`, exit 0; the clone removed | `RR87-3_runner/RED.txt` |
| `mypy --strict --python-version 3.11` on the three test files of `87-2`; with the prototype at the script's path | `Success: no issues found in 3 source files`; `… in 4 source files` | `RR87-3_T1_87-2.txt` |
| The two acceptance files with the script of `d8cbcc4b` | `3 failed, 26 passed` (S87-01, S87-02, S87-05) | `RR87-3_CANDIDATE.txt` |
| The two acceptance files with my prototype | `29 passed` | `RR87-3_PROTO.txt` |
| M20 to M29, M10, M12, M14, M16, M18 and the counter-mutations `LAST` (the last 狀態 row decides), `M22a` and `M22b` (one git call with the caller's environment), `M16b` and `M16c` on the prototype | each M20 to M29 red by an assertion; `LAST` not red; `M16` on the listing only not red; `M16b`, `M16c`, `M22a` red; `M22b` not red | `RR87-3_MUTATIONS.txt` |
| A `--records` held unreadable itself (share mode 0) | prototype exit 2, all counts 0, one fault line; candidate exit 0, nothing on standard error | `RR87-3_TOP.txt` |
| The new `not_built` entries on the candidate and the prototype | as item 7 | `RR87-3_NOTBUILT.txt` |
| `ticket_ownership.py lookup --repo . --leaf <leaf>`; `map --repo . --check` | `CANDIDATE` 18, 65, 66, `LOOKUP PASS 3`; `MAP OK 286` | `RR87-3_OWNERSHIP.txt` |

### Findings

| id | severity | location | finding |
| --- | --- | --- | --- |
| S87R3-01 | Medium | `tests/test_defect_record_count.py::test_only_the_first_state_row_of_a_leaf_decides`, its sentence; leaf, 適用的缺陷類別 row 3 | **The case passes a script in which the last 狀態 row decides.** Its two leaves are a mirror pair (PLANNED then INTEGRATED, INTEGRATED then PLANNED), so first row and last row both give `integrated=1`; only "any row" (CM1, M23) gives 2. A loop that keeps the last match instead of returning at the first is the common form of this defect, and the counter-mutation `LAST` leaves the case passing (`RR87-3_MUTATIONS.txt`). The sentence says "只看第一行", which the case does not prove. Fix: a third leaf with INTEGRATED then PLANNED and `integrated=2` (first row 2, last row 1, any row 3); the sentence gains the other direction. The case and its sentence change; M23 stays; no mutation is added, and the code review runs `LAST` as its counter-mutation. |
| S87R3-02 | Medium | reference section 6, the S87-01 sentence; `tests/test_defect_record_count.py::test_a_folder_below_the_records_that_cannot_be_listed_is_a_fault` and its sentence; leaf, S87-01 bullet and 適用的缺陷類別 row 6 | **A `--records` that cannot itself be listed is left out.** R87-1's S87-01 says that "the same code takes an unlistable `--records` itself"; the new sentence speaks only of "a folder below it", §7 makes a `--records` that is not a directory a usage error while one that cannot be listed is still a directory, and no case holds `--records` itself unreadable. The candidate then prints all zeros with exit 0 and nothing on standard error, the same exit-class defect (`RR87-3_TOP.txt`). Fix: the sentence names `--records` itself, and the S87-01 case gains a second block that holds `--records` unreadable and expects all counts 0, one fault line and exit 2. The case and its sentence change; M20 already turns both parts red, and a script that skips only an error of the top folder fails the second part (counter-mutation `TOPSKIP`, `RR87-3_FIXED_MUTATIONS.txt`). |
| S87R3-03 | Low | manifest, mutation M16 (`change`) | **M16, written literally, is not red after S87-02.** The fix of S87-02 runs a git query (the top of the work tree) before the listing; in M16's case (a folder in no repository) that query fails first. A patch that reads only a failing listing as zero tickets leaves the case passing (`M16` in `RR87-3_MUTATIONS.txt`), and `mutate` would exit 1 for a seat that wrote M16 as its sentence reads in revision02. Fix: the sentence names every git query, the first among them (`M16b`, `M16c` red). A mutation sentence of revision02 changes, because the change makes it ambiguous; the leaf says so. |
| S87R3-04 | Low | manifest, the eleventh `not_built` entry; leaf, the bullet of the reviewer's notes | **The entry says that links are followed.** `count` walks with `os.walk`, which by default does not walk into a symbolic link to a folder on any system; Python 3.11 on Windows walks into a junction, which is what R87-1 measured and I measured again (`RR87-3_NOTBUILT.txt`). This host cannot make a symbolic link, so the link half is judged by reading the script and Python's documented default. Fix: the entry and the leaf name a junction on Windows only. |
| S87R3-05 | Low | `tests/defect_record_support.py`, docstring of `run` | **The helper says that `ceiling` keeps git from looking above a folder.** Since S87-05 the script removes `GIT_CEILING_DIRECTORIES` with every other `GIT_*` variable, so `ceiling` no longer reaches git. The old case `test_a_repository_that_git_cannot_read_is_a_fault` still exits 2 on every host, but where the temporary folder lies inside a work tree it reaches the fault of S87-02 instead (the temporary folder of this host and of CI is in none). Fix: the docstring says what `ceiling` does now; no test changes. |

### Exact fixes

Leaf `modules/tickets/workflow-governance/87-defect-after-integration.md`, edit s87-01-records-itself, old:

```text
A folder below `--records` that `count` cannot list is a record that cannot be read, so a fault
```

new:

```text
A folder that `count` cannot list, `--records` itself or one below it, is a record that cannot be read, so a fault
```

Leaf `modules/tickets/workflow-governance/87-defect-after-integration.md`, edit s87-02-m16, old:

```text
case `test_a_repo_below_the_top_of_its_work_tree_is_a_fault`; mutation M21.
```

new:

```text
case `test_a_repo_below_the_top_of_its_work_tree_is_a_fault`; mutation M21. The sentence of mutation M16 names every git query that fails, the first one that `count` runs among them, because the query that finds the top of the work tree runs before the listing, and a patch that changes only the listing leaves the case of M16 passing.
```

Leaf `modules/tickets/workflow-governance/87-defect-after-integration.md`, edit not-built-junction, old:

```text
a junction or link below `--records` is followed;
```

new:

```text
on Windows a junction below `--records` is followed;
```

Leaf `modules/tickets/workflow-governance/87-defect-after-integration.md`, edit defect-class-three, old:

```text
a second 狀態 row that says `INTEGRATED` after a first that does not;
```

new:

```text
a second 狀態 row that says `INTEGRATED` after a first that does not, and one that does not after a first that does;
```

Leaf `modules/tickets/workflow-governance/87-defect-after-integration.md`, edit defect-class-six, old:

```text
a folder below `--records` that cannot be listed,
```

new:

```text
`--records` or a folder below it that cannot be listed,
```

Whole files, under `.worktrees/87-rr3-out/RR87-3_new/`:

- `doc/handoffs/2026/workflow-governance/bundle/87-2/data/defect-record.md`: section 6, "A folder below it that cannot be listed is a record that cannot be read (section 7)." becomes "A folder that cannot be listed, `--records` itself or one below it, is a record that cannot be read (section 7)." (S87R3-02). No other byte changes.
- `doc/handoffs/2026/workflow-governance/bundle/87-2/tests/test_defect_record_count.py`: `test_only_the_first_state_row_of_a_leaf_decides` gains the leaf `modules/tickets/shop/03-first.md` (INTEGRATED, then a PLANNED row) and expects `TOTAL records=0 integrated=2 per_integrated=0.000` (S87R3-01); `test_a_folder_below_the_records_that_cannot_be_listed_is_a_fault` gains, after its assertions, a block that holds `records` itself unreadable and expects exit 2, the GATE and KIND lines all 0, `TOTAL records=0 integrated=1 per_integrated=0.000` and one `input fault: ` line (S87R3-02). Two cases change; no other function changes.
- `doc/handoffs/2026/workflow-governance/bundle/87-2/tests/defect_record_support.py`: the docstring of `run` only (S87R3-05).
- `doc/handoffs/2026/workflow-governance/bundle/87-2/manifest.json`: the sha256 of the three files above; M16's `change` becomes "Every git query that fails, the first one that count runs among them, is read as a repository without integrated tickets." (S87R3-03); the sentence of `test_a_folder_below_the_records_that_cannot_be_listed_is_a_fault` becomes "紀錄資料夾本身或裡面的一個子資料夾打不開時，統計程式照樣印出讀得到的數字，但回報工具故障，不算通過。" and that of `test_only_the_first_state_row_of_a_leaf_decides` becomes "一張票的檔案裡有兩行狀態時只看第一行：第一行不是已整合，後面那行寫著已整合也不算；第一行是已整合，後面那行寫別的也照樣算。"; the eleventh `not_built` entry becomes "在 Windows 上，紀錄資料夾裡若有連到別處的資料夾連接點，統計程式會跟著進去，把那裡的紀錄也算進來。" (S87R3-04). `ticket.revision` stays 3 and `base` and `branch` stay `<AT_DISPATCH>`; the control plane sets the revision.

### The state with all fixes applied

Counts: 8 cells, 29 cases with 29 sentences, 29 mutations, 13 `not_built` entries, 7 `owner_words`; `pass_at_base` empty. On that state:

- The lint on a copy of the fixed bundle with `base` `3a07e617…` and `branch` `cp/wave3-87-rr3-probe` (sha256 `c469f3c6997965802a72a65baab2d9a9a0ac09968cbe4d05a2bc425b562de7b9`): `LINT PASS`; with `--ticket` the leaf with the five edits applied by `RR87-3_leaf.py` (each old text found once) and that digest on its 狀態 row: `LINT PASS` (`RR87-3_FIXED_LINT.txt`).
- The base runner's `red` on that copy: 29 cases, `29 failed`, each `AssertionError: the script does not exist`, `RED VALID`, exit 0 (`RR87-3_fixed_runner/RED.txt`).
- My prototype: `29 passed` (`RR87-3_FIXED_PROTO.txt`); the script of `d8cbcc4b`: `3 failed, 26 passed`, the same three cases (`RR87-3_FIXED_CANDIDATE.txt`); `mypy --strict --python-version 3.11`: `Success` on the three test files and on the four files (`RR87-3_FIXED_T1.txt`).
- Mutations on the prototype (`RR87-3_FIXED_MUTATIONS.txt`, `RR87-3_FIXED_MUTATIONS_OLD.txt`): M20 to M29 each red by an assertion; `LAST` and `TOPSKIP` now red; M16 as its new sentence reads (`M16b`, `M16c`) red; M01, M02, M10, M12, M13, M14, M17 and M18 red.

### Questions only the owner can answer

None. The changed sentences reach the owner through the read-back of bundle `87-2`.

### Residue

- Cases that a wrong script could still pass, judged not worth a case: git run with the caller's environment for the query of the top of the work tree alone (`M22b`; the listing is what chooses the index); `GIT_INDEX_FILE` and other `GIT_*` variables than `GIT_DIR` and `GIT_WORK_TREE`; the number of fault lines when a fault of a record and a git fault meet; `count` with a git fault and a red record (exit 2 by section 7, unpinned).
- I ran nothing on Linux; the Linux branch of `unreadable` and the new cases there are judged by reading, and the implementing seat's C1 is their first run.
- My scratch folder `.worktrees/87-rr3-scratch/` is empty: I removed the bundle copies, the probe leaves, the candidate's script, the mypy cache and the probe folder, after removing its junction with `rmdir`. The runner removed its clones `RR87-3-red`. In my working copy I removed the installed tests, the script folder `release-edits/` and `skills/johnny-project-takeover/scripts/__pycache__/`; `git status --porcelain --ignored` prints nothing and `HEAD` is `3a07e617`. I changed nothing elsewhere, ran no `git config`, committed and pushed nothing.

### Files of the fixes

| File under `.worktrees/87-rr3-out/RR87-3_new/` | sha256 |
| --- | --- |
| `doc/handoffs/2026/workflow-governance/bundle/87-2/manifest.json` | `bbe123ecf5877a54cb18e2f1b7165667308f9564951c4cd06e18c5a7dfa9da80` |
| `doc/handoffs/2026/workflow-governance/bundle/87-2/data/defect-record.md` | `a8b15bd12aa37fadf3b96e9c920c63feeaceda01fd9fd64437052a13dfd3bf59` |
| `doc/handoffs/2026/workflow-governance/bundle/87-2/tests/defect_record_support.py` | `89f94d5efcac1f322da8307c5fdb5ad0f25b8d4bd5095309eefb812a503f19ac` |
| `doc/handoffs/2026/workflow-governance/bundle/87-2/tests/test_defect_record_count.py` | `abe1e4f8411683d2378dd43dbf560e07c0e4b7cd2a2be03c0ce657082b361892` |

## Revision04: the exact fixes of the review of the change applied (control plane, 2026-12-29)

Under the strict tier the control plane applied the five fixes of `RR87-3` word for word, and there is no further review round before the dispatch (L-19).

- The four files the reviewer left whole under its output folder (the manifest, the reference `data/defect-record.md`, the helper `tests/defect_record_support.py` and `tests/test_defect_record_count.py`) were hashed against the digests the section gives and copied in unchanged.
- The section's five leaf edits (`s87-01-records-itself`, `s87-02-m16`, `not-built-junction`, `defect-class-three`, `defect-class-six`) were applied by a script that takes each old and new text from the section and requires the old text to occur exactly once.
- Then, as the control plane's own part of a new revision: the leaf's rows "Agent Context binding" and "Closure revision" say revision04, the manifest's `ticket.revision` is 4, and the index row says revision04. The manifest's sha256 is now `a002c1391e93ef33490224cf54912519e8008f55e27b4a0355f8278bc9991a46`, with `base` and `branch` `<AT_DISPATCH>`: 8 cells, 29 cases with 29 sentences, 29 mutations, 13 `not_built` entries, 7 `owner_words`.
- Checked after the change: against the manifest of revision03, the reviewer's manifest differs in the digests of the three changed files, in two sentences (the cases of S87R3-01 and S87R3-02), in the `change` of M16 and in the eleventh `not_built` entry, and in nothing else; the digest of every `tests` and `data` entry is that of its file; each `owner_words` row occurs once as a first cell in the requirement file and holds its quotation; `lookup` on the leaf and `map --check`. The lint on a filled copy, the red rule, the prototype run, the mutations and mypy on the fixed files are the reviewer's statements; the control plane did not repeat them, and the lint runs again when `base` and `branch` are filled.
- Looked at when the seat returned: its working copy printed nothing for `git status --porcelain --ignored` and stood detached at `3a07e617`; its scratch folder was empty. Its captures were not committed and are removed with its output folder; a capture name in the section above names a file that no longer exists (order item 0ao).
- The reviewer's residue is carried with the ticket's code review: the cases a wrong script could still pass that it judged not worth a case, and the first run on Linux of the fixture for a path that cannot be read, which is the implementing seat's C1.

### Token use of the review of the change

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Review limited to the change (`RR87-3`) | 65 | 13712911 | 98959 | within (110000 output, 23000000 processed) |

## Read-back of revision04 (the owner's answer)

Bundle `87-2` was frozen before the read-back (commit `7b7a2335`): the manifest's `base` is `f26c38c90605988020dc50162b7b01d9a52e981a`, a commit of `cp/wave3` that holds the leaf of revision04 (`PLANNED`) and the bundle, and its `branch` is `cp/wave3-87-defect-record-r3`; no other byte of the bundle changed. The manifest's sha256 is `1e96d8031d201a399cecee1df6b360f4a3296611e06029888dfea3997d907f04`, and the lint gives `LINT PASS`.

The read-back was made by the released script: `READBACK WRITTEN sha256=083b6dff1792055b4b6540eda2a11beaaa272f31c869cfa470b0efb27c81092b` (107 lines, 12351 bytes; seven rows of the owner's words, twenty-nine of what will be built, thirteen of what will not). The control plane gave the owner the file with a short summary marked as its own and wrote that one word is enough. The read-back held no choice. The owner answered on 2026-12-30, in one message for the read-backs of tickets 87, 88 and 90: "三張都派，88兩個選擇照建議" (`REQ-20261120-044`, order item 0au). It is the confirmation; the bundle does not change.

## Dispatch of revision04

**The confirmation record** `doc/handoffs/2026/workflow-governance/bundle/87-2.confirmation.json` was written by the released script (`RECORD WRITTEN sha256=1e96d8031d201a399cecee1df6b360f4a3296611e06029888dfea3997d907f04`).

**The working copy.** `.worktrees/slot-01` on the new branch `cp/wave3-87-defect-record-r3` at the base, made by the control plane and unchanged by it; the dispatch forbids the seat a clone, a worktree or a copy of the project (order item 0an).

**RED0**: the base runner's `red` on the frozen bundle with that working copy: `29 failed`, each because the file of the ticket does not exist, `RED VALID`, exit 0; its scratch directory was empty after it and the working copy printed nothing for `git status --porcelain --ignored`. The runner's `check` printed `HEAD OK`, `BRANCH OK cp/wave3-87-defect-record-r3`, `STATUS CLEAN`, `CONFIRMATION OK` with the manifest's digest and `EFFORT OK high` from the control plane's own shell. The captures were not tracked and were removed after this record was written.

**LOOKUP** at the dispatch: `CANDIDATE` for tickets 18, 65 and 66, `LOOKUP PASS 3`; `map --check` passed (`MAP OK 286`).

**The state row** of the leaf is `IN_PROGRESS` with the manifest's digest, and the bundle lint with `--ticket` passes.

**The dispatch file** is `doc/handoffs/2026/workflow-governance/dispatch/JAS-87-2.yaml`, for a new `implementation-standard` seat in `.worktrees/slot-01`, run id `JAS87-2`, out directory `.worktrees/87-impl-out`. Its `steps` are those of the leaf's **Order** bullet. It is written from the dispatch files of the first seats of tickets 87 and 88, and three seats work at the same time (tickets 87, 88 and 90, in `.worktrees/slot-01`, `slot-02` and `slot-03`). Lines that are the control plane's and not the leaf's, beside those of the earlier dispatches: "changing any file under `skills/`"; the pointer to the code-review record among `read_first`; and the starting material named with `git restore --source`, where the leaf's Order bullet names `git show` (a redirect of it in Windows PowerShell writes UTF-16; the rule-only review of ticket 88 found that); and, in every dispatch from now on: the contract on `AGENTS.md` P0 (finite states as named types, an outside value turned into a typed value where it enters), which three new scripts of this wave did not meet; that the STATEMENT names every capture that is not of the last commit and holds only what the seat ran or read (finding S88-08); that a file written outside the seat's folders carries the run id and is removed (the first seat of ticket 87 left two); and, as the last step, that the working copy holds no cache folder.
