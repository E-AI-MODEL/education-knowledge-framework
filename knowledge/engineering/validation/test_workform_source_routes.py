"""Check complete, traceable derivation of the first workform source."""
import copy
import importlib.util
import json
from pathlib import Path
import unittest

REPO = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("build_catalog", REPO / "knowledge/index/build_catalog.py")
catalog = importlib.util.module_from_spec(spec)
spec.loader.exec_module(catalog)


class WorkformSourceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = catalog.load(REPO / "knowledge/index/registry.json")
        cls.archive = catalog.load(REPO / "knowledge/index/archive-locators.json")
        cls.stored = catalog.load(REPO / "knowledge/index/catalog.json")
        cls.arts = {a["id"]: a for a in cls.registry["artifacts"]}
        cls.sources = {s["id"]: s for s in cls.registry["sources"]}
        cls.locators = {l["id"]: l for l in cls.archive["locators"]}
        cls.aliases = {(a["batch_artifact_id"], a["alias"]): a for a in cls.registry["aliases"]}
        cls.route_aid = cls.registry["inputs"]["source_route_artifact_ids"][0]
        cls.doc = cls.read_artifact(cls.route_aid)
        cls.batch = cls.read_artifact("ART-000617")
        cls.manifest = catalog.load(REPO / "knowledge/candidates/workforms-001/manifest.json")

    @classmethod
    def read_artifact(cls, aid):
        return catalog.load(REPO / cls.arts[aid]["publication_path"])

    def routes(self, doc, locators=None, route_aid=None, overrides=None):
        route_aid = self.route_aid if route_aid is None else route_aid
        overrides = {} if overrides is None else overrides
        known = {r["id"]: copy.deepcopy(r) for r in self.stored["records"]}
        for row in known.values():
            row.pop("historical_locator_ids", None)
        def reader(aid):
            if aid == route_aid:
                return doc
            return overrides[aid] if aid in overrides else self.read_artifact(aid)
        return catalog.build_source_routes(self.registry, self.arts, self.sources,
                                           self.locators if locators is None else locators,
                                           known, self.aliases, reader)

    def test_complete_source_and_manifest(self):
        rows = self.routes(self.doc)
        first_rows = [r for r in rows if r["artifact_id"] == self.route_aid]
        self.assertEqual(len(first_rows), 64)
        self.assertEqual(len(rows), 121)
        self.assertEqual(rows, self.stored["source_routes"])
        self.assertEqual(len(self.batch["records"]), 47)
        self.assertEqual(len(self.batch["relations"]), 13)
        self.assertEqual(self.manifest["created_record_ids"], [r["id"] for r in self.batch["records"]])
        self.assertEqual(self.manifest["quality_results"]["record_blob_sha"],
                         self.arts["ART-000617"]["publication_blob_sha"])
        from collections import Counter
        self.assertEqual(Counter(r["disposition"] for r in first_rows),
                         {"new_candidate_derivation": 47, "historical_category_route": 15,
                          "existing_source_derivation": 1, "related_existing_variant": 1})
        self.assertEqual(len({r["target_record_id"] for r in first_rows}), 49)
        self.assertTrue(all(not r["production_admitted"] for r in self.doc["routes"]))
        for row in self.stored["records"]:
            expected = [r["locator_id"] for r in rows if r["target_record_id"] == row["id"]]
            self.assertEqual(row.get("historical_locator_ids", []), expected)

    def test_second_source_complete_and_existing_records_reused(self):
        aid = "ART-000625"
        doc = self.read_artifact(aid)
        batch = self.read_artifact("ART-000624")
        manifest = catalog.load(REPO / "knowledge/candidates/workforms-002/manifest.json")
        rows = self.routes(doc, route_aid=aid)
        second = [r for r in rows if r["artifact_id"] == aid]
        from collections import Counter
        self.assertEqual(rows, self.stored["source_routes"])
        self.assertEqual(len(second), 57)
        self.assertEqual(Counter(r["disposition"] for r in second),
                         {"new_candidate_derivation": 55, "existing_source_derivation": 1,
                          "related_existing_variant": 1})
        self.assertEqual(len(batch["records"]), 55)
        self.assertEqual(len(batch["relations"]), 54)
        self.assertEqual(manifest["created_record_ids"], [r["id"] for r in batch["records"]])
        self.assertEqual(manifest["quality_results"]["record_blob_sha"],
                         self.arts["ART-000624"]["publication_blob_sha"])
        self.assertEqual({r["locator_id"] for r in second},
                         {l["id"] for l in self.archive["locators"] if l["source_id"] == "SRC-000010"})
        reused = {r["locator_id"]: r["target_record_id"] for r in second
                  if r["disposition"] != "new_candidate_derivation"}
        self.assertEqual(reused, {"LOC-000233": "WF-000028", "LOC-000234": "DK-000008"})
        self.assertTrue(all(not r["production_admitted"] for r in doc["routes"]))
        self.assertEqual(len({r["locator_id"] for r in rows}), 121)

    def test_legacy_slug_must_identify_exact_source_activity(self):
        aid = "ART-000625"
        doc = self.read_artifact(aid)
        source = self.read_artifact("ART-000465")
        changed = copy.deepcopy(source)
        changed["workforms"][18]["slug"] = "different-slug"
        with self.assertRaisesRegex(ValueError, "Unresolved existing derivation"):
            self.routes(doc, route_aid=aid, overrides={"ART-000465": changed})
        ambiguous = copy.deepcopy(source)
        ambiguous["workforms"][17]["slug"] = ambiguous["workforms"][18]["slug"]
        with self.assertRaisesRegex(ValueError, "Unresolved existing derivation"):
            self.routes(doc, route_aid=aid, overrides={"ART-000465": ambiguous})
        wrong = copy.deepcopy(doc)
        row = next(r for r in wrong["routes"] if r["disposition"] == "existing_source_derivation")
        row["target_record_id"] = "WF-000048"
        with self.assertRaisesRegex(ValueError, "Unresolved existing derivation"):
            self.routes(wrong, route_aid=aid)

    def test_second_source_missing_route_rejected(self):
        aid = "ART-000625"
        doc = self.read_artifact(aid)
        doc["routes"].pop()
        with self.assertRaisesRegex(ValueError, "Incomplete source-route coverage"):
            self.routes(doc, route_aid=aid)

    def test_undeclared_route_input_rejected(self):
        reg = copy.deepcopy(self.registry)
        reg["inputs"]["source_route_artifact_ids"] = []
        with self.assertRaisesRegex(ValueError, "Undeclared or missing source-route input"):
            catalog.build(reg, self.archive, check_hashes=False)

    def test_missing_source_route_rejected(self):
        doc = copy.deepcopy(self.doc)
        doc["routes"].pop()
        with self.assertRaisesRegex(ValueError, "Incomplete source-route coverage"):
            self.routes(doc)

    def test_wrong_derivation_target_rejected(self):
        doc = copy.deepcopy(self.doc)
        row = next(r for r in doc["routes"] if r["disposition"] == "new_candidate_derivation")
        row["target_record_id"] = "WF-000047"
        with self.assertRaisesRegex(ValueError, "Unresolved derivation"):
            self.routes(doc)

    def test_wrong_category_target_rejected(self):
        doc = copy.deepcopy(self.doc)
        row = next(r for r in doc["routes"] if r["disposition"] == "historical_category_route")
        row["target_record_id"] = "WF-000047"
        with self.assertRaisesRegex(ValueError, "Historical category does not match activity"):
            self.routes(doc)

    def test_historical_categories_keep_distinct_source_family(self):
        categories = [r for r in self.doc["routes"]
                      if r["disposition"] == "historical_category_route"]
        self.assertEqual(len(categories), 15)
        for row in categories:
            self.assertIn("F10", self.locators[row["locator_id"]]["family_ids"])
            self.assertNotIn("F07", self.locators[row["locator_id"]]["family_ids"])
            self.assertIn("F07", self.locators[row["activity_locator_id"]]["family_ids"])
        self.assertEqual(self.routes(self.doc), self.stored["source_routes"])

    def test_wrong_source_family_rejected(self):
        for kind, wrong_family in (("historical_category_route", "F07"),
                                   ("new_candidate_derivation", "F10")):
            with self.subTest(disposition=kind):
                row = next(r for r in self.doc["routes"] if r["disposition"] == kind)
                locators = copy.deepcopy(self.locators)
                locators[row["locator_id"]]["family_ids"] = [wrong_family]
                with self.assertRaisesRegex(ValueError, "Incompatible route target"):
                    self.routes(self.doc, locators)

    def test_stale_source_rejected(self):
        doc = copy.deepcopy(self.doc)
        doc["source_blob_sha"] = "0" * 40
        with self.assertRaisesRegex(ValueError, "Stale source-route snapshot"):
            self.routes(doc)

    def test_stale_target_rejected(self):
        doc = copy.deepcopy(self.doc)
        doc["target_batch_versions"][0]["blob_sha"] = "0" * 40
        with self.assertRaisesRegex(ValueError, "Stale route target batch"):
            self.routes(doc)

    def test_admission_not_inferred(self):
        doc = copy.deepcopy(self.doc)
        doc["routes"][0]["production_admitted"] = True
        with self.assertRaisesRegex(ValueError, "Source-route provenance or status mismatch"):
            self.routes(doc)


if __name__ == "__main__":
    unittest.main()
