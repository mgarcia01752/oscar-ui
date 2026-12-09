# PDE engineering adoption

[Architecture](arc/architecture.md#pde-a1-portable-engineering-and-arc-adoption) ·
[Requirements](arc/requirements.md) · [Delivery](arc/checklist.md#pde-adoption-delivery) ·
[Skill catalog](../../skills/README.md)

Source: PDE commit feaa151, reviewed 2026-12-08. Exact source identity and source/local
resource SHA-256 values are in [provenance](../../skills/pde-reference/provenance.json).
This is selective semantic adaptation, not an unchanged copy of the PDE bundle.
No PDE source code, executable, installer, private archive or external checkout
is required. New local implementations retain OSCAR-UI ownership; this guide
makes no distribution-license claim for PDE's original NOASSERTION tooling.

## Canonical ownership and scope

.foundation.json registers the existing UI architecture and testing checklist plus
one requirements index. Existing feature requirements, including DEV-ENV-01, remain
accepted at their original locations; complete historical mapping remains staged.
The added validator checks resource identities and discovery, not semantic correctness,
execution receipts, full ARC graph/history enforcement or whole-project compliance.
PDE's full ARC/evolution execution engine is assessed/deferred: introducing a second
execution/receipt framework would replace existing local mechanisms beyond this
selective adoption. Original documents and Git retain current task/evidence ownership.

| Area | Adoption and owner |
| --- | --- |
| Coding, hierarchy, semantic types | Extend existing coding-style through its local engineering reference. Apply to changed code; no repository-wide rewrite claimed. |
| APIs, conversion fidelity | api-contracts; preserve OSCAR codec ownership, typed boundaries and independent byte expectations. |
| Documentation and mathematical notation | knowledge-maintenance; update existing audience guides and validate the actual renderer where relevant. |
| ARC, reuse, review, facts | development-workflow, reuse-first-changes, external-change-review, software-facts; local canonical owners and explicit evidence. |
| QA | build-validation routes to existing qa-sw-hygenie and pre-push tooling. No competing native runner. |
| Generic adoption, provenance, external freshness | generic-guidance, third-party-reuse, knowledge-freshness; retain local overrides and reviewed identities. |
| Public-reference generation | Deferred pending an actual supported-surface/generator assessment. No copied API-doc generator or its landing-page defect. Require local relative HTML landing validation before any future adoption. |
| Toolchain/platform policy | Retain current Java/Qt/Python, supported platforms and installer behavior. PDE Python 3.12 and Ubuntu retirement policy are not silently adopted. |
| Git/releases | Existing tools/git helpers remain authoritative; user executes commit/push/release commands. |

## Updating and checking

Read all local changes before importing another PDE revision. Preserve local coding
rules and full project-environment changes. Review changed source semantics, update
local adaptations and original ARC, then update the reviewed source hashes and local
resource hashes deliberately. A changed hash is a review trigger, not permission to
blindly regenerate a baseline. Keep earlier revisions in Git history.

```bash
cd "${OSCAR_UI_PROJECT_ROOT:?Load the project environment first}" &&
python3 tools/development/check_pde_adoption.py
```

Both .agents/skills and .claude/skills use relative links to canonical local skills.
The existing pre-push gate also checks documentation links and runs the regression
suite. Inspecting adoption never modifies source, installs dependencies or publishes.
Source hash correspondence was checked against the pinned local PDE revision during
adoption; routine checks need no PDE checkout and verify the recorded local identities.

## Validation evidence

PDE-T3 regression: initial no-op validator failed seven of eight negative/positive
cases; implemented checks passed all eight. Cases cover tampering, paths escaping
the checkout, missing/absolute discovery links, missing/duplicate authorities and
unpinned source identities. Inspection nonmutation is tested in temporary fixtures.
Further checks and final adoption disposition are recorded in the canonical checklist.

Final local validation (2026-12-08): `python3 tools/development/pre-push-checks.py`
passed, including 174 Python tests and the Qt-enabled Java suite (175 passed,
six opt-in screenshot tests skipped). Header, encoding, documentation, shell,
PowerShell parse and workflow checks passed. All 33 canonical/discovery skill
validations passed. Pinned source hashes matched the source revision. Existing
uncommitted file contents were preserved. No native Windows/macOS installer or
remote CI execution was performed; those gates remain required before release.

OSCAR-UI local layout override: all three canonical ARC documents reside together
in `docs/development/arc/`. PDE itself permits independently registered locations.
The local validator rejects authorities spread across different directories.
