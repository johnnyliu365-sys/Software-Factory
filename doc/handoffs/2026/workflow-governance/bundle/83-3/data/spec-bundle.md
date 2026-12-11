# Spec bundle

A spec bundle is the machine part of one ticket: typed values, fixed texts as data files, and the acceptance tests. The ticket leaf keeps the owner's problem, what the owner will see, what is not in the ticket, and the `johnny-boundary` block. A bundle never restates the boundary; the tools read it from the leaf.

Two scripts work on a bundle. Both are Python 3.11 with the standard library only, and both use the exit codes of every gate script: `0` pass, `1` red, `2` tool fault, `3` usage error.

- spec_bundle_lint.py checks a bundle against this format.
- spec_bundle_runner.py checks a worktree and the owner's confirmation against a bundle, installs the bundle, proves the acceptance tests red at the base, runs the cells, applies the mutations, verifies a candidate and builds the receipt.

This text is schema 2 of the format. Schema 1 is the same format without the keys, the placeholder and the steps that this text marks as schema 2. Both scripts take a bundle of either schema, so a frozen bundle of schema 1 is never rewritten.

## 1. Place and pin

A bundle is a directory committed beside the dispatch files:

    doc/handoffs/<year>/<feature>/bundle/<ticket-id>-<n>/

`<n>` is the bundle revision. A bundle is frozen once its manifest's sha256 stands on the ticket's state row: from then on it is never rewritten, and a changed bundle is a new directory with the next `<n>`. Until then it is a draft, which the control plane may still change. Every file in the directory is kept byte for byte (the repository marks the tree `-text`), so a digest is the same on every machine.

The directory holds manifest.json and every file the manifest lists, and nothing else. The manifest pins every other file by its sha256. The ticket's state row pins the manifest with the token the dispatch files already use:

    dispatch=sha256:<sha256 of the manifest's bytes> (`<path of manifest.json>`)

A dispatch file that goes with the bundle names the manifest's path and sha256, and is linted by dispatch_lint.py without `--ticket`, because the state row holds the manifest's digest.

The bundle is committed after the base it names, as a dispatch file is, so it lies outside the seat's worktree and its writable boundary. The owner's confirmation of the bundle is a file beside the directory (section 6), not in it, because it names the manifest's digest.

## 2. The manifest

The manifest, manifest.json, is one JSON object, UTF-8 without a byte-order mark. JSON is used because the standard library reads it. A key given twice in one object, and the constants `NaN`, `Infinity` and `-Infinity`, make the manifest invalid. Every key below is required unless it says optional or names one schema; no other key is allowed at any level. When `schema_version` is not `2`, the keys of schema 1 apply.

| Key | Type | Value |
| --- | --- | --- |
| `schema_version` | integer | `1` or `2` |
| `ticket` | object | `leaf`: repository path of the ticket leaf; `revision`: integer `>= 1` |
| `base` | string | the full commit id the seat starts from: 40 lower-case hex digits |
| `branch` | string | the seat's branch: it matches `[A-Za-z0-9][A-Za-z0-9._/-]*`, holds no `..` and no `//`, and does not end in `/`, a dot or the text .lock |
| `seat` | object | `profile`, `model`, `effort`: strings, each one item (rule V4) |
| `owner_words` | list, at least one | objects with `date` (`YYYY-MM-DD`), `source` (repository path), `row` (the first cell of the row, byte for byte, not blank) and `quote` (the owner's words, verbatim, not blank) |
| `tests` | list | objects with `file` (bundle path), `sha256`, `install_to` (repository path) |
| `data` | list | objects with `file` (bundle path), `sha256`, `install_to` (repository path): a fixed text installed whole |
| `edits` | list | objects with `target` (repository path), `old` and `new` (bundle paths), `old_sha256`, `new_sha256`: an exact edit |
| `cells` | list | objects with `id`, `group`, `argv`, `cwd`, `expect_exit`, `capture`, `host_lock`, and optional `input_digest` |
| `pass_at_base` | list of strings | schema 2 only, may be empty: the acceptance test cases that pass at the base (rule V11, section 5.4) |
| `mutations` | list | schema 2 only, may be empty: objects with `id`, `test_file`, `test` and `change` (rule V12, section 5.9) |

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

- **V1 Repository path.** A non-empty string; the forward slash is the only separator; no backslash, no control character, no leading slash, no drive letter (`X:`), no empty, `.` or `..` segment, and no segment that is `.git` in any case. So that a path names one file on Windows too, no segment holds any of `<>:"|?*`, ends in a dot or a space, is, before its first dot and with case ignored, one of `CON`, `PRN`, `AUX`, `NUL`, `COM1` to `COM9` and `LPT1` to `LPT9`, or as a whole matches `[^/]*~[0-9]` (a short name such as GIT~1, which names .git in a plain clone on Windows).
- **V2 Bundle path.** A repository-path-shaped string read relative to the bundle directory. It is not manifest.json, and the file it names, with links resolved, lies inside the bundle directory. The lint resolves the path, links included, to check this.
- **V3 Digest.** 64 lower-case hex digits: the sha256 of the file's bytes.
- **V4 Seat value.** One item matching `[A-Za-z0-9][A-Za-z0-9._-]*`, the value grammar of dispatch lint rule R8; a list is not a seat value.
- **V5 Cell id.** `[A-Z][A-Z0-9]{0,15}`, unique among the ids of the cells and the mutations, and none of the step names `CHECK`, `INSTALL`, `LINT`, `RED`, `VERIFY`, `RECEIPT`, `STATEMENT`, `USAGE`. A mutation's id obeys the same rule.
- **V6 Group.** `[a-z][a-z0-9-]{0,31}`.
- **V7 Argv.** A non-empty list whose first item is not empty. Its first item holds no `:`, and it is not a shell or a program that starts another: its last segment after the last `/` or `\`, with trailing dots and spaces removed, then with a final `.exe` removed, case ignored, is none of `sh`, `bash`, `zsh`, `dash`, `ksh`, `csh`, `tcsh`, `ash`, `fish`, `cmd`, `powershell`, `pwsh`, `env`, `busybox`, `wsl`, and does not end in .bat or .cmd, case ignored. So `probe.bat ` with a trailing space is refused, which Windows would start through its command shell. An item may hold the placeholders `{python}` (the interpreter that runs the runner), `{base}` (the manifest's base), `{head}` (the worktree's `HEAD` when the group starts) and, in schema 2 only, `{tmp}` (section 5.5), each replaced as text wherever it occurs in the item; any other `{name}` with `name` matching `[a-z_]+` is refused.
- **V8 Capture.** A file name matching `[A-Za-z0-9][A-Za-z0-9._-]*\.txt`, unique when case is ignored among the captures of the cells and the mutations, and none of the step captures CHECK.txt, INSTALL.txt, LINT.txt, RED.txt, VERIFY.txt and RECEIPT.txt.
- **V9 Install target.** No two `install_to` values of `tests` and `data` are equal when case is ignored, and no `install_to` equals an edit `target`. Several edits may name one target; they apply in manifest order.
- **V10 Exact edit.** At install time each `old` text occurs exactly once in the target's bytes it is applied to (the base blob, with the earlier edits of the same target applied), and is replaced by `new`.
- **V11 Case.** A case is written `<test_file>::<name>`, where `<test_file>` is the `install_to` of an acceptance test and `<name>` is not empty, holds no control character and has no white space at either end. No entry of `pass_at_base` is given twice.
- **V12 Mutation.** `test_file` and `test` together name a case of rule V11; `change` is not blank.

An acceptance test is an entry of `tests` whose `install_to` ends in a file name that matches `test_*.py`; other entries of `tests` (a shared helper module) are installed and not run on their own.

## 4. The lint

    python spec_bundle_lint.py <bundle-directory> [--ticket <ticket-leaf>]

The lint prints one line per defect, `<CODE> <where>: <detail>`, then `LINT PASS` (exit 0) or `LINT FAIL (<n>)` (exit 1), where `<n>` is the number of defect lines.

| Code | Defect |
| --- | --- |
| `MANIFEST_INVALID` | not UTF-8, a byte-order mark, not JSON, a repeated key, a non-finite constant, JSON the standard library cannot read (an integer past its digit limit, nesting past its stack), or not an object; nothing else is checked |
| `UNKNOWN_KEY` | a key the format does not define, `pass_at_base` and `mutations` in schema 1 among them |
| `MISSING_KEY` | a required key is absent |
| `WRONG_TYPE` | a value of the wrong JSON type; `true` and `false` are not integers; a seat value that is not a string |
| `BAD_VALUE` | a value of the right type that breaks its rule: `schema_version`, `revision`, `base`, `branch`, a date, a blank `row`, a digest, an id, a group, a capture, `cwd`, `expect_exit`, `input_digest`, an empty argv or first item, an unknown placeholder, a case (V11), a mutation's `test_file`, `test` or `change` (V12) |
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
| `STATE_DIGEST` | only with `--ticket`: the ticket's state row does not carry the manifest's sha256, by the reading of dispatch lint rule R7 |

One defect gives one code: a string `argv` is `SHELL_STRING` and not `WRONG_TYPE`; a malformed digest is `BAD_VALUE` and not `DIGEST_MISMATCH`; a missing file is `FILE_MISSING` and not `DIGEST_MISMATCH`; a bundle path that breaks V2 is `PATH_ESCAPES` and not `FILE_MISSING`; a mutation id that is already used or is a step name is `DUPLICATE_ID`, and its capture is then not judged; a value inside an object of the wrong type is not judged.

`--ticket` reads the first table row of the leaf whose first cell is exactly `狀態`. The cell must hold exactly one `dispatch=sha256:` followed by 64 lower-case hex digits equal to the sha256 of the bytes of manifest.json.

Exit 3: no bundle directory, an extra argument, an unknown option, a directory without a readable manifest.json, `--ticket` without a value or given twice, or a leaf that cannot be read as UTF-8. Exit 2: an unexpected error, which is never reported as a red.

## 5. The runner

    python spec_bundle_runner.py check    --bundle DIR --worktree DIR --out DIR
    python spec_bundle_runner.py install  --bundle DIR --worktree DIR --out DIR
    python spec_bundle_runner.py red      --bundle DIR --worktree DIR --out DIR --scratch DIR --run-id ID
    python spec_bundle_runner.py run      --bundle DIR --worktree DIR --out DIR --scratch DIR --run-id ID --group NAME
                                          [--lock-root DIR] [--lock-wait SECONDS]
    python spec_bundle_runner.py verify   --bundle DIR --worktree DIR --out DIR --candidate SHA
    python spec_bundle_runner.py mutate   --bundle DIR --worktree DIR --out DIR --scratch DIR --run-id ID --candidate SHA
    python spec_bundle_runner.py receipt  --bundle DIR --worktree DIR --out DIR --candidate SHA --tool PATH [--tool PATH ...]
                                          [--extra-cell ID ...] [--statement FILE]
    python spec_bundle_runner.py boundary --ticket FILE CHANGE [CHANGE ...]

`--bundle` is the bundle directory, `--worktree` the seat's worktree, `--out` the directory of the captures, the patches and the receipt (created when absent), `--scratch` the directory of disposable clones, `--run-id` one item of V4 that names every clone, directory and lock the command creates, `--lock-root` the directory of the host full-suite lock (section 5.5). `--candidate` is a full 40-hex commit id.

A command that takes `--scratch` names each clone or directory it makes there `<run-id>-<name>` and removes it before it returns. A `<run-id>-` entry already present in the scratch directory when such a command starts is a tool fault (exit 2), and nothing runs. An entry the command cannot remove is a tool fault too.

Exit 2: git cannot be started or a git query fails, a clone cannot be made or removed, a lock wait runs out, or an unexpected error. Exit 3: a missing or unknown argument, a `--candidate` that is not 40 lower-case hex digits, a group that names no cell, a group with a cell whose `host_lock` is true and no `--lock-root`, `mutate` on a bundle with no mutation, or a malformed change.

### 5.1 Step lines and captures

Every command except `boundary` prints one line per step:

    <ID> exit=<n> capture=<absolute path of the capture>
    <ID> exit=<n> expected=<m> capture=<absolute path of the capture>

The second form is printed only for a cell whose `expect_exit` is an integer different from its exit. A step that writes no capture prints `capture=-`.

A capture is the step's output with every CR LF and every lone CR turned into LF, decoded as UTF-8 with each undecodable byte written as `\xhh` (Python's `backslashreplace`), ending with a line feed when it is not empty, followed by the line `exit=<n>`. A line of the output that, with leading and trailing white space removed, is four backticks, or is `exit=` followed by an optional `-` and digits, is written with one backslash before its first character, so the last line of a capture the runner writes is its only `exit=` line and the capture can stand in a receipt's fence. For a cell, the output is what the program writes to its standard output and its standard error, which share one pipe; the program runs with the runner's environment and an empty standard input; `<n>` is the program's exit, or 128 plus the signal number when a signal ended it; a program that cannot be started has the line `NOT_STARTED <reason>` and `exit=127`.

Every command except `boundary` first runs the lint that sits beside the runner on the bundle and writes its output as LINT.txt, whether the lint passes or not. When the lint passes, no step line is printed for it. When it fails, the command prints `LINT exit=<n> capture=<out>/LINT.txt`, does nothing else, and exits 3 when the lint exited 3, 1 when it exited 1, and 2 for any other exit.

### 5.2 check

Writes CHECK.txt with these lines, in this order, and exits 1 when any is not `OK` or `CLEAN`:

    HEAD OK <sha>                       or  HEAD MISMATCH <sha> base=<base>
    BRANCH OK <name>                    or  BRANCH MISMATCH <name> expected=<branch>
    STATUS CLEAN                        or  STATUS DIRTY <count>
    CONFIRMATION OK <sha256>            or  CONFIRMATION MISSING <path>
                                        or  CONFIRMATION INVALID <reason>
                                        or  CONFIRMATION MISMATCH <sha256 in the record> manifest=<sha256>

`STATUS` counts the lines of `git status --porcelain`, untracked files included. A detached `HEAD` is a branch mismatch.

`CONFIRMATION` reads the confirmation record of section 6, for a bundle of either schema. `<sha256>` is the sha256 of the bytes of manifest.json. `MISSING` names the absolute path where the record was looked for, when no regular file is there. `INVALID` is a record that breaks the form of section 6, with the reason on the same line. `MISMATCH` is a record of the form whose `manifest_sha256` is not the manifest's. So `check` stops when no confirmation on record matches the bundle the seat was given. `install` asks it again through the four lines (section 5.3); no other command reads the record.

### 5.3 install

Refuses, with the lines of `check` in INSTALL.txt and nothing written, unless all four hold. Then it prepares every change before writing any:

- each entry of `tests` and `data` is copied byte for byte to its `install_to`: line `TEST <path>` or `DATA <path>`;
- each edit is applied to the target's blob at the base under V10: line `EDIT OK <target>` once per target; a target absent at the base is `EDIT MISSING <target>`, an `old` text found `<k>` times other than once is `EDIT OLD_COUNT=<k> <target>`.

When any edit fails, nothing is written and the exit is 1. On success INSTALL.txt holds the four lines of `check`, then these lines. The runner never commits.

### 5.4 red

Proves, before the work starts, that the acceptance tests fail at the base. It makes one clone `<scratch>/<run-id>-red` of the worktree's repository (no hard links, `core.autocrlf=false`) with the base checked out, writes every entry of `tests` there byte for byte at its `install_to`, and runs in it, with the interpreter that runs the runner and the runner's environment, where `<files>` are the `install_to` of the acceptance tests in manifest order:

    <python> -m pytest --collect-only -q --color=no -p no:cacheprovider <files>
    <python> -m pytest -q -rA --color=no --force-short-summary -p no:cacheprovider <files>

The second command is not run when the first exits other than 0. The data files and the edits are not installed: they are part of the work. The worktree is not read or written; the clone is removed before the command returns.

The cases are the lines of the first command's output before its first empty line; each is a node id.

The outcomes of the cases are read from the second command's output, and only from pytest's short test summary. For each of the two commands, its standard output and its standard error share one pipe, as a cell's do (section 5.1), and its output is what that pipe holds. The output is read as lines: every CR LF and every lone CR ends a line, and an empty last piece is not a line. The outcome words are `PASSED`, `FAILED`, `ERROR`, `XFAIL` and `XPASS`; with `SKIPPED` they are the summary words. The output can be read when all of these hold:

- it holds exactly one summary header: a line that starts with `=` and is `short test summary info` once the `=` signs and spaces at both ends are removed;
- the summary lines are the lines after the header, up to the first line whose text before its first space is not a summary word, or that holds no space; that line is pytest's count line, and it is the last line of the output; output in which no line ends the summary lines this way cannot be read;
- for each outcome word, the number of summary lines that start with the word and one space equals the count that the count line gives it: the integer written directly before one space and `passed` for `PASSED`, `failed` for `FAILED`, `error` or `errors` for `ERROR`, `xfailed` for `XFAIL` and `xpassed` for `XPASS`, that name followed by a comma, a space or the end of the line; a name the count line does not hold gives 0;
- no summary line names two or more cases. A summary line names a case when it is an outcome word, one space and the case's node id, alone or followed by ` - `.

When the output can be read, the outcomes of a case are the words of the summary lines that name it. When it cannot, no line names a case, and every case has no outcome. So a line that a test prints, before pytest's summary or after it, and a line that pytest writes from a test's message or reason, give no case an outcome: such a line is outside the summary, or it is a second header, or it follows the count line, or it makes a count disagree, or it names two cases. `--force-short-summary` keeps each `FAILED` and `ERROR` summary line to one line, which pytest otherwise does not do when the environment variable `CI` or `BUILD_NUMBER` is set.

The red is valid when all of these hold:

- the first command exits 0, and each acceptance test file has a case whose node id starts with the file and `::`;
- each entry of `pass_at_base` is a case, and its outcomes are exactly `PASSED`;
- each other case's outcomes are exactly `FAILED`;
- at least one case failed.

A case that is skipped has no outcome, so it is not valid. A test that cannot be collected at the base proves nothing (pitfall C14), and neither does a red in which nothing failed. For a new ticket `pass_at_base` is empty, and every case must fail. For a reopened ticket, whose acceptance test files may exist at the base, `pass_at_base` names the cases that pin behaviour the revision keeps; the rule-only review judges that list. A bundle of schema 1 is read as one whose `pass_at_base` is empty.

RED.txt holds the output of the first command, then that of the second, then one line per defect:

    RED COLLECTION_FAILED <exit of the first command>
    RED NOT_COLLECTED <acceptance test file, or entry of pass_at_base>
    RED UNEXPECTED <outcomes> <node id>
    RED NO_FAILURE

then `RED VALID`, or `RED INVALID (<n>)` where `<n>` is the number of defect lines, then `exit=0` when valid and `exit=1` when not. `<outcomes>` are the words joined by `+` in the order above, or `NONE`. When the first command fails, no case is read and the only defect line is `RED COLLECTION_FAILED`. The step line is `RED exit=<0 or 1> capture=<out>/RED.txt`, and the command exits the same.

This red is not a first-red claim of the implementer: it shows, at the base and repeatably, that no acceptance test that the revision adds or changes passes without the revision's work.

### 5.5 run

Runs the cells whose `group` is `--group`, in manifest order, and prints one step line per cell. A group that names no cell is exit 3. Cells with `cwd` `base_clone` run in one clone `<scratch>/<run-id>-base` of the worktree's repository (no hard links, `core.autocrlf=false`) with the base checked out. In schema 2, when a cell of the group holds `{tmp}`, the runner makes the empty directory `<scratch>/<run-id>-tmp` before the first cell and replaces `{tmp}` with its absolute path; every cell of the command shares it. A cell names a directory of its own under the scratch directory this way, such as the cache directory of a type checker (`--cache-dir {tmp}/mypy`). The clone and the directory are removed before the command returns. A cell that misses its `expect_exit` does not stop the later cells; the exit is 1 when any cell missed it.

The host full-suite lock is a rule of the runner. Its directory is `<lock-root>/jas-fullsuite.lock`, where `<lock-root>` is `--lock-root`, which every seat on one host sets to the same directory. A cell with `host_lock` true:

1. takes the lock by creating that directory, and writes the owner file owner.txt in it, whose first line is the run id;
2. finds a lock stale when owner.txt, or the directory when it holds no owner.txt, was last modified more than 2700 seconds (45 minutes) ago; it renames a stale lock to a unique name beside it and reads owner.txt there: when its first line and modification time are those it found stale, it removes the directory; otherwise it renames the directory back to the lock path, or leaves it under the unique name when that path has been taken again; then it tries again;
3. waits, checking once a second, for at most `--lock-wait` seconds (default 3600) for a lock that is not stale; when the time runs out it prints `<ID> lock=timeout capture=-`, runs no later cell, and exits 2; a creation, rename or removal that fails because another process holds or has just changed the lock is tried again at the next check and is not a tool fault (pitfall B2);
4. releases the lock after the cell only when owner.txt still names its run id, by renaming the directory to a unique name and removing it. After the rename it reads owner.txt again. When the file is missing there, the directory is not this run's lock and is renamed back to the lock path, or left under the unique name when that path has been taken again. When the read fails for another reason, the directory is removed, because the read before the rename decided the owner. A release is tried 30 times, a second apart; then it is a tool fault.

### 5.6 verify

Judges a candidate commit; it reads the leaf, the base and the candidate from the worktree's repository and the bundle files from disk. VERIFY.txt holds:

- for each entry of `git diff --raw -z --no-renames <base> <candidate>`: `BOUNDARY <verdict> <A|M|D> <path>`, where a type change counts as `M`, the entry mode judged is the candidate's for `A` and `M` and the base's for `D`, the verdict is `OK` or one of the gate's refusals (below), and the boundary is the leaf's `johnny-boundary` block at the base;
- for each entry of `tests` and `data`: `INSTALLED OK <install_to>` when the candidate's blob equals the bundle file byte for byte, else `INSTALLED DIFFERS` or `INSTALLED MISSING`;
- for each edit target: `EDIT OK <target>` when applying its edits to the base blob gives the candidate's blob byte for byte, else `EDIT DIFFERS`, `EDIT MISSING` or `EDIT OLD_COUNT=<k>`.

A leaf absent at the base is `BOUNDARY TICKET_UNREADABLE <leaf>`, a leaf without a block is `BOUNDARY BOUNDARY_UNDECLARED <leaf>`, and a block that does not parse is `BOUNDARY BOUNDARY_UNPARSABLE <leaf>`; each is then the only `BOUNDARY` line. The exit is 0 when every line is `OK`, else 1. `verify` does not ask whether the candidate descends from the base; the integration gate judges from the merge base.

### 5.7 receipt

Builds `<out>/RETURN.md` in the receipt grammar of evidence_gate.py. Its run cells are, in this order: each step capture that exists in `--out` among `CHECK`, `INSTALL` and `RED`; every cell of the manifest; every mutation of the manifest (capture `<id>.txt`); each `--extra-cell` in the order given (a cell run by hand, such as the read-back of a CI run, whose capture is `<out>/<ID>.txt` and whose id obeys V5 and differs from every cell and mutation of the manifest); then `VERIFY` when its capture exists.

Each run cell is a section `## <ID>` whose first line is `cell: <ID>`, then `candidate:` (the `--candidate`), `tool_digest:` with one `- <path>=<sha256 of the blob at the candidate>` line per `--tool`, `capture:` (the file name), `exit:` (the capture's `exit=<n>` lines, in order, joined by `,`), `expect_exit:` (the exit the cell must have), and the capture in a four-backtick fence. `expect_exit:` is the manifest cell's `expect_exit`, an integer or `null`; it is `0` for the steps `CHECK`, `INSTALL`, `RED` and `VERIFY` and for a mutation, and `null` for an extra cell. `--statement` adds, before the run cells, a section `## STATEMENT` whose first line is `cell: STATEMENT`, followed by the file's lines.

The receipt is not written, RECEIPT.txt names each problem and the exit is 1, when a cell, a mutation or an extra cell has no capture (`CELL_NOT_RUN <id>`), an extra cell's id breaks V5 or repeats a cell or a mutation (`EXTRA_CELL_INVALID <id>`), a capture holds no `exit=<n>` line, a CR byte, invalid UTF-8 or a line that is four backticks once leading and trailing white space is removed (`CAPTURE_INVALID <id>`), a `--tool` is not a blob at the candidate (`TOOL_MISSING <path>`), or a statement line starts with `## `, is a fence or is a `cell:`, `candidate:`, `capture:` or `exit:` field (`STATEMENT_INVALID <line number>`, the file's lines counted from 1). When the receipt is not written, an older `<out>/RETURN.md` is removed, so that no reader takes it for this build; when it cannot be removed, the exit is 2. An unreadable statement or no `--tool` is a usage error (exit 3). On success the step line is `RECEIPT exit=0 capture=<out>/RETURN.md`.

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
3. reads the paths that `git apply --numstat -z <patch>` gives in the clone; for a rename git gives only the new path, and step 4 adds the old one. A patch that git cannot read, that changes no path, or that `git apply --check <patch>` refuses in the clone is `MUTATION NOT_APPLIED`; otherwise a patch one of whose paths is the `install_to` of an entry of `tests`, case ignored, is `MUTATION CHANGES_TEST <path>`, naming the first such path in the order `--numstat` gives;
4. applies the patch with `git apply <patch>` in the clone, whose `core.autocrlf` is `false` (no `--index`, `--3way`, `--reject` or white-space fix); a patch that this command refuses is `MUTATION NOT_APPLIED`. Then it adds to the paths of step 3, each once and in the order git gives them, the paths that `git status --porcelain=v1 -z --no-renames --untracked-files=all` gives in the clone, so that the old path of a rename is read whatever form of header the patch uses; when one of the added paths is the `install_to` of an entry of `tests`, case ignored, the mutation is `MUTATION CHANGES_TEST <path>`, naming the first such path, and no test runs;
5. runs in the clone, with the interpreter that runs the runner and the runner's environment,

        <python> -m pytest --collect-only -q --color=no -p no:cacheprovider <test_file>
        <python> -m pytest -q -rA --color=no --force-short-summary -p no:cacheprovider <test_file>

   the second only when the first exits 0, and reads the outcomes of the case `<test_file>::<test>` as section 5.4 reads them, the cases being the lines of the first command's output before its first empty line: `MUTATION RED <node id>` when they are exactly `FAILED`, else `MUTATION NOT_RED <outcomes> <node id>`. When the first command exits other than 0, or `<test_file>::<test>` is not one of those cases, the case has no outcome;
6. removes the clone.

The capture `<out>/<id>.txt` holds, as far as the mutation got: `PATCH <absolute path> sha256=<sha256 of the patch's bytes>`, one line `CHANGES <path>` per path of step 3 and then per path that step 4 adds, the output of `git apply` when it refuses the patch, or of the two test commands, and then the one `MUTATION` line, followed by `exit=0` for `MUTATION RED` and `exit=1` for any other. The step line is `<id> exit=<0 or 1> capture=<out>/<id>.txt`. A mutation that is not red does not stop the later ones; the command exits 1 when any is not red.

The runner judges that a patch applies, leaves the tests alone and turns its case red. The review judges whether the patch is the change its sentence names.

## 6. The confirmation record

Before a bundle is dispatched, the owner confirms a plain-language read-back of what will be built and what will not. The confirmation record is the file beside the bundle directory whose name is the directory's name followed by .confirmation.json:

    doc/handoffs/<year>/<feature>/bundle/<ticket-id>-<n>.confirmation.json

`check` finds it from `--bundle`: the bundle directory, with a trailing separator ignored and links and `..` resolved, then that name in its parent directory.

The record is one JSON object, UTF-8 without a byte-order mark; a key given twice and a non-finite constant make it invalid. It has exactly these keys:

| Key | Type | Value |
| --- | --- | --- |
| `schema_version` | integer | `1` |
| `manifest_sha256` | string | the sha256 of the bytes of the bundle's manifest.json: 64 lower-case hex digits |
| `owner_answer` | object | exactly the keys `date`, `source`, `row` and `quote`, each as in an entry of `owner_words`: the owner's answer to the read-back, quoted verbatim, and the first cell of the row that records it |

The record is written and committed after the owner's answer and before the dispatch, by whoever wrote the read-back. It is not a file of the bundle, because it names the manifest's digest, and the bundle is frozen before it. A changed bundle is a new directory, so it needs a new record.

One limit holds: the record is a file of the repository. `check` stops a dispatch whose read-back was forgotten or skipped; it does not stop a record that is forged.

## 7. Not in this format

The generator of the read-back and of its record, a check of the model and the effort that the seat runs on, skipping a cell by its input digest, and the ownership block and the ownership map (they live in the ticket leaf).
