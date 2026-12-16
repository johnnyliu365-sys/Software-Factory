# Spec bundle read-back

Before a bundle is dispatched, the owner confirms a plain-language read-back of what will be built and what will not, and the confirmation record names the digest of the manifest that was read back (spec-bundle.md, section 6). One script makes the read-back from the manifest and writes the record from the owner's answer: spec_bundle_readback.py, beside spec_bundle_lint.py and spec_bundle_runner.py. It is Python 3.11 with the standard library only, and it makes no model call, so the same input always gives the same output. Its exit codes are those of every gate script: `0` pass, `1` red, `2` tool fault, `3` usage error.

    python spec_bundle_readback.py show   --bundle DIR --repo DIR --out FILE
    python spec_bundle_readback.py record --bundle DIR --repo DIR --read-back FILE --answer FILE --date DATE --source PATH --row TEXT

`--bundle` is the bundle directory, `--repo` the work tree of a repository that holds the manifest's base, `--out` the file the read-back is written to. Each option is given once and has a value.

This script is not part of the bundle format. It reads the format as spec-bundle.md states it and changes no part of it, and it writes the record in the form that section 6 of that reference fixes.

## 1. What it reads

Both commands first run the lint that sits beside the script on the bundle, as `<python> -I -X utf8 spec_bundle_lint.py <bundle>`, without `--ticket`, because the ticket's state row carries the manifest's digest only after the dispatch. When the lint exits 1 or 3, the bundle is refused with the line `LINT exit=<n>` and nothing else of the bundle is read; run the lint to see its lines. Any other exit of the lint is a tool fault. A manifest that still holds a placeholder in place of its base or its branch is refused by the lint, so a read-back is made only of a manifest whose base and branch are filled: the digest it states is then the digest that the record names and that `check` compares.

After the lint passes, the command reads manifest.json once, as bytes. The digest is the sha256 of those bytes, and every value comes from the same bytes. It reads these keys and no other: `schema_version`; `ticket` (`leaf` and `revision`); `base`; `seat` (`profile`, `model`, `effort` and `effort_variable`); `owner_words`; `sentences`; `not_built`; `sentence_language`. It reads no other file of the bundle. The three columns of the read-back come from `owner_words`, `sentences` and `not_built` alone; `ticket`, `base`, `seat` and `sentence_language` say what the read-back is about.

A manifest whose `schema_version` is not 3 has no sentences, and is refused with the line `SCHEMA <n>`.

## 2. The line on ownership

Whether the revision reopens a ticket is not in the bundle: the ticket leaf's 狀態 row says it (spec-bundle.md, section 2). The script reads the leaf `ticket.leaf` at the commit `base` of `--repo`, never in the work tree, so the line is fixed by the manifest. A base that names no commit of the repository is a tool fault. The leaf gives the line `OWNERSHIP_UNREADABLE <leaf>: <detail>` when it is absent at the base, not a file there (its mode is not `100644` or `100755`), not UTF-8, or has no state row.

The state row is the first table row whose first cell is exactly `狀態`, read as dispatch lint rule R7 reads it; its cell is the rest of the row, stripped. The state is the first word of the cell when the cell starts with that word in backticks and the word is one of the eight states of the ticket template. The reopening note is the text `reopened from` followed by `` `INTEGRATED` at `<integration commit>`; reason: <reason> ``, where the commit is 40 lower-case hex digits and the reason is the rest of the cell, stripped and not blank (ticket-ownership.md, section 5).

| The cell | The line |
| --- | --- |
| state `PLANNED` or `CONVERGENCE_REPLANNED`, and one reopening note | `reopens ticket <id>, INTEGRATED at <commit>; reason: <reason>` |
| state `PLANNED`, and no text `reopened from` | `a new ticket (the 狀態 row at the base: PLANNED, no reopening)` |
| state `CONVERGENCE_REPLANNED`, and no text `reopened from` | `replans ticket <id>, which is not INTEGRATED (the 狀態 row at the base: CONVERGENCE_REPLANNED, no reopening)` |

Every other cell gives the line `OWNERSHIP_UNSAID <leaf>: <detail>`, and no read-back: a cell that names no state (`the state cell names no state`); the text `reopened from` that is not exactly one reopening note of that form (`the reopening note is not of its form`); any other state (`the state is <state>`). A read-back is made before a dispatch, and a ticket is dispatched from `PLANNED`, or from `CONVERGENCE_REPLANNED` after its closure is rebuilt; a row in any other state, such as `INTEGRATED` with the note of an earlier reopening, says nothing about this revision. A check that passes when it gets no answer is no guard, so a row that does not say is refused, never read as a new ticket.

`<id>` is the last segment of the leaf's path, without .md, up to its first `-`. The script does not read the leaf's ownership-lookup block: which tickets the leaf overlaps is the question of the ownership gate (ticket-ownership.md), which judges the block at push and at integration.

## 3. The read-back

`show` writes the read-back to `--out`, replacing a file that is there, and prints one line, `READBACK WRITTEN sha256=<sha256 of the bytes written>`. The read-back is UTF-8 without a byte-order mark, every line ends in LF and the last line too, and it holds no CR. Nothing in it depends on the host: no path of the machine, no time and no setting of the console, so it is the same bytes on every system for the same manifest and the same leaf at the base.

It is written in this order:

1. The title `# Read-back of ticket <id>, revision <revision>`, then an empty line.
2. Eight lines, each `- <label>: <value>`: `ticket` (`<leaf>, revision <revision>`); `ownership` (the line of section 2); `manifest sha256` (the digest of section 1); `base`; `seat` (`profile <profile>, model <model>, effort <effort>`); `effort check`; `sentence language` (the tag); `rows` (`<a> of the owner's words (W), <b> of what will be built (S), <c> of what will not be built (N), each list in the order of the manifest`). The effort check is `the seat's first step stops unless the variable <variable> is <effort>` when `seat.effort_variable` names a variable, and `none: no program checks the effort the seat runs on` when it is `null` (spec-bundle.md, section 5.2). Then an empty line.
3. A table of four columns, whose header is `| # | The owner's words | What will be built | What will not be built |` and `| --- | --- | --- | --- |`. Each entry of the three lists has a row of its own, and only one of the three cells of a row holds text: first a row `W<i>` for each entry of `owner_words`, its quotation in the second column; then a row `S<i>` for each entry of `sentences`, its text in the third column; then a row `N<i>` for each entry of `not_built`, in the fourth column. `<i>` counts from 1 in each list, and each list keeps the order of the manifest. A row is `| ` followed by its four cells joined by ` | ` and ` |`, so an empty cell is written as nothing between two separators. So three lists of different lengths stand in three columns, and no sentence stands beside a quotation that it might be read as answering. Every entry is shown; none is left out, joined or shortened.
4. An empty line, the line `Each row holds one entry: no sentence answers the words on another row.`, an empty line, the heading `## Where each row comes from`, an empty line.
5. A fenced block whose info string is `text`: for each entry of `owner_words` the line `W<i> <date> <source> <row>`, then for each entry of `sentences` the line `S<i> <case>`. The fence is made of backticks, three or one more than the longest run of backticks in its lines.

**How a text is written.** Every value written into the title, into the eight lines (the line on ownership included) and into a cell of the table is written as follows, and as nothing else: each line break (LF) as `<br>`, and each of the characters `` | ` * _ < > [ ] \ ~ & `` with one backslash before it. These are the characters that rule V13 keeps out of a sentence, so a sentence and an entry of `not_built` are shown exactly as they are written, and a quotation shows its words in a table cell without a character being read as markup or as the end of a cell. The lines of the fenced block are written as they are. A quotation or a row that holds another character that cannot be seen, of the Unicode general categories `Cc`, `Cf`, `Co`, `Cs`, `Cn`, `Zl` or `Zp` (a quotation's LF excepted), gives the line `UNSHOWABLE owner_words[<i>].quote: U+<hex>` or `UNSHOWABLE owner_words[<i>].row: U+<hex>`, counted from 0, for its first such character, and so does the reason of a reopening note, as `UNSHOWABLE state: U+<hex>`. Such a text cannot be shown as it is written, and the owner would confirm a text that the owner cannot see; the drafting seat or the control plane corrects the quotation against its source.

When any of these lines is given, `show` prints them, then `READBACK REFUSED (<n>)`, where `<n>` is the number of those lines, writes nothing and exits 1. The order: `LINT` or `SCHEMA` alone, because nothing more is read; otherwise first the one line of the leaf, if any (`OWNERSHIP_UNREADABLE`, `OWNERSHIP_UNSAID` or `UNSHOWABLE state`), then the `UNSHOWABLE` lines of `owner_words` in the order of the list, a quotation before its row.

## 4. Standard output

Every line that a command prints is ASCII: each character outside ASCII is written in Python's `backslashreplace` form, so a path or a leaf with other characters stays one line. The lines are written as bytes with LF, so they are the same bytes whatever the code page of the console. Nothing is printed on standard output before every check of the command is made.

## 5. The record

`record` writes the confirmation record of spec-bundle.md section 6 for the bundle, from the owner's answer. Any answer of the owner to the read-back counts as the confirmation, so the script judges no answer: it copies it.

- `--answer` is a file that holds the owner's answer, quoted word for word. Its bytes are the quotation: the file is read as bytes, nothing is added or removed, and it is never passed through a shell or a command line, so a line break, a quotation mark, a `$`, a `%` or a backtick reaches the record as it is. A file that would make the quotation differ from what was written is refused, with the line `ANSWER_INVALID <file>: <reason>`: a byte-order mark, bytes that are not UTF-8, a carriage return, a line break at the end, or nothing but white space. A file that cannot be read gives the same line.
- `--date` is the day of the answer, `YYYY-MM-DD` and a day of the calendar; otherwise `DATE_INVALID <date>`.
- `--source` is the repository path of the file that records the answer, by rule V1 of spec-bundle.md; otherwise `SOURCE_INVALID <source>: <reason>`. The file `<repo>/<source>` must be a regular file of the work tree (`SOURCE_MISSING <source>`) that is UTF-8 (`SOURCE_INVALID <source>: not UTF-8`).
- `--row` is the first cell of the row of that file that records the answer, byte for byte. The file must have a table row whose first cell, read as in section 2 and stripped, equals it; otherwise `ROW_NOT_FOUND <source>`, and `ROW_INVALID: blank` when it is blank. A shell that changes a character of the row makes it unequal, and the record is refused rather than written with a changed row.
- `--read-back` is the read-back that was given to the owner. The script makes the read-back of the manifest again, as `show` does, and the file must be those bytes: `READBACK_MISSING <file>` when it is not a regular file, `READBACK_DIFFERS <file>: not the read-back of this manifest` when its bytes differ. So the record is written only for the manifest whose read-back the file holds, and a read-back of a manifest that changed after it was made is refused.

The record is written beside the bundle directory, where `check` looks for it: the bundle directory, with links resolved, and its name followed by .confirmation.json in its parent directory. When anything is there already, the line is `RECORD_EXISTS <path>`: a record is never replaced, because it holds an answer that was given. A changed bundle is a new directory and gets its own record.

The checks are made in this order, and every line found is printed: the lines of sections 1 to 3 (the read-back cannot be made), then `READBACK_MISSING` or `READBACK_DIFFERS` (only when the read-back can be made), `ANSWER_INVALID`, `DATE_INVALID`, `SOURCE_INVALID` or `SOURCE_MISSING`, `ROW_INVALID`, or `ROW_NOT_FOUND` when the source was read, and `RECORD_EXISTS`. Then `RECORD REFUSED (<n>)`, where `<n>` is the number of those lines, and exit 1; nothing is written.

When there is none, the record is one JSON object with the keys `schema_version` (`1`), `manifest_sha256` (the digest of section 1) and `owner_answer`, an object with the keys `date`, `source`, `row` and `quote`, in this order, written as the bytes of

    json.dumps(record, ensure_ascii=False, indent=2) + "\n"

encoded as UTF-8. The file is created only when nothing is there, so a record that appears while the command runs is not replaced: that is `RECORD_EXISTS` too. The command prints `RECORD WRITTEN sha256=<the manifest's digest>` and exits 0.

## 6. What a program can check here, and what it cannot

The record is a file of the repository, and `check` does not stop a record that is forged (spec-bundle.md, section 6). The script checks what the files can show:

- that the digest the record names is the sha256 of the manifest it read, computed and not given;
- that a read-back of exactly that manifest, with the line on ownership of the leaf at its base, is the file given as the read-back;
- that the quotation is the bytes of the answer file;
- that the source is a file of the repository and holds the row;
- that no record is replaced.

It cannot check that the owner was given that read-back, that the answer was given to it, that the quotation is what the owner wrote, or that the record is not changed or written by hand after it. It does not judge what the answer says. Whoever runs it states in the next report how the answer was read.

## 7. Faults and usage

Exit 2, with the reason on standard error and nothing on standard output: git cannot be started, or a git query fails, among them a work tree that is not in a git repository and a base that names no commit; the lint exits other than 0, 1 or 3; the read-back or the record cannot be written; any unexpected error. A fault is never a red or a pass, and when a fault ends `show` or `record`, the file it was writing is removed when it can be.

Exit 3, with nothing on standard output: no command or an unknown command; an option that is missing, unknown, given twice, without its value, or not of its command; an extra argument; a `--bundle` or `--repo` that is not a directory; an `--out` that is a directory or whose parent is not a directory.

## 8. Not here

The refusal of a dispatch without a confirmation on record: at the seat's first step it is `check` (spec-bundle.md, section 5.2), and at push and in CI it is the gate of ticket-ownership.md when a later revision adds it. The field of the change record that names the owning ticket when a request comes in. The lint that refuses a restated value, and the count of drifts. A check of the model a seat runs on.
