# DEV-ENV-01: persistent development checkout root

## Architecture and owner map

The installer derives the physical checkout root from its own location. A local
standard-library Python helper owns per-user environment files and marked Bash
startup blocks, backed up before replacement. Runtime/build helpers keep their
existing independent root discovery. No dependency install, build, cleanup,
publication or application installation is part of environment-only registration.

| Owner | Disposition |
| --- | --- |
| Root install.sh | Extend with environment-only registration dispatch. |
| Existing development setup | Register after success; inspection modes remain read-only. |
| Local project_environment.py | Add parameterized, independently usable mechanism and fixture tests. |
| Maintained command/setup guides and skills | Replace workstation cd examples with the namespaced variable. |
| User Bash configuration | Add/update only marked blocks for the selected project; preserve unrelated bytes. |

## REQ-DEV-ENV-01

Setup MUST register a project-specific checkout-root variable, use safely quoted
paths, preserve other project variables and user startup content, and avoid
duplicate hooks. Conflicting roots MUST require explicit replacement. Check and
dry-run MUST perform no writes, package actions or network activity. Existing
checkouts MUST support registration alone. The installer MUST explain how the
current shell loads the variable and how future Bash sessions load it.

Architecture owner: the map above. Acceptance: temporary-home repeated/conflict,
quoting, login/interactive shell, no-write and failure tests plus installer tests;
then explicitly authorized real-account registration and fresh-shell verification.

## Checklist

The [official checklist](../arc/checklist.md#dev-env-01-checkout-environment) owns DEV-ENV-01 status; this record does not duplicate it.

Performed checks and execution limits are recorded in the validation section below.

## Exact implementation owners

| Files | Responsibility |
| --- | --- |
| `install.sh, tools/development/project_environment.py` | Preserve existing setup/build while adding independent registration. |
| `scripts/tests/test_project_environment.py, scripts/tests/test-install.sh` | Exercise standalone action and existing installer. |
| `tools/development/check-license-headers.py, test_license_headers.py, NOTICE` | Validate two exact Apache imports with original holders; retain strict checks. |
| `docs/development/build/project-environment.md, short-cuts.md, README.md; AGENTS.md and coding-style` | Own command and setup documentation. |

## Validation

Acceptance completed 2026-12-01: 10 environment, 4 license, 8 mocked_installer_groups pass, with no failures/skips. Existing installer/bootstrap behavior,
syntax and documentation checks pass. Authorized user registration and fresh
login/interactive Bash loading pass; a repeat leaves startup files unchanged.
No dependency setup, application build, installation, push or publication was run.
Exact performed checks, source hashes and platform limits are in the
[validation record](../build/project-environment-validation.json).
