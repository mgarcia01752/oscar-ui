# Copyright 2026 OSCAR-UI contributors
# SPDX-License-Identifier: Apache-2.0
"""Exercise local PDE adoption validation against isolated fixtures."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

SPEC = importlib.util.spec_from_file_location('pde_adoption', Path(__file__).with_name('check_pde_adoption.py'))


class PdeAdoptionTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.module = importlib.util.module_from_spec(SPEC)
        SPEC.loader.exec_module(self.module)
        self.config = {'arc': {'documents': {'architecture': 'architecture.md',
                       'requirements': 'requirements.md', 'checklist': 'checklist.md'},
                       'mode': 'staged'}}
        for name in self.config['arc']['documents'].values():
            (self.root / name).write_text('# Canonical document\n', encoding='utf-8')
        self.folder = self.root / 'skills/example'
        self.folder.mkdir(parents=True)
        self.skill = self.folder / 'SKILL.md'
        self.skill.write_text('---\nname: example\ndescription: Local example\n---\n', encoding='utf-8')
        for provider in ('.agents', '.claude'):
            directory = self.root / provider / 'skills'
            directory.mkdir(parents=True)
            (directory / 'example').symlink_to(Path('..') / '..' / 'skills' / 'example', target_is_directory=True)
        self.manifest = {'source_revision': 'a' * 40, 'resources': {
            'skills/example/SKILL.md': {'sha256': self.module.digest(self.skill),
                'source_files': {'skills/example/SKILL.md': 'b' * 64},
                'disposition': 'adapted'}}, 'skills': ['example']}

    def check(self):
        return self.module.validate(self.root, self.config, self.manifest)

    def test_valid_inspection_does_not_write(self):
        before = sorted(str(p.relative_to(self.root)) for p in self.root.rglob('*'))
        self.assertEqual([], self.check())
        self.assertEqual(before, sorted(str(p.relative_to(self.root)) for p in self.root.rglob('*')))

    def test_detects_changed_resource(self):
        self.skill.write_text('Changed', encoding='utf-8')
        self.assertTrue(any('digest' in error for error in self.check()))

    def test_rejects_external_resource(self):
        self.manifest['resources']['../outside.md'] = self.manifest['resources']['skills/example/SKILL.md']
        self.assertTrue(any('outside' in error for error in self.check()))

    def test_requires_both_local_discovery_links(self):
        (self.root / '.claude/skills/example').unlink()
        self.assertTrue(any('discovery' in error for error in self.check()))

    def test_rejects_duplicate_authorities(self):
        self.config['arc']['documents']['requirements'] = 'architecture.md'
        self.assertTrue(any('distinct' in error for error in self.check()))

    def test_rejects_missing_authority(self):
        (self.root / 'requirements.md').unlink()
        self.assertTrue(any('authority' in error for error in self.check()))

    def test_rejects_unpinned_source(self):
        self.manifest['source_revision'] = 'main'
        self.assertTrue(any('revision' in error for error in self.check()))

    def test_rejects_absolute_discovery_link(self):
        link = self.root / '.agents/skills/example'
        link.unlink()
        link.symlink_to(self.folder, target_is_directory=True)
        self.assertTrue(any('discovery' in error for error in self.check()))

    def test_rejects_split_arc_directory(self):
        target = self.root / 'other/requirements.md'
        target.parent.mkdir()
        (self.root / 'requirements.md').rename(target)
        self.config['arc']['documents']['requirements'] = 'other/requirements.md'
        self.assertTrue(any('same directory' in error for error in self.check()))
