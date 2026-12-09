---
name: development-workflow
description: Plan and review OSCAR-UI work through its canonical architecture, requirements and checklist.
---

# Development Workflow

This is an OSCAR-UI adaptation, not the complete PDE policy. Read the
[adoption scope](../../docs/development/pde-adoption.md) and preserve local overrides.

## Procedure

1. Read the selected task in the [canonical checklist](../../docs/development/arc/checklist.md#pde-adoption-delivery)
   and its architecture/requirements links. Identify affected owners before edits.
2. Register scope, dependencies and acceptance before implementation. Keep stable IDs and subordinate feature evidence. Record commands, failures, skips and platform limits; never mark guidance installation as verified behavior.
3. Use the existing [coding skill](../coding-style/SKILL.md) and
   [QA owner](../qa-sw-hygenie/SKILL.md) for local implementation and checks.
4. Record actual commands, source scope and remaining limits in the task evidence.
   Run `python3 tools/development/check_pde_adoption.py` when adoption resources change.
   Publication and toolchain upgrades still require their own authorization.

## Example and failure case

For an unknown-TLV edit, preserve the upstream OSCAR codec and the numeric path;
verify the UI edit with independently expected bytes. A generated page or successful
import alone does not prove wire preservation, supported API semantics, or native
installer acceptance. Follow the current task's domain-specific acceptance as well.

## Acceptance

The affected owners and compatibility contract are explicit; required tests and
resource links pass; no skipped/platform check is represented as a pass. An unmet
condition stays pending in the existing ARC rather than a competing checklist.

## OSCAR-UI ARC location

Keep architecture.md, requirements.md and checklist.md together under
`docs/development/arc/`; register those files in `.foundation.json`. Preserve
contents and stable IDs when moving authorities and update all links and tooling
consumers. The local adoption validator rejects split authority directories.
