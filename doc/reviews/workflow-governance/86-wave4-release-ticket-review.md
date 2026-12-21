# Ticket 86 — rule-only review before dispatch

Ticket: `modules/tickets/workflow-governance/86-wave4-release.md`, with its bundle `doc/handoffs/2026/workflow-governance/bundle/86-1/`. Process tier: strict. A rule-only review is outside the `CodeReview.md` §5 count. Under the strict tier, the next revision applies the reviewer's exact fixes, and there is no third round (L-19).

## Revision01: the draft and bundle `86-1` (2026-12-20)

Ticket 86 is the release that the owner decided on 2026-12-20 (`REQ-20261120-044`, order item 0ab (2), "2A"): what wave 4 has built is released as a new version once ticket 85 is integrated. It was drafted while ticket 85 was being implemented (order item 0ad (2)), against the files that bundle `85-1` fixes; the leaf says what must hold at its dispatch (ticket 85 `INTEGRATED`, its files at their paths).

A ticket-drafting seat (run `D86-1`, profile `ticket-review`, effort `high`) wrote revision01 of the leaf and bundle `86-1` from a brief of the control plane (`.worktrees/86-draft-out/D86-1_BRIEF.md`, not tracked). The control plane copied the 51 drafted files in unchanged: the leaf, the manifest (sha256 `a09900848a905c3296880f2a36ceb495f2155c2078b0b46378fd867048a6b6c7`, `base` and `branch` still `<AT_DISPATCH>`; 17 cells, 22 edits, 12 mutations, 6 sentences, 7 not-built entries), one acceptance test file with a sample bundle of four files, and the old and new text of each of the 22 edits. The leaf's 狀態 is `PLANNED`. Before the seat was started the control plane looked up the provider's current models (order item 0x, 2026-12-20): no newer model in the seat's tier, no change proposed.

### What the control plane checked of the draft

The 51 files hold no CR byte and end in a line break, and none stood in the checkout before. Each of the four entries of `owner_words` names a row that occurs once as a first cell in the requirement file, and its quotation occurs in that row. The digest of each `tests` entry is that of its file. The seat's scratch directory is empty. The control plane did not run the acceptance tests or the red rule and did not read the 22 edits; the rule-only review does.

### What the drafting seat reports

- One new ticket, 86, version 0.6.0 by semantic-version order (`doc/runbooks/release.md`). Eight files move from `unreleased/` and its README is deleted; 22 exact edits follow the carried rows, with two needs that no carried row foresaw (the payload scan refused two path tokens of `spec-bundle.md`; the gate-contract test requires the scripts README to name and count every script).
- With the moves and edits applied in a scratch clone, the moved lint passes the six frozen bundles, ticket 83's tests gave `356 passed, 1 skipped` and ticket 84's `151 passed`; the generator built the same publication commit twice and `--verify-only` passed. The base runner's `red` on the six acceptance cases: `6 failed`, `RED VALID`. `lookup` prints `LOOKUP PASS 49`; `map --write` prints `MAP WRITTEN 280`.
- The proof of the installed version: the test extracts the commit that the marketplace pins into a new directory and runs the lint, `show`, `record`, the runner's `check` and the ownership lookup there on a sample bundle. Ticket 85's script did not exist when the seat ran, so `show` and `record` ran against a stub; they are not proved until ticket 85 is integrated.
- In a clone without the publication anchor, as CI sees it before the owner's push, seven tests fail, as four did before the 0.5.0 anchor was pushed; the bundle adds fourteen registered rows that are removed after the push.
- These are the seat's statements; the rule-only review repeats what it needs.

### What rests on the brief and not on the owner's words

"A move changes paths only"; the third not-built entry; "the smallest release a user can install and use"; that the pushes are the owner's commands after the integration (also the precedent of ticket 71).

### Questions the drafting seat leaves for the owner

Nine, put to the owner in one round before the rule-only review (order item 0ad (2)): the version number; how much of ticket 77's install lifecycle is repeated; where a release note for users stands; the roadmap line of the README; whether the publication repository's default branch moves; pushes by hand with a dry run or by a script that does not exist yet; fourteen registered CI rows until the anchor push; what a project gets to start with (the published template has no ownership blocks, no hook file and no CI step); and how a project's agents find the new references (the process index of `AGENTS.md` and the router of `Workflow.md` have no row for them).

### The owner's answers (2026-12-21)

The owner answered the nine questions in one message, "票86按建議" (`REQ-20261120-044`, order item 0ae, with each question as asked and the control plane's reading): 1A the version is 0.6.0; 2B before any push the control plane installs the new version once from a marketplace on this host and runs the whole chain from the installed place; 3C `README.md` gains a section on what is new and how a project starts; 4 the roadmap line as drafted; 5A the publication repository's default branch stays at 0.5.0; 6A the pushes are commands by hand, each shown with its dry run; 7A the fourteen registered rows stand until the anchor push; 8A what a project needs and this version does not ship is listed as steps by hand; 9B the ticket adds the index rows by which an agent in a project finds the new references. Answers 2B, 3C, 8A and 9B change the draft. Ticket 85 was integrated on 2026-12-20 at `a1ea35d91a492a15b0a84ddbc949b192bfca9bb1`, so the probes that revision01 ran against a stub can be run with the real script.

## Revision02: the answers and the new base (2026-12-21)

A new ticket-drafting seat (run `D86-2`, profile `ticket-review`, effort `high`) revised the leaf and bundle `86-1` at `cp/wave3` `cdb30b0469a99430650bd7d5e43f64d5c7f5a8b5`, from a brief of the control plane (`.worktrees/86-draft2-out/D86-2_BRIEF.md`, not tracked). Before the seat was started the control plane looked up the provider's current models (order item 0x, 2026-12-21): no newer model in the seat's tier, no change proposed. The control plane copied the 65 files in unchanged: the leaf (revision02), the manifest (sha256 `c8e428cf153847c64e7c57b45d51ab13d160ab94881b17ff5c143e2d09c12d92`, `ticket.revision` 2, `base` and `branch` still `<AT_DISPATCH>`; 17 cells, 29 edits, 16 mutations, 9 sentences, 9 not-built entries, 5 owner_words), the acceptance test file (9 cases), 14 new edit files, and 47 bundle files that are byte for byte revision01's.

### What the control plane checked of revision02

The 65 files hold no CR byte and end in a line break; three differ from revision01 (the leaf, the manifest, the acceptance test file), fourteen are new and none was removed. Each of the five entries of `owner_words` names a row that occurs once as a first cell in the requirement file, and its quotation occurs in that row; the fifth is the answer "票86按建議". The digest of each `tests` entry is that of its file. The seat's scratch directory is empty and the checkout was clean when it returned. The control plane did not run the acceptance tests or the red rule and did not read the 29 edits; the rule-only review does.

### What the drafting seat reports

- **2B, the install before any push.** It is a step of the control plane in the 正式環境移植 SOP, after integration and before the tag check, not a cell of the implementing seat. It follows how ticket 77 isolated its installs (`ci/acceptance/lifecycle.py`): a new configuration directory, an allow-list of inherited variables, the home directories pointed into the run directory. It archives the pinned commit, writes a marketplace file with a local source, adds the marketplace and installs with the host CLI in that isolated configuration, reads the installed place from the host's own record, and runs the acceptance test with a new variable `WAVE4_RELEASE_INSTALLED` that makes the package cases run from that copy (only if it holds every pinned file byte for byte and nothing else). It compares the digest of the owner's own installation record before and after. Any command that does not print what the step names stops the release before a push is shown to the owner. The seat ran no install, as its brief required; it probed the archive, the marketplace file, the isolated environment and the test with the variable (`9 passed`; `3 failed` with one changed byte). Unproved before the pushes, and said so in the leaf: the shipped source and the `marketplace` branch (the smoke install after the pushes), the upgrade from 0.5.0, the other host CLI, a session that loads the plugin.
- **3C and 8A, the README section.** A new section 9, "0.6.0 新增什麼、怎麼開始用", before the roadmap (which becomes 10; authors 11), as exact edits, with one more exact edit in `tests/test_plugin_payload_boundary.py`, which counts the sections. It lists as steps by hand: the two ownership blocks of a ticket, the pre-push hook with `core.hooksPath`, the CI gate step, and the project's own copy of `ticket_ownership.py` with `spec_bundle_runner.py` beside it. A new case checks its place, that every path it names is a published file, that the cited sections exist, that the hook and the CI file are not in the payload, and that the published template lacks the blocks. What each item does is prose only.
- **9B, the index rows.** Two rows in the 流程索引 of `AGENTS.md` (a bundle row linking three references and an ownership row linking `ticket-ownership.md`), above the SPEC and ticket row. `AGENTS.md` moves from `forbid` to `modify` in the boundary; `tests/test_entry_read_only_lookup.py`, which pins the whole table, gets three exact edits. `Workflow.md` stays forbidden: a router row would be a routing rule. A new case checks that the rows stand in the table, that every link is a published file and that all four references are reached.
- **Probes at the new base with the real script:** the lint on the bundle with base and branch filled in a scratch copy, and on the six frozen bundles, `LINT PASS`; the base runner's `red`, `9 failed`, `RED VALID`; with the moves and edits applied, the acceptance tests `9 passed`, P1 `528 passed, 1 skipped`, P2 (the 21 files of tickets 83 to 85) `591 passed, 1 skipped`, `mypy --strict` clean; the generator twice the same publication commit and `--verify-only` passed; the payload scan passes; M13 to M16 applied by hand each turned its case red; `lookup` prints `LOOKUP PASS 50` (ticket 79 is new among the candidates), `MAP WRITTEN 280`, `OWNERSHIP PASS`. In a clone without the anchor exactly the seven registered tests fail, so the fourteen rows stand as answered (7A).
- These are the seat's statements; the rule-only review repeats what it needs.

### Choices of the drafting seat where no rule decided, shown to the owner with the read-back

1. "裝一次" is read as one host CLI, the one the control plane runs in; the other host is left to the smoke install after the pushes.
2. The marketplace entry of the trial install is written from the development marketplace file with a local source.
3. A marker folder that the host writes into an installed copy is allowed when the installed copy is compared with the pin.
4. The README and index cases judge what is published by the payload declaration and not by the pinned commit, so that they pass in CI before the anchor is pushed.
5. The index rows stand in `AGENTS.md` only.

### What rests on the brief and not on the owner's words

The content of the README section follows the sample release note that the control plane showed the owner with the nine questions; the requirement row says that a sample was shown and does not quote it. "約 1 小時" is the option's text, and that "我" is the control plane is the control plane's reading in the row.

### One finding beyond the brief, shown to the owner with the read-back

No published file states the grammar of the `johnny-boundary` block: it stands only in the development `modules/tickets/TEMPLATE.md`, and the lookup and the gate in a project need the block. The seat recorded it as a not-built entry and in decision 13, as part of the template block that answer 8A leaves for later. Publishing the grammar in this ticket would change the README section and add a published file, which are bytes the tests pin.

## Rule-only review of revision02 (2026-12-21)

A new agent with the `ticket-review` profile (run `RR86-1`, effort `high`) reviewed revision02 and bundle `86-1` at commit `8c28141b8dc3525547dc763b3ce6abe5e32480b3`, from a brief of the control plane (`.worktrees/86-rr-out/RR86-1_BRIEF.md`, not tracked). Before the seat was started the control plane looked up the provider's current models (order item 0x, 2026-12-21): no newer model in the seat's tier, no change proposed. The section below is the seat's `SECTION.md` (`.worktrees/86-rr-out/`, not tracked), copied unchanged. Its captures and scripts stay beside it and are not tracked.

## Revision02 (commit `8c28141b`), independent `ticket-review` seat

Run id `RR86-1`, profile `ticket-review`, effort `high`.

**verdict: CHANGES_REQUESTED**

The release itself is right: the moves, the edits, the version, the proof from the pinned commit and the gate across the move all hold when I run them. What fails is mostly the control plane's SOP after integration. As written it would stop the release halfway through (S86R2-01), it can report a proof that was never run (S86R2-02), and it has three more command defects. Five smaller fixes go to the bundle's texts and one to its P2 cell.

### What I found correct

- **Owner words.** Each of the five `owner_words` entries names a row that is the first cell of exactly one table row, and its quote occurs in that row (rows 219 to 222 of the requirement file). Every owner quotation of the leaf is in the requirement file. Each "answer NX" of the leaf matches the option text in the row of order item 0ae, and the roadmap line equals the draft of question 4 word for word. (Script `RR86-1_a1_owner_words.py`.)
- **Template.** The header rows appear in the template's order, with no field invented. The state row is `PLANNED` with no token.
- **Boundary.** `read_boundary` gives `DECLARED`. `evaluate_change` from the base admits all 44 changes of the applied diff, the 8 renames each counted as a delete and a create. It refuses these, each with `PATH_FORBIDDEN`: `Workflow.md`, the leaves of tickets 83 to 85, a frozen bundle, bundle `86-1`, `ownership-map.json`, `library/`, `ci/acceptance/`, the changelog, and the test files of tickets 83 to 85. It refuses `test_wave4_release.py` modified and a new sample file, as outside the boundary. Lookup gives 50 candidates, `LOOKUP PASS 50`. `map --check` gives `MAP OK 280`. The moved gate gives `OWNERSHIP PASS` from the base to the candidate.
- **Bundle form.** With `base` and `branch` filled, the base lint gives `LINT PASS`. With a probe leaf that carries the `dispatch=sha256:` token it also gives `LINT PASS`. All schema-3 keys are present with the right types. The 9 sentences match the 9 cases, with none twice. All 18 texts meet V13. The 16 mutations each name a case that exists, and the 5 test digests are correct.
- **The 29 edits.** Each old text occurs exactly once at the base, with the earlier edits of the same target applied. Each new text differs from its old text. No edit file holds a CR, and every target still ends in a line break. The codereview and specification-ticketing edits give the same result as the kept edits of ticket 84. Rule-bearing files:
  - `AGENTS.md`: two index rows that point to references and add no rule.
  - `CodeReview.md` §4 item 5 and the records paragraph of `specification-ticketing.md`: these change what the rule says, by the kept edit of ticket 84 that the carried row gives to the release.
  - `TEMPLATE.md`: the paths change, and the "Until then" clause of the Reopening paragraph is removed, which that clause itself says happens at this release.
- **D1.** In the applied clone, D1 prints exactly the leaf's 36 lines. The 8 moves are `R100`, and the hook stays `100755`. `git ls-files unreleased` is empty. `git grep unreleased` outside the history paths hits only these, all history that stays: `ownership-map.json`, the index row of ticket 86, the test names in the new registered rows, and the test file itself.
- **RED0.** The base runner's `red` prints `9 tests collected`, `9 failed`, `RED VALID`. Each case fails because the release is not there. `mypy --strict` reports no issues in the 10 files of T1. The test file has no `Any`, no `cast`, no `type: ignore`, no sleep and no time limit.
- **The applied clone.**
  - Generator: `publication commit 7468f9028960de2d05747f618a87a8deabe63b7c`. A second run (G1) gives the same commit and `repinned 7468f902… -> 7468f902…`.
  - V1 prints `verified 7468f902…`, and V0 prints `e08e82d3…`.
  - Acceptance tests: `9 passed`. P1: `528 passed, 1 skipped`.
  - P2: the cell as written gives `575 passed, 1 skipped`, and the file it omits gives `16 passed` (S86R2-05).
  - K1 to K6 each print `LINT PASS`, and the payload scan passes.
- **CI before the anchor.** I made a `--single-branch` clone over `file://` that has no object of the pin, and ran the pin-reading test files there (P1, plus the lifecycle, antigravity, cache-closure and publication-closure tests). Exactly the seven registered tests fail. Nothing is missing and no registered test passes.
- **The gate across the move.** A push to a bare repository prints `OWNERSHIP PASS` and `PUSH PASS 1`. A commit that holds the moves without the hook edit is refused: Python cannot open the old path, and the push fails closed. The CI command line run from the root prints `OWNERSHIP PASS`.
- **Mutations.** I applied M01, M02, M05, M06, M08, M09, M11, M13, M14, M15 and M16 by hand. Each named case fails with the defect its change makes. No correct release could avoid any of the 16 reds, because each pins a value of the leaf: a path, a version, the pin, a section or a row.
- **Installed copy.** With `WAVE4_RELEASE_INSTALLED` naming an extracted copy that has an `.in_use/` folder: `9 passed`. With an extra top-level file `.in_usex`: `3 failed`. The marker is matched as a whole first segment, and the scripts run with `-I -B`, so anything under `.in_use/` cannot reach the chain. No `__pycache__` was written into the copy.
- **SOP step 2, run up to the isolated `--version` in my scratch directory.** The archive, `MARKETPLACE WRITTEN` and `2.1.332 (Claude Code)` all came out. Nothing was written to the new configuration or home directory, and the owner's record was unchanged. The `iso` allow-list equals ticket 77's (`ci/acceptance/README.md`, "Isolation").
- **The release pushes through the hook (dry run).** The anchor push gives `SKIP …: no ticket tree`, and the tag push gives `SKIP …: not a branch`.
- **Scope and authority.**
  - The scripts README sections cover every item of the carried row of ticket 83 and state nothing the references do not.
  - The `ticket_ownership.py` section is the seat's own addition. I keep it, because every other script has a section and it adds nothing beyond `ticket-ownership.md`.
  - The tokens `/` and `//` are required by the failing payload scan.
  - The rows go in `AGENTS.md` only, which answer 9B decides. Not-built entry 9 tells the owner what that leaves out.
  - Decomposition gives `READY_LOW_MODEL` (one closure). The runbook's selection rule 2 gives `implementation-standard` with `ticket-review`.

### Findings

| id | severity | drift | location | finding |
| --- | --- | --- | --- | --- |
| S86R2-01 | high | (b) | leaf, SOP step 4 | The marketplace push is refused by this checkout's own pre-push hook (`core.hooksPath=.githooks`): `MAP_STALE`, `PUSH FAIL (1)`. This is the documented behaviour of `ticket-ownership.md` 6.5 item 4. Because the tag is pushed first, the release stops half published. |
| S86R2-02 | high | (b) | leaf, SOP step 2 | `$py` is never set. No failure stops the block. An empty `inst` makes the test extract the pin and print `9 passed`, a proof that never used the install (measured). `inst` is never printed. Nothing checks that the CLI reads only `$R/config` before it writes. |
| S86R2-03 | medium | (b) | leaf, SOP step 4 | `printf` holds a literal tab and line break. A tab turned into spaces gives `fatal: input format error` (measured), and the line at column 0 breaks the list's fenced block. |
| S86R2-04 | medium | (b) | leaf, SOP step 6 | The pushes of the development `main` and tag `v0.6.0` have no dry run, which answer 6A and the carried row ask for. |
| S86R2-05 | medium | (b) | manifest, cell P2 | `tests/test_spec_bundle_readback_unit.py` is missing. The leaf says 21 files and `591 passed`, but the cell has 20 files (575 + 16 measured). |
| S86R2-06 | medium | (a) | leaf, decisions 11 and 12 | "V1 at the base prints `verified e08e82d3…`" is wrong. With `--ref refs/heads/publication-0.6.0` at the base, V1 exits 1 with `PublicationReachabilityError`. |
| S86R2-07 | medium | (b) | `edits/readme-section.new`; decision 13; not-built entry 8 | A project that follows step 2 fails `lookup` (`BOUNDARY_UNREADABLE`), and the section does not say this plainly. The read-back hides from the owner that the ownership check cannot be started from the published files alone. |
| S86R2-08 | low | (a) | not-built entry 4 | "這次不推送任何東西" is wrong: the seat pushes its branch for C1. |
| S86R2-09 | low | (a) | not-built entry 5; leaf "Not in this ticket"; SOP step 2 | Step 9 installs into a new configuration directory, so no step proves the upgrade from 0.5.0. A session that loads the plugin is left out. |
| S86R2-10 | low | (a) | sentence of the package case | The sentence says no file mentions the folder, wider than the test, which checks the path `unreleased/`. |
| S86R2-11 | low | (c) | leaf, decision 13 | The section's content is justified by a sample known only from an untracked brief. |
| S86R2-12 | low | (b) | leaf, 正式環境移植 SOP | The template's item 回滾／forward-fix is missing. |

#### S86R2-01

The hook skips the tag and the anchor ref. It judges an update of the existing `marketplace` branch and refuses it, because that branch holds no ticket tree. The same refusal happens at the base.

The marketplace bullet of step 4, old:

```text
     git push --dry-run https://github.com/johnnyliu365-sys/software-factory-plugin.git "$m:refs/heads/marketplace"
```

New:

```text
     git push --dry-run --no-verify https://github.com/johnnyliu365-sys/software-factory-plugin.git "$m:refs/heads/marketplace"
```

Old:

```text
     where `<P8>` is the first eight digits of `<P>`; the dry run must show `bc8a2d2d..<m>` for `marketplace` and no `forced update`, and the push is the same line without `--dry-run`,
```

New:

```text
     where `<P8>` is the first eight digits of `<P>`; the dry run must show `bc8a2d2d..<m>` for `marketplace` and no `forced update`, and the push is the same line without `--dry-run`. Without `--no-verify` the pre-push hook of this checkout judges the push as the update of a branch the remote holds (`skills/johnny-project-takeover/references/ticket-ownership.md` section 6.5, item 4) and refuses it with `MAP_STALE`, because the `marketplace` branch holds no ticket tree; the tag and the anchor ref pass the hook (`SKIP … not a branch`, `SKIP … no ticket tree`). The owner's confirmation of this push covers `--no-verify` (question 1 of the rule-only review),
```

In the first sentence of step 4, after "(answer 6A).", insert:

```text
All three dry runs are shown before the first push.
```

#### S86R2-02

Old, from "From the root of the clone where step 1 rebuilt `<P>`," to the end of the fenced block:

```text
From the root of the clone where step 1 rebuilt `<P>`, with `py` the control plane's Python 3.11 that holds the packages of `requirements-dev.txt`, and `R` a new directory `C:/Temp/claude/cp86-install-<run id>` that does not exist yet:
```

New:

```text
From the root of the clone where step 1 rebuilt `<P>`, as one Bash script (one call of a non-interactive Git Bash), so that `set -e` stops it at the first command that fails and the trap compares the owner's record on every exit; `R` is a new directory that does not exist yet:
```

The new fenced block, whole. The Python here-document between `<<'EOF'` and `EOF` is unchanged.

```bash
set -eu -o pipefail
py=<the Python 3.11 that holds the packages of requirements-dev.txt>
R=C:/Temp/claude/cp86-install-<run id>
test ! -e "$R"
mkdir -p "$R/marketplace/plugins/software-factory" "$R/config" "$R/home"
: > "$R/home/empty.gitconfig"
own="${CLAUDE_CONFIG_DIR:-$HOME/.claude}/plugins/installed_plugins.json"
sha256sum "$own" > "$R/owner-before.txt"
trap 'if sha256sum "$own" | diff - "$R/owner-before.txt"; then echo OWNER UNCHANGED; else echo OWNER CHANGED; fi' EXIT
git -c core.autocrlf=false archive --format=tar <P> | tar -x -C "$R/marketplace/plugins/software-factory"
"$py" -I -X utf8 - "$R/marketplace" <<'EOF'
<the nine lines of revision02, unchanged>
EOF
iso() { env -i PATH="$PATH" SYSTEMROOT="$SYSTEMROOT" WINDIR="$WINDIR" COMSPEC="$COMSPEC" PATHEXT="$PATHEXT" TEMP="$TEMP" TMP="$TMP" LOCALAPPDATA="$LOCALAPPDATA" APPDATA="$APPDATA" PROGRAMDATA="${PROGRAMDATA:-$ProgramData}" HOME="$R/home" USERPROFILE="$R/home" GIT_CONFIG_GLOBAL="$R/home/empty.gitconfig" GIT_TERMINAL_PROMPT=0 DISABLE_AUTOUPDATER=1 CLAUDE_CONFIG_DIR="$R/config" "$@"; }
(cd "$R" && iso claude --version)
(cd "$R" && iso claude plugin marketplace list --json)
(cd "$R" && iso claude plugin marketplace add "$R/marketplace")
(cd "$R" && iso claude plugin install software-factory@software-factory --scope user)
(cd "$R" && iso claude plugin list --json)
inst=$("$py" -I -X utf8 -c 'import json, pathlib, sys; r = json.loads(pathlib.Path(sys.argv[1], "plugins", "installed_plugins.json").read_text(encoding="utf-8"))["plugins"]["software-factory@software-factory"]; p = pathlib.Path(r[0]["installPath"]).resolve(); assert len(r) == 1 and r[0]["version"] == "0.6.0" and pathlib.Path(sys.argv[1]).resolve() in p.parents, r; print(p.as_posix())' "$R/config")
test -d "$inst"
echo "INSTALLED $inst"
WAVE4_RELEASE_INSTALLED="$inst" "$py" -m pytest tests/test_wave4_release.py -q -rA -p no:cacheprovider
```

Old, the first sentence after the block:

```text
   Each must show: `MARKETPLACE WRITTEN` with the marketplace path; the `--version` line; `marketplace add` and `install` exit 0; the list shows `software-factory@software-factory` with version `0.6.0`, installed and enabled; `inst` is a directory under `$R/config`; pytest ends `9 passed` with every case `PASSED`; and `OWNER UNCHANGED`.
```

New:

```text
   Each must show: `MARKETPLACE WRITTEN` with the marketplace path; the `--version` line; `marketplace list` lists no marketplace, so the host CLI reads only `$R/config` before it writes anything; `marketplace add` and `install` exit 0; the list shows `software-factory@software-factory` with version `0.6.0`, installed and enabled; `INSTALLED` with a directory under `$R/config`; pytest ends `9 passed` with every case `PASSED`; and the script's last line `OWNER UNCHANGED`. An unset or empty `WAVE4_RELEASE_INSTALLED` makes the package cases extract the pin instead, so the pytest line runs only after `INSTALLED`.
```

I ran this form up to `--version` in my scratch directory, then a record line on a configuration directory with no record. The script stopped at that line (exit 1) and the trap printed `OWNER UNCHANGED`.

#### S86R2-03

In step 4, old: the two `sub=`/`top=` assignments of revision02, each written over two lines with a tab and a line break inside the quotes.

New, each on one line:

```text
     sub=$(printf '100644 blob %s\tmarketplace.json\n' "$blob" | git mktree)
     top=$(printf '040000 tree %s\t.claude-plugin\n' "$sub" | git mktree)
```

I measured that both forms give the same tree.

#### S86R2-04

Old:

```text
6. Fast-forward the development `main` to `<I>` and tag `v0.6.0` there, each after the owner confirms.
```

New:

```text
6. Fast-forward the development `main` to `<I>` and tag `v0.6.0` there, each after the owner confirms and each shown first with its dry run, as step 4 says: `git push --dry-run origin <I>:refs/heads/main` must show `<old>..<I>` for `main` and no `forced update`, and the push is the same line without `--dry-run`; then `git tag v0.6.0 <I>`, and `git push --dry-run origin refs/tags/v0.6.0` must show one new tag, and the push is the same line without `--dry-run`. Neither deletes or force-moves a ref.
```

#### S86R2-05

In the manifest's cell P2, insert after `"tests/test_spec_bundle_readback_record.py",`:

```json
        "tests/test_spec_bundle_readback_unit.py",
```

#### S86R2-06

In decision 11, old:

```text
V1 is `--verify-only --ref refs/heads/publication-0.6.0`: at the base it printed `verified e08e82d3373547a5448040638fb22b1810dc9cf3`; at the candidate
```

New:

```text
V1 is `--verify-only --ref refs/heads/publication-0.6.0`: at the base, where that ref does not exist, it refuses (`the pinned sha is not reachable from its pushable anchor`), and the same command with `--ref refs/heads/publication-0.5.0` prints `verified e08e82d3373547a5448040638fb22b1810dc9cf3`; at the candidate
```

In decision 12, old:

```text
V1 at the base prints `verified e08e82d3373547a5448040638fb22b1810dc9cf3`.
```

New:

```text
At the dispatch base, the generator with `--verify-only --ref refs/heads/publication-0.5.0` prints `verified e08e82d3373547a5448040638fb22b1810dc9cf3`.
```

#### S86R2-07

My ruling on the second seat's finding:

- A project cannot complete step 2 with the published files alone. `lookup` needs a `johnny-boundary` block in every ticket (`ticket-ownership.md` 6.3), and no published file states its grammar: the four keys appear only in `spec-bundle.md` 5.8 and the gate's grammar is not stated anywhere published.
- Answer 8A asks the release note to list the steps by hand. The boundary block is such a step, so the section must say it plainly. Answer 8A also leaves shipping the block to a later decision, so this ticket does not publish the grammar.

The new `edits/readme-section.new` is in `RR86-1_new/`. It changes step 2, and in step 3 it replaces "owner" with "你", as the README addresses its reader elsewhere. Step 2, old:

```text
寫法見 ticket-ownership.md 第 2、3 節；歸屬檢查也讀每張票的 johnny-boundary 區塊。
```

New:

```text
寫法見 ticket-ownership.md 第 2、3 節。歸屬檢查也讀每張票的 johnny-boundary 區塊，票裡沒有這個區塊，lookup 就不會通過；這一版的插件還沒有寫出這個區塊的寫法，附的票範本裡也沒有它。
```

Step 3, old `做讀回給 owner 確認`, new `做讀回給你確認`.

In decision 13, old:

```text
The section says the gate reads the block and does not teach its grammar, and `not_built` says so;
```

New:

```text
The section says that each ticket needs the block, that `lookup` does not pass without it and that this version does not state its grammar, and `not_built` says that a project cannot yet start the ownership check from the published files alone;
```

The new text of not-built entry 8 is in the sentence table below.

Checks of the fix: the base lint gives `LINT PASS` on the revised bundle. With the README changed, G1 gives the same commit twice (`c25dfa86…`), and V1 verifies it. The acceptance, payload-boundary, publication and read-only-lookup tests gave `186 passed`.

#### S86R2-08, S86R2-09, S86R2-10

The sentence texts are in the table below.

For S86R2-09, the "Not in this ticket" bullet, old:

```text
Before the pushes, the upgrade from 0.5.0, the install of the other host CLI and the install from the public repositories stay unproved (decision 6).
```

New:

```text
Before the pushes, the upgrade from 0.5.0, the install of the other host CLI, the install from the public repositories and a session that loads the plugin stay unproved (decision 6); the upgrade from 0.5.0 and a session that loads the plugin are proved by no step of this release.
```

For S86R2-09, SOP step 2, old:

```text
the upgrade from 0.5.0, the other host CLI and the install from the public repositories stay for step 9 and use (decision 6).
```

New:

```text
the install from the public repositories and the other host CLI stay for step 9; the upgrade from 0.5.0 and a session that loads the plugin stay for use (decision 6).
```

In decision 10, add at its end:

```text
Revision03 applies the rule-only review's fixes to the fourth, fifth and eighth entries of `not_built` and to the sentence of `test_the_package_of_the_pin_holds_the_moved_files_and_names_no_unreleased_path`.
```

#### S86R2-11

In decision 13, old:

```text
It holds what the sample shown to the owner promises and no more:
```

New:

```text
It holds what answers 3C and 8A ask and no more:
```

Old:

```text
The sample shown to the owner is quoted by the brief of D86-2 and not in the requirement row, which says only that a sample was shown.
```

New:

```text
The sample release note shown to the owner with the questions is not in the repository (the requirement row says only that a sample was shown), so nothing here rests on it: the section is held to answers 3C and 8A and to the package.
```

#### S86R2-12

Insert before `## 完成回寫`:

```text
Rollback／forward-fix: nothing pushed is rolled back. A tag is never moved or deleted (`doc/runbooks/release.md`); a defect found after step 4 is fixed by a new version in a release ticket of its own. If step 9 or 10 fails, the control plane holds any announcement and reports to the owner, as ticket 71's step 8 did; what is done to the `marketplace` branch then is the owner's decision.
```

### Revised bundle files

The files under `.worktrees/86-rr-out/RR86-1_new/` equal this section's fixes applied to bundle `86-1`, with `base` and `branch` still `<AT_DISPATCH>`:

- `doc/handoffs/2026/workflow-governance/bundle/86-1/edits/readme-section.new`: sha256 `7df1923c53ba1b39ba6d7d51d0fc6e0828be70e8877bd92106cff64a708d458a`. The manifest's `new_sha256` for this edit is the same value.
- `doc/handoffs/2026/workflow-governance/bundle/86-1/manifest.json`: sha256 `7d7b55c1edffdce8c96917a5c3e443b2171219131bd2bddbc6f906f877e61425`. It changes P2, that `new_sha256`, one sentence and not-built entries 4, 5 and 8. The `tests` digests are unchanged, and so are `mutations`. No test file changes.

### Sentences replaced

| place | old | new | reason |
| --- | --- | --- | --- |
| sentence, `test_the_package_of_the_pin_holds_the_moved_files_and_names_no_unreleased_path` | 從市集釘住的發佈提交取出的插件裡，有搬出來的四份說明和四支程式，版本是 0.6.0，沒有 unreleased 資料夾，也沒有任何檔案提到它。 | 從市集釘住的發佈提交取出的插件裡，有搬出來的四份說明和四支程式，版本是 0.6.0，沒有 unreleased 資料夾，也沒有任何檔案寫著指向它的路徑。 | the test checks the path, not any mention |
| not_built 4 | 這次不推送任何東西：發佈提交、標籤、市集分支和開發版本庫裡的發佈參照，都等整合後由你確認再推送；票裡寫好每一條指令和推送前要看到的結果。 | 這次只推送實作用的分支給遠端自動檢查：發佈提交、標籤、市集分支和開發版本庫裡的發佈參照，都等整合後由你確認再推送；票裡寫好每一條指令和推送前要看到的結果。 | the seat pushes its branch for C1 |
| not_built 5 | 這次不重做票 77 的整套安裝驗收：推送前只在這台電腦用主機的命令列程式從本機市集裝一次到獨立的設定資料夾，在裝好的位置跑整條流程；從 0.5.0 升級、另一個主機的安裝和從公開版本庫安裝，都等推送後的試裝。 | 這次不重做票 77 的整套安裝驗收：推送前只在這台電腦從本機市集裝一次到獨立的設定資料夾，在裝好的位置跑整條流程；從公開版本庫安裝和另一個主機的安裝等推送後的試裝，從 0.5.0 升級和開新工作階段載入插件，這次都沒有驗證。 | step 9 proves no upgrade; the session was hidden |
| not_built 8 | 這次不發佈票的邊界區塊（johnny-boundary）的完整寫法：歸屬檢查會讀它，但它的寫法還只在開發版本庫的票範本裡。 | 這次不發佈票的邊界區塊（johnny-boundary）的寫法：歸屬檢查要每張票有這個區塊，但寫法只在開發版本庫的票範本裡，所以專案還不能只靠發佈的插件開始用歸屬檢查。 | it hid what the owner cares about |
| README section 9, step 2 and step 3 | see S86R2-07 | see S86R2-07 | the step by hand cannot be done with the published files |

All four new texts meet V13: at most 112 characters, and none of the forbidden characters.

### Questions only the owner can answer

1. **The marketplace push and our own push check.** The check that runs before every push in this checkout was built for development branches. It refuses the one push that updates the public marketplace branch, because that branch holds no tickets.
   - A: push that one command with the check switched off for it, shown to you first with its dry run (the fix of S86R2-01).
   - B: hold the release until the check is changed, in the reopened ticket 84, to let such a branch through.

### Residue

- The test and SOP step 2 rest on two facts I could not check, because I may not read the owner's installed copy:
  - that a host install leaves only `.in_use/` beside the pinned files;
  - that `claude plugin marketplace list --json` lists nothing for an empty configuration (ticket 77's lifecycle uses that command).

  If either is wrong, step 2 stops before any push. That is fail-closed, but it means a revision of the test.
- The P0 row of the index, "P0 權限與所有權（治理文件歸屬…）", wins every tie (the lookup paragraph). A question worded as "ticket ownership" could be read as matching it. The row is not this ticket's. I leave the wording of the new row as drafted.
- T1 does not type-check `tests/test_entry_read_only_lookup.py`, whose three edits are string constants. P1 runs that file.
- The Linux job I judged only by reading:
  - All paths go through `as_posix` and `Path`, and the archive is read with `tarfile`.
  - Text is read with `read_text`, and fixtures turn CR LF into LF.
  - The sample's git identity, global config and date are fixed in the test.
  - `WAVE4_RELEASE_INSTALLED` unset or empty extracts the pin.
- My scratch directory is empty. No process carries my run id. The checkout is clean.

## Revision03: the exact fixes applied (2026-12-21)

The control plane applied the twelve fixes word for word with a script that takes each old and new text from the section above and stops when an old text does not occur exactly once in the leaf. Nothing else was changed except the revision marks (the 規格撰寫 AI row, the Agent Context binding row, the Closure revision row, and one sentence after the paragraph on revision02 that lists what revision03 changes), which are the control plane's.

- **The leaf:** S86R2-01 (SOP step 4: `--no-verify` on the one push to the `marketplace` branch and on its dry run, why, and all three dry runs before the first push), S86R2-02 (SOP step 2 as one script that stops at the first failure, with the comparison of the owner's record on every exit, a check that the host CLI lists no marketplace before it writes, and the installed place printed), S86R2-03 (the two `printf` lines), S86R2-04 (dry runs for the development `main` and the tag `v0.6.0`), S86R2-06 (what V1 prints at the base), S86R2-07 (decision 13), S86R2-09 (what stays unproved), S86R2-10 and S86R2-08 (decision 10 names the changed sentence and entries), S86R2-11 (decision 13 no longer rests on a sample that is not in the repository), S86R2-12 (the rollback item of the SOP).
- **The bundle:** the reviewer's two revised files were copied in: `edits/readme-section.new` (sha256 `7df1923c53ba1b39ba6d7d51d0fc6e0828be70e8877bd92106cff64a708d458a`) and `manifest.json`. Before copying, the control plane compared each with revision02's file: the edit file differs in its steps 2 and 3 as S86R2-07 gives them; the manifest differs in the one added line of cell P2 (S86R2-05), the `new_sha256` of that edit, one sentence (S86R2-10) and the fourth, fifth and eighth entries of `not_built` (S86R2-08, S86R2-09, S86R2-07), and in nothing else. The reviewer's manifest (sha256 `7d7b55c1edffdce8c96917a5c3e443b2171219131bd2bddbc6f906f877e61425`) still said `ticket.revision` 2; the control plane set it to 3, so the committed manifest's sha256 with `<AT_DISPATCH>` is `5097d4dfb683ecdd3c235d07792d92587893bd65750328c1e5b514a75d1350d6`. No test file and no mutation changed.
- **The reviewer's question for the owner** goes to the owner with the read-back: the one push that updates the public `marketplace` branch is refused by this checkout's own push check, because that branch holds no tickets. A: that one push is run with the check switched off, shown first with its dry run (the text of S86R2-01, which revision03 holds). B: the release is held until the reopened ticket 84 changes the check. Order item 0af put the reopened ticket 84 after the field numbers, so B holds the release until then; the control plane recommends A and says so. If the owner answers B, SOP step 4 is changed before the integration, and no push is shown.
- **The second drafting seat's five choices and its finding:** the reviewer ruled that each choice is settled by the owner's words, by ticket 71's precedent, or changes nothing a user gets, and that "裝一次" is one install with one host CLI. The finding on the `johnny-boundary` grammar became S86R2-07: the README section now says plainly that `lookup` does not pass without the block and that this version does not state its grammar, and the eighth entry of `not_built` tells the owner that a project cannot yet start the ownership check from the published files alone. The control plane shows both to the owner with the read-back.
- **Residue notes of the review, recorded and not changed:** two facts the test and SOP step 2 rest on could not be checked without an install (that a host install leaves only its marker folder beside the pinned files, and that the marketplace list of an empty configuration is empty); if either is wrong, step 2 stops before any push, and the test is then revised. The P0 row of the process index wins every tie, so a question worded as "ticket ownership" could be read as matching it; the row is not this ticket's. T1 does not type-check `tests/test_entry_read_only_lookup.py`, whose three edits are string constants; P1 runs it.
- **Seat token use:** the review seat is over both expectations of its profile (120685 output against 110000; 23205223 processed against 23000000). It ran with the model and effort its profile names.

### Token use before the dispatch, so far

| Seat | Calls | Processed | Output | Against the expectation |
| --- | --- | --- | --- | --- |
| Drafting, revision01 (`D86-1`) | 121 | 33679335 | 165681 | no expectation is recorded for a drafting seat |
| Drafting, revision02 (`D86-2`) | 115 | 30243371 | 149109 | no expectation is recorded for a drafting seat |
| Rule-only review of revision02 (`RR86-1`) | 112 | 23205223 | 120685 | `OVER_OUTPUT` (110000), `OVER_PROCESSED` (23000000) |

## Read-back of revision03 (the owner's answer)

Bundle `86-1` was frozen before the read-back: the manifest's `base` is `c9605a36ad70bf0a5c01df7125e79d126f771f8a`, the commit of `cp/wave3` that holds the leaf of revision03 (`PLANNED`) and the bundle, and its `branch` is `cp/wave3-86-release`; no other byte of the bundle changed since that commit (commit `6473f80b`). The manifest's sha256 is `ffe85e4a705c4e293e22183ccd0a851fab2035130ce86f0001a09b26bba355b3`, and the base's lint gives `LINT PASS`.

The read-back was made by `spec_bundle_readback.py show` (ticket 85), for the first time and not by hand: `READBACK WRITTEN sha256=7503089fd841933f2f4681455e72dada7a5e30009ad1fb6ba2bdaa9df55e702a`. The file is `.worktrees/86-readback/READBACK-86-1.md` (not tracked): 59 lines, 6435 bytes; five rows of the owner's words, nine of what will be built and nine of what will not, the line on ownership "新票（基準提交裡票的狀態列寫 PLANNED，沒有重開註記）", the block of sources, and the line on replies last.

The message to the owner (2026-12-21) held the file, its eighteen entries copied from it, a table made by hand and marked as not reviewed of the owner's words beside what each led to and what a seat or the control plane added, the two points to notice (the eighth and fifth entries of what is not built), and the question of the rule-only review (S86R2-01). It said first that any reply counts as the confirmation and is quoted word for word. The owner's next message was a question on another subject, which the control plane did not count as a reply to the read-back and said so. The owner then answered, on three lines: "A，派", "先不用" and "那麼其實本地模型比較適合單獨拿來做某些特定服務的串接" (`REQ-20261120-044`, row "Owner answer 2026-12-21 (the read-back of ticket 86 revision03, "A，派")"; order item 0ag, with the control plane's reading). "A" is option A of the reviewer's question, so SOP step 4 stands as revision03 holds it; the second and third lines speak of the other subject and ask for no change of the bundle.

## Dispatch of revision03

**The confirmation record** `doc/handoffs/2026/workflow-governance/bundle/86-1.confirmation.json` was written by `spec_bundle_readback.py record`, for the first time and not by hand, from the read-back file the owner was given, an answer file holding the owner's reply byte for byte (three lines, no final line break), the date, the requirement file and the row: `RECORD WRITTEN sha256=ffe85e4a705c4e293e22183ccd0a851fab2035130ce86f0001a09b26bba355b3`. The record's own sha256 is `afda1d3964bf582e9293380863700e20cd6690a8242d89a903a83ce15d3bc567`.

**The worktree.** The control plane made `.worktrees/86-release` on the new branch `cp/wave3-86-release` at the base and changed nothing in it.

**RED0** (the control plane, before the dispatch): the base runner's `red` on the frozen bundle, with that worktree, in a scratch directory of the control plane: `9 failed`, `RED VALID`, exit 0; the scratch directory is empty after it and the worktree is clean. The capture is in `.worktrees/86-cp-out/`, not tracked.

**The state row** of the leaf is `IN_PROGRESS` with the manifest's digest, and the bundle lint with `--ticket` passes.

**The dispatch file** is `doc/handoffs/2026/workflow-governance/dispatch/JAS-86-1.yaml` (`dispatch_lint.py`: `LINT PASS`): the fields of the bundle's seat instruction with this host's values, for a new `implementation-standard` seat in `.worktrees/86-release`, run id `JAS86-1`, out directory `.worktrees/86-release-out`. Its `steps` are those of the leaf's **Order** bullet: `check`, `install` and `red` with the runner at its path under `unreleased/`, and every later step with the same runner at its published path (the leaf's decision 7). Before the seat was started the control plane looked up the provider's current models (order item 0x, 2026-12-21): no newer model in the seat's tier, no change proposed.

Lines of the dispatch file that are the control plane's and not the leaf's. (1) "after a commit that follows a run of any other step, run that step again", so that every capture is of the candidate. (2) "each patch is checked by you to apply before mutate runs it, and to parse where it changes a Python file" (ticket 83, S83R8-01). (3) "starting an agent of your own" among the prohibitions (`AGENTS.md`, P0; order item 0o). (4) "installing, updating or removing a plugin, and running a host command that writes a configuration" and "running any step of the leaf's release procedure after integration" among the prohibitions: the install before any push and the pushes are the control plane's and the owner's (answers 2B and 6A). (5) "leave WAVE4_RELEASE_INSTALLED unset", so that the seat's runs of the acceptance test extract the pin. (6) "you write no test of your own, because the leaf's boundary names none". (7) "the STATEMENT names the new pin, and says that cell V0 still prints" the 0.5.0 commit.

## Closure revision03 returned CHANGE_DETECTED; revision04 (2026-12-21)

The implementing seat of closure revision03 returned `CHANGE_DETECTED` before any review (`doc/reviews/workflow-governance/86-wave4-release-code-review.md`, the `RETURN` block): the moved reference `ticket-ownership.md` enters the set that `tests/test_governance_consistency.py` sweeps, one of its clauses is matched by that test's rule R3-07, four tests fail, and the test file was outside the boundary.

The control plane revised the leaf to revision04 and made bundle `86-2` as a copy of bundle `86-1` with three changes: one more exact edit (`edits/governance-ci-run.old` and `.new`: in the first alternative of the test's `EXECUTION_SENTENCE` the word `run` does not count when the word before it is `CI`), the test file added to cell P1, and `ticket.revision` 4 with `base` and `branch` as `<AT_DISPATCH>` again; the manifest's sha256 with the placeholders is `341abe400168c3a271883c6320e1aac9c49e5998e2e07a3d34d51e656dfe5cd9`. Bundle `86-1` and its confirmation record are not changed. In the leaf: the test file in the boundary and in the D1 list, the four lines of the lookup block whose tickets name that file, the counts of edits and of install targets, decision 15, the header rows, and the state row, which is `CONVERGENCE_REPLANNED` so that the read-back says that the ticket is replanned and was not integrated. No sentence, no entry of `not_built`, no acceptance test and no mutation changed.

Two things here are the control plane's choice and are for the rule-only review to judge. (1) The fix is in the test and not in the reference: the reference stays byte for byte, as the first entry of what is not built promises the owner, and the clause is true; the other way is to reword the clause, which changes a moved file. (2) The state row `CONVERGENCE_REPLANNED` for a closure revision rebuilt after a `CHANGE_DETECTED` return: no rule names the state of such a leaf, and the read-back generator makes a read-back for `PLANNED` and for `CONVERGENCE_REPLANNED` only.

What the control plane did wrong, and changes: its briefs told the drafting seats and the rule-only review never to run the full suite, and named cells stood in for it; a ticket that moves files into a tree that a test sweeps is not proved that way. Before the dispatch of revision04 the control plane runs the full suite once on the returned commit with the edit applied, and it does so from now on for such a ticket (order item 0ad (1), control-plane practice).

## Rule-only review of the change to revision04 (2026-12-21)

A new agent with the `ticket-review` profile (run `RR86-2`, effort `high`) reviewed the change from revision03 to revision04 and bundle `86-2` at commit `100d9fa77a73b0073a12a5e8ff02d809d9cc94c4`, from a brief of the control plane (`.worktrees/86-rr2-out/RR86-2_BRIEF.md`, not tracked). Before the seat was started the control plane looked up the provider's current models (order item 0x, 2026-12-21): no newer model in the seat's tier, no change proposed. The section below is the seat's `SECTION.md` (`.worktrees/86-rr2-out/`, not tracked), copied unchanged.

## Revision04 (commit `100d9fa7`), independent `ticket-review` seat, the change since revision03

Run id `RR86-2`, profile `ticket-review`, effort `high`. Scope: `git diff c9605a36 100d9fa7` of the leaf, and bundle `86-2` against bundle `86-1`. What `RR86-1` judged and the owner confirmed is not reviewed again.

**verdict: CHANGES_REQUESTED**

### What is correct

- Check 1, bundle against bundle (`RR86-2_check12.py`, capture `RR86-2_check12.txt`). `86-2` holds the 64 files of `86-1` byte for byte except `manifest.json`, and adds exactly `edits/governance-ci-run.old` and `.new`. The manifests differ in exactly `ticket.revision` (3 to 4), `base` and `branch` (`<AT_DISPATCH>`), one more `edits` entry (its two digests are those of the two files), `tests/test_governance_consistency.py` inserted in the `argv` of P1, and the bundle path in L1. The first 29 edits are equal. Bundle `86-1` and `86-1.confirmation.json` at `100d9fa7` equal `git show 3550bc1a:` (record sha256 `afda1d39…`, manifest sha256 `ffe85e4a…`); `86-2`'s manifest sha256 is `341abe40…`, as the record says.
- Check 2, the edit. Its old text occurs once in the test at `100d9fa7` (and the test at `ed45441a` is the same file). The new text differs only by the inserted `(?<!\bCI )`. No CR in either file or the target; each ends in a line break.
- Check 3, the failure and the fix, in a clone of `ed45441a` (`RR86-2_pytest-ret-before.txt`, `RR86-2_sweep-ret-*.txt`). Before: `11 failed, 76 passed, 265 subtests passed`; the four tests the record names fail. `sweep` of the real tree gives 9 hits, 1 live: `skills/johnny-project-takeover/references/ticket-ownership.md:140 (x integration executor without the script)`, the "At integration" bullet ending "it is the CI run of that push". With the edit: `79 passed, 273 subtests passed`; 8 hits, 0 live, the same 8 tolerated hits. The edit removes this one hit and no other.
- Check 5, the applied tree (`RR86-2_apply.sh`, `RR86-2_apply-86-2.txt`, captures in `RR86-2_run-86-2/`), a clone of `100d9fa7` with a filled copy and a scratch confirmation record. `check` 5 lines, the last `EFFORT OK high`; `install` five `TEST` lines and `EDIT OK` for 18 targets; `red` `9 tests collected`, `9 failed`, `RED VALID`. After the moves, the deletions, the version, the generator and one commit: D1 37 lines, eight `R100`, equal to the leaf's list; acceptance tests `9 passed`; P1 `607 passed, 1 skipped, 1612 subtests passed`; T1 `Success: no issues found in 10 source files`; lint `LINT PASS` with the base's and the moved script; `lookup` `LOOKUP PASS 50`; `map --check` `MAP OK 281`; V1 `verified c25dfa86…`; V0 `e08e82d3…`. `read_boundary` gives `DECLARED`; `evaluate_change` admits a modify of `tests/test_governance_consistency.py` and refuses `Workflow.md` (`PATH_FORBIDDEN`). The generator's commit is `c25dfa86b385d50ddbec2b45f19d05c6c03a62d3`, the first seat's.
- Check 6, CI (`gh run view 50740408185 --log`, `RR86-2_ci-log.txt`). Head `ed45441a…`; both jobs `failure`. Each job's checker step prints exactly four `UNREGISTERED_FAILURE` lines, the four tests of the record, and no other mismatch line. The tests that walk the trees the files move into, by pattern: `tests/test_governance_consistency.py` (`ROUTED_ROOTS` and `RETIRED_SURFACE_ROOTS`, `rglob("*.md")`; P1 from revision04), `tests/test_gate_contract.py` (`_SCRIPTS.glob("*.py")`, the scripts README; P1), `tests/test_plugin_payload_boundary.py` and `tests/test_plugin_publication.py` (the payload; P1), `tests/test_tracked_path_length.py` (P1), and `tests/test_antigravity_registration.py` (`rglob("SKILL.md")`; not in P1, P2 or the acceptance tests; no moved file is a `SKILL.md`, and CI shows it green). Every other test that reads the references names a fixed file.
- Check 7, where the fix goes. R3-07 (ticket 58's row: "Every routed sentence that names who executes integration names the integration script") is about sentences that name an executor. The clause names where the ownership gate's command runs; "run" is a noun there; it names no one who executes integration. So the hit is a false match of the instrument, and correcting the instrument adds no mechanism (`CodeReview.md` rule-smallest-fix). Rewording the reference would break the owner-confirmed first entry of `not_built`, make D1 show a modify instead of `R100` and require installing a moved file whole. The fix belongs in the test, within this ticket's boundary, provided it does not weaken the gate. As written it does (S86R4-01).
- Check 8, ownership. Tickets 58, 67, 68 and 78c declare no feature (`ownership-map.json`: `UNDECLARED`, features empty; `ticket-ownership.md` section 4, last paragraph). Section 5 reopens a ticket for a change to a feature it owns, and the lookup by path lists them with reasons, which is what revision04 does (`LOOKUP PASS 50`). Tickets 18, 65 and 66 name `tests/` and were listed already. So the change is not a reopening, as long as it leaves ticket 58's R3-07 row as that row states it. With the bundle's edit it does not: some sentences that the row makes red turn green. With S86R4-01's fix it does, and the four reasons say so.
- Check 9, the state row. `TEMPLATE.md` lists `CONVERGENCE_REPLANNED` among the eight states. The lint's `STATE_DIGEST` and `dispatch_lint.py` R7 count the `dispatch=sha256:` token and ignore the state word. `ticket-ownership.md` section 5 is about reopening only. `spec-bundle-readback.md` section 2 says "a ticket is dispatched from `PLANNED`, or from `CONVERGENCE_REPLANNED` after its closure is rebuilt", which is this case; ticket 83 revision07 (`99c03430`) set the row the same way. `show` on a filled copy at the base of the applied clone reads the row with its note and prints "重新規劃票 86：這張票還沒整合過（基準提交裡票的狀態列寫 CONVERGENCE\_REPLANNED，沒有重開註記）". The row is lawful and is the one the rules give. The dispatch rewrites it with the token.
- Check 10, the leaf's other changes. The header rows, the eighteen install targets, the D1 list (equal to the measured D1), the boundary line, the four lookup lines (the four tickets whose boundaries name the file) and the sentence after revision02 hold, except where S86R4-01, S86R4-02 and S86R4-03 change them.
- Check 11, what the owner is shown. Every sentence and every entry of `not_built` is still true: the moved files are `R100`. The read-back, however, does not show the one new change (S86R4-04).

### Findings

| id | severity | kind (REQ-044 T21) | location | finding |
| --- | --- | --- | --- | --- |
| S86R4-01 | medium | (a) | bundle `edits/governance-ci-run.new`; leaf decision 15, decision 3, revision04 paragraph, four lookup lines | `(?<!\bCI )run` exempts every "CI run", not only the noun of the clause. Measured (`RR86-2_gate.txt`), appended to `Workflow.md` the test's way: "Integration is CI run by the maintainer on duty.", "Integration is the CI run by the maintainer on duty.", "The integration is a CI run by the release owner." and "integration is CI run" are R3-07 hits before the edit and pass after it. Each names, or can name, who executes integration without the script, which ticket 58's row makes red. The five sentences of the brief stay hits; the clause and "it is the CI run of that push" stay green. No test pins the boundary. |
| S86R4-02 | low | (c) | leaf decision 15 | "the publication commit that the generator builds is the one the first seat built" is true at `100d9fa7` (measured), but the leaf states it as a fact of the dispatch base, where any payload byte changed on `cp/wave3` changes it. The CI fact is cited as "the seat's statement", but the control plane and this review read it from both jobs' logs. |
| S86R4-03 | medium | (b) | leaf 完成定義, decision 15 last sentence | The control plane's full-suite run before the dispatch is stated only inside decision 15. It has no name, no pass condition and no place among the steps before the dispatch. It is also placed after the read-back, where a failure would change the manifest the owner has just confirmed. |
| S86R4-04 | medium | (b) | manifest `not_built`; leaf decision 10, revision04 paragraph | The read-back of revision04 differs from revision03's only in digest, base, revision and the line on ownership. The owner is not told that a governance check was narrowed so that the first entry of `not_built` could stay true. |

#### S86R4-01, the exact fix

Bundle: `edits/governance-ci-run.new` becomes (one line, with a final line break):

```
    r"\bintegration\b[^.;|]{0,60}\b(is|are|was|be)\b[^.;|]{0,20}\b(executed|(?<!\bCI )run|run(?!\s+of\b)|performed|carried out)\b"
```

So `run` stops counting only in `CI run of`. Two new files, each with a final line break. `edits/governance-ci-run-pin.old`:

```
            "The release owner runs the integration by hand.",
```

`edits/governance-ci-run-pin.new`:

```
            "The release owner runs the integration by hand.",
            "Integration is the CI run by the maintainer on duty.",
```

In the manifest, the last `edits` entry and one more after it:

```json
    {
      "target": "tests/test_governance_consistency.py",
      "old": "edits/governance-ci-run.old",
      "new": "edits/governance-ci-run.new",
      "old_sha256": "16eaa11a94f575b3913c95953940a17012cda065f3c6bcb8207e0ceb5fb9962c",
      "new_sha256": "ed300892399227654802f73eea9daef0c648707000e2b8686412616f45afc701"
    },
    {
      "target": "tests/test_governance_consistency.py",
      "old": "edits/governance-ci-run-pin.old",
      "new": "edits/governance-ci-run-pin.new",
      "old_sha256": "46fd2ef13cc5c7ff95276bb4d7fe97c1aa0ef66e07ddf7b9a748920ab29d96bd",
      "new_sha256": "ee85b7ba53c94f90b5301b0fe5cf840ce69644544c560ad8ffa18903c18695b2"
    }
```

Measured with both edits: in a clone of `ed45441a` the file gives `79 passed, 274 subtests passed`; `sweep` 8 hits, 0 live. All seven sentences above are R3-07 hits; the clause and "it is the CI run of that push" are not. With the bundle's wider edit and the pin, the R3-07 test fails on the pinned sentence. So the pin refuses the wider form.

Leaf, decision 3:

```
(`edits`, thirty, the last of them the edit of decision 15)
```
```
(`edits`, thirty-one, the last two of them the edits of decision 15)
```

Leaf, the revision04 paragraph:

```
Revision04 follows the `CHANGE_DETECTED` return of closure revision03 (decision 15): one more exact edit, of `tests/test_governance_consistency.py`, with that file in the boundary, in cell P1 and in the D1 list, and a new bundle `86-2`.
```
```
Revision04 follows the `CHANGE_DETECTED` return of closure revision03 (decision 15): two more exact edits, of `tests/test_governance_consistency.py`, with that file in the boundary, in cell P1 and in the D1 list, and a new bundle `86-2`.
```

Leaf, decision 15:

```
The fix is one exact edit of the test (edit `governance-ci-run`): in the first alternative of `EXECUTION_SENTENCE` the word `run` does not count when the word before it is `CI`, so that "the CI run" is read as the noun it is; "integration is run by" someone is matched as before.
```
```
The fix is two exact edits of the test. Edit `governance-ci-run`: in the first alternative of `EXECUTION_SENTENCE` the word `run` does not count when it stands in `CI run of`, so that "the CI run of that push" is read as the noun it is; "integration is run by" someone, "integration is CI run by" someone and "integration is the CI run by" someone are matched as before (an exemption of every `CI run` let the last two through, measured by the rule-only review RR86-2). Edit `governance-ci-run-pin` adds "Integration is the CI run by the maintainer on duty." to the red sentences of `test_a_sentence_that_names_who_executes_integration_must_name_the_script`, so that a wider exemption is red. With both edits the file gives `79 passed, 274 subtests passed` in a disposable clone of the returned commit (RR86-2).
```

Leaf, the four lookup lines (the text after each `|` changes in the part shown):

```
it owns the section of its own gate script in the scripts README and wrote the consistency test; this ticket adds the sections of the moved scripts and the count, changes no section of another script, and narrows one alternative of one pattern of the test where the moved reference meets it by a noun (decision 15), which no rule of that ticket asks for or forbids
```
```
it owns the section of its own gate script in the scripts README and wrote the consistency test; this ticket adds the sections of the moved scripts and the count, changes no section of another script, and in the test narrows one alternative of one pattern where the moved reference meets it by a noun and adds one red sentence (decision 15), so that every sentence its row R3-07 makes red stays red
```

```
two index rows and one alternative of one pattern of the consistency test (decision 15), and owns no rule or document
```
```
two index rows, and in the consistency test one alternative of one pattern and one red sentence (decision 15), and owns no rule or document
```

```
this ticket changes there the version, two declared tokens and one alternative of one pattern (decision 15), and owns no release before it
```
```
this ticket changes the version and two declared tokens of the payload-boundary test, and one alternative of one pattern and one red sentence of the consistency test (decision 15), and owns no release before it
```

```
this ticket changes the gate's path, adds the rows of the 0.6.0 anchor and narrows one alternative of one pattern of that test (decision 15), and owns none of the others
```
```
this ticket changes the gate's path, adds the rows of the 0.6.0 anchor and, in that test, narrows one alternative of one pattern and adds one red sentence (decision 15), and owns none of the others
```

The INSTALL count stays eighteen targets, and the D1 list does not change.

#### S86R4-02, the exact fix

Leaf, decision 15:

```
(run 50740408185: `UNREGISTERED_FAILURE` for exactly these four, the seat's statement)
```
```
(run 50740408185: each job's log names `UNREGISTERED_FAILURE` for exactly these four and no other mismatch)
```

```
The payload does not hold the test file, so the publication commit that the generator builds is the one the first seat built.
```
```
The payload does not hold the test file, so the edits do not change the publication commit: with the bundle applied at `100d9fa7`, the generator built `c25dfa86b385d50ddbec2b45f19d05c6c03a62d3`, the commit the first seat built (RR86-2); a payload byte that changes on `cp/wave3` before the dispatch base changes it, and the seat's G1 prints its own (decision 5).
```

#### S86R4-03, the exact fix

Leaf, decision 15, last sentence:

```
Before the dispatch of revision04 the control plane runs the full suite once on the returned commit with this edit applied, because a ticket that moves files into a tree that a test sweeps is not proved by named cells alone (order item 0ad (1)).
```
```
Before the read-back of revision04 the control plane runs the full suite once on the returned commit with the two edits applied (FS0 of the completion section), because a ticket that moves files into a tree that a test sweeps is not proved by named cells alone (order item 0ad (1)).
```

Leaf, 完成定義:

```
Before the dispatch, the control plane fills the manifest's two `<AT_DISPATCH>` values (decision 12), makes the read-back with ticket 85's `show`, writes the confirmation record after the owner's answer with `record`, and runs **RED0**: the base runner's `red` on the frozen bundle, `RED VALID`.
```
```
Before the dispatch, the control plane fills the manifest's two `<AT_DISPATCH>` values (decision 12), makes the read-back with ticket 85's `show`, writes the confirmation record after the owner's answer with `record`, and runs **RED0**: the base runner's `red` on the frozen bundle, `RED VALID`. Before the read-back it runs **FS0** once (decision 15): `python -m pytest tests -q -p no:cacheprovider` in a disposable clone of `ed45441aa613ed2f1f4c1fa2f4e2bea6720b862d` with the two edits of `tests/test_governance_consistency.py` applied; its failures are a subset of those of F0 in the first seat's capture (one failure, `tests/test_atomic_conditional_replace_capability.py::test_acr2_linux_requires_an_actual_linux_kernel_and_backend`), and its last line is recorded in the ticket-review record. Any other failure is a revision of the bundle, not a dispatch.
```

#### S86R4-04, the exact fix

Manifest, `not_built`: after the ninth entry, a tenth (102 code points, V13-clean; the `show` of the fixed bundle prints it as row N10):

```json
    "這次只在入口索引加兩列，不改流程的路由表：照啟動順序做事的代理，不會在哪一關被指定去讀這四份說明，只有查規則時會從索引找到它們。",
    "這次不改搬家後被誤擋的那份歸屬說明：一項治理檢查把它的「CI run of that push」誤當成有人執行整合；這次只讓那項檢查不再把「CI run of」算進去，其他說出由誰執行整合的寫法照樣擋下。"
```

The first nine entries stay byte for byte, the first among them, so the owner's earlier confirmation of them still reads the same. The read-back gains this entry.

Leaf, the revision04 paragraph:

```
No sentence, no entry of `not_built`, no acceptance test and no mutation changed, so the read-back of revision04 differs from that of revision03 in the manifest's digest, the base, the revision number and the line on ownership.
```
```
No sentence, no acceptance test and no mutation changed, and `not_built` gains a tenth entry that tells the owner of the narrowed check (decision 10), so the read-back of revision04 differs from that of revision03 in the manifest's digest, the base, the revision number, the line on ownership and that entry.
```

Leaf, decision 10:

```
`not_built` holds nine entries;
```
```
`not_built` holds ten entries;
```

```
Revision03 applies the rule-only review's fixes to the fourth, fifth and eighth entries of `not_built` and to the sentence of `test_the_package_of_the_pin_holds_the_moved_files_and_names_no_unreleased_path`.
```
```
Revision03 applies the rule-only review's fixes to the fourth, fifth and eighth entries of `not_built` and to the sentence of `test_the_package_of_the_pin_holds_the_moved_files_and_names_no_unreleased_path`. Revision04 adds the tenth (decision 15): the moved reference is not reworded, and the check that matched it is narrowed.
```

#### The revised files, and the fixes measured together

Under `.worktrees/86-rr2-out/RR86-2_new/`, at their repository-relative paths. They equal the section's fixes applied, written by `RR86-2_mknew.py` and `RR86-2_leaffix.py` (the 14 leaf pairs as data in `RR86-2_leafpairs.json`):

```
dc046f8d375f7cf5f2347297acbd85eb85630688fa14d2af28d8a26ba21d0b4b  doc/handoffs/2026/workflow-governance/bundle/86-2/manifest.json
ed300892399227654802f73eea9daef0c648707000e2b8686412616f45afc701  doc/handoffs/2026/workflow-governance/bundle/86-2/edits/governance-ci-run.new
46fd2ef13cc5c7ff95276bb4d7fe97c1aa0ef66e07ddf7b9a748920ab29d96bd  doc/handoffs/2026/workflow-governance/bundle/86-2/edits/governance-ci-run-pin.old
ee85b7ba53c94f90b5301b0fe5cf840ce69644544c560ad8ffa18903c18695b2  doc/handoffs/2026/workflow-governance/bundle/86-2/edits/governance-ci-run-pin.new
380c1e6a3206fe959165b2134f20129ac3810a143666220541ae7884452a2b0c  modules/tickets/workflow-governance/86-wave4-release.md
```

The manifest digest above is with `base` and `branch` as `<AT_DISPATCH>`. Measured in a fresh clone of `100d9fa7`, with the fixed leaf committed as a scratch base and the fixed bundle filled (`RR86-2_apply-fix.sh`, `RR86-2_apply-fix.txt`, `RR86-2_run-fix/`): `show` gives the line on ownership above and the row N10; the base lint `LINT PASS`; `check` ends `EFFORT OK high`; `install` five `TEST` lines and `EDIT OK` for 18 targets; `red` `9 tests collected`, `9 failed`, `RED VALID`; D1 equal to the leaf's 37 lines, eight `R100`; acceptance tests `9 passed`; P1 `607 passed, 1 skipped, 1613 subtests passed`; T1 no issues; `LOOKUP PASS 50`; `MAP OK 281`; L1 `LINT PASS`; the boundary admits the test and refuses `Workflow.md`; the generator built `c25dfa86b385d50ddbec2b45f19d05c6c03a62d3` again.

### Questions only the owner can answer

None.

### Residue

The scratch clones and directories under `.worktrees/86-rr2-scratch/` are removed. This seat started no process that is still running. The captures and scripts stay in `.worktrees/86-rr2-out/`, all named `RR86-2_*`. Nothing was written in the checkout or in another worktree, and no ref or configuration was changed.

## Revision05: the exact fixes applied (2026-12-21)

The reviewer left each revised file whole (`.worktrees/86-rr2-out/RR86-2_new/`), with its sha256 in the section. The control plane checked each digest, read the difference of each file from revision04 (the manifest: the new digest of the first edit, the second edit `governance-ci-run-pin`, the tenth entry of `not_built`; the leaf: the four lookup lines, the counts, decisions 10 and 15, the step FS0 of the completion section), found nothing beyond the four findings, and copied the five files in. It then set `ticket.revision` to 5 in the manifest (the reviewer's manifest, sha256 `dc046f8d375f7cf5f2347297acbd85eb85630688fa14d2af28d8a26ba21d0b4b`, said 4), so the committed manifest's sha256 with `<AT_DISPATCH>` is `ba7b087f14273a41617f56ae68c701e6cb479d37126ed7163de9236f356f3bca`, and wrote the revision marks of the leaf (the 規格撰寫 AI row, the Agent Context binding row, the Closure revision row, one sentence after the paragraph on revision02).

- **S86R4-01, the control plane's own defect.** The edit of revision04 exempted every `CI run`, so four sentences that name who executes integration passed; the reviewer measured it. The edit now exempts `run` only in `CI run of`, and a second edit adds one red sentence to the test, so that a wider exemption is red.
- **S86R4-02.** Decision 15 no longer states the publication commit as a fact of the dispatch base.
- **S86R4-03.** The control plane's full-suite run before the read-back is a named step of the completion section, FS0, with its pass condition.
- **S86R4-04.** A tenth entry of `not_built` tells the owner that a governance check was narrowed and why; the first nine entries are byte for byte those the owner confirmed.
- **The two choices the control plane asked about:** the fix is in the test and not in the reference, and the state row `CONVERGENCE_REPLANNED` is lawful (the reviewer names ticket 83's revision07 as the precedent). The change is not a reopening of ticket 58.
- **Seat token use:** the review seat processed 16354311 tokens and wrote 76497, against 23000000 and 110000.

## FS0 and the read-back of revision05 (2026-12-21)

**FS0** (the leaf's completion section, before the read-back): `python -m pytest tests -q -p no:cacheprovider` under the host lock, in a disposable clone of `ed45441aa613ed2f1f4c1fa2f4e2bea6720b862d` with the two edits of `tests/test_governance_consistency.py` applied from bundle `86-2`. Last line: `1 failed, 3659 passed, 8 skipped, 7 warnings, 6131 subtests passed in 2967.15s (0:49:27)`. The one failure is `tests/test_atomic_conditional_replace_capability.py::test_acr2_linux_requires_an_actual_linux_kernel_and_backend`, the single failure of F0 in the first seat's capture, so the failures are a subset of F0's. The capture is in the control plane's scratch directory, not tracked. An earlier run of the control plane with revision04's wider edit was stopped when the review's fix arrived and counts for nothing.

**Frozen.** Bundle `86-2`: `base` `5308af344368c8ca2591af842973dbf8a5cd7517` (the commit of `cp/wave3` that holds the leaf of revision05, `CONVERGENCE_REPLANNED`, and the bundle), `branch` `cp/wave3-86-release2`; manifest sha256 `a4f013a12d6cd35ab128207c794559b2de7277bd46f69fe0a4cf0ffbef17a0ba`; the base's lint gives `LINT PASS`.

**The read-back** was made by `spec_bundle_readback.py show`: `READBACK WRITTEN sha256=60ffd26e76a7019562279c983bbe03fcb6e45b902950a21627f52db8ee1d52de` (`.worktrees/86-readback/READBACK-86-2.md`, not tracked: 60 lines, 6757 bytes). Against the read-back of revision03 that the owner confirmed it differs in the title and the ticket line (revision 5), the line on ownership ("重新規劃票 86：這張票還沒整合過（基準提交裡票的狀態列寫 CONVERGENCE\_REPLANNED，沒有重開註記）"), the manifest's digest, the base, the count of rows, and one added row, N10; every other line is the same.

## Read-back of revision05 (the owner's answer, 2026-12-22)

The message to the owner held the file, a table of what differs from the read-back confirmed on 2026-12-21 (the line on ownership, the digest, the base, the tenth entry of what is not built, quoted whole), the result of FS0 and of RED0, and a paragraph on the owner's "A" of order item 0ag: the step it covers did not change, so the control plane carries it over and asked the owner to say so if that should change. It said first that any reply counts as the confirmation and is quoted word for word. The owner answered on two lines: "派" (the line ends in one space) and "票87再說一次，說仔細。" (`REQ-20261120-044`, row "Owner answer 2026-12-22 (the read-back of ticket 86 revision05, "派")"; order item 0ah, with the control plane's reading). The second line asks for the open question of ticket 87 again and in more detail; it asks for no change of this bundle.

## Dispatch of revision05

**The confirmation record** `doc/handoffs/2026/workflow-governance/bundle/86-2.confirmation.json` was written by `spec_bundle_readback.py record` from the read-back file the owner was given, an answer file holding the owner's reply byte for byte (two lines, the first ending in a space, no final line break), the date, the requirement file and the row: `RECORD WRITTEN sha256=a4f013a12d6cd35ab128207c794559b2de7277bd46f69fe0a4cf0ffbef17a0ba`. The record's own sha256 is `51bb6dfe40ebb13ebbe3924b77774c7f9928f540d01cd6f5082f189285b383fd`. Bundle `86-1` and its record are unchanged.

**The worktree.** The control plane made `.worktrees/86-release2` on the new branch `cp/wave3-86-release2` at the base `5308af344368c8ca2591af842973dbf8a5cd7517` and changed nothing in it. The first seat's worktree `.worktrees/86-release` and its branch stay as they were returned; nothing is merged from them.

**RED0** (the control plane, before the read-back): the base runner's `red` on the frozen bundle `86-2`, with the new worktree, in a scratch directory of the control plane: `9 failed`, `RED VALID`, exit 0; the worktree is clean after it. The capture is in `.worktrees/86-cp2-out/`, not tracked.

**The state row** of the leaf is `IN_PROGRESS` with the manifest's digest, and the bundle lint with `--ticket` passes.

**The dispatch file** is `doc/handoffs/2026/workflow-governance/dispatch/JAS-86-2.yaml` (`dispatch_lint.py`: `LINT PASS`): `JAS-86-1.yaml` with the revision, the bundle, the manifest's digest, the worktree, the base, the out and scratch directories, the run id `JAS86-2` and the branch of this dispatch. Three lines are new and are the control plane's: decision 15 among what is read first; that the local ref `refs/heads/publication-0.6.0` already exists from the first run and the generator sets it again (the generator ends in `git update-ref`, which replaces it); and that the two edits of `tests/test_governance_consistency.py` are applied by `install` and no other byte of that file changes. Before the seat was started the control plane looked up the provider's current models (order item 0x, 2026-12-22): no newer model in the seat's tier, no change proposed.
