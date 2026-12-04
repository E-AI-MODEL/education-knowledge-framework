"""Check version-bound identity registration and reject unsafe normalizations."""
import copy
import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("build_catalog", ROOT / "knowledge/index/build_catalog.py")
catalog = importlib.util.module_from_spec(spec)
spec.loader.exec_module(catalog)


class IdentityDecisionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = catalog.load(ROOT / "knowledge/index/registry.json")
        cls.stored = catalog.load(ROOT / "knowledge/index/catalog.json")
        cls.arts = {a["id"]: a for a in cls.registry["artifacts"]}
        cls.sources = {s["id"]: s for s in cls.registry["sources"]}
        cls.known = {r["id"]: r for r in cls.stored["records"]}
        cls.decisions = catalog.load(ROOT / "knowledge/index/identity-decisions.json")
        cls.batches = set(cls.registry["inputs"]["candidate_batch_artifact_ids"])

    def read_artifact(self, aid):
        return catalog.load(ROOT / self.arts[aid]["publication_path"])

    def normalize(self, doc, reader=None):
        return catalog.normalize_index(doc, self.known, reader or self.read_artifact,
                                       self.arts, self.sources, self.batches)

    def test_complete_comparison_and_exact_source_identities(self):
        members, anchors = self.normalize(self.decisions)
        self.assertEqual(len(members), 1034)
        self.assertEqual(len(self.decisions["comparisons"]), 384)
        self.assertEqual(len(self.decisions["identities"]), 10)
        self.assertEqual(len(anchors), 4)
        self.assertEqual(sum(m["identity_id"] is not None for m in members.values()), 20)
        self.assertEqual(anchors["NLVO-KD2006-22"], "NID-000001")
        self.assertEqual(members["WI-ASIS"]["identity_id"], members["PP002-WI-B01"]["identity_id"])
        self.assertNotEqual(members["WI-ASIS"]["identity_id"], members["WI-TOBE"]["identity_id"])
        self.assertEqual(members["PP002-WI-K01"]["identity_id"], members["WI-FRACTION"]["identity_id"])
        self.assertIsNone(members["PP002-WI-K02"]["identity_id"])

    def test_no_didactic_records_or_relations_replaced(self):
        rows = [r for r in self.stored["records"] if r["kind"] == "candidate_record"]
        edges = [r for r in self.stored["relations"] if r["kind"] == "candidate_relation"]
        self.assertEqual(len(rows), 1034)
        self.assertEqual(len(edges), 1553)
        for aid in self.batches:
            batch = self.read_artifact(aid)
            self.assertEqual({r["id"] for r in batch["records"]},
                             {r["id"] for r in rows if r["artifact_id"] == aid})
            self.assertEqual({(r["id"], r["subject_id"], r["predicate"], r["object_id"])
                              for r in batch["relations"]},
                             {(r["id"], r["subject_id"], r["predicate"], r["object_id"])
                              for r in edges if r["artifact_id"] == aid})
        self.assertTrue(all(not r["production_admitted"] for r in rows + edges))

    def test_missing_record_rejected(self):
        doc = copy.deepcopy(self.decisions)
        doc["comparisons"][0]["record_ids"].pop()
        with self.assertRaisesRegex(ValueError, "record coverage mismatch"):
            self.normalize(doc)

    def test_duplicate_group_membership_rejected(self):
        doc = copy.deepcopy(self.decisions)
        doc["comparisons"][1]["record_ids"].append(doc["comparisons"][0]["record_ids"][0])
        with self.assertRaisesRegex(ValueError, "Duplicate comparison membership"):
            self.normalize(doc)

    def test_stale_batch_rejected(self):
        doc = copy.deepcopy(self.decisions)
        doc["batch_versions"][0]["blob_sha"] = "0" * 40
        with self.assertRaisesRegex(ValueError, "Stale normalization batch"):
            self.normalize(doc)

    def test_cross_version_curriculum_alias_rejected(self):
        doc = copy.deepcopy(self.decisions)
        doc["identities"][0]["canonical_curriculum_id"] = "NLVO-KD2026-10-A"
        with self.assertRaisesRegex(ValueError, "Curriculum identity evidence mismatch"):
            self.normalize(doc)

    def test_mismatched_source_text_rejected(self):
        aid = self.known["WI-ASIS"]["artifact_id"]
        def reader(artifact_id):
            value = self.read_artifact(artifact_id)
            if artifact_id == aid:
                next(r for r in value["records"] if r["id"] == "WI-ASIS")["content"]["original_statement"] = "Gewijzigde tekst"
            return value
        with self.assertRaisesRegex(ValueError, "Curriculum identity evidence mismatch"):
            self.normalize(self.decisions, reader)

    def test_different_record_type_not_identical(self):
        doc = copy.deepcopy(self.decisions)
        identity = next(x for x in doc["identities"] if x["label"] == "Breuk als quotiënt")
        identity["record_ids"].append("PP002-WI-K02")
        with self.assertRaisesRegex(ValueError, "Identity type mismatch"):
            self.normalize(doc)

    def test_scope_required(self):
        doc = copy.deepcopy(self.decisions)
        doc["identities"][4]["meaning_scope"] = ""
        with self.assertRaisesRegex(ValueError, "Missing identity scope"):
            self.normalize(doc)

    def test_automatic_merge_or_admission_rejected(self):
        for field in ("record_merge", "production_admitted"):
            with self.subTest(field=field):
                doc = copy.deepcopy(self.decisions)
                doc["identities"][4][field] = True
                with self.assertRaisesRegex(ValueError, "Unauthorized record merge or admission"):
                    self.normalize(doc)


if __name__ == "__main__":
    unittest.main()
