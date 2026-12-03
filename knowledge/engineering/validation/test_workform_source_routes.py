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
                                           known, self.aliases, reader,
                                           lambda aid: (REPO / self.arts[aid]["publication_path"]).read_text(encoding="utf-8"))

    def test_complete_source_and_manifest(self):
        rows = self.routes(self.doc)
        first_rows = [r for r in rows if r["artifact_id"] == self.route_aid]
        self.assertEqual(len(first_rows), 64)
        self.assertEqual(len(rows), 1465)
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
        self.assertEqual(len({r["locator_id"] for r in rows}), 1465)

    def test_four_didactic_sources_complete(self):
        from collections import Counter
        rows = self.routes(self.doc)
        self.assertEqual(rows, self.stored["source_routes"])
        self.assertEqual(len(rows), 1465)
        expected = {"ART-000629": ("SRC-000003", 35),
                    "ART-000630": ("SRC-000002", 58),
                    "ART-000631": ("SRC-000004", 58),
                    "ART-000632": ("SRC-000006", 6)}
        for aid, (sid, count) in expected.items():
            selected = [r for r in rows if r["artifact_id"] == aid]
            self.assertEqual(len(selected), count)
            self.assertEqual({r["locator_id"] for r in selected},
                             {l["id"] for l in self.archive["locators"] if l["source_id"] == sid})
        batch = self.read_artifact("ART-000628")
        manifest = self.read_artifact("ART-000633")
        self.assertEqual(len(batch["records"]), 92)
        self.assertEqual(len(batch["relations"]), 103)
        self.assertEqual(Counter(r["profile_id"] for r in batch["records"]),
                         {"flag": 19, "intervention": 13, "support": 1,
                          "command": 17, "workform": 23, "fix": 13, "observation_pattern": 6})
        self.assertEqual(manifest["created_record_ids"], [r["id"] for r in batch["records"]])
        self.assertEqual(manifest["quality_results"]["record_blob_sha"],
                         self.arts["ART-000628"]["publication_blob_sha"])
        fix_rows = self.read_artifact("ART-000631")["routes"]
        self.assertEqual(Counter(r["disposition"] for r in fix_rows),
                         {"new_candidate_derivation": 15, "existing_source_derivation": 2,
                          "related_existing_variant": 1, "historical_instruction_route": 40})
        self.assertEqual(len({r["locator_id"] for r in rows}), 1465)

    def test_didactic_manifest_deliverables_match_registered_files(self):
        manifest_path = REPO / self.arts["ART-000633"]["publication_path"]
        manifest = catalog.load(manifest_path)
        base = manifest_path.parent
        registered = {str((REPO / self.arts[aid]["publication_path"]).relative_to(base))
                      for aid in ("ART-000628", "ART-000629", "ART-000630",
                                  "ART-000631", "ART-000632", "ART-000633", "ART-000634")}
        deliverables = manifest["expected_deliverables"]
        self.assertEqual(len(deliverables), len(set(deliverables)))
        self.assertEqual(set(deliverables), registered)
        for path in deliverables:
            self.assertTrue((base / path).is_file(), path)

    def test_human_action_sources_and_manifest(self):
        rows = self.routes(self.doc)
        expected = {"ART-000636": ("SRC-000070", 26),
                    "ART-000637": ("SRC-000071", 26),
                    "ART-000638": ("SRC-000072", 26),
                    "ART-000639": ("SRC-000073", 25)}
        self.assertEqual(len(rows), 1465)
        for aid, (sid, count) in expected.items():
            selected = [r for r in rows if r["artifact_id"] == aid]
            self.assertEqual(len(selected), count)
            self.assertEqual({r["locator_id"] for r in selected},
                             {l["id"] for l in self.archive["locators"] if l["source_id"] == sid})
        batch = self.read_artifact("ART-000635")
        manifest = self.read_artifact("ART-000640")
        self.assertEqual(len(batch["records"]), 103)
        self.assertEqual(len(batch["relations"]), 187)
        self.assertTrue(all(r["profile_id"] == "human_action" for r in batch["records"]))
        self.assertEqual(manifest["quality_results"]["record_blob_sha"],
                         self.arts["ART-000635"]["publication_blob_sha"])
        root = (REPO / self.arts["ART-000640"]["publication_path"]).parent
        for path in manifest["expected_deliverables"]:
            self.assertTrue((root / path).is_file(), path)
        scope = self.read_artifact("ART-000642")
        planned = [lid for group in scope["source_groups"] for source in group["sources"]
                   for lid in source["planned_locator_ids"]]
        self.assertEqual(len(planned), 750)
        self.assertEqual(len(set(planned)), 750)
        self.assertEqual(scope["completed_locator_count"], 750)
        self.assertEqual(scope["pending_locator_count"], 0)
        self.assertTrue(set(planned) <= self.locators.keys())
        linked = {r["locator_id"] for r in rows}
        reviewed = {r["locator_id"] for r in self.stored["source_reviews"]}
        self.assertFalse(linked & reviewed)
        self.assertEqual(len(set(planned) & linked), scope["linked_locator_count"])
        self.assertEqual(len(set(planned) & reviewed), scope["metadata_only_locator_count"])
        self.assertEqual(len(set(planned) & (linked | reviewed)), scope["completed_locator_count"])
        self.assertEqual(scope["linked_locator_count"], 713)
        self.assertEqual(scope["metadata_only_locator_count"], 37)
        for group in scope["source_groups"]:
            for source in group["sources"]:
                registered = set(source["planned_locator_ids"]) & {r["locator_id"] for r in rows}
                if source["status"] == "candidate_derivation_prepared":
                    self.assertEqual(registered, set(source["planned_locator_ids"]))
                elif source["status"] == "metadata_only_review_prepared":
                    self.assertEqual(reviewed & set(source["planned_locator_ids"]), set(source["planned_locator_ids"]))
                else:
                    self.fail("Unfinished source group")

    def test_historical_classifications_and_metadata_are_version_bound(self):
        from collections import Counter
        batch = self.read_artifact("ART-000664")
        self.assertEqual(len(batch["records"]), 28)
        self.assertEqual(len(batch["relations"]), 11)
        self.assertTrue(all(r["profile_id"] == "definition" and not r.get("classification_refs")
                            for r in batch["records"]))
        expected = {
            "ART-000665": {"new_candidate_derivation": 18, "historical_band_observation_route": 108},
            "ART-000666": {"new_candidate_derivation": 10, "historical_band_definition_route": 58,
                           "historical_didactic_variant_route": 7},
            "ART-000667": {"historical_registry_route": 18},
        }
        for aid, counts in expected.items():
            doc = self.read_artifact(aid)
            self.assertEqual(Counter(r["disposition"] for r in doc["routes"]), counts)
            self.assertEqual(self.routes(doc, route_aid=aid), self.stored["source_routes"])
        for aid, disposition, wrong in (
            ("ART-000665", "historical_band_observation_route", {"observation_locator_id": "LOC-000280"}),
            ("ART-000666", "historical_band_definition_route", {"rubric_locator_id": "LOC-001123"}),
            ("ART-000667", "historical_registry_route", {"rubric_locator_id": "LOC-000394"}),
        ):
            doc = self.read_artifact(aid)
            row = next(r for r in doc["routes"] if r["disposition"] == disposition)
            row.update(wrong)
            with self.assertRaisesRegex(ValueError, "does not match"):
                self.routes(doc, route_aid=aid)
        aid = "ART-000668"
        metadata = self.read_artifact(aid)
        def run(doc):
            return catalog.build_source_reviews(self.registry, self.arts, self.sources, self.locators,
                                                self.stored["source_routes"],
                                                lambda x: doc if x == aid else self.read_artifact(x),
                                                lambda x: (REPO / self.arts[x]["publication_path"]).read_text(encoding="utf-8"))
        self.assertEqual(run(metadata), self.stored["source_reviews"])
        self.assertEqual(len(metadata["reviews"]), 37)
        altered = copy.deepcopy(metadata)
        altered["reviews"][0]["target_record_id"] = batch["records"][0]["id"]
        with self.assertRaisesRegex(ValueError, "Invalid historical metadata review"):
            run(altered)
        altered = copy.deepcopy(metadata)
        altered["reviews"][0]["source_entry"] = {}
        with self.assertRaisesRegex(ValueError, "Invalid historical metadata review"):
            run(altered)
        altered = copy.deepcopy(metadata)
        altered["reviews"].pop()
        with self.assertRaisesRegex(ValueError, "Incomplete historical metadata review"):
            run(altered)
        altered = copy.deepcopy(metadata)
        altered["reviews"][0]["production_admitted"] = True
        with self.assertRaisesRegex(ValueError, "Invalid historical metadata review"):
            run(altered)
        manifest = self.read_artifact("ART-000669")
        self.assertEqual(manifest["quality_results"]["record_blob_sha"],
                         self.arts["ART-000664"]["publication_blob_sha"])
        self.assertEqual(manifest["created_record_ids"], [r["id"] for r in batch["records"]])
        self.assertEqual(manifest["created_relation_ids"], [r["id"] for r in batch["relations"]])

    def test_dictionary_exact_blocks_and_remaining_scope(self):
        from collections import Counter
        batch = self.read_artifact("ART-000671")
        self.assertEqual(len(batch["records"]), 91)
        self.assertEqual(len(batch["relations"]), 85)
        self.assertTrue(all(r["profile_id"] == "definition" and r["type_id"] == "F14.P01.C01"
                            and not r.get("classification_refs") for r in batch["records"]))
        expected = {
            "ART-000672": {"new_candidate_derivation": 81},
            "ART-000673": {"new_candidate_derivation": 10, "historical_dictionary_scope_route": 3},
        }
        for aid, counts in expected.items():
            doc = self.read_artifact(aid)
            self.assertEqual(Counter(r["disposition"] for r in doc["routes"]), counts)
            self.assertEqual(self.routes(doc, route_aid=aid), self.stored["source_routes"])
        doc = self.read_artifact("ART-000672")
        doc["routes"][0]["source_entry"]["text"] += " altered"
        with self.assertRaisesRegex(ValueError, "Incompatible route target"):
            self.routes(doc, route_aid="ART-000672")
        doc = self.read_artifact("ART-000673")
        row = next(r for r in doc["routes"] if r["disposition"] == "historical_dictionary_scope_route")
        row["dictionary_locator_id"] = "LOC-001199"
        with self.assertRaisesRegex(ValueError, "does not match registered dictionary meaning"):
            self.routes(doc, route_aid="ART-000673")
        manifest = self.read_artifact("ART-000678")
        self.assertEqual(manifest["quality_results"]["record_blob_sha"],
                         self.arts["ART-000671"]["publication_blob_sha"])
        self.assertEqual(manifest["created_record_ids"], [r["id"] for r in batch["records"]])
        self.assertEqual(manifest["created_relation_ids"], [r["id"] for r in batch["relations"]])

        def reviews(aid, doc):
            return catalog.build_source_reviews(self.registry, self.arts, self.sources, self.locators,
                                                self.stored["source_routes"],
                                                lambda x: doc if x == aid else self.read_artifact(x),
                                                lambda x: (REPO / self.arts[x]["publication_path"]).read_text(encoding="utf-8"))

        for aid, count in (("ART-000674", 46), ("ART-000675", 7), ("ART-000676", 11), ("ART-000677", 12)):
            doc = self.read_artifact(aid)
            self.assertEqual(len(doc["reviews"]), count)
            self.assertEqual(reviews(aid, doc), self.stored["source_reviews"])
            altered = copy.deepcopy(doc)
            altered["reviews"][0]["source_entry"] = {}
            with self.assertRaisesRegex(ValueError, "Invalid historical metadata review"):
                reviews(aid, altered)
            altered = copy.deepcopy(doc)
            altered["reviews"][0]["target_record_id"] = batch["records"][0]["id"]
            with self.assertRaisesRegex(ValueError, "Invalid historical metadata review"):
                reviews(aid, altered)

        context_aid = "ART-000681"
        context = self.read_artifact(context_aid)
        self.assertEqual(len(context["routes"]), 11)
        reused_dictionary = {r["target_record_id"] for r in self.read_artifact("ART-000673")["routes"]
                             if r["disposition"] == "historical_dictionary_scope_route"}
        reused_context = {r["target_record_id"] for r in context["routes"]}
        self.assertEqual(len(reused_dictionary), 3)
        self.assertEqual(set(manifest["reused_record_ids"]), reused_dictionary | reused_context)
        self.assertEqual(len(manifest["reused_record_ids"]), len(reused_dictionary | reused_context))
        self.assertEqual(self.routes(context, route_aid=context_aid), self.stored["source_routes"])
        wrong_context = copy.deepcopy(context)
        wrong_context["routes"][0]["target_record_id"] = context["routes"][1]["target_record_id"]
        with self.assertRaisesRegex(ValueError, "Incompatible route target"):
            self.routes(wrong_context, route_aid=context_aid)

        for aid, count in (("ART-000682", 115), ("ART-000683", 2)):
            doc = self.read_artifact(aid)
            self.assertEqual(len(doc["reviews"]), count)
            self.assertEqual(reviews(aid, doc), self.stored["source_reviews"])
            for altered in (
                {**doc["reviews"][0], "source_entry": {}},
                {**doc["reviews"][0], "target_record_id": context["routes"][0]["target_record_id"]},
                {**doc["reviews"][0], "disposition": "historical_metadata_only"},
                {**doc["reviews"][0], "production_admitted": True},
            ):
                wrong_review = {**doc, "reviews": [altered, *doc["reviews"][1:]]}
                with self.assertRaisesRegex(ValueError, "Invalid historical model review"):
                    reviews(aid, wrong_review)

        scope = self.read_artifact("ART-000680")
        planned = [lid for g in scope["source_groups"] for s in g["sources"] for lid in s["planned_locator_ids"]]
        self.assertEqual(len(planned), 667)
        self.assertEqual(len(set(planned)), 667)
        linked = {r["locator_id"] for r in self.stored["source_routes"]}
        metadata = {r["locator_id"] for r in self.stored["source_reviews"]
                    if r["disposition"] == "historical_metadata_only"}
        model = {r["locator_id"] for r in self.stored["source_reviews"]
                 if r["disposition"] == "historical_model_only"}
        disposed = linked | metadata | model
        self.assertEqual(len(disposed), len(linked) + len(metadata) + len(model))
        self.assertEqual(len(set(planned) & model), scope["model_only_locator_count"])
        self.assertFalse(model - set(planned))
        self.assertEqual(len(set(planned) & linked), scope["linked_locator_count"])
        self.assertEqual(len(set(planned) & metadata), scope["metadata_only_locator_count"])
        self.assertEqual(len(set(planned) & disposed), scope["completed_locator_count"])
        self.assertEqual(len(set(planned) - disposed), scope["pending_locator_count"])
        self.assertEqual(scope["completed_locator_count"], 667)
        self.assertEqual(scope["pending_locator_count"], 0)
        self.assertEqual(disposed, set(self.locators))
        self.assertEqual(len(linked - set(planned)), scope["baseline_linked_locator_count"])
        self.assertEqual(len(metadata - set(planned)), scope["baseline_metadata_only_locator_count"])
        for g in scope["source_groups"]:
            for s in g["sources"]:
                ids = set(s["planned_locator_ids"])
                self.assertEqual(ids, {lid for lid, row in self.locators.items()
                                       if row["source_id"] == s["source_id"]})
                if s["status"] in {"candidate_derivation_prepared", "existing_variant_routes_prepared"}:
                    self.assertTrue(ids <= linked)
                elif s["status"] == "metadata_only_review_prepared":
                    self.assertTrue(ids <= metadata)
                elif s["status"] == "model_only_review_prepared":
                    self.assertTrue(ids <= model)
                elif s["status"] in {"rubric_routes_prepared", "rubric_fix_flag_routes_prepared"}:
                    kinds = ({"rubric", "rubric_band", "fix", "flag"}
                             if s["status"] == "rubric_fix_flag_routes_prepared" else {"rubric", "rubric_band"})
                    rubric_ids = {lid for lid in ids if self.locators[lid]["source_kind"] in kinds}
                    self.assertEqual(ids & disposed, rubric_ids)
                    self.assertTrue(rubric_ids <= linked)
                else:
                    self.assertEqual(s["status"], "pending_content_review")
                    self.assertFalse(ids & disposed)

    def test_rubric_versions_keep_separate_targets_and_exact_bands(self):
        batch = self.read_artifact("ART-000684")
        manifest = self.read_artifact("ART-000687")
        self.assertEqual(manifest["quality_results"]["record_blob_sha"],
                         self.arts["ART-000684"]["publication_blob_sha"])
        self.assertEqual(manifest["created_record_ids"], [r["id"] for r in batch["records"]])
        self.assertEqual(manifest["created_relation_ids"], [r["id"] for r in batch["relations"]])
        for aid, counts in (("ART-000685", (10, 58)), ("ART-000686", (9, 54))):
            doc = self.read_artifact(aid)
            self.assertEqual(self.routes(doc, route_aid=aid), self.stored["source_routes"])
            rubric_routes = [r for r in doc["routes"]
                             if self.locators[r["locator_id"]]["source_kind"] == "rubric"]
            band_routes = [r for r in doc["routes"] if r["disposition"] == "historical_band_definition_route"]
            self.assertEqual((len(rubric_routes), len(band_routes)), counts)
            wrong_band = next(r for r in doc["routes"] if r["locator_id"] == band_routes[0]["locator_id"])
            wrong_band["rubric_locator_id"] = rubric_routes[1]["locator_id"]
            with self.assertRaisesRegex(ValueError, "Historical band does not match"):
                self.routes(doc, route_aid=aid)
        hub = self.read_artifact("ART-000685")
        learn = self.read_artifact("ART-000686")
        self.assertTrue({r["target_record_id"] for r in hub["routes"]
                         if self.locators[r["locator_id"]]["source_kind"] in {"rubric", "rubric_band"}}.isdisjoint(
                        r["target_record_id"] for r in learn["routes"]
                        if self.locators[r["locator_id"]]["source_kind"] in {"rubric", "rubric_band"}))
        fixes = [r for r in hub["routes"] if r["disposition"] == "historical_exact_fix_route"]
        flags = [r for r in hub["routes"] if r["disposition"] == "historical_exact_flag_route"]
        self.assertEqual((len(fixes), len(flags)), (58, 20))
        for field in ("rubric_band_locator_id", "instruction_locator_id"):
            invalid = copy.deepcopy(hub)
            wrong = next(r for r in invalid["routes"] if r["locator_id"] == fixes[0]["locator_id"])
            wrong[field] = "LOC-000513"
            with self.assertRaisesRegex(ValueError, "Historical exact fix"):
                self.routes(invalid, route_aid="ART-000685")
        invalid = copy.deepcopy(hub)
        wrong = next(r for r in invalid["routes"] if r["locator_id"] == flags[0]["locator_id"])
        wrong["source_entry"]["meaning"] = "Onjuiste betekenis"
        with self.assertRaisesRegex(ValueError, "Historical exact flag"):
            self.routes(invalid, route_aid="ART-000685")

    def test_versioned_commands_and_learn_fixes(self):
        hub = self.read_artifact("ART-000685")
        learn = self.read_artifact("ART-000686")
        self.assertEqual((len(hub["routes"]), len(learn["routes"])), (204, 165))
        def commands(doc):
            return {r["selector"].rsplit("/", 1)[-1]: r for r in doc["routes"]
                    if self.locators[r["locator_id"]]["source_kind"] == "command"}
        hc, lc = commands(hub), commands(learn)
        self.assertEqual((len(hc), len(lc)), (58, 48))
        self.assertEqual(hc["~1quizgen"]["target_record_id"], "HIV-000003")
        self.assertEqual(lc["~1quizgen"]["target_record_id"], "HIV-000002")
        self.assertEqual(lc["~1verify"]["target_record_id"], "HIV-000006")
        self.assertEqual(lc["~1triangulatie"]["target_record_id"], "HIV-000007")
        self.assertEqual(lc["~1falsificatie"]["target_record_id"], "WF-000113")
        self.assertEqual(lc["~1mens_vs_ai"]["target_record_id"], "WF-000104")
        fixes = [r for r in learn["routes"] if r["disposition"] == "historical_versioned_fix_route"]
        self.assertEqual(len(fixes), 54)
        for row in fixes:
            command = next(r for r in learn["routes"] if r["locator_id"] == row["instruction_locator_id"])
            band = next(r for r in learn["routes"] if r["locator_id"] == row["rubric_band_locator_id"])
            self.assertEqual(command["source_id"], row["source_id"])
            self.assertEqual(band["selector"], row["selector"])
        for lid, expected in (("LOC-000766", "HIV-000010"), ("LOC-000786", "HIV-000011"),
                              ("LOC-000825", "WF-000113"), ("LOC-000831", "FIX-000009")):
            self.assertEqual(next(r for r in fixes if r["locator_id"] == lid)["target_record_id"], expected)
        for lid, field, value, message in (
                (lc["~1quizgen"]["locator_id"], "target_record_id", "WF-000111", "Incompatible route target"),
                (lc["~1checkin"]["locator_id"], "source_entry", "Andere instructie", "Incompatible route target"),
                (lc["~1checkin"]["locator_id"], "prior_locator_id", lc["~1quizgen"]["locator_id"], "Incompatible route target"),
                (fixes[0]["locator_id"], "instruction_locator_id", hc["~1checkin"]["locator_id"], "Historical Learn fix"),
                (fixes[0]["locator_id"], "rubric_band_locator_id", fixes[1]["rubric_band_locator_id"], "Historical Learn fix"),
                (fixes[0]["locator_id"], "target_record_id", "WF-000111", "Historical Learn fix")):
            invalid = copy.deepcopy(learn)
            next(r for r in invalid["routes"] if r["locator_id"] == lid)[field] = value
            with self.assertRaisesRegex(ValueError, message):
                self.routes(invalid, route_aid="ART-000686")

    def test_human_action_wrong_target_rejected(self):
        aid = "ART-000636"
        doc = self.read_artifact(aid)
        doc["routes"][0]["target_record_id"] = "SIG-000001"
        with self.assertRaisesRegex(ValueError, "Incompatible route target"):
            self.routes(doc, route_aid=aid)

    def test_skill_sources_complete_and_exact_line_entries(self):
        rows = self.routes(self.doc)
        expected = {"ART-000644": ("SRC-000087", 64),
                    "ART-000645": ("SRC-000088", 65),
                    "ART-000646": ("SRC-000086", 24)}
        all_skill_rows = []
        for aid, (sid, count) in expected.items():
            selected = [r for r in rows if r["artifact_id"] == aid]
            self.assertEqual(len(selected), count)
            self.assertEqual({r["locator_id"] for r in selected},
                             {l["id"] for l in self.archive["locators"] if l["source_id"] == sid})
            all_skill_rows.extend(selected)
        self.assertEqual(sum(r["disposition"] == "related_existing_variant" for r in all_skill_rows), 19)
        batch = self.read_artifact("ART-000643")
        manifest = self.read_artifact("ART-000647")
        self.assertEqual(len(batch["records"]), 134)
        self.assertEqual(len(batch["relations"]), 158)
        self.assertEqual(sum(r["profile_id"] == "definition" for r in batch["records"]), 16)
        self.assertEqual(manifest["quality_results"]["record_blob_sha"],
                         self.arts["ART-000643"]["publication_blob_sha"])
        root = (REPO / self.arts["ART-000647"]["publication_path"]).parent
        registered = {str((REPO / self.arts[aid]["publication_path"]).relative_to(root))
                      for aid in ("ART-000643", "ART-000644", "ART-000645",
                                  "ART-000646", "ART-000647", "ART-000648")}
        self.assertEqual(set(manifest["expected_deliverables"]), registered)
        self.assertEqual(len(manifest["expected_deliverables"]), len(registered))


    def test_microstructure_sources_complete_and_exact(self):
        rows = self.routes(self.doc)
        expected = {"ART-000651": ("SRC-000079", 32), "ART-000652": ("SRC-000080", 16),
                    "ART-000653": ("SRC-000081", 21), "ART-000654": ("SRC-000082", 17),
                    "ART-000655": ("SRC-000083", 17), "ART-000656": ("SRC-000084", 16)}
        for aid, (sid, count) in expected.items():
            selected = [r for r in rows if r["artifact_id"] == aid]
            self.assertEqual(len(selected), count)
            self.assertEqual({r["locator_id"] for r in selected},
                             {l["id"] for l in self.archive["locators"] if l["source_id"] == sid})
        batch = self.read_artifact("ART-000650")
        manifest = self.read_artifact("ART-000657")
        self.assertEqual(len(batch["records"]), 125)
        self.assertEqual(len(batch["relations"]), 201)
        for profile, count in (("microstructure", 93), ("definition", 26), ("human_action", 6)):
            self.assertEqual(sum(r["profile_id"] == profile for r in batch["records"]), count)
        self.assertEqual(manifest["quality_results"]["record_blob_sha"],
                         self.arts["ART-000650"]["publication_blob_sha"])
        self.assertEqual(set(manifest["created_record_ids"]), {r["id"] for r in batch["records"]})
        by_id = {r["id"]: r for r in batch["records"]}
        edges = {(r["subject_id"], r["predicate"], r["object_id"]) for r in batch["relations"]}
        for r in batch["records"]:
            if r["profile_id"] == "microstructure":
                parent = r["content"]["parent_action_ref"]
                self.assertEqual(by_id[parent]["profile_id"], "human_action")
                self.assertIn((r["id"], "part_of", parent), edges)

    def test_microstructure_source_block_and_target_cannot_change(self):
        aid = "ART-000651"
        doc = self.read_artifact(aid)
        wrong = copy.deepcopy(doc)
        wrong["routes"][0]["source_entry"]["raw_text"] = "Invented source text"
        with self.assertRaisesRegex(ValueError, "Incompatible route target"):
            self.routes(wrong, route_aid=aid)
        wrong = copy.deepcopy(doc)
        wrong["routes"][0]["target_record_id"] = "MS-000001"
        with self.assertRaisesRegex(ValueError, "Incompatible route target"):
            self.routes(wrong, route_aid=aid)
        wrong = copy.deepcopy(doc)
        next(r for r in wrong["routes"] if r["target_record_id"] == "MS-000001")["target_record_id"] = "MS-000002"
        with self.assertRaisesRegex(ValueError, "Unresolved derivation"):
            self.routes(wrong, route_aid=aid)


    def test_historical_observation_and_remediation_routes(self):
        rows = self.routes(self.doc)
        for aid, sid, count in (("ART-000660", "SRC-000007", 108),
                                ("ART-000661", "SRC-000085", 11)):
            selected = [r for r in rows if r["artifact_id"] == aid]
            self.assertEqual(len(selected), count)
            self.assertEqual({r["locator_id"] for r in selected},
                             {l["id"] for l in self.archive["locators"] if l["source_id"] == sid})
        batch = self.read_artifact("ART-000659")
        manifest = self.read_artifact("ART-000662")
        self.assertEqual(len(batch["records"]), 110)
        self.assertEqual(len(batch["relations"]), 74)
        for profile, count in (("observation_pattern", 108), ("fix", 1), ("intervention", 1)):
            self.assertEqual(sum(r["profile_id"] == profile for r in batch["records"]), count)
        self.assertEqual(manifest["quality_results"]["record_blob_sha"],
                         self.arts["ART-000659"]["publication_blob_sha"])
        self.assertEqual(set(manifest["created_record_ids"]), {r["id"] for r in batch["records"]})
        rem = self.read_artifact("ART-000661")
        reused = {r["target_record_id"] for r in rem["routes"] if r["disposition"] == "related_existing_variant"}
        self.assertEqual(reused, set(manifest["reused_record_ids"]))
        self.assertEqual(len(reused), 9)
        self.assertTrue(all(not r.get("classification_refs") for r in batch["records"]))
        self.assertTrue(all(not r["production_admitted"] for r in rem["routes"]))
        root = (REPO / self.arts["ART-000662"]["publication_path"]).parent
        registered = {str((REPO / self.arts[aid]["publication_path"]).relative_to(root))
                      for aid in ("ART-000659", "ART-000660", "ART-000661", "ART-000662", "ART-000663")}
        self.assertEqual(set(manifest["expected_deliverables"]), registered)
        for path in registered:
            self.assertTrue((root / path).is_file())

    def test_historical_descriptor_does_not_set_band_or_change_source(self):
        aid = "ART-000660"
        doc = self.read_artifact(aid)
        wrong = copy.deepcopy(doc)
        wrong["routes"][0]["source_entry"]["may_directly_set_band"] = True
        with self.assertRaisesRegex(ValueError, "Incompatible route target"):
            self.routes(wrong, route_aid=aid)
        wrong = copy.deepcopy(doc)
        wrong["routes"][0]["target_record_id"] = "HOB-000002"
        with self.assertRaisesRegex(ValueError, "Unresolved derivation"):
            self.routes(wrong, route_aid=aid)
        wrong = copy.deepcopy(doc)
        wrong["routes"][0]["target_record_id"] = "SIG-000001"
        with self.assertRaisesRegex(ValueError, "Incompatible route target"):
            self.routes(wrong, route_aid=aid)

    def test_remediation_source_block_and_variant_target_cannot_change(self):
        aid = "ART-000661"
        doc = self.read_artifact(aid)
        wrong = copy.deepcopy(doc)
        wrong["routes"][0]["source_entry"]["raw_text"] = "Invented source text"
        with self.assertRaisesRegex(ValueError, "Incompatible route target"):
            self.routes(wrong, route_aid=aid)
        wrong = copy.deepcopy(doc)
        next(r for r in wrong["routes"] if r["source_entry"]["id"] == "REM-02")["target_record_id"] = "WF-000058"
        with self.assertRaisesRegex(ValueError, "Incompatible route target"):
            self.routes(wrong, route_aid=aid)
        wrong = copy.deepcopy(doc)
        next(r for r in wrong["routes"] if r["source_entry"]["id"] == "REM-03")["disposition"] = "related_existing_variant"
        with self.assertRaisesRegex(ValueError, "Incompatible route target"):
            self.routes(wrong, route_aid=aid)

    def test_skill_entry_cannot_change_source_description_or_type(self):
        aid = "ART-000644"
        doc = self.read_artifact(aid)
        wrong = copy.deepcopy(doc)
        wrong["routes"][0]["source_entry"]["description"] = "Invented description"
        with self.assertRaisesRegex(ValueError, "Incompatible route target"):
            self.routes(wrong, route_aid=aid)
        wrong = copy.deepcopy(doc)
        wrong["routes"][0]["target_record_id"] = "SK-000001"
        with self.assertRaisesRegex(ValueError, "Incompatible route target"):
            self.routes(wrong, route_aid=aid)
        wrong = copy.deepcopy(doc)
        row = next(r for r in wrong["routes"] if r["disposition"] == "new_candidate_derivation"
                   and r["target_record_id"].startswith("SK-"))
        row["target_record_id"] = "SK-000118"
        with self.assertRaisesRegex(ValueError, "Unresolved derivation"):
            self.routes(wrong, route_aid=aid)

    def test_historical_fix_must_match_exact_instruction_and_target(self):
        aid = "ART-000631"
        doc = self.read_artifact(aid)
        row = next(r for r in doc["routes"] if r["disposition"] == "historical_instruction_route")
        wrong = copy.deepcopy(doc)
        other = next(r for r in self.read_artifact("ART-000630")["routes"]
                     if r["locator_id"] != row["instruction_locator_id"]
                     and r["target_record_id"] != row["target_record_id"])
        next(r for r in wrong["routes"] if r["locator_id"] == row["locator_id"])["instruction_locator_id"] = other["locator_id"]
        with self.assertRaisesRegex(ValueError, "Historical fix does not match registered instruction"):
            self.routes(wrong, route_aid=aid)
        wrong_target = copy.deepcopy(doc)
        next(r for r in wrong_target["routes"] if r["locator_id"] == row["locator_id"])["target_record_id"] = "INS-000001"
        with self.assertRaisesRegex(ValueError, "Historical fix does not match registered instruction"):
            self.routes(wrong_target, route_aid=aid)

    def test_fix_legacy_pair_must_be_unique(self):
        aid = "ART-000631"
        doc = self.read_artifact(aid)
        source = self.read_artifact("ART-000459")
        ambiguous = copy.deepcopy(source)
        ambiguous["legacy_band_fix_defaults"][0]["legacy_rubric_id"] = source["legacy_band_fix_defaults"][1]["legacy_rubric_id"]
        ambiguous["legacy_band_fix_defaults"][0]["legacy_band_id"] = source["legacy_band_fix_defaults"][1]["legacy_band_id"]
        with self.assertRaisesRegex(ValueError, "Unresolved existing derivation"):
            self.routes(doc, route_aid=aid, overrides={"ART-000459": ambiguous})

    def test_signal_source_type_and_observation_source_type_are_not_interchangeable(self):
        for aid, wrong_id in (("ART-000629", "OBS-000001"),
                              ("ART-000632", "SIG-000001")):
            with self.subTest(aid=aid):
                doc = self.read_artifact(aid)
                doc["routes"][0]["target_record_id"] = wrong_id
                with self.assertRaisesRegex(ValueError, "Incompatible route target"):
                    self.routes(doc, route_aid=aid)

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
