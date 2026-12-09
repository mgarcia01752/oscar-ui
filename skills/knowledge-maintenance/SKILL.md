---
name: knowledge-maintenance
description: Maintain OSCAR-UI documentation and locally adopted PDE guidance.
---

# Knowledge Maintenance

This is an OSCAR-UI adaptation, not the complete PDE policy. Read the
[adoption scope](../../docs/development/pde-adoption.md) and preserve local overrides.

## Procedure

1. Read the selected task in the [canonical checklist](../../docs/development/arc/checklist.md#pde-adoption-delivery)
   and its architecture/requirements links. Identify affected owners before edits.
2. Update existing audience guides with behavior. Preserve canonical ARC and history; maintain source revision, resource digests and local adaptations. Review mathematical notation and rendered output on the actual target. Do not confuse installed skills with completed adoption or update another repository without authorization.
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
