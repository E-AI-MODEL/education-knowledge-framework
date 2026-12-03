"""Offline evidence that the full locked source tree is locally reconstructible."""
import copy
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

REPO = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location(
    "export_source_snapshot", REPO / "knowledge/index/export_source_snapshot.py")
snapshot = importlib.util.module_from_spec(spec)
spec.loader.exec_module(snapshot)


class SourceSnapshotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = json.loads((REPO / "knowledge/index/registry.json").read_text(encoding="utf-8"))
        cls.artifacts = {a["id"]: a for a in cls.registry["artifacts"]}

    def test_exact_locked_tree(self):
        data, result = snapshot.verify_snapshot(self.registry)
        self.assertEqual(len(data), 573)
        self.assertEqual(result["bytes"], 16528191)
        self.assertEqual(result["source_commit"], "4805dd82398d06e344db67d61080119bfce7c218")
        self.assertEqual(result["source_tree"], "e2be5eb59cc2eadc0b6721827f1a901cb1f95444")
        self.assertTrue(all(a["publication_path"] for a in self.artifacts.values()
                            if a["origin"] == "source_snapshot"))

    def test_research_collection_is_separate_and_complete(self):
        expected = {"ART-000001", "ART-000037"}
        expected.update(f"ART-{i:06}" for i in range(3, 36))
        expected.update(f"ART-{i:06}" for i in range(559, 574))
        self.assertEqual(len(expected), 50)
        collection = next(c for c in self.registry["collections"] if c["id"] == "COL-000009")
        self.assertEqual(expected, {aid for aid in collection["artifact_ids"]
                                    if self.artifacts[aid]["origin"] == "source_snapshot"})
        for aid in expected:
            row = self.artifacts[aid]
            if "historical_original" in row["provenance"]:
                self.assertEqual(row["availability"], "local_revised")
                path, data = snapshot.historical_original(REPO, row["provenance"], {})
                self.assertEqual(snapshot.git_hash("blob", data), row["provenance"]["blob_sha"])
                self.assertEqual(len(data), row["provenance"]["byte_size"])
                if not row["provenance"]["historical_original"].get("original_path_from_history"):
                    self.assertEqual(path, row["provenance"]["path"])
            else:
                self.assertEqual(row["availability"], "local_exact")
            self.assertEqual(row["publication_path"], "technical-research/" + row["provenance"]["path"])
        self.assertFalse((REPO / ".github/workflows/knowledge-validation.yml").exists())

    def test_missing_original_revision_rejected(self):
        reg = copy.deepcopy(self.registry)
        revised = next(a for a in reg["artifacts"] if a["origin"] == "source_snapshot"
                       and a["availability"] == "local_revised"
                       and "historical_original" not in a["provenance"])
        reg["artifacts"] = [a for a in reg["artifacts"]
                            if a["provenance"].get("source_snapshot_artifact_id") != revised["id"]]
        with self.assertRaisesRegex(ValueError, "Exact original revision missing or ambiguous"):
            snapshot.verify_snapshot(reg)

    def test_historical_original_must_resolve_exactly(self):
        row = copy.deepcopy(next(a for a in self.registry["artifacts"]
                                 if a["origin"] == "source_snapshot"
                                 and "historical_original" in a["provenance"]))
        row["provenance"]["historical_original"]["commit"] = "0" * 40
        with self.assertRaisesRegex(ValueError, "Pinned original history unavailable"):
            snapshot.historical_original(REPO, row["provenance"], {})

    def test_wrong_tree_rejected(self):
        reg = copy.deepcopy(self.registry)
        reg["source_snapshot"]["tree"] = "0" * 40
        with self.assertRaisesRegex(ValueError, "Reconstructed source tree hash mismatch"):
            snapshot.verify_snapshot(reg)

    def test_export_isolated_and_byte_identical(self):
        with tempfile.TemporaryDirectory() as temp:
            dest = Path(temp) / "snapshot"
            report = snapshot.export_snapshot(self.registry, dest)
            entries = []
            for p in dest.rglob("*"):
                if p.is_file():
                    entries.append((p.relative_to(dest).as_posix(), snapshot.git_hash("blob", p.read_bytes())))
            self.assertEqual(len(entries), report["original_files"])
            self.assertEqual(snapshot.tree_hash(entries), report["source_tree"])
            with self.assertRaisesRegex(ValueError, "already exists"):
                snapshot.export_snapshot(self.registry, dest)

    def test_unsafe_path_rejected(self):
        for path in ("/absolute", "../escape", "dir/../escape", "dir\\escape", "a//b"):
            with self.subTest(path=path):
                with self.assertRaisesRegex(ValueError, "Unsafe path"):
                    snapshot.parts(path)


if __name__ == "__main__":
    unittest.main()
