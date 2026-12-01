# Ticket 78b — rule-only review before dispatch

Ticket: `modules/tickets/workflow-governance/78b-retire-older-installer-line.md`. Process tier: strict. A rule-only review is outside the `CodeReview.md` §5 count. Under the strict tier, the next revision applies the reviewer's exact fixes, and there is no third round (L-19).

## Revision01 (commit `d9384094`), independent `ticket-review` seat

**verdict: CHANGES_REQUESTED**

The seat changed nothing in the repository. It applied the ticket in a disposable `--no-hardlinks` clone under `.worktrees/78b-rule-scratch/`, ran its checks there and removed the clone.

It found correct:
- **The boundary block.** All 117 lines name tracked paths. An AST import graph matches the delete list exactly: the 24 library deletions are the 20 modules `__init__.py` loads minus `contracts.py` and `runtime_contracts.py`, plus the 6 that depend on them; the 32 test files are those importing that set, the staging packages or names the package exports; the 26 staging files are the five packages.
- **No kept file breaks.** No kept `.py` file imports a deleted module, a staging package or an exported name, or names one in a string; the R1 greps print nothing at the candidate.
- **The two contract modules** are needed and still import.
- **The new `__init__.py`** passes `mypy --strict`; the package import, every kept module, `plugin_publication --help` and V1 (`verified e08e82d3373547a5448040638fb22b1810dc9cf3`, exit 0) pass. `pytest --collect-only` collects 3066 tests with no error, and the test files TDD 1 and 4 name pass at the candidate.
- **The five TDD 2 mutations** turn the named tests red.
- **The new README**, the quoted old texts, `registered-failures.json` (178 Linux rows in 21 of the 32 files; the kept rows as item 4 says), the payload claim and the template fields.

| id | severity | finding | revision02 |
| --- | --- | --- | --- |
| S78bR-01 | blocking | Workflow-governance 06 and 09 were integrated (each leaf's 完成回寫 says "經 `admit_document_mutation` 判為 `INTEGRATED`", its `johnny-status` block says `state = DONE`, and the fix commits `23151b0b` and `827d4456` are ancestors of HEAD); only their table state rows say `IN_PROGRESS`. The decision row started from a wrong fact for them, and item 6 would have written a false history into their state rows | The control plane checked it and asked the owner again; the owner chose "A（建議）：78b 不碰" (REQ-043, second correction of 2026-12-01). The boundary, 責任邊界, 禁止修改, decision bullet 2, item 6 and "Not in this ticket" take the reviewer's texts |
| S78bR-02 | minor | The new README left out five kept modules | Item 3's block gains the reviewer's four lines |
| S78bR-03 | low | `ci/README.md`'s opening sentence of section "Linux runner" no longer fits three environment rows | "Not in this ticket" names it for the documents-only ticket |
| S78bR-04 | low | The CI evidence named two of the checker's three mismatch codes | The reviewer's sentence |

Revision02 applies the reviewer's texts word for word. In S78bR-01 the placeholders `<date>` and `<owner's answer>` are filled with `2026-12-01` and `"A（建議）：78b 不碰"`.

**The control plane's error.** Twice on 2026-12-01 the control plane put a question to the owner that started from a wrong fact: it took the table state rows of old tickets as their state, without reading each leaf's 完成回寫 and `johnny-status` block. The first time it found the error itself (05B4B2B and 05C2C3); the second time this review found it (06 and 09). Both are recorded as corrections in the decision row, with the owner's answers.

## Read-back and dispatch

On 2026-12-01 the control plane gave the owner the plain-language read-back of revision02 (what is deleted, what changes, what stays, what the owner will see, what does not happen, and how it is dispatched); the owner answered "派". Revision02 was dispatched as `doc/handoffs/2026/workflow-governance/dispatch/JAS-78b-1.yaml` to an `implementation-standard` seat (model `claude-sonnet-5-5`, effort `high`) in `.worktrees/78b-installer`, from base `665679b3`.
