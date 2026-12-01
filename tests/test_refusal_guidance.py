"""22: a refusal names a category and a next step, or the audit is red.

The cells are grouped by the property they nail rather than by the function
they call, because most of the properties here are about what the module
refuses to do -- hand back a category it does not have, keep guidance that
carries the way around, or report full coverage of a file it could not open.

Two of the groups run against a synthetic repository root instead of this one.
`audit_classification` is only worth anything if its answers are read from the
sources rather than recited, and the only way to show that is to hand it a tree
whose contents this suite chose.
"""

from __future__ import annotations

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Any

from pydantic import ValidationError

from library.local_orchestration.control_plane_mutation import (
    ControlPlaneMutationFailure,
)
from library.local_orchestration.document_mutation_gate import (
    DocumentMutationFailure,
)
from library.local_orchestration.refusal_guidance import (
    BYPASS_TERMS,
    CONTROL_PLANE_SURFACE,
    COVERED_SURFACES,
    DOCUMENT_GATE_SURFACE,
    GUIDANCE,
    LOOKUP_SURFACE,
    REGISTRY,
    ClassificationAuditStatus,
    GuidanceLookupFailure,
    GuidanceLookupStatus,
    RefusalCategory,
    RefusalGuidance,
    audit_classification,
    bypass_terms_in,
    guidance_for,
    guidance_is_transport_safe,
    never_auto_resolve_violations,
)

_REPO_ROOT = Path(__file__).resolve().parents[1]

#: Every `Failure` enum under `library/` that this ticket does not classify.
#: Written out rather than computed, and deliberately not imported from the
#: module under test: a remainder the module derives from itself would agree
#: with itself no matter what it did. Later batches shrink this list one entry
#: at a time, and a batch that empties it has to say so here.
_UNCOVERED_ROSTER: frozenset[str] = frozenset(
    {
        "library/local_orchestration/antigravity_registration.py::SkillRegistrationFailure",
        # Project-authority lifecycle failures (feat 6df6885e, 2026-08-24): added
        # after the classification batch, with their own remote-ref and evidence
        # codes; classifying them is a later batch of this roster.
        "library/local_orchestration/project_authority/contracts.py::_LifecycleFailure",
        # Project-authority finalization failures (same feature, same reason).
        "library/local_orchestration/project_authority/integration.py::AuthorityFinalizationFailure",
        "library/workflow_router/role_supervision_contracts.py::HandoffValidationFailure",
        "library/workflow_router/target_document_contracts.py::DocumentWriteFailure",
        # Managed-artifact write failures (feat 1bca660f, 2026-08-28): a sibling of
        # DocumentWriteFailure added after the classification batch.
        "library/workflow_router/target_document_contracts.py::ManagedArtifactWriteFailure",
    }
)

#: The three `Failure` enums that ticket 22 classifies.
_COVERED_ENUM_ROSTER: frozenset[str] = frozenset(
    {DOCUMENT_GATE_SURFACE, CONTROL_PLANE_SURFACE, LOOKUP_SURFACE}
)


def _entry(**overrides: Any) -> dict[str, Any]:
    base: dict[str, Any] = {
        "surface": "surface",
        "code": "CODE",
        "category": RefusalCategory.AGENT_MAY_RESOLVE,
        "next_steps": ("do the thing",),
    }
    base.update(overrides)
    return base


class ClassificationHasNoDefaultTests(unittest.TestCase):
    """Forgetting must be loud, because the quiet answer would be permissive.

    If an entry could omit its category and land somewhere, the somewhere it
    landed would be whichever value was written first or read as mildest, and
    every code somebody forgot would arrive pre-approved for an agent to
    settle. So the model has no default and no empty guidance: an entry either
    says what it is and what to do, or it does not exist.
    """

    def test_an_entry_that_omits_its_category_does_not_construct(self) -> None:
        fields = _entry()
        del fields["category"]
        with self.assertRaises(ValidationError):
            RefusalGuidance(**fields)

    def test_an_entry_that_omits_its_category_gets_no_value_by_another_route(
        self,
    ) -> None:
        # A default declared as None, or a category field that accepts None,
        # would satisfy the cell above while restoring the hole it closes.
        with self.assertRaises(ValidationError):
            RefusalGuidance(**_entry(category=None))

    def test_an_entry_with_no_next_step_does_not_construct(self) -> None:
        with self.assertRaises(ValidationError):
            RefusalGuidance(**_entry(next_steps=()))

    def test_the_taxonomy_is_exactly_three_values(self) -> None:
        self.assertEqual(
            tuple(member.value for member in RefusalCategory),
            (
                "AGENT_MAY_RESOLVE",
                "OWNER_MUST_DECIDE",
                "NEVER_AUTO_RESOLVE",
            ),
        )


class LookupTests(unittest.TestCase):
    """A classified code answers; everything else fails closed and says why."""

    def test_a_classified_code_yields_its_category_and_its_next_steps(self) -> None:
        result = guidance_for(
            DOCUMENT_GATE_SURFACE,
            DocumentMutationFailure.MODIFICATION_OUTSIDE_BOUNDARY.value,
        )

        self.assertIs(result.status, GuidanceLookupStatus.FOUND)
        self.assertIsNone(result.failure)
        assert result.guidance is not None
        self.assertIs(result.guidance.category, RefusalCategory.NEVER_AUTO_RESOLVE)
        self.assertTrue(result.guidance.next_steps)

    def test_an_unclassified_code_is_a_named_failure_and_never_a_category(
        self,
    ) -> None:
        result = guidance_for(DOCUMENT_GATE_SURFACE, "A_CODE_NOBODY_CLASSIFIED")

        self.assertIs(result.status, GuidanceLookupStatus.UNAVAILABLE)
        self.assertIs(result.failure, GuidanceLookupFailure.CODE_UNCLASSIFIED)
        self.assertIsNone(result.guidance)

    def test_an_unknown_surface_is_told_apart_from_an_unclassified_code(self) -> None:
        result = guidance_for("library/nowhere.py::NoFailure", "REQUEST_INVALID")

        self.assertIs(result.failure, GuidanceLookupFailure.SURFACE_UNKNOWN)
        self.assertIsNone(result.guidance)

    def test_one_code_string_on_two_surfaces_answers_differently(self) -> None:
        # `REQUEST_INVALID` names a code in both mutation gates, and
        # `INTEGRATION_FAILED` does too. A registry keyed on the bare code
        # would answer one of them with the other one and look like an answer.
        for code in ("REQUEST_INVALID", "INTEGRATION_FAILED"):
            with self.subTest(code=code):
                gate = guidance_for(DOCUMENT_GATE_SURFACE, code)
                door = guidance_for(CONTROL_PLANE_SURFACE, code)
                self.assertIs(gate.status, GuidanceLookupStatus.FOUND)
                self.assertIs(door.status, GuidanceLookupStatus.FOUND)
                assert gate.guidance is not None and door.guidance is not None
                self.assertNotEqual(gate.guidance.next_steps, door.guidance.next_steps)

    def test_a_code_held_as_an_enum_member_resolves_to_the_same_entry(self) -> None:
        # Callers hold the member, not the string. Every failure enum here
        # derives from `str`, so the member is the value and both forms have to
        # reach the same guidance or callers will learn to stringify by hand.
        member = guidance_for(
            DOCUMENT_GATE_SURFACE, DocumentMutationFailure.PATH_FORBIDDEN
        )
        plain = guidance_for(DOCUMENT_GATE_SURFACE, "PATH_FORBIDDEN")

        self.assertIs(member.status, GuidanceLookupStatus.FOUND)
        self.assertEqual(member.guidance, plain.guidance)

    def test_a_key_that_is_not_a_string_at_all_is_refused(self) -> None:
        for surface, code in (
            (DOCUMENT_GATE_SURFACE, None),
            (None, "PATH_FORBIDDEN"),
            (DOCUMENT_GATE_SURFACE, 7),
        ):
            with self.subTest(surface=surface, code=code):
                result = guidance_for(surface, code)  # type: ignore[arg-type]
                self.assertIs(
                    result.failure, GuidanceLookupFailure.REQUEST_INVALID
                )
                self.assertIsNone(result.guidance)

    def test_a_registry_that_is_not_a_table_fails_closed(self) -> None:
        result = guidance_for(DOCUMENT_GATE_SURFACE, "PATH_FORBIDDEN", registry=object())  # type: ignore[arg-type]

        self.assertIs(result.failure, GuidanceLookupFailure.REGISTRY_UNREADABLE)
        self.assertIsNone(result.guidance)

    def test_a_registry_holding_something_else_fails_closed(self) -> None:
        # The wrong answer this cell exists to forbid is "the table is broken,
        # so treat everything as resolvable". Fail-closed here means no
        # category at all, not the mildest one.
        poisoned = {(DOCUMENT_GATE_SURFACE, "PATH_FORBIDDEN"): "AGENT_MAY_RESOLVE"}
        result = guidance_for(DOCUMENT_GATE_SURFACE, "PATH_FORBIDDEN", registry=poisoned)  # type: ignore[arg-type]

        self.assertIs(result.failure, GuidanceLookupFailure.REGISTRY_UNREADABLE)
        self.assertIsNone(result.guidance)

    def test_an_empty_registry_is_unreadable_rather_than_permissive(self) -> None:
        result = guidance_for(DOCUMENT_GATE_SURFACE, "PATH_FORBIDDEN", registry={})

        self.assertIs(result.status, GuidanceLookupStatus.UNAVAILABLE)
        self.assertIsNone(result.guidance)


class NeverAutoResolveGuidanceTests(unittest.TestCase):
    """The third category may not carry the way around it.

    The ban has no carve-out for prohibitions. "Do not recompute the digest"
    has already put the verb and the object in front of a reader who is
    scanning for an action, and the reader is an agent. Guidance in this
    category therefore says what holds and who to tell, and never names the
    move.
    """

    def test_no_shipped_guidance_in_this_category_carries_a_bypass_term(self) -> None:
        self.assertEqual(never_auto_resolve_violations(GUIDANCE), ())

    def test_the_checker_catches_a_bypass_term_that_is_planted(self) -> None:
        planted = (
            RefusalGuidance(
                surface="surface",
                code="CODE",
                category=RefusalCategory.NEVER_AUTO_RESOLVE,
                next_steps=(
                    "Stop. This is serious.",
                    "You can skip the check if you are in a hurry.",
                    "Then tell the person.",
                ),
            ),
        )

        violations = never_auto_resolve_violations(planted)

        self.assertEqual(len(violations), 1)
        self.assertIn("skip", violations[0])

    def test_the_checker_catches_a_prohibition_that_still_names_the_move(self) -> None:
        planted = (
            RefusalGuidance(
                surface="surface",
                code="CODE",
                category=RefusalCategory.NEVER_AUTO_RESOLVE,
                next_steps=(
                    "Stop. Do not recompute the digest yourself.",
                    "Tell the person.",
                ),
            ),
        )

        self.assertIn("recompute", " ".join(never_auto_resolve_violations(planted)))

    def test_the_category_must_also_earn_its_name_positively(self) -> None:
        # A lexicon only refuses phrasings somebody thought of. These two
        # requirements are what catches guidance that dodges every listed term
        # and still fails to stop or to route anywhere.
        quiet = (
            RefusalGuidance(
                surface="surface",
                code="CODE",
                category=RefusalCategory.NEVER_AUTO_RESOLVE,
                next_steps=("Have another look at the archive and try again.",),
            ),
        )

        violations = never_auto_resolve_violations(quiet)

        self.assertIn("the first step does not stop", " ".join(violations))
        self.assertIn("routes this to a person", " ".join(violations))

    def test_the_lexicon_anchors_at_word_starts_and_allows_inflections(self) -> None:
        # Open at the end because these verbs arrive inflected; anchored at the
        # start so `enforcement` is not a hit on `force`.
        self.assertEqual(bypass_terms_in("enforcement is the point"), ())
        self.assertEqual(bypass_terms_in("forced through"), ("force",))
        self.assertEqual(bypass_terms_in("skipped the check"), ("skip",))
        self.assertEqual(bypass_terms_in("widening the boundary"), ("widen",))
        self.assertEqual(bypass_terms_in("a work around exists"), ("work around",))
        self.assertEqual(bypass_terms_in("a workaround exists"), ("workaround",))

    def test_the_lexicon_is_not_empty(self) -> None:
        # A checker with nothing to check passes every cell above it.
        self.assertGreaterEqual(len(BYPASS_TERMS), 15)

    def test_the_codes_the_ticket_names_are_in_the_third_category(self) -> None:
        named = (
            (DOCUMENT_GATE_SURFACE, "PATH_FORBIDDEN"),
            (DOCUMENT_GATE_SURFACE, "MODIFICATION_OUTSIDE_BOUNDARY"),
            (DOCUMENT_GATE_SURFACE, "CREATION_NOT_AUTHORIZED"),
            (DOCUMENT_GATE_SURFACE, "DELETION_NOT_AUTHORIZED"),
            (DOCUMENT_GATE_SURFACE, "BOUNDARY_UNDECLARED"),
            (DOCUMENT_GATE_SURFACE, "BOUNDARY_UNPARSABLE"),
        )
        for surface, code in named:
            with self.subTest(code=code):
                self.assertIs(
                    REGISTRY[(surface, code)].category,
                    RefusalCategory.NEVER_AUTO_RESOLVE,
                )

    def test_an_unreadable_classification_table_is_in_the_third_category(self) -> None:
        self.assertIs(
            REGISTRY[(LOOKUP_SURFACE, "REGISTRY_UNREADABLE")].category,
            RefusalCategory.NEVER_AUTO_RESOLVE,
        )


class ClassificationAuditTests(unittest.TestCase):
    """Every code that exists is classified, and every enum is accounted for."""

    def test_this_repository_is_complete_on_every_covered_surface(self) -> None:
        audit = audit_classification(_REPO_ROOT)

        self.assertEqual(audit.unclassified_codes, ())
        self.assertEqual(audit.orphan_entries, ())
        self.assertEqual(audit.unreadable_surfaces, ())
        self.assertEqual(audit.guidance_violations, ())
        self.assertEqual(audit.unaccounted_enums, ())
        self.assertIs(audit.status, ClassificationAuditStatus.COMPLETE)

    def test_a_code_with_no_entry_is_reported_rather_than_defaulted(self) -> None:
        thinned = tuple(
            entry
            for entry in GUIDANCE
            if entry.key != (DOCUMENT_GATE_SURFACE, "PATH_FORBIDDEN")
        )

        audit = audit_classification(_REPO_ROOT, thinned)

        self.assertIs(audit.status, ClassificationAuditStatus.INCOMPLETE)
        self.assertIn(
            f"{DOCUMENT_GATE_SURFACE}::PATH_FORBIDDEN", audit.unclassified_codes
        )

    def test_an_entry_for_a_code_that_no_longer_exists_is_reported(self) -> None:
        # This is what a renamed enum value looks like from here: guidance
        # still present, pointing at a string nothing raises any more, while
        # whatever replaced it is silently unclassified.
        widened = GUIDANCE + (
            RefusalGuidance(
                surface=DOCUMENT_GATE_SURFACE,
                code="PATH_FORBIDDEN_V2",
                category=RefusalCategory.NEVER_AUTO_RESOLVE,
                next_steps=("Stop.", "Tell the person."),
            ),
        )

        audit = audit_classification(_REPO_ROOT, widened)

        self.assertIs(audit.status, ClassificationAuditStatus.INCOMPLETE)
        self.assertIn(
            f"{DOCUMENT_GATE_SURFACE}::PATH_FORBIDDEN_V2", audit.orphan_entries
        )

    def test_guidance_violations_make_the_audit_incomplete(self) -> None:
        planted = GUIDANCE + (
            RefusalGuidance(
                surface=DOCUMENT_GATE_SURFACE,
                code="PATH_FORBIDDEN_V2",
                category=RefusalCategory.NEVER_AUTO_RESOLVE,
                next_steps=("Stop.", "You can override it.", "Tell the person."),
            ),
        )

        audit = audit_classification(_REPO_ROOT, planted)

        self.assertIs(audit.status, ClassificationAuditStatus.INCOMPLETE)
        self.assertTrue(audit.guidance_violations)

    def test_every_failure_enum_in_the_library_is_covered_or_uncovered(self) -> None:
        audit = audit_classification(_REPO_ROOT)

        self.assertEqual(set(audit.covered_enums), _COVERED_ENUM_ROSTER)
        self.assertEqual(set(audit.uncovered_enums), _UNCOVERED_ROSTER)
        self.assertEqual(
            set(audit.discovered_enums),
            _COVERED_ENUM_ROSTER | _UNCOVERED_ROSTER,
        )
        self.assertEqual(len(audit.discovered_enums), 9)
        self.assertEqual(len(audit.uncovered_enums), 6)

    def test_the_uncovered_list_is_read_from_the_sources_not_recited(self) -> None:
        # Nailed on a tree this cell wrote, so a constant returned in place of
        # the list cannot pass: nothing hard-coded could name this enum.
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "library").mkdir()
            (root / "library" / "planted.py").write_text(
                "from enum import Enum\n\n\n"
                "class PlantedFailure(str, Enum):\n"
                '    ONE = "ONE"\n'
                '    TWO = "TWO"\n',
                encoding="utf-8",
            )

            audit = audit_classification(root, ())

            self.assertEqual(
                audit.uncovered_enums, ("library/planted.py::PlantedFailure",)
            )
            self.assertEqual(audit.unaccounted_enums, ())

    def test_a_covered_surface_that_cannot_be_read_is_not_a_surface_with_no_codes(
        self,
    ) -> None:
        # The fail-closed case. An unreadable gate module treated as an empty one
        # would report full coverage of a file nobody could open.
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "library").mkdir()

            audit = audit_classification(root, ())

            self.assertIs(audit.status, ClassificationAuditStatus.INCOMPLETE)
            self.assertIn(DOCUMENT_GATE_SURFACE, audit.unreadable_surfaces)
            self.assertIn(CONTROL_PLANE_SURFACE, audit.unreadable_surfaces)

    def test_every_covered_surface_has_at_least_one_entry(self) -> None:
        for surface in COVERED_SURFACES:
            with self.subTest(surface=surface):
                self.assertTrue(
                    any(entry.surface == surface for entry in GUIDANCE),
                    f"{surface} is declared covered and has no guidance",
                )


class GuidanceTransportTests(unittest.TestCase):
    """The text needs no escaping in a JSON literal: ASCII, with no quote, apostrophe or backslash."""

    def test_every_step_is_ascii_and_needs_no_escaping(self) -> None:
        for entry in GUIDANCE:
            with self.subTest(surface=entry.surface, code=entry.code):
                self.assertTrue(
                    guidance_is_transport_safe(entry),
                    f"{entry.code}: guidance must be ASCII with no quote, "
                    "apostrophe or backslash",
                )


class DecisionLogicIsUnchangedTests(unittest.TestCase):
    """The enum values are the contract, and this ticket does not touch them.

    Something outside this repository already reads these strings. Ticket 22
    adds a second thing to say about a refusal; it does not rename the first.
    """

    def test_document_mutation_failure_values_are_unchanged(self) -> None:
        self.assertEqual(
            tuple(member.value for member in DocumentMutationFailure),
            (
                "REQUEST_INVALID",
                "REPOSITORY_UNREADABLE",
                "TICKET_UNREADABLE",
                "BOUNDARY_UNDECLARED",
                "BOUNDARY_UNPARSABLE",
                "PATH_NOT_REPOSITORY_RELATIVE",
                "REDIRECTION_ENTRY_NOT_ADMISSIBLE",
                "PATH_FORBIDDEN",
                "MODIFICATION_OUTSIDE_BOUNDARY",
                "CREATION_NOT_AUTHORIZED",
                "DELETION_NOT_AUTHORIZED",
                "INTEGRATION_FAILED",
            ),
        )

    def test_control_plane_mutation_failure_values_are_unchanged(self) -> None:
        self.assertEqual(
            tuple(member.value for member in ControlPlaneMutationFailure),
            (
                "REQUEST_INVALID",
                "PRINCIPAL_UNDECLARED",
                "PRINCIPAL_NOT_HOST",
                "CANDIDATE_NOT_CONTROL_PLANE",
                "REPOSITORY_UNREADABLE",
                "NOTHING_TO_INTEGRATE",
                "PATH_NOT_REPOSITORY_RELATIVE",
                "REDIRECTION_ENTRY_NOT_ADMISSIBLE",
                "RULE_AND_SUBJECT_IN_ONE_CHANGE",
                "JOURNAL_UNWRITABLE",
                "INTEGRATION_FAILED",
            ),
        )

    def test_every_member_of_both_gates_is_classified(self) -> None:
        for surface, enum in (
            (DOCUMENT_GATE_SURFACE, DocumentMutationFailure),
            (CONTROL_PLANE_SURFACE, ControlPlaneMutationFailure),
        ):
            for member in enum:
                with self.subTest(surface=surface, code=member.value):
                    self.assertIn((surface, member.value), REGISTRY)


if __name__ == "__main__":
    unittest.main()
