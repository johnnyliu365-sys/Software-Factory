# Ticket 87: cases kept for its reopening

This folder is not a spec bundle and nothing runs it. It keeps the seven cases that the code review `R87-2` of ticket 87 revision04 (candidate `8f6fe368e97608e0049e5f154e54c32bd19c6ec6`) proposed, so that they are not lost when the review seat's output folder is removed.

- `test_defect_record_r87_2.py` (sha256 `c2be0ab866b9ee2c33d3637b1edb89e451ca872cc2d2cf86d1f2ca1ce3e2a67a`) is the reviewer's file, copied unchanged from `.worktrees/87-review-out/R87-2_cases/`. It uses the helper `tests/defect_record_support.py` of bundle `87-2`.
- Two cases pin the corrections of findings S87-06 (a `--repo` without a work tree is a fault) and S87-07 (a record in a folder that can be listed and not searched is a fault; the case runs on a POSIX host only).
- Five cases pin the properties of finding S87-08, which the script gets right and no acceptance case pins: a control character in a ticket leaf; a text with a character of the categories Co, Cs, Cn, Zl or Zp; the mode filter of the index; the code-point order of the records; a first cell that is exactly `狀態`.
- The reviewer's counter-mutations CM1 to CM5 are described in its section of `doc/reviews/workflow-governance/87-defect-after-integration-code-review.md` (finding S87-08); each turned its own case red.

Where they go: into the acceptance files of the bundle of ticket 87's next closure revision, which is the next change of `defect_record.py` (`CodeReview.md` §5 rule B: an evidence gap that would let through a change that should be refused is closed at the next change of the same gate). Each case then gets its sentence and its mutation in that bundle's manifest, and the owner sees them in that read-back.
