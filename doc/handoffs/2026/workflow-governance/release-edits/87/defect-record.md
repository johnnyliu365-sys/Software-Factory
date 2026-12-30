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

`--records` is a directory. Every entry below it, at any depth, whose name ends in .json and that is a file is a record; no other file is read. A folder that cannot be listed, `--records` itself or one below it, is a record that cannot be read (section 7). The records are judged as `check` judges them, `ID_REPEATED` included, in code-point order of their paths below the directory, written with forward slashes; a record is named by that path.

`--repo` is the work tree of a git repository. Its integrated tickets are the ticket leaves of `git ls-files -z -s -- modules/tickets` whose mode is `100644` or `100755` (the leaves of ticket-ownership.md section 1), read from the work tree as UTF-8 with each undecodable byte replaced, whose 狀態 row says `INTEGRATED`: the first table row whose first cell is exactly `狀態` has a second cell that, with the white space at both ends removed, starts with `` `INTEGRATED` ``. git is run without the variables of the caller's environment whose names start with `GIT_`, so that `--repo` alone chooses the repository.

It prints, on standard output, in this order:

    GATE <gate> records=<n>              one line per gate, in the order of the table
    KIND <kind> records=<n>              one line per kind, in the order of the list
    REPEAT <gate> <kind> records=<n>     one line per gate and kind that two or more records share
    TOTAL records=<n> integrated=<t> per_integrated=<r>
    <one line per red>

Only the records without a red are counted. `REPEAT` lines stand in the order of the gates, then of the kinds; a gate that missed the same kind twice is the one to strengthen. `<t>` is the number of integrated tickets and `<r>` is `<n>` divided by `<t>`, written with three decimals (Python's `format(n / t, ".3f")`), or `none` when `<t>` is `0`. The red lines are those of section 3, without the last line of `check`.

A directory without a record gives every count `0`, no `REPEAT` line, and exit 0.

## 7. Faults and usage

Exit 2, with the reason on standard error as one line `input fault: <reason>`: a record that cannot be read; a git query that fails, among them a `--repo` that is not in a git repository; a `--repo` that is in a git repository but is not the top of its work tree, with the line `input fault: --repo is not the top of its work tree`; a leaf that cannot be read; and any unexpected error. A fault is never a red and never a pass. `check` judges every other record and, when it found no red, ends with `RECORDS FAULT (<f>)`, where `<f>` is the number of faults; a red before or after a fault still exits 1. `count` with a git fault, a `--repo` that is not the top of its work tree or a leaf that cannot be read prints nothing on standard output; with a record that cannot be read it prints its lines and exits 2 when it found no red.

Exit 3, with a line that starts with `usage:` on standard error and nothing on standard output: no command or an unknown command; `check` without a record, or with an argument that starts with `-` or is blank; `count` with an option that is missing, unknown, given twice or without its value, an extra argument, or a `--records` or `--repo` that is not a directory.

## 8. Not here

- A key of the spec bundle by which the ticket that fixes a defect names its record, and the lint's refusal of such a bundle that has no acceptance case failing at the base: they change the bundle format and its lint, spec-bundle.md and spec_bundle_lint.py.
- The floor of requirement theme T23 and its tools.
- A check that the review request or the review section holds the lines of section 5.
