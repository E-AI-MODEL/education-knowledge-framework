"""Structural counterexamples for the combined index."""
import copy
import importlib.util
import unittest
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("build_catalog", ROOT / "knowledge/index/build_catalog.py")
catalog = importlib.util.module_from_spec(spec)
spec.loader.exec_module(catalog)


class IndexTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.reg = catalog.load(ROOT / "knowledge/index/registry.json")
        cls.archive = catalog.load(ROOT / "knowledge/index/archive-locators.json")
        cls.stored = catalog.load(ROOT / "knowledge/index/catalog.json")

    def test_exact_inputs_and_reproducibility(self):
        actual, status = catalog.verify(self.reg, self.archive, self.stored)
        self.assertEqual(len([r for r in actual["records"] if r["kind"] == "candidate_record"]), 1034)
        self.assertEqual(len([r for r in actual["records"] if r["kind"] == "curriculum_record"]), 238)
        self.assertEqual(len([r for r in actual["records"] if r["kind"] == "source_section"]), 364)
        self.assertEqual(len([r for r in actual["relations"] if r["kind"] == "candidate_relation"]), 1553)
        self.assertEqual(len([r for r in actual["relations"] if r["kind"] == "curriculum_comparison"]), 42)
        self.assertEqual(len(actual["source_locator_ids"]), 1695)
        self.assertGreater(status["local_pointer_resolved"], 0)
        self.assertEqual(status["local_line_resolved"], 375)
        self.assertEqual(status["legacy_pilot_selector_resolved"], 16)
        self.assertEqual(status.get("not_locally_resolved", 0), 0)
        self.assertEqual(status["archive_json_pointer_resolved"], 1288)
        self.assertEqual(status["archive_line_resolved"], 407)
        self.assertEqual(status.get("archive_unresolved", 0), 0)

    def test_legacy_pilot_selector_rejects_missing_ambiguous_and_unknown_targets(self):
        verify = catalog.verify_legacy_pilot_selector
        verify({"command_library": {"command_profiles": {"/flits": {}}}},
               "SRC-000002", "command_library.command_profiles./flits")
        verify({"legacy_band_fix_defaults": [
            {"legacy_rubric_id": "K_KennisType", "legacy_band_id": "K1"},
            {"legacy_rubric_id": "K_KennisType", "legacy_band_id": "K2"},
        ]}, "SRC-000004", "legacy_band_fix_defaults[legacy_rubric_id=K_KennisType,legacy_band_id=K1]")
        with self.assertRaisesRegex(ValueError, "Unresolved legacy pilot selector"):
            verify({"command_library": {"command_profiles": {}}},
                   "SRC-000002", "command_library.command_profiles./flits")
        with self.assertRaisesRegex(ValueError, "Ambiguous legacy pilot selector"):
            verify({"workforms": [{"slug": "feedback-redo"}, {"slug": "feedback-redo"}]},
                   "SRC-000010", "workforms[slug=feedback-redo]")
        with self.assertRaisesRegex(ValueError, "Unsupported legacy pilot selector"):
            verify({"workforms": [{"id": "feedback-redo"}]},
                   "SRC-000010", "workforms[id=feedback-redo]")

    def test_cross_batch_relations_are_version_bound_and_bidirectional(self):
        aid = self.reg["inputs"]["cross_batch_relation_artifact_id"]
        doc = catalog.load(ROOT / "knowledge/index/cross-batch-relations.json")
        arts = {a["id"]: a for a in self.reg["artifacts"]}
        known = {r["id"]: copy.deepcopy(r) for r in self.stored["records"]}
        for row in known.values():
            row.pop("cross_batch_relation_ids", None)
        existing = [e for e in self.stored["relations"] if e["artifact_id"] != aid]
        predicates = {r["id"] for r in catalog.load(ROOT / "knowledge/register/relations.json")["relations"]}
        def run(value):
            return catalog.build_cross_batch_relations(self.reg, arts, known, predicates, existing,
                                                       lambda _: value)
        expected = [e for e in self.stored["relations"] if e["artifact_id"] == aid]
        self.assertEqual(len(expected), 432)
        self.assertEqual(run(doc), expected)
        for e in expected:
            for endpoint in (e["subject_id"], e["object_id"]):
                self.assertIn(e["id"], known[endpoint]["cross_batch_relation_ids"])
        wrong = copy.deepcopy(doc)
        wrong["relations"][0]["subject_version"]["blob_sha"] = "0" * 40
        with self.assertRaisesRegex(ValueError, "Stale cross-batch endpoint"):
            run(wrong)
        wrong = copy.deepcopy(doc)
        wrong["relations"][0]["object_id"] = "missing-record"
        with self.assertRaisesRegex(ValueError, "Unresolved cross-batch endpoint"):
            run(wrong)
        wrong = copy.deepcopy(doc)
        wrong["relations"][0]["production_admitted"] = True
        with self.assertRaisesRegex(ValueError, "Unauthorized cross-batch admission"):
            run(wrong)
        wrong = copy.deepcopy(doc)
        wrong["relations"].append({**wrong["relations"][0], "id": "CBR-999999"})
        with self.assertRaisesRegex(ValueError, "duplicate cross-batch predicate"):
            run(wrong)

    def test_bad_archive_pointer_rejected(self):
        a = copy.deepcopy(self.archive)
        row = next(r for r in a["locators"] if r["selector"].startswith("/"))
        row["selector"] = "/__nonexistent_archive_key__"
        with self.assertRaisesRegex(ValueError, "Unresolved JSON pointer"):
            catalog.build(self.reg, a, check_hashes=False)

    def test_bad_archive_line_rejected(self):
        a = copy.deepcopy(self.archive)
        row = next(r for r in a["locators"] if r["selector"].startswith("L"))
        row["selector"] = "L999999999"
        with self.assertRaisesRegex(ValueError, "Unresolved archive line selector"):
            catalog.build(self.reg, a, check_hashes=False)

    def test_duplicate_identity_rejected(self):
        reg = copy.deepcopy(self.reg)
        reg["sources"].append(reg["sources"][0])
        with self.assertRaisesRegex(ValueError, "duplicate"):
            catalog.build(reg, self.archive, check_hashes=False)

    def test_wrong_blob_rejected(self):
        reg = copy.deepcopy(self.reg)
        a = next(a for a in reg["artifacts"] if a["availability"] == "local_exact")
        a["publication_blob_sha"] = "0" * 40
        a["availability"] = "local_revised"
        with self.assertRaisesRegex(ValueError, "hash mismatch"):
            catalog.build(reg, self.archive)

    def test_missing_alias_rejected(self):
        reg = copy.deepcopy(self.reg)
        reg["aliases"].pop()
        with self.assertRaisesRegex(ValueError, "Unregistered batch source alias"):
            catalog.build(reg, self.archive, check_hashes=False)

    def test_wrong_alias_version_rejected(self):
        reg = copy.deepcopy(self.reg)
        reg["aliases"][0]["source_version_as_recorded"] = "incorrect"
        with self.assertRaisesRegex(ValueError, "Batch alias metadata mismatch"):
            catalog.build(reg, self.archive, check_hashes=False)

    def test_archive_cannot_appear_local(self):
        reg = copy.deepcopy(self.reg)
        # Isolate this rule from the actual publication inventory: the fixture
        # must also work after every historical artifact has been transferred.
        artifact_id = "ART-999998"
        path = "__test_archive_only__/source.json"
        self.assertNotIn(artifact_id, {a["id"] for a in reg["artifacts"]})
        self.assertNotIn(path, {a["publication_path"] for a in reg["artifacts"]})
        self.assertNotIn(path, {a["provenance"]["path"] for a in reg["artifacts"]})
        a = dict(
            id=artifact_id, origin="source_snapshot",
            publication_path=None, publication_blob_sha=None,
            availability="retained_in_source_archive",
            provenance=dict(path=path, blob_sha="a" * 40, byte_size=0))
        reg["artifacts"].append(a)
        reg["source_snapshot"]["artifact_count"] += 1
        actual, _ = catalog.build(reg, self.archive, check_hashes=False)
        self.assertEqual(actual, self.stored)
        for field, value in (("publication_path", path),
                             ("publication_blob_sha", "b" * 40)):
            with self.subTest(field=field):
                a[field] = value
                try:
                    with self.assertRaisesRegex(ValueError, "Archive-only artifact"):
                        catalog.build(reg, self.archive, check_hashes=False)
                finally:
                    a[field] = None

    def test_duplicate_publication_path_rejected(self):
        reg = copy.deepcopy(self.reg)
        local = [a for a in reg["artifacts"] if a["publication_path"]]
        local[1]["publication_path"] = local[0]["publication_path"]
        with self.assertRaisesRegex(ValueError, "publication file paths: duplicate"):
            catalog.build(reg, self.archive, check_hashes=False)

    def test_catalogue_cannot_invent_relation(self):
        altered = copy.deepcopy(self.stored)
        altered["relations"][0]["object_id"] = "not-a-record"
        with self.assertRaisesRegex(ValueError, "differs from registered inputs"):
            catalog.verify(self.reg, self.archive, altered, check_hashes=False)

    def test_wrong_taxonomy_route_rejected(self):
        a = copy.deepcopy(self.archive)
        a["locators"][0]["family_ids"] = ["F99"]
        with self.assertRaisesRegex(ValueError, "Unknown taxonomy route"):
            catalog.build(self.reg, a, check_hashes=False)

    def test_unregistered_payload_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            payload = root / "knowledge/candidates/new.json"
            payload.parent.mkdir(parents=True)
            payload.write_text("{}", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Unregistered payload file"):
                catalog.check_registered_payloads(root, set())
            catalog.check_registered_payloads(root, {payload.resolve()})

    def test_undeclared_batch_rejected(self):
        reg = copy.deepcopy(self.reg)
        reg["inputs"]["candidate_batch_artifact_ids"].pop()
        with self.assertRaisesRegex(ValueError, "Undeclared or missing candidate batch"):
            catalog.build(reg, self.archive, check_hashes=False)

    def test_native_artifact_does_not_change_source_inventory(self):
        reg = copy.deepcopy(self.reg)
        path = ROOT / "knowledge/index/catalog.json"
        digest = catalog.blob(path)
        reg["artifacts"].append(dict(
            id="ART-999999", origin="publication_native",
            publication_path="knowledge/index/catalog.json",
            publication_blob_sha=digest, availability="local_exact",
            provenance=dict(path="knowledge/index/catalog.json", blob_sha=digest,
                            byte_size=path.stat().st_size)))
        actual, _ = catalog.build(reg, self.archive, check_hashes=True)
        self.assertEqual(actual, self.stored)
        self.assertEqual(reg["source_snapshot"]["artifact_count"], 573)

    def test_bad_pointer_rejected(self):
        with self.assertRaisesRegex(ValueError, "Unresolved JSON pointer"):
            catalog.pointer({"a": [1]}, "/a/1")
        with self.assertRaisesRegex(ValueError, "Invalid array pointer"):
            catalog.pointer({"a": [1]}, "/a/-1")

    def test_escaped_pointer(self):
        self.assertEqual(catalog.pointer({"a/b": {"~": 3}}, "/a~1b/~0"), 3)
