# Spec bundle

A spec bundle is the machine part of one ticket: typed values, fixed texts as data files, and the acceptance tests. The ticket leaf keeps the owner's problem, what the owner will see, what is not in the ticket, and the `johnny-boundary` block. A bundle never restates the boundary; the tools read it from the leaf.

Two scripts work on a bundle. Both are Python 3.11 with the standard library only, and both use the exit codes of every gate script: `0` pass, `1` red, `2` tool fault, `3` usage error.

- spec_bundle_lint.py checks a bundle against this format.
- spec_bundle_runner.py checks a worktree against a bundle, installs the bundle, runs the cells, verifies a candidate and builds the receipt.

## 1. Place and pin

A bundle is a directory committed beside the dispatch files:

    doc/handoffs/<year>/<feature>/bundle/<ticket-id>-<n>/

`<n>` is the bundle revision. A bundle is frozen once its manifest's sha256 stands on the ticket's state row: from then on it is never rewritten, and a changed bundle is a new directory with the next `<n>`. Until then it is a draft, which the control plane may still change. Every file in the directory is kept byte for byte (the repository marks the tree `-text`), so a digest is the same on every machine.

The directory holds manifest.json and every file the manifest lists, and nothing else. The manifest pins every other file by its sha256. The ticket's state row pins the manifest with the token the dispatch files already use:

    dispatch=sha256:<sha256 of the manifest's bytes> (`<path of manifest.json>`)

A dispatch file that goes with the bundle names the manifest's path and sha256, and is linted by dispatch_lint.py without `--ticket`, because the state row holds the manifest's digest.

The bundle is committed after the base it names, as a dispatch file is, so it lies outside the seat's worktree and its writable boundary.

## 2. The manifest

The manifest, manifest.json, is one JSON object, UTF-8 without a byte-order mark. JSON is used because the standard library reads it. A key given twice in one object, and the constants `NaN`, `Infinity` and `-Infinity`, make the manifest invalid. Every key below is required unless it says optional; no other key is allowed at any level.

| Key | Type | Value |
| --- | --- | --- |
| `schema_version` | integer | `1` |
| `ticket` | object | `leaf`: repository path of the ticket leaf; `revision`: integer `>= 1` |
| `base` | string | the full commit id the seat starts from: 40 lower-case hex digits |
| `branch` | string | the seat's branch: it matches `[A-Za-z0-9][A-Za-z0-9._/-]*`, holds no `..` and no `//`, and does not end in `/`, a dot or the text .lock |
| `seat` | object | `profile`, `model`, `effort`: strings, each one item (rule V4) |
| `owner_words` | list, at least one | objects with `date` (`YYYY-MM-DD`), `source` (repository path), `row` (the first cell of the row, byte for byte, not blank) and `quote` (the owner's words, verbatim, not blank) |
| `tests` | list | objects with `file` (bundle path), `sha256`, `install_to` (repository path) |
| `data` | list | objects with `file` (bundle path), `sha256`, `install_to` (repository path): a fixed text installed whole |
| `edits` | list | objects with `target` (repository path), `old` and `new` (bundle paths), `old_sha256`, `new_sha256`: an exact edit |
| `cells` | list | objects with `id`, `group`, `argv`, `cwd`, `expect_exit`, `capture`, `host_lock`, and optional `input_digest` |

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
| `input_digest` | `null` or `sha256:<64 lower-case hex>` | optional and reserved; the runner of schema 1 ignores it |

## 3. Value rules

- **V1 Repository path.** A non-empty string; the forward slash is the only separator; no backslash, no control character, no leading slash, no drive letter (`X:`), no empty, `.` or `..` segment, and no segment that is `.git` in any case. So that a path names one file on Windows too, no segment holds any of `<>:"|?*`, ends in a dot or a space, or is, before its first dot and with case ignored, one of `CON`, `PRN`, `AUX`, `NUL`, `COM1` to `COM9` and `LPT1` to `LPT9`.
- **V2 Bundle path.** A repository-path-shaped string read relative to the bundle directory. It is not manifest.json, and the file it names, with links resolved, lies inside the bundle directory.
- **V3 Digest.** 64 lower-case hex digits: the sha256 of the file's bytes.
- **V4 Seat value.** One item matching `[A-Za-z0-9][A-Za-z0-9._-]*`, the value grammar of dispatch lint rule R8; a list is not a seat value.
- **V5 Cell id.** `[A-Z][A-Z0-9]{0,15}`, unique, and none of the step names `CHECK`, `INSTALL`, `LINT`, `RED`, `VERIFY`, `RECEIPT`, `STATEMENT`, `USAGE`.
- **V6 Group.** `[a-z][a-z0-9-]{0,31}`.
- **V7 Argv.** A non-empty list whose first item is not empty. Its first item is not a shell or a program that starts another: its last segment after the last `/` or `\`, with a final `.exe` removed and case ignored, is none of `sh`, `bash`, `zsh`, `dash`, `ksh`, `csh`, `tcsh`, `ash`, `fish`, `cmd`, `powershell`, `pwsh`, `env`, `busybox`, `wsl`, and does not end in .bat or .cmd, case ignored. An item may hold the placeholders `{python}` (the interpreter that runs the runner), `{base}` (the manifest's base) and `{head}` (the worktree's `HEAD` when the group starts), each replaced as text wherever it occurs in the item; any other `{name}` with `name` matching `[a-z_]+` is refused.
- **V8 Capture.** A file name matching `[A-Za-z0-9][A-Za-z0-9._-]*\.txt`, unique when case is ignored, and none of the step captures CHECK.txt, INSTALL.txt, LINT.txt, RED.txt, VERIFY.txt and RECEIPT.txt.
- **V9 Install target.** No two `install_to` values of `tests` and `data` are equal when case is ignored, and no `install_to` equals an edit `target`. Several edits may name one target; they apply in manifest order.
- **V10 Exact edit.** At install time each `old` text occurs exactly once in the target's bytes it is applied to (the base blob, with the earlier edits of the same target applied), and is replaced by `new`.

An acceptance test is an entry of `tests` whose file name matches `test_*.py`; other entries of `tests` (a shared helper module) are installed and not run on their own.

## 4. The lint

    python spec_bundle_lint.py <bundle-directory> [--ticket <ticket-leaf>]

The lint prints one line per defect, `<CODE> <where>: <detail>`, then `LINT PASS` (exit 0) or `LINT FAIL (<n>)` (exit 1), where `<n>` is the number of defect lines.

| Code | Defect |
| --- | --- |
| `MANIFEST_INVALID` | not UTF-8, a byte-order mark, not JSON, a repeated key, a non-finite constant, or not an object; nothing else is checked |
| `UNKNOWN_KEY` | a key the format does not define |
| `MISSING_KEY` | a required key is absent |
| `WRONG_TYPE` | a value of the wrong JSON type; `true` and `false` are not integers |
| `BAD_VALUE` | a value of the right type that breaks its rule: `schema_version`, `revision`, `base`, `branch`, a date, a blank `row`, a digest, an id, a group, a capture, `cwd`, `expect_exit`, `input_digest`, an empty argv or first item, an unknown placeholder |
| `SHELL_STRING` | an `argv` that is a string, or whose first item is a shell (V7) |
| `PATH_ESCAPES` | a repository path that breaks V1, or a bundle path that breaks V2 |
| `FILE_MISSING` | a bundle path that names no regular file |
| `DIGEST_MISMATCH` | a listed file whose sha256 differs from the manifest |
| `FILE_UNLISTED` | a regular file in the bundle directory, other than the manifest, that no entry lists |
| `DUPLICATE_ID` | a cell id used twice, or a step name |
| `DUPLICATE_CAPTURE` | a capture used twice, or a step capture |
| `DUPLICATE_PATH` | an install target used twice, or both installed and edited (V9) |
| `SEAT_VALUE` | a seat value that breaks V4 |
| `OWNER_QUOTE_EMPTY` | no owner quotation, or a quotation that is blank |
| `STATE_DIGEST` | only with `--ticket`: the ticket's state row does not carry the manifest's sha256, by the reading of dispatch lint rule R7 |

One defect gives one code: a string `argv` is `SHELL_STRING` and not `WRONG_TYPE`; a malformed digest is `BAD_VALUE` and not `DIGEST_MISMATCH`; a missing file is `FILE_MISSING` and not `DIGEST_MISMATCH`; a bundle path that breaks V2 is `PATH_ESCAPES` and not `FILE_MISSING`; a value inside an object of the wrong type is not judged.

`--ticket` reads the first table row of the leaf whose first cell is exactly `狀態`. The cell must hold exactly one `dispatch=sha256:` followed by 64 lower-case hex digits equal to the sha256 of the bytes of manifest.json.

Exit 3: no bundle directory, an extra argument, an unknown option, a directory without a readable manifest.json, `--ticket` without a value or given twice, or a leaf that cannot be read as UTF-8.

## 5. The runner

    python spec_bundle_runner.py check    --bundle DIR --worktree DIR --out DIR
    python spec_bundle_runner.py install  --bundle DIR --worktree DIR --out DIR
    python spec_bundle_runner.py run      --bundle DIR --worktree DIR --out DIR --scratch DIR --run-id ID --group NAME
                                          [--lock-root DIR] [--lock-wait SECONDS]
    python spec_bundle_runner.py verify   --bundle DIR --worktree DIR --out DIR --candidate SHA
    python spec_bundle_runner.py receipt  --bundle DIR --worktree DIR --out DIR --candidate SHA --tool PATH [--tool PATH ...]
                                          [--extra-cell ID ...] [--statement FILE]
    python spec_bundle_runner.py boundary --ticket FILE CHANGE [CHANGE ...]

`--bundle` is the bundle directory, `--worktree` the seat's worktree, `--out` the directory of the captures and the receipt (created when absent), `--scratch` the directory of disposable clones, `--run-id` one item of V4 that names every clone and lock the command creates, `--lock-root` the directory of the host full-suite lock (section 5.5). `--candidate` is a full 40-hex commit id.

Exit 2: git cannot be started or a git query fails, a clone cannot be made, a lock wait runs out, or an unexpected error. Exit 3: a missing or unknown argument, a `--candidate` that is not 40 lower-case hex digits, a group that names no cell, a group with a cell whose `host_lock` is true and no `--lock-root`, or a malformed change.

### 5.1 Step lines and captures

Every command except `boundary` prints one line per step:

    <ID> exit=<n> capture=<absolute path of the capture>
    <ID> exit=<n> expected=<m> capture=<absolute path of the capture>

The second form is printed only for a cell whose `expect_exit` is an integer different from its exit. A step that writes no capture prints `capture=-`.

A capture is the step's output with every CR LF and every lone CR turned into LF, decoded as UTF-8 with each undecodable byte written as `\xhh` (Python's `backslashreplace`), ending with a line feed when it is not empty, followed by the line `exit=<n>`. A line of the output that, with leading and trailing white space removed, is four backticks, or is `exit=` followed by an optional `-` and digits, is written with one backslash before its first character, so the last line of a capture the runner writes is its only `exit=` line and the capture can stand in a receipt's fence. For a cell, the output is what the program writes to its standard output and its standard error, which share one pipe; the program runs with the runner's environment and an empty standard input; `<n>` is the program's exit, or 128 plus the signal number when a signal ended it; a program that cannot be started has the line `NOT_STARTED <reason>` and `exit=127`.

Every command except `boundary` first runs the lint that sits beside the runner on the bundle; when the lint fails it prints `LINT exit=1 capture=<out>/LINT.txt`, does nothing else and exits 1. When the lint passes, no step line is printed for it.

### 5.2 check

Writes CHECK.txt with these lines and exits 1 when any is not `OK` or `CLEAN`:

    HEAD OK <sha>                       or  HEAD MISMATCH <sha> base=<base>
    BRANCH OK <name>                    or  BRANCH MISMATCH <name> expected=<branch>
    STATUS CLEAN                        or  STATUS DIRTY <count>

`STATUS` counts the lines of `git status --porcelain`, untracked files included. A detached `HEAD` is a branch mismatch.

### 5.3 install

Refuses, with the lines of `check` in INSTALL.txt and nothing written, unless all three hold. Then it prepares every change before writing any:

- each entry of `tests` and `data` is copied byte for byte to its `install_to`: line `TEST <path>` or `DATA <path>`;
- each edit is applied to the target's blob at the base under V10: line `EDIT OK <target>` once per target; a target absent at the base is `EDIT MISSING <target>`, an `old` text found `<k>` times other than once is `EDIT OLD_COUNT=<k> <target>`.

When any edit fails, nothing is written and the exit is 1. The runner never commits.

### 5.4 red (reserved)

The step name `RED` and the capture RED.txt are reserved for the step that proves the acceptance tests red at the base in a disposable clone. That step is not in this runner. Until it exists, the red at the base is run by hand as one command that runs every acceptance test file together, and its capture, written in the form of section 5.1 as RED.txt in `--out`, is taken into the receipt (section 5.7). A red is valid only when every acceptance test file is collected and every test case in it fails (pitfall C14: a test that cannot be collected at the base proves nothing). This red is not a first-red claim of the implementer: it shows, at the base and repeatably, that no acceptance test passes without the ticket's change.

### 5.5 run

Runs the cells whose `group` is `--group`, in manifest order, and prints one step line per cell. A group that names no cell is exit 3. Cells with `cwd` `base_clone` run in one clone `<scratch>/<run-id>-base` of the worktree's repository (no hard links, `core.autocrlf=false`) with the base checked out; the clone is removed before the command returns. A `<run-id>-` entry already present in the scratch directory is a tool fault (exit 2) and no cell runs. A cell that misses its `expect_exit` does not stop the later cells; the exit is 1 when any cell missed it.

The host full-suite lock is a rule of the runner. Its directory is `<lock-root>/jas-fullsuite.lock`, where `<lock-root>` is `--lock-root`, which every seat on one host sets to the same directory. A cell with `host_lock` true:

1. takes the lock by creating that directory, and writes the owner file owner.txt in it, whose first line is the run id;
2. finds a lock stale when owner.txt, or the directory when it holds no owner.txt, was last modified more than 2700 seconds (45 minutes) ago; it renames a stale lock to a unique name beside it and reads owner.txt there: when its first line and modification time are those it found stale, it removes the directory; otherwise it renames the directory back to the lock path, or leaves it under the unique name when that path has been taken again; then it tries again;
3. waits, checking once a second, for at most `--lock-wait` seconds (default 3600) for a lock that is not stale; when the time runs out it prints `<ID> lock=timeout capture=-`, runs no later cell, and exits 2; a creation, rename or removal that fails because another process holds or has just changed the lock is tried again at the next check and is not a tool fault (pitfall B2);
4. releases the lock after the cell only when owner.txt still names its run id, by renaming the directory to a unique name and removing it.

### 5.6 verify

Judges a candidate commit; it reads the leaf, the base and the candidate from the worktree's repository and the bundle files from disk. VERIFY.txt holds:

- for each entry of `git diff --raw -z --no-renames <base> <candidate>`: `BOUNDARY <verdict> <A|M|D> <path>`, where a type change counts as `M`, the entry mode judged is the candidate's for `A` and `M` and the base's for `D`, the verdict is `OK` or one of the gate's refusals (below), and the boundary is the leaf's `johnny-boundary` block at the base;
- for each entry of `tests` and `data`: `INSTALLED OK <install_to>` when the candidate's blob equals the bundle file byte for byte, else `INSTALLED DIFFERS` or `INSTALLED MISSING`;
- for each edit target: `EDIT OK <target>` when applying its edits to the base blob gives the candidate's blob byte for byte, else `EDIT DIFFERS`, `EDIT MISSING` or `EDIT OLD_COUNT=<k>`.

A leaf absent at the base is `BOUNDARY TICKET_UNREADABLE <leaf>`. The exit is 0 when every line is `OK`. `verify` does not ask whether the candidate descends from the base; the integration gate judges from the merge base.

### 5.7 receipt

Builds `<out>/RETURN.md` in the receipt grammar of evidence_gate.py. Its run cells are, in this order, each step capture that exists in `--out` among `CHECK`, `INSTALL` and `RED`, then every cell of the manifest, then each `--extra-cell` in the order given (a cell run by hand, such as the read-back of a CI run, whose capture is `<out>/<ID>.txt` and whose id obeys V5 and differs from every manifest cell), then `VERIFY` when its capture exists. Each run cell is a section `## <ID>` whose first line is `cell: <ID>`, then `candidate:` (the `--candidate`), `tool_digest:` with one `- <path>=<sha256 of the blob at the candidate>` line per `--tool`, `capture:` (the file name), `exit:` (the capture's `exit=<n>` lines, in order, joined by `,`), and the capture in a four-backtick fence. `--statement` adds, before the run cells, a section `## STATEMENT` whose first line is `cell: STATEMENT`, followed by the file's lines.

The receipt is not written, RECEIPT.txt names each problem and the exit is 1, when a manifest cell or an extra cell has no capture (`CELL_NOT_RUN <id>`), an extra cell's id breaks V5 or repeats a cell (`EXTRA_CELL_INVALID <id>`), a capture holds no `exit=<n>` line, a CR byte, invalid UTF-8 or a line that is four backticks once leading and trailing white space is removed (`CAPTURE_INVALID <id>`), a `--tool` is not a blob at the candidate (`TOOL_MISSING <path>`), or a statement line starts with `## `, is a fence or is a `cell:`, `candidate:`, `capture:` or `exit:` field (`STATEMENT_INVALID <line number>`, the file's lines counted from 1). On success the step line is `RECEIPT exit=0 capture=<out>/RETURN.md`.

A built receipt passes the frozen ticket 48 checker as well when the tools named are its three scripts and the manifest has exactly one cell with the id `F1`.

### 5.8 boundary

    CHANGE = <A|M|D>:<six-digit git mode>:<repository path>

The path of a change is everything after its second colon; it may be empty or hold any character, and it is judged, not refused. Reads the leaf's `johnny-boundary` block, the first one the gate would find (its opening may start anywhere in a line and is followed directly by a line break; it ends at the next three backticks), and judges each change by the rules of the boundary gate that the ticket template states, printing `<verdict> <letter> <path>` per change. The verdicts are `OK`, `PATH_NOT_REPOSITORY_RELATIVE`, `REDIRECTION_ENTRY_NOT_ADMISSIBLE`, `PATH_FORBIDDEN`, `MODIFICATION_OUTSIDE_BOUNDARY`, `CREATION_NOT_AUTHORIZED` and `DELETION_NOT_AUTHORIZED`. A leaf without a block prints only `BOUNDARY_UNDECLARED`, a block that does not parse prints only `BOUNDARY_UNPARSABLE <reason>`; both exit 1. The exit is 0 when every change is `OK`. A malformed change or an unreadable leaf is exit 3.

## 6. Not in schema 1

The red step at the base (section 5.4), mutation patches and their runner step, the plain-language read-back and its confirmation record, the ownership block and the ownership map, and skipping a cell by its input digest.
