# Adopted engineering decisions

[Adoption scope](../../../docs/development/pde-adoption.md) · [Coding owner](../SKILL.md)

- Keep modules cohesive and dependency direction explicit. Each package level needs
  a responsibility; directory depth and line counts are review signals, not limits.
- Search existing owners before adding helpers, constants or domain types. Preserve
  callbacks, external consumers, serialization and established public import paths.
- Carry semantic IDs, quantities, units and named results through domain boundaries.
  Reuse those types in reports and adapters; serialize to primitives at the boundary.
  Generic infrastructure and unambiguous local counters need no artificial wrappers.
- Describe units, range, optional/empty/error meaning, ownership, lifetime and thread
  expectations for public APIs. Preserve existing Java visibility ordering and braces.
  Python tooling retains the supported project interpreter and standard-library style;
  importing guidance does not authorize a Python 3.12 syntax/runtime migration.
- Document supported API surfaces, actual installed artifacts, examples and limitations.
  Native Javadoc/source checks complement semantic review; merely finding an HTML
  anchor cannot establish API coverage or compatibility. No new generator is adopted.
- Conversion tests need independent expected values plus round trips, malformed and
  boundary cases, repeated/unknown values and explicit intentional-loss semantics.
- Measure original and changed behavior before claiming an optimization. Account for
  allocations, bounds, resource cleanup and error paths, not just fewer code lines.
- For mathematical documentation define symbols/units/assumptions and check actual
  target rendering. Do not substitute another renderer's success for that evidence.

Example: a decoded unknown TLV retains its numeric path and bytes through UI models;
renaming a generic string variable is not a semantic type or a validation guarantee.
A public accessor does not need new behavior merely to improve its Javadoc.

Review native-language checks and compatibility tests appropriate to touched code.
This adoption does not claim a completed repository-wide style or API audit.
