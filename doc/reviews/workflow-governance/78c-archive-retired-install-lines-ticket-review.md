# Ticket 78c — rule-only review before dispatch

Ticket: `modules/tickets/workflow-governance/78c-archive-retired-install-lines.md`. Process tier: strict. A rule-only review is outside the `CodeReview.md` §5 count. Under the strict tier, the next revision applies the reviewer's exact fixes, and there is no third round (L-19).

Revision01 was drafted for the control plane by a seat, from the read-only inventory at `2b38552a` and the owner decisions of 2026-12-01, and committed by the control plane at `816a45a4`.

## Revision01 (commit `816a45a4`), independent `ticket-review` seat

**verdict: CHANGES_REQUESTED**

The seat changed nothing in the repository. It applied every edit in a disposable `--no-hardlinks` clone, ran its checks there and removed the clone.

It found correct:
- **Boundary and gate.** All 44 `modify` paths exist, both `create` paths are absent and both `delete` paths exist; `read_boundary` reports `DECLARED`, and `evaluate_changes` over the applied candidate admits all 48 changes. No changed path is in the published payload.
- **Edits.** All 54 old blocks occur once, also in sequence; D1 is 44 `M` plus 2 `R100`; both archived blobs are unchanged; all eight recomputed LF SHA-256 values match.
- **References.** No active document cites a moved SPEC path after the edits, except the verbatim decision row of `REQ-20261103-043`; the link check finds only the four links inside the archived installer SPEC, which the ticket names.
- **Tests in the clone,** one at a time, all passing: `test_governance_consistency`, `test_plugin_payload_boundary`, `test_wayfinder_gap`, the ticket-status, template, gate, registered-failure, target-document, control-plane and publication tests; `mypy --strict` clean; V1 `verified e08e82d3…`. All ten TDD 2 cases turn their named tests red.
- **The new retired term** matches every deleted module of tickets 78 and 78b except `live_uninstall_composition`, and the five staging packages; it matches no kept module and never names another project.
- **The state rows, ADRs, contexts and `ci/README.md`** match each leaf's own record and the owner's decisions.
- **`REQ-20261103-043`.** The seat edits only the change-record scope row, which is not a decision row (ticket 68 changed the same row); it does not conflict with rows the control plane appends, and X1 guards that no decision row changes.

| id | severity | finding | revision02 |
| --- | --- | --- | --- |
| S78cR-01 | major | The historical source was the last commit that changed each SPEC (`bc895ad2`), not the last commit with the SPEC at its active path, as `requirement-lineage.md` defines it and ticket 68 used | The reviewer's text: the baseline `<B>` of the dispatch, filled at dispatch |
| S78cR-02 | minor | ADR-004 and ADR-005 cited the "A", "A", "A" row, which decides only ADR-006 and ADR-038 | The reviewer's texts in Edits 4.1, 4.2 and 4.10 |
| S78cR-03 | minor | A new section "Historical contexts outside the partitions" implied a complete list it did not give | The reviewer's one line |
| S78cR-04 | minor | Keeping the revisions was justified by a wrong reason | The reviewer's text |
| S78cR-05 | low | "Owner-kept" was said of the README sentence; no owner row says so | The reviewer's four texts |
| S78cR-06 | low | The term also names ticket 78's modules, which no source covered | The reviewer's sentence |
| S78cR-07 | low | An empty line inside `ONE_TERM_SAMPLES` | The reviewer's block |
| S78cR-08 | low | Four additions no owner row asks for (Edits 9.1, 9.2, a paragraph of 6.1, Edit 10.4); "No change required" | Not applied: the reviewer requires no change, and dropping Edits 9.1 and 9.2 alone would leave the "Not in this ticket" line that relies on the closing notes untrue |

Revision02 applies the reviewer's texts word for word, with two differences of form. In S78cR-01 the two `<B>` replacements are made only in the rows of Edit 2.1; item 1's sentence that names the blobs at `bc895ad2` stays, as a statement of where the blob ids were read. In S78cR-06 the appended clause is placed before the bullet's closing period.

## Read-back and dispatch

On 2026-12-01 the control plane gave the owner the plain-language read-back of revision02 (what is archived, what is marked superseded or corrected, what stays in place, what the owner will see, what is not in the ticket, and how it is dispatched). On 2026-12-02 the owner answered "判" and, on the next line, "派"; the control plane read the first as a stray keystroke and the second as the confirmation. Revision02 was dispatched as `doc/handoffs/2026/workflow-governance/dispatch/JAS-78c-1.yaml` to an `implementation-standard` seat (model `claude-sonnet-5-5`, effort `high`) in `.worktrees/78c-archive`, from base `a747b0b6`, whose full SHA is the `<B>` of Edit 2.1.
