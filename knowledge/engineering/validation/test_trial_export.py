"""Verify the documented trial export against the checked-out repository."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from engineering.export_trial import ROOT, load_package, read, write_package


class TrialExportTest(unittest.TestCase):
    def test_roundtrip(self):
        data, manifest = load_package(ROOT)
        catalog = read(ROOT / "knowledge/index/catalog.json")
        for group, table, kind in (
            ("records", "records", "candidate_record"),
            ("relations", "relations", "candidate_relation"),
            ("curriculum", "records", "curriculum_record"),
        ):
            self.assertEqual(
                [row["data"]["id"] for row in data[group]],
                [row["id"] for row in catalog[table] if row["kind"] == kind],
            )

        with tempfile.TemporaryDirectory() as workdir:
            target = Path(workdir) / "trial"
            write_package(ROOT, target, data, manifest)
            saved = read(target / "manifest.json")
            for name, rows in data.items():
                with (target / f"{name}.jsonl").open(encoding="utf-8") as file:
                    self.assertEqual([json.loads(line) for line in file], rows)
                self.assertEqual(saved["counts"][name], len(rows))
            for path, digest in saved["files_sha256"].items():
                self.assertEqual(hashlib.sha256((target / path).read_bytes()).hexdigest(), digest)
            self.assertTrue((target / "LICENSE.md").is_file())
            with self.assertRaises(ValueError):
                write_package(ROOT, target, data, manifest)
