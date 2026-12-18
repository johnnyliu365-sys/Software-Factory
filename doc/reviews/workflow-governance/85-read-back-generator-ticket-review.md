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
