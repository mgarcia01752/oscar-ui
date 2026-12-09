# OSCAR-UI requirements baseline

[Architecture](architecture.md) · [Checklist](checklist.md)

This is the canonical requirements index. Existing requirements in the architecture,
feature designs and TODO retain their original wording and identifiers. Their full
migration is staged; this adoption does not claim all historical requirements are mapped.

## PDE-R1: Scoped engineering guidance

Adopt relevant PDE coding, hierarchy, semantic-type, API, documentation, reuse,
review and evidence practices from commit feaa151. Preserve OSCAR-UI domain ownership,
public compatibility, local coding conventions, release helpers and current toolchains.
New skills must have complete local instructions, provenance and relative Codex/Claude
links. No runtime dependency on another checkout. Preserve the existing uncommitted
project-environment work. Do not import PDE's Ubuntu/Python retirement policy as UI policy.

Acceptance: provenance and discovery checks pass; all selected resources are local;
local overrides and non-applicable/deferred policy decisions are explicit.

## PDE-R2: Canonical ARC and proportionate validation

Architecture owns decisions, this baseline owns adoption requirements, and the existing
testing checklist owns execution state. Feature documents remain subordinate evidence.
Keep stable IDs, original history, reverse links, dependencies and actual validation
results. Distinguish installed guidance, reviewed adoption and executed acceptance.
Read-only inspection must not create files. Preserve failures and skipped-platform limits.

Acceptance: executable local checks detect missing or duplicate authority paths,
broken discovery links and modified adopted resources; temporary fixtures reproduce
failures before implementation. Review stable IDs and completion evidence in the
canonical checklist. Full automated ARC graph and execution-receipt enforcement is
deferred, as documented in the architecture. Existing release checks remain mandatory.

## PDE-R3: Documentation and implementation boundaries

Reuse existing documentation and build owners. Public API guidance must identify
supported surfaces, units, errors, ownership, compatibility and installed examples.
Any future generated reference landing page must be a relative local HTML file:
PDE's reviewed external-landing validation defect must not be inherited.
Do not introduce documentation generators, language upgrades or a blanket API rewrite
merely to install guidance. Record these as assessed follow-up tasks when applicable.

Acceptance: architecture, adoption guide and QA checklist agree; changes receive
appropriate Python/tooling tests, link/provenance checks and existing pre-push validation.

## PDE-R4: Co-located ARC authorities

Keep architecture.md, requirements.md and checklist.md together in
`docs/development/arc/`. Preserve existing content and IDs when moving authorities;
update incoming/outgoing links and tooling consumers. Reject split authority
directories during local validation. This is an OSCAR-UI-specific convention.

## ENV-R2: Physical temporary roots in environment fixtures

Environment tests must run on macOS where the temporary root can contain a
system symlink. Resolve the fixture base before constructing HOME, XDG and
expected paths; retain production rejection of redirected configuration paths.

## PDE-R5: Native discovery-link fixture paths

Construct test symlink targets using host-native path spelling while keeping
them relative. Run the same discovery checks on Windows, macOS and Linux.
