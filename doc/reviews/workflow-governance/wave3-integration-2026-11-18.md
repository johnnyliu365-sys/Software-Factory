# Wave 3 integration record (from 2026-11-18)

Integrations of REQ-20261103-043 wave 3 onto `cp/wave3`, by hand, in the wave-2 pattern:

1. a fresh clone with `transfer.fsckObjects`, `--no-hardlinks` and `core.autocrlf=false`;
2. a check that the fetched branch tip equals the approved candidate;
3. `merge --no-ff`, with the tip as the first parent and the candidate as the second (owner decision 2026-11-07 "1.A");
4. the full suite under the host lock;
5. a fast-forward push and the CI readback.

## Tickets 65 and 69 (2026-11-18 to 2026-11-19)

| Ticket | Approved candidate | Approval | Integration commit |
| --- | --- | --- | --- |
| 65 retire the flow engine, the private router, the profile and the router telemetry | `b185dea9` | revision02 correction review `APPROVED` | `361ba136` |
| 69 token use per seat | `7cc0e08f` | revision01 correction review `CONVERGENCE_REVIEW_REQUIRED`, disposition `APPROVED` under rule B (S69-07, S69-08 carried) | `9b746c97` |

Integration clone: `C:/Temp/claude/jas-integ65`.

- **First run:** ticket 65 was merged alone on `dc4cc524`, and the full suite ran under the host lock: 5 failed, 3535 passed, 32 skipped. Every failure is a base name, so zero new red.
- **The tip moved:** before the push, the control plane pushed two docs-only commits (`369d6844`, `d4e432b5`), so the tip moved. Both merges were redone in order on `d4e432b5`: 65 as `361ba136`, then 69 as `9b746c97`.
- **Second run:** the full suite ran again on `9b746c97` under the host lock: 5 failed, 3628 passed, 32 skipped. Every failure is a base name, so zero new red.

| Check | Result |
| --- | --- |
| Pushed | `cp/wave3` at `9b746c97`, a fast-forward from `d4e432b5` |
| CI readback | run 44342660977 on `9b746c97`: `test (linux)` and `test (windows)` both `success` |

## USAGE cells (readiness criterion 5)

After integration, the control plane appended one `USAGE` cell per seat to each returned receipt. The script is `append_usage.py`, and it keeps the receipt as returned in `RETURN.as-returned.md`. The values are the host-reported usage, summed per unique message id, and they are the same values as in each review record.

- **P9 is not rerun** on a receipt that holds `USAGE` cells. That is the rule of ticket 69, S69-07.
- **E1 is rerun with the integrated `evidence_gate.py`:**

  | Receipt | sha256 after append | E1 with USAGE |
  | --- | --- | --- |
  | `.worktrees/65-retire-engine-and-private-router-out/RETURN.md` | `087fb799578ae1c46c1fa2303c5078c7cf8be6249bf1cd55006cbd722775aa9a` | exit 0, `cells=6 defects=0` |
  | `.worktrees/69-token-use-per-seat-out/RETURN.md` | `67f5f45a33bf99fe909ea905c637139a71dccb4422c2a58739666d8d69bab7ab` | exit 0, `cells=7 defects=0` |

- **`usage_report.py`** was run over both receipts with `template/doc/handoffs/governance/usage-expectation.TEMPLATE.json`, the values the owner confirmed on 2026-11-18 ("1A"). It exits 1:

  ```text
  seat:implementation-standard/65-impl implementation-standard output=88467 processed=23263970 WITHIN
  seat:ticket-review/65-rev02 ticket-review output=91014 processed=24146363 OVER_PROCESSED
  seat:implementation-standard/69-impl implementation-standard output=149575 processed=41813298 OVER_OUTPUT,OVER_PROCESSED
  seat:ticket-review/69-rev01 ticket-review output=97780 processed=17044392 WITHIN
  ```

  Each seat over its expectation is explained in its review record. Being over does not block integration (owner decision 2026-11-18 "1A").

## Ticket 72 (2026-11-19)

| Ticket | Approved candidate | Approval | Integration commit |
| --- | --- | --- | --- |
| 72 dispatch lint: one action per line | `8c770265` | revision01 correction review `CONVERGENCE_REVIEW_REQUIRED`, disposition `APPROVED` under rule B (S72-05, S72-06 carried) | `fa4019fa` |

The integration clone `C:/Temp/claude/jas-integ-72` was made from `1d4145ea`, using the integration script `integ_one.sh`.

| Check | Result |
| --- | --- |
| Full suite in the integration clone under the host lock | 5 failed, 3644 passed, 32 skipped; every failure is a base name, so zero new red |
| Pushed | `cp/wave3` at `fa4019fa`, a fast-forward from `1d4145ea` |
| CI readback | run 44381596401 on `fa4019fa`: `test (linux)` and `test (windows)` both `success` |
| USAGE | two cells were appended to `.worktrees/72-lint-out/RETURN.md` (sha256 `d3919b8941fef7e8502b0574078ca373509019464b42a4c29739c12c5f8c893d`); E1 gives exit 0 (`cells=7 defects=0`); `usage_report.py` gives exit 0 with both seats `WITHIN` |

From this integration onward, the control plane writes dispatches to the new R5: one action per line, with literal payloads in backticks and each enumerated item as its own list item (S72-05).

## Tickets 68 and 66 (2026-11-19)

| Ticket | Approved candidate | Approval | Integration commit |
| --- | --- | --- | --- |
| 68 archive the router-era SPECs, SPEC archive rule, ADRs superseded | `c3ecdd6b` | revision01 correction review `APPROVED` | `8c4e9a77` |
| 66 retire the cross-lifetime bridge | `2d11118c` | revision01 correction review `APPROVED` | `cded7a27` |

The integration clone `C:/Temp/claude/jas-integ-6866` was made from `8b82a2b1`. Both candidates were merged in order. `REQ-20261103-043.md` merged automatically, without a conflict.

| Check | Result |
| --- | --- |
| Full suite on `cded7a27` in the integration clone under the host lock | 5 failed, 3140 passed, 22 skipped; every failure is a base name, so zero new red |
| Pushed | `cp/wave3` at `cded7a27`, a fast-forward from `8b82a2b1` |
| CI readback | run 44390034272 on `cded7a27`: `test (linux)` and `test (windows)` both `success` |
| USAGE, ticket 68 | `.worktrees/68-archive-specs-out/RETURN.md` (sha256 `61da8e6790ca0334f6b3d7c2b6b938c766f1b6223eb483f02fbd8d755371c2a5`); E1 with L1 required gives exit 0 (`cells=8 defects=0`); both seats `WITHIN` |
| USAGE, ticket 66 | `.worktrees/66-retire-bridge-out/RETURN.md` (sha256 `91b44069dd9251f760194cfbea21c0b50a20c7d4132c30bafe64a57d13625365`); E1 gives exit 0 (`cells=6 defects=0`); the implementation seat is `OVER_PROCESSED` and the review seat is `OVER_OUTPUT,OVER_PROCESSED`, both explained in the review record |

The suite now holds 3140 passed tests, down from 3644 at ticket 72. The tests that ticket 66 retires account for the difference.

## Ticket 70 (2026-11-19)

| Ticket | Approved candidate | Approval | Integration commit |
| --- | --- | --- | --- |
| 70 wave-2 template follow-ups, tracked-path length cap | `548665e5` | revision02 correction review `CONVERGENCE_REVIEW_REQUIRED`, disposition `APPROVED` under rule B (S70-05 to S70-07 carried) | `277aa80b` |

The integration clone `C:/Temp/claude/jas-integ-70` was made from `68ace49c`.

| Check | Result |
| --- | --- |
| Full suite under the host lock | 5 failed, 3171 passed, 22 skipped; every failure is a base name, so zero new red |
| Pushed | `cp/wave3` at `277aa80b`, a fast-forward from `68ace49c` |
| CI readback | run 44396032169 on `277aa80b`: `test (linux)` and `test (windows)` both `success` |
| USAGE | `.worktrees/70-templates-out/RETURN.md` (sha256 `de3fb29e913e884922770c02df7d651560acb1d0640ca6ca8fb774d74bf0484c`); E1 gives exit 0 (`cells=6 defects=0`); the implementation seat is `OVER_PROCESSED`, explained in the review record, and the review seat is `WITHIN` |


## Ticket 67 (2026-11-19)

| Ticket | Approved candidate | Approval | Integration commit |
| --- | --- | --- | --- |
| 67 governance documents name no retired surface; exclusive-file-lock restored | `0f621d9c` | revision04 correction review `APPROVED` | `b97077e6` |

The integration clone `C:/Temp/claude/jas-integ-67` was made from `2b787737`.

| Check | Result |
| --- | --- |
| Full suite under the host lock | 5 failed, 3224 passed, 22 skipped; every failure is a base name, so zero new red |
| Pushed | `cp/wave3` at `b97077e6`, a fast-forward from `2b787737` |
| CI readback | run 44455722140 on `b97077e6`: `test (linux)` and `test (windows)` both `success` |
| USAGE | `.worktrees/67-doc-sweep-out-c1/RETURN.md` (sha256 `630e88285879fccbe6fa37dda73f08bb7bc0337a7396c90d40f4a953b167b837`) with both seats' cells; E1 gives exit 0 (`cells=8 defects=0`); `usage_report.py` gives the implementation seat `OVER_OUTPUT,OVER_PROCESSED` and the review seat `WITHIN`, exit 1, explained in the review record. The first-pass receipt `.worktrees/67-doc-sweep-out/RETURN.md` (sha256 `3093251db52aa9274555c29ed5eb9a8b354b930cab31c7c8396c34308c3aad2d`) is kept beside it. |

After the integration, the control plane rebased its four unpushed ticket-76 commits onto `b97077e6` before pushing them. The content is unchanged; the old and new commit identifiers are mapped in the ticket-76 review record.

## Ticket 74 (2026-11-19)

| Ticket | Approved candidate | Approval | Integration commit |
| --- | --- | --- | --- |
| 74 wave-3 rule texts at named anchors | `4943d76c` | revision04 initial review `APPROVED` (S74-01 to S74-05 recorded and carried) | `f257bffa` |

The integration clone `C:/Temp/claude/jas-integ-74` was made from `ef87d8ac`.

| Check | Result |
| --- | --- |
| Full suite under the host lock | 5 failed, 3240 passed, 22 skipped; every failure is a base name, so zero new red |
| Pushed | `cp/wave3` at `f257bffa`, a fast-forward from `ef87d8ac` |
| CI readback | run 44474507317 on `f257bffa`: `test (linux)` and `test (windows)` both `success` |
| USAGE | `.worktrees/74-rule-texts-out/RETURN.md` (sha256 `b2c33f235f1420c0add13989e551a3b2bef0f273757abea9e509eb583ab4367c`) with both seats' cells; E1 gives exit 0 (`cells=7 defects=0`); `usage_report.py` gives both seats `WITHIN`, exit 0 |

## Ticket 75 (2026-11-19)

| Ticket | Approved candidate | Approval | Integration commit |
| --- | --- | --- | --- |
| 75 the repository's own ticket template follows the harness; dispatch lint R7 checks the dispatch digest | `dd10fca6` | revision03 initial review `APPROVED` (S75-01 and S75-02 recorded) | `aa5d1d0d` |

The integration clone `C:/Temp/claude/jas-integ-75` was made from `f42444a4`.

| Check | Result |
| --- | --- |
| Full suite under the host lock | 5 failed, 3274 passed, 22 skipped; every failure is a base name, so zero new red |
| Pushed | `cp/wave3` at `aa5d1d0d`, a fast-forward from `f42444a4` |
| CI readback | run 44491650931 on `aa5d1d0d`: `test (linux)` and `test (windows)` both `success` |
| USAGE | `.worktrees/75-own-tickets-out/RETURN.md` (sha256 `7b0c3410630ec48be10a1032235af7a7ec54bb2b01f6466e7964114a4b7300c5`) with both seats' cells; E1 gives exit 0 (`cells=7 defects=0`); `usage_report.py` gives both seats `WITHIN`, exit 0 |

From this integration on, the control plane lints every dispatch with `--ticket` before it goes out.

## Ticket 76 (2026-11-19)

| Ticket | Approved candidate | Approval | Integration commit |
| --- | --- | --- | --- |
| 76 seat model and effort bound to the profile; USAGE effort line; mismatch verdicts; dispatch lint R8 | `78810fa6` | revision03 initial review `APPROVED` (S76-01 to S76-05 recorded) | `82a250a8` |

The integration clone `C:/Temp/claude/jas-integ-76` was made from `ecb66083`.

| Check | Result |
| --- | --- |
| Full suite under the host lock | 5 failed, 3335 passed, 22 skipped; every failure is a base name, so zero new red |
| Pushed | `cp/wave3` at `82a250a8`, a fast-forward from `ecb66083` |
| CI readback | run 44505684582 on `82a250a8`: `test (linux)` and `test (windows)` both `success` |
| USAGE | `.worktrees/76-seat-binding-out/RETURN.md` (sha256 `15119b07b26f8b5dfdb3a448381f0ccd4cf520dc01a76c51310bba292df467c6`) with both seats' cells, each with an `effort:` line read from the host transcript. E1 with the integrated gate gives exit 0 (`cells=7 defects=0`). The integrated `usage_report.py`, run with the repository's own `doc/handoffs/2026/workflow-governance/usage-expectation.json`, gives `model=claude-sonnet-5-5 effort=high … WITHIN` and `model=claude-opus-5-5 effort=high … WITHIN`, exit 0. |

From this integration on, every USAGE cell the control plane appends carries the seat's effort, and every usage report runs with the repository's own expectation file.

## Ticket 73 (2026-11-20)

| Ticket | Approved candidate | Approval | Integration commit |
| --- | --- | --- | --- |
| 73 rework-record block and `rework_report.py`; the wave-3 code-review records backfilled | `b5121ee0` | revision03 correction review `APPROVED` (S73-01 and S73-03 carried to wave 4) | `3cd4bf5d` |

The integration clone `C:/Temp/claude/jas-integ-73` was made from `7b25dabd`.

| Check | Result |
| --- | --- |
| Full suite under the host lock | 5 failed, 3398 passed, 22 skipped; every failure is a base name, so zero new red |
| Pushed | `cp/wave3` at `3cd4bf5d`, a fast-forward from `7b25dabd` |
| CI readback | run 44608980985 on `3cd4bf5d`: `test (linux)` and `test (windows)` both `success` |
| USAGE | `.worktrees/73-rework-out-c1/RETURN.md` (sha256 `a98b9bb4711f9484bb6311cf618ed4bf87e4d8958fecac4973edc0137b5f624a`) with both seats' cells and `effort:` lines; E1 gives exit 0 (`cells=8 defects=0`); `usage_report.py` with the repository's expectation gives the implementation seat `OVER_PROCESSED` and the review seat `WITHIN`, explained in the review record |
| Rework report, first run on the integrated tree | over the wave-3 code-review records: `TOTAL tickets=11 rounds=21 CONTROL_PLANE_RULE=5 RETURN_UNTRUE=2 DESIGN_UNFORESEEN=2 IMPLEMENTATION_DETAIL=8`, exit 0 |

## Ticket 79 (2026-11-26)

| Ticket | Approved candidate | Approval | Integration commit |
| --- | --- | --- | --- |
| 79 a read-only question goes straight to its leaf | `74b637d5` | revision03 correction review `APPROVED` (S79-02 and S79-03 carried as out-of-scope hardening) | `41477f90` |

The integration clone `C:/Temp/claude/jas-integ-79` was made from `35298bdf`.

| Check | Result |
| --- | --- |
| Full suite under the host lock | 5 failed, 3419 passed, 22 skipped; every failure is a base name, so zero new red |
| Pushed | `cp/wave3` at `41477f90`, a fast-forward from `35298bdf` |
| CI readback | run 45662753511 on `41477f90`: `test (linux)` and `test (windows)` both `success` |
| USAGE | `.worktrees/79-lookup-out/RETURN.md` (sha256 `9b7c176825b5b0821e7787c2f9c830eb7420dcc6fd95cb05b16215842d226704`) with both seats' cells and `effort:` lines; E1 gives exit 0 (`cells=6 defects=0`); `usage_report.py` with the repository's expectation gives both seats `WITHIN`, exit 0 |
| Rework report over the wave-3 code-review records | `TOTAL tickets=12 rounds=23 CONTROL_PLANE_RULE=5 RETURN_UNTRUE=3 DESIGN_UNFORESEEN=2 IMPLEMENTATION_DETAIL=8`, exit 0 |

## Ticket 71 (2026-11-26)

| Ticket | Approved candidate | Approval | Integration commit |
| --- | --- | --- | --- |
| 71 publication 0.5.0 as Software Factory | `824d00b9` | revision05 correction review `CONVERGENCE_REVIEW_REQUIRED`, disposition `APPROVED` under rule B (S71-02 to S71-04 carried) | `f53ecc6a` |

The integration clone `C:/Temp/claude/jas-integ-71` was made from `4ddea536`.

| Check | Result |
| --- | --- |
| Full suite under the host lock | 5 failed, 3430 passed, 22 skipped. Every failure is a base name, so zero new red. The four publication tests and `test_the_pinned_sha_exists` fail here because the clone has no local `refs/heads/publication-0.5.0`; they stay registered until the anchor is pushed |
| Pushed | `cp/wave3` at `f53ecc6a`, a fast-forward from `4ddea536` |
| CI readback | run 45680692755 on `f53ecc6a`: `test (linux)` and `test (windows)` both `success` |
| Publication commit | `d355b4a26336cebbe4e8e28650ce0120d4c39a13`, named by the local ref `refs/heads/publication-0.5.0` and pinned by the development `marketplace.json`; not pushed; the publication repository is untouched |
| Local test marketplace | `C:/Temp/claude/sf-050-local/`, its plugin tree equal to the extracted publication commit |
| USAGE | `.worktrees/71-publication-out/RETURN.md` (sha256 `2c7f81fbba33346a606a8dd8442d76829aa0531c4bdbe21d4636acdca8a5a5c7`) with both seats' cells and `effort:` lines; E1 gives exit 0 (`cells=11 defects=0`); `usage_report.py` with the repository's expectation gives both seats `WITHIN`, exit 0 |
| Rework report over the wave-3 code-review records | `TOTAL tickets=13 rounds=25 CONTROL_PLANE_RULE=5 RETURN_UNTRUE=3 DESIGN_UNFORESEEN=2 IMPLEMENTATION_DETAIL=9`, exit 0 |

## Ticket 80 (2026-11-26)

| Ticket | Approved candidate | Approval | Integration commit |
| --- | --- | --- | --- |
| 80 a read-only lookup goes through the 流程索引 | `7ec1f539` | revision02 initial review `APPROVED` (S80-01 and S80-02 moved into ticket 81 by owner decision; S80-03 and S80-04 handled) | `72d035b6`, merged forward at `31f15b7c` |

The integration clone `C:/Temp/claude/jas-integ-80` was made from `4fe5a8ef`.

| Check | Result |
| --- | --- |
| Full suite under the host lock | 5 failed, 3442 passed, 22 skipped. Every failure is a base name, so zero new red |
| Merged forward | Three record-only commits (`12dc603c`, `57cd380d`, `cf504055`: ticket 81 text and its review record, REQ-043 and the ticket index) landed on `cp/wave3` during the run. They were merged into the integration as `31f15b7c`; CI covers that merge |
| CI readback | run 45753850263 on `31f15b7c`: `test (linux)` and `test (windows)` both `success` |
| Publication commit | `193777a7a8503d869c521425befc0d41ab323c28`, named by the local ref `refs/heads/publication-0.5.0` since 2026-11-26T02:42:39Z; not pushed |
| USAGE | `.worktrees/80-index-out/RETURN.md` (sha256 `bea46f0d25a437070c7884d3ea53f7822b2d662dfd21a068d03b6ff28fcc693b`) with both seats' cells and `effort:` lines; E1 gives exit 0 (`cells=10 defects=0`); `usage_report.py` gives both seats `WITHIN` |
| Rework report over the wave-3 code-review records | `TOTAL tickets=14 rounds=26 CONTROL_PLANE_RULE=5 RETURN_UNTRUE=3 DESIGN_UNFORESEEN=2 IMPLEMENTATION_DETAIL=9`, exit 0 |

## Tickets 81 and 77 (2026-11-26)

| Ticket | Approved candidate | Approval | Integration commit |
| --- | --- | --- | --- |
| 81 old and new do not fight; the first 流程索引 row narrowed with a tie-break | `d07bf53b` | revision04 initial review `APPROVED` (S81-01 carried to wave 4) | `c6ae03e9`, merged forward at `02e1691f` |
| 77 acceptance of 0.5.0 | `8cf1e387` | revision04 correction review `APPROVED` (S77-11, S77-16 and S77-17 carried to wave 4) | `e87bc5cb` |

| Check | Result |
| --- | --- |
| Full suite under the host lock | 81: 5 failed, 3459 passed. 77: 5 failed, 3524 passed. Every failure is a base name, so zero new red |
| Merged forward | One record commit (`f6decb64`, ticket 77's approval record) landed during the 81 run. It was merged into the integration as `02e1691f`; CI covers it |
| CI readback | run 45761709630 on `02e1691f` and run 45763761666 on `e87bc5cb`: `test (linux)` and `test (windows)` both `success` |
| Publication commit | `6d04fa6d0cf0c1e7134a312894adc219f44bf4a9`, named by the local ref `refs/heads/publication-0.5.0`; not pushed |
| Final local lifecycle | at `e87bc5cb` with `--expected-publication 6d04fa6d…`: exit 0, every verdict `PASS` (`77-acceptance-0-5-0-record.md`) |
| USAGE | 81: `.worktrees/81-coexist-out/RETURN.md` (sha256 `4e5976fa4032340abe6cfc82eea66786632fb95f1510ef5a2f71e66109de366c`), E1 `cells=11 defects=0`, both seats `WITHIN`. 77: `.worktrees/77-acceptance-out/RETURN.md` (sha256 `a47378c6e859f66a2371b52928a57ce25f94353a9c2458ab58890aa49b5ce18e`), E1 `cells=9 defects=0`, both seats `OVER_OUTPUT,OVER_PROCESSED`, explained in the 77 review record |
| Rework report over the wave-3 code-review records | `TOTAL tickets=16 rounds=32 CONTROL_PLANE_RULE=6 RETURN_UNTRUE=4 DESIGN_UNFORESEEN=4 IMPLEMENTATION_DETAIL=12`, exit 0 |

## Ticket 82 (2026-11-26)

| Ticket | Approved candidate | Approval | Integration commit |
| --- | --- | --- | --- |
| 82 the plugin's SessionStart hook points every session at its rules and the 流程索引, and stops a session that also lists the old plugin | `4be37a7a` | revision06 initial review `APPROVED`, no findings | `f0ba4995` |

| Check | Result |
| --- | --- |
| Full suite under the host lock | 5 failed, 3565 passed, 22 skipped. Every failure is a base name, so zero new red |
| Merged forward | none; the base `6f91e7b5` was still the tip of `cp/wave3` at push |
| CI readback | run 45800560207 on `f0ba4995`: `test (linux)` and `test (windows)` both `success` |
| Publication commit | `3ab86d439f236880db92648ab28724a626dc360b`, named by the local ref `refs/heads/publication-0.5.0` since 2026-11-26T09:10:07Z; not pushed |
| Final local lifecycle | at `f0ba4995` with `--expected-publication 3ab86d43…`: exit 0, every verdict `PASS` (`77-acceptance-0-5-0-record.md`) |
| USAGE | `.worktrees/82-hook-out/RETURN.md` (sha256 `1fdf8bdf3c869b5fc727caf7471a62409caaaa96886a8dc5f02c27c79e985560`), E1 `cells=11 defects=0`; both seats over one round's expectation because each ran three rounds by resumption, explained in the 82 review record |
| Rework report over the wave-3 code-review records | `TOTAL tickets=17 rounds=35 CONTROL_PLANE_RULE=6 RETURN_UNTRUE=4 DESIGN_UNFORESEEN=4 IMPLEMENTATION_DETAIL=12`, exit 0 |

## Ticket 82 revision08 (2026-11-26)

Revision06 was integrated at `f0ba4995`. The owner then found that the Codex desktop app does not ask to trust a changed hook and decided "A" (REQ-043); revision07 and revision08 reopen the ticket with the owner override recorded in it.

| Ticket | Approved candidate | Approval | Integration commit |
| --- | --- | --- | --- |
| 82 revision08: README section 4 sends a Codex user to the terminal once to trust the hook | `82cd82ab` | revision08 initial review `APPROVED` by a fresh review seat, no findings (N10 carried to wave 4) | `9f764a88`, merged forward at `3e54da2c` |

| Check | Result |
| --- | --- |
| Full suite under the host lock | 5 failed, 3565 passed, 22 skipped. Every failure is a base name, so zero new red |
| Merged forward | One record commit (`d8d15293`, REQ-044) landed on `cp/wave3` during the run. It was merged into the integration as `3e54da2c`; CI covers that merge |
| CI readback | run 45843976423 on `3e54da2c`: `test (linux)` and `test (windows)` both `success` |
| Publication commit | `e08e82d3373547a5448040638fb22b1810dc9cf3`, named by the local ref `refs/heads/publication-0.5.0` since 2026-11-26T13:54:19Z; not pushed |
| Final local lifecycle | at `3e54da2c` with `--expected-publication e08e82d3…`: exit 0, every verdict `PASS` (`77-acceptance-0-5-0-record.md`) |
| USAGE | `.worktrees/82-hook-out/RETURN.md` (sha256 `4160aef06bd827b4cb731576a314fec5821fb8b3a17f0fec67a40fefd3f87d0b`), E1 `cells=11 defects=0`; the implementation seat's row is a four-round total, and the fresh review seat is `WITHIN`, both explained in the 82 review record |
| Rework report over the wave-3 code-review records | `TOTAL tickets=17 rounds=36 CONTROL_PLANE_RULE=6 RETURN_UNTRUE=4 DESIGN_UNFORESEEN=4 IMPLEMENTATION_DETAIL=12`, exit 0 |

## Ticket 77 revision06 (2026-11-27)

Revision04 was integrated at `e87bc5cb`. The one cloud run (45920193720) failed at `build` because the acceptance workflow installed no Python package, and the owner decided "A" (REQ-043, 2026-11-27); revision05 and revision06 reopen the ticket with the owner override recorded in it.

| Ticket | Approved candidate | Approval | Integration commit |
| --- | --- | --- | --- |
| 77 revision06: the acceptance workflow installs `requirements-dev.txt`, the README sentence is corrected, the parity run is written down | `c983c6ef` | revision06 initial review `CHANGES_REQUESTED` on `ec0c06dc` (S77-18), correction review `APPROVED` (S77-20, S77-21 carried to wave 4) | `34583ba2` |

| Check | Result |
| --- | --- |
| Full suite under the host lock | 5 failed, 3569 passed, 22 skipped. Every failure is a base name, so zero new red |
| Merged forward | Nothing landed on `cp/wave3` during the run |
| CI readback | run 45935267364 on `34583ba2`: `test (linux)` and `test (windows)` both `success` |
| Publication commit | unchanged: `e08e82d3373547a5448040638fb22b1810dc9cf3`. The candidate changes `.github/`, `ci/` and `tests/` only, none of which is in the payload |
| USAGE | `.worktrees/77-acceptance-out/RETURN.md` (sha256 `bbdece1a2ffb57f714c519a1a5c690b3ca5af948d4799ada365a3ff51c39eab2`), E1 `cells=9 defects=0`; both seats `WITHIN`, by round in the 77 review record |
| Rework report over the wave-3 code-review records | `TOTAL tickets=17 rounds=38 CONTROL_PLANE_RULE=6 RETURN_UNTRUE=4 DESIGN_UNFORESEEN=4 IMPLEMENTATION_DETAIL=13`, exit 0 |
| Time | owner decision to integration: about 4 hours on 2026-11-27, of which the one-line correction round took about 1.5 hours (the seat's rerun of every cell, the correction review, this integration). REQ-044 T13 takes it as its baseline |

## Release of 0.5.0 (2026-11-27)

The steps are those of ticket 71's paragraph "The release, after review approval", with ticket 82's publication commit (`doc/runbooks/release.md`). Ticket 77's acceptance was met first: cloud run 45941477324, ten of ten `PASS` on `main` `fe0b1245` (`77-acceptance-0-5-0-record.md`, section "The cloud run"). Each push was shown to the owner with its rehearsal and the values to check, in a runnable block only once it could run (REQ-044 T4 rule (d)); the owner ran each one, and the control plane read the remote back.

| Step | What | Result, read back by the control plane |
| --- | --- | --- |
| 2 | The owner renamed the publication repository `Johnny_AI_Skill_publication` to `software-factory-plugin` | `gh repo view johnnyliu365-sys/software-factory-plugin`: public, `main` at `0b3afd36`, tags `plugin-v0.4.10` to `plugin-v0.4.14` |
| rule | `doc/runbooks/release.md`: no tag for the version, and the version greater than every tag | `git ls-remote --tags … "refs/tags/plugin-v*"` listed 0.4.10 to 0.4.14 and no `plugin-v0.5.0` |
| 3 | Tag `plugin-v0.5.0` pushed to the publication repository | `refs/tags/plugin-v0.5.0` is `e08e82d3373547a5448040638fb22b1810dc9cf3` (04:54:47Z) |
| 3 | The publication repository's `main`, by `--force-with-lease=refs/heads/main:0b3afd36…` | `refs/heads/main` is `e08e82d3…` (04:56:50Z); `plugin-v0.4.14` still names `0b3afd36` |
| 4 | Branch `marketplace` pushed to the publication repository | `refs/heads/marketplace` is `bc8a2d2d2155ebcf3f04770c37a4dd41662036d7` (04:57:36Z), a parentless commit whose tree holds only `.claude-plugin/marketplace.json`, the blob `385259b6615b42cec1e73d110af3c18521fa52ab` of the development `main`. The public raw URL of the README answered 200 with the same blob id |
| 5 | `refs/heads/publication-0.5.0` pushed to the development repository | `e08e82d3…` (05:01:03Z). The owner pressed the block twice; the second push printed `Everything up-to-date` |
| 6 | The development `main` fast-forwarded to `68afa9e22c555beedb6a8e49c630f1b9dce4f777` (CI run 45942826956 `success` on both jobs), and the annotated tag `v0.5.0` | `refs/heads/main` and `refs/tags/v0.5.0^{}` are `68afa9e2…`; the tag object is `2c48384ab7e9d1b540bbf7c6d66b59587513c0fa` (05:25:27Z) |
| 7 | Readback from a fresh clone made with `--no-hardlinks`: `v0.5.0` checked out, `git branch publication-0.5.0 origin/publication-0.5.0`, then `--verify-only --ref refs/heads/publication-0.5.0` | `verified e08e82d3373547a5448040638fb22b1810dc9cf3`, exit 0, porcelain empty |
| 8 | One smoke install through the public path, by the owner, following `doc/runbooks/install-guide-0.5.0.md` after removing the local-marketplace install and both cache folders | Passed on both hosts, below |
| 9 | The eight rows of the four publication tests removed from `ci/registered-failures.json` | commit `b602c87b`. CI run 45945688417 on `main` `68afa9e2`, started after the anchor push, reported `REGISTERED_NOW_PASSING` for 4 rows on Linux, as step 9 expects |

**The smoke install (step 8).** The control plane read the hosts' state afterwards; it read no credential file.

- **Claude Code.** `claude plugin list`: `software-factory@software-factory`, 0.5.0, scope user, enabled. The marketplace's source is the README's raw URL on the publication repository. The cache folder `…/cache/software-factory/software-factory/0.5.0` equals `git archive plugin-v0.5.0` in all 150 files once line endings are ignored (the host's Git wrote CRLF); it also holds the host's own `.in_use` markers. In a new session of the test project (Claude Code 2.1.325), the transcript holds the hook's text with the installed path in place of `${CLAUDE_PLUGIN_ROOT}`. To "P0 權限是什麼" the session read the plugin's `AGENTS.md` and answered from `P0：權限與所有權`, naming the file, the anchor `#p0-permissions` and the version 0.5.0; it looked for a target `AGENTS.md` by file name and did no keyword search.
- **Codex (0.172.0).** The marketplace's source is `https://github.com/johnnyliu365-sys/software-factory-plugin.git` with `ref = "marketplace"`. The installed copy is a clone at `e08e82d3373547a5448040638fb22b1810dc9cf3`, equal to the package once line endings are ignored. The plugin is enabled, and the hook has a trust record. `codex exec --skip-git-repo-check -s read-only "Answer exactly OK."` in the test project printed `hook: SessionStart Completed`. The owner did not show a Codex answer to the P0 question after this install; the earlier retest of the same package did (`77-acceptance-0-5-0-record.md`).
- **Seen on the way.** The session above ran Claude Code 2.1.325, the terminal has 2.1.332 and one terminal tab showed 2.1.316; the acceptance pins 2.1.332. `codex plugin list --json` did not return within two minutes when the control plane ran it without a terminal, so the Codex state was read from its configuration and cache instead.

**Not part of this release, carried.** The owner keeps the development repository public until three things are done (REQ-043, owner decision 2026-11-27 "A"): commits that change only documents do not run the suite; the two URLs of the development repository in `ci/acceptance/lifecycle.py` move or are retired; the install guide gets a home an outside installer can open. Installation by someone other than the owner (REQ-044 T18 measurement (3)) is the owner's next step.

**Outside install, first report (2026-11-27).** The owner passed on the output of an installer on another computer: the first command of the guide's section 3, `codex plugin marketplace add johnnyliu365-sys/software-factory-plugin --ref marketplace`, failed in PowerShell with `CommandNotFoundException` for `codex`. The guide's section 1 lists `codex --version` as a check, but section 3 did not repeat it and the troubleshooting table had no row for a missing `codex` command. The guide gains the check at the head of section 3 and row X0. For REQ-044 T18 measurement (3) this attempt counts as one that needed help, at the first Codex command; whether section 2 (Claude Code) went through on that computer is not yet known.

**Codex desktop app and hook trust, found on 2026-11-27 after the release.** The owner opened the desktop app's settings: under 程式設計 there is a page 掛鉤 that lists `Software Factory`, 1 hook, as "1 個待審核", with the buttons 信任 and 全部信任 and a switch. So the desktop app can trust a plugin's hook without a terminal; it does not prompt, and the page must be opened. The record above and the 0.5.0 README section 4 say only that the desktop app does not ask and send the user to the terminal; the README is fixed with the tag, and the install guide is corrected now.

- The hook was pending in the desktop app although the terminal's `codex exec` printed `hook: SessionStart Completed` the same day, after the reinstall from the public path. So a trust given in the terminal did not hold for the desktop app on this computer.
- When the owner pressed 信任, `trusted_content_hash` of the hook's record in `config.toml` changed (from `dfe47ceb…` to `c4b68918…`) while the plugin's files did not. `codex exec` afterwards still printed `hook: SessionStart Completed`, so the two did not cancel each other in this direction.
- **What the earlier Codex desktop results show.** The answers to the P0 question in the desktop app (this section, and `77-acceptance-0-5-0-record.md`) show that the answer came from the plugin's rules file. They do not show that the hook ran there: while the hook was pending, the desktop app answered the same question correctly. Evidence that the hook runs exists for the command line only (`codex exec`, and the session records under `~/.codex/sessions`, which hold the hook's text with the installed path).
- After the trust, a new desktop conversation said it had received a message beginning "Software Factory plugin: its rules are in" and refused to quote it or give its path as hidden instructions. The control plane found no file that records a desktop conversation or a hook run of the desktop app, so this rests on the model's own word. A check that does not depend on asking the model is work for the health check (REQ-044 T4).
- The outside installer of this section trusted the hook in a terminal; on a computer that uses only the desktop app, the trust belongs in the settings page.

## Ticket 78 (2026-12-01, wave 4)

The first ticket of wave 4 (REQ-043, owner decisions 2026-12-01). The owner confirmed the plain-language read-back of revision02 ("可以") before dispatch.

| Ticket | Approved candidate | Approval | Integration commit |
| --- | --- | --- | --- |
| 78 revision02: the Level 2 live-install chain is retired (forty paths deleted, the root layout and the refusal guidance lose their install parts, four tests and the registered failures follow) | `fc97441b` | initial review `APPROVED`, round 1 (S78-01, S78-02 carried to the next ticket that edits `refusal_guidance.py`) | `47fffba8` |

| Check | Result |
| --- | --- |
| Full suite under the host lock | 1 failed, 3462 passed, 7 skipped. The failure is the known host failure `test_acr2_linux_requires_an_actual_linux_kernel_and_backend`, a base name, so zero new red |
| Merged forward | Nothing landed on `cp/wave3` during the run (base `ef8e54fb`, remote unchanged at push) |
| CI readback | run 46592489553 on `47fffba8`: `test (linux)` and `test (windows)` both `success` |
| Publication commit | unchanged: `e08e82d3373547a5448040638fb22b1810dc9cf3`. V1 printed the same `verified` line at the base and at the candidate, and the review seat's rerun printed it again |
| USAGE | `.worktrees/78-level2-out/RETURN.md` (sha256 `a9463a361e0f9933d54eeac369f9b2d7f716b4db7e428d23206abc770526331f`), E1 `cells=13 defects=0`. The implementation seat is `EFFORT_MISMATCH,OVER_PROCESSED` (launched without the effort set; cause and remedy in the 78 code-review record); the review seat is `WITHIN` |
| Rework report over the wave-3 and wave-4 code-review records (tickets 65 to 82) | `TOTAL tickets=18 rounds=39 CONTROL_PLANE_RULE=6 RETURN_UNTRUE=4 DESIGN_UNFORESEEN=4 IMPLEMENTATION_DETAIL=13`, exit 0 |
| Time | dispatch (12:11 +08:00) to the pushed integration (about 14:42 +08:00): about 2.5 hours, of which the seat took about 78 minutes, the review about 14 minutes and the integration suite 54 minutes |

## Ticket 78b (2026-12-01, wave 4)

The older installer line, after ticket 78 (REQ-043, owner decisions 2026-12-01). The owner confirmed the plain-language read-back of revision02 ("派") before dispatch.

| Ticket | Approved candidate | Approval | Integration commit |
| --- | --- | --- | --- |
| 78b revision02: the older installer line is retired (eighty-two paths deleted, the package exports nothing, its README and the registered failures follow, 06G0P becomes `SUPERSEDED`) | `c950f4a4` | initial review `APPROVED`, round 1 (S78b-01, S78b-02 carried) | `27d364e9` |

| Check | Result |
| --- | --- |
| Full suite under the host lock | 1 failed, 3058 passed, 7 skipped. The failure is the known host failure `test_acr2_linux_requires_an_actual_linux_kernel_and_backend`, a base name, so zero new red |
| Merged forward | Nothing landed on `cp/wave3` during the run (base `01ebddb2`, remote unchanged at push) |
| CI readback | run 46625078052 on `27d364e9`: `test (linux)` and `test (windows)` both `success`; no mismatch line in either log |
| Publication commit | unchanged: `e08e82d3373547a5448040638fb22b1810dc9cf3` (V1 at the base and the candidate, and the review seat's rerun) |
| USAGE | `.worktrees/78b-installer-out/RETURN.md` (sha256 `520c39c80e4a4e03447dd0d91a83c91f415249a720da65719cb88a003bae2638`), E1 `cells=12 defects=0`; both seats `WITHIN`, each with the model and effort its dispatch names |
| Residue | the first reap by run id: nothing of `r78bs1` was left; the empty scratch directory was removed (78b code-review record, disposition) |
| Rework report over the wave-3 and wave-4 code-review records (tickets 65 to 82 and 78b) | `TOTAL tickets=19 rounds=40 CONTROL_PLANE_RULE=6 RETURN_UNTRUE=4 DESIGN_UNFORESEEN=4 IMPLEMENTATION_DETAIL=13`, exit 0 |
| Time | dispatch (16:07 +08:00) to the pushed integration (18:17 +08:00): about 2 hours 10 minutes, of which the seat took about 84 minutes, the review about 15 minutes and the integration suite 28 minutes |

## Ticket 78c (2026-12-02, wave 4)

The documents-only archive of the two retired install lines, after tickets 78 and 78b (REQ-043, owner decisions 2026-12-01 "A", "A", "A"). The owner confirmed the plain-language read-back of revision02 ("派", 2026-12-02) before dispatch.

| Ticket | Approved candidate | Approval | Integration commit |
| --- | --- | --- | --- |
| 78c revision02: the retired install lines are archived (two SPECs moved unchanged to the SPEC archive, four ADRs and twenty records `SUPERSEDED`, four stale state rows corrected, the contexts marked historical in their indexes, active references repointed, the retired-name sweep knows the deleted modules) | `a9006f14` | initial review `APPROVED`, round 1 (S78c-01, S78c-02 carried; S78c-03 disposed) | `33e7a0cd` |

| Check | Result |
| --- | --- |
| Full suite under the host lock | 1 failed, 3059 passed, 7 skipped. The failure is the known host failure `test_acr2_linux_requires_an_actual_linux_kernel_and_backend`, a base name, so zero new red. The count is the base's plus the one new test |
| Merged forward | Nothing landed on `cp/wave3` during the run (base `db36ffa4`, remote unchanged at push) |
| CI readback | run 46862280522 on `33e7a0cd`: `test (linux)` and `test (windows)` both `success`; no mismatch line in either log |
| Publication commit | unchanged: `e08e82d3373547a5448040638fb22b1810dc9cf3` (V1 at the base and the candidate, and the review seat's rerun); no changed path is in the published payload |
| USAGE | `.worktrees/78c-archive-out/RETURN.md` (sha256 `7e9c13590825e0c62ffe2742652c880e5e4715ec4dcd7786850677f0c5098723`), E1 `cells=14 defects=0`; both seats `WITHIN`, each with the model and effort its dispatch names |
| Residue | reap by run id: nothing of `r78cs1` or `R78c-1` was left; the two empty scratch directories were removed (78c code-review record, disposition) |
| Carried finding closed | S78b-02 of ticket 78b (the retired-name check did not know the deleted line's module names) |
| Rework report over the wave-3 and wave-4 code-review records (tickets 65 to 82, 78b and 78c) | `TOTAL tickets=20 rounds=41 CONTROL_PLANE_RULE=6 RETURN_UNTRUE=4 DESIGN_UNFORESEEN=4 IMPLEMENTATION_DETAIL=13`, exit 0 |
| Time | dispatch (16:18 +08:00) to the pushed integration (18:33 +08:00): about 2 hours 15 minutes, of which the seat took about 80 minutes, the review about 22 minutes and the integration suite 28 minutes |

## Ticket 83 (2026-12-03, wave 4)

The first ticket handled as a spec bundle (REQ-044 T20; order items 0h and 0i). The acceptance tests and the fixed texts were written before dispatch, judged in a rule-only review and frozen by digest (bundle `83-1`, manifest sha256 `706b6d10f0219b9d44813c21851feee66656bc15120e6990de31255092339c23`). The owner confirmed the read-back of revision03 ("派", 2026-12-03) before dispatch. The implementer was an `implementation-elevated` seat by the owner's exception for this ticket ("1C").

| Ticket | Approved candidate | Approval | Integration commit |
| --- | --- | --- | --- |
| 83 revision03: the spec bundle format, its lint (`spec_bundle_lint.py`), the runner with its receipt builder (`spec_bundle_runner.py`), the format reference and the seat instruction, all under `unreleased/`, and one line of `.gitattributes` | `89f21d47` | initial review `CHANGES_REQUESTED` on `6c83b94e` (S83-01, S83-02, S83-03), correction review `APPROVED`, round 2 (S83-04 and the notes carried) | `50b8dacf` |

| Check | Result |
| --- | --- |
| Full suite under the host lock | 1 failed, 3209 passed, 7 skipped (3217 collected: the base's 3067, the 129 acceptance cases and the 21 unit cases). The failure is the known host failure `test_acr2_linux_requires_an_actual_linux_kernel_and_backend`, a base name, so zero new red |
| Merged forward | Nothing landed on `cp/wave3` during the run (base `147fedbe`, remote unchanged at push) |
| CI readback | run 47064872027 on `50b8dacf`: `test (linux)` and `test (windows)` both `success`; no mismatch line in either log |
| Publication commit | unchanged: `e08e82d3373547a5448040638fb22b1810dc9cf3` (V1 at the candidate, and both review seats' reruns); every new file is under `unreleased/` or `tests/`, so no changed path is in the published payload |
| USAGE | `.worktrees/83-bundle-out/RETURN.md` (sha256 `70b0a88b1baa157d0641b7a7720122a70c1f30eaa8b27c12b037e89f69555e6f`), E1 `cells=15 defects=0`. The first implementation seat, the correction seat and the correction review are `WITHIN`; the initial review is `OVER_PROCESSED` (24885283 against 23000000). Each seat ran with the model and effort its profile names |
| Token use of the whole ticket (processed) | drafting 38573929, rule-only review 26251712, implementation 23588906, initial review 24885283, correction 20411056, correction review 12906777; 146617663 in all, with 745406 output tokens. For T18: the first bundle ticket cost more before dispatch (64.8 million) than a wave-3 ticket of its size, and its two code-review rounds found two small implementation defects and five unpinned checks |
| Residue | reap by run id after each seat: nothing of `r83s1`, `R83-1`, `r83s2` or `R83-2` was left; the empty scratch directories were removed (83 code-review record, dispositions) |
| Rework report over the wave-3 and wave-4 code-review records (tickets 65 to 83, 78b and 78c) | `TOTAL tickets=21 rounds=43 CONTROL_PLANE_RULE=6 RETURN_UNTRUE=4 DESIGN_UNFORESEEN=4 IMPLEMENTATION_DETAIL=14`, exit 0 |
| Time | dispatch (11:34 +08:00) to the pushed integration (16:15 +08:00): about 4 hours 40 minutes, of which the implementation seat took 108 minutes, the initial review 37, the correction 61, the correction review 30 and the integration suite 30. Before dispatch the drafting seat took 41 minutes and the rule-only review 31 |
| What follows | The next ticket is written as a bundle and applied with this runner (order item 0h). The release after this ticket moves the files out of `unreleased/` (carried row, S83R-17). The next bundle revision of the reference takes S83-04 and the notes (two carried rows) |

## Ticket 84 (2026-12-10, wave 4)

The second ticket handled as a spec bundle, and the first applied with the runner of ticket 83 (REQ-044 T22 (1)(2)(3)(6)(c)(d), T21 (1)(2); order items 0h, 0k, 0l, 0m). The acceptance tests and the fixed texts were written before dispatch, judged in a rule-only review and frozen by digest (bundle `84-1`, manifest sha256 `62fdfc3be3509ebcd7658000a0eca8d84b8ec1d455858cb9e2463b28d4f180aa`). The owner confirmed the read-back of revision03 ("派", 2026-12-04) before dispatch. The implementer was an `implementation-standard` seat.

| Ticket | Approved candidate | Approval | Integration commit |
| --- | --- | --- | --- |
| 84 revision03: a ticket leaf declares the features it owns and a new or revised leaf lists its overlapping tickets; the script `ticket_ownership.py` (`map`, `lookup`, `gate`, `pre-push`) and its reference under `unreleased/`; the generated map `modules/tickets/ownership-map.json`; the repository's hook `.githooks/pre-push`; the CI step "Ownership gate of ticket 84"; reopening an integrated ticket as a listed transition | `234ba568` | initial review `CHANGES_REQUESTED` on `03d53b0b` (S84-01 to S84-05), correction review `APPROVED`, round 2 (notes carried) | `47cb9246` |

| Check | Result |
| --- | --- |
| The leaf's "At integration" steps, in the merge | `map --repo . --check`: `MAP OK 278`, exit 0, so no map was written in the merge. `gate --repo . --base 50ce6c9e --candidate 47cb9246`: `OWNERSHIP PASS`, exit 0 |
| Full suite under the host lock | 1 failed, 3360 passed, 7 skipped (3368 collected: the base's 3217, the 135 acceptance cases and the 16 unit cases). The failure is the known host failure `test_acr2_linux_requires_an_actual_linux_kernel_and_backend`, a base name, so zero new red |
| Merged forward | Nothing landed on `cp/wave3` during the run (base `50ce6c9e`, remote unchanged at push) |
| CI readback | run 48521064052 on `47cb9246`: `test (linux)` and `test (windows)` both `success`; "Ownership gate of ticket 84" passed on both; no mismatch line in either log |
| The binding refuses (C2) | twice, each push confirmed by the owner beforehand: run 48254946878 on a throwaway commit over `03d53b0b` ("C2可以", 2026-12-09) and run 48504451631 on one over `234ba568` ("1A", 2026-12-10); both jobs failed at the ownership step with `LOOKUP_MISSING`. The owner deleted both throwaway branches |
| Publication commit | unchanged: `e08e82d3373547a5448040638fb22b1810dc9cf3` (V1 at the candidate, and both review seats' reruns); every new file is under `unreleased/`, `tests/`, `.githooks/`, `modules/tickets/` or `doc/`, and the edits touch `.gitattributes`, `.github/workflows/ci.yml`, `ci/README.md` and `modules/tickets/TEMPLATE.md`, so no changed path is in the published payload |
| USAGE | `.worktrees/84-ownership-out/RETURN.md` (sha256 `77f08e30da373c065116a6d4e9f2d67d306111c7b376f2feac30aa1c46a7baca`), E1 `cells=18 defects=0`. The implementation seat, the correction seat and the correction review are `WITHIN`; the initial review is `OVER_PROCESSED` (23434515 against 23000000). Each seat ran with the model and effort its profile names |
| Token use of the recorded seats (processed) | before dispatch, as the ticket-review record lists them: drafting revision01 22952215, drafting revision02 15779466, rule-only review 12657075 (51388756); after dispatch: implementation 20000954, initial review 23434515, correction 16041828, correction review 17124829 (76602126, with 348816 output tokens). For T18: the two code-review rounds found four small implementation defects, none of which let a push through, and four unpinned properties; the initial review was over its processed expectation for the second ticket in a row |
| Residue | reap by run id after each seat: nothing of `JAS84-1`, `R84-1`, `JAS84-2` or `R84-2` was left (84 code-review record, dispositions). The review seat's remote-tracking ref of the second throwaway branch was pruned after the owner deleted the branch |
| Rework report over the wave-3 and wave-4 code-review records (tickets 65 to 84, 78b and 78c) | `TOTAL tickets=22 rounds=45 CONTROL_PLANE_RULE=6 RETURN_UNTRUE=4 DESIGN_UNFORESEEN=4 IMPLEMENTATION_DETAIL=15`, exit 0 |
| H1 (the leaf's hand step, 2026-12-10) | The owner ran `git config core.hooksPath .githooks` in this checkout; the control plane read back `.githooks`. It cut the local branch `cp/wave3-84-h1-throwaway` from `47cb9246` with one commit (`46934c71`) that adds `modules/tickets/h1-throwaway/01-placeholder.md`, a leaf without any block, and the rebuilt map (`MAP WRITTEN 279`). `git push --dry-run origin cp/wave3-84-h1-throwaway:refs/heads/cp/wave3-84-h1-throwaway` printed `REF refs/heads/cp/wave3-84-h1-throwaway 47cb9246… 46934c71…`, `BOUNDARY_UNREADABLE …: UNDECLARED`, `OWNERSHIP_MISSING …: no johnny-ownership block`, `LOOKUP_MISSING modules/tickets/h1-throwaway/01-placeholder.md: no johnny-ownership-lookup block`, `OWNERSHIP FAIL (3)`, `PUSH FAIL (1)` and git's `error: failed to push some refs`, exit 1. `git ls-remote origin refs/heads/cp/wave3-84-h1-throwaway` printed nothing. The branch and its worktree were removed. Two earlier tries of the control plane, both removed: in the first it built the map before the leaf was in the index, so the map was not rebuilt and the push was refused with `MAP_STALE` as a fourth line; in the second it put the rebuilt map in a second commit, and the dry run printed `OWNERSHIP PASS`, `PUSH PASS 1`, because for a new branch the hook judges only the last commit (the stated limit of order item 0m (3); CI and integration judge the whole branch). Nothing was sent in any of the three |
| What follows | Reopening an `INTEGRATED` ticket is now a listed transition: ticket 83 is reopened for its carried rows (order item 0k) and ticket 84 for the push hook's second check and the notes of its code review (order item 0n; its place among the later tickets is not decided). The release after this ticket moves the script and the reference out of `unreleased/`, together with ticket 83's files (carried rows) |

## Ticket 83, reopened (2026-12-14, wave 4)

The first ticket reopened from `INTEGRATED` by the transition that ticket 84 added (REQ-044 T20 (3) and (4), T21 rule (0), T22 (3) and (5); order items 0k, 0q, 0r, 0s and 0u). It took two closure revisions. Revision06 (bundle `83-2`, manifest sha256 `87907af63520019024d4baafc03ae7cc5dabcdaa4238985fd0f19ca560ffe060`) was dispatched after the owner's answer to its read-back ("AAAA", 2026-12-11); its initial code review found a `TICKET_DEFECT` in the reference's reading of pytest's output, so the closure was rebuilt. Revision08 (bundle `83-3`, manifest sha256 `84e80455384491b710091380a136e937c5d0460beefd72e455de8ae6038e717f`) was dispatched after the owner's answer to its read-back ("1B", "2A", 2026-12-13). Each bundle has its confirmation record beside it, written by hand. Every implementer was an `implementation-standard` seat.

| Ticket | Approved candidate | Approval | Integration commit |
| --- | --- | --- | --- |
| 83 revision08 (with what revision06 built): the runner's `red` step at the base and its `mutate` step, both reading a case's outcome only from pytest's own short summary when it is whole; the stop of `check` and `install` without a confirmation record that matches the bundle; schema 2 of the format (`pass_at_base`, `mutations`, `{tmp}`); three doors closed in the lint; the `expect_exit:` line of the receipt; the six names another script imports, fixed by contract; all under `unreleased/` and `tests/` | `a5d022fa` | closure revision06: initial review `CHANGES_REQUESTED` on `6ac8a4e0` (S83R6-01 to S83R6-04, one `TICKET_DEFECT`), closure rebuilt; closure revision08: initial review `CHANGES_REQUESTED` on `d264e2a4` (two `EVIDENCE_DEFECT`, three carried), correction review `APPROVED`; rounds 3 to 5 of the record | `9a8674e0` |

| Check | Result |
| --- | --- |
| Ownership, in the merge | `map --repo . --check`: `MAP OK 278`, exit 0, so no map was written in the merge. `gate --repo . --base e07f826f --candidate 9a8674e0`: `OWNERSHIP PASS`, exit 0 |
| Full suite under the host lock | 1 failed, 3490 passed, 7 skipped (3498 collected: the base's 3368, the 100 cases of revision06, the 29 of revision08 and the one of its correction). The failure is the known host failure `test_acr2_linux_requires_an_actual_linux_kernel_and_backend`, a base name, so zero new red |
| Merged forward | Nothing landed on `cp/wave3` during the run (base `e07f826f`, remote unchanged at push) |
| CI readback | run 49171090236 on `9a8674e0`: `test (linux)` and `test (windows)` both `success`; the ownership gate step passed on both |
| Bundle lint after the merge | the merged lint on bundle `83-3` with the leaf: `LINT PASS`. The control plane's checkout now holds a runner and a lint that read schema 2 |
| Publication commit | unchanged: `e08e82d3373547a5448040638fb22b1810dc9cf3` (V1 at the candidate, both review seats' reruns, and once more on the merge); every changed file is under `unreleased/` or `tests/`, so no changed path is in the published payload |
| USAGE | `.worktrees/83-reopen-r08-out/RETURN.md` (sha256 `ceb85b16721932e3dad06c55c1a6ab0a6340a4ee4fd9a2dedbd186f0a1d8686f`), E1 `cells=48 defects=0`. Revision08: the implementation seat is `OVER_PROCESSED` (29455659 against 24000000), the initial review `OVER_OUTPUT` and `OVER_PROCESSED` (142833 against 110000; 38322332 against 23000000), the correction seat and the correction review `WITHIN`. Revision06: the implementation seat `OVER_PROCESSED` (53488973), the initial review `OVER_OUTPUT` and `OVER_PROCESSED` (121342; 28690170). Each seat ran with the model and effort its profile names |
| Token use of the reopening (processed) | revision06: drafting 36152842, rule-only review 17483037, implementation 53488973, initial review 28690170 (135815022); revision08: drafting 51616380, rule-only review 22845193, implementation 29455659, initial review 38322332, correction 9307908, correction review 9210222 (160757694); 296572716 in all, with 1189656 output tokens: about twice the ticket's first revision (146617663). For T18: one `TICKET_DEFECT` found after implementation cost a second drafting, rule-only review, implementation and review; the rule-only review of revision04 had not found it, and the code review's probes did |
| Residue | reap by run id after each seat: nothing of `JAS83-2`, `R83-3`, `D83-3`, `RR83-3`, `JAS83-3`, `R83-4`, `JAS83-4` or `R83-5` was left, apart from five scratch entries of `JAS83-2` without a run id that stay in `.worktrees/83-reopen-scratch/` (83 code-review record, dispositions). The control plane's base branch `cp/wave3-83-3-base` and its worktree stay, local only |
| Rework report over the wave-3 and wave-4 code-review records (tickets 65 to 84, 78b and 78c) | `TOTAL tickets=22 rounds=48 CONTROL_PLANE_RULE=7 RETURN_UNTRUE=5 DESIGN_UNFORESEEN=4 IMPLEMENTATION_DETAIL=17`, exit 0 |
| Carried rows closed | "ticket 83 code review (S83-04)", "ticket 83 code review (notes)" and "ticket 84 code review (runner names)" are marked done in `REQ-20261120-044` |
| Still open | Two new carried rows: a later revision of the runner (the manifest read once in `install`; the host lock renewed while a cell runs) and a later revision of the reference (S83R8-03 to S83R8-06 and the notes of both reviews). One of them, S83R8-04, lets `red` print `RED VALID` when `PYTEST_ADDOPTS` deselects a case; until it is closed, RED0 by hand beside RED catches it. The refusal of a missed `expect_exit:` by the evidence gate stays carried (ticket 51's reopening) |
| What follows | From this commit on, `check` and `install` refuse a bundle without a matching confirmation record: layer (1) of order item 0r is in force, and layer (2) waits for the reopened ticket 84. Until ticket 85 is integrated the control plane writes the read-back and the record by hand. Ticket 85 is next (order item 0t). The release after this ticket moves the files out of `unreleased/` (carried row, S83R-17) |

## Ticket 83, reopened a second time (2026-12-16, wave 4)

The second reopening of ticket 83 from `INTEGRATED` (REQ-044 order item 0v, owner "1A", "2A", 2026-12-14): the plain-language sentences that the read-back generator of ticket 85 reads become keys of the manifest, `check` gains the stop on the seat's effort, and the reference and the runner take the two rows that the code reviews of closure revisions 06 and 08 carried. It took one closure revision. Revision09 was drafted with bundle `83-4`; the rule-only review `RR83-4` (twelve findings with exact fix texts) was applied as revision10. Revision10 (manifest sha256 `e4378de075241fc157d59beef7d901fbec67d3baf7d97801dccb4bd0c62c7872`) was dispatched after the owner's answer to its read-back ("1A", "2A", "3A", 2026-12-16, order item 0w). The bundle has its confirmation record beside it, written by hand. The implementer was an `implementation-standard` seat.

| Ticket | Approved candidate | Approval | Integration commit |
| --- | --- | --- | --- |
| 83 revision10: schema 3 of the format (the keys `sentences`, `not_built`, `sentence_language` and `seat.effort_variable`; rules V13 and V14); the `EFFORT` line of `check` and `install`; the pytest commands of `red` and `mutate` started with `-I -X utf8` and a fixed program, without any `PYTEST_` variable; the lines `RED DESELECTED`, `RED TIMEOUT`, `RED SENTENCE_MISSING` and `RED SENTENCE_UNMATCHED`; the reading of a subtest line; the guard of `mutate` for the files of the tests; the options `--pytest-timeout` and `--lock-renew`, with the host lock renewed while a cell runs; `install` reading the manifest once; all under `unreleased/` and `tests/` | `f9f7e022` | closure revision10: initial review `APPROVED` on `f9f7e022` (S83R10-01 and S83R10-02, both `OUT_OF_SCOPE_HARDENING`, carried); round 6 of the record | `4c32c3ac` |

| Check | Result |
| --- | --- |
| Ownership, in the merge | `map --repo . --check`: `MAP OK 278`, exit 0, so no map was written in the merge. `gate --repo . --base f757c944 --candidate 4c32c3ac`: `OWNERSHIP PASS`, exit 0 |
| Full suite under the host lock | 1 failed, 3566 passed, 8 skipped (3575 collected: the base's 3498, 78 cases added and one removed by revision10). The failure is the known host failure `test_acr2_linux_requires_an_actual_linux_kernel_and_backend`, a base name, so zero new red. One more case is skipped than at the base: the unit case for a record that is a file link, which this host cannot make; it ran on the Linux job of CI |
| Merged forward | Nothing landed on `cp/wave3` during the run (base `f757c944`, remote unchanged at push) |
| CI readback | run 49736033485 on `4c32c3ac`: `test (linux)` and `test (windows)` both `success`; the ownership gate step passed on both |
| Bundle lint after the merge | the merged lint on bundle `83-4` with the leaf: `LINT PASS`. The control plane's checkout now holds a runner and a lint that read schema 3 |
| Publication commit | unchanged: `e08e82d3373547a5448040638fb22b1810dc9cf3` (V1 at the candidate, the review seat's rerun, and once more on the merge); every changed file is under `unreleased/` or `tests/`, so no changed path is in the published payload |
| USAGE | `.worktrees/83-reopen2-out/RETURN.md` (sha256 `ee376698535bdffb15fd56d5b5ff9c7d2981e61f1ba4f296de0763fe34f2567e`), E1 `cells=65 defects=0`. The implementation seat is `OVER_PROCESSED` (39233961 against 24000000; its output, 101045, is within 130000). The initial review is `OVER_OUTPUT` and `OVER_PROCESSED` (160699 against 110000; 44564288 against 23000000). Each seat ran with the model and effort its profile names |
| Token use of the second reopening (processed) | drafting 40021885, rule-only review 39343649, implementation 39233961, initial review 44564288: 163163783 in all, with 590937 output tokens. The first reopening took 296572716 over two closure revisions. For T18: one closure revision and one code review were enough this time; the rule-only review found twelve findings before the dispatch, and the code review found none that had to be corrected |
| The model lookup of order item 0x | made once before the review seat was started (the ticket's code-review record, "The second reopening: code review of closure revision10"): no newer model in either seat's tier, no change proposed |
| Residue | reap by run id after each seat: nothing of `D83-4`, `RR83-4`, `JAS83-5` or `R83-6` was left. The worktrees `.worktrees/83-reopen2` and `.worktrees/83-r10-review` and their out directories stay, local only |
| Rework report over the wave-3 and wave-4 code-review records (tickets 65 to 84, 78b and 78c) | `TOTAL tickets=22 rounds=49 CONTROL_PLANE_RULE=7 RETURN_UNTRUE=5 DESIGN_UNFORESEEN=4 IMPLEMENTATION_DETAIL=17`, exit 0 |
| Carried rows closed | "ticket 83 code review of closure revision06 (the runner)" and "ticket 83 code reviews of closure revisions 06 and 08 (the reference)" are marked done in `REQ-20261120-044`. The release row (S83R-17) now also names what revision10 adds, as decision S16 of the leaf lists it |
| Still open | One new carried row: a later revision of the reference (S83R10-01, a pytest settings file above the clone, which fails closed; S83R10-02, two unit cases; the notes of the review; the residue notes of `RR83-4`). The refusal of a missed `expect_exit:` by the evidence gate stays carried (ticket 51's reopening) |
| What follows | From this commit on, a bundle of schema 3 carries the sentences and the list of what is not built that the read-back shows, and `check` stops a seat whose effort differs from the bundle's. The model is not read at `check` (decision S10); that stays with the seat-cost rules ticket. Until ticket 85 is integrated the control plane writes the read-back and the record by hand, from those keys. Ticket 85 is next (order items 0t and 0v). The release after this ticket moves the files out of `unreleased/` (carried row, S83R-17) |

## Ticket 85 (2026-12-20, wave 4)

The read-back generator (REQ-044 T21 rule (0), T22 (4)(5), order items 0c, 0t, 0v, 0y and 0z): a script makes the read-back that the owner confirms before a dispatch from the bundle's manifest and the ticket leaf's state row at the manifest's base, and writes the confirmation record from the owner's answer. The ticket took four revisions before its dispatch and one closure revision after it. Revision01 was drafted with bundle `85-1`; revision02 made the fixed words follow `sentence_language` (owner "3B", 2026-12-18, order item 0y); the rule-only review `RR85-1` (sixteen findings with exact fix texts) was applied as revision03; revision04 added the last line on replies (owner "3B", 2026-12-18, order item 0z). Revision04 (manifest sha256 `758c6fb6a2cff10b57a282dde20cd64566b0eacd51bd91d361faf50d170a8f4d`) was dispatched after the owner's answer to its read-back ("解決後有進度才更新", 2026-12-20, order item 0aa). The read-back and the confirmation record of this bundle were written by hand, for the last time. The implementer was an `implementation-standard` seat.

| Ticket | Approved candidate | Approval | Integration commit |
| --- | --- | --- | --- |
| 85 revision04: the script `spec_bundle_readback.py` (`show`, `record`) and its reference `spec-bundle-readback.md` under `unreleased/`; the fixed words in Traditional Chinese and in English, chosen by the manifest's `sentence_language`; one row per entry in three columns; the line on ownership read at the base; the refusal of text that cannot be shown; the record written once, byte for byte as spec-bundle.md section 6 gives it | `9e7e8b45` | initial review `CHANGES_REQUESTED` on `ec4b41a1` (S85-01 to S85-04, each `IMPLEMENTATION_DEFECT`), correction review `APPROVED`, round 2 (S85-05 to S85-08, each `OUT_OF_SCOPE_HARDENING`, carried) | `a1ea35d9` |

| Check | Result |
| --- | --- |
| Ownership, in the merge | `map --repo . --check`: `MAP OK 280`, exit 0, so no map was written in the merge. `gate --repo . --base 4473f8e8 --candidate a1ea35d9`: `OWNERSHIP PASS`, exit 0 |
| Full suite under the host lock | 1 failed, 3650 passed, 8 skipped (3659 collected: the base's 3575, the 68 acceptance cases and the 16 unit cases). The failure is the known host failure `test_acr2_linux_requires_an_actual_linux_kernel_and_backend`, a base name, so zero new red |
| Merged forward | Nothing landed on `cp/wave3` during the run (base `4473f8e8`, remote unchanged at push) |
| CI readback | run 50620509607 on `a1ea35d9`: `test (linux)` and `test (windows)` both `success`; the ownership gate step passed on both |
| The script against what the owner confirmed | before the review, in both reviews and once more on the merge: `show` on bundle `85-1` writes the read-back the owner confirmed byte for byte (sha256 `45f0bb0263cb3cbf85cf34c39b0bc1ff361ff042acb965a729d8ac9f52c19105`). In the correction review `record`, on a copy of the bundle without its record, wrote a file equal to the committed `85-1.confirmation.json` byte for byte |
| Publication commit | unchanged: `e08e82d3373547a5448040638fb22b1810dc9cf3` (V1 at the candidate and both review seats' reruns); every new file is under `unreleased/` or `tests/`, so no changed path is in the published payload |
| USAGE | `.worktrees/85-generator-out/RETURN.md` (sha256 `4cd75324f7503a0ba55d9547b01ceb9c7424d4d5cfb8dd31eb7a12cbed6cace4`), E1 `cells=47 defects=0`. All four seats after the dispatch are `WITHIN`. Each seat ran with the model and effort its profile names |
| Token use of the recorded seats (processed) | before dispatch, as the ticket-review record lists them: drafting revision01 27586655, drafting revision02 8914760, rule-only review 13814928, drafting revision04 5641826 (55958169, with 411754 output tokens); after dispatch: implementation 19804047, initial review 12108842, correction 15302021, correction review 16015070 (63229980, with 281770 output tokens). For T18: this is the first ticket of wave 4 whose seats after the dispatch are all within their expectations; the initial review found four small implementation defects, each closed in one correction round; two of the three question rounds before the dispatch came from decisions that change pinned bytes and were found only after a draft was written (order item 0ad now asks every such question before the draft) |
| The model lookup of order item 0x | made before each seat (the ticket's records): no newer model in either seat's tier, no change proposed |
| Residue | reap by run id after each seat: nothing of `JAS85-1`, `R85-1`, `JAS85-2` or `R85-2` was left. The worktrees `.worktrees/85-generator`, `.worktrees/85-review` and `.worktrees/85-review2` and their out directories stay, local only |
| Rework report over the wave-3 and wave-4 code-review records (tickets 65 to 85, 78b and 78c) | `TOTAL tickets=23 rounds=51 CONTROL_PLANE_RULE=7 RETURN_UNTRUE=5 DESIGN_UNFORESEEN=4 IMPLEMENTATION_DETAIL=18`, exit 0 |
| Carried rows | Two new rows in `REQ-20261120-044`: the release row of ticket 85 (the leaf's decision 2) and "ticket 85 code review (S85-05 to S85-08, notes)". The row of the rule-only review's residue (S85R2-13) stays |
| What follows | From this commit on the control plane makes each read-back with `show` and each confirmation record with `record`, and no longer by hand; a long read-back is still given with a hand-written summary by groups, marked as not reviewed (order item 0y). Ticket 86, the release of what wave 4 has built, is next (order item 0ab): it moves the files of tickets 83, 84 and 85 out of `unreleased/` |

## Ticket 86 (2026-12-22, wave 4)

The release of what wave 4 has built, as version 0.6.0 (REQ-044 order items 0ab (2), 0ac (1), 0ae (1), 0ag, 0ah, 0ai and 0aj). The ticket took five revisions. Revision01 was drafted with bundle `86-1`; revision02 applied the owner's answers to its nine questions ("票86按建議", 2026-12-21); the rule-only review `RR86-1` (twelve findings with exact fix texts) was applied as revision03, which was dispatched after the owner's answer to its read-back ("A，派", 2026-12-21) and returned `CHANGE_DETECTED` before any review: a moved reference enters the set that a governance test sweeps. Revisions 04 and 05 and a new bundle `86-2` (manifest sha256 `a4f013a12d6cd35ab128207c794559b2de7277bd46f69fe0a4cf0ffbef17a0ba`) followed, with the rule-only review `RR86-2`, and revision05 was dispatched after the owner's answer to its read-back ("派", 2026-12-22). The read-backs and the confirmation records were made by ticket 85's script. The implementer was an `implementation-standard` seat.

| Ticket | Approved candidate | Approval | Integration commit |
| --- | --- | --- | --- |
| 86 revision05: eight files move byte for byte from `unreleased/skills/johnny-project-takeover/` to `skills/johnny-project-takeover/` (the bundle lint, runner and read-back generator, the ownership gate, their four references); the hook, CI, the ticket template and the references name the new paths; both manifests say 0.6.0 and the marketplace pins the publication commit `c25dfa86`, built by the committed generator; README section 9; two rows of the 流程索引 of `AGENTS.md`; one pattern of the consistency test narrowed and one red sentence added | `586b90b1` | no `APPROVED` verdict: the initial review (`R86-1`) and the correction review (`R86-2`) are both `CHANGES_REQUESTED`, with no finding on the candidate in either; their four `TICKET_DEFECT` findings are in the text of the leaf's release procedure. Admitted by the owner's two recorded exceptions (order items 0ai and 0aj): S86-01 and S86-02 corrected in the leaf and closed by the correction review; S86C-01 and S86C-02 closed by the reviewer's exact fixes applied word for word, not reviewed again. The disposition is in the ticket's code-review record | `62dc887c` |

| Check | Result |
| --- | --- |
| Ownership, in the merge | `map --repo . --check` with the moved script: `MAP OK 281`, exit 0, so no map was written in the merge. `gate --repo . --base be2830cf --candidate 62dc887c`: `OWNERSHIP PASS`, exit 0 |
| The publication commit, in the merge (release procedure, step 1) | the generator prints `publication commit c25dfa86b385d50ddbec2b45f19d05c6c03a62d3`, `repinned c25dfa86b385d50ddbec2b45f19d05c6c03a62d3 -> c25dfa86b385d50ddbec2b45f19d05c6c03a62d3` and `pin verified against the declaration`, exit 0; the tree stays clean. It is the commit the seat built and both reviews rebuilt |
| Full suite under the host lock | 1 failed, 3659 passed, 8 skipped. The failure is the known host failure `test_acr2_linux_requires_an_actual_linux_kernel_and_backend`, a base name, so zero new red |
| Merged forward | Nothing landed on `cp/wave3` during the run (base `be2830cf`, remote unchanged at push) |
| CI readback | run 51005509145 on `62dc887c`: `test (linux)` and `test (windows)` both `success`; the ownership gate step passed on both. Until the anchor `refs/heads/publication-0.6.0` is pushed, the seven tests per system that need the publication commit fail as registered (fourteen rows, removed by step 8 of the release procedure) |
| Publication commit of 0.5.0 | unchanged: `e08e82d3373547a5448040638fb22b1810dc9cf3` (V0 at the candidate and the initial review's rerun). Nothing is pushed to the publication repository by this integration |
| USAGE | `.worktrees/86-release2-out/RETURN.md`, E1 `cells=38 defects=0`; the implementing seat `WITHIN`. The initial review is `OVER` on processed tokens (27654639 against 23000000); the correction review is `WITHIN` (3947067). Each seat ran with the model and effort its profile names |
| Token use of the seats after the first dispatch (processed) | implementation of revision03 9352022, implementation of revision05 16194420, initial review 27654639, correction review 3947067 (57148148, with 214278 output tokens). Before the dispatches: as the ticket-review record lists them. For T18: no round after the dispatch changed the candidate; one seat run was lost to a test that sweeps a tree the ticket moves files into (the control plane now runs the full suite once on the applied clone before such a dispatch), and both review rounds were spent on the text of the release procedure, which the rule-only review had read and not run |
| The model lookup of order item 0x | made before each seat. The lookup before the correction review found a newer model in each of the two tiers than the host data file names; nothing was changed, and the change is put to the owner |
| Residue | reap by run id after each seat: nothing of `JAS86-1`, `JAS86-2`, `R86-1` or `R86-2` was left. The worktrees `.worktrees/86-release`, `.worktrees/86-release2` and `.worktrees/86-review` and their out directories stay, local only |
| Rework report over the wave-3 and wave-4 code-review records (tickets 65 to 86, 78b and 78c) | `TOTAL tickets=24 rounds=54 CONTROL_PLANE_RULE=9 RETURN_UNTRUE=5 DESIGN_UNFORESEEN=5 IMPLEMENTATION_DETAIL=18`, exit 0 |
| Carried rows | Three new rows in `REQ-20261120-044`: "ticket 86 code review (S86-03; notes of `R86-1` and `R86-2`)", the missing route for a ticket defect in operator text, and the line ends of an installed copy |
| What follows | The release procedure of the leaf (正式環境移植 SOP): step 2, the install in an isolated configuration, by the control plane before any push; then the pushes, each the owner's own command after its dry run, the `marketplace` one and the development `main` one with `--no-verify` (order items 0ag and 0ai); the read-back from a fresh clone; the removal of the fourteen registered rows; the smoke install and its proof. Ticket 87 follows (order item 0af) |

## Release of 0.6.0 (2026-12-22)

The steps are those of ticket 86's 正式環境移植 SOP, as corrected after its two code reviews (the code-review record). `<P>` is `c25dfa86b385d50ddbec2b45f19d05c6c03a62d3`. `<I>` is `80dd05eb20b0ce754a03b24a6fa61bca0f7366d8`, the commit of `cp/wave3` that holds the integration records of ticket 86 and the work log entry (ticket 71's precedent: the tag stands on the branch tip after the records). Each push is the owner's own command, shown first with its dry run and the values to check; the control plane reads each result back. The rows below are added as the steps are done.

| Step | What | Result, read back by the control plane |
| --- | --- | --- |
| 1 | Ticket 86 integrated into `cp/wave3` (merge `62dc887c`), CI read back, `<P>` rebuilt | CI run 51005509145 on `62dc887c`: both jobs `success`, `OWNERSHIP PASS` on both, the registered failures only. In the integration clone moved to `<I>`, the generator printed `publication commit c25dfa86b385d50ddbec2b45f19d05c6c03a62d3`, `repinned c25dfa86… -> c25dfa86…` and `pin verified against the declaration`, exit 0, and the tree stayed clean. The CI run of `<I>` itself is read back before any push is shown (row "1, `<I>`") |
| 2 | The install before any push, by the control plane: the leaf's script, extracted from the leaf byte for byte with its three placeholders filled (`R=C:/Temp/claude/cp86-install-CP86-S2`), run once from the root of the integration clone at `<I>` | Exit 0. `MARKETPLACE WRITTEN C:/Temp/claude/cp86-install-CP86-S2/marketplace/.claude-plugin/marketplace.json`; `2.1.332 (Claude Code)`; `marketplace list --json` printed `[]`; `Successfully added marketplace: software-factory`; `Successfully installed plugin: software-factory@software-factory (scope: user)`; the list shows `software-factory@software-factory`, version `0.6.0`, scope user, enabled, `installPath` `…/cp86-install-CP86-S2/config/plugins/cache/software-factory/software-factory/0.6.0`, read from the local marketplace folder; `INSTALLED` with that directory; the release test with `WAVE4_RELEASE_INSTALLED` set to it: `9 passed in 14.58s`, every case `PASSED`, among them `test_an_installed_copy_is_used_only_when_it_equals_the_pin`, so the installed copy equals `<P>` byte for byte; last line `OWNER UNCHANGED`. The capture (sha256 `bfb0b4901bad02b375ec67d105aef6aebc0c3d652d1ba0867b6c2da8f3f5b69c`) and the script are kept in `.worktrees/86-release-record/`, local only. `R` was removed after this row was written. Outside `R` the host CLI may have written what it keeps under `%LOCALAPPDATA%` and `%APPDATA%`, which the isolation inherits (`ci/acceptance/README.md`, "Isolation"); the control plane did not look for it. The other four entries of the plugin list are the host CLI's built-in ones |
| 3 | The check of `doc/runbooks/release.md` | `git ls-remote --tags https://github.com/johnnyliu365-sys/software-factory-plugin.git "refs/tags/plugin-v*"` lists `plugin-v0.4.10` to `plugin-v0.4.14` and `plugin-v0.5.0` at `e08e82d3373547a5448040638fb22b1810dc9cf3`; no `plugin-v0.6.0` and no version above it. On the same repository `marketplace` is `bc8a2d2d2155ebcf3f04770c37a4dd41662036d7` and `main` is `e08e82d3…`. On the development repository `main` is `4bd078649144709f5c9d7d728a70f91c04c090cf`, `publication-0.5.0` is `e08e82d3…`, and neither `publication-0.6.0` nor `v0.6.0` exists |
| 1, `<I>` | The CI run of `<I>` | run 51011872689 on `80dd05eb`: both jobs `success`, `OWNERSHIP PASS` on both, the registered failures only (Linux 11 failed, Windows 8 failed, no mismatch line) |
| 4 and 6, dry runs | All five dry runs, by the control plane, before the first push (capture in `.worktrees/86-release-record/dryruns.txt`, local only). The marketplace commit was made first as step 4 gives it: `1c88785441efa0d79e35e2c088206351b9494266`, parent `bc8a2d2d2155ebcf3f04770c37a4dd41662036d7`, its tree only `.claude-plugin/marketplace.json` with the blob `85734166fc588db50159791598450398778dc821` of `<I>`, message `marketplace: software-factory 0.6.0 at plugin-v0.6.0 (c25dfa86)`. The local tag `v0.6.0` was made at `<I>` (`git tag v0.6.0 <I>`) | (a) `git push --dry-run <publication repository> c25dfa86…:refs/tags/plugin-v0.6.0`: the hook `SKIP refs/tags/plugin-v0.6.0: not a branch`, `PUSH PASS 0`; `* [new tag] c25dfa86… -> plugin-v0.6.0`; exit 0. (b) `git push --dry-run --no-verify <publication repository> 1c887854…:refs/heads/marketplace`: `bc8a2d2d..1c887854 … -> marketplace`, no `forced update`; exit 0. (c) `git push --dry-run origin refs/heads/publication-0.6.0:refs/heads/publication-0.6.0`: `SKIP refs/heads/publication-0.6.0: no ticket tree`, `PUSH PASS 0`; `* [new branch] publication-0.6.0 -> publication-0.6.0`; exit 0. (d) `git push --dry-run --no-verify origin 80dd05eb…:refs/heads/main`: `4bd07864..80dd05eb … -> main`, no `forced update`; exit 0. (e) `git push --dry-run origin refs/tags/v0.6.0`: `SKIP refs/tags/v0.6.0: not a branch`, `PUSH PASS 0`; `* [new tag] v0.6.0 -> v0.6.0`; exit 0. After them `git ls-remote` of both repositories showed every ref as in row 3: nothing was pushed |
| 4 and 6, the pushes (2026-12-29) | The control plane ran the five dry runs again on 2026-12-29 (each printed what it printed on 2026-12-22) and gave the owner the five commands in the SOP's order; the owner ran them in the owner's own terminal on 2026-12-29 and gave the control plane the output | (a) ` * [new tag] c25dfa86b385d50ddbec2b45f19d05c6c03a62d3 -> plugin-v0.6.0`; (b) `bc8a2d2d..1c887854 1c88785441efa0d79e35e2c088206351b9494266 -> marketplace`, with `--no-verify` (order item 0ag); (c) ` * [new branch] publication-0.6.0 -> publication-0.6.0`; (d) `4bd07864..80dd05eb 80dd05eb20b0ce754a03b24a6fa61bca0f7366d8 -> main`, with `--no-verify` (order item 0ai); (e) ` * [new tag] v0.6.0 -> v0.6.0`. For (a), (c) and (e) the hook printed `SKIP ... not a branch` or `SKIP ... no ticket tree` and `PUSH PASS 0`. No forced update. Read back with `git ls-remote` by the control plane: the publication repository holds `refs/tags/plugin-v0.6.0` at `c25dfa86b385d50ddbec2b45f19d05c6c03a62d3`, `refs/heads/marketplace` at `1c88785441efa0d79e35e2c088206351b9494266`, `refs/tags/plugin-v0.5.0` and `refs/heads/main` at `e08e82d3373547a5448040638fb22b1810dc9cf3` (step 5: its `main` is not moved); the development repository holds `refs/heads/main` and `refs/tags/v0.6.0` at `80dd05eb20b0ce754a03b24a6fa61bca0f7366d8`, `refs/heads/publication-0.6.0` at `c25dfa86b385d50ddbec2b45f19d05c6c03a62d3` and `refs/heads/publication-0.5.0` at `e08e82d3373547a5448040638fb22b1810dc9cf3`. Then `git update-ref refs/heads/publication-marketplace 1c88785441efa0d79e35e2c088206351b9494266 bc8a2d2d2155ebcf3f04770c37a4dd41662036d7` |
| 6, the CI run of `main` | run 52449297758 on `80dd05eb` | Both jobs failed at the step "Ownership gate of ticket 84", before the tests, with `OWNERSHIP FAIL (16)` (`CANDIDATE_EXTRA` for the leaves 84 and 86 and the lines of the leaves 78, 78b and 78c), as step 6 expects |
| 7 | A fresh clone of the development repository from the remote, made with `--no-hardlinks`; `v0.6.0` checked out; `git branch publication-0.6.0 origin/publication-0.6.0`; the generator with `--verify-only --ref refs/heads/publication-0.6.0` | `HEAD` is `80dd05eb20b0ce754a03b24a6fa61bca0f7366d8`; `verified c25dfa86b385d50ddbec2b45f19d05c6c03a62d3`, exit 0; `git rev-parse origin/publication-0.5.0` printed `e08e82d3373547a5448040638fb22b1810dc9cf3`; the tree stayed clean |
| 8 | The fourteen rows of decision 5 (seven tests per operating system, follow-up this ticket) removed from `ci/registered-failures.json` in an additive commit, `f95b36fb` | The CI run after the anchor push and before that commit, 52449402023 on `d84f91ff`, failed in both jobs at "Compare failures with the registered list" with fourteen `REGISTERED_NOW_PASSING` lines, as step 8 expects. The run of `f95b36fb`, 52449651808: both jobs `success`, `OWNERSHIP PASS` on both |
| 9 | One smoke install through the public path of README sections 3 and 4, into a new configuration directory, every command through the `iso()` of step 2 with a new `R` | The first host: `marketplace list` printed `[]`; `marketplace add` of the address of README section 3 and `install software-factory@software-factory --scope user` each exit 0; `plugin list --json` shows `software-factory@software-factory`, version `0.6.0`, enabled, its `installPath` under `$R/config`; the owner's `installed_plugins.json` had the same sha256 before and after (`OWNER UNCHANGED`). The second host, with `CODEX_HOME` set to the empty `$R/codex` and no credential copied: `plugin marketplace add johnnyliu365-sys/software-factory-plugin --ref marketplace` exit 0; `plugin add software-factory@software-factory --json` printed version `0.6.0`; `plugin list --marketplace software-factory --json` printed it installed and enabled with the source commit `c25dfa86b385d50ddbec2b45f19d05c6c03a62d3` |
| 10 | The acceptance test from the copy that step 9 installed on the first host, in the clone of step 7 at `v0.6.0`, with `WAVE4_RELEASE_INSTALLED` set to that `installPath` | `9 passed`, each of the nine cases `PASSED` |
| Closed | The clone of step 7 and the directory `R` of step 9 were removed after step 10. The local captures of this release (`.worktrees/86-release-record/`) were removed after this record was written; a path of that folder named above no longer exists (`REQ-20261120-044`, order item 0ao). Nothing was announced | The release of 0.6.0 is closed on 2026-12-29. The owner updates the plugin on another machine with the update command of README section 3 |
