# Ticket 85 — rule-only review before dispatch

Ticket: `modules/tickets/workflow-governance/85-read-back-generator.md`, with its bundle `doc/handoffs/2026/workflow-governance/bundle/85-1/`. Process tier: strict. A rule-only review is outside the `CodeReview.md` §5 count. Under the strict tier, the next revision applies the reviewer's exact fixes, and there is no third round (L-19).

## Revision01: the draft and bundle `85-1` (2026-12-16)

Ticket 85 is the read-back generator of T21 rule (0), as the owner's decisions left it after order items 0h, 0q, 0r, 0t, 0v and 0w (`REQ-20261120-044`): a script without a model call that sets the manifest's sentences, the owner's words and the list of what is not built in three columns, and that writes the confirmation record in the form ticket 83 fixed. It was drafted after the second reopening of ticket 83 was integrated at `4c32c3ac6f8a99e07332e696be57b63a8323abdf`, so the lint and the runner at the base read schema 3.

A ticket-drafting seat (run `D85-1`, profile `ticket-review`, effort `high`) wrote revision01 of the leaf and bundle `85-1` from a brief of the control plane (`.worktrees/85-draft-out/D85-1_BRIEF.md`, not tracked). The control plane copied the drafted files in unchanged: the leaf, the manifest (sha256 `34b13f8a6db10d147f94becc63d34cd7b56ce8fe9f21c3047db6ae0b104604ae`, with `base` and `branch` still `<AT_DISPATCH>`), the reference `data/spec-bundle-readback.md`, a test helper and two acceptance test files. By owner decision "2B" the drafting seat wrote the acceptance tests, and the rule-only review judges them. The leaf's 狀態 is `PLANNED`.

Before the seat was started, the control plane looked up the provider's current models, as order item 0x asks (`https://platform.claude.com/docs/en/about-claude/models/overview`, read on 2026-12-16). The page lists no newer model in the tier of the drafting seat's profile, so no change was proposed.

The control plane started the seat before the owner had answered one question, put on 2026-12-16: how a long read-back is given to the owner. Two of its three options change nothing in the generator; the third adds a key to the format and would reopen ticket 83. The control plane told the owner so in the same report.

### What the control plane checked of the draft

The six files hold no CR byte and end in a line break. Each of the ten entries of `owner_words` names a row that occurs once as a first cell in the requirement file, and its quotation occurs in that row. The seat's scratch directory is empty and the checkout was clean at `b77b99abb6ccb2b832bc0af9e7cb0057424c7bfb` when the seat returned. The base's lint on the draft prints two defect lines, for the two `<AT_DISPATCH>` values, and no other (`LINT FAIL (2)`). After the leaf was copied in, `ticket_ownership.py lookup` on it printed `LOOKUP PASS 3`, `map --repo . --write` printed `MAP WRITTEN 279`, and the gate passes at the push. The control plane read the leaf and the reference whole. It did not run the acceptance tests or the red rule; the rule-only review does.

### What the brief said that is not in the owner's words

The drafting seat lists these as resting on the brief's wording: the list of what ticket 85 holds and what it does not; that the output is whole, every sentence in a stated order (the leaf's text and the eighth entry of `not_built`); that the change-record field of T22 (6)(a) is an open point, with the third entry of `not_built`; that bundle `85-1` is the first bundle whose seat's first step is the runner's own `check`; that `seat.effort_variable` is copied from bundle `83-4`; that the read-back is the same bytes on Windows, on Linux and on a console that is not UTF-8; and the comparison RB in the review. The brief took item B, the line on ownership, from T22 (6)(b) and order item 0c, whose order the owner confirmed on 2026-11-27 ("A").

### What the drafting seat chose where no rule decides

- The read-back is a table of four columns: a row id and the three lists. Each entry has a row of its own, all rows of the owner's words first, then the sentences, then what is not built, so that no sentence stands beside a quotation it might be read as answering. A header states the ticket and revision, the line on ownership, the manifest's digest, the base, the seat, the effort check and the language; a block at the end gives the source of each row.
- The fixed words of the read-back (the title, the labels, the column headers, the line on ownership) are English; the sentences are in the language of `sentence_language`.
- The script has its own reader and runs the lint first as a command. A bundle of schema 1 or 2, or one the lint refuses, gets no read-back. The lint refuses `<AT_DISPATCH>`, so the control plane fills `base` and `branch` before the read-back, not after the owner's answer as for bundle `83-4`.
- Beside the five keys that `spec-bundle.md` sections 2 and 6 name, the script reads `schema_version`, `ticket` and `base`, because the line on ownership needs the leaf at the base. This is wider than the words of section 2; the leaf marks it for the rule-only review.
- The line on ownership is read from the leaf's 狀態 row at the manifest's base. A row that does not say is refused and is never read as a new ticket. A third form, for a ticket replanned without ever having been integrated, is the seat's choice.
- A quotation with a character that cannot be seen is refused. A record is never written over. `record` makes the read-back again and requires the file given as the read-back to be the same bytes.
- A lint exit of 3 is a red (exit 1) for this script, where the runner passes it on as 3.
- The Closure revision row names revision01; tickets 83 and 84 wrote `不適用` in their first revision.

### The drafting seat's runs, as it reports them

In a scratch clone of `cp/wave3` with the leaf, the bundle and the rebuilt map committed, and `base` and `branch` filled in a copy of the manifest: the lint passes; the base runner's `red` collects 55 cases, all 55 fail with `AssertionError: the script does not exist`, and it prints `RED VALID`. With a throwaway prototype of the script, the two acceptance files gave `55 passed`, and `mypy --strict` was clean on the three test files. `ticket_ownership.py lookup` on the leaf: three candidates (tickets 18, 65 and 66) and `LOOKUP PASS 3`; `map --write` printed `MAP WRITTEN 279`. No pytest settings file stands above the scratch directory. These are the seat's statements; the rule-only review repeats what it needs.

### Questions the drafting seat leaves for the owner

(1) Which ticket carries the change-record field of T22 (6)(a): order item 0c says it is built with T21 rule (0), and no later order item names its ticket. The seat found that it cannot stand in ticket 85 without a change of a published reference, a change of ticket 84's script and the settled-decision list that order item 0c gives to T16 (3); it is not drafted. (2) How a long read-back is given to the owner. (3) Whether the fixed words of the read-back are English, as drafted, or Traditional Chinese. None is decided by the control plane or by a seat. The control plane puts them to the owner before the rule-only review, because the third changes bytes that the acceptance tests pin, as it did for ticket 84's revision01 (`doc/reviews/workflow-governance/84-change-goes-to-the-owning-ticket-ticket-review.md`, second paragraph).

### The owner's answers (2026-12-18)

The owner answered the three questions in one line, "1A2A3B", and added a second line, "派工後上去git更新issues進度" (`REQ-20261120-044`, order item 0y, with the questions as asked and the control plane's reading). (1) The change-record field of T22 (6)(a) goes with the reopened ticket 84, and its part on settled decisions with the settled-decision list; ticket 85 does not carry it. (2) A long read-back is given as the whole generated file with a hand-written summary by groups, marked as not reviewed; the format gains no key. (3) The fixed words of the read-back follow `sentence_language`, Traditional Chinese and English first.

Answer (3) changes the draft, so a new drafting run revises the leaf and bundle `85-1` before the rule-only review. Answers (1) and (2) change no behaviour of the generator; the revision cites them where revision01 says the points are open with the owner. The issues are updated after the dispatch.

### Token use before the dispatch, so far

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting, revision01 (`D85-1`) | 90 | 27586655 | 175745 | no expectation is recorded for a drafting seat |

For T18: the two drafting seats before this one each processed about 40 million tokens; this brief asked the seat to plan its reading first.

## Revision02: the draft revised for the owner's answers (2026-12-18)

A second drafting run (`D85-2`, profile `ticket-review`, effort `high`, a new seat) revised the leaf and bundle `85-1` from a brief of the control plane (`.worktrees/85-draft2-out/D85-2_BRIEF.md`, not tracked). The control plane copied the six revised files in unchanged. The manifest's sha256 is now `b7f0ebb86cfe967cc07c79eb8a26ea44d5f0b9d9e915f7883e275f428ed424ac`, with `base` and `branch` still `<AT_DISPATCH>`; its `ticket.revision` is 2. The leaf's 狀態 stays `PLANNED`. No rule-only review read revision01; it reads revision02.

Before the seat was started the control plane looked up the provider's current models (order item 0x; the same page, read on 2026-12-18): no newer model in the seat's tier, no change proposed. The context that seat `D85-1` carried at its last calls was above the mark of REQ-044 T19 lever (1) for a delta round, so the revision went to a new seat.

### What changed

- **The fixed words follow `sentence_language`** (answer "3B"). The reference holds them in two columns, `en` and `zh-Hant`: the title, the eight labels, the fixed parts of four values, the three lines on ownership, the four column headers, the closing sentence and the heading of the block of sources. Every copied value, the row ids, the layout and the lines of the block of sources stay as they are, and so do the state words and the reason of a reopening note, which the leaf wrote. The script translates nothing. Every line on standard output and standard error, the command and option names and the record's keys stay English and ASCII. `record` makes the read-back again by the same rule.
- **The change-record field** (answer "1A") and **the long read-back** (answer "2A"): the leaf's two entries under "Not in this ticket" and the third and eighth entries of `not_built` now say what was decided, citing order item 0y. The script is not changed for either.
- `owner_words` gains the quotation "1A2A3B" with its row; the control plane checked that each of the eleven rows occurs once as a first cell of the requirement file and holds its quotation.
- Counts: cases and sentences 55 to 65, mutations 21 to 28 (M22 to M28), `not_built` 9 to 10. The ids of revision01 are kept. The text of the first sentence changed, because its case now pins the Traditional Chinese words.

### What the brief said that is not in the owner's words

- **A bundle in a third language gets no read-back.** The option the owner chose says "先支援繁體中文與英文" and does not say what a bundle in another language gets. The brief asked for a refusal that says so (`LANGUAGE_UNSUPPORTED <tag>`, exit 1) and no silent fall-back to English, and marked this as its own addition. The seat found no rule against it. The control plane shows it to the owner with the read-back; the seat's other option is a read-back in English words with a line that says so.
- Which text counts as fixed words beyond what the question to the owner named (the labels and the closing sentence are in the control plane's reading of order item 0y; the heading of the sources and the fixed parts of values are the seat's choice); that standard output stays English and ASCII; that the owner's second line of 2026-12-18 is not part of what is built.

### What the drafting seat chose where no rule decides

- A tag is compared byte for byte: `zh-Hant-TW`, `en-GB` and `zh-hant` are other tags and are refused. The lint checks only a tag's form, and no list says which tags mean the same.
- The Traditional Chinese wording, with the words the bundle's sentences already use; the label of the line on ownership is "是新票還是舊票", so that it also fits a replanned ticket. The mark after a label is the ASCII `: ` in both languages.
- The language check comes after the schema check and before the leaf is read, and its line is printed alone.
- A new not-built entry says that nothing a person wrote is translated.

### The drafting seat's runs, as it reports them

In a scratch clone of `cp/wave3` at `d52599c08dcc6a7088bedb43aa057ab5a2b86287` with the six files committed, and `base` and `branch` filled in a copy of the manifest: the lint without `--ticket` passes; with `--ticket` it prints one `STATE_DIGEST` line, because the 狀態 row gets its digest only at the dispatch, and passes with a probe copy of the leaf that carries the digest. The base runner's `red` collects 65 cases, all 65 fail with `AssertionError: the script does not exist`, and it prints `RED VALID`. With a throwaway prototype the two acceptance files gave `65 passed`. `mypy --strict --python-version 3.11` is clean on the three test files. `lookup` prints `LOOKUP PASS 3` (tickets 18, 65 and 66), and the gate from `d52599c0` prints `OWNERSHIP PASS`. These are the seat's statements; the rule-only review repeats what it needs.

### What the control plane checked of the revision

The six files hold no CR byte and end in a line break; the seat's scratch directory is empty and the checkout was clean at `d52599c0` when the seat returned. The control plane read the difference of the reference and the manifest's new entries. It did not run the acceptance tests or the red rule.

### Token use before the dispatch, so far

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting, revision01 (`D85-1`) | 90 | 27586655 | 175745 | no expectation is recorded for a drafting seat |
| Drafting, revision02 (`D85-2`) | 53 | 8914760 | 84826 | no expectation is recorded for a drafting seat |

For T18: the revision by a new seat with a narrow brief and the files copied to its output directory took about a third of the first drafting run.

## Revision02 (commit `6da4c972`), independent `ticket-review` seat

Run `RR85-1`, profile `ticket-review`, effort `high`.

**verdict: CHANGES_REQUESTED**

### What is correct, and what was run or read

- Owner's words: each of the eleven `owner_words` entries names a `row` that is the first cell of exactly one table row of REQ-044, and its `quote` occurs in that row (script `RR85-1_a1.py`). The leaf's quotations (lines 104 to 112) match the same rows.
- Template: every fixed row of `modules/tickets/TEMPLATE.md` is present, in order, and none is invented. The leaf's extra subheadings ("Items", "Not in this ticket", "Decisions, with their evidence") follow tickets 83 and 84. No rule decides the Closure revision row of a revision before its first dispatch. The template's value is `<revision of the finite Acceptance Closure Set>` and has no `不適用` form, so the leaf's row naming its own revision agrees with the template. Ticket 84's `不適用` is a precedent, not a rule.
- State row: `PLANNED`, with no token and no note, as `TEMPLATE.md` and `ticket-ownership.md` section 5 ask for a new ticket. A probe leaf carrying `` `IN_PROGRESS`; dispatch=sha256:<filled manifest> (`.../85-1/manifest.json`) `` passes R7's reading and the lint's `STATE_DIGEST`.
- Boundary: `read_boundary` gives `DECLARED`. `evaluate_change` admits all six D1 paths as `A`, and admits `M` only for the script and the reference. It refuses all 27 tracked files of tickets 83 and 84 under `tests/` and `unreleased/` with `PATH_FORBIDDEN`, and refuses a stray new file with `CREATION_NOT_AUTHORIZED`. `lookup` prints tickets 18, 65 and 66 and `LOOKUP PASS 3`, equal to the block. `map --check` prints `MAP OK 279`.
- Lint at the base: the draft gives `LINT FAIL (2)`, the two `<AT_DISPATCH>` lines. With `base` and `branch` filled it gives `LINT PASS`. With `--ticket` it gives one `STATE_DIGEST` line, then `LINT PASS` with the probe leaf. `83-1` to `83-4` and `84-1` give `LINT PASS`, and so do `83-4` and `84-1` with `--ticket` on their leaves. V1 prints `verified e08e82d3373547a5448040638fb22b1810dc9cf3` in a clone that holds `refs/heads/publication-0.5.0`.
- Manifest: schema 3 keys and types pass the lint. There are 65 collected cases, one sentence each, no duplicate and no stray sentence. All 65 sentences and all 10 `not_built` entries meet V13 (longest 124 and 97 code points). Each of M01 to M28 names a collected case (`RR85-1_a5b.py`).
- RED0: the base runner's `red` on a filled copy prints `RED VALID`, `65 failed`. Each of the 65 fails at `AssertionError: the script does not exist` in the helper, before any other assertion. `mypy --strict --python-version 3.11` is clean on the three files, with no `Any`, `cast` or `type: ignore`. No test sleeps or sets a time limit. No test reads the host's paths, locale, user git settings, the network, `CI` or `CLAUDE_EFFORT`: fixtures set `user.useConfigOnly=false`, `commit.gpgsign=false`, `core.autocrlf=false` and the author and committer names, and the record test uses `effort_variable` null.
- Real leaves through the grammar of reference section 2 (`RR85-1_a7.py`):
  - 85 at HEAD and 83 and 84 at their first bases read as new.
  - 83 at the bases of `83-2`, `83-3` and `83-4`, and at the parent of its dispatch (`79382377`), reads as reopened, `PLANNED` and `CONVERGENCE_REPLANNED` alike.
  - 83 and 84 at HEAD (`INTEGRATED`) are refused, as intended.
  - No honest leaf is refused.
  - `git show <commit>:<path>` prints the same `does not exist in` error for an absent path and for a base that is no commit. The script must test the base first, which the fault test pins.
- Bundle `83-4`: its record equals `json.dumps(record, ensure_ascii=False, indent=2) + "\n"`. Its row is the first cell of one row of REQ-044. None of its quotations or rows holds a character of the refused categories.
- Linux CI (read): `fetch-depth: 0` keeps base `41b31720`; Python 3.11; paths are built with `pathlib`; no mode or line-end dependence; the console test sets `PYTHONIOENCODING=ascii`, which is valid on Linux; nothing needs `CLAUDE_EFFORT`.
- Scope: items A to C only. The third form of the ownership line is needed, because without it a ticket replanned before its first integration (ticket 57's history) could never be read back. The refusal to write over a record is needed, because a record holds an answer that was given, and spec-bundle.md section 6 says a changed bundle gets a new record. Every header line is kept for a reason. Seat and effort check: spec-bundle.md section 2 makes the seat an input and asks the read-back to state a `null` `effort_variable`. Digest: the record names it. Base: the ownership line is read at the base, and the comparison RB needs it. Language and row counts: one line each. "Not in this ticket" covers order items 0b, 0n, 0o, 0q, 0r, 0t and 0y, and `not_built` N1 to N10 match it.
- Brief point 10: the script imports nothing of ticket 83 and runs the lint as a command. It takes no name beyond spec-bundle.md section 5.8.
- Decomposition and profile: `ticket-decomposition.md` gives the criteria of `READY_LOW_MODEL` (see S85R2-16). Selection rule 2 of the runbook gives `implementation-standard`, bound with `ticket-review`. Nothing calls for a `HardTicketAssessment`.
- The fixes below were run at the base: the revised files type-check clean, the lint passes, and `red` prints `RED VALID` with 67 cases, each failing at the missing script (`RR85-1_red2/RED.txt`).

### Findings

| Id | Severity | Kind | Location | Finding |
| --- | --- | --- | --- | --- |
| S85R2-01 | major | (b) | record test `test_a_read_back_in_english_words_for_a_bundle_in_traditional_chinese_is_refused`; mutation M27 | The case's read-back is made from a manifest whose tag and digest differ, so `record` refuses it whatever words it uses. M27 can never turn the case red. A `record` that compares only the digest line also passes every test. |
| S85R2-02 | minor | (b) | reference section 5; `test_a_bundle_whose_read_back_is_refused_gets_no_record` | The reference does not say whether the checks after the read-back still run when the read-back cannot be made. Two readings are possible and no test decides. |
| S85R2-03 | minor | (b) | reference section 2; `test_a_leaf_that_cannot_be_read_at_the_base_refuses_the_read_back` | The tests pin the three detail texts of `OWNERSHIP_UNREADABLE`, but the reference does not state them. "Not a file" has no red case, and a script that reads a link's target text passes. |
| S85R2-04 | minor | (b) | `test_a_quotation_with_a_character_that_cannot_be_seen_is_refused` | Several promises have no red case: `UNSHOWABLE ...row`, `UNSHOWABLE state`, and the order "leaf line, quotation, row". |
| S85R2-05 | minor | (b) | `test_a_bundle_that_the_lint_refuses_gives_no_read_back` | A lint exit of 3 becomes `LINT exit=3` and exit 1, but no case tests it. A script that passes 3 through passes. |
| S85R2-06 | minor | (b) | `test_a_bundle_in_another_language_gets_no_read_back` | The reference refuses another case of the same letters (`zh-hant`), but no case tests it. A comparison that ignores case passes. |
| S85R2-07 | minor | (b) | reference section 3, "How a text is written" | The order of escaping is not stated: escaping after the `<br>` gives `\<br\>`. The test pins the other reading. |
| S85R2-08 | minor | (a) | reference section 3, closing sentence; two show tests | "No sentence answers the words on another row" claims a meaning: every sentence comes from tests that come from the owner's words. The layout only shows that a row's place pairs nothing. |
| S85R2-09 | minor | (a) | reference section 6 | "The source is a file of the repository" claims more than the check does. The check reads a regular file in the work tree, which may be uncommitted. |
| S85R2-10 | minor | (b) | reference section 3, the `UNSHOWABLE` remedy | "Corrects the quotation against its source" can be read as changing a verbatim quotation. An honest quotation that holds an emoji joiner or a tab would then have no way through. |
| S85R2-11 | minor | (a) | sentences S2, S3, S17, S38, S42 | S2, S17 and S42 use English terms (`UTF-8`, `ASCII`). S2 and S38 use jargon (歸位字元, 位元組順序記號). S3 says the text is shown "照原樣", but the bytes carry backslashes and `<br>`. |
| S85R2-12 | minor | (a) | leaf decision 4 | The leaf cites the prototype's read-back of `83-4` as evidence that its quotations hold no hidden character. |
| S85R2-13 | minor | (b) | leaf decision 3 | Reading `ticket` and `base` is wider than spec-bundle.md section 2. The leaf leaves the point open without a disposition. |
| S85R2-14 | minor | (c) | leaf header rows, decisions 1, 10, 12, 13, 15, 17, TDD, 完成定義, defect table; manifest `ticket.revision` | These counts, form lists and revision names are restated, and the fixes above change them. |
| S85R2-15 | minor | (b) | `test_the_runner_reads_the_written_record_as_the_confirmation_of_the_bundle` | No case shows, with the real runner, that a manifest changed after the record is refused. |
| S85R2-16 | minor | (b) | leaf decision 15 | The leaf does not name the decomposition decision, and leaves out its criterion "zero unresolved design decisions". The third-language point is open with the owner. |

### Exact fixes

#### S85R2-01, S85R2-02 to S85R2-08, S85R2-09, S85R2-10, S85R2-15: the two test files and the reference

One unified diff against the bundle files at `6da4c972` (old side: `doc/handoffs/2026/workflow-governance/bundle/85-1/`). It is type-checked (`mypy --strict --python-version 3.11`, clean) and red at the base (`RED VALID`, 67 failed, each at the missing script). `tests/spec_bundle_readback_support.py` is unchanged. Two literal U+200B characters become the escape `​`, so that the fix text holds no invisible character. What each hunk does:

- S85R2-01: rewrites the English-words test. It makes the read-back of the same manifest, swaps only the fixed words for the English ones, and requires `READBACK_DIFFERS`. M27 is red on it, and so is a digest-only comparison. M27's sentence stays.
- S85R2-02: the reference states that every later check still runs; the record test adds a bad date.
- S85R2-03: the reference states the four details; a new case `[not-a-file]` adds a link whose target text holds a state row.
- S85R2-04: the quotation test also puts the character in the row and a U+200B in the reopening reason.
- S85R2-05: the lint test also removes manifest.json and requires `LINT exit=3`.
- S85R2-06: a new case `[zh-hant]`.
- S85R2-07: the reference states that `<br>` is not escaped.
- S85R2-08: the closing sentence, in the reference and in both golden tests.
- S85R2-09: the reference section 6 bullet.
- S85R2-10: the reference remedy for `UNSHOWABLE`.
- S85R2-15: the runner test also changes the manifest and requires `CONFIRMATION MISMATCH`.

```diff
diff --git a/doc/handoffs/2026/workflow-governance/bundle/85-1/tests/test_spec_bundle_readback_show.py b/.worktrees/85-rr-out/RR85-1_new/tests/test_spec_bundle_readback_show.py
index d13f99dc..a576e196 100644
--- a/doc/handoffs/2026/workflow-governance/bundle/85-1/tests/test_spec_bundle_readback_show.py
+++ b/.worktrees/85-rr-out/RR85-1_new/tests/test_spec_bundle_readback_show.py
@@ -30,4 +30,5 @@ from spec_bundle_readback_support import (
     Project,
     commit_all,
+    git,
     header_value,
     items,
@@ -87,5 +88,5 @@ def test_the_read_back_sets_each_entry_in_its_own_row_of_three_columns(tmp_path:
         "| N2 |  |  | 這次不發布新版本。 |\n"
         "\n"
-        "每一列只放一項：沒有哪一句是在回答別一列的原話。\n"
+        "每一列只放一項：列的位置不表示哪一句對應你的哪一句原話。\n"
         "\n"
         "## 每一列的出處\n"
@@ -131,5 +132,5 @@ def test_an_english_bundle_gets_its_read_back_in_english_words(tmp_path: Path) -
         "| N2 |  |  | No new version is published. |\n"
         "\n"
-        "Each row holds one entry: no sentence answers the words on another row.\n"
+        "Each row holds one entry: the place of a row does not pair a sentence with any of the owner's words.\n"
         "\n"
         "## Where each row comes from\n"
@@ -182,5 +183,10 @@ def test_the_line_on_ownership_and_the_effort_check_of_an_english_bundle_are_in_
 @pytest.mark.parametrize(
     "language",
-    [pytest.param("ja", id="ja"), pytest.param("zh-Hant-TW", id="zh-Hant-TW"), pytest.param("en-GB", id="en-GB")],
+    [
+        pytest.param("ja", id="ja"),
+        pytest.param("zh-Hant-TW", id="zh-Hant-TW"),
+        pytest.param("en-GB", id="en-GB"),
+        pytest.param("zh-hant", id="zh-hant"),
+    ],
 )
 def test_a_bundle_in_another_language_gets_no_read_back(tmp_path: Path, language: str) -> None:
@@ -221,5 +227,5 @@ def test_a_quotation_is_shown_as_written_with_its_line_breaks_and_markup_charact
         pytest.param("\t", "U+0009", id="tab"),
         pytest.param("\r", "U+000D", id="carriage-return"),
-        pytest.param("​", "U+200B", id="zero-width-space"),
+        pytest.param("\u200b", "U+200B", id="zero-width-space"),
     ],
 )
@@ -228,6 +234,12 @@ def test_a_quotation_with_a_character_that_cannot_be_seen_is_refused(
 ) -> None:
     quote = f"1A{character}2A"
-    project = make_project(tmp_path, words=[owner_word("2026-12-16", "Owner decisions 2026-12-16", quote)])
-    assert refused(project, tmp_path / "read-back.md") == [f"UNSHOWABLE owner_words[0].quote: {code_point}"]
+    row = f"Owner decisions{character}2026-12-16"
+    cell = f"`PLANNED`; reopened from `INTEGRATED` at `{INTEGRATION}`; reason: the sample\u200bchanges"
+    project = make_project(tmp_path, state_cell=cell, words=[owner_word("2026-12-16", row, quote)])
+    assert refused(project, tmp_path / "read-back.md") == [
+        "UNSHOWABLE state: U+200B",
+        f"UNSHOWABLE owner_words[0].quote: {code_point}",
+        f"UNSHOWABLE owner_words[0].row: {code_point}",
+    ]
 
 
@@ -307,18 +319,30 @@ def test_a_state_row_that_says_neither_new_nor_reopened_refuses_the_read_back(
 
 
-@pytest.mark.parametrize("case", ["absent", "not-utf8", "no-state-row"])
+@pytest.mark.parametrize("case", ["absent", "not-utf8", "no-state-row", "not-a-file"])
 def test_a_leaf_that_cannot_be_read_at_the_base_refuses_the_read_back(tmp_path: Path, case: str) -> None:
     project = make_project(tmp_path)
     leaf = project.repo / LEAF
-    if case == "absent":
+    if case == "not-a-file":
+        # A link (mode 120000) whose target text holds a state row: read as a blob it would pass.
+        target = tmp_path / "link-target.txt"
+        target.write_bytes(leaf_text(PLANNED).encode("utf-8"))
+        blob = git(project.repo, "hash-object", "-w", str(target))
+        git(project.repo, "rm", "-q", "--cached", LEAF)
         leaf.unlink()
-        detail = "absent at the base"
-    elif case == "not-utf8":
-        leaf.write_bytes(b"| \xe7\x8b | `PLANNED` |\n\xff\n")
-        detail = "not UTF-8 at the base"
+        git(project.repo, "update-index", "--add", "--cacheinfo", f"120000,{blob},{LEAF}")
+        git(project.repo, "commit", "-q", "-m", "the leaf becomes a link")
+        new_base = git(project.repo, "rev-parse", "HEAD")
+        detail = "not a file at the base"
     else:
-        leaf.write_bytes(leaf_text(PLANNED).replace("狀態", "State").encode("utf-8"))
-        detail = "no state row at the base"
-    new_base = commit_all(project.repo, "change the leaf")
+        if case == "absent":
+            leaf.unlink()
+            detail = "absent at the base"
+        elif case == "not-utf8":
+            leaf.write_bytes(b"| \xe7\x8b | `PLANNED` |\n\xff\n")
+            detail = "not UTF-8 at the base"
+        else:
+            leaf.write_bytes(leaf_text(PLANNED).replace("狀態", "State").encode("utf-8"))
+            detail = "no state row at the base"
+        new_base = commit_all(project.repo, "change the leaf")
     manifest = read_manifest(project.bundle)
     manifest["base"] = new_base
@@ -352,4 +376,6 @@ def test_a_bundle_that_the_lint_refuses_gives_no_read_back(tmp_path: Path) -> No
     write_manifest(project.bundle, manifest)
     assert refused(project, tmp_path / "read-back.md") == ["LINT exit=1"]
+    project.manifest_path.unlink()
+    assert refused(project, tmp_path / "read-back.md") == ["LINT exit=3"]
 
 
diff --git a/doc/handoffs/2026/workflow-governance/bundle/85-1/tests/test_spec_bundle_readback_record.py b/.worktrees/85-rr-out/RR85-1_new/tests/test_spec_bundle_readback_record.py
index 9cd52c16..f104496f 100644
--- a/doc/handoffs/2026/workflow-governance/bundle/85-1/tests/test_spec_bundle_readback_record.py
+++ b/.worktrees/85-rr-out/RR85-1_new/tests/test_spec_bundle_readback_record.py
@@ -100,4 +100,13 @@ def test_the_runner_reads_the_written_record_as_the_confirmation_of_the_bundle(t
         "EFFORT NOT_CHECKED",
     ]
+    confirmed = project.digest()
+    manifest = read_manifest(project.bundle)
+    manifest["not_built"] = ["這次不做第四件事，也不做第五件事。", "這次不發布新版本。"]
+    write_manifest(project.bundle, manifest)
+    changed = tmp_path / "out-changed"
+    again = runner("check", "--bundle", str(project.bundle), "--worktree", str(project.repo), "--out", str(changed))
+    assert again.code == 1, again.explain()
+    lines = (changed / "CHECK.txt").read_bytes().decode("utf-8").split("\n")
+    assert lines[3] == f"CONFIRMATION MISMATCH {confirmed} manifest={project.digest()}"
 
 
@@ -254,6 +263,9 @@ def test_a_bundle_whose_read_back_is_refused_gets_no_record(tmp_path: Path) -> N
     read_back.write_bytes(b"a read-back made by hand\n")
     answer = write_answer(tmp_path / "answer.txt", "1A")
-    result = readback(*record_args(project, read_back, answer))
-    assert refused(result.lines, result.code) == [f"OWNERSHIP_UNSAID {LEAF}: the state is INTEGRATED"]
+    result = readback(*record_args(project, read_back, answer, date="2026-13-01"))
+    assert refused(result.lines, result.code) == [
+        f"OWNERSHIP_UNSAID {LEAF}: the state is INTEGRATED",
+        "DATE_INVALID 2026-13-01",
+    ]
     assert not project.record_path.exists()
 
@@ -268,11 +280,45 @@ def test_an_english_bundle_gets_its_record_from_the_read_back_in_english_words(t
 def test_a_read_back_in_english_words_for_a_bundle_in_traditional_chinese_is_refused(tmp_path: Path) -> None:
     project = make_project(tmp_path)
-    chinese = project.manifest_path.read_bytes()
-    manifest = read_manifest(project.bundle)
-    manifest["sentence_language"] = "en"
-    write_manifest(project.bundle, manifest)
+    made = show_ok(project, tmp_path / "made.md").decode("utf-8")
+    # The read-back of this very manifest with only the fixed words in English (reference section 3):
+    # the digest, the base, the tag and every entry are those of the manifest.
+    english = [
+        ("# 票 85 第 2 版的讀回\n", "# Read-back of ticket 85, revision 2\n"),
+        (f"- 票: {LEAF}，第 2 版\n", f"- ticket: {LEAF}, revision 2\n"),
+        (
+            "- 是新票還是舊票: 新票（基準提交裡票的狀態列寫 PLANNED，沒有重開註記）\n",
+            "- ownership: a new ticket (the 狀態 row at the base: PLANNED, no reopening)\n",
+        ),
+        ("- 規格包清單的指紋（sha256）: ", "- manifest sha256: "),
+        ("- 基準提交: ", "- base: "),
+        (
+            "- 席位: 角色 implementation-standard，模型 model-a，強度 high\n",
+            "- seat: profile implementation-standard, model model-a, effort high\n",
+        ),
+        (
+            "- 強度檢查: 沒有：沒有程式檢查席位實際用的強度\n",
+            "- effort check: none: no program checks the effort the seat runs on\n",
+        ),
+        ("- 句子的語言: ", "- sentence language: "),
+        (
+            "- 列數: 你的原話 2 列（W），會做的事 3 列（S），不做的事 2 列（N），各照規格包清單裡的順序\n",
+            "- rows: 2 of the owner's words (W), 3 of what will be built (S), 2 of what will not be built (N), "
+            "each list in the order of the manifest\n",
+        ),
+        (
+            "| # | 你的原話 | 會做的事 | 不做的事 |\n",
+            "| # | The owner's words | What will be built | What will not be built |\n",
+        ),
+        (
+            "每一列只放一項：列的位置不表示哪一句對應你的哪一句原話。\n",
+            "Each row holds one entry: the place of a row does not pair a sentence with any of the owner's words.\n",
+        ),
+        ("## 每一列的出處\n", "## Where each row comes from\n"),
+    ]
+    for chinese, words in english:
+        assert made.count(chinese) == 1, chinese
+        made = made.replace(chinese, words)
     read_back = tmp_path / "read-back.md"
-    show_ok(project, read_back)
-    project.manifest_path.write_bytes(chinese)
+    read_back.write_bytes(made.encode("utf-8"))
     answer = write_answer(tmp_path / "answer.txt", "1A")
     result = readback(*record_args(project, read_back, answer))
diff --git a/doc/handoffs/2026/workflow-governance/bundle/85-1/data/spec-bundle-readback.md b/.worktrees/85-rr-out/RR85-1_new/data/spec-bundle-readback.md
index f661a07c..8287edb2 100644
--- a/doc/handoffs/2026/workflow-governance/bundle/85-1/data/spec-bundle-readback.md
+++ b/.worktrees/85-rr-out/RR85-1_new/data/spec-bundle-readback.md
@@ -22,5 +22,5 @@ The fixed words of the read-back follow the manifest's `sentence_language` (sect
 ## 2. The line on ownership
 
-Whether the revision reopens a ticket is not in the bundle: the ticket leaf's 狀態 row says it (spec-bundle.md, section 2). The script reads the leaf `ticket.leaf` at the commit `base` of `--repo`, never in the work tree, so the line is fixed by the manifest. A base that names no commit of the repository is a tool fault. The leaf gives the line `OWNERSHIP_UNREADABLE <leaf>: <detail>` when it is absent at the base, not a file there (its mode is not `100644` or `100755`), not UTF-8, or has no state row.
+Whether the revision reopens a ticket is not in the bundle: the ticket leaf's 狀態 row says it (spec-bundle.md, section 2). The script reads the leaf `ticket.leaf` at the commit `base` of `--repo`, never in the work tree, so the line is fixed by the manifest. A base that names no commit of the repository is a tool fault. The leaf gives the line `OWNERSHIP_UNREADABLE <leaf>: <detail>`, where `<detail>` is `absent at the base` when the base has no entry at that path, `not a file at the base` when its entry's mode is not `100644` or `100755` (a link is not read as its target), `not UTF-8 at the base` when its bytes are not UTF-8, and `no state row at the base` when it has no state row.
 
 The state row is the first table row whose first cell is exactly `狀態`, read as dispatch lint rule R7 reads it; its cell is the rest of the row, stripped. The state is the first word of the cell when the cell starts with that word in backticks and the word is one of the eight states of the ticket template. The reopening note is the text `reopened from` followed by `` `INTEGRATED` at `<integration commit>`; reason: <reason> ``, where the commit is 40 lower-case hex digits and the reason is the rest of the cell, stripped and not blank (ticket-ownership.md, section 5).
@@ -69,5 +69,5 @@ It is written in this order. A name in quotation marks is a row of the table "Th
 | rows value | `<a> of the owner's words (W), <b> of what will be built (S), <c> of what will not be built (N), each list in the order of the manifest` | `你的原話 <a> 列（W），會做的事 <b> 列（S），不做的事 <c> 列（N），各照規格包清單裡的順序` |
 | column headers | `#`, `The owner's words`, `What will be built`, `What will not be built` | `#`, `你的原話`, `會做的事`, `不做的事` |
-| closing sentence | `Each row holds one entry: no sentence answers the words on another row.` | `每一列只放一項：沒有哪一句是在回答別一列的原話。` |
+| closing sentence | `Each row holds one entry: the place of a row does not pair a sentence with any of the owner's words.` | `每一列只放一項：列的位置不表示哪一句對應你的哪一句原話。` |
 | heading of the sources | `## Where each row comes from` | `## 每一列的出處` |
 
@@ -83,5 +83,5 @@ The three lines on ownership of section 2 are fixed words too. The Traditional C
 The script translates nothing that the owner, a ticket or a drafting seat wrote: it makes no model call, and the owner confirms the words as they stand in the files. So a read-back in Traditional Chinese can still show a row's first cell or a reason in English, as the requirement file and the leaf write them.
 
-**How a text is written.** Every value written into the title, into the eight lines (the line on ownership included) and into a cell of the table is written as follows, and as nothing else: each line break (LF) as `<br>`, and each of the characters `` | ` * _ < > [ ] \ ~ & `` with one backslash before it. These are the characters that rule V13 keeps out of a sentence, so a sentence and an entry of `not_built` are shown exactly as they are written, and a quotation shows its words in a table cell without a character being read as markup or as the end of a cell. The lines of the fenced block are written as they are. A quotation or a row that holds another character that cannot be seen, of the Unicode general categories `Cc`, `Cf`, `Co`, `Cs`, `Cn`, `Zl` or `Zp` (a quotation's LF excepted), gives the line `UNSHOWABLE owner_words[<i>].quote: U+<hex>` or `UNSHOWABLE owner_words[<i>].row: U+<hex>`, counted from 0, for its first such character, and so does the reason of a reopening note, as `UNSHOWABLE state: U+<hex>`. Such a text cannot be shown as it is written, and the owner would confirm a text that the owner cannot see; the drafting seat or the control plane corrects the quotation against its source.
+**How a text is written.** Every value written into the title, into the eight lines (the line on ownership included) and into a cell of the table is written as follows, and as nothing else: each line break (LF) as `<br>`, and each of the characters `` | ` * _ < > [ ] \ ~ & `` of the value with one backslash before it; the `<br>` that stands for a line break is written as it is, without a backslash. These are the characters that rule V13 keeps out of a sentence, so a sentence and an entry of `not_built` are shown exactly as they are written, and a quotation shows its words in a table cell without a character being read as markup or as the end of a cell. The lines of the fenced block are written as they are. A quotation or a row that holds another character that cannot be seen, of the Unicode general categories `Cc`, `Cf`, `Co`, `Cs`, `Cn`, `Zl` or `Zp` (a quotation's LF excepted), gives the line `UNSHOWABLE owner_words[<i>].quote: U+<hex>` or `UNSHOWABLE owner_words[<i>].row: U+<hex>`, counted from 0, for its first such character, and so does the reason of a reopening note, as `UNSHOWABLE state: U+<hex>`. Such a text cannot be shown as it is written, and the owner would confirm a text that the owner cannot see. A quotation is never changed inside to pass: the drafting seat or the control plane quotes a verbatim part of the owner's words that holds no such character, corrects a row's first cell in the requirement file, which the control plane wrote, or corrects the reason in the leaf.
 
 When any of these lines is given, `show` prints them, then `READBACK REFUSED (<n>)`, where `<n>` is the number of those lines, writes nothing and exits 1. The order: `LINT`, `SCHEMA` or `LANGUAGE_UNSUPPORTED` alone, because nothing more is read; otherwise first the one line of the leaf, if any (`OWNERSHIP_UNREADABLE`, `OWNERSHIP_UNSAID` or `UNSHOWABLE state`), then the `UNSHOWABLE` lines of `owner_words` in the order of the list, a quotation before its row.
@@ -105,5 +105,5 @@ The language of the read-back changes none of this. Every line on standard outpu
 The record is written beside the bundle directory, where `check` looks for it: the bundle directory, with links resolved, and its name followed by .confirmation.json in its parent directory. When anything is there already, the line is `RECORD_EXISTS <path>`: a record is never replaced, because it holds an answer that was given. A changed bundle is a new directory and gets its own record.
 
-The checks are made in this order, and every line found is printed: the lines of sections 1 to 3 (the read-back cannot be made), then `READBACK_MISSING` or `READBACK_DIFFERS` (only when the read-back can be made), `ANSWER_INVALID`, `DATE_INVALID`, `SOURCE_INVALID` or `SOURCE_MISSING`, `ROW_INVALID`, or `ROW_NOT_FOUND` when the source was read, and `RECORD_EXISTS`. Then `RECORD REFUSED (<n>)`, where `<n>` is the number of those lines, and exit 1; nothing is written.
+The checks are made in this order, and every line found is printed: the lines of sections 1 to 3 (the read-back cannot be made), then `READBACK_MISSING` or `READBACK_DIFFERS` (only when the read-back can be made), `ANSWER_INVALID`, `DATE_INVALID`, `SOURCE_INVALID` or `SOURCE_MISSING`, `ROW_INVALID`, or `ROW_NOT_FOUND` when the source was read, and `RECORD_EXISTS`. Every check after the read-back is made whether or not the read-back can be made: a line of sections 1 to 3 leaves out only `READBACK_MISSING` and `READBACK_DIFFERS`. Then `RECORD REFUSED (<n>)`, where `<n>` is the number of those lines, and exit 1; nothing is written.
 
 When there is none, the record is one JSON object with the keys `schema_version` (`1`), `manifest_sha256` (the digest of section 1) and `owner_answer`, an object with the keys `date`, `source`, `row` and `quote`, in this order, written as the bytes of
@@ -120,5 +120,5 @@ The record is a file of the repository, and `check` does not stop a record that
 - that a read-back of exactly that manifest, with the line on ownership of the leaf at its base, is the file given as the read-back;
 - that the quotation is the bytes of the answer file;
-- that the source is a file of the repository and holds the row;
+- that the source is a regular file in the work tree, by rule V1, with a table row whose first cell is the row; not that the file or the row is committed;
 - that no record is replaced.
 
```

#### Manifest (S85R2-01, -03 to -06, -11, -14, -15)

In `manifest.json`, make three kinds of change, and change nothing else (`mutations` stay as they are; M27 is red on the rewritten case).

1. Set `"ticket": {"leaf": "modules/tickets/workflow-governance/85-read-back-generator.md", "revision": 3}`.
2. Set these digests:

```json
"tests": [
  {"file": "tests/spec_bundle_readback_support.py", "sha256": "9420fea4c7e4f53889b6f4944b0b954e63a7bd80d91ede5e0d459cb7355ecd21", "install_to": "tests/spec_bundle_readback_support.py"},
  {"file": "tests/test_spec_bundle_readback_show.py", "sha256": "4ce31148dae035bc63ea5a018dd81d013f744e79de3bebb9e2f078976888c9b8", "install_to": "tests/test_spec_bundle_readback_show.py"},
  {"file": "tests/test_spec_bundle_readback_record.py", "sha256": "4390586cbd3825fff7f9e5702d3c03cb6ece2e9ce187095288640f106548a69e", "install_to": "tests/test_spec_bundle_readback_record.py"}
],
"data": [
  {"file": "data/spec-bundle-readback.md", "sha256": "97cffe364995f67db452c7e7728ea1f93771b22e378949f12e23bd28368d8afa", "install_to": "unreleased/skills/johnny-project-takeover/references/spec-bundle-readback.md"}
]
```

3. Replace the `text` of the twelve sentences in the table below (S2 to S64), each at its place. Append the two new entries S66 and S67 after S65, in that order, as `{"case": "tests/test_spec_bundle_readback_show.py::<case>", "text": "<new>"}`.

Write the file with `json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"`, as today. With these changes and `base` and `branch` filled, the base's lint passes, and `red` gives `RED VALID` with 67 cases.

#### S85R2-12: leaf, decision 4

```text
the 83-4 quotations hold none (probe: the prototype made the read-back of `83-4`)
```

```text
the quotations and rows of bundle `83-4` hold none (checked by script in the rule-only review RR85-1, and pinned by `test_the_read_back_of_bundle_83_4_lists_every_entry_of_its_manifest_in_order`)
```

#### S85R2-13: leaf, decision 3

Ruling: reading `schema_version` is within section 6 ("for a bundle of schema 3"). Reading `ticket` and `base` is not within section 2's words. However, the same section 2 sends the reader to the leaf's 狀態 row, and only these two keys lead there. Ticket 85 keeps the reading and does not change spec-bundle.md. A later revision of ticket 83's reference should write it in.

```text
That is wider than the words of section 2, "reads these keys and nothing else of the bundle", because item B needs the leaf and the format puts its path in `ticket`; a point for the rule-only review.
```

```text
That is wider than the words of section 2, "reads these keys and nothing else of the bundle", because item B needs the leaf and the format puts its path in `ticket`. The same section says that the leaf's 狀態 row, not the bundle, tells whether a revision reopens a ticket, and only `ticket` and `base` lead to that row, so the two sentences cannot both be kept word for word. The rule-only review RR85-1 ruled that this ticket keeps the reading and does not change spec-bundle.md ("Not in this ticket", first entry); the control plane adds a carried row to the requirement for the next revision of spec-bundle.md, to name `schema_version`, `ticket` and `base` among the keys that a read-back program reads.
```

#### S85R2-16: leaf, decision 15

```text
one boundary (one script), a finite matrix (65 cases) and deterministic verification.
```

```text
one boundary (one script), a finite matrix (67 cases), deterministic verification, and no unresolved design decision but the one that decision 17 (4) marks as the brief's (a bundle in a third language), which the control plane puts to the owner with the read-back; the decision is `READY_LOW_MODEL` once the owner has answered it.
```

#### S85R2-14: the leaf's restated counts, lists and revision

Each old text occurs once in the leaf.

| Place | Old | New |
| --- | --- | --- |
| 規格撰寫 AI row | `revised to revision02 by the ticket-drafting seat D85-2 after order item 0y` | `revised to revision02 by the ticket-drafting seat D85-2 after order item 0y, and to revision03 by the control plane with the exact fixes of the rule-only review RR85-1` |
| Agent Context binding row | `ticket revision02 /` | `ticket revision03 /` |
| Closure revision row | `revision02, the closure revision of a new ticket that is dispatched first; revision01 was never dispatched` | `revision03, the closure revision of a new ticket that is dispatched first; revisions 01 and 02 were never dispatched` |
| decision 1 | `the leaf's revision, revision02 since order item 0y` | `the leaf's revision, revision03 since the rule-only review RR85-1` |
| decision 10 | `They collect at the base (65 cases)` | `They collect at the base (67 cases)` |
| decision 12 | `one sentence for each of the 65 cases` | `one sentence for each of the 67 cases` |
| decision 12 | `because its case now pins the Traditional Chinese fixed words.` | `` because its case now pins the Traditional Chinese fixed words. Revision03 rewrites twelve sentences and appends two, for the cases `[not-a-file]` and `[zh-hant]`, as the rule-only review RR85-1 gave them. `` |
| decision 13 | `is the eleven quotations, the 65 sentences and the ten entries` | `is the eleven quotations, the 67 sentences and the ten entries` |
| decision 17 | `` `test_a_bundle_in_another_language_gets_no_read_back` (`ja`, `zh-Hant-TW`, `en-GB`) `` | `` `test_a_bundle_in_another_language_gets_no_read_back` (`ja`, `zh-Hant-TW`, `en-GB`, `zh-hant`) `` |
| TDD 2 | `` `test_a_bundle_in_another_language_gets_no_read_back` three forms `` | `` `test_a_bundle_in_another_language_gets_no_read_back` four forms `` |
| TDD 3 | `(absent, not UTF-8, no state row)` | `(absent, not UTF-8, no state row, not a file)` |
| defect table, row 1 | ``(`[zh-Hant-TW]`, `[en-GB]`)`` | ``(`[zh-Hant-TW]`, `[en-GB]`) or another case of a supported one (`[zh-hant]`)`` |
| 完成定義, RED | `` **RED**: `RED VALID`, 65 cases, every one failed. `` | `` **RED**: `RED VALID`, 67 cases, every one failed. The rule-only review RR85-1 ran the base runner's `red` on revision03's test files and sentences at `6da4c972`: `67 failed`, `RED VALID`. `` |
| 完成定義, RB | `holds the eleven quotations, the 65 sentences and the ten entries of the frozen manifest` | `holds the eleven quotations, the 67 sentences and the ten entries of the frozen manifest` |

The drafting seats' own counts ("`65 failed`" in decision 9 and in the seat's red of 完成定義, "`55 passed`" and "`65 passed`" in decision 10) are history, and they stay.

### Sentences and fixed strings replaced

| Place | Old | New | Reason |
| --- | --- | --- | --- |
| closing sentence, `zh-Hant` | 每一列只放一項：沒有哪一句是在回答別一列的原話。 | 每一列只放一項：列的位置不表示哪一句對應你的哪一句原話。 | claims a meaning (S85R2-08) |
| closing sentence, `en` | Each row holds one entry: no sentence answers the words on another row. | Each row holds one entry: the place of a row does not pair a sentence with any of the owner's words. | the same |
| S2 `test_the_same_manifest_gives_the_same_bytes_on_a_console_that_is_not_utf8` | 同一份規格包清單，不論用一般方式還是在不是 UTF-8 的主控台上執行，產生的讀回文件每個位元組都相同，換行沒有 Windows 式的歸位字元，螢幕上印的那一行也相同，而且只用 ASCII 字元。 | 同一份規格包清單，不論在哪種文字編碼的命令視窗上執行，產生的讀回文件每個位元組都相同，沒有 Windows 式換行留下的多餘字元，視窗上印出的那一行也相同，而且只用英文字母、數字和一般符號。 | English terms and jargon (S85R2-11) |
| S3 `test_a_quotation_is_shown_as_written_with_its_line_breaks_and_markup_characters` | 你的原話有換行、豎線、星號或方括號這類排版符號時，讀回表格的格子照原樣顯示：換行還是換行，符號不會被當成表格線或格式。 | 你的原話有換行、豎線、星號或方括號這類排版符號時，讀回把換行寫成換行標記、在每個符號前加一個反斜線，所以在會排版的檢視器裡照原樣顯示，符號不會被當成表格線或格式。 | bytes carry marks; true only when rendered (S85R2-11) |
| S4 `test_a_quotation_with_a_character_that_cannot_be_seen_is_refused[tab]` | 你的原話裡有看不見的定位字元時，不產生讀回，並指出是哪一段原話的哪一個字元，因為你會確認到一段看不見的字。 | 你的原話和它那一列的標題裡有按 Tab 鍵打出的那種看不見的空白、票的重開理由裡也有看不見的字元時，不產生讀回，並依序指出理由、原話和列標題裡的那一個字元。 | test now pins row and reason (S85R2-04); Tab in place of 定位字元 |
| S5 `test_a_quotation_with_a_character_that_cannot_be_seen_is_refused[carriage-return]` | 你的原話裡有看不見的歸位字元時，不產生讀回，並指出是哪一段原話的哪一個字元。 | 你的原話和它那一列的標題裡有 Windows 式換行留下的看不見字元、票的重開理由裡也有看不見的字元時，不產生讀回，並依序指出理由、原話和列標題裡的那一個字元。 | the same; 歸位字元 is jargon |
| S6 `test_a_quotation_with_a_character_that_cannot_be_seen_is_refused[zero-width-space]` | 你的原話裡有零寬度空白這種看不見的字元時，不產生讀回，並指出是哪一段原話的哪一個字元。 | 你的原話和它那一列的標題裡有零寬度空白這種看不見的字元、票的重開理由裡也有時，不產生讀回，並依序指出理由、原話和列標題裡的那一個字元。 | test now pins row and reason (S85R2-04) |
| S17 `test_a_leaf_that_cannot_be_read_at_the_base_refuses_the_read_back[not-utf8]` | 票在基準提交裡不是 UTF-8 文字時，不產生讀回，並說明基準裡的這張票讀不出來。 | 票在基準提交裡的文字編碼讀不出來時，不產生讀回，並說明基準裡的這張票讀不出來。 | English term (S85R2-11) |
| S21 `test_a_bundle_that_the_lint_refuses_gives_no_read_back` | 規格包清單的基準還沒填上、檢查工具不通過時，不產生讀回，只說明檢查工具沒有通過。 | 規格包清單的基準還沒填上，或資料夾裡沒有清單，使檢查工具不通過時，不產生讀回，只說明檢查工具沒有通過。 | test now pins exit 3 of the lint (S85R2-05) |
| S32 `test_the_runner_reads_the_written_record_as_the_confirmation_of_the_bundle` | 寫好的確認紀錄放在規格包旁邊，席位第一步的檢查認得它，判定這份規格包已經確認過。 | 寫好的確認紀錄放在規格包旁邊，席位第一步的檢查認得它，判定這份規格包已經確認過；之後清單再改一個字，同一個檢查就判定紀錄對不上。 | test now pins the refusal of a changed manifest (S85R2-15) |
| S38 `test_an_answer_file_that_would_change_the_quotation_is_refused[byte-order-mark]` | 存放回覆的檔案開頭有位元組順序記號時，不寫確認紀錄並說明原因，因為引文會多出一個看不見的字。 | 存放回覆的檔案開頭有一個看不見的編碼記號時，不寫確認紀錄並說明原因，因為引文會多出一個看不見的字。 | jargon (S85R2-11) |
| S42 `test_an_answer_file_that_would_change_the_quotation_is_refused[not-utf8]` | 存放回覆的檔案不是 UTF-8 文字時，不寫確認紀錄，並說明原因。 | 存放回覆的檔案的文字編碼讀不出來時，不寫確認紀錄，並說明原因。 | English term (S85R2-11) |
| S54 `test_a_bundle_whose_read_back_is_refused_gets_no_record` | 這份規格包因為票的狀態說不清楚而做不出讀回時，也不寫確認紀錄，並說明原因。 | 這份規格包因為票的狀態說不清楚而做不出讀回時，也不寫確認紀錄，並說明原因，回覆日期這類其他的問題也一起列出。 | test now pins the later checks (S85R2-02) |
| S64 `test_a_read_back_in_english_words_for_a_bundle_in_traditional_chinese_is_refused` | 句子是繁體中文的規格包，給你看的讀回卻是英文固定文字時，不寫確認紀錄，並說明這份讀回不是現在這份清單的讀回。 | 句子是繁體中文的規格包，給你看的讀回只把固定文字換成英文、其他每個字都一樣時，不寫確認紀錄，並說明這份讀回不是現在這份清單的讀回。 | test rewritten (S85R2-01) |
| S66 `test_a_leaf_that_cannot_be_read_at_the_base_refuses_the_read_back[not-a-file]` | (new) | 票在基準提交裡不是一般檔案、而是指向別處的連結時，不產生讀回，並說明基準裡的這張票不是檔案。 | new case (S85R2-03) |
| S67 `test_a_bundle_in_another_language_gets_no_read_back[zh-hant]` | (new) | 句子語言標成繁體中文、但大小寫寫得不一樣時，也不產生讀回，並說明不支援這個標記。 | new case (S85R2-06) |

### Questions only the owner can answer

1. **A bundle whose sentences are in a language other than Traditional Chinese or English.** Your option "3B" said "先支援繁體中文與英文", and did not say what such a bundle gets. The control plane's brief chose A. A: no read-back; the script says the language is not supported (drafted; it costs nothing today, because every bundle here is in Traditional Chinese). B: a read-back whose fixed words are English, with one line saying that the language is not supported (you could still confirm it, in mixed languages).
2. **How much of your question a row of your words shows.** Today a row shows only your answer ("1B", "AAA", "A"). The row of the requirement file that holds the question appears only in the list of sources at the end, as its title. A: as drafted. B: each row of your words also shows that title beside the answer (longer rows, but you see what each answer replied to). No rule or earlier answer decides this.
3. **Whether the read-back itself tells you what a reply means.** By your "2A" of 2026-12-11, any reply to a read-back counts as your confirmation, and it is quoted word for word. Today the generated file does not say so; the control plane says it in the chat. A: as drafted. B: the file ends with one more line, "你對這份讀回的任何回覆，都會一字不改地記成你的確認。" B changes bytes that the tests pin, so it needs one more short revision before the dispatch.

### Residue

- The refused character classes use the Unicode database of the Python that runs the script, and so does V13 of the lint. A quotation with a character newer than Python 3.11's database (for example an emoji added in Unicode 15) is refused on 3.11 and would be shown on a later Python. The runner and CI use 3.11. S85R2-10 gives the way through.
- A first cell of a requirement row that holds `|`, even as `\|`, cannot be matched by `--row`, because R7's reading splits at the first `|`. No row of REQ-044 holds one.
- The following are untested and minor: `show` replacing an existing `--out`; `--out` that is a directory; `SOURCE_INVALID ...: not UTF-8`; a `--read-back` that is a directory; an answer in another Unicode normal form.
- The runbook's registry names `xhigh` for `implementation-standard`, while the manifest's `high` comes from the usage expectation. This is the carried row "The registry's `xhigh` against the observed `high`", not this ticket's matter.
- Captures and scripts of this review: `.worktrees/85-rr-out/RR85-1_*` (`RR85-1_red/` and `RR85-1_red2/RED.txt`, `RR85-1_a45.txt`, `RR85-1_a7.txt`, `RR85-1_new/` with the revised files, `RR85-1_diffs.patch`). The scratch directory is emptied.

## Revision03: the exact fixes applied (control plane, 2026-12-18)

The section above is the review seat's, copied in unchanged from `.worktrees/85-rr-out/SECTION.md` (not tracked). It holds two literal U+200B characters: one in a removed line of the diff, and one in the sentence that names the escape, where the six characters of the escape were meant. Before the seat was started the control plane looked up the provider's current models (order item 0x, 2026-12-18): no newer model in the seat's tier, no change proposed.

Verdict `CHANGES_REQUESTED`, sixteen findings, each with its exact fix. The control plane applied all sixteen word for word as revision03 and declined none:

- **The two acceptance files and the reference** (S85R2-01 to S85R2-10 and S85R2-15): the reviewer's revised files, whose sha256 values are the ones its section gives for the manifest. The control plane compared the changed lines of the section's diff with the difference between the files of revision02 and the revised files: they are the same lines. The diff of the section has less context than `git apply` needs for the reference, so the files were copied and not patched. `tests/spec_bundle_readback_support.py` is unchanged.
- **The manifest** (S85R2-01, -03 to -06, -11, -14, -15): built by the control plane from revision02's manifest by the three kinds of change the section names: `ticket.revision` 3, the four digests, twelve sentences replaced and two appended (67 sentences for 67 cases; 28 mutations, unchanged). It equals the reviewer's own file but for `ticket.revision`, which that file still held as 2 while the section says 3; the section is the fix text. Its sha256 with `<AT_DISPATCH>` still in is in the commit of this revision.
- **The leaf** (S85R2-12, -13, -14 and -16): seventeen replacements, each old text found exactly once.
- **S85R2-13**: the carried row is added to `REQ-20261120-044` ("Carried from wave 3", source "ticket 85 rule-only review `RR85-1` (S85R2-13, residue)"), with the residue notes of the review.

No further review round under the strict tier (L-19).

### Questions with the owner before the read-back

The review leaves three questions that only the owner can answer (its section, "Questions only the owner can answer"): what a bundle in a third language gets; how much of the question a row of the owner's words shows; whether the read-back itself says that any reply counts as the confirmation. The second and third change bytes that the acceptance tests pin if the owner chooses their option B, and the manifest's digest with them, so the control plane puts all three to the owner before it fills `base` and `branch` and makes the read-back, and not with the read-back as the leaf's decision 15 words it. An option B is drafted by a new drafting run, since the review gave the Traditional Chinese line of the third question only.

### Token use before the dispatch, so far

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting, revision01 (`D85-1`) | 90 | 27586655 | 175745 | no expectation is recorded for a drafting seat |
| Drafting, revision02 (`D85-2`) | 53 | 8914760 | 84826 | no expectation is recorded for a drafting seat |
| Rule-only review of revision02 (`RR85-1`) | 71 | 13814928 | 99096 | within both limits of `ticket-review` (110000 output, 23000000 processed) |

For T18: this is the first rule-only review of wave 4 within its expectation. Its brief told the seat to do the mechanical checks by script first and to write each finding once; the ticket is also smaller than ticket 83's revisions (three test files against twelve).

## The owner's answers to the review's questions (2026-12-18)

The control plane put the three questions to the owner in Chinese, each with its options, a recommendation and the effects; the wording is in `REQ-20261120-044`, the row of 2026-12-18 on this review. The owner answered "1A2A3B" (order item 0z): a bundle in a third language gets no read-back, as drafted, and this is now the owner's decision and no longer the brief's; a row of the owner's words shows the quotation alone, as drafted; the read-back ends with one more line that says any reply is recorded word for word as the confirmation.

The third answer changes the bytes of every read-back, so a new drafting run revises the reference, the two acceptance files, the sentences and the manifest to revision04. The review worded the line in Traditional Chinese only; the drafting seat words the English one. No further review round under the strict tier (L-19): the code review judges revision04's change.

## Revision04: the draft revised for the owner's answers to the review (2026-12-18)

A third drafting run (`D85-3`, profile `ticket-review`, effort `high`, a new seat) revised the leaf and bundle `85-1` from a brief of the control plane (`.worktrees/85-draft3-out/D85-3_BRIEF.md`, not tracked). The control plane copied the five changed files in unchanged; the test helper did not change. The manifest's sha256 with `<AT_DISPATCH>` still in is `1478d211feecd7dd191cc4438e6e8ea8c09ac9979b0302dc6f3c71d0a2b17561`; its `ticket.revision` is 4. The leaf's 狀態 stays `PLANNED`. Before the seat was started the control plane looked up the provider's current models (order item 0x, 2026-12-18): no newer model in the seat's tier, no change proposed.

### What changed

- **The line on replies** (answer "3B"). A read-back ends, after the block of sources and an empty line, with one more line. For a Traditional Chinese bundle it is the owner's chosen words, unchanged: "你對這份讀回的任何回覆，都會一字不改地記成你的確認。" The reference holds it as a row of the fixed words and says how it stands with the answer files that `record` refuses: a refused file is not a recorded answer, and none of the owner's words is changed. Both golden cases pin it; a new case of `record` refuses a read-back that lacks only this line.
- **A bundle in a third language** (answer "1A") and **what a row of the owner's words shows** (answer "2A"): no behaviour changes; the leaf says what was decided and cites order item 0z.
- `owner_words` gains the quotation "1A2A3B" of the row of order item 0z; the control plane checked that each of the twelve rows occurs once as a first cell of the requirement file and holds its quotation, and that the manifest's four digests are those of the files.
- Counts: cases and sentences 67 to 68; mutations 28 to 31 (M29 to M31); `not_built` stays 10. The first and the fifty-sixth sentence are reworded, because their cases now pin the new line; every id is kept.

### What the drafting seat chose where no rule decides

- **The English line**: "Any reply you give to this read-back will be recorded word for word as your confirmation." The question to the owner worded the Traditional Chinese line only. The seat wrote "you", as the Chinese line says 你, where the other English fixed words say "the owner". No bundle of this repository is in English; the code review judges the wording.
- An empty line before the line, so that a viewer shows it as a paragraph of its own; the row name "line on replies"; a new case of `record` in place of relying on the existing ones; the entry on what a row shows under "Not in this ticket".

### Points the drafting seat leaves

Decision 17 (2) of the leaf still says that the rule-only review judges the Traditional Chinese wording. It did, for revision02; the English line of revision04 is judged by the code review. The control plane leaves the sentence as it is and names the point in the dispatch.

### The drafting seat's runs, as it reports them

In a scratch clone of `cp/wave3` at `a76c9a4e3d84da8d86a725f60e2153ca00079a87` with the files committed, and `base` and `branch` filled in a copy of the manifest: the lint passes without `--ticket`; the base runner's `red` collects 68 cases, all 68 fail with `AssertionError: the script does not exist`, and it prints `RED VALID`; with a throwaway prototype both acceptance files gave `68 passed`, and the new case failed under the change of M31; `mypy --strict --python-version 3.11` is clean on the three test files; `lookup` prints `LOOKUP PASS 3`. These are the seat's statements. No rule-only review follows (L-19); the control plane runs the lint and RED0 on the frozen bundle before the dispatch, and the code review judges the change.

### Token use before the dispatch, so far

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting, revision01 (`D85-1`) | 90 | 27586655 | 175745 | no expectation is recorded for a drafting seat |
| Drafting, revision02 (`D85-2`) | 53 | 8914760 | 84826 | no expectation is recorded for a drafting seat |
| Rule-only review of revision02 (`RR85-1`) | 71 | 13814928 | 99096 | within both limits of `ticket-review` (110000 output, 23000000 processed) |
| Drafting, revision04 (`D85-3`) | 41 | 5641826 | 52087 | no expectation is recorded for a drafting seat |

For T18: 55958169 processed and 411754 output tokens before the dispatch, over four seats. Two of the three owner questions that changed pinned bytes were found after a draft was written (the language of the fixed words, the line on replies); each cost one more drafting run.

## Read-back of revision04 (the owner's answer)

Bundle `85-1` was frozen before the read-back, as the leaf's decision 9 and reference section 1 ask: the manifest's `base` is `984196da1dc4fa103ae5a5f288176443a52c6814`, the commit of `cp/wave3` that holds the leaf of revision04 (`PLANNED`) and the bundle, and its `branch` is `cp/wave3-85-readback`; no other byte of the bundle changed since that commit (commit `bea4d334`). The manifest's sha256 is `758c6fb6a2cff10b57a282dde20cd64566b0eacd51bd91d361faf50d170a8f4d`, and the base's lint gives `LINT PASS`.

The control plane made the read-back by hand, because the script does not exist yet (order item 0r), with a scratch script that follows reference section 3: the Traditional Chinese fixed words, the line on ownership "新票（基準提交裡票的狀態列寫 PLANNED，沒有重開註記）" read from the leaf's 狀態 row at the base with git, twelve rows of the owner's words, 68 of what will be built and ten of what will not, the block of sources, and the line on replies last. The file is `.worktrees/85-readback/READBACK-85-1.md` (not tracked): 192 lines, 24164 bytes, sha256 `45f0bb0263cb3cbf85cf34c39b0bc1ff361ff042acb965a729d8ac9f52c19105`. Its line and byte counts equal those the drafting seat `D85-3` reported for its throwaway prototype on the same manifest with another base of the same length. The comparison RB of the code review sets the candidate's read-back beside this file.

The message to the owner (2026-12-18) held the file, a summary by groups written by hand and marked as not reviewed (order item 0y (2)), the by-hand table of the owner's words beside what the drafting seats were asked, and the list of what the owner did not say and the control plane or a seat added. It said first that any reply counts as the confirmation and is quoted word for word. The owner answered on 2026-12-20: "解決後有進度才更新" (`REQ-20261120-044`, row "Owner answer 2026-12-20 (the read-back of ticket 85 revision04, "解決後有進度才更新")"; order item 0aa). The answer speaks of when the issues are updated, which the message asked last; by order item 0t (2) it is the confirmation, and it asks for no change of the bundle. The control plane tells the owner this reading in its next report.

## Dispatch of revision04

**The confirmation record** `doc/handoffs/2026/workflow-governance/bundle/85-1.confirmation.json` was written by hand (order item 0r): `schema_version` 1, the manifest's sha256, and the owner's answer of 2026-12-20 quoted whole, with the row that records it.

**The worktree.** The control plane made `.worktrees/85-generator` on the new branch `cp/wave3-85-readback` at the base and changed nothing in it.

**RED0** (the control plane, before the dispatch): the base runner's `red` on the frozen bundle, with that worktree, in a scratch directory of the control plane: `68 failed`, each with `AssertionError: the script does not exist`, and `RED VALID`, exit 0; the scratch directory is empty after it. The captures are in `.worktrees/85-cp-out/`, not tracked. The control plane also ran the runner's `check` once on the worktree, to see the record read before a seat is started: `HEAD OK`, `BRANCH OK`, `STATUS CLEAN`, `CONFIRMATION OK` with the manifest's digest, and `EFFORT OK high` from the control plane's own shell; the seat's own `check` is the one that counts.

**The state row** of the leaf is `IN_PROGRESS` with the manifest's digest, and the bundle lint with `--ticket` passes.

**The dispatch file** is `doc/handoffs/2026/workflow-governance/dispatch/JAS-85-1.yaml` (linted without `--ticket`, because the state row holds the manifest's digest): the fields of the bundle's seat instruction with this host's values, for a new `implementation-standard` seat in `.worktrees/85-generator`, run id `JAS85-1`, out directory `.worktrees/85-generator-out`. Its `steps` are those of the leaf's **Order** bullet, with the runner's own `check`, `install` and `red` first: this is the first bundle whose seat does none of them by hand. Before the seat was started the control plane looked up the provider's current models (order item 0x, 2026-12-20): no newer model in the seat's tier, no change proposed.

Five lines of the dispatch file are the control plane's and not the leaf's. (1) "after a commit that follows a run of any other step, run that step again", so that every capture is of the candidate. (2) "each patch is checked by you to apply and to parse before mutate runs it" (ticket 83, S83R8-01). (3) "starting an agent of your own" among the prohibitions (`AGENTS.md`, P0; order item 0o). (4) "every fixed word of the read-back is the reference's, byte for byte, in both languages, and none is worded by you": the English line on replies is the drafting seat's wording and was read by no rule-only review, so the code review judges it, and the implementing seat changes none. (5) "naming a model or a provider in the script or in a test of yours" among the prohibitions (order items 0w and 0x).

## Revision05: the reopening, the read-back shows the answers to the list of cases (draft and bundle `85-2`, 2026-12-24)

Ticket 83 revision12 gives a project a list of the cases that must be tested, which every bundle answers; its rule-only review found that the answers reach no reader before the confirmation (finding S83R11-03), so the new lint is not released before the read-back shows them. The read-back generator is this ticket's feature, and this ticket is `INTEGRATED`, so the change reopens it (`REQ-20261120-044`, order items 0ak item 5 and 0ap; ticket 83's decision U1).

A ticket-drafting seat (run `D85-5`, profile `ticket-review`, effort `high`) wrote revision05 of the leaf and bundle `85-2` from a brief of the control plane (not tracked), against `5daaf24c208cb9dfa75bec5b01336f407dae3dae`, in one working copy that the control plane made for it. The control plane copied the eight files in unchanged: the leaf whole (it replaces revision04's text; the decisions of revisions 01 to 04 are kept by a pointer to the commit that holds them), the manifest (sha256 `3a083437e63fc5c81c9ea7b99b9ed3e5c4b8516d765bdf8c3d6d0bc84ddf5bfc`, `base` and `branch` `<AT_DISPATCH>`), the whole reference as it reads after the next release, one kept edit (old and new text) and three test files.

### What the control plane checked of the draft

The eight files hold no CR byte and end in a line break; only the leaf stood in the checkout before; the leaf and the manifest have the digests the seat reported. Each entry of `owner_words` names a row that occurs once as a first cell in the requirement file, and its quotation occurs in that row. The digest of each `tests` and `data` entry is that of its file. No file holds a name the repository must not hold. Looked at, not taken from the seat's statement: the seat's working copy printed nothing for `git status --porcelain --ignored` and stood at the commit above; its scratch folder was empty. The control plane did not run the acceptance tests or the red rule; the rule-only review does.

### What the drafting seat reports

- **The block**, shown only for a bundle whose manifest holds `cases`, after the closing sentence and before the sources: the list and its digest; one line of counts (open rows, covered, answered "does not apply", closed); one table row per answer, in the list's order: the row's id, the case in the list's words, and either the covering case's own plain sentence of the bundle or the reason; a closing line saying that no program judges the answers. A cover that is an entry of `pass_at_base` is shown by its name, because it has no sentence. A closed row is counted only.
- **The list is the one at the base**: the script lists the folder at the manifest's base in `--repo`, reads the list, and refuses a bundle whose `list_sha256` is not that list's (`CASES_LIST_DIFFERS`), so the owner is never shown answers to another list. Everything else of the list's form is the lint's to judge; the script runs the lint beside it and nothing of the project.
- **A bundle without `cases`** gives today's bytes: the fourteen committed bundles gave the same exit, lines and file through the prototype as through the published script, and revision04's 68 cases run against the new script.
- **Order of dispatch**: after ticket 83 revision12 is `INTEGRATED`; the script and the tests run ticket 83's lint where it then stands (`release-edits/83/`), not a second copy; one test pins seventeen statements of ticket 83's reference.
- **Where the files wait**: the whole script and the whole reference under `doc/handoffs/2026/workflow-governance/release-edits/85/`, with one kept edit; the release moves them in the same version as ticket 83's; V1 printed `verified`.
- **Probes** in the working copy: the base runner's `red`, `30 failed`, `RED VALID`; with prototypes of this script and of ticket 83's lint `30 passed`, and the P1 set `518 passed, 1 skipped`; each of the 29 mutations turned its case red; `mypy --strict` clean; `LOOKUP PASS 3` (tickets 18, 65 and 66); the published lint passes on a copy with base and branch filled.
- These are the seat's statements; the rule-only review repeats what it needs.

### Choices of the drafting seat where no rule decided

The block's place; a closed row is counted only; the script checks the list's digest itself; a list or answers that do not fit after the lint passed are a tool fault, not a refusal; no new lines in the block of sources; a cover with a sentence is shown by its sentence only.

### Open with the owner

Nothing must be answered before the dispatch.

### Token use of the drafting of revision05

| Seat | Calls | Processed | Output | Expectation (`ticket-review`) |
| --- | --- | --- | --- | --- |
| `D85-5` | 124 | 37070249 | 166708 | processed 23000000, output 110000: over on both |

## Revision05 (commit `b4c033e7`), independent `ticket-review` seat

Run `RR85-5`, profile `ticket-review`, effort `high`, in the working copy `.worktrees/slot-01`, detached at `05df54acff0b1617326fba0469dff44d0fb7173f`, with Python 3.11 of the venv, pytest 9.1.1 and mypy 2.3.0. The seat did not draft this revision. Every number below was measured by this seat unless it says it is the drafting seat's.

**Verdict: `CHANGES_REQUESTED`.** Three findings of medium severity and twelve of low severity, each with its exact fix. No question for the owner.

### Found correct

- **The template, field by field.** Every row of the table is present and filled; the `johnny-boundary`, `johnny-ownership` and `johnny-ownership-lookup` blocks are present; the first line of 使用者拍板與可觀察結果 is `Process tier: strict.`; the six defect classes have a row each; 角色指派, the N/A reason of the frontend section, the four TDD items, 完成定義 with the mutation evidence, 正式環境移植 and 完成回寫 are there.
- **The reopening, by `ticket-ownership.md` section 5.** The 狀態 row is `PLANNED`; reopened from `INTEGRATED` at the full id `a1ea35d91a492a15b0a84ddbc949b192bfca9bb1`, which is the commit the integration record names (`wave3-integration-2026-11-18.md`, section "Ticket 85 (2026-12-20, wave 4)", column "Integration commit", `a1ea35d9`; `git log -1`: "integrate ticket 85 revision04 (9e7e8b45)"); the reason is one sentence that names the change and the requests; the row carries no digest token (item 3). The Agent Context binding row names revision05, and the Closure revision row says a new closure revision whose first code review is its initial review (items 1 and 4). The boundary changes, so the leaf carries a lookup block (item 5).
- **What a reopening must keep.** Compared with revision04 (`git show b4c033e7^:<leaf>`, the same bytes as at `41430d2d`): the two features of the ownership block are kept; revision04's decisions 1 to 17, its TDD lists, its owner's words and its 完成定義 are replaced by a pointer to `41430d2d`, which holds them; its completion record (`9e7e8b45`, integrated at `a1ea35d9`) is kept; its digest token stays in history and in its review records. Nothing that section 5 requires was lost.
- **Ownership and cut.** `ticket_ownership.py lookup` on the leaf printed the three candidates of the block (tickets 18, 65 and 66) and `LOOKUP PASS 3`; `map --check` printed `MAP OK 285`; `gate --base b4c033e7^ --candidate b4c033e7` printed `OWNERSHIP PASS`. The block changes the feature `spec bundle read-back generator`, which this `INTEGRATED` ticket owns, so it is a reopening and not a new ticket; ticket 83's decision U1 gives the same cut. One observable closure: the owner reads, before the confirmation, each open row with its answer, from a read-back that refuses answers to another list; the reading of the list cannot be accepted without the block, so they are one closure (`ticket-decomposition.md`, Closed decision and Decomposition method).
- **The manifest.** With `base` `05df54ac…` and `branch` `wave4/ticket-85-revision05` in a copy, the published lint printed `LINT PASS`, and so did this seat's prototype of ticket 83's lint (RR85-5_lint.txt). The digests of the three `tests` and the three `data` entries are those of their files. Every file of the bundle has LF line ends, no CR byte, and ends in a line break.
- **The owner's words.** Each of the five `row` values is the first cell of exactly one table row of `REQ-20261120-044.md`, its date is in the row, and its quotation stands in that row. The leaf's reading of order item 0ap ("真的很累" is not an instruction; question 3 A, "檢查不過，不能派工") matches the requirement.
- **The kept edit.** `data/scripts-readme-readback.old` occurs exactly once in `skills/johnny-project-takeover/scripts/README.md` at the commit above (bytes 76978 to 77443); it does not overlap ticket 83's `scripts-readme-lint.old` (bytes 71809 to 72410), and after ticket 83's edit is applied it still occurs once.
- **The reference against the published one.** Every difference is an addition for the block, and each is listed in step 4 below; the sections on ownership, the record's form, standard output and the line on replies are unchanged.
- **The prototype from the reference alone.** This seat wrote a copy of the published script with the block added, and a prototype of ticket 83's lint section 7 (the key `cases`, the form of the answers, the list at the base), from the two references, before reading the tests' expectations. All 30 cases passed against them at the first run (RR85-5_prototype_cases.txt holds the run after the fixes, 32 passed). So the reference fixes the block, its words and its refusals closely enough that an implementer who reads it gets the pinned bytes.
- **Red at the base.** The base runner's `red` on the copy printed `30 tests collected`, `30 failed`, `RED VALID`, `exit=0`, each case failing with `AssertionError: the script does not exist` (RR85-5_red.txt).
- **The mutations.** Twenty of the twenty-nine were applied to the prototype. Nineteen turned their named case red (M02 to M05, M07 to M09, M11, M13 to M17, M21 to M23, M25, M27, M29); M20, as its change is written, did not (finding S85R5-05). Each of the twenty-nine changes is possible in the script.
- **A bundle without the key.** Through the prototype beside the prototype lint and through the published script beside the published lint, each of the fifteen committed bundles (the fourteen and `85-2`), as committed and as a copy whose `base` is `HEAD`, gave the same exit, the same lines and the same file: 30 of 30 runs; 13 read-backs written, among them `85-1` as committed with the confirmed sha256 `45f0bb02…` (RR85-5_committed_bundles.txt).
- **The P1 set** with the prototype in place: `518 passed, 1 skipped` (RR85-5_p1_prototype.txt). **V1** with the prototype and the data files in place: `verified c25dfa86b385d50ddbec2b45f19d05c6c03a62d3`, exit 0 (RR85-5_v1.txt).
- **mypy** `--strict --python-version 3.11` on the helper and the two test files: clean.

### Step 3: what the red proves

At this base and at the real dispatch base alike, every case fails on its first line, `assert NEW_SCRIPT.is_file(), "the script does not exist"`, before it reads ticket 83's files. So the red proves what section 5.4 asks of a revision that adds whole files: no case passes without the revision's work. It does not show the missing behaviour case by case; for that, the mutations carry the proof, and the prototype runs above show that the cases tell a script that keeps the rules from one that breaks them. After ticket 83 is integrated, the red is the same 30 failures, by the same assertion. One case, `test_the_reference_of_the_list_states_what_this_script_reads`, reads only ticket 83's file once the guard passes, so no change of this ticket's script can turn it red: it is a pin of a dependency, as ticket 89's decision 14, and it carries no mutation, which is right.

### Step 4: the choices the reference left open (RR85-5_probes.txt)

1. The listing of the folder. The reference says `git ls-tree -z <base> -- modules/tickets/`, run in `--repo`; the published script reads the leaf with `--full-tree`. This seat's first prototype followed the words: with `--repo` a folder of the work tree it lists nothing and refuses with `CASES_LIST_DIFFERS … the base holds no list`, although the base holds the list; with `--full-tree` it shows the block. No case tells the two apart. Finding S85R5-01.
2. A fault and a refusal together. With `OWNERSHIP_UNSAID` and an open row without an answer, beside a lint that passes everything, the prototype faults (exit 2, nothing on standard output); a script that refuses first (exit 1) passes every case too. Finding S85R5-10.
3. What "a list that is not of that form" covers after the lint passed. The prototype checks the header and rule rows, four cells, the ids and the states, and decodes UTF-8; it does not apply rule V13 to the cells, because the reference leaves that to the lint. No case gives a list of another form beside a lint that passes it, so either reading passes. The safety of the shown text then rests on the lint's rule V13, which finding S85R5-03 pins.

### Step 6: the mutations (RR85-5_mutations.txt)

Before the fixes: M02, M03, M04, M05, M07, M08, M09, M11, M13, M14, M15, M16, M17, M21, M22, M23, M25, M27 and M29, each `MUTATION RED`. M20, applied as its change says (the list is read and its answers looked for, and nothing else), stayed green; a patch that writes a block for a manifest without the key turns it red. Two probes of statements of the leaf: removing `GIT_ALTERNATE_OBJECT_DIRECTORIES` from the variables the script removes left `test_a_variable_that_points_git_at_another_repository_is_not_followed` green (the line headed `P-alternates`), and writing the closed rows' reasons into the block left `test_a_closed_row_is_counted_and_not_shown` green (`P-closed-reason`).

After the fixes, with the fixed tests and the prototype changed to the fixed rule: M09, M11, M13, M17, M29, the changed M20 (`M20-fixed`), M30, M31 and `P-closed-reason` each `MUTATION RED`. The line `M31 … not_followed … NOT RED` in the capture is the probe above run once more under its new name before its case existed; the line after it, against `test_the_objects_of_another_repository_named_in_the_environment_are_not_read`, is M31's.

### Step 7: the design (RR85-5_probes.txt)

**The owner's purpose.** The block for (a) a cover that has nothing to do with its row and (b) a reason of one word, as the owner reads it in Traditional Chinese:

```text
## 要測的情況清單的回答

- 清單: modules/tickets/CASES.md，基準提交裡的版本，指紋（sha256）：2ad5c88acacbf7dbb9095d4a169c7da6fd1fcb31e6e06aa8ab348a8356dcee77
- 回答: 開著的列 2 列：測試涵蓋 1 列，回答不適用 1 列；已關閉的列 0 列，不必回答

| # | 要測的情況 | 這張票的回答 |
| --- | --- | --- |
| C1 | 數量超過一個畫面能顯示的筆數 | 涵蓋：S3 第三個測試通過時，你會看到第三件事做好了。 |
| C2 | 每一種支援的裝置 | 不適用：不 |

這一段只列出每一列的回答：沒有程式檢查涵蓋的測試是否真的測到那一列，也沒有檢查不適用的理由是否成立。
```

A reader sees within a minute that the sentence of S3 says nothing of a number above one screen, and that "不" is no reason. The cover is shown by the covering test's own sentence, which says what the owner sees when that test passes: it is about the test's behaviour, not a statement about the row, and the block shows it as the ticket's answer (heading "回答", label "回答", column "這張票的回答"). The closing line then says that no program judges it. Judged enough: the block is framed as answers on three lines and disclaimed on the fourth. The counts line, "測試涵蓋 1 列", reads like a fact on its own; it stands under the label "回答", so this seat makes no finding of it (Residue).

(c) Twelve open rows, each covered by three cases: 36 table rows, 46 lines, 1971 characters; the case stands on the first row of its three. Every row is readable, but not in a minute; the length is the owner's choice "2A", a long read-back given whole. (d) A row covered only by an entry of `pass_at_base`: `| C1 | … | 涵蓋：基準提交時就通過的測試 tests/test\_feature.py::test\_kept（沒有句子） |`. The owner sees that no new test covers the row, and sees a test's name, which only an engineer can judge; the words say it has no sentence.

**The bytes.** A covering case without a sentence holding a bar, a backtick, an HTML tag, full-width characters or right-to-left letters is shown with each markup character after a backslash, in both languages; a right-to-left override (U+202E) or a line separator (U+2028) gives `UNSHOWABLE cases.answers[0].covered_by[0]: U+…`; a name of 1000 characters is shown whole in one line of 1077 characters (finding S85R5-11). A cell of the list or a reason with a bar, a backtick, `<`, U+202E, U+200B or 201 characters is refused by the lint beside the script (`LINT exit=1`); a full-width bar, right-to-left letters and 200 characters pass and are shown as written. A line break cannot reach a cell: the list is cut at each LF, and rule V11 keeps control characters out of a name. The table's rows are GitHub-flavoured Markdown rows of three cells, and an escaped bar does not end a cell. The fixed words exist in both columns and say the same; the English "1 closed rows" keeps the published style of a number before a plural.

**The list at the base.** `--repo` another repository without the base: a tool fault (`git cat-file -t … exited 128`), as today. `--repo` a linked worktree of the bundle's repository: the same read-back as the repository itself. `--repo` a folder of the work tree: finding S85R5-01. A list changed between the lint's run and the script's read: both read the blob at a full commit id, which does not change; a different list can come only from a `--repo` that is not the bundle's repository, and then the digest differs and the script refuses (`CASES_LIST_DIFFERS`). A list whose digest matches and whose form the lint refuses: the real lint refuses it first, so the owner sees no read-back and the line `LINT exit=1`, and the lint's own line says the problem; the script faults only beside a lint that disagrees with it, and a fault, never shown as a pass, is the right answer to two tools that disagree. Each of the eight variables set to an empty repository: the same read-back as without it; a base that only another repository holds, reached through `GIT_ALTERNATE_OBJECT_DIRECTORIES`: the prototype faults, and the published script follows the variable and writes a read-back (finding S85R5-02).

**The order of refusals.** Beside a lint that passes everything, a leaf in state `INTEGRATED`, a quotation with U+200B, answers to another list and a hidden covering case gave, in this order, `OWNERSHIP_UNSAID`, `UNSHOWABLE owner_words[0].quote`, `CASES_LIST_DIFFERS`, `UNSHOWABLE cases.answers[0].covered_by[0]` and `READBACK REFUSED (4)`, exit 1, as the reference orders them. `LANGUAGE_UNSUPPORTED fr` with `cases` stands alone; `LINT exit=1` stands alone.

**The pin on ticket 83.** Of the seventeen statements, sixteen are statements the script rests on; the heading "## 8. Not in this format" is one it does not rest on. Missing are the statements that make the block safe without a check of its own: what a table line is, the rule row, the rows of four cells, the case and the reason as plain sentences of rule V13 and that rule's characters, and what the lint checks of the answers, on which the fault rests. A later revision of ticket 83 (bundle `83-6`, the walked path) that rewrites the reference turns the case red in its own full suite when it changes a pinned statement, and the leaf does not say who changes the pin. Finding S85R5-03.

**The release.** Ticket 83's lint and reference and this ticket's script and reference must move over the published files in one commit, because the script runs the lint beside it: the new script beside the published lint refuses nothing new, but the published lint refuses `cases`, so no read-back of a bundle with answers could be made. Then the two kept edits of the scripts README (they do not overlap), ticket 83's `agents-sources` edit, the helper constants of both tickets, and the folders are deleted. The kept edit's case cannot be kept after the folder is deleted (finding S85R5-14). Until the release the hand listing of answers has nothing to list (finding S85R5-08). V1 printed `verified c25dfa86…` with every file of this revision in place.

**The confirmation.** The record names the manifest's digest, and the manifest holds `list_sha256` and every answer, so the confirmation covers the list and the answers. A row added to the list after the confirmation does not change the list at the bundle's base, which is a full commit id; the bundle needs no new answer (spec-bundle.md section 7.5), and nothing needs to stop the dispatch. A base filled again after the confirmation changes the manifest, and `check` refuses it, since the record names the old digest. What the owner is not told is that such a row is not asked of this ticket (finding S85R5-09).

### Step 9: time (RR85-5_probes.txt, "timing")

Five runs of `show` each, on this host: the prototype on a bundle with thirty open rows (fifteen covered by two cases, fifteen that do not apply), median 0.350 s (0.333 to 0.897); the published script on the same bundle without the key, in a project without a list, median 0.229 s (0.219 to 0.714); the prototype on that bundle without the key, median 0.291 s, the difference being the lint of the list, which runs git for a filled base.

### Findings

| Id | Severity | Drift | Location | Finding |
| --- | --- | --- | --- | --- |
| S85R5-01 | medium | (b) | `data/spec-bundle-readback.md` section 3, *Reading the list*; leaf Y4 | The list is listed with `git ls-tree -z <base> -- modules/tickets/` in `--repo`, while the leaf is read with `--full-tree`. With `--repo` a folder of the work tree the listing finds no list and refuses the bundle with a false `CASES_LIST_DIFFERS`; no case tells the two readings apart |
| S85R5-02 | medium | (a) | leaf Y4; tests | The leaf says every git command runs without the eight variables, pinned by the `GIT_DIR` case; the published script already removes `GIT_DIR`, and nothing pins the three new ones. The published script follows `GIT_ALTERNATE_OBJECT_DIRECTORIES` and reads a base that only another repository holds |
| S85R5-03 | medium | (b) | `test_the_reference_of_the_list_states_what_this_script_reads`; leaf Y2; sentence of that case | The pin misses the statements of ticket 83 that the block rests on for its safety and its fault (a table line, the rule row, four cells, the case and the reason as plain sentences of rule V13, what the lint checks of the answers), pins a heading that it does not rest on, and the leaf does not say what a later revision of ticket 83 does to it |
| S85R5-04 | low | (a) | sentence of `test_a_closed_row_is_counted_and_not_shown` | The sentence says the closing reason is not seen; the test does not look for it, and a block that shows the reasons passes |
| S85R5-05 | low | (a) | mutation M20 | A patch that does what M20's change says stays green |
| S85R5-06 | low | (a) | sentence and test of the kept edit | The sentence says the new text describes the block; the test only checks that the new text extends the old |
| S85R5-07 | low | (a) | sentence of `test_a_cover_that_has_nothing_to_do_with_its_row_stands_beside_the_row` | "讓你一眼看出不對" says what the owner perceives, which no test shows |
| S85R5-08 | low | (a) | `not_built` entry 9; leaf Y8 | The owner is told that before the release the control plane lists the answers by hand; the published lint refuses every bundle with `cases`, so there is nothing to list, and no program checks it |
| S85R5-09 | low | (a) | `not_built` | Nothing tells the owner that a row added to the list after the base is neither answered by this ticket nor shown |
| S85R5-10 | low | (b) | reference section 3 | Whether a fault wins over refusal lines found before it is not said; both readings pass every case |
| S85R5-11 | low | (a) | reference section 3, *The block* | "a line of the block is bounded" is not true of a covering case without a sentence, whose name rule V11 does not limit |
| S85R5-12 | low | (c) | leaf, 使用者拍板與可觀察結果 | "Revision05 adds the items A to E below" while the items it adds are D to H |
| S85R5-13 | low | (c) | leaf Y1; 完成定義 | The map is to be written and committed at the dispatch, but it was committed with the leaf at `b4c033e7` (`MAP OK 285` now) |
| S85R5-14 | low | (b) | leaf Y7 | The release "may keep" the kept edit's case, which reads the folder that the release deletes and an old text that the edit removes |
| S85R5-15 | low | (c) | leaf Y12 (e) | The choice departs from the cut of ticket 83's decision U1 without saying so |

#### S85R5-01

The reference, and the leaf's Y4, take `--full-tree`, as the leaf is read; a new case pins it; its sentence and mutation M30 are in the fixed manifest. The fixed files are under `RR85-5_new/`. Before the fix this seat's literal prototype printed `CASES_LIST_DIFFERS modules/tickets/CASES.md: the base holds no list, …` for `--repo <repo>/doc`; with the fix, the block.

Fixed `data/spec-bundle-readback.md`, *Reading the list*: "`git ls-tree -z --full-tree <base> -- modules/tickets/` lists the entries of the folder modules/tickets at the base, from the top of the tree whatever folder of the work tree `--repo` names, as the leaf is read (section 2), and …". New case `test_a_repo_given_as_a_folder_of_its_work_tree_reads_the_list_at_the_base` in `tests/test_spec_bundle_readback_cases_block.py`; sentence and mutation M30 in the manifest.

Leaf `modules/tickets/workflow-governance/85-read-back-generator.md`, edit y4-reading, old:

```text
it reads the list at the manifest's base of `--repo` with `git ls-tree -z <base> -- modules/tickets/` and `git cat-file blob`, the entry whose path is exactly modules/tickets/CASES.md and is a file, never the work tree (`test_the_list_is_read_at_the_base_and_not_in_the_work_tree`), with every git command run without the eight variables of ticket 83's section 7.3 (the published script removes five; `test_a_variable_that_points_git_at_another_repository_is_not_followed`).
```

new:

```text
it reads the list at the manifest's base of `--repo` with `git ls-tree -z --full-tree <base> -- modules/tickets/` and `git cat-file blob`, the entry whose path is exactly modules/tickets/CASES.md and is a file, never the work tree (`test_the_list_is_read_at_the_base_and_not_in_the_work_tree`), from the top of the tree as the leaf is read, so that a `--repo` that is a folder of the work tree reads the same list (`test_a_repo_given_as_a_folder_of_its_work_tree_reads_the_list_at_the_base`; without `--full-tree` the listing is relative to that folder, finds no list and refuses the bundle, as the rule-only review RR85-5 measured), with every git command run without the eight variables of ticket 83's section 7.3 (the published script removes five, `GIT_DIR` among them; `test_a_variable_that_points_git_at_another_repository_is_not_followed` pins `GIT_DIR`, and `test_the_objects_of_another_repository_named_in_the_environment_are_not_read` pins `GIT_ALTERNATE_OBJECT_DIRECTORIES`, which the published script follows; `GIT_NAMESPACE` and `GIT_PREFIX` are removed and not pinned).
```

Leaf `modules/tickets/workflow-governance/85-read-back-generator.md`, edit tdd-normal, old:

```text
`test_a_cover_that_has_nothing_to_do_with_its_row_stands_beside_the_row`, `test_the_record_of_a_bundle_with_answers_is_written_from_the_read_back_that_shows_them`.
```

new:

```text
`test_a_cover_that_has_nothing_to_do_with_its_row_stands_beside_the_row`, `test_the_record_of_a_bundle_with_answers_is_written_from_the_read_back_that_shows_them`, `test_a_repo_given_as_a_folder_of_its_work_tree_reads_the_list_at_the_base`.
```

Leaf `modules/tickets/workflow-governance/85-read-back-generator.md`, edit defect-row-1, old:

```text
a `GIT_DIR` of another repository in the environment |
```

new:

```text
a `GIT_DIR` of another repository in the environment, and the objects of another repository named by `GIT_ALTERNATE_OBJECT_DIRECTORIES`; a `--repo` that is a folder of the work tree |
```

#### S85R5-02

A new case gives a base that only another repository holds, beside a lint that passes everything, with `GIT_ALTERNATE_OBJECT_DIRECTORIES` naming that repository's objects: the script must fault (exit 2, nothing on standard output, no file); a script that follows the variable writes a read-back (the published script did, exit 0). Mutation M31 removes the variable from the set. The case count of the leaf follows the two new cases.

New case `test_the_objects_of_another_repository_named_in_the_environment_are_not_read` in `tests/test_spec_bundle_readback_cases_block.py`; sentence and mutation M31 in the manifest. The leaf's Y4 is edit y4-reading above, and its TDD list:

Leaf `modules/tickets/workflow-governance/85-read-back-generator.md`, edit tdd-fail-closed, old:

```text
`test_a_variable_that_points_git_at_another_repository_is_not_followed`, `test_answers_that_do_not_fit
```

new:

```text
`test_a_variable_that_points_git_at_another_repository_is_not_followed`, `test_the_objects_of_another_repository_named_in_the_environment_are_not_read` (exit 2, nothing on standard output, no file), `test_answers_that_do_not_fit
```

Leaf `modules/tickets/workflow-governance/85-read-back-generator.md`, edit y1-cases, old:

```text
a finite matrix of 30 cases
```

new:

```text
a finite matrix of 32 cases
```

Leaf `modules/tickets/workflow-governance/85-read-back-generator.md`, edit y9-review-red, old:

```text
The mutations M01 to M29 each name the case they must turn red;
```

new:

```text
The rule-only review RR85-5 added the cases `test_a_repo_given_as_a_folder_of_its_work_tree_reads_the_list_at_the_base` and `test_the_objects_of_another_repository_named_in_the_environment_are_not_read` and the mutations M30 and M31; its run of the base runner's `red` on the fixed bundle, with `base` `05df54acff0b1617326fba0469dff44d0fb7173f` and `branch` filled, printed `32 failed`, `RED VALID` and `exit=0`, each case failing with `AssertionError: the script does not exist`, and its own prototype gave `32 passed`. The mutations M01 to M31 each name the case they must turn red;
```

Leaf `modules/tickets/workflow-governance/85-read-back-generator.md`, edit y10-counts, old:

```text
One sentence per case, thirty, in `zh-Hant`
```

new:

```text
One sentence per case, thirty-two, in `zh-Hant`
```

Leaf `modules/tickets/workflow-governance/85-read-back-generator.md`, edit dod-red, old:

```text
**RED**: `RED VALID`, 30 cases, every one failed.
```

new:

```text
**RED**: `RED VALID`, 32 cases, every one failed.
```

Leaf `modules/tickets/workflow-governance/85-read-back-generator.md`, edit dod-mutations, old:

```text
the manifest's `mutations` M01 to M29,
```

new:

```text
the manifest's `mutations` M01 to M31,
```

#### S85R5-03

`LIST_STATEMENTS` of `tests/test_spec_bundle_readback_cases_kept.py` drops `"\n## 8. Not in this format\n"` and adds six statements of `release-edits/83/spec-bundle.md`, each found exactly once in bundle `83-5`'s reference: "A table line is a line that, with white space at both ends removed, starts with `|`;", "- The second table line is the rule: …", "- Each later table line is a row of four cells.", "The case is a plain sentence of rule V13 that names one case to test.", the start of rule V13 up to its seven categories, "or `does_not_apply`, a plain sentence of V13 that says why the row's case is not a case of this revision." and the first sentence of section 7.6, "The lint checks that each open row …". Twenty-two statements in all. The case's sentence names the two new parts. The leaf says what a later revision of ticket 83 does.

Leaf `modules/tickets/workflow-governance/85-read-back-generator.md`, edit y2-pin, old:

```text
which requires each of seventeen statements of `release-edits/83/spec-bundle.md` to stand there exactly once (the list's place and table, the line cut, the cells, the header, the ids and states, `list_sha256`, the two forms of an answer, the listing of the folder at the base, the file entry, the eight git variables, a bundle outside a work tree, the sentence that leaves the read-back to this reference, and the heading of section 8), so a change of any of them in ticket 83's review or integration turns that case red here, as ticket 89 pins ticket 90's statements (its decision 14).
```

new:

```text
which requires each of twenty-two statements of `release-edits/83/spec-bundle.md` to stand there exactly once (the list's place and table, the line cut, what a table line is, the cells, the header, the rule row, the rows of four cells, the ids and states, the case a plain sentence of rule V13 and the characters that rule keeps out, `list_sha256`, the two forms of an answer and the reason a plain sentence of rule V13, the listing of the folder at the base, the file entry, the eight git variables, a bundle outside a work tree, the sentence that leaves the read-back to this reference, and what the lint checks of the answers), so a change of any of them in ticket 83's review or integration turns that case red here, as ticket 89 pins ticket 90's statements (its decision 14). The block shows a case and a reason without a check of its own because the lint holds them to rule V13, and the script faults on answers that do not fit because the lint refuses them, so those statements are pinned; a heading, which the script does not rest on, is not (rule-only review RR85-5, finding S85R5-03). A later revision of ticket 83 that changes a pinned statement, such as the revision of bundle `83-6` for the walked path, turns this case red in its own cell F1; the control plane drafts that revision together with the reopening of this ticket that follows it (decision Y11), which changes the pin, and dispatches neither before both are drafted.
```

#### S85R5-04

The test also requires that neither closing reason stands in the block: `assert TWICE_CLOSED not in block and NO_SCREEN not in block, block`, after the assertion on the cases. With it, the probe that writes the reasons into the block turns the case red. The sentence stays as it is. The fixed test file is under `RR85-5_new/`.

#### S85R5-05

M20's change becomes "Without the key cases, a block of the answers is written for the list at the base, as for a manifest whose cases answers no row." Applied as written, it turned `[no-open-row]` red. The fixed manifest is under `RR85-5_new/`.

#### S85R5-06

The kept edit's test also requires `assert b"`cases`" in new and b"`CASES_LIST_DIFFERS`" in new`, the two words the new text adds. The sentence stays. The fixed test file is under `RR85-5_new/`.

#### S85R5-07

The sentence of `test_a_cover_that_has_nothing_to_do_with_its_row_stands_beside_the_row` becomes "涵蓋的測試和那一列的情況毫不相干，或不適用的理由只有一個字時，這一段照樣把情況和那句測試句子、那個理由並排列出，讀回照常產生；對不對由你判斷，程式不判斷。" The fixed manifest is under `RR85-5_new/`.

#### S85R5-08

Entry 9 of `not_built` becomes "發佈以前，已發佈的檢查程式不接受寫了回答的規格包，所以這段時間不會有這種規格包被讀回或派工；發佈之後，讀回才顯示回答。" The fixed manifest is under `RR85-5_new/`.

Leaf `modules/tickets/workflow-governance/85-read-back-generator.md`, edit y8-interim, old:

```text
Until the release the control plane's interim stands: it lists by hand in its report the answers of any bundle with `cases` (ticket 83, decision U13 (f)); a bundle with `cases` cannot pass the published lint anyway, so no read-back is made of one until the release.
```

new:

```text
Until the release no bundle with `cases` is read back or dispatched: the published lint refuses the key (`UNKNOWN_KEY`, ticket 83's decision U3), and the published script and the runner's `check` run it first. So the control plane's interim of ticket 83, decision U13 (f), to list by hand in its report the answers of any bundle with `cases`, has nothing to list here, and no program checks it; entry 9 of `not_built` tells the owner so.
```

#### S85R5-09

`not_built` gains a tenth entry: "清單在基準提交之後才加的列，這張票不必回答，讀回也不會顯示；要等之後基準提交較新的規格包才會被問到。" (spec-bundle.md section 7.5 of ticket 83). The fixed manifest is under `RR85-5_new/`.

Leaf `modules/tickets/workflow-governance/85-read-back-generator.md`, edit y10-not-built, old:

```text
`not_built` holds nine entries, among them the four the brief requires:
```

new:

```text
`not_built` holds ten entries, among them one that the rule-only review RR85-5 added (a row added to the list after the base is neither answered by this ticket nor shown) and the four the brief requires:
```

#### S85R5-10

The reference, in the paragraph that begins "When the digest is the list's", ends: "… met here, after the lint passed, they are a tool fault (section 7), and nothing is shown, whatever lines of refusal the command has found before: a tool fault is never reported as a red." The fixed reference is under `RR85-5_new/`. No case pins it, and no byte that a case pins changes.

#### S85R5-11

The reference, in *The block*, reads: "A case of the list, a reason and a sentence are plain sentences of rule V13, at most 200 characters each, so a line of the block that shows them is bounded; a covering case without a sentence is shown by its name, whole, as `pass_at_base` writes it, and rule V11 sets no limit to the length of a name." The fixed reference is under `RR85-5_new/`.

#### S85R5-12

Leaf `modules/tickets/workflow-governance/85-read-back-generator.md`, edit items-letters, old:

```text
Revision05 adds the items A to E below and nothing else.
```

new:

```text
Revision05 adds the items D to H below and nothing else.
```

#### S85R5-13

Leaf `modules/tickets/workflow-governance/85-read-back-generator.md`, edit y1-map, old:

```text
`map --check` printed `MAP_STALE`, because the boundary changed; the control plane runs `map --write` at the dispatch base and commits the map with the leaf.
```

new:

```text
`map --check` printed `MAP_STALE` in the seat's working copy, because the boundary changed; the control plane ran `map --write` and committed the map with the leaf at `b4c033e7` (the rule-only review RR85-5 at `05df54ac`: `LOOKUP PASS 3`, `MAP OK 285`).
```

Leaf `modules/tickets/workflow-governance/85-read-back-generator.md`, edit dod-map, old:

```text
and `map --repo . --write`, because the boundary changes, and commits the map with the leaf;
```

new:

```text
and `map --repo . --check` (the map was committed with the leaf at `b4c033e7`; when a leaf committed after the draft makes it print `MAP_STALE`, it runs `map --repo . --write` and commits the map);
```

#### S85R5-14

Leaf `modules/tickets/workflow-governance/85-read-back-generator.md`, edit y7-release, old:

```text
after which the two cases that compare the new script with the published one compare the script with itself and the kept edit's case has no folder to read, which the release may keep, adapt or drop; deletes the folder.
```

new:

```text
after which the two cases that compare the new script with the published one compare the script with itself, which the release may keep or drop, and the kept edit's case has no folder to read and its old text no longer stands once in the README, so the release adapts or drops it; deletes the folder.
```

#### S85R5-15

Leaf `modules/tickets/workflow-governance/85-read-back-generator.md`, edit y12-e, old:

```text
(e) Whether the block's source lines are added to the block of sources: chosen no;
```

new:

```text
(e) Whether the block's source lines are added to the block of sources: chosen no, which departs from the cut that ticket 83's decision U1 sketched ("the block of sources gains one line per covering case", and table rows for the "does not apply" answers only), because the block itself shows each covering case;
```

### Questions only the owner can answer

None. Every fix follows from a rule, a measured run or the owner's recorded answers; none changes what the owner asked for.

### Residue

- What the owner will read: before the sources, one more part that names the list at the base and its digest, the counts of open, covered, "does not apply" and closed rows, and one table row for each open row's answer, a cover in the words of its test's sentence and a reason as written, then a line that says no program judges them. It lets the owner catch a cover whose sentence is about something else, a reason that is no reason, a row covered only by a test that already passed, and answers to another list. It cannot show whether a test whose sentence sounds right truly tests the row, a case nobody put on the list, a row added after the base, or the reasons of closed rows.
- The counts line "測試涵蓋 N 列" can be read as a fact when read alone; it stands under the label "回答" and the closing line follows the table. No finding; a later reopening may write "這張票答測試涵蓋的".
- A long list cannot be read in a minute (twelve rows by three cases: 36 table rows). The owner's "2A" gives the read-back whole, with a summary by groups that the control plane writes by hand in the chat (order item 0y (2)); the leaf quotes only "a long read-back is given whole".
- A name of `pass_at_base` is shown with a backslash before each markup character, which a reader of the raw file sees; this is the published rule for every value.
- Ticket 83's leaf (decision U1) still describes the block as a count and rows for "does not apply" only; that leaf is ticket 83's, and finding S85R5-15 records the departure here.
- The drafting seat's Y6 counts were taken at `5daaf24c`; at `05df54ac` the same 30 runs gave 13 read-backs, 8 `SCHEMA`, 7 `LINT exit=1` (the six drafts and `85-2` as committed) and 2 `OWNERSHIP_UNSAID` (`86-1` and `86-2` filled), because `85-1` filled now reads the reopened leaf.
- No release was simulated in this working copy; the order above is read from the leaves of tickets 83 and 85.
- The prototypes, the probes and the filled copies were written in the working copy and in scratch only, and were removed.

### Files of the fixes

All fixes applied in the working copy: the published lint printed `LINT PASS` on the fixed bundle with `base` `05df54ac…` and `branch` `wave4/ticket-85-revision05`, and so did this seat's prototype of ticket 83's lint (RR85-5_fixed_lint_mypy.txt); the base runner's `red` printed `32 failed`, `RED VALID`, `exit=0` (RR85-5_red_fixed.txt); this seat's prototypes, changed to the fixed rules, gave `32 passed` (RR85-5_prototype_cases.txt); `mypy --strict --python-version 3.11` printed `Success: no issues found in 4 source files` on the prototype and the three test files; the P1 set gave `520 passed, 1 skipped` (RR85-5_p1_fixed.txt); with the seventeen edits applied to the leaf in the working copy, `ticket_ownership.py lookup` printed `LOOKUP PASS 3` and `map --check` printed `MAP OK 285`, and the rows "Agent Context binding", "Closure revision" and "狀態" were unchanged.

| File | sha256 |
| --- | --- |
| `RR85-5_new/doc/handoffs/2026/workflow-governance/bundle/85-2/manifest.json` | `015402a40d88a7e625eb97776df02b464d158c4b70bae8f6982fa384081c61e0` |
| `RR85-5_new/doc/handoffs/2026/workflow-governance/bundle/85-2/data/spec-bundle-readback.md` | `8c60832b9d822a0f881200f0b0903b3c3209225da49ef4802f4851fdd79af657` |
| `RR85-5_new/doc/handoffs/2026/workflow-governance/bundle/85-2/tests/test_spec_bundle_readback_cases_block.py` | `c47db9f6d5778b5bbdee8af6bbb5517582296343ef4edfb9467ff65cd6384123` |
| `RR85-5_new/doc/handoffs/2026/workflow-governance/bundle/85-2/tests/test_spec_bundle_readback_cases_kept.py` | `c9938c3321271762b034863ba7087affabc18f8bcd3297c04414ecdf75b45ed1` |

The manifest keeps `ticket.revision` 5 and `base` and `branch` `<AT_DISPATCH>`; its digests of `tests` and `data` are those of the files above. The helper and the kept edit's two data files do not change.

## Revision06: the exact fixes applied (control plane, 2026-12-24)

Under the strict tier the control plane applied the fifteen fixes of `RR85-5` word for word, and there is no further rule-only round (L-19).

- The four files the reviewer left whole under its output folder (the manifest, the reference and two test files) were hashed, each digest was found in the section, and they were copied in unchanged.
- The reviewer left no whole leaf. The control plane applied the section's seventeen leaf edits by a script that takes each old and new text from the section and requires the old text to occur exactly once.
- Then, as the control plane's own part of a new revision: the leaf's rows "Agent Context binding" and "Closure revision" say revision06, the manifest's `ticket.revision` is 6, and the index row says revision06. The state row is unchanged. The manifest's sha256 is now `6e38745650a3ac401e82abd114b614d7f48a455f3384634070c3771c37b5a6aa`, with `base` and `branch` `<AT_DISPATCH>`: 31 mutations, 32 sentences, 10 `not_built` entries.
- Checked after the change: the digest of every `tests` and `data` entry is that of its file; each `owner_words` row occurs once as a first cell in the requirement file and holds its quotation; `lookup` on the leaf and `map --check`. The lint, the red rule, the prototype run and mypy on the fixed files are the reviewer's statements; the control plane did not repeat them.
- Looked at when the seat returned: its working copy printed nothing for `git status --porcelain --ignored` and stood at its commit; its scratch folder was empty. Its captures were not committed and were removed with its output folder; a capture name in the section above names a file that no longer exists (order item 0ao). The working copy was removed too: no seat is running.
- The reviewer's residue is carried with the ticket's code review.

### What the control plane tells the owner of this review (2026-12-24)

Three medium findings, all fixed: the list was read with a git command that finds nothing when the repository is given as a folder inside the work tree, which gave a false refusal; one of the git variables the script must not follow was pinned by no test, and with it the published script wrote a read-back of a base that only another repository holds; and the test that pins ticket 83's reference missed the statements the block's safety rests on. What the block lets the owner catch: a cover whose sentence is about something else, a reason that is no reason, a row covered only by a test that already passed at the base, and answers to another list. What it cannot: whether a test whose sentence sounds right really tests the row; a case nobody put on the list; a row added after the base; and a long list is not read in a minute (twelve rows with three covers each gave thirty-six table rows). The red at the base proves only that the script does not exist; the mutations carry the proof of behaviour.

### Token use of revision05 and revision06

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting, revision05 (`D85-5`) | 124 | 37070249 | 166708 | over on both (110000 output, 23000000 processed) |
| Rule-only review of revision05 (`RR85-5`) | 92 | 23564884 | 130713 | over on both |
