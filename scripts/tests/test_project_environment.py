#!/usr/bin/env python3
#
# Copyright 2026 MERLIN contributors
# SPDX-License-Identifier: Apache-2.0
#
"""Exercise real environment registration only inside disposable user homes."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[2] / 'tools/development/project_environment.py'


@unittest.skipUnless(os.name == 'posix' and shutil.which('bash') and os.geteuid() != 0,
                     'Requires ordinary-user POSIX Bash')
class ProjectEnvironmentTests(unittest.TestCase):
    """Cover actual startup loading, preservation and rejected registration."""

    def setUp(self):
        """Isolate all exports, startup files, backups and side-effect probes."""
        self.area = tempfile.TemporaryDirectory()
        self.addCleanup(self.area.cleanup)
        self.base = Path(self.area.name).resolve()
        self.home = self.base / 'home'
        self.home.mkdir()
        self.project = self.base / 'checkout with spaces'
        self.project.mkdir()
        (self.project / 'install.sh').touch()
        self.env = dict(os.environ, HOME=str(self.home), XDG_CONFIG_HOME=str(self.home / '.config'))
        self.env.pop('BASH_ENV', None)
        self.env.pop('ENV', None)
        self.env.pop('WIDGET_PROJECT_ROOT', None)
        self.destination = self.home / '.config/project-env/widget.sh'

    def test_temporary_root_alias_uses_physical_fixture_paths(self):
        """Exercise macOS-style TMPDIR aliases without weakening path guards."""
        physical = self.base / 'physical-temp'
        physical.mkdir()
        alias = self.base / 'temp-alias'
        alias.symlink_to(physical, target_is_directory=True)
        result = subprocess.run(
            [sys.executable, '-B', str(Path(__file__).resolve()),
             'ProjectEnvironmentTests.test_registration_is_idempotent_and_preserves_original_bytes'],
            env=dict(self.env, TMPDIR=str(alias)), capture_output=True,
            text=True, encoding='utf-8')
        self.assertEqual(result.returncode, 0, result.stderr)

    def invoke(self, *arguments, project=None):
        """Run the standalone CLI from outside its configured checkout."""
        return subprocess.run([sys.executable, '-B', str(SCRIPT), '--project-id', 'widget',
                               '--variable', 'WIDGET_PROJECT_ROOT', '--root', str(project or self.project),
                               *arguments], cwd=self.base, env=self.env, capture_output=True, text=True, encoding='utf-8')

    def snapshot(self):
        """Include hidden files and metadata so inspection cannot create artifacts."""
        return {str(path.relative_to(self.home)): (path.stat().st_mtime_ns,
                path.read_bytes() if path.is_file() else None)
                for path in self.home.rglob('*')}

    def test_public_installer_registration_needs_no_toolchains(self):
        """The actual dispatcher registers from another cwd without setup work."""
        repository = SCRIPT.parents[2]
        shutil.copy2(repository / 'install.sh', self.project / 'install.sh')
        helper = self.project / SCRIPT.relative_to(repository)
        helper.parent.mkdir(parents=True)
        shutil.copy2(SCRIPT, helper)
        result = subprocess.run(['bash', str(self.project / 'install.sh'), '--register-env'],
                                cwd=self.base, env=self.env, capture_output=True, text=True, encoding='utf-8')
        self.assertEqual(result.returncode, 0, result.stderr)
        destination = self.home / '.config/project-env/oscar-ui.sh'
        self.assertIn('export OSCAR_UI_PROJECT_ROOT=', destination.read_text(encoding='utf-8'))
        result = subprocess.run(['bash', '--noprofile', '--norc', '-c',
                                 '. "$1"; name=$2; printf "%s" "${!name}"',
                                 'test', str(destination), 'OSCAR_UI_PROJECT_ROOT'],
                                env=self.env, capture_output=True, text=True, encoding='utf-8')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, str(self.project))
        before = self.snapshot()
        for arguments in (['--variable', 'PATH'], ['--root', str(self.base)]):
            rejected = subprocess.run(['bash', str(self.project / 'install.sh'),
                                       '--register-env', *arguments], env=self.env,
                                      capture_output=True, text=True, encoding='utf-8')
            self.assertEqual(rejected.returncode, 2)
            self.assertEqual(self.snapshot(), before)

    def test_preview_check_and_bad_arguments_do_not_write(self):
        """Inspection and rejected arguments leave the complete home unchanged."""
        before = self.snapshot()
        self.assertEqual(self.invoke('--dry-run').returncode, 0)
        self.assertEqual(self.invoke('--check').returncode, 1)
        self.assertEqual(self.invoke('--check', '--dry-run').returncode, 2)
        self.assertEqual(self.invoke('--unknown').returncode, 2)
        self.assertEqual(before, self.snapshot())

    def test_registration_is_idempotent_and_preserves_original_bytes(self):
        """Keep original text and permissions; retries create no duplicate backups."""
        original = b'# Personal settings\r\nexport PERSONAL_TEST=yes\n'
        startup = self.home / '.bashrc'
        startup.write_bytes(original)
        startup.chmod(0o640)  # Independent fixture mode tests permission preservation.
        result = self.invoke()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(startup.read_bytes().startswith(original))
        self.assertEqual(startup.stat().st_mode & 0o777, 0o640)
        backups = list((self.destination.parent / 'backups').iterdir())
        self.assertEqual(len(backups), 1)
        self.assertEqual(backups[0].read_bytes(), original)
        before = self.snapshot()
        self.assertEqual(self.invoke().returncode, 0)
        self.assertEqual(self.invoke('--check').returncode, 0)
        self.assertEqual(self.snapshot(), before)

    def test_login_and_interactive_bash_load_the_root(self):
        """Both startup entry points expose the export in new real Bash processes."""
        self.assertEqual(self.invoke().returncode, 0)
        for arguments in (['--noprofile', '-ic'], ['-lc']):
            result = subprocess.run(['bash', *arguments, 'printf "ROOT_TEST=%s\\n" "$WIDGET_PROJECT_ROOT"'],
                                    cwd=self.base, env=self.env, capture_output=True, text=True, encoding='utf-8')
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.splitlines()[-1], 'ROOT_TEST=' + str(self.project))

    def test_first_login_file_and_multiple_projects_are_independent(self):
        """Respect Bash login precedence and retain the other project's hook."""
        preferred = self.home / '.bash_profile'
        preferred.write_text('# Preferred login startup\n', encoding='utf-8')
        (self.home / '.bash_login').write_text('# Unused login startup\n', encoding='utf-8')
        self.assertEqual(self.invoke().returncode, 0)
        self.assertIn('project-env:widget', preferred.read_text(encoding='utf-8'))
        self.assertEqual((self.home / '.bash_login').read_text(encoding='utf-8'), '# Unused login startup\n')
        self.assertFalse((self.home / '.profile').exists())
        command = [sys.executable, '-B', str(SCRIPT), '--project-id', 'gadget',
                   '--variable', 'GADGET_PROJECT_ROOT', '--root', str(self.project)]
        result = subprocess.run(command, env=self.env, capture_output=True, text=True, encoding='utf-8')
        self.assertEqual(result.returncode, 0, result.stderr)
        text = (self.home / '.bashrc').read_text(encoding='utf-8')
        self.assertEqual(text.count('# >>> project-env:widget >>>'), 1)
        self.assertEqual(text.count('# >>> project-env:gadget >>>'), 1)

    def test_concurrent_registration_refuses_to_overwrite_startup(self):
        """A real shared user lock prevents competing project updates."""
        import fcntl
        self.assertEqual(self.invoke().returncode, 0)
        with (self.destination.parent / '.registration.lock').open('rb') as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            before = self.snapshot()
            self.assertEqual(self.invoke().returncode, 2)
            self.assertEqual(self.snapshot(), before)

    def test_conflicting_checkout_requires_explicit_replacement(self):
        """A second checkout never silently captures an existing variable."""
        self.assertEqual(self.invoke().returncode, 0)
        other = self.base / 'other checkout'
        other.mkdir()
        (other / 'install.sh').touch()
        before = self.snapshot()
        self.assertEqual(self.invoke(project=other).returncode, 2)
        self.assertEqual(before, self.snapshot())
        self.assertEqual(self.invoke('--replace', project=other).returncode, 0)
        self.assertIn(str(other), self.destination.read_text(encoding='utf-8'))

    def test_shell_metacharacters_are_quoted_without_execution(self):
        """A valid checkout spelling cannot turn a generated export into commands."""
        special = self.base / "widget's $(touch PWNED) `id`; export INJECTED=yes"
        special.mkdir()
        (special / 'install.sh').touch()
        self.assertEqual(self.invoke(project=special).returncode, 0)
        result = subprocess.run(['bash', '--noprofile', '--norc', '-c',
                                 '. "$1"; printf "%s" "$WIDGET_PROJECT_ROOT"',
                                 'test', str(self.destination)], cwd=self.base,
                                env=self.env, capture_output=True, text=True, encoding='utf-8')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, str(special))
        self.assertFalse((self.base / 'PWNED').exists())

    def test_redirected_startup_and_modified_exports_are_refused(self):
        """Preflight completes before writes and never replaces user-owned edits."""
        outside = self.base / 'personal-settings'
        outside.write_text('# Retain\n', encoding='utf-8')
        startup = self.home / '.bashrc'
        startup.symlink_to(outside)
        self.assertEqual(self.invoke().returncode, 2)
        self.assertFalse(self.destination.exists())
        self.assertEqual(outside.read_text(encoding='utf-8'), '# Retain\n')
        startup.unlink()
        self.assertEqual(self.invoke().returncode, 0)
        self.destination.write_text(self.destination.read_text(encoding='utf-8') + '# Personal edit\n', encoding='utf-8')
        before = self.snapshot()
        self.assertEqual(self.invoke('--replace').returncode, 2)
        self.assertEqual(before, self.snapshot())

    def test_ambiguous_blocks_and_invalid_identifiers_are_refused(self):
        """Malformed markers or shell identifiers cannot produce a partial setup."""
        (self.home / '.profile').write_text('# >>> project-env:widget >>>\n', encoding='utf-8')
        before = self.snapshot()
        self.assertEqual(self.invoke().returncode, 2)
        self.assertEqual(before, self.snapshot())
        result = subprocess.run([sys.executable, '-B', str(SCRIPT), '--project-id', '../escape',
                                 '--variable', 'PATH', '--root', str(self.project)],
                                env=self.env, capture_output=True)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(before, self.snapshot())


if __name__ == '__main__':
    unittest.main()
