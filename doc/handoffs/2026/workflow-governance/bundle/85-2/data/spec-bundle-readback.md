# Spec bundle read-back

Before a bundle is dispatched, the owner confirms a plain-language read-back of what will be built and what will not, and the confirmation record names the digest of the manifest that was read back (spec-bundle.md, section 6). One script makes the read-back from the manifest and writes the record from the owner's answer: spec_bundle_readback.py, beside spec_bundle_lint.py and spec_bundle_runner.py. It is Python 3.11 with the standard library only, and it makes no model call, so the same input always gives the same output. The read-back's own words are Traditional Chinese or English, as the manifest's `sentence_language` says (sections 1 and 3). When the bundle answers the project's list of cases to test, the read-back also shows each open row of that list with its answer (section 3, "The answers to the list of cases"). Its exit codes are those of every gate script: `0` pass, `1` red, `2` tool fault, `3` usage error.

    python spec_bundle_readback.py show   --bundle DIR --repo DIR --out FILE
    python spec_bundle_readback.py record --bundle DIR --repo DIR --read-back FILE --answer FILE --date DATE --source PATH --row TEXT

`--bundle` is the bundle directory, `--repo` the work tree of a repository that holds the manifest's base, `--out` the file the read-back is written to. Each option is given once and has a value.

This script is not part of the bundle format. It reads the format as spec-bundle.md states it and changes no part of it, and it writes the record in the form that section 6 of that reference fixes.

## 1. What it reads

Both commands first run the lint that sits beside the script on the bundle, as `<python> -I -X utf8 spec_bundle_lint.py <bundle>`, without `--ticket`, because the ticket's state row carries the manifest's digest only after the dispatch. When the lint exits 1 or 3, the bundle is refused with the line `LINT exit=<n>` and nothing else of the bundle is read; run the lint to see its lines. Any other exit of the lint is a tool fault. A manifest that still holds a placeholder in place of its base or its branch is refused by the lint, so a read-back is made only of a manifest whose base and branch are filled: the digest it states is then the digest that the record names and that `check` compares.

After the lint passes, the command reads manifest.json once, as bytes. The digest is the sha256 of those bytes, and every value comes from the same bytes. It reads these keys and no other: `schema_version`; `ticket` (`leaf` and `revision`); `base`; `seat` (`profile`, `model`, `effort` and `effort_variable`); `owner_words`; `sentences`; `not_built`; `sentence_language`; and, when the manifest holds the key `cases`, `cases` (`list_sha256` and `answers`) and `pass_at_base`. It reads no other file of the bundle. The three columns of the read-back come from `owner_words`, `sentences` and `not_built` alone; `ticket`, `base`, `seat` and `sentence_language` say what the read-back is about. The block of the answers comes from `cases`, the list at the base, and the texts of `sentences` that the read-back already shows; `pass_at_base` only tells a covering case that has no sentence.

A manifest without the key `cases` makes the script read no list: its read-back is the same bytes as before the block existed. For a bundle at its place in a git work tree, the lint lets the manifest leave the key out only when the list at its base has no open row or the base holds no list (spec-bundle.md, sections 7.2 and 7.3).

A manifest whose `schema_version` is not 3 has no sentences, and is refused with the line `SCHEMA <n>`.

The fixed words of the read-back follow the manifest's `sentence_language` (section 3, "The fixed words"). The script holds them for exactly two tags, `zh-Hant` (Traditional Chinese) and `en` (English), and compares the tag with these two byte for byte. A manifest with any other tag is refused with the line `LANGUAGE_UNSUPPORTED <tag>`, and nothing more is read. A longer tag that begins with one of the two, such as `zh-Hant-TW` or `en-GB`, is another tag, and so is another case of the same letters, such as `zh-hant`. The lint holds a tag to its form only; a longer tag can name a place whose readers expect other words, and no list says which tags mean the same, so one exact comparison is the rule that a reader and a test can see whole. The script never falls back to English without saying so: the owner would read the fixed words in a language that the bundle did not choose. A bundle in a third language gets a read-back when a later revision of this script adds that language's fixed words.

## 2. The line on ownership

Whether the revision reopens a ticket is not in the bundle: the ticket leaf's 狀態 row says it (spec-bundle.md, section 2). The script reads the leaf `ticket.leaf` at the commit `base` of `--repo`, never in the work tree, so the line is fixed by the manifest. A base that names no commit of the repository is a tool fault. The leaf gives the line `OWNERSHIP_UNREADABLE <leaf>: <detail>`, where `<detail>` is `absent at the base` when the base has no entry at that path, `not a file at the base` when its entry's mode is not `100644` or `100755` (a link is not read as its target), `not UTF-8 at the base` when its bytes are not UTF-8, and `no state row at the base` when it has no state row.

The state row is the first table row whose first cell is exactly `狀態`, read as dispatch lint rule R7 reads it; its cell is the rest of the row, stripped. The state is the first word of the cell when the cell starts with that word in backticks and the word is one of the eight states of the ticket template. The reopening note is the text `reopened from` followed by `` `INTEGRATED` at `<integration commit>`; reason: <reason> ``, where the commit is 40 lower-case hex digits and the reason is the rest of the cell, stripped and not blank (ticket-ownership.md, section 5).

| The cell | The line, `en` | The line, `zh-Hant` |
| --- | --- | --- |
| state `PLANNED` or `CONVERGENCE_REPLANNED`, and one reopening note | `reopens ticket <id>, INTEGRATED at <commit>; reason: <reason>` | `重開票 <id>：它已在提交 <commit> 整合（INTEGRATED）；重開的理由：<reason>` |
| state `PLANNED`, and no text `reopened from` | `a new ticket (the 狀態 row at the base: PLANNED, no reopening)` | `新票（基準提交裡票的狀態列寫 PLANNED，沒有重開註記）` |
| state `CONVERGENCE_REPLANNED`, and no text `reopened from` | `replans ticket <id>, which is not INTEGRATED (the 狀態 row at the base: CONVERGENCE_REPLANNED, no reopening)` | `重新規劃票 <id>：這張票還沒整合過（基準提交裡票的狀態列寫 CONVERGENCE_REPLANNED，沒有重開註記）` |

The column of the manifest's `sentence_language` gives the line (section 1). In both, `<id>`, `<commit>` and `<reason>` are copied, and the state words stay as the leaf writes them.

Every other cell gives the line `OWNERSHIP_UNSAID <leaf>: <detail>`, and no read-back: a cell that names no state (`the state cell names no state`); the text `reopened from` that is not exactly one reopening note of that form (`the reopening note is not of its form`); any other state (`the state is <state>`). A read-back is made before a dispatch, and a ticket is dispatched from `PLANNED`, or from `CONVERGENCE_REPLANNED` after its closure is rebuilt; a row in any other state, such as `INTEGRATED` with the note of an earlier reopening, says nothing about this revision. A check that passes when it gets no answer is no guard, so a row that does not say is refused, never read as a new ticket.

`<id>` is the last segment of the leaf's path, without .md, up to its first `-`. The script does not read the leaf's ownership-lookup block: which tickets the leaf overlaps is the question of the ownership gate (ticket-ownership.md), which judges the block at push and at integration.

## 3. The read-back

`show` writes the read-back to `--out`, replacing a file that is there, and prints one line, `READBACK WRITTEN sha256=<sha256 of the bytes written>`. The read-back is UTF-8 without a byte-order mark, every line ends in LF and the last line too, and it holds no CR. Nothing in it depends on the host: no path of the machine, no time and no setting of the console, so it is the same bytes on every system for the same manifest and the same leaf at the base.

It is written in this order. A name in quotation marks is a row of the table "The fixed words" below, written in the column of the manifest's `sentence_language`.

1. The "title", then an empty line.
2. Eight lines, each `- <label>: <value>`, in this order, with the label of its row: "label ticket", whose value is the "ticket value"; "label ownership", whose value is the line of section 2; "label manifest sha256", whose value is the digest of section 1; "label base", whose value is the base; "label seat", whose value is the "seat value"; "label effort check", whose value is "effort check, a variable" when `seat.effort_variable` names a variable and "effort check, none" when it is `null` (spec-bundle.md, section 5.2); "label sentence language", whose value is the tag; "label rows", whose value is the "rows value". Then an empty line.
3. A table of four columns. Its header is `| `, the four "column headers" joined by ` | `, and ` |`, then `| --- | --- | --- | --- |`. Each entry of the three lists has a row of its own, and only one of the three cells of a row holds text: first a row `W<i>` for each entry of `owner_words`, its quotation in the second column; then a row `S<i>` for each entry of `sentences`, its text in the third column; then a row `N<i>` for each entry of `not_built`, in the fourth column. `<i>` counts from 1 in each list, and each list keeps the order of the manifest. A row is `| ` followed by its four cells joined by ` | ` and ` |`, so an empty cell is written as nothing between two separators. So three lists of different lengths stand in three columns, and no sentence stands beside a quotation that it might be read as answering. Every entry is shown; none is left out, joined or shortened.
4. An empty line, the "closing sentence", an empty line.
5. Only when the manifest holds the key `cases`: the block of the answers ("The answers to the list of cases" below), then an empty line.
6. The "heading of the sources", an empty line.
7. A fenced block whose info string is `text`: for each entry of `owner_words` the line `W<i> <date> <source> <row>`, then for each entry of `sentences` the line `S<i> <case>`. The fence is made of backticks, three or one more than the longest run of backticks in its lines.
8. An empty line, then the "line on replies", which is the last line of the file.

So a manifest without the key `cases` gives exactly the lines of items 1 to 4 and 6 to 8, the same bytes as before item 5 existed.

**The fixed words.** `<id>` is the ticket id of section 2, `<leaf>` and `<revision>` are the manifest's `ticket.leaf` and `ticket.revision`, `<profile>`, `<model>`, `<effort>` and `<variable>` are the values of the manifest's `seat`, and `<a>`, `<b>` and `<c>` are the numbers of entries of `owner_words`, `sentences` and `not_built`. Each is copied.

| Row | `en` | `zh-Hant` |
| --- | --- | --- |
| title | `# Read-back of ticket <id>, revision <revision>` | `# 票 <id> 第 <revision> 版的讀回` |
| label ticket | `ticket` | `票` |
| ticket value | `<leaf>, revision <revision>` | `<leaf>，第 <revision> 版` |
| label ownership | `ownership` | `是新票還是舊票` |
| label manifest sha256 | `manifest sha256` | `規格包清單的指紋（sha256）` |
| label base | `base` | `基準提交` |
| label seat | `seat` | `席位` |
| seat value | `profile <profile>, model <model>, effort <effort>` | `角色 <profile>，模型 <model>，強度 <effort>` |
| label effort check | `effort check` | `強度檢查` |
| effort check, a variable | `the seat's first step stops unless the variable <variable> is <effort>` | `席位的第一步會看環境變數 <variable>，不是 <effort> 就停下` |
| effort check, none | `none: no program checks the effort the seat runs on` | `沒有：沒有程式檢查席位實際用的強度` |
| label sentence language | `sentence language` | `句子的語言` |
| label rows | `rows` | `列數` |
| rows value | `<a> of the owner's words (W), <b> of what will be built (S), <c> of what will not be built (N), each list in the order of the manifest` | `你的原話 <a> 列（W），會做的事 <b> 列（S），不做的事 <c> 列（N），各照規格包清單裡的順序` |
| column headers | `#`, `The owner's words`, `What will be built`, `What will not be built` | `#`, `你的原話`, `會做的事`, `不做的事` |
| closing sentence | `Each row holds one entry: the place of a row does not pair a sentence with any of the owner's words.` | `每一列只放一項：列的位置不表示哪一句對應你的哪一句原話。` |
| heading of the sources | `## Where each row comes from` | `## 每一列的出處` |
| line on replies | `Any reply you give to this read-back will be recorded word for word as your confirmation.` | `你對這份讀回的任何回覆，都會一字不改地記成你的確認。` |

The three lines on ownership of section 2 are fixed words too. The Traditional Chinese words are written for an owner who is not an engineer: 規格包清單 is the manifest, 指紋 its digest, 基準提交 the base, 席位 the seat, 角色 its profile and 強度 its effort, the words that the bundle's sentences use.

**The line on replies.** It says in the file what a reply to the read-back means, so the words do not rest on whoever gives the read-back. The Traditional Chinese words are the owner's choice; the English line says the same and no more. It stands after the fence with an empty line between, as every block of the read-back stands apart from the next, so a viewer that reads Markdown shows it as a paragraph of its own and not as part of the block of sources. The file still ends in exactly one line break, the one that ends this line. The line holds no copied value, so it is written as it stands. It is true of `record` (sections 5 and 6): the script judges no answer and quotes the answer file byte for byte. An answer file that `record` refuses (`ANSWER_INVALID`) is not a recorded answer, and the refusal changes none of the owner's words: it refuses bytes that a file can add to a reply (a byte-order mark, a carriage return, a line break at the end), bytes that are not UTF-8, or a file with no words in it, and whoever runs `record` writes the reply into a file again as it was given. That the file holds the reply as the owner gave it is what no program checks (section 6).

**What follows the language, and what does not.** The fixed words above and the three lines on ownership follow the language; nothing else does. These stay as they are in every language:

- The layout: the marks `#`, `- ` and `: ` of the header, the separators and the rule of the table, the fence, and the row ids `W<i>`, `S<i>` and `N<i>`, which the block of sources and a review name in either language.
- The block of sources at the end: its lines are row ids and values copied from the manifest; only its heading follows the language.
- Every value copied from the manifest, from a requirement row or from the leaf: the ticket id, the leaf's path and the revision, the digest, the base, the profile, the model, the effort, the name of the variable, the tag, each quotation, date, source and row of `owner_words`, each case and sentence, each entry of `not_built`, and the integration commit.
- In the line on ownership, the state words `PLANNED`, `CONVERGENCE_REPLANNED` and `INTEGRATED`, which are the words of the leaf's row and of the ticket template, and the reason of a reopening note, which the ticket wrote.
- In the block of the answers, the row ids `C<k>`, the list's path, its digest, each case and reason of the list and of the answers, and each covering case, as "The answers to the list of cases" below says.

The script translates nothing that the owner, a ticket or a drafting seat wrote: it makes no model call, and the owner confirms the words as they stand in the files. So a read-back in Traditional Chinese can still show a row's first cell or a reason in English, as the requirement file and the leaf write them.

**How a text is written.** Every value written into the title, into the eight lines (the line on ownership included) and into a cell of the table is written as follows, and as nothing else: each line break (LF) as `<br>`, and each of the characters `` | ` * _ < > [ ] \ ~ & `` of the value with one backslash before it; the `<br>` that stands for a line break is written as it is, without a backslash. These are the characters that rule V13 keeps out of a sentence, so a sentence and an entry of `not_built` are shown exactly as they are written, and a quotation shows its words in a table cell without a character being read as markup or as the end of a cell. The lines of the fenced block are written as they are. A quotation or a row that holds another character that cannot be seen, of the Unicode general categories `Cc`, `Cf`, `Co`, `Cs`, `Cn`, `Zl` or `Zp` (a quotation's LF excepted), gives the line `UNSHOWABLE owner_words[<i>].quote: U+<hex>` or `UNSHOWABLE owner_words[<i>].row: U+<hex>`, counted from 0, for its first such character, and so does the reason of a reopening note, as `UNSHOWABLE state: U+<hex>`. Such a text cannot be shown as it is written, and the owner would confirm a text that the owner cannot see. A quotation is never changed inside to pass: the drafting seat or the control plane quotes a verbatim part of the owner's words that holds no such character, corrects a row's first cell in the requirement file, which the control plane wrote, or corrects the reason in the leaf.

**The answers to the list of cases.** A project may keep a list of the cases that every ticket must answer, the file modules/tickets/CASES.md, and a bundle answers each open row of it in the key `cases`: with the cases of its tests that cover the row, or with "does not apply" and a reason (spec-bundle.md, section 7). The lint beside the script refuses a bundle whose answers do not answer the list at its base (section 1). When the manifest holds `cases`, the read-back shows the answers in a block of their own, so that the owner sees before the confirmation, for each open row, which tests of the ticket cover it, in the sentences the read-back already shows for those tests, or why the ticket says the row does not apply; so the owner can catch a cover that has nothing to do with its row and a reason that is no reason. The block shows the answers; it does not judge them.

*Reading the list.* The script reads the list at the commit `base` of `--repo`, never in the work tree, as the lint reads it (spec-bundle.md, section 7.3): `git ls-tree -z --full-tree <base> -- modules/tickets/` lists the entries of the folder modules/tickets at the base, from the top of the tree whatever folder of the work tree `--repo` names, as the leaf is read (section 2), and the entry whose path is exactly modules/tickets/CASES.md, of mode `100644` or `100755` and type `blob`, is the list, whose bytes `git cat-file blob <object id>` gives. Every git command of the script runs with its environment less the variables `GIT_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE`, `GIT_OBJECT_DIRECTORY`, `GIT_ALTERNATE_OBJECT_DIRECTORIES`, `GIT_COMMON_DIR`, `GIT_NAMESPACE` and `GIT_PREFIX`, the set of the lint, so that a variable a caller set never makes the script read another repository. A base whose folder holds no such entry holds no list for the script. Then:

- when the base holds no list, the line is `CASES_LIST_DIFFERS modules/tickets/CASES.md: the base holds no list, and cases answers one; to fix: make the read-back with the lint of the list beside this script and the bundle's repository as --repo`;
- when the sha256 of the list's bytes is not `cases.list_sha256`, the line is `CASES_LIST_DIFFERS modules/tickets/CASES.md: the list at the base has sha256 <sha256>, not cases.list_sha256; to fix: answer the open rows of the list at the base again and write this sha256`.

So the owner is never shown answers to another list than the one at the base. With the lint of the list beside the script, neither line is reached: the lint refuses both bundles first, and the script prints `LINT exit=1`. The script checks the digest itself so that the block does not rest on the lint alone: a lint that does not read the list, or a repository given as `--repo` that is not the bundle's, would otherwise put another list's rows beside the answers. A bundle with `cases` outside any git work tree is refused by the lint (`CASES_LIST_UNREADABLE cases`), so it gets `LINT exit=1` and no read-back.

When the digest is the list's, the script cuts the list into rows as spec-bundle.md section 7.1 cuts it: lines at each LF, one CR at a line's end removed; a table line is a line that, stripped of white space at both ends, starts and ends with `|`; its cells are the text between its first and its last `|`, cut at each `|`, each stripped; the first two table lines are the header and the rule; each later table line is a row of four cells, its id, its state (`open` or `closed`), its case and its reason. Then it joins each open row with its answer. A list that is not of that form, an open row without an answer, a row answered twice, an answer to a row that is not an open row, and a covering case that is neither the `case` of an entry of `sentences` nor an entry of `pass_at_base` are what the lint beside the script refuses; met here, after the lint passed, they are a tool fault (section 7), and nothing is shown, whatever lines of refusal the command has found before: a tool fault is never reported as a red.

*The block.* It stands after the closing sentence and before the heading of the sources (item 5 above). Its lines, in this order, a name in quotation marks being a row of the table "The fixed words of the block" below, written in the column of the manifest's `sentence_language`:

1. `## ` followed by the "heading of the answers", then an empty line.
2. Two lines, `- ` "label list" `: ` "list value" and `- ` "label answers" `: ` "answers value", then an empty line.
3. Only when the list has an open row: a table of three columns. Its header is `| `, the three "answer headers" joined by ` | `, and ` |`, then `| --- | --- | --- |`. Then each open row, in the order of the list: an answer `does_not_apply` gives one row, `| C<k> | <case> | ` followed by "does not apply" and ` |`; an answer `covered_by` gives one row for each covering case, in the order of `covered_by`, the first `| C<k> | <case> | <cover> |` and each later one `| C<k> |  | <cover> |`. `<cover>` is "cover with a sentence" for a case that is the `case` of an entry of `sentences`, and "cover without a sentence" for an entry of `pass_at_base`. Then an empty line.
4. The "closing of the answers".

A closed row is counted in the "answers value" and not shown: it takes no answer, and its reason is the project's, not the ticket's. A list without an open row gives items 1, 2 and 4 alone. Every open row and every covering case is shown, and none is left out, joined or shortened: a long list makes the read-back longer by one line for each row that does not apply and one line for each covering case, and the read-back is given whole however long it is. A case of the list, a reason and a sentence are plain sentences of rule V13, at most 200 characters each, so a line of the block that shows them is bounded; a covering case without a sentence is shown by its name, whole, as `pass_at_base` writes it, and rule V11 sets no limit to the length of a name.

**The fixed words of the block.** `<k>` is the row's number, `<case>` and `<reason>` are the row's case and the answer's reason, `<i>` is the place of the covering case's entry in `sentences`, counted from 1, which is the row `S<i>` of the table above, `<text>` is that entry's text, `<name>` is a covering case without a sentence, `<sha256>` is the sha256 of the list's bytes, and `<open>`, `<covered>`, `<na>` and `<closed>` are the numbers of open rows, of open rows answered with `covered_by`, of open rows answered with `does_not_apply`, and of closed rows. Each is copied.

| Row | `en` | `zh-Hant` |
| --- | --- | --- |
| heading of the answers | `Answers to the list of cases to test` | `要測的情況清單的回答` |
| label list | `list` | `清單` |
| list value | `modules/tickets/CASES.md at the base, sha256 <sha256>` | `modules/tickets/CASES.md，基準提交裡的版本，指紋（sha256）：<sha256>` |
| label answers | `answers` | `回答` |
| answers value | `<open> open rows: <covered> covered by tests of this ticket, <na> answered "does not apply"; <closed> closed rows, which take no answer` | `開著的列 <open> 列：測試涵蓋 <covered> 列，回答不適用 <na> 列；已關閉的列 <closed> 列，不必回答` |
| answer headers | `#`, `Case to test`, `This ticket's answer` | `#`, `要測的情況`, `這張票的回答` |
| cover with a sentence | `covered by S<i>: <text>` | `涵蓋：S<i> <text>` |
| cover without a sentence | `covered by a test that passes at the base, which has no sentence: <name>` | `涵蓋：基準提交時就通過的測試 <name>（沒有句子）` |
| does not apply | `does not apply: <reason>` | `不適用：<reason>` |
| closing of the answers | `This part only lists the answer to each row: no program checks that a covering test truly tests its row, or that a reason holds.` | `這一段只列出每一列的回答：沒有程式檢查涵蓋的測試是否真的測到那一列，也沒有檢查不適用的理由是否成立。` |

These words follow the language as the fixed words above do. The row ids `C<k>` and `S<i>`, the list's path, its digest and the numbers, each case and reason of the list and of the answers, and each covering case are copied and stay as they are in every language. Every copied value of the block is written as "How a text is written" says. A covering case without a sentence that holds a character that cannot be seen gives the line `UNSHOWABLE cases.answers[<i>].covered_by[<j>]: U+<hex>`, `<i>` and `<j>` counted from 0, for its first such character; rule V11 keeps only control characters out of a case, and the owner would read a name that the owner cannot see. A covering case with a sentence is shown by its sentence, which rule V13 binds.

When any of these lines is given, `show` prints them, then `READBACK REFUSED (<n>)`, where `<n>` is the number of those lines, writes nothing and exits 1. The order: `LINT`, `SCHEMA` or `LANGUAGE_UNSUPPORTED` alone, because nothing more is read; otherwise first the one line of the leaf, if any (`OWNERSHIP_UNREADABLE`, `OWNERSHIP_UNSAID` or `UNSHOWABLE state`), then the `UNSHOWABLE` lines of `owner_words` in the order of the list, a quotation before its row, then the `CASES_LIST_DIFFERS` line, if any, then the `UNSHOWABLE` lines of `cases`, in the order of `answers` and of each `covered_by`.

## 4. Standard output

Every line that a command prints is ASCII: each character outside ASCII is written in Python's `backslashreplace` form, so a path or a leaf with other characters stays one line. The lines are written as bytes with LF, so they are the same bytes whatever the code page of the console. Nothing is printed on standard output before every check of the command is made.

The language of the read-back changes none of this. Every line on standard output and on standard error is English and ASCII whatever the manifest's `sentence_language`, because the console of a host need not be UTF-8 and the first word of each line is a token that scripts read. The names of the commands and of the options, and the keys of the record (section 5), are English too.

## 5. The record

`record` writes the confirmation record of spec-bundle.md section 6 for the bundle, from the owner's answer. Any answer of the owner to the read-back counts as the confirmation, so the script judges no answer: it copies it.

- `--answer` is a file that holds the owner's answer, quoted word for word. Its bytes are the quotation: the file is read as bytes, nothing is added or removed, and it is never passed through a shell or a command line, so a line break, a quotation mark, a `$`, a `%` or a backtick reaches the record as it is. A file that would make the quotation differ from what was written is refused, with the line `ANSWER_INVALID <file>: <reason>`: a byte-order mark, bytes that are not UTF-8, a carriage return, a line break at the end, or nothing but white space. A file that cannot be read gives the same line.
- `--date` is the day of the answer, `YYYY-MM-DD` and a day of the calendar; otherwise `DATE_INVALID <date>`.
- `--source` is the repository path of the file that records the answer, by rule V1 of spec-bundle.md; otherwise `SOURCE_INVALID <source>: <reason>`. The file `<repo>/<source>` must be a regular file of the work tree (`SOURCE_MISSING <source>`) that is UTF-8 (`SOURCE_INVALID <source>: not UTF-8`).
- `--row` is the first cell of the row of that file that records the answer, byte for byte. The file must have a table row whose first cell, read as in section 2 and stripped, equals it; otherwise `ROW_NOT_FOUND <source>`, and `ROW_INVALID: blank` when it is blank. A shell that changes a character of the row makes it unequal, and the record is refused rather than written with a changed row.
- `--read-back` is the read-back that was given to the owner. The script makes the read-back of the manifest again, as `show` does and with the same rule of language (section 1), and the file must be those bytes, so a read-back in English words of a `zh-Hant` manifest is refused as a read-back of another manifest is: `READBACK_MISSING <file>` when it is not a regular file, `READBACK_DIFFERS <file>: not the read-back of this manifest` when its bytes differ. So the record is written only for the manifest whose read-back the file holds, and a read-back of a manifest that changed after it was made is refused.

The record is written beside the bundle directory, where `check` looks for it: the bundle directory, with links resolved, and its name followed by .confirmation.json in its parent directory. When anything is there already, the line is `RECORD_EXISTS <path>`: a record is never replaced, because it holds an answer that was given. A changed bundle is a new directory and gets its own record.

The checks are made in this order, and every line found is printed: the lines of sections 1 to 3 (the read-back cannot be made), then `READBACK_MISSING` or `READBACK_DIFFERS` (only when the read-back can be made), `ANSWER_INVALID`, `DATE_INVALID`, `SOURCE_INVALID` or `SOURCE_MISSING`, `ROW_INVALID`, or `ROW_NOT_FOUND` when the source was read, and `RECORD_EXISTS`. Every check after the read-back is made whether or not the read-back can be made: a line of sections 1 to 3 leaves out only `READBACK_MISSING` and `READBACK_DIFFERS`. Then `RECORD REFUSED (<n>)`, where `<n>` is the number of those lines, and exit 1; nothing is written.

When there is none, the record is one JSON object with the keys `schema_version` (`1`), `manifest_sha256` (the digest of section 1) and `owner_answer`, an object with the keys `date`, `source`, `row` and `quote`, in this order, written as the bytes of

    json.dumps(record, ensure_ascii=False, indent=2) + "\n"

encoded as UTF-8. The file is created only when nothing is there, so a record that appears while the command runs is not replaced: that is `RECORD_EXISTS` too. The command prints `RECORD WRITTEN sha256=<the manifest's digest>` and exits 0.

The record is the same for a manifest with the key `cases`: the answers are keys of the manifest, so the digest that the record names covers each answer and, through `list_sha256`, the list that was answered (spec-bundle.md, section 7.2), and the read-back that `record` makes again holds the block of the answers.

## 6. What a program can check here, and what it cannot

The record is a file of the repository, and `check` does not stop a record that is forged (spec-bundle.md, section 6). The script checks what the files can show:

- that the digest the record names is the sha256 of the manifest it read, computed and not given;
- that a read-back of exactly that manifest, with the line on ownership of the leaf at its base, is the file given as the read-back;
- that the quotation is the bytes of the answer file;
- that the source is a regular file in the work tree, by rule V1, with a table row whose first cell is the row; not that the file or the row is committed;
- that no record is replaced;
- for a manifest with the key `cases`, that the rows of the block are those of the list at the base whose sha256 is `cases.list_sha256`, and that each answer shown is the manifest's, with the sentence of each covering case as `sentences` writes it.

It cannot check that the owner was given that read-back, that the answer was given to it, that the quotation is what the owner wrote, or that the record is not changed or written by hand after it. It does not judge what the answer says. It cannot check that a covering test truly tests its row's case, or that a reason that a row does not apply is true: the block shows each answer to the owner and does not judge it, and the rule-only review of the bundle reads each covering case against its row (spec-bundle.md, section 7.6). Whoever runs it states in the next report how the answer was read.

## 7. Faults and usage

Exit 2, with the reason on standard error and nothing on standard output: git cannot be started, or a git query fails, among them a work tree that is not in a git repository and a base that names no commit; the lint exits other than 0, 1 or 3; for a manifest with the key `cases` whose list at the base has the sha256 that `cases.list_sha256` names, a list that is not of the form of spec-bundle.md section 7.1 or answers that do not fit it ("The answers to the list of cases"), which the lint beside the script has passed; the read-back or the record cannot be written; any unexpected error. A fault is never a red or a pass, and when a fault ends `show` or `record`, the file it was writing is removed when it can be.

Exit 3, with nothing on standard output: no command or an unknown command; an option that is missing, unknown, given twice, without its value, or not of its command; an extra argument; a `--bundle` or `--repo` that is not a directory; an `--out` that is a directory or whose parent is not a directory.

## 8. Not here

The refusal of a dispatch without a confirmation on record: at the seat's first step it is `check` (spec-bundle.md, section 5.2), and at push and in CI it is the gate of ticket-ownership.md when a later revision adds it. The field of the change record that names the owning ticket when a request comes in. The lint that refuses a restated value, and the count of drifts. A check of the model a seat runs on. Fixed words in a language other than Traditional Chinese and English, and a translation of any text of the bundle, the leaf or the requirement. A check that a covering test truly tests its row's case, or that a reason is true. The steps of a walked acceptance path.
