# Ticket 78 — rule-only review before dispatch

Ticket: `modules/tickets/workflow-governance/78-retire-level2-live-install.md`. Process tier: strict. A rule-only review is outside the `CodeReview.md` §5 count. Under the strict tier, the next revision applies the reviewer's exact fixes, and there is no third round (L-19).

## Revision01 (commit `1cd4e030`), independent `ticket-review` seat

**verdict: CHANGES_REQUESTED**

The seat changed nothing. It ran read-only git, AST and mypy checks, and `--verify-only` once (`verified e08e82d3373547a5448040638fb22b1810dc9cf3`, exit 0).

It found correct:
- **The boundary block.** All 51 paths are tracked and the 7 directory prefixes exist. The 40 deletions match the decision rows. Nothing from the older installer line is in the list.
- **No kept file breaks.** It searched the whole tree outside `doc/` and `modules/` by word and by literal path. The only kept files that import or read a deleted path are the ones the ticket edits. `ci/acceptance/lifecycle.py` uses only the v0.4.9 release assets.
- **The older installer line.** An AST import closure from `__init__.py`, the three gates, `refusal_guidance` and `plugin_publication` reaches no deleted module. The gates and their tests import only `JohnnyRootLayout`.
- **The quoted texts.** Every quoted old text exists once in the named file.
- **The registered rows and the counts** (1 Windows and 185 Linux at baseline, 1 and 181 after).
- **The mutations** of TDD 2.
- **The payload claim** and the template fields.

| id | severity | finding | revision02 |
| --- | --- | --- | --- |
| S78R-01 | blocking | `test_every_failure_enum_in_the_library_is_covered_or_uncovered` asserts 13 discovered and 10 uncovered enums; after the deletions they are 9 and 6, and the ticket did not say so | Item 5 gives both replacement lines exactly |
| S78R-02 | major | R1 was incomplete: `test_plugin_payload_boundary.py` still names `windows_package_manifest` in its docstring and in a third test of `ManifestIndependenceTests` | Item 8 removes the whole class and the docstring paragraph; R1 names the sixteen stems and the two allowed lines |
| S78R-03 | major | `mypy --strict` on `test_runtime_dependency_lock.py` cannot exit 0: a baseline error at line 135 stays | Item 6 adds `assert declaration is not None` above the indexing line |
| S78R-04 | minor | G1 would still print the two section comments inside `GUIDANCE` | Item 4 removes them |
| S78R-05 | minor | "No other byte changes" could not hold: the new last Linux row loses its comma | Item 9 says so and keeps the file valid JSON |
| S78R-06 | minor | V1 named a command ticket 77 does not run | TDD 4 and V1 give the full `--verify-only` command |
| S78R-07 | minor | Dead imports (`json`, `subprocess`) and a stale comment in `test_refusal_guidance.py` | Item 5 removes them and gives the comment line |
| S78R-08 | minor | `ci/README.md` still described the deleted bundle-builder test as existing | Item 10 gives both replacement texts |
| S78R-09 | low | Stale text in the `ClassificationAudit` docstring and an `audit_classification` comment | Item 4 gives both replacement texts |
| S78R-10 | low | Two test-module docstrings named what is removed | Items 3 and 6 give the new first lines |
| S78R-11 | low | "five test files" against four `modify` lines | "four test files" |
| S78R-12 | low | The change-log row sat in a code span holding backticks | Item 12 puts the row in a `text` fence |
| S78R-13 | low | TDD 2 named the red test for one case only | Each case names its test |
| S78R-14 | low (note) | `ci/README.md` lines 68 and 70 were stale before this ticket and now contradict the count | Not changed in 78; left for the later documents-only ticket |

Revision02 applies the reviewer's texts word for word, with one difference of form: in S78R-07 the comment line is quoted as a double-backtick code span, because it holds backticks of its own; the text is the reviewer's.

## Read-back and dispatch

On 2026-12-01 the control plane gave the owner the plain-language read-back of revision02 (what is deleted, what changes, what the owner will see, what does not happen, and how it is dispatched); the owner answered "可以". Revision02 was dispatched as `doc/handoffs/2026/workflow-governance/dispatch/JAS-78-1.yaml` (dispatch lint PASS) to an `implementation-standard` seat in `.worktrees/78-level2`, from base `378394de`.
