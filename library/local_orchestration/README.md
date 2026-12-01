# Local orchestration module

This package holds the harness's own local tools. Each module is imported by its own name; the
package exports nothing.

- `plugin_publication.py` and the publication-closure modules (`publication_repository_closure.py`,
  `publication_promotion.py`, `claude_plugin_cache_closure.py`, with the contracts they read in
  `contracts.py` and `runtime_contracts.py`): building and verifying the plugin publication.
- `document_mutation_gate.py`, `control_plane_mutation.py`, `ticket_status_publish.py`: the three
  gates, with `refusal_guidance.py`, `johnny_root_layout.py` and `path_containment.py`.
- `ticket_status_pipeline.py` and `ticket_status_template.py`: the ticket status page that
  `ticket_status_publish.py` builds.
- `target_document_management.py`, `antigravity_registration.py` and the `project_authority/` package:
  target-owned document writes, the Antigravity skill registration and the project-authority contracts.

The older Codex registration and install line that this package used to export was retired by
ticket 78b (`modules/tickets/workflow-governance/78b-retire-older-installer-line.md`).

Adoption requires the target project's own approved SPEC and ticket. Catalog selection does not
authorize installation, host mutation, target-project writes, Git effects, network access or
Secret handling.
