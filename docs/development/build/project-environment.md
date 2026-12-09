# Development checkout environment

The development installer registers `OSCAR_UI_PROJECT_ROOT` for the physical checkout
containing `install.sh`. It is a navigation convenience; build scripts and the
installed application retain their own root/resource discovery. Linux/POSIX
Bash registration is supported; no Windows or other-shell persistence is claimed.

From an existing checkout, register without installing dependencies or building:

```bash
./install.sh --register-env --dry-run
./install.sh --register-env
./install.sh --register-env --check
```

The helper requires Python 3.10+ and Bash. Normal successful `--development` setup
also registers the root. Package/CLI/Python installation modes remain separate.
`--check` and `--dry-run` do not write files, backups or caches and never install
packages, fetch dependencies or build the application.

It writes `${XDG_CONFIG_HOME:-$HOME/.config}/project-env/oscar-ui.sh` and
one marked block per project in `.bashrc` and the first existing Bash login
file (`.bash_profile`, `.bash_login`, or `.profile`; new homes use `.profile`).
Unrelated content and existing permissions are retained; changed existing files
are backed up privately under the same `project-env/backups/` directory.
Repeated registration of the same checkout changes nothing. A shared per-user
lock serializes registrations so projects do not overwrite each other's hooks. Symlink redirects,
malformed managed blocks and modified generated exports are refused before writes.

Log out and back in, open a new Bash terminal, or load it in the current terminal:

```bash
. "${XDG_CONFIG_HOME:-$HOME/.config}/project-env/oscar-ui.sh"
cd "${OSCAR_UI_PROJECT_ROOT:?Load the project environment first}"
```

A child installer cannot change its parent terminal's environment. Shell hooks
load the generated export in future sessions; they do not invoke the installer.
Use quoted variables in maintained command examples instead of workstation paths.

One registered checkout is selected per project/user. If the checkout moves or a
second worktree should become the default, run from the intended checkout:

```bash
./install.sh --register-env --replace
```

Replacement is explicit and backs up the previous managed export. Other project
variables and unrelated files remain unchanged. To stop auto-loading, remove only
this project's `project-env:oscar-ui` marked blocks from the startup files and
its generated environment file; leave other projects' blocks intact.

[Local validation, executed checks and platform limits](project-environment-validation.json).
