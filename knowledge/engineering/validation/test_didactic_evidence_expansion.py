"""Check the first targeted knowledge expansion, including baseline preservation."""
import json
from pathlib import Path
import subprocess
import unittest

REPO = Path(__file__).resolve().parents[3]
DIR = REPO / "knowledge/candidates/didactic-evidence-001"
BASE = "b378f8b5f6fbb53861776568eaf281634e1f9524"


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


class DidacticEvidenceExpansionTests(unittest.TestCase):
    def test_expansion_without_replacing_baseline(self):
        before = json.loads(subprocess.check_output(
            ["git", "-C", str(REPO), "show", BASE + ":knowledge/index/catalog.json"]))
        after = load(REPO / "knowledge/index/catalog.json")
        batch = load(DIR / "records.json")
        old_records = {r["id"]: r for r in before["records"]}
        new_records = {r["id"]: r for r in after["records"]}
        old_edges = {r["id"]: r for r in before["relations"]}
        new_edges = {r["id"]: r for r in after["relations"]}
        self.assertEqual(len(batch["records"]), 55)
        self.assertEqual(len(batch["relations"]), 53)
        self.assertEqual(len(set(new_records) - set(old_records)), 55)
        self.assertEqual(len(set(new_edges) - set(old_edges)), 72)
        self.assertTrue(set(old_records) <= set(new_records))
        self.assertTrue(set(old_edges) <= set(new_edges))
        for rid, r in old_records.items():
            previous = {k: v for k, v in r.items() if k != "cross_batch_relation_ids"}
            current = {k: v for k, v in new_records[rid].items() if k != "cross_batch_relation_ids"}
            self.assertEqual(previous, current, rid)
            self.assertTrue(set(r.get("cross_batch_relation_ids", [])) <=
                            set(new_records[rid].get("cross_batch_relation_ids", [])))
        for eid, e in old_edges.items():
            self.assertEqual(e, new_edges[eid], eid)
        old_types = {r["type_id"] for r in before["records"] if r["kind"] == "candidate_record"}
        new_types = {r["type_id"] for r in batch["records"]}
        self.assertEqual(len(old_types), 101)
        self.assertEqual(len(new_types), 51)
        self.assertFalse(old_types & new_types)
        self.assertEqual(len(old_types | new_types), 152)
        self.assertEqual(before["source_routes"], after["source_routes"])
        self.assertEqual(before["source_reviews"], after["source_reviews"])
        self.assertEqual(before["source_locator_ids"], after["source_locator_ids"])

    def test_source_and_design_boundary(self):
        batch = load(DIR / "records.json")
        notes = load(DIR / "source-notes.json")
        design = load(DIR / "design-notes.json")
        self.assertEqual(len(notes["entries"]), 5)
        self.assertEqual(design["status"], "new_author_design_not_observed")
        self.assertEqual(batch["status"], "candidate")
        self.assertTrue(all(r["quality_status"]["subject_matter"] == "not_checked"
                            for r in batch["records"]))
        goal = next(r for r in batch["records"] if r["id"] == "DID001-G01")
        self.assertEqual(goal["content"]["original_statement"], design["goal"]["statement"])
        manifest = load(DIR / "manifest.json")
        self.assertEqual(set(manifest["created_record_ids"]), {r["id"] for r in batch["records"]})
        self.assertEqual(set(manifest["created_relation_ids"]), {r["id"] for r in batch["relations"]})
