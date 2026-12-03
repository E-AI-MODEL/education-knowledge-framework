"""Publication-specific checks. These establish structural consistency only."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[2]
REPO = ROOT.parent

def load(rel):
    return json.loads((ROOT / rel).read_text(encoding='utf-8'))

def blob(path):
    data = path.read_bytes()
    return hashlib.sha1(f'blob {len(data)}\0'.encode() + data).hexdigest()

class PublicationTests(unittest.TestCase):
    def test_locked_source_and_publication_revision(self):
        manifest = load('framework/manifest.json')
        changed = []
        for entry in manifest['canonical_files']:
            self.assertEqual(blob(ROOT / entry['path']), entry['blob_sha'])
            self.assertRegex(entry['source_blob_sha'], r'^[0-9a-f]{40}$')
            if entry['source_blob_sha'] != entry['blob_sha']:
                self.assertTrue(entry.get('editorial_change'))
                changed.append(entry['path'])
        self.assertEqual(len(changed), manifest['publication']['canonical_files_editorially_revised'])
        self.assertEqual(len(manifest['canonical_files']) - len(changed),
                         manifest['publication']['canonical_files_unchanged'])
        self.assertFalse(manifest['validation']['release_admission'])

    def test_current_register_hash_references(self):
        addendum = load('register/record-contracts-addendum.json')
        self.assertEqual(addendum['base_contract_blob'], blob(ROOT / 'register/record-contracts.json'))
        status = load('register/record-type-profile-status.json')
        for path, digest in status['taxonomy_source_blobs'].items():
            self.assertEqual(blob(ROOT / path), digest, path)
        self.assertEqual(status['counts']['production_admitted'], 0)
        self.assertTrue(all(not r['production_admitted'] for r in status['records']))

    def test_excluded_publication_name_absent(self):
        # Check the tracked publication, not historic Git objects. Keep the
        # excluded four-letter token out of the public tree itself.
        excluded = "1b6405d1ef5a816105210b20a8f0fc129869a25876e45c0891e4f6d972bf74c2"
        paths = subprocess.check_output(["git", "-C", str(REPO), "ls-files", "-z"])
        known_safe = set()
        for raw in paths.split(b"\0"):
            if not raw:
                continue
            path = raw.decode("utf-8")
            data = raw.lower() + b"\n" + (REPO / path).read_bytes().lower()
            # Cache distinct substrings so repeated source data is cheap.
            tokens = set(re.findall(rb"(?=([a-z]{4}))", data)) - known_safe
            self.assertFalse(any(hashlib.sha256(token).hexdigest() == excluded
                                 for token in tokens), f"Excluded name in tracked file: {path}")
            known_safe.update(tokens)

    def test_public_reading_links(self):
        docs = [REPO / 'README.md', REPO / 'docs/PUBLICATION.md', ROOT / 'README.md',
                ROOT / 'framework/README.md', ROOT / 'framework/USAGE.md', ROOT / 'framework/VALIDATION.md',
                ROOT / 'register/MASTER.md']
        for doc in docs:
            for target in re.findall(r'\]\(([^)]+)\)', doc.read_text(encoding='utf-8')):
                if '://' in target or target.startswith('#'):
                    continue
                path = (doc.parent / target.split('#', 1)[0]).resolve()
                self.assertTrue(path.is_relative_to(REPO), str(doc))
                self.assertTrue(path.exists(), f'{doc}: {target}')

if __name__ == '__main__':
    unittest.main()
