# Spec bundle

A spec bundle is the machine part of one ticket: typed values, fixed texts as data files, and the acceptance tests. The ticket leaf keeps the owner's problem, what the owner will see, what is not in the ticket, and the `johnny-boundary` block. A bundle never restates the boundary; the tools read it from the leaf.

Two scripts work on a bundle. Both are Python 3.11 with the standard library only, and both use the exit codes of every gate script: `0` pass, `1` red, `2` tool fault, `3` usage error.

- spec_bundle_lint.py checks a bundle against this format.
- spec_bundle_runner.py checks a worktree and the owner's confirmation against a bundle, installs the bundle, proves the acceptance tests red at the base, runs the cells, applies the mutations, verifies a candidate, builds the receipt, records the walk of a candidate and judges it.

This text is schema 3 of the format. Schema 2 is the same format without the keys and the line of `check` that this text marks as schema 3. Schema 1 is schema 2 without the keys, the placeholder and the steps that this text marks as schema 2. Both scripts take a bundle of any of the three schemas, so a frozen bundle of schema 1 or 2 is never rewritten. A new bundle is written in schema 3. Schema 3 has one optional key, `cases`, with which a bundle answers the project's list of cases to test (section 7); a bundle without it is read as before, and a project without that list is refused nothing new. Schema 3 has a second optional key, `walk`, with which a bundle names the steps that show a user the result of its revision, or says that the revision changes documents only (section 8); a bundle without it names no walk.

## 1. Place and pin

A bundle is a directory committed beside the dispatch files:

    doc/handoffs/<year>/<feature>/bundle/<ticket-id>-<n>/

`<n>` is the bundle revision. A bundle is frozen once its manifest's sha256 stands on the ticket's state row: from then on it is never rewritten, and a changed bundle is a new directory with the next `<n>`. Until then it is a draft, which the control plane may still change. Every file in the directory is kept byte for byte (the repository marks the tree `-text`), so a digest is the same on every machine.

The directory holds manifest.json and every file the manifest lists, and nothing else. The manifest pins every other file by its sha256. The ticket's state row pins the manifest with the token the dispatch files already use:

    dispatch=sha256:<sha256 of the manifest's bytes> (`<path of manifest.json>`)

A dispatch file that goes with the bundle names the manifest's path and sha256, and is linted by dispatch_lint.py without `--ticket`, because the state row holds the manifest's digest.

The bundle is committed after the base it names, as a dispatch file is, so it lies outside the seat's worktree and its writable boundary. The owner's confirmation of the bundle is a file beside the directory (section 6), not in it, because it names the manifest's digest.

## 2. The manifest

The manifest, manifest.json, is one JSON object, UTF-8 without a byte-order mark. JSON is used because the standard library reads it. A key given twice in one object, and the constants `NaN`, `Infinity` and `-Infinity`, make the manifest invalid. Every key below is required unless it says optional or names a schema; a key marked "schema 2 and 3" is in those two schemas, and a key marked "schema 3 only" is in schema 3 alone; no other key is allowed at any level. When `schema_version` is not `2` or `3`, the keys of schema 1 apply.

| Key | Type | Value |
| --- | --- | --- |
| `schema_version` | integer | `1`, `2` or `3` |
| `ticket` | object | `leaf`: repository path of the ticket leaf; `revision`: integer `>= 1` |
| `base` | string | the full commit id the seat starts from: 40 lower-case hex digits |
| `branch` | string | the seat's branch: it matches `[A-Za-z0-9][A-Za-z0-9._/-]*`, holds no `..` and no `//`, and does not end in `/`, a dot or the text .lock |
| `seat` | object | `profile`, `model`, `effort`: strings, each one item (rule V4); in schema 3 only also `effort_variable`: the name of the environment variable from which `check` reads the effort the seat runs on, matching `[A-Z][A-Z0-9_]{0,63}`, or `null` when the bundle names none (section 5.2) |
| `owner_words` | list, at least one | objects with `date` (`YYYY-MM-DD`), `source` (repository path), `row` (the first cell of the row, byte for byte, not blank) and `quote` (the owner's words, verbatim, not blank) |
| `tests` | list | objects with `file` (bundle path), `sha256`, `install_to` (repository path) |
| `data` | list | objects with `file` (bundle path), `sha256`, `install_to` (repository path): a fixed text installed whole |
| `edits` | list | objects with `target` (repository path), `old` and `new` (bundle paths), `old_sha256`, `new_sha256`: an exact edit |
| `cells` | list | objects with `id`, `group`, `argv`, `cwd`, `expect_exit`, `capture`, `host_lock`, and optional `input_digest` |
| `pass_at_base` | list of strings | schema 2 and 3, may be empty: the acceptance test cases that pass at the base (rule V11, section 5.4) |
| `mutations` | list | schema 2 and 3, may be empty: objects with `id`, `test_file`, `test` and `change` (rule V12, section 5.9) |
| `sentences` | list | schema 3 only, may be empty: objects with `case` and `text`, one for each acceptance test case that is not in `pass_at_base` (rule V14, section 5.4): `case` is the case (rule V11), `text` the plain-language sentence that says what the owner will see when the case passes (rule V13) |
| `not_built` | list of strings | schema 3 only, at least one: what the revision does not build, each a plain-language sentence (rule V13) |
| `sentence_language` | string | schema 3 only: the language of every `text` of `sentences` and every entry of `not_built`, as a tag matching `[a-z]{2,3}(-[A-Za-z0-9]{1,8})*`, such as `zh-Hant` or `en` |
| `cases` | object | schema 3 only, optional: the bundle's answers to the project's list of cases to test, an object with exactly the keys `list_sha256` and `answers` (section 7.2); required when the list at the manifest's base has an open row, and not allowed when the base holds no list |
| `walk` | object | schema 3 only, optional: the steps that show a user the result of the revision, or the reason it has none, an object with exactly one of the keys `steps` and `documents_only` (section 8.1) |

The keys `owner_words`, `sentences`, `not_built` and `sentence_language`, with the seat entry, hold every input of the read-back that the bundle gives (section 6): the owner's words, one sentence per case that the revision adds or changes, and what is not built, in the language the owner reads, and the seat, whose `effort_variable` of `null` the read-back states (section 5.2). They are keys of the manifest so that the manifest's digest, which the confirmation record names, covers the sentences the owner confirmed: a sentence changed after the confirmation is a changed manifest, and `check` stops it. A program that makes the read-back reads these keys and nothing else of the bundle, and makes no model call, so each sentence is shown to the owner as it is written. Whether the revision reopens a ticket is not in the bundle: the ticket leaf's `狀態` row says it. The lint checks the form of the language tag only; whether a text is written in that language is judged by the rule-only review. The key `cases` is a key of the manifest for the same reason: the digest that the confirmation record names covers each answer and, through `list_sha256`, the list that was answered, so an answer changed after the confirmation is a changed manifest too (section 7.2). The key `walk` is one for the same reason: a step changed after the confirmation is a changed manifest (section 8.1).

A cell:

| Key | Type | Value |
| --- | --- | --- |
| `id` | string | rule V5 |
| `group` | string | rule V6; the runner runs one group per command |
| `argv` | list of strings | the program and its arguments; never a shell string (rule V7) |
| `cwd` | string | `worktree` (the seat's worktree) or `base_clone` (a disposable clone at the base) |
| `expect_exit` | integer `0` to `255`, or `null` | the exit the cell must have; `null` means the exit is judged by the review, not by the runner |
| `capture` | string | rule V8 |
| `host_lock` | boolean | `true` when the cell runs only under the host full-suite lock (section 5.5) |
| `input_digest` | `null` or `sha256:<64 lower-case hex>` | optional and reserved; the runner ignores it |

A mutation:

| Key | Type | Value |
| --- | --- | --- |
| `id` | string | rule V5; its capture is `<id>.txt` |
| `test_file` | string | the `install_to` of an acceptance test of `tests` |
| `test` | string | the case in that file that the mutation must turn red, as pytest writes its node id after `<test_file>::` (for example `test_a[case]` or `TestA::test_b`) |
| `change` | string | one sentence, not blank: the change that the mutation's patch makes |

## 3. Value rules

- **V1 Repository path.** A non-empty string; the forward slash is the only separator; no backslash, no control character, no leading slash, no drive letter (`X:`), no empty, `.` or `..` segment, no segment that starts with `-` (a program that is given the path would read it as an option), and no segment that is `.git` in any case. So that a path names one file on Windows too, no segment holds any of `<>:"|?*`, ends in a dot or a space, is, before its first dot and with case ignored, one of `CON`, `PRN`, `AUX`, `NUL`, `COM1` to `COM9` and `LPT1` to `LPT9`, or as a whole matches `[^/]*~[0-9]` (a short name such as GIT~1, which names .git in a plain clone on Windows).
- **V2 Bundle path.** A repository-path-shaped string read relative to the bundle directory. It is not manifest.json, and the file it names, with links resolved, lies inside the bundle directory. The lint resolves the path, links included, to check this.
- **V3 Digest.** 64 lower-case hex digits: the sha256 of the file's bytes.
- **V4 Seat value.** One item matching `[A-Za-z0-9][A-Za-z0-9._-]*`, the value grammar of dispatch lint rule R8; a list is not a seat value.
- **V5 Cell id.** `[A-Z][A-Z0-9]{0,15}`, unique among the ids of the cells and the mutations, and none of the step names `CHECK`, `INSTALL`, `LINT`, `RED`, `VERIFY`, `RECEIPT`, `STATEMENT`, `USAGE`. A mutation's id obeys the same rule.
- **V6 Group.** `[a-z][a-z0-9-]{0,31}`.
- **V7 Argv.** A non-empty list whose first item is not empty. Its first item holds no `:`, and it is not a shell or a program that starts another: its last segment after the last `/` or `\`, with trailing dots and spaces removed, then with a final `.exe` removed, case ignored, is none of `sh`, `bash`, `zsh`, `dash`, `ksh`, `csh`, `tcsh`, `ash`, `fish`, `cmd`, `powershell`, `pwsh`, `env`, `busybox`, `wsl`, and does not end in .bat or .cmd, case ignored. So `probe.bat ` with a trailing space is refused, which Windows would start through its command shell. An item may hold the placeholders `{python}` (the interpreter that runs the runner), `{base}` (the manifest's base), `{head}` (the worktree's `HEAD` when the group starts) and, in schema 2 and 3, `{tmp}` (section 5.5), each replaced as text wherever it occurs in the item; any other `{name}` with `name` matching `[a-z_]+` is refused.
- **V8 Capture.** A file name matching `[A-Za-z0-9][A-Za-z0-9._-]*\.txt`, unique when case is ignored among the captures of the cells and the mutations, and none of the step captures CHECK.txt, INSTALL.txt, LINT.txt, RED.txt, VERIFY.txt and RECEIPT.txt.
- **V9 Install target.** No two `install_to` values of `tests` and `data` are equal when case is ignored, and no `install_to` equals an edit `target`. Several edits may name one target; they apply in manifest order.
- **V10 Exact edit.** At install time each `old` text occurs exactly once in the target's bytes it is applied to (the base blob, with the earlier edits of the same target applied), and is replaced by `new`.
- **V11 Case.** A case is written `<test_file>::<name>`, where `<test_file>` is the `install_to` of an acceptance test and `<name>` is not empty, holds no control character and has no white space at either end. No entry of `pass_at_base` is given twice.
- **V12 Mutation.** `test_file` and `test` together name a case of rule V11; `change` is not blank.
- **V13 Plain sentence.** A string that is not blank, has no white space at either end, is at most 200 characters (Unicode code points) long, holds no character of the Unicode general categories `Cc`, `Cf`, `Co`, `Cs`, `Cn`, `Zl` and `Zp` (so no line break, tab or invisible format character), and holds none of the characters `` | ` * _ < > [ ] \ ~ & ``. A program sets these texts into the cells of a table, so a text holds no line break and no character that a table or its markup reads.
- **V14 Sentence.** The `case` of each entry of `sentences` is a case of rule V11, is not an entry of `pass_at_base`, and is given at most once; its `text` obeys V13. Whether every case that is not in `pass_at_base` has a sentence, and whether each sentence names a case that exists, needs the cases, which only a collection gives: `red` judges it (section 5.4), and the lint does not.
- **V15 Row id.** `C` followed by a number without a leading zero, matching `C[1-9][0-9]{0,5}`: the id of a row of the list of cases (section 7.1).
- **V16 Answer.** An entry of `cases.answers` is an object with the key `row`, a row id of V15 that no other answer gives, and exactly one of two keys: `covered_by`, a list of at least one case of rule V11, none given twice, each the `case` of an entry of `sentences` or an entry of `pass_at_base`; or `does_not_apply`, a plain sentence of V13 that says why the row's case is not a case of this revision. Whether the row is an open row of the list, and whether the answers name the list at the base, needs the list, which the lint reads at the base (section 7.3).
- **V17 Step id** and **V18 Expected line**: the id of a step of the key `walk`, and a line that a command step must print (section 8.1).

An acceptance test is an entry of `tests` whose `install_to` ends in a file name that matches `test_*.py`; other entries of `tests` (a shared helper module) are installed and not run on their own.

## 4. The lint

    python spec_bundle_lint.py <bundle-directory> [--ticket <ticket-leaf>]

The lint prints one line per defect, `<CODE> <where>: <detail>`, then `LINT PASS` (exit 0) or `LINT FAIL (<n>)` (exit 1), where `<n>` is the number of defect lines.

| Code | Defect |
| --- | --- |
| `MANIFEST_INVALID` | not UTF-8, a byte-order mark, not JSON, a repeated key, a non-finite constant, JSON the standard library cannot read (an integer past its digit limit, nesting past its stack), or not an object; nothing else is checked |
| `UNKNOWN_KEY` | a key the format does not define, `pass_at_base` and `mutations` in schema 1 and the keys of schema 3 only in schema 1 or 2 among them |
| `MISSING_KEY` | a required key is absent |
| `WRONG_TYPE` | a value of the wrong JSON type; `true` and `false` are not integers; a seat value that is not a string |
| `BAD_VALUE` | a value of the right type that breaks its rule: `schema_version`, `revision`, `base`, `branch`, a date, a blank `row`, a digest, an id, a group, a capture, `cwd`, `expect_exit`, `input_digest`, an empty argv or first item, an unknown placeholder, a case (V11), a mutation's `test_file`, `test` or `change` (V12), a plain sentence (V13), a sentence's `case` (V14), an empty `not_built`, a `sentence_language` or an `effort_variable` of the wrong form, a `list_sha256` of the wrong form, a row id (V15), a row answered twice, an answer that gives both `covered_by` and `does_not_apply`, a covering case that breaks V11 or is named twice in one answer, and a `does_not_apply` that is not blank and breaks V13 (V16), and in a step of `walk` a `kind`, `seconds`, `exit`, `walker`, placeholder, line (V18) or number of lines that breaks its rule (section 8.3) |
| `SHELL_STRING` | an `argv` that is a string, or whose first item holds `:` or is a shell (V7) |
| `PATH_ESCAPES` | a repository path that breaks V1, or a bundle path that breaks V2 |
| `FILE_MISSING` | a bundle path that names no regular file |
| `DIGEST_MISMATCH` | a listed file whose sha256 differs from the manifest |
| `FILE_UNLISTED` | a regular file in the bundle directory, other than the manifest, that no entry lists |
| `DUPLICATE_ID` | a cell or mutation id used twice, or a step name |
| `DUPLICATE_CAPTURE` | a capture of a cell or a mutation used twice, or a step capture |
| `DUPLICATE_PATH` | an install target used twice, or both installed and edited (V9) |
| `SEAT_VALUE` | a seat value that is a string and breaks V4 |
| `OWNER_QUOTE_EMPTY` | no owner quotation, or a quotation that is blank |
| `CASES_REASON_MISSING` | an answer that gives neither `covered_by` nor `does_not_apply`, an empty `covered_by`, or a blank `does_not_apply` (V16) |
| `CASES_CASE_UNKNOWN` | a covering case of the form of V11 that is neither the `case` of an entry of `sentences` nor an entry of `pass_at_base` (V16) |
| `CASES_LIST_UNREADABLE` | the list at the base cannot be read: a bundle with `cases` outside any git work tree, a base that is not a commit of the repository that holds the bundle, or a list that is not a file at the base or breaks the form of section 7.1 |
| `CASES_LIST_MISMATCH` | `cases` where the base holds no list, or a `list_sha256` that is not the sha256 of the list at the base |
| `CASES_ROW_UNKNOWN` | an answer to a row that is not an open row of the list at the base |
| `CASES_UNANSWERED` | an open row of the list at the base that no answer names |
| `WALK_CHOICE` | a key `walk` that gives neither or both of `steps` and `documents_only` (section 8.3) |
| `WALK_STEP_COUNT` | a `walk.steps` without a step, or with more than 20 |
| `WALK_STEP_ID` | a step whose id breaks V17 |
| `WALK_OWNER_REASON` | an owner's step without `owner_because`, or a step of the review seat with it |
| `STATE_DIGEST` | only with `--ticket`: the ticket's state row does not carry the manifest's sha256, by the reading of dispatch lint rule R7 |

One defect gives one code: a string `argv` is `SHELL_STRING` and not `WRONG_TYPE`; a malformed digest is `BAD_VALUE` and not `DIGEST_MISMATCH`; a missing file is `FILE_MISSING` and not `DIGEST_MISMATCH`; a bundle path that breaks V2 is `PATH_ESCAPES` and not `FILE_MISSING`; a mutation id that is already used or is a step name is `DUPLICATE_ID`, and its capture is then not judged; a value inside an object of the wrong type is not judged; a blank `does_not_apply` is `CASES_REASON_MISSING` and not `BAD_VALUE`. Each line of a `CASES_` code ends with what to do, and section 7.4 gives every such line and the order of the lines of the comparison with the list.

`--ticket` reads the first table row of the leaf whose first cell is exactly `狀態`. The cell must hold exactly one `dispatch=sha256:` followed by 64 lower-case hex digits equal to the sha256 of the bytes of manifest.json.

Exit 3: no bundle directory, an extra argument, an unknown option, a directory without a readable manifest.json, `--ticket` without a value or given twice, or a leaf that cannot be read as UTF-8. Exit 2: an unexpected error, or a git command of section 7.3 that cannot be started or fails; neither is ever reported as a red, and nothing is printed on standard output.

## 5. The runner

    python spec_bundle_runner.py check    --bundle DIR --worktree DIR --out DIR
    python spec_bundle_runner.py install  --bundle DIR --worktree DIR --out DIR
    python spec_bundle_runner.py red      --bundle DIR --worktree DIR --out DIR --scratch DIR --run-id ID
                                          [--pytest-timeout SECONDS]
    python spec_bundle_runner.py run      --bundle DIR --worktree DIR --out DIR --scratch DIR --run-id ID --group NAME
                                          [--lock-root DIR] [--lock-wait SECONDS] [--lock-renew SECONDS]
    python spec_bundle_runner.py verify   --bundle DIR --worktree DIR --out DIR --candidate SHA
    python spec_bundle_runner.py mutate   --bundle DIR --worktree DIR --out DIR --scratch DIR --run-id ID --candidate SHA
                                          [--pytest-timeout SECONDS]
    python spec_bundle_runner.py receipt  --bundle DIR --worktree DIR --out DIR --candidate SHA --tool PATH [--tool PATH ...]
                                          [--extra-cell ID ...] [--statement FILE]
    python spec_bundle_runner.py boundary --ticket FILE CHANGE [CHANGE ...]
    python spec_bundle_runner.py walk     --bundle DIR --worktree DIR --out DIR --scratch DIR --run-id ID --candidate SHA
                                          --record FILE --evidence DIR
    python spec_bundle_runner.py walk-record --bundle DIR --out DIR --record FILE --candidate SHA --evidence DIR --step ID
                                          --seen yes|no --seconds SECONDS [--picture FILE]
                                          (--seat ID --saw TEXT | --date DATE --source PATH --row TEXT --quote TEXT)

The commands `walk` and `walk-record` are section 8.6 and 8.5.

`--bundle` is the bundle directory, `--worktree` the seat's worktree, `--out` the directory of the captures, the patches and the receipt (created when absent), `--scratch` the directory of disposable clones, `--run-id` one item of V4 that names every clone, directory and lock the command creates, `--lock-root` the directory of the host full-suite lock (section 5.5), `--lock-renew` how often a held lock is renewed (section 5.5), and `--pytest-timeout` the time limit of each pytest command of `red` and `mutate` (section 5.4). `--candidate` is a full 40-hex commit id.

A command that takes `--scratch` names each clone or directory it makes there `<run-id>-<name>` and removes it before it returns. A `<run-id>-` entry already present in the scratch directory when such a command starts is a tool fault (exit 2), and nothing runs. An entry the command cannot remove is a tool fault too.

Exit 2: git cannot be started or a git query fails, a clone cannot be made or removed, a lock wait runs out, or an unexpected error. Exit 3: a missing or unknown argument, a `--candidate` that is not 40 lower-case hex digits, a `--pytest-timeout` that is not a finite number of seconds greater than 0, a `--lock-renew` that is not a number of seconds greater than 0 and less than 2700, a group that names no cell, a group with a cell whose `host_lock` is true and no `--lock-root`, `mutate` on a bundle with no mutation, or a malformed change.

### 5.1 Step lines and captures

Every command except `boundary` prints one line per step:

    <ID> exit=<n> capture=<absolute path of the capture>
    <ID> exit=<n> expected=<m> capture=<absolute path of the capture>

The second form is printed only for a cell whose `expect_exit` is an integer different from its exit. A step that writes no capture prints `capture=-`.

A capture is the step's output with every CR LF and every lone CR turned into LF, decoded as UTF-8 with each undecodable byte written as `\xhh` (Python's `backslashreplace`), ending with a line feed when it is not empty, followed by the line `exit=<n>`. A line of the output that, with leading and trailing white space removed, is four backticks, or is `exit=` followed by an optional `-` and digits, is written with one backslash before its first character, so the last line of a capture the runner writes is its only `exit=` line and the capture can stand in a receipt's fence. For a cell, the output is what the program writes to its standard output and its standard error, which share one pipe; the program runs with the runner's environment and an empty standard input; `<n>` is the program's exit, or 128 plus the signal number when a signal ended it; a program that cannot be started has the line `NOT_STARTED <reason>` and `exit=127`.

Every command except `boundary` first runs the lint that sits beside the runner on the bundle and writes its output as LINT.txt, whether the lint passes or not. When the lint passes, no step line is printed for it. When it fails, the command prints `LINT exit=<n> capture=<out>/LINT.txt`, does nothing else, and exits 3 when the lint exited 3, 1 when it exited 1, and 2 for any other exit.

### 5.2 check

Writes CHECK.txt with these lines, in this order, and exits 1 when any is not `OK` or `CLEAN` (the line `EFFORT NOT_CHECKED` below excepted):

    HEAD OK <sha>                       or  HEAD MISMATCH <sha> base=<base>
    BRANCH OK <name>                    or  BRANCH MISMATCH <name> expected=<branch>
    STATUS CLEAN                        or  STATUS DIRTY <count>
    CONFIRMATION OK <sha256>            or  CONFIRMATION MISSING <path>
                                        or  CONFIRMATION INVALID <reason>
                                        or  CONFIRMATION MISMATCH <sha256 in the record> manifest=<sha256>

`STATUS` counts the lines of `git status --porcelain`, untracked files included. A detached `HEAD` is a branch mismatch.

`CONFIRMATION` reads the confirmation record of section 6, for a bundle of any schema. `<sha256>` is the sha256 of the bytes of manifest.json. `MISSING` names the absolute path where the record was looked for, when no regular file is there. `INVALID` is a record that breaks the form of section 6, with the reason on the same line. `MISMATCH` is a record of the form whose `manifest_sha256` is not the manifest's. So `check` stops when no confirmation on record matches the bundle the seat was given. `install` asks it again through the same lines (section 5.3); no other command reads the record.

In schema 3, a fifth line follows, about the effort the seat runs on:

    EFFORT OK <value>                   or  EFFORT MISMATCH <value> expected=<effort>
                                        or  EFFORT UNREADABLE <variable>
                                        or  EFFORT NOT_CHECKED

When the seat entry's `effort_variable` names a variable, `check` reads that variable of its own environment. `OK` is a value equal to the seat entry's `effort`, character for character; `MISMATCH` is any other value that is not empty, written with each character that Python's `str.isprintable` refuses, the space excepted, as its `unicode_escape` form, so that the line stays one line; `UNREADABLE` is a variable that is not set or is set to the empty string. `MISMATCH` and `UNREADABLE` make `check` exit 1, as any other line that is not `OK` or `CLEAN` does: a check that passes when it gets no answer is no guard. When `effort_variable` is `null`, the line is `EFFORT NOT_CHECKED`, which does not refuse: the bundle says that the host it is written for gives the seat no such variable, so no check is made, and the read-back says so. A bundle of schema 1 or 2 has no fifth line.

The variable is set by the host that starts the seat, so the line stops a seat that the host started with another effort than the bundle's, or that was started where the variable is missing. It does not stop a seat that sets the variable itself before it runs `check`, and it says nothing of a host whose variable was not measured. `check` does not read the model the seat runs on: no host that this format was measured on gives it in a form a program can read without the host's own record files, whose place is not a contract (section 8).

### 5.3 install

Refuses, with the lines of `check` in INSTALL.txt and nothing written, unless they all hold as `check` judges them (four lines, or five in schema 3, where `EFFORT NOT_CHECKED` holds and `EFFORT MISMATCH` and `EFFORT UNREADABLE` do not). It reads manifest.json once, after the lint: the entries it writes and the digest that its `CONFIRMATION` line compares with the record come from the same bytes, so a manifest changed while the command runs cannot have the entries of one manifest written under the confirmation of another. Then it prepares every change before writing any:

- each entry of `tests` and `data` is copied byte for byte to its `install_to`: line `TEST <path>` or `DATA <path>`;
- each edit is applied to the target's blob at the base under V10: line `EDIT OK <target>` once per target; a target absent at the base is `EDIT MISSING <target>`, an `old` text found `<k>` times other than once is `EDIT OLD_COUNT=<k> <target>`.

When any edit fails, nothing is written and the exit is 1. On success INSTALL.txt holds the lines of `check`, then these lines. The runner never commits.

### 5.4 red

Proves, before the work starts, that the acceptance tests fail at the base. It makes one clone `<scratch>/<run-id>-red` of the worktree's repository (no hard links, `core.autocrlf=false`) with the base checked out, writes every entry of `tests` there byte for byte at its `install_to`, and runs in it, with the interpreter that runs the runner and the pytest environment (below), where `<files>` are the `install_to` of the acceptance tests in manifest order:

    <python> -I -X utf8 -c "<program>" --collect-only -q --color=no -p no:cacheprovider <files>
    <python> -I -X utf8 -c "<program>" -q -rA --color=no --force-short-summary -p no:cacheprovider <files>

The second command is not run when the first exits other than 0. The data files and the edits are not installed: they are part of the work. The worktree is not read or written; the clone is removed before the command returns.

**The pytest environment.** Each pytest command of `red` and of `mutate` (section 5.9) runs with the runner's environment less every variable whose name starts with `PYTEST_`, and with the interpreter's options `-I -X utf8`; `<program>` is the one argument `import os, sys; sys.path.append(os.getcwd()); import pytest; raise SystemExit(pytest.main())`. So nothing of the seat's environment changes what pytest runs: `PYTEST_ADDOPTS` cannot add `-k`, `-m`, `--deselect` or `-p`, `PYTEST_PLUGINS` cannot load a plugin, and `PYTEST_DISABLE_PLUGIN_AUTOLOAD` cannot change which plugins load. `-I` makes Python ignore every `PYTHON*` variable, `PYTHONPATH` among them, and puts neither the working directory nor the user's own site directory on the import path, so a pytest.py at the top of the clone or on `PYTHONPATH` does not run in place of pytest; `<program>` then puts the working directory, the top of the clone, last on the import path, after the standard library and the installed packages, so an acceptance test imports a module of the base's own from the top of the clone, as it does under `python -m pytest`, and a file there never takes the place of a module that is installed; `-X utf8` keeps the output UTF-8 when `PYTHONUTF8` is ignored. What remains is the base's own code and settings: a conftest.py or a pytest settings file of the base acts on both commands, as the base decides.

**The time limit.** Each pytest command of `red` and `mutate` has a time limit of `--pytest-timeout` seconds (default 1800). A command that has not ended by then is ended, and its output so far is kept. In `red` the only defect line is then `RED TIMEOUT <seconds>`, and no case is read. Processes that the command's tests started themselves are not ended by the runner.

The cases are the lines of the first command's output before its first empty line; each is a node id.

The outcomes of the cases are read from the second command's output, and only from pytest's short test summary. For each of the two commands, its standard output and its standard error share one pipe, as a cell's do (section 5.1), and its output is what that pipe holds. The output is read as lines: every CR LF and every lone CR ends a line, and an empty last piece is not a line. The outcome words are `PASSED`, `FAILED`, `ERROR`, `XFAIL` and `XPASS`; with `SKIPPED` they are the summary words. A subtest line is a line that starts with `SUB`, then a summary word, then `(` or `[`: pytest writes one for a subtest, as `SUBFAILED(i=0) <node id> - <message>` for the `subtests` fixture and for `unittest`'s `subTest`, or `SUBSKIPPED(i=0) [1] <place>: <reason>`; the word after `SUB` is the line's word. The output can be read when all of these hold:

- it holds exactly one summary header: a line that starts with `=` and is `short test summary info` once the `=` signs and spaces at both ends are removed;
- the summary lines are the lines after the header, up to the first line that is not a subtest line and whose text before its first space is not a summary word, or that holds no space; that line is pytest's count line, and it is the last line of the output; output in which no line ends the summary lines this way cannot be read;
- for each outcome word, the number of summary lines whose word it is, subtest lines included, equals the count that the count line gives it: the integer written directly before one space and `passed` for `PASSED`, `failed` for `FAILED`, `error` or `errors` for `ERROR`, `xfailed` for `XFAIL` and `xpassed` for `XPASS`, that name followed by a comma, a space or the end of the line; a name the count line does not hold gives 0 (pytest 9.1.1 counts a failed subtest in `failed`, and writes passed subtests as `<n> subtests passed`, with no line of their own, which this rule does not count as `passed`);
- no summary line names two or more cases. A summary line that is not a subtest line names a case when it is an outcome word, one space and the case's node id, alone or followed by ` - `. A subtest line whose word is an outcome word names a case when it holds `) ` or `] `, then the case's node id, then the end of the line or ` - `.

When the output can be read, the outcomes of a case are the words of the summary lines that name it, subtest lines included. When it cannot, no line names a case, and every case has no outcome. So a case whose subtest fails has `FAILED` among its outcomes. With the `subtests` fixture pytest also writes `FAILED <node id> - contains 1 failed subtest`, and the case's outcomes are exactly `FAILED`; with `unittest`'s `subTest` it writes `PASSED <node id>` for the case beside the subtest line, and the outcomes are `PASSED` and `FAILED`, which are neither exactly `PASSED` nor exactly `FAILED`, so such a case can never make a red valid or a mutation red: it fails closed, and it is never read as passed. A case whose subtests all pass has the outcomes of its own line.

A line that a test prints, before pytest's summary or after it, and a line that pytest writes from a test's message or reason, give no case an outcome: such a line is outside the summary, or it is a second header, or it follows the count line, or it makes a count disagree, or it names two cases. `--force-short-summary` keeps each `FAILED` and `ERROR` summary line to one line, which pytest otherwise does not do when the environment variable `CI` or `BUILD_NUMBER` is set. Three limits of this reading are known, and each leaves the output unread or is a forge:

- a failure message whose first line ends in CR, as a text with CR LF line ends gives, adds an empty line to the output on Windows (pytest writes CR LF after the CR), so the summary ends before the count line and the output cannot be read; on Linux the same output is read. It fails closed;
- a test can still write a whole summary of its own as the only one, for example with its output capture turned off and the process then ended by `os._exit`, or can rewrite pytest's own results before pytest writes them. No reading of the output can tell either from pytest's. The guard is the rule-only review of the acceptance tests, which reads every test before the bundle is frozen, and `mutate`'s refusal of a patch that changes a test or a file that pytest reads before the test (section 5.9);
- a summary line of a subtest whose own description holds `) ` or `] ` followed by the node id of another case names two cases, and the output cannot be read. It fails closed.

The red is valid when all of these hold:

- the first command exits 0, and each acceptance test file has a case whose node id starts with the file and `::`;
- each entry of `pass_at_base` is a case, and its outcomes are exactly `PASSED`;
- each other case's outcomes are exactly `FAILED`;
- at least one case failed;
- pytest's count line, when the output can be read, gives `deselected` no count, or the count 0, so that no case was left out by a setting of the base;
- in schema 3, each case that is not an entry of `pass_at_base` is the `case` of an entry of `sentences`, and the `case` of each entry of `sentences` is a case.

A case that is skipped has no outcome, so it is not valid. A test that cannot be collected at the base proves nothing (pitfall C14), and neither does a red in which nothing failed. For a new ticket `pass_at_base` is empty, and every case must fail. For a reopened ticket, whose acceptance test files may exist at the base, `pass_at_base` names the cases that pin behaviour the revision keeps; the rule-only review judges that list. A bundle of schema 1 is read as one whose `pass_at_base` is empty.

RED.txt holds the output of the first command, then that of the second, then one line per defect:

    RED COLLECTION_FAILED <exit of the first command>
    RED TIMEOUT <seconds>
    RED NOT_COLLECTED <acceptance test file, or entry of pass_at_base>
    RED UNEXPECTED <outcomes> <node id>
    RED NO_FAILURE
    RED DESELECTED <count>
    RED SENTENCE_MISSING <node id>
    RED SENTENCE_UNMATCHED <case of an entry of sentences>

in this order, each kind in the order of the cases or of the manifest, then `RED VALID`, or `RED INVALID (<n>)` where `<n>` is the number of defect lines, then `exit=0` when valid and `exit=1` when not. `<outcomes>` are the words joined by `+` in the order above, or `NONE`. When the first command fails, no case is read and the only defect line is `RED COLLECTION_FAILED`; when a command runs past its time limit, the only defect line is `RED TIMEOUT`. `SENTENCE_MISSING` names a case that is not in `pass_at_base` and that no sentence names, `SENTENCE_UNMATCHED` a sentence whose case is not a case; both are judged in schema 3 only, whatever the outcomes. The step line is `RED exit=<0 or 1> capture=<out>/RED.txt`, and the command exits the same.

This red is not a first-red claim of the implementer: it shows, at the base and repeatably, that no acceptance test that the revision adds or changes passes without the revision's work.

### 5.5 run

Runs the cells whose `group` is `--group`, in manifest order, and prints one step line per cell. A group that names no cell is exit 3. Cells with `cwd` `base_clone` run in one clone `<scratch>/<run-id>-base` of the worktree's repository (no hard links, `core.autocrlf=false`) with the base checked out. In schema 2 and 3, when a cell of the group holds `{tmp}`, the runner makes the empty directory `<scratch>/<run-id>-tmp` before the first cell and replaces `{tmp}` with its absolute path; every cell of the command shares it. A cell names a directory of its own under the scratch directory this way, such as the cache directory of a type checker (`--cache-dir {tmp}/mypy`). The clone and the directory are removed before the command returns. A cell that misses its `expect_exit` does not stop the later cells; the exit is 1 when any cell missed it.

The host full-suite lock is a rule of the runner. Its directory is `<lock-root>/jas-fullsuite.lock`, where `<lock-root>` is `--lock-root`, which every seat on one host sets to the same directory. A cell with `host_lock` true:

1. takes the lock by creating that directory, and writes the owner file owner.txt in it, whose first line is the run id;
2. finds a lock stale when owner.txt, or the directory when it holds no owner.txt, was last modified more than 2700 seconds (45 minutes) ago; it renames a stale lock to a unique name beside it and reads owner.txt there: when its first line and modification time are those it found stale, it removes the directory; otherwise it renames the directory back to the lock path, or leaves it under the unique name when that path has been taken again; then it tries again;
3. waits, checking once a second, for at most `--lock-wait` seconds (default 3600) for a lock that is not stale; when the time runs out it prints `<ID> lock=timeout capture=-`, runs no later cell, and exits 2; a creation, rename or removal that fails because another process holds or has just changed the lock is tried again at the next check and is not a tool fault (pitfall B2);
4. renews the lock while the cell runs: once every `--lock-renew` seconds (default 60) it reads owner.txt, and while its first line is still the run id it sets the file's modification time to the present time. So a lock held by a running cell is never older than the renewal interval and is not stale for any other run, however long the cell runs; a second run that waits for it sees a lock that is not stale until its wait runs out. A renewal that fails because another process holds or has just changed the file is tried again at the next interval and is not a tool fault; when owner.txt no longer names the run id, the run stops renewing;
5. releases the lock after the cell only when owner.txt still names its run id, by renaming the directory to a unique name and removing it. After the rename it reads owner.txt again. When the file is missing there, the directory is not this run's lock and is renamed back to the lock path, or left under the unique name when that path has been taken again. When the read fails for another reason, the directory is removed, because the read before the rename decided the owner. A release is tried 30 times, a second apart; then it is a tool fault.

### 5.6 verify

Judges a candidate commit; it reads the leaf, the base and the candidate from the worktree's repository and the bundle files from disk. VERIFY.txt holds:

- for each entry of `git diff --raw -z --no-renames <base> <candidate>`: `BOUNDARY <verdict> <A|M|D> <path>`, where a type change counts as `M`, the entry mode judged is the candidate's for `A` and `M` and the base's for `D`, the verdict is `OK` or one of the gate's refusals (below), and the boundary is the leaf's `johnny-boundary` block at the base;
- for each entry of `tests` and `data`: `INSTALLED OK <install_to>` when the candidate's blob equals the bundle file byte for byte, else `INSTALLED DIFFERS` or `INSTALLED MISSING`;
- for each edit target: `EDIT OK <target>` when applying its edits to the base blob gives the candidate's blob byte for byte, else `EDIT DIFFERS`, `EDIT MISSING` or `EDIT OLD_COUNT=<k>`.

A leaf absent at the base is `BOUNDARY TICKET_UNREADABLE <leaf>`, a leaf without a block is `BOUNDARY BOUNDARY_UNDECLARED <leaf>`, and a block that does not parse is `BOUNDARY BOUNDARY_UNPARSABLE <leaf>`; each is then the only `BOUNDARY` line. The exit is 0 when every line is `OK`, else 1. `verify` does not ask whether the candidate descends from the base; the integration gate judges from the merge base.

### 5.7 receipt

Builds `<out>/RETURN.md` in the receipt grammar of evidence_gate.py. Its run cells are, in this order: each step capture that exists in `--out` among `CHECK`, `INSTALL` and `RED`; every cell of the manifest; every mutation of the manifest (capture `<id>.txt`); each `--extra-cell` in the order given (a cell run by hand, such as the read-back of a CI run, whose capture is `<out>/<ID>.txt` and whose id obeys V5 and differs from every cell and mutation of the manifest); then `VERIFY` when its capture exists.

Each run cell is a section `## <ID>` whose first line is `cell: <ID>`, then `candidate:` (the `--candidate`), `tool_digest:` with one `- <path>=<sha256 of the blob at the candidate>` line per `--tool`, `capture:` (the file name), `exit:` (the capture's `exit=<n>` lines, in order, joined by `,`), `expect_exit:` (the exit the cell must have), and the capture in a four-backtick fence. `expect_exit:` is the manifest cell's `expect_exit`, an integer or `null`; it is `0` for the steps `CHECK`, `INSTALL`, `RED` and `VERIFY` and for a mutation, and `null` for an extra cell. `--statement` adds, before the run cells, a section `## STATEMENT` whose first line is `cell: STATEMENT`, followed by the file's lines.

The receipt is not written, RECEIPT.txt names each problem and the exit is 1, when a cell, a mutation or an extra cell has no capture (`CELL_NOT_RUN <id>`), an extra cell's id breaks V5 or repeats a cell or a mutation (`EXTRA_CELL_INVALID <id>`), a capture holds no `exit=<n>` line, a CR byte, invalid UTF-8 or a line that is four backticks once leading and trailing white space is removed (`CAPTURE_INVALID <id>`), a `--tool` is not a blob at the candidate (`TOOL_MISSING <path>`), or a statement line starts with `## `, is a fence or is a `cell:`, `candidate:`, `capture:` or `exit:` field (`STATEMENT_INVALID <line number>`, the file's lines counted from 1). When the receipt is not written, an older `<out>/RETURN.md` is removed, so that no reader takes it for this build; when it cannot be removed, the exit is 2. An unreadable statement or no `--tool` is a usage error (exit 3). A usage error, and a lint that does not pass (section 5.1), end the command before any build starts: they write nothing but LINT.txt when the lint ran, and an older `<out>/RETURN.md` stays as it was, because the step line and the exit already say that no receipt was built. On success the step line is `RECEIPT exit=0 capture=<out>/RETURN.md`.

A built receipt passes the frozen ticket 48 checker as well when the tools named are its three scripts and the manifest has exactly one cell with the id `F1`.

### 5.8 boundary

    CHANGE = <A|M|D>:<six-digit git mode>:<repository path>

The path of a change is everything after its second colon; it may be empty or hold any character, and it is judged, not refused. Reads the leaf's `johnny-boundary` block, the first one the gate would find (its opening may start anywhere in a line and is followed directly by a line break; it ends at the next three backticks), and judges each change by the rules of the boundary gate that the ticket template states, printing `<verdict> <letter> <path>` per change. The verdicts are `OK`, `PATH_NOT_REPOSITORY_RELATIVE`, `REDIRECTION_ENTRY_NOT_ADMISSIBLE`, `PATH_FORBIDDEN`, `MODIFICATION_OUTSIDE_BOUNDARY`, `CREATION_NOT_AUTHORIZED` and `DELETION_NOT_AUTHORIZED`. A leaf without a block prints only `BOUNDARY_UNDECLARED`, a block that does not parse prints only `BOUNDARY_UNPARSABLE <reason>`; both exit 1. The exit is 0 when every change is `OK`. A malformed change or an unreadable leaf is exit 3.

The reading of the block is a contract of the runner, because ticket_ownership.py beside it imports it. These six names of spec_bundle_runner.py keep their meaning:

- `BLOCK`: a compiled pattern whose first match in a leaf's text has the block's body as its group 1;
- `parse_block`: takes a body and returns an object whose `modify`, `create`, `delete` and `forbid` are tuples of the entries as written, in order; it raises `BoundaryUnparsable` for a body that does not parse;
- `BoundaryUnparsable`: the exception class of that refusal;
- `pattern_components`: takes an entry and returns its components as a tuple of strings, a trailing slash giving a last component `RECURSIVE`, or `None` for an entry that is not a pattern of the gate;
- `RECURSIVE`: the string `**`;
- `WILDCARDS`: the tuple of the characters `*`, `?` and `[`.

### 5.9 mutate

Applies each mutation of the manifest to the candidate and requires its named case red. The patch of mutation `<id>` is the file `<out>/<id>.patch`, in the form `git apply` reads. The implementing seat writes it against the candidate after its commit; the bundle names the mutation, its case and its change in one sentence, and holds no patch, because the code a patch changes does not exist when the bundle is frozen. For each mutation, in manifest order, the runner:

1. reads the patch; a missing file is `MUTATION PATCH_MISSING <absolute path>`;
2. makes a clone `<scratch>/<run-id>-<id>` of the worktree's repository (no hard links, `core.autocrlf=false`) with the candidate checked out;
3. reads the paths that `git apply --numstat -z <patch>` gives in the clone; for a rename git gives only the new path, and step 4 adds the old one. A patch that git cannot read, that changes no path, or that `git apply --check <patch>` refuses in the clone is `MUTATION NOT_APPLIED`; otherwise a patch one of whose paths is a file of the tests (below) is `MUTATION CHANGES_TEST <path>`, naming the first such path in the order `--numstat` gives;
4. applies the patch with `git apply <patch>` in the clone, whose `core.autocrlf` is `false` (no `--index`, `--3way`, `--reject` or white-space fix); a patch that this command refuses is `MUTATION NOT_APPLIED`. Then it adds to the paths of step 3, each once and in the order git gives them, the paths that `git status --porcelain=v1 -z --no-renames --untracked-files=all` gives in the clone, so that the old path of a rename is read whatever form of header the patch uses; when one of the added paths is a file of the tests, the mutation is `MUTATION CHANGES_TEST <path>`, naming the first such path, and no test runs;
5. runs in the clone, with the interpreter that runs the runner and the pytest environment of section 5.4,

        <python> -I -X utf8 -c "<program>" --collect-only -q --color=no -p no:cacheprovider <test_file>
        <python> -I -X utf8 -c "<program>" -q -rA --color=no --force-short-summary -p no:cacheprovider <test_file>

   the second only when the first exits 0, and reads the outcomes of the case `<test_file>::<test>` as section 5.4 reads them, the cases being the lines of the first command's output before its first empty line: `MUTATION RED <node id>` when they are exactly `FAILED`, else `MUTATION NOT_RED <outcomes> <node id>`. When the first command exits other than 0, when either command runs past its time limit (section 5.4; the capture then holds the line `TIMEOUT <seconds>` after that command's output), or when `<test_file>::<test>` is not one of those cases, the case has no outcome;
6. removes the clone.

**A file of the tests** is, case ignored, a path that is the `install_to` of an entry of `tests`, or a file that pytest reads before a test runs: a path whose last segment is conftest.py, __init__.py, `pytest.ini`, `.pytest.ini`, `pytest.toml`, `.pytest.toml`, `tox.ini`, `setup.cfg` or `pyproject.toml`, and whose directory is the top of the clone or a directory on the way from it to the directory of an acceptance test file, that directory included. pytest 9.1.1 reads such a conftest.py and imports such an __init__.py before the test, and takes its settings from the first such settings file it finds, so a patch that adds or changes one can make the named case fail without changing the script under test. A file of these names elsewhere, for example in a directory beside the tests, is not read for the test and is not refused. A sitecustomize.py, usercustomize.py or `.pth` file that a patch adds at the top of the clone is not run, because the commands start with `-I`, and a pytest.py there is not imported in place of pytest, because `<program>` puts the top of the clone last on the import path. A module there whose name no installed package has is imported from there, as the base's own modules are; the review judges a patch that adds one. The bundle's own `tests` entries, which `red` installs at the base, are judged by the rule-only review, not by this rule.

The capture `<out>/<id>.txt` holds, as far as the mutation got: `PATCH <absolute path> sha256=<sha256 of the patch's bytes>`, one line `CHANGES <path>` per path of step 3 and then per path that step 4 adds, the output of `git apply` when it refuses the patch, or of the two test commands, and then the one `MUTATION` line, followed by `exit=0` for `MUTATION RED` and `exit=1` for any other. The step line is `<id> exit=<0 or 1> capture=<out>/<id>.txt`. A mutation that is not red does not stop the later ones; the command exits 1 when any is not red.

The runner judges that a patch applies, leaves the tests alone and turns its case red. The review judges whether the patch is the change its sentence names.

## 6. The confirmation record

Before a bundle is dispatched, the owner confirms a plain-language read-back of what will be built and what will not. For a bundle of schema 3 the read-back is made from the manifest's keys `owner_words`, `sentences`, `not_built`, `sentence_language` and `seat` (section 2). The confirmation record is the file beside the bundle directory whose name is the directory's name followed by .confirmation.json:

    doc/handoffs/<year>/<feature>/bundle/<ticket-id>-<n>.confirmation.json

`check` finds it from `--bundle`: the bundle directory, with a trailing separator ignored and links and `..` resolved, then that name in its parent directory. So when the bundle path goes through a link to a directory, the record is looked for beside the directory the link names, not beside the link. A record that is itself a link to a file is read as the file it names: what counts is a regular file with the record's form at that place, and a link adds no way past the record's limit below.

The record is one JSON object, UTF-8 without a byte-order mark; a key given twice and a non-finite constant make it invalid. It has exactly these keys:

| Key | Type | Value |
| --- | --- | --- |
| `schema_version` | integer | `1` |
| `manifest_sha256` | string | the sha256 of the bytes of the bundle's manifest.json: 64 lower-case hex digits |
| `owner_answer` | object | exactly the keys `date`, `source`, `row` and `quote`, each as in an entry of `owner_words` (`source` a repository path of rule V1): the owner's answer to the read-back, quoted verbatim, and the first cell of the row that records it |

The record is written and committed after the owner's answer and before the dispatch, by whoever wrote the read-back. It is not a file of the bundle, because it names the manifest's digest, and the bundle is frozen before it. A changed bundle is a new directory, so it needs a new record.

One limit holds: the record is a file of the repository. `check` stops a dispatch whose read-back was forgotten or skipped; it does not stop a record that is forged.

## 7. The list of cases to test

A project may keep a list of the cases that every ticket must answer, such as a number above what one screen shows, each supported device, or the same action twice in a row. A bundle of schema 3 then answers each open row of the list, with the cases of its acceptance tests that cover it or with "does not apply" and a reason, and the lint refuses, before the dispatch, a bundle that does not. A case that was found missing becomes a row, so that every later ticket must answer it.

### 7.1 The list

The list is the file modules/tickets/CASES.md of the project, beside its ticket leaves; a file of that folder whose name is CASES.md with case ignored, but not exactly, such as cases.md, is a list under another name, which is unreadable (section 7.3), so that a list turned on under a wrong name is not passed over in silence. It is the project's own file, committed and versioned in the project's repository; the plugin ships none and keeps no copy. It is Markdown that a person edits by hand, UTF-8 without a byte-order mark, and the lint reads its table and nothing else:

    # 要測的情況

    | id | state | case | closed because |
    | --- | --- | --- | --- |
    | C1 | open | 數量超過一個畫面能顯示的筆數 | |
    | C2 | open | 每一種支援的裝置 | |
    | C3 | closed | 同一個動作連做兩次 | 這個專案已沒有可重複送出的動作 |

The file is cut into lines at each LF, and one CR at the end of a line is removed. A table line is a line that, with white space at both ends removed, starts with `|`; every other line is text for its reader and is not read, unless it holds a bar: a line that is not a table line and holds `|` or the full-width bar `｜` (U+FF5C) breaks the form, so that a row whose first bar is missing, or that is written with full-width bars, is never skipped as text. A table line must also end with `|`; its cells are the text between its first and its last `|`, cut at each `|`, each with white space at both ends removed.

- The first table line is the header: exactly the four cells `id`, `state`, `case` and `closed because`, in this order.
- The second table line is the rule: four cells, each one or more `-`, with an optional `:` at either end.
- Each later table line is a row of four cells. The id of the k-th row is `C<k>`, where `<k>` is the row's place counted from 1 (rule V15): the rows are `C1`, `C2`, `C3` and so on, in this order, with no gap. The state is `open` or `closed`. The case is a plain sentence of rule V13 that names one case to test. The last cell is empty in an open row; in a closed row it is a plain sentence of rule V13 that says why the case no longer applies.

The header words and the two states are the format's own words and stay in English. The case and the reason are written in the language that the project's owner reads; no program checks that language, as no program checks the language of a sentence of the bundle (section 2).

A row is never renumbered and never removed: a new row is added at the end with the next number, and a row that no longer applies is closed with its reason and keeps its place. Because the k-th row must be `C<k>`, a row removed from among the others makes the list unreadable; a renumbering that leaves no gap, and the removal of the last row, are not seen by a program, and whoever reviews the commit that changes the list reads them.

A list without a row, or whose rows are all closed, asks nothing.

The list is unreadable when it is not a file at the base (a link, a directory or a submodule there), is a list under another name, holds a byte-order mark, is not UTF-8, has no header row or no rule row, or holds a line that breaks the form above. The lint then names the first problem, in line order, in one line (section 7.4), compares no answer, and refuses every bundle whose base holds that list, until a later commit corrects the list and the bundle's base is that commit or a later one.

### 7.2 The answers

The key `cases` of the manifest holds a bundle's answers to the list, in schema 3 only. It is an object with exactly two keys:

| Key | Type | Value |
| --- | --- | --- |
| `list_sha256` | string | the sha256 of the bytes of the list at the manifest's base, as git holds them (rule V3) |
| `answers` | list | one answer of rule V16 for each open row of the list, in any order |

An answer is one of two forms:

- `{"row": "C1", "covered_by": ["<case>", ...]}`: the row is covered by these cases of the bundle. A covering case is the `case` of an entry of `sentences`, so that `red` proves that it fails at the base and the revision makes it pass, or an entry of `pass_at_base`, a case that already passes at the base and pins behaviour that the revision keeps.
- `{"row": "C2", "does_not_apply": "<reason>"}`: the row's case is not a case of this revision, for the reason given, written in the language of `sentence_language`.

An answer names an open row of the list; a closed row and a row that the list does not hold take no answer. The key is required when the list at the base has an open row, and it is not allowed when the base holds no list. A bundle whose base holds a list without an open row may leave it out. In schema 1 and 2 the key does not exist, and such a bundle is compared with the list as a bundle without it.

`list_sha256` names the list that was answered. The list is read at the manifest's base, and a bundle's base is filled when it is dispatched, so a list that changed after the answers were written, such as a row added since, is seen at the dispatch: the lint refuses the bundle until its answers are written again for the list at its base.

The answers are keys of the manifest, so the digest that the confirmation record names covers each answer and, through `list_sha256`, the list that was answered (section 2). Whether and how the read-back shows them is the matter of spec-bundle-readback.md.

### 7.3 Where the lint finds the list

The lint compares a bundle with the list only when the bundle's `base` is 40 lower-case hex digits. A base of another form is already `BAD_VALUE` (section 4), and the placeholder of a draft is such a base.

1. **The repository.** The lint goes up from the bundle directory, with links resolved, through each of its parents in turn, and takes the first directory that holds an entry named .git (the directory of a clone, or the file of a linked worktree) as the top of the bundle's work tree. When no directory holds one, the bundle is in no git work tree: a bundle without `cases` is compared with nothing and gets no line of this section, and a bundle with `cases` gets `CASES_LIST_UNREADABLE cases` (section 7.4). A bundle has its place in its project's repository (section 1), so a copy of it outside any work tree is not compared with the list.
2. **The base.** It runs `git rev-parse --verify --quiet <base>^{commit}`, with the top as its working directory: exit 0 is a commit; exit 1 is not, and gives `CASES_LIST_UNREADABLE base`.
3. **The list at the base.** It runs `git ls-tree -z <base> -- modules/tickets/` there, which lists the entries of the folder modules/tickets at the base. The entry whose path is modules/tickets/CASES.md is the list's entry. When there is none, an entry whose path equals that path with case ignored (Python `str.casefold`) is a list under another name; when there is neither, the base holds no list. A list's entry of mode `100644` or `100755` and type `blob` is the list, whose bytes `git cat-file blob <object id>` gives; any other entry is a list that is not a file at the base.

The list is read at the base and never in the work tree, so the lint's answer for a bundle depends on its manifest, its files and its base alone: a row that is added or closed later, in the work tree or in a later commit, does not change the lint's answer for a bundle whose base is fixed. git runs with the lint's own environment less the variables that point git at another repository, `GIT_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE`, `GIT_OBJECT_DIRECTORY`, `GIT_ALTERNATE_OBJECT_DIRECTORIES`, `GIT_COMMON_DIR`, `GIT_NAMESPACE` and `GIT_PREFIX`, the set that the runner's git runs without, so that a variable a caller set, as a git hook sets `GIT_DIR`, never makes the lint read another repository. A git that cannot be started, or a command above that exits otherwise than this section says (a `cat-file` or `ls-tree` that does not exit 0 among them), is a tool fault: exit 2, the reason on standard error and nothing on standard output, because the lint prints its lines only after every check is made.

### 7.4 The lines

Each line is a defect line of section 4 and is counted in `LINT FAIL (<n>)`. The lines of the form of `cases` (`UNKNOWN_KEY`, `MISSING_KEY`, `WRONG_TYPE`, `BAD_VALUE`, `CASES_REASON_MISSING` and `CASES_CASE_UNKNOWN`) stand among the lines of the manifest's keys, directly after those of `sentence_language` and before the lines `DUPLICATE_PATH`, `FILE_MISSING`, `DIGEST_MISMATCH` and `FILE_UNLISTED`. The lines of the comparison with the list stand after every other line of sections 2 and 3, and before `STATE_DIGEST`: a `CASES_LIST_UNREADABLE` line, which is then the only line of the comparison; the `CASES_LIST_MISMATCH` line of `cases` where the base holds no list, which is then the only line of the comparison too; otherwise a `CASES_LIST_MISMATCH` line, then a `CASES_ROW_UNKNOWN` line for each answer that needs one, in the order of `answers`, then a `CASES_UNANSWERED` line for each open row without an answer, in the order of the list. The comparison is made only when the key `cases` is absent or gave no line of its form, so that the form is fixed first and the list is then compared with answers that can be read.

Each line of a `CASES_` code names the row or the answer and ends with what to do, after `; to fix: `. In the table, `<i>` and `<j>` count from 0, `<id>` is a row id, `<value>` is a value as JSON writes it with every character outside ASCII kept as it is (as every other line of the lint writes a value), and `<sha256>` is 64 lower-case hex digits:

| Line | When |
| --- | --- |
| `CASES_UNANSWERED <id>: the open row <id> of the list at the base has no answer; to fix: answer it in cases.answers with covered_by, the cases that test it, or with does_not_apply, why it does not apply` | an open row without an answer, whether the bundle has `cases` or not |
| `CASES_ROW_UNKNOWN cases.answers[<i>].row: <value> is not a row of the list at the base; to fix: remove this answer` | an answer to a row that the list does not hold |
| `CASES_ROW_UNKNOWN cases.answers[<i>].row: <value> is a closed row of the list at the base; to fix: remove this answer` | an answer to a closed row |
| `CASES_CASE_UNKNOWN cases.answers[<i>].covered_by[<j>]: <value> is neither the case of an entry of sentences nor an entry of pass_at_base; to fix: name a case of this bundle that tests the row` | a covering case of the form of rule V11 that the bundle does not hold |
| `CASES_REASON_MISSING cases.answers[<i>]: the answer to <value> gives neither covered_by nor does_not_apply; to fix: give one of them` | an answer without either key; when its `row` is not a string, the line says `the answer` |
| `CASES_REASON_MISSING cases.answers[<i>].covered_by: the list is empty; to fix: name at least one case that tests the row` | an empty `covered_by` |
| `CASES_REASON_MISSING cases.answers[<i>].does_not_apply: the reason is blank; to fix: say why the row does not apply to this revision` | a blank `does_not_apply` |
| `CASES_LIST_MISMATCH cases.list_sha256: the list at the base has sha256 <sha256>; to fix: read the list at the base again, answer each of its open rows and write this sha256` | a `list_sha256` that is not the sha256 of the list at the base |
| `CASES_LIST_MISMATCH cases: the base holds no list modules/tickets/CASES.md; to fix: remove the key cases` | `cases` where the base holds no list |
| `CASES_LIST_UNREADABLE cases: the bundle directory is in no git work tree, so the list at the base cannot be read; to fix: lint the bundle at its place in the repository` | `cases` in a bundle outside any git work tree |
| `CASES_LIST_UNREADABLE base: <base> is not a commit of the repository that holds the bundle; to fix: give a base that is a commit of that repository` | a base of the right form that the repository does not hold, with or without `cases` |
| `CASES_LIST_UNREADABLE modules/tickets/CASES.md: <problem>; to fix: correct the list in a new commit and give the bundle that commit or a later one as its base` | an unreadable list (section 7.1), with or without `cases` |

`<problem>` is the first problem of the list, one of: `not a file at the base (mode <mode>)`; `named <name>, not CASES.md`, where `<name>` is the last segment of the entry's path; `a byte-order mark`; `not UTF-8 (<reason> at byte <n>)`; `no header row`; `no rule row`; or, with the number `<n>` of the line counted from 1, `line <n>: a line that holds a bar but does not start with |`, `line <n>: a table line that does not end with |`, `line <n>: the header is not | id | state | case | closed because |`, `line <n>: the second table line is not the rule of four cells`, `line <n>: <m> cells, not 4`, where `<m>` is the number of the line's cells, `line <n>: the id <value> is not C<k>`, where `C<k>` is the id that the row's place requires, `line <n>: the state <value> is neither open nor closed`, `line <n>: the case: <reason of rule V13>`, `line <n>: an open row has a reason`, `line <n>: a closed row has no reason` and `line <n>: the reason: <reason of rule V13>`. The reason of rule V13 is the detail that the lint gives for a plain sentence of the bundle that breaks it.

### 7.5 Turning the list on, a new row, and the bundles already confirmed

- **A project without the list** is refused nothing and told nothing new: for a bundle without the key `cases` whose base is a commit of the repository that holds the bundle and holds no list, and for a bundle without the key in no git work tree, the lint prints exactly the lines it printed before this section. Two things are new even there: a bundle whose base that repository does not hold, as in a shallow clone that does not reach the base or a bundle copied into another repository, gets `CASES_LIST_UNREADABLE base`, because the lint cannot tell whether that base holds a list; and the lint of a bundle in a git work tree whose base is 40 lower-case hex digits runs git, so a git that cannot be started is a tool fault there (section 7.3).
- **Turning it on.** The project commits modules/tickets/CASES.md with the header row, the rule row and its first rows. Every bundle whose base is that commit or a later one then answers each open row. A list without an open row asks nothing, so a project may commit the header and the rule alone, and add its first row when the first case is found missing.
- **A new row.** When a case is found that a ticket should have tested and did not, the project's owner or the control plane adds a row at the end of the list, with the next number, the state `open` and the case in one sentence, and commits it. Adding a row and closing a row are the two changes the list takes; each is one line of a table, made by hand, and no command makes it. Neither is a change of a ticket: the list is a record of the project, and this section assigns its two changes to the project's owner and to the control plane (specification-ticketing.md, section rule-process-tier, **Records**). A row is closed only on the word of the project's owner, and its reason says why.
- **Bundles already confirmed or dispatched** are not changed by a new row. Their base is fixed, the list at their base does not hold the row, and the lint, `check` and `install` give them what they gave before. A bundle that is still a draft meets the row when its base is filled at the dispatch, and its answers are written then, before its read-back. A later revision of a ticket whose bundle was dispatched, a correction that needs a new bundle, or a reopening, is a new bundle with a new base, so it meets every row added since and answers it.

### 7.6 What a program checks here, and what it cannot

The lint checks that each open row of the list at the base has exactly one answer, that each answer names an open row, that a covering case is a case that the bundle names in `sentences` or `pass_at_base`, that a reason is given and is a plain sentence, and that the answers name the list at the base by its sha256. `red` proves that each covering case of `sentences` fails at the base (section 5.4).

No program checks that a covering test truly tests its row's case, or that a reason is true: the rule-only review of the bundle reads each covering case against its row, and each reason. An answer that is written when the base is filled at the dispatch, after that review, to a row that was added or changed since, is read by no review; the read-back shows it to the owner only as spec-bundle-readback.md says. A case that nobody has put on the list is not found. A project without the list is not checked, and neither is a list in another folder. A bundle copied outside any git work tree, without `cases`, is not compared with the list. A renumbering that leaves no gap, and the removal of the last row, are not seen.

## 8. The walked acceptance path

A revision whose result a user can see names the steps that show that result: where the user starts, what is done, what must be seen, and the most seconds to wait for it. After the implementation, the review seat, which did not write the code, walks each step on the candidate with real tools, and `walk` refuses the candidate until every step has been walked, seen and done in time. A step that the review seat cannot reach, such as one on a physical phone, is the owner's: the bundle says so and why, the owner walks it once, and the control plane records the owner's words as that step's evidence.

### 8.1 The key walk

The key `walk` of the manifest, in schema 3 only and optional (section 8.2), is an object with exactly one of two keys:

| Key | Type | Value |
| --- | --- | --- |
| `steps` | list | 1 to 20 steps, in the order a user walks them |
| `documents_only` | string | a plain sentence of rule V13 that says why no user sees a result of this revision |

A step is an object. Every step has these keys:

| Key | Type | Value |
| --- | --- | --- |
| `id` | string | rule V17 |
| `kind` | string | `command` or `screen` |
| `where` | string | a plain sentence of rule V13: the command line, the screen or the page where the step starts |
| `do` | string | a plain sentence of rule V13: what is done |
| `see` | string | a plain sentence of rule V13: what must be seen |
| `seconds` | integer | `1` to `3600`: the most seconds a user waits, from what is done to what must be seen |

A command step, whose `kind` is `command`, has also exactly these keys:

| Key | Type | Value |
| --- | --- | --- |
| `argv` | list of strings | the program and its arguments, rule V7, with `{python}` as its only placeholder |
| `exit` | integer | `0` to `255`: the exit the program must have |
| `lines` | list of strings | 1 to 20 lines of rule V18 that the program must print, in this order |

A screen step, whose `kind` is `screen`, has also the key `walker`, `review` when the review seat walks it and `owner` when the owner walks it, and, only when it is `owner`, the key `owner_because`: a plain sentence of rule V13 that says why the review seat cannot reach the step. A step whose `kind` is neither is judged on the keys that every step has, and the keys of the two kinds are allowed in it without being judged.

- **V17 Step id.** The id of the k-th step is `W<k>`, where `<k>` is its place counted from 1: `W1`, `W2` and so on, in this order.
- **V18 Expected line.** A string that is not empty and holds no character of the Unicode general category `Cc`. It is compared whole with each line of the program's output.

`where`, `do`, `see`, `seconds`, `walker` and `owner_because` are what the owner reads, in the language of `sentence_language`; `argv`, `exit` and `lines` are what a program compares. A result that a command can print, such as the contents of a file or the answer of a local server, is written as a command step, so that it rests on no seat's word.

The key `walk` is a key of the manifest for the reason the other inputs of the read-back are (section 2): the digest that the confirmation record names covers every step, so a step changed after the confirmation is a changed manifest, which `check` stops, and a changed step is a new bundle that the owner confirms again (section 1).

### 8.2 Which bundle names a walk, and from when

- A revision whose result a user sees or runs names its steps: a screen, a page, a command and what it prints, or a file that a program of the project reads.
- A revision that changes only text that people read, and no program, test or file that a program reads, gives `documents_only` and its reason. Whether the reason is true is judged by the rule-only review, and the read-back shows the reason to the owner before the confirmation (spec-bundle-readback.md); no program can tell.
- A bundle without the key names no walk and claims no exemption. The lint gives it no line, and `walk` passes it with the line `WALK NOT_NAMED`. Every bundle written before the release that publishes this section is such a bundle, frozen or still a draft, and it keeps meeting the format it was written in. A bundle written for a revision that is dispatched after that release carries the key. No program can tell when a bundle was written, so after that release the rule-only review refuses a bundle without the key, and the read-back tells the owner that the bundle names no walk.

### 8.3 The lint's lines

The lines of the form of `walk` stand among the lines of the manifest's keys, directly after those of `cases` (section 7.4) and before the lines `DUPLICATE_PATH`, `FILE_MISSING`, `DIGEST_MISMATCH` and `FILE_UNLISTED`. The key in schema 1 or 2 is `UNKNOWN_KEY`. A key of the other kind of step is `UNKNOWN_KEY`, a key of its own kind that is absent is `MISSING_KEY`, a value of the wrong JSON type is `WRONG_TYPE`, an `argv` that is a string or names a shell is `SHELL_STRING`, and a `kind`, `seconds`, `exit`, `walker`, placeholder, plain sentence, line (V18) or number of lines that breaks its rule is `BAD_VALUE`, each in the form of section 4. Within a step the lines stand in the order of its keys in the tables above. Four codes are new, and each of their lines ends with what to do:

| Line | When |
| --- | --- |
| `WALK_CHOICE walk: the key gives neither steps nor documents_only; to fix: name the steps that show the result a user sees, or say in documents_only why this revision has none` | an object without either key; the only line of the key |
| `WALK_CHOICE walk: the key gives both steps and documents_only; to fix: keep the one that is true` | both keys; the only line of the key |
| `WALK_STEP_COUNT walk.steps: <n> steps, not 1 to 20; to fix: name at least 1 step and at most 20` | no step, or more than 20; the only line of the key |
| `WALK_STEP_ID walk.steps[<i>].id: <value> is not W<k>; to fix: number the steps W1, W2 and so on, in their order` | an id that breaks V17, where `<k>` is `<i>` plus 1 |
| `WALK_OWNER_REASON walk.steps[<i>]: the step is the owner's and gives no owner_because; to fix: say in owner_because why the review seat cannot walk it` | an owner's step without its reason |
| `WALK_OWNER_REASON walk.steps[<i>].owner_because: the step is the review seat's; to fix: remove owner_because, or make the step the owner's` | a review seat's step with a reason |

### 8.4 The record of a walk

The record of a walk is the file beside the bundle directory whose name is the directory's name followed by .walk-, the candidate's full id and .json:

    doc/handoffs/<year>/<feature>/bundle/<ticket-id>-<n>.walk-<candidate>.json

So each candidate has its own record. A record is appended to, one entry at a time, and never rewritten; a new candidate, such as a correction, is walked again into a new record. It is one JSON object, UTF-8 without a byte-order mark; a key given twice and a non-finite constant make it invalid. It has exactly these keys:

| Key | Type | Value |
| --- | --- | --- |
| `schema_version` | integer | `1` |
| `manifest_sha256` | string | the sha256 of the bytes of the manifest.json that was walked: 64 lower-case hex digits |
| `candidate` | string | the full id of the commit that was walked: 40 lower-case hex digits |
| `steps` | list | one entry for each screen step that was walked, in the order of the steps, each step at most once |

An entry of the review seat has exactly the keys `step` (the step's id), `walker` (`review`), `seat` (the run id of the review seat, one item of rule V4), `saw` (a plain sentence of rule V13: what the seat saw), `seen` (`true` when what must be seen was seen, else `false`), `seconds` (a finite number `>= 0`: the seconds the seat measured from what is done to what must be seen) and `picture` (the picture's name). An entry of the owner has exactly the keys `step`, `walker` (`owner`), `owner_answer` (the owner's words about the walk, quoted verbatim, and the row of a requirement file that records them, an object as in section 6), `seen` and `seconds` (as the owner's words give them) and `picture` (the picture's name, or `null` when the owner gave none).

A picture's name is the sha256 of its bytes, a dot and its kind in lower case: `png`, `jpg`, `jpeg`, `gif` or `webp`. Pictures may be large, so the repository holds none: each is kept in the evidence folder of the walk, outside the repository, under its name, and the record names it. The capture of a command step is written by `walk` (section 8.6). A seat's transcript is not evidence and is kept nowhere.

A record breaks this form at its first defect in this order, and the `<reason>` of the lines `WALK_RECORD_INVALID` of sections 8.5 and 8.6 names it: `a byte-order mark`; `not UTF-8 JSON (<name>)`, where `<name>` is the name of Python's error; `the key <key> is given twice` and `the constant <name> is not finite JSON`, with `<key>` as Python's `repr` writes it; `not an object`; `the keys are not exactly schema_version, manifest_sha256, candidate, steps`; `schema_version is not 1`; `manifest_sha256 is not 64 lower-case hex digits`; `candidate is not 40 lower-case hex digits`; `steps is not a list`; then, for the entries in their order, with `<i>` the place of the entry counted from 0: `steps[<i>] is not an object`; `steps[<i>].walker is neither review nor owner`; `steps[<i>] does not have exactly the keys <keys>`, where `<keys>` are the keys of an entry of its walker in the order given above, joined by a comma and a space; `steps[<i>].step is not a step id W<k>`; `steps[<i>].seen is not true or false`; `steps[<i>].seconds is not a finite number of seconds >= 0`; for an entry of the review seat `steps[<i>].seat is not one item of V4`, `steps[<i>].saw is not a plain sentence of V13` and `steps[<i>].picture is not <sha256>.<png|jpg|jpeg|gif|webp>`; for an entry of the owner `steps[<i>].picture is neither null nor <sha256>.<png|jpg|jpeg|gif|webp>`, and `steps[<i>].` followed by the reason that `check` gives on its line `CONFIRMATION INVALID` for the same defect of the `owner_answer` of a confirmation record; then `steps[<i>].step <id> is given twice` for an entry whose step an earlier entry names, and `steps[<i>].step <id> does not stand after the step before it` for an entry whose step comes before the step of the entry before it. An entry whose step has the form of rule V17 and is not a screen step of the bundle does not break the form: `walk` gives it the line `WALK_STEP_UNKNOWN`.

The record is written with `walk-record` (section 8.5): by the review seat, for each screen step that it walked, into a record in its own out folder; by the control plane, for each of the owner's steps, from the owner's words as a requirement row records them, the way the confirmation record is written from the owner's answer (section 6). The control plane copies the review seat's record beside the bundle, adds the owner's entries and commits it, as a record (specification-ticketing.md, section rule-process-tier, **Records**). `walk` reads the record that it is given and never reads one from the candidate, so no commit of the implementing seat can hold it.

### 8.5 walk-record

    python spec_bundle_runner.py walk-record --bundle DIR --out DIR --record FILE --candidate SHA --evidence DIR --step ID
                                             --seen yes|no --seconds SECONDS [--picture FILE]
                                             (--seat ID --saw TEXT | --date DATE --source PATH --row TEXT --quote TEXT)

Adds one entry, for the screen step `--step`, to the record `--record`, and makes the record, naming the manifest's sha256 and `--candidate`, when no file is there. `--seat` and `--saw` give a walk of the review seat, which needs `--picture`; `--date`, `--source`, `--row` and `--quote` give the owner's words, and `--picture` is then optional. `--seen` says whether what must be seen was seen, and `--seconds` gives the seconds measured. The picture is copied into `--evidence` under its name (section 8.4); its kind is the end of its file name after the last dot, in lower case, and its bytes are not read for it. The folder of `--record` and the folder `--evidence` are made when they are absent. The entries are written in the order of the steps, and the record as `json.dumps(document, ensure_ascii=False, indent=2)` followed by a line feed, encoded as UTF-8; a whole number of seconds is written as an integer. The command runs the lint first (section 5.1) and writes LINT.txt in `--out`.

On success it prints `WALK_RECORDED <step> <absolute path of the record>` and exits 0. It writes nothing, prints one line, of the code `WALK_STEP_UNKNOWN`, `WALK_WALKER`, `WALK_RECORD_INVALID`, `WALK_RECORD_OTHER` or `WALK_STEP_RECORDED`, and exits 1 when:

| Line | When |
| --- | --- |
| `WALK_STEP_UNKNOWN <step>: it is not a screen step of the bundle; to fix: give the id of a screen step` | `--step` names a command step or no step |
| `WALK_WALKER <step>: the walk given is <walker>'s and the step is <walker>'s; to fix: record the walk of the walker that the step names` | a walk of the review seat for the owner's step, or the owner's words for a step of the review seat; `<walker>'s` is `the review seat's` or `the owner's` |
| `WALK_RECORD_INVALID record: <reason>; to fix: write the record again with walk-record` | a record there that breaks the form of section 8.4 |
| `WALK_RECORD_OTHER record: it names the manifest <sha256> and the candidate <sha>; to fix: record this walk in a new record` | a record of another manifest or another candidate |
| `WALK_STEP_RECORDED <step>: the record already holds the step; to fix: a record is never rewritten, so walk a new candidate` | an entry for the step is already there |

Exit 3, with nothing on standard output and nothing written: an option missing, unknown or given twice; neither or both of the two sets of options, or a set given in part; a `--seen` other than `yes` or `no`; a `--seconds` that is not a finite number `>= 0`; a `--seat` that breaks rule V4; a `--saw` that breaks rule V13; a walk of the review seat without `--picture`; a picture that cannot be read or is not of one of the five kinds; owner's words that break the form of section 6. Exit 2: a file that cannot be read or written.

### 8.6 walk

    python spec_bundle_runner.py walk --bundle DIR --worktree DIR --out DIR --scratch DIR --run-id ID --candidate SHA
                                      --record FILE --evidence DIR

`--worktree` is a work tree of the repository that holds the candidate, `--record` the record of the walk of the candidate and `--evidence` the folder of its pictures. The command runs the lint first (section 5.1). Then:

1. A bundle without the key `walk` gives the one line `WALK NOT_NAMED`, and one with `documents_only` the one line `WALK DOCUMENTS_ONLY`; both exit 0, and nothing else is done.
2. The candidate must be a commit of the repository; otherwise it is a tool fault.
3. **The command steps.** In one clone `<scratch>/<run-id>-walk` of the repository (no hard links, `core.autocrlf=false`) with the candidate checked out, each command step runs in the order of the steps, at the top of the clone, with `{python}` replaced by the interpreter that runs the runner, with the runner's environment less the variables that point git at another repository (section 7.3), an empty standard input, and its standard output and standard error on one pipe. Its seconds are measured from its start to its end, and a program that has not ended after the step's `seconds` is ended. Processes that the program started itself are not ended, as in `red` (section 5.4); a clone that such a process still holds cannot be removed, which is a tool fault. Its capture is WALK-<id>.txt in `--out`, in the form of section 5.1. Its output is read as lines as section 5.4 reads the output of pytest, each byte that is not UTF-8 written as `\xhh`, and `lines` is compared with these lines, not with the lines of the capture, into which section 5.1 writes its escapes. The work tree is not read for it, and the clone is removed before the command returns.
4. **The screen steps.** When the bundle has a screen step, the record `--record` is read. A record that is not a file gives `WALK_RECORD_MISSING`, one that breaks the form of section 8.4 `WALK_RECORD_INVALID`, and one of another manifest or another candidate `WALK_RECORD_OTHER`; each is then the only line about the record, and no screen step is judged.

WALK.txt in `--out` holds, in this order: at most one line about the record; one line for each step, in the order of the steps, where a screen step has its line only when the record could be read and names this manifest and this candidate; a `WALK_STEP_UNKNOWN` line for each entry of the record that names no screen step, in the order of the record; then `WALK PASS <n>`, where `<n>` is the number of steps, or `WALK FAIL (<k>)`, where `<k>` is the number of lines that are not `WALK_OK` lines. The exit is 0 for `WALK PASS` and 1 for `WALK FAIL`, and the step line is `WALK exit=<n> capture=<out>/WALK.txt`. In the lines, `<s>` is a number of seconds written with one decimal, `<limit>` the step's `seconds` and `<value>` a value as JSON writes it.

The line of a command step is the first of these that applies: `WALK_TOO_SLOW` when it was ended or took more than its `seconds`, so a command step passes only when it ended before its limit, and its `<s>` is its measure rounded to one decimal while the comparison uses the measure itself; `WALK_NOT_SEEN` when its exit is not the step's `exit`, or when a line of `lines` is not a line of its output after the line found for the one before it; else `WALK_OK`. The line of a screen step is the first of these that applies: `WALK_STEP_MISSING`; `WALK_WALKER`; `WALK_PICTURE_MISSING`, when the entry names a picture; `WALK_NOT_SEEN`, when `seen` is `false`; `WALK_TOO_SLOW`, when `seconds` is more than the step's; else `WALK_OK`.

| Line | When |
| --- | --- |
| `WALK_OK <id>: command, <s> of at most <limit> seconds, capture WALK-<id>.txt` | a command step that printed its lines, with its exit, in time |
| `WALK_OK <id>: screen, walked by the review seat <seat>, <s> of at most <limit> seconds, picture <name>` | a step of the review seat, seen in time, with its picture |
| `WALK_OK <id>: screen, walked by the owner, <s> of at most <limit> seconds` | the owner's step, seen in time; `, picture <name>` follows when the entry names one |
| `WALK_TOO_SLOW <id>: not done after <limit> seconds, so it was ended; to fix: make the step faster in a new candidate, or write a new bundle whose limit the owner confirms` | a command step ended at its limit |
| `WALK_TOO_SLOW <id>: <s> seconds, more than the most of <limit>; to fix: make the step faster in a new candidate, or write a new bundle whose limit the owner confirms` | a command step or an entry over its limit |
| `WALK_NOT_SEEN <id>: the exit is <n>, not <m>; to fix: make the command end as the step says, in a new candidate` | a command step with another exit; a program that cannot be started has the exit 127 |
| `WALK_NOT_SEEN <id>: the line <value> was not printed after the lines before it; to fix: make the command print what the step says, in a new candidate` | the first line of `lines` that was not found |
| `WALK_NOT_SEEN <id>: the walker did not see what the step says must be seen; to fix: correct the candidate and walk the step again on the new candidate` | an entry whose `seen` is `false` |
| `WALK_STEP_MISSING <id>: the record has no entry for the step; to fix: the review seat walks it and records it with walk-record` | a step of the review seat without an entry |
| `WALK_STEP_MISSING <id>: the record has no entry for the step; to fix: the owner walks it, and the control plane records the owner's words with walk-record` | the owner's step without an entry |
| `WALK_WALKER <id>: the entry is <walker>'s and the step is <walker>'s; to fix: record the walk of the walker that the step names` | an entry of the other walker |
| `WALK_PICTURE_MISSING <id>: <name> is not a file with that sha256 in the evidence folder; to fix: put the picture of the walk in the evidence folder under the name of its sha256` | a picture that is absent, or whose bytes have another sha256 |
| `WALK_RECORD_MISSING record: <path> is not a file; to fix: walk the screen steps and record each with walk-record` | no record, where `<path>` is its absolute path |
| `WALK_RECORD_INVALID record: <reason>; to fix: write the record again with walk-record` | a record that breaks the form of section 8.4 |
| `WALK_RECORD_OTHER record: it names the manifest <sha256> and the candidate <sha>; to fix: walk the candidate <candidate> of the manifest <manifest> and record that walk` | a record of another manifest or another candidate, as when the candidate or the bundle changed after the walk |
| `WALK_STEP_UNKNOWN record.steps[<i>]: <id> is not a screen step of the bundle; to fix: write the record again without it` | an entry for a command step or for no step |

Exit 2: git cannot be started or fails, the candidate is not a commit of the repository, a clone cannot be made or removed, a scratch entry of the run id is already there (section 5), or a file cannot be read or written. Exit 3: a usage error, as in section 5.

**Who runs it, and the seconds.** The review seat runs `walk` in its own working copy, with its own record, before it gives its verdict: that run is its walk of the command steps and the check of its own record. The control plane runs it again before the candidate is integrated, with the record committed beside the bundle and the evidence folder, and the integration record names the capture of that run. A candidate is not integrated while that run prints `WALK FAIL`: this is a rule of the control plane and no program holds it, because integrate.py does not run `walk` (section 9). Each run measures the command steps again, and a step passes only when that run's own measure is within the limit; so a step whose seconds vary from run to run must have a limit with room to spare. A refusal of the run before the integration is not turned into a pass by running again: the candidate is corrected, or a new bundle with a new limit is confirmed by the owner.

### 8.7 What a program checks here, and what it cannot

The lint checks the form of the steps before the dispatch, and the digest that the confirmation record names fixes them. `walk` runs each command step itself on the candidate and compares its exit, its lines and its seconds, so a command step rests on no seat's word. For the screen steps it checks that the record exists, names this manifest and this candidate, holds an entry of the step's walker for each step, that the picture of each entry is in the evidence folder under its sha256, that what must be seen was seen, and that the seconds are within the limit.

No program checks that a picture shows what its step says, that a picture file is a picture at all (its kind is read from its name), that what a seat says it saw is true, or that the owner's words say what the owner's entry says, or that its row is a row of the file it names: the code review reads each picture against its step, and each owner's entry against the row it quotes. A record is never rewritten by `walk-record`, but nothing stops a second record of the same candidate in another file: `walk` judges the record it is given, and before the integration the control plane gives it the one committed beside the bundle. `AGENTS.md`, in its P0 on permissions, says that a screenshot or a file that is not committed is not review evidence, and a picture of a walk is both: the release that publishes this section carries an edit of that line that names the picture of a walk as the evidence of its step, which the code review reads against the step and never as authority. No tool that drives a browser, a screen or a device is part of this format. A review seat walks a screen step with the tools of its host, and whether a host gives a seat such tools is not measured here; a seat that cannot walk or picture a step of its own returns `BLOCKED` for it, and the step becomes the owner's in a new bundle that the owner confirms. That the seat that walked a screen step is not the seat that wrote the code is not checked by a program: the control plane starts a review seat of its own, the record names that seat's run id, and the code review reads it. What a program holds of it is that the record lies outside the candidate and that the command steps rest on no seat's word. A record is a file of the repository: `walk` stops a walk that was skipped, not one that is forged.

## 9. Not in this format

The generator of the read-back and of its record (it reads the keys of section 2 and writes the record of section 6); a check of the model that the seat runs on; a check, at integration, of the model and the effort that each seat ran on; skipping a cell by its input digest; the ownership block and the ownership map (they live in the ticket leaf); a check that a covering test truly tests its row's case (section 7.6); the read-back's lines for the answers to the list of cases and for the walk (spec-bundle-readback.md); a tool that drives a browser, a screen or a device, and a check that a picture shows what its step says (section 8.7); and a refusal of the integration script, integrate.py, of a candidate whose walk does not pass (section 8.6 says who runs `walk` before an integration).
