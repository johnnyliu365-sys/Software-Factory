# Ticket ownership

A change goes to the ticket that owns the feature; a new ticket number is for a feature no ticket owns. Each ticket leaf says what it owns in two places: the paths are its `johnny-boundary` block, and the feature names are its `johnny-ownership` block. A program builds the map from feature to owning ticket out of the leaves, and a gate refuses a new or revised leaf that does not name, with a reason, every ticket it overlaps.

One script does this: ticket_ownership.py, beside spec_bundle_runner.py. It is Python 3.11 with the standard library only. It reads a `johnny-boundary` block by importing the reading of spec_bundle_runner.py from its own folder, so the boundary grammar keeps one home, the boundary gate, whose copy in the runner a parity test holds equal to it. Exit codes are those of every gate script: `0` pass, `1` red, `2` tool fault, `3` usage error.

## 1. Ticket leaves

A ticket leaf is a file whose path starts with the segments `modules` and `tickets`, has at least one more directory segment below them, ends in .md, and whose last segment is not README.md (case kept). So the template and the pitfall register at the top of the ticket tree, and the README index of each feature, are not leaves.

A leaf is read only when its git mode is `100644` or `100755`. Its bytes are decoded as UTF-8, each undecodable byte replaced, as the boundary gate does.

- **At a commit** (the gate): the entries that `git ls-tree -r -z --full-tree <commit> -- modules/tickets` lists.
- **In the work tree** (map and lookup): the entries that `git ls-files -z -s -- modules/tickets` lists (the index, so a new leaf is added to the index first), with the bytes of the file in the work tree.

## 2. The ownership block

    ```johnny-ownership
    feature = <feature name>
    ```

The block is the first one whose opening is three backticks and `johnny-ownership` followed directly by a line break (`\n` or `\r\n`); it may start anywhere in a line, and it ends at the next three backticks. So a `johnny-ownership-lookup` block is never read as this block.

Each line of the body is stripped of white space at both ends; a blank line and a line that starts with `#` are skipped. Every other line is `feature = <name>`: it holds `=`, and the key, stripped, is `feature`. The block is unreadable when a line has no `=`, a key is not `feature`, a name is blank, a name is blank after normalisation, two names have the same normal form, or there is no name.

A feature name is compared in its normal form: Unicode NFKC, then case-folded, then every run of characters that are not letters or digits (Python `str.isalnum`) is replaced by one `-`, and a `-` at either end is removed. So `Alpha Parser`, `alpha-parser`, `ALPHA  _  parser` and full-width `ＡＬＰＨＡ　Ｐａｒｓｅｒ` are one feature, `alpha-parser`.

## 3. The ownership-lookup block and the candidates

    ```johnny-ownership-lookup
    candidate = <leaf path> | <why that ticket does not own this work>
    ```

The block is found as in section 2, with the name `johnny-ownership-lookup`. Lines are stripped and skipped as in section 2. Every other line holds `=`, and its key, stripped, is `candidate`. The value is cut at its first `|`: before it is the leaf path, stripped, and after it is the reason, stripped. A value without `|` has an empty reason. The block is unreadable when a line has no `=`, a key is not `candidate`, a leaf path is empty, or a leaf path is given twice. A block with no candidate line says that there are no candidates.

**The candidates of a leaf L** are computed, never written from memory. They are the other ticket leaves T of the tree being compared with (section 6), in path order, for which one of these holds:

1. T's `johnny-ownership` block is readable and T and L have a feature of the same normal form; or
2. T's `johnny-boundary` block is readable, and an entry of T's `modify`, `create` or `delete` overlaps an entry of L's `modify`, `create` or `delete`.

A `forbid` entry is never ownership. A leaf whose `johnny-boundary` block is absent or unreadable is never a candidate by path.

**Two entries overlap** when some path could match both. Each entry is cut into components as the boundary gate cuts it, a trailing slash becoming the recursive component `**`. Two component lists overlap when, read from the left: one list reaches `**` (it covers the rest, and nothing); or both lists end together; and not when only one list ends. Before that, each pair of components must be compatible. Two components are compatible when, both case-folded: neither holds a wildcard character (`*`, `?`, `[`) and they are equal; or exactly one holds a wildcard and the other matches it as a pattern of Python `fnmatch.fnmatchcase`, which never crosses a slash; or both hold a wildcard, which is taken as compatible. Case is ignored because two paths that differ only in case are one file on Windows; two wildcards are taken as compatible so that an overlap is listed rather than missed.

L names every candidate on its own line, with a reason that is not blank. The gate refuses a candidate that is missing, a candidate without a reason, and a listed leaf that is not a candidate (a block written against an older set of tickets).

## 4. The map

The map is the file modules/tickets/ownership-map.json, built from the ticket leaves by `ticket_ownership.py map --write`. It is never edited by hand. It is the JSON text

    json.dumps(document, ensure_ascii=False, indent=2, sort_keys=True) + "\n"

encoded as UTF-8, where document is an object with three keys. Every list in it is sorted by code point (Python `sorted` on the strings), which is what path order means in this reference:

- `schema`: `1`;
- `tickets`: one object per ticket leaf, in path order, with the keys `leaf` (its path), `boundary` (`DECLARED`, `UNDECLARED` when it has no `johnny-boundary` block, or `UNPARSABLE`), `paths` (the entries of `modify`, `create` and `delete` as written, each once, sorted; empty unless `DECLARED`), `ownership` (`DECLARED`, `UNDECLARED` or `UNPARSABLE`, for the `johnny-ownership` block) and `features` (the normal forms, sorted; empty unless `DECLARED`);
- `features`: an object from each normal form to the sorted paths of the leaves that declare it. Two leaves that claim one feature are both listed; the map does not pick an owner.

A ticket written before this rule keeps its leaf as it is. Its paths come from its `johnny-boundary` block, and its features are empty until a revision of the leaf adds a `johnny-ownership` block.

**The map is held equal to the leaves.** `map --check`, and the gate at every run, build the map again and compare it with the file, after each CR LF of the file is turned into LF (a checkout may convert line ends). A difference is a stale map and is refused. Whoever commits a change of a leaf's `johnny-boundary` or `johnny-ownership` block, or adds or renames a leaf, runs `map --write` and commits the map in the same commit. A merge whose sides changed the leaves or the map is such a commit: when `map --check` fails in the merge, the map is rebuilt and committed in the merge. Because the gate checks the whole map at every run, a stale map stays red on every later push until it is rebuilt.

## 5. Reopening an INTEGRATED ticket

A change to a feature whose ticket is `INTEGRATED` reopens that ticket as a new closure revision, with its own initial review. It does not open a new ticket. The lookup of section 3 names the owner.

1. The control plane writes the next revision of the same leaf. Its Agent Context binding row names the next ticket revision, and its closure is a new closure revision. Writing the revision is a revision of the ticket, reviewed under the ticket's process tier.
2. The 狀態 row becomes

        `PLANNED`; reopened from `INTEGRATED` at `<integration commit>`; reason: <reason>

   where `<integration commit>` is the full id of the commit that integrated the previous revision, as its integration record names it, and `<reason>` is one sentence that names the change and the request it comes from. The reason is the revision's field for reopening. It stays on the row through the later states of this revision and is replaced at the next reopening.
3. The digest token: the reopened row carries no `dispatch=sha256:` token. The previous revision's token stays in the leaf's history and in that revision's review records. The dispatch of the new revision writes its own token between the state and the reopening note, and the row then holds exactly one: `` `IN_PROGRESS`; dispatch=sha256:<64 lower-case hex> (`<repository-relative path>`); reopened from `INTEGRATED` at `<integration commit>`; reason: <reason> ``.
4. The first code review of the new closure revision is its initial review, and the count of reviews starts again.
5. When the revision changes the leaf's `johnny-boundary` or `johnny-ownership` block, the leaf carries an ownership-lookup block computed for the revision, and the gate judges it as a revised leaf (section 6.3).
6. `INTEGRATED` to `PLANNED` by reopening is a state-row transition that this rule assigns to the control plane.

## 6. The script

    python ticket_ownership.py map    --repo DIR (--write | --check)
    python ticket_ownership.py lookup --repo DIR --leaf PATH
    python ticket_ownership.py gate   --repo DIR --base REV --candidate REV
    python ticket_ownership.py pre-push --repo DIR

`--repo` is the repository's work tree. Each option is given once and has a value; `--write` and `--check` take none.

A red line is `<CODE> <subject>: <detail>`. A subject is a repository path, with each character that is not printable written as its Python `unicode_escape` form, so a line is always one line.

### 6.1 map

`--write` builds the map from the work tree (section 1), writes it and prints `MAP WRITTEN <n>`, where `<n>` is the number of ticket leaves; exit 0. `--check` builds it the same way and prints `MAP OK <n>` (exit 0) when it equals the file, else `MAP_STALE modules/tickets/ownership-map.json: differs from the map built from the leaves` (exit 1). An absent map file is stale.

### 6.2 lookup

Judges the leaf `--leaf`, read from the work tree, against the other ticket leaves of the work tree (section 1). It first prints `CANDIDATE <leaf>` for each candidate, in path order, when the leaf's `johnny-boundary` block is readable and its `johnny-ownership` block is not unreadable (an absent ownership block gives no features). Then it prints the red lines that section 6.3 item 2 gives for this leaf (the map check of item 3 is not made), and last `LOOKUP PASS <n>`, where `<n>` is the number of candidates (exit 0), or `LOOKUP FAIL (<k>)`, where `<k>` is the number of red lines (exit 1). `--leaf` must be a ticket leaf path and a file in the work tree; otherwise it is a usage error.

### 6.3 gate

Judges the change from `--base` to `--candidate`. Each is resolved by `git rev-parse --verify` as a commit.

1. For each entry of `git diff --raw -z --no-renames --no-abbrev <base> <candidate>` whose path is a ticket leaf, in git's order:
   - a deletion: not judged. Whether a leaf may be deleted is the question of the boundary gate's `delete` entries. A rename is a deletion and an addition, and the addition is judged;
   - an addition, a modification or a type change whose mode at the candidate is not `100644` or `100755`: `LEAF_NOT_A_FILE <leaf>: mode <mode>`;
   - a modification where the first `johnny-boundary` block body is the same text at the base and at the candidate, or absent at both, and the first `johnny-ownership` block body is the same text at both, or absent at both: not judged;
   - any other addition, modification or type change: the leaf, read at the candidate, is judged against the ticket leaves at the base, other than its own path. The boundary of every other ticket is read at the base, never at the candidate, so a change cannot drop an owner by narrowing that owner's boundary in the same diff.
2. A judged leaf gives, in this order: `BOUNDARY_UNREADABLE <leaf>: UNDECLARED` or `: UNPARSABLE`; `OWNERSHIP_MISSING <leaf>: no johnny-ownership block` or `OWNERSHIP_UNPARSABLE <leaf>: <detail>`; `LOOKUP_MISSING <leaf>: no johnny-ownership-lookup block` or `LOOKUP_UNPARSABLE <leaf>: <detail>`. When it gives none of these, the candidates are computed (section 3), and it gives, for each candidate in path order, `CANDIDATE_MISSING <leaf>: <candidate>` when the block does not list it or `REASON_MISSING <leaf>: <candidate>` when its reason is empty, then, for each listed leaf in block order that is not a candidate, `CANDIDATE_EXTRA <leaf>: <listed>`.
3. Then the map at the candidate is compared with the map built from the ticket leaves at the candidate (section 4): `MAP_STALE modules/tickets/ownership-map.json: differs from the map built from the leaves at the candidate` when they differ or the file is absent.

The last line is `OWNERSHIP PASS` (exit 0) when there is no red line, else `OWNERSHIP FAIL (<n>)`, where `<n>` is the number of red lines (exit 1).

### 6.4 Faults and usage

Exit 2, with the reason on standard error, and no `OWNERSHIP`, `MAP`, `LOOKUP` or `PUSH` last line: git cannot be started; a git query fails, among them a work tree that is not in a git repository and a revision that names no commit; a blob or a file cannot be read; standard output cannot be written; the faults of section 6.5; any unexpected error. A fault is never reported as a red.

Exit 3, with nothing on standard output: no command or an unknown command; an option that is missing, unknown, given twice, without its value, or not of its command; an extra argument; `--repo` that is not a directory; a `--leaf` that is not a ticket leaf path or not a file.

### 6.5 pre-push

Judges the refs of one push, from the lines that git writes to the standard input of a pre-push hook. `--repo` is the only option.

Standard input is read whole, as bytes, and decoded as UTF-8, each undecodable byte replaced. It is cut at each LF; a last piece that is empty is dropped, and one CR at the end of a line is removed. Each line is four fields separated by single spaces, `<local ref> <local oid> <remote ref> <remote oid>`, none of them empty, where each oid is 40 or 64 lower-case hex digits and both have the same length. An oid of zeros only names no commit.

Each line, in input order, gives:

1. when its remote ref does not start with refs/heads/ (the whole segment, so refs/heads-old/x is not a branch): `SKIP <remote ref>: not a branch`;
2. else, when its local oid is zeros (a deletion): `SKIP <remote ref>: deletion`;
3. else, when its remote oid is zeros (a new branch), its commit has no parent, and `git ls-tree <candidate> -- modules/tickets` lists nothing: `SKIP <remote ref>: no ticket tree`. A tree without that entry holds no ticket leaf and no map, so there is no ownership question; a release's publication branch is such a commit;
4. else the line is judged. The candidate is the local oid. The base is the remote oid, or, when the remote oid is zeros (a new branch), the first parent of the candidate: the rule of the CI step (section 7). So a new branch is judged on its last commit only: a leaf that an earlier commit of the new branch adds is not judged at that push. It is judged when the branch moves a branch that the remote already holds, the shared branch among them, because the base is then the remote oid and the whole range from it is judged. It prints `REF <remote ref> <base> <candidate>`, then every line that `gate` (section 6.3) prints for that base and candidate, its last line `OWNERSHIP PASS` or `OWNERSHIP FAIL (<n>)` included.

A ref is written as a subject is (section 6). The last line is `PUSH PASS <n>`, where `<n>` is the number of judged lines (exit 0), or `PUSH FAIL (<k>)`, where `<k>` is the number of judged lines whose gate printed `OWNERSHIP FAIL` (exit 1). Empty input gives the one line `PUSH PASS 0`.

Nothing is written to standard output before every line is judged. These are faults (exit 2, the reason on standard error, nothing on standard output): a line that is not of the form above, an empty line among them; a base or a candidate that is not a commit of the repository, among them a remote oid that this clone has not fetched (fetch, then push again); a new branch whose commit has no parent and whose tree has an entry under modules/tickets; and every fault of section 6.4. A fault refuses the push; it is never a red or a pass.

## 7. Where the gate runs

Before a ticket is opened is the right time to look, but no program sees that moment, and a hook before a write is bound to one tool. So the gate is bound to events that happen whichever way the files were written. It runs at three points, the same gate at each. No check runs at commit: the last local event before a shared branch moves is the push, so the machine's check is bound there.

- **On the machine, at push.** The repository carries a git pre-push hook: the file pre-push in the folder .githooks at the top of the repository, a POSIX shell script. It finds a Python 3.11 or later, trying python3, then python, then py -3, and taking the first that runs and reports such a version (on Windows a python3 can exist and fail). It runs `pre-push` (section 6.5) with git's lines and exits with its exit, so git refuses the push unless the exit is 0. When it finds no Python, it writes one line on standard error and the push is refused. The hook is active in a clone only after `git config core.hooksPath .githooks` has been run there once. The setting is shared by every linked worktree of that clone (`git worktree add`). git runs the hook file of the worktree it pushes from, and that hook runs the worktree's own copy of the script. A worktree whose branch does not hold .githooks/pre-push runs no hook: its push is not checked on the machine, and nothing says so. `git push --no-verify` skips it. So it stops a red before the shared branch moves, where it is set and not skipped.
- **On the remote, at push.** The CI workflow runs `gate` on every push and pull request, before the tests, from the pull request's base, else from the commit the push moved the branch from, else, for a new branch, from the first parent of `HEAD`. A red fails the job, and so does a fault. One fault is a push that rewrote the branch: the commit it moved from is not fetched by the checkout when no branch or tag of the remote still holds it. The next push to that branch is judged from the rewritten commit. The remote runs it whatever the machine did, so this is the check that no session can skip; it judges a push after the branch has moved. The skip of a new branch without a ticket tree (section 6.5) belongs to `pre-push` only: the CI step fails on a commit that has no parent, and a branch whose tree holds no workflow file, such as a publication branch, starts no run.
- **At integration.** The same command runs on the change that integration brings: in a repository that integrates by pushing the integration branch, it is the CI run of that push; in a project that integrates with integrate.py, the gate is one of the checks its `invariant_command` runs in the integration clone, with `--base HEAD^1 --candidate HEAD`, because the merged commit is checked out there with the integration tip as its first parent.

## 8. Not here

The settled-decision list of the map and a ticket's citation of the decisions it rests on; the change-record field and the read-back line of a lookup made when a request comes in; the guard inventory; several requirement lines, the product map and the ticket-first push to a shared branch.
