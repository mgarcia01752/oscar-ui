#!/usr/bin/env python3
# Copyright 2026 OSCAR-UI contributors
# SPDX-License-Identifier: Apache-2.0
"""Check local adoption identities and ARC discovery without installing or writing."""
import hashlib
import json
from pathlib import Path
import re
from typing import NewType, TypeAlias, TypedDict

AdoptionDiagnostics: TypeAlias = list[str]
ResourceDigest = NewType('ResourceDigest', str)


class ArcRegistration(TypedDict):
    """Locate canonical documents without duplicating their accepted contents."""
    documents: dict[str, str]
    mode: str


class AdoptionConfiguration(TypedDict):
    """Select the consumer-owned ARC document registration."""
    arc: ArcRegistration


class ResourceRecord(TypedDict):
    """Bind adapted local bytes to reviewed source-resource identities."""
    sha256: str
    source_files: dict[str, str]
    disposition: str


class AdoptionManifest(TypedDict):
    """Identify reviewed PDE source and the locally adapted skill closure."""
    source_revision: str
    resources: dict[str, ResourceRecord]
    skills: list[str]

ROOT = Path(__file__).resolve().parents[2]


def digest(path: Path) -> ResourceDigest:
    """Return the SHA-256 identity of exact local resource bytes; propagate read errors."""
    return ResourceDigest(hashlib.sha256(path.read_bytes()).hexdigest())


def _local(root: Path, name: str) -> Path:
    """Resolve a relative resource inside the checkout, rejecting redirected paths."""
    path = root / name
    if Path(name).is_absolute() or not path.resolve().is_relative_to(root.resolve()):
        raise ValueError('resource outside checkout: ' + name)
    if path.is_symlink():
        raise ValueError('redirected resource: ' + name)
    return path


def validate(root: Path, config: AdoptionConfiguration, manifest: AdoptionManifest) -> AdoptionDiagnostics:
    """Return identity/discovery errors without writing or executing configured commands.

    Inputs are decoded local JSON configuration. This structural check does not
    establish semantic adoption, task completion or native platform acceptance.
    """
    errors: AdoptionDiagnostics = []
    owners = config.get('arc', {}).get('documents', {})
    if set(owners) != {'architecture', 'requirements', 'checklist'} or len(set(owners.values())) != 3:
        errors.append('ARC requires three distinct canonical authorities')
    if len({Path(name).parent for name in owners.values()}) > 1:
        errors.append("ARC authorities must share the same directory")
    for name in owners.values():
        try:
            if not _local(root, name).is_file():
                errors.append('Missing authority: ' + name)
        except ValueError as error:
            errors.append(str(error))
    # A full Git object identity, e.g. forty hexadecimal digits, pins reviewed source.
    if not re.fullmatch(r'[0-9a-f]{40}', manifest.get('source_revision', '')):
        errors.append('PDE source revision must be a full commit identity')
    resources = manifest.get('resources', {})
    if not resources:
        errors.append('Missing adopted resource inventory')
    for name, record in resources.items():
        try:
            path = _local(root, name)
            if not path.is_file() or digest(path) != record.get('sha256'):
                errors.append('Resource digest mismatch: ' + name)
            if record.get('disposition') != 'adapted' or not record.get('source_files'):
                errors.append('Missing adaptation provenance: ' + name)
            for source_hash in record.get('source_files', {}).values():
                if not re.fullmatch(r'[0-9a-f]{64}', source_hash):
                    errors.append('Invalid source digest: ' + name)
        except (OSError, ValueError) as error:
            errors.append(str(error))
    for name in manifest.get('skills', []):
        try:
            folder = _local(root, 'skills/' + name)
            entry = folder / 'SKILL.md'
            if 'skills/' + name + '/SKILL.md' not in resources:
                errors.append('Untracked skill provenance: ' + name)
            if not entry.is_file() or '\nname: ' + name + '\n' not in entry.read_text(encoding='utf-8'):
                errors.append('Invalid skill metadata: ' + name)
            for provider in ('.agents', '.claude'):
                link = root / provider / 'skills' / name
                if (not link.is_symlink() or link.readlink().is_absolute()
                        or link.resolve() != folder.resolve()):
                    errors.append('Invalid discovery link: ' + str(link.relative_to(root)))
        except (OSError, ValueError) as error:
            errors.append(str(error))
    return errors


def main() -> int:
    """Inspect this checkout and return nonzero for invalid or missing adoption records."""
    try:
        config = json.loads((ROOT / '.foundation.json').read_text(encoding='utf-8'))
        manifest = json.loads((ROOT / 'skills/pde-reference/provenance.json').read_text(encoding='utf-8'))
        errors = validate(ROOT, config, manifest)
    except (OSError, ValueError, TypeError, AttributeError) as error:
        errors = [str(error)]
    for error in errors:
        print('[PDE] ' + error)
    if not errors:
        print('[PDE] Resource identities and ARC discovery passed; adoption remains staged.')
    return int(bool(errors))


if __name__ == '__main__':
    raise SystemExit(main())
