"""Check the first targeted knowledge expansion, including baseline preservation."""
from fractions import Fraction
import json
import re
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

    def test_quality_repair_diagnostic_boundaries(self):
        batch = load(DIR / "records.json")
        design = load(DIR / "design-notes.json")
        records = {r["id"]: r["content"] for r in batch["records"]}
        t1 = records["DID001-T01"]
        t3 = records["DID001-T03"]
        t4 = records["DID001-T04"]
        self.assertEqual(t1["task_text"], design["scenario"]["diagnostic"])
        self.assertEqual(t4["task_text"], design["scenario"]["repeat"])
        self.assertIn("9/20 = 45%", t1["reference_response"])
        self.assertIn("soms", t1["reference_response"])
        self.assertIn("respondenten", t1["reference_response"])
        self.assertIn("Alleen de populatiegrens corrigeren is niet volledig juist", t1["scoring"]["value"])
        self.assertEqual(t1["response_patterns"]["status"], "value")
        shares = []
        for key, task, expected_share in (("T03", t3, Fraction(3, 5)),
                                          ("T04", t4, Fraction(13, 20))):
            counts = design["scenario"]["poll_counts"][key]
            self.assertEqual(counts["ja"] + counts["nee"], counts["deelnemers"])
            # Bind counts to their labels, not to the order or the surrounding prose.
            pairs = re.findall(r"\b(deelnemers|ja|nee)\s+(\d+)\b", task["task_text"])
            self.assertEqual(len(pairs), 3)
            self.assertEqual({label: int(value) for label, value in pairs}, counts)
            shares.append(Fraction(counts["ja"], counts["deelnemers"]))
            self.assertEqual(shares[-1], expected_share)
            self.assertNotRegex(task["task_text"].lower(), r"selectie|representativiteit|steekproef")
            self.assertIn("het zelf benoemen", task["scoring"]["value"])
            self.assertIn("de uitleg van de consequentie", task["scoring"]["value"])
        self.assertNotEqual(*shares)
        self.assertIn("65%", t4["reference_response"])
        self.assertEqual(t3["task_text"], design["scenario"]["context"] + " " + design["scenario"]["task"])
        r32 = next(e for e in batch["relations"] if e["id"] == "DID001-R032")
        self.assertEqual(r32["predicate"], "related_to")
        self.assertIn("deelcheck", r32["conditions"])
        components = records["DID001-A01"]["instrument_components"]
        self.assertEqual(components[0]["criterion_scope"], "partial")
        self.assertEqual(components[1]["criterion_scope"], "full")
        self.assertIn("alleen mee voor de uitleg", components[1]["decision"])
        self.assertEqual(components[2]["criterion_scope"], "reflection_and_conditional_repair")

    def test_quality_repair_reflection_and_model(self):
        batch = load(DIR / "records.json")
        records = {r["id"]: r["content"] for r in batch["records"]}
        t2 = records["DID001-T02"]
        self.assertEqual(t2["materials"]["status"], "value")
        self.assertIn("Voer een gekozen wijziging vervolgens zelf uit", t2["task_text"])
        self.assertIn("voornemen", records["DID001-E03"]["interpretation_limits"])
        self.assertIn("daadwerkelijk gecorrigeerde formulering", records["DID001-E04"]["required_information"])
        administration = records["DID001-A01"]["administration_conditions"]
        for phase in range(1, 6):
            self.assertIn(f"Fase {phase}:", administration)
        for key in ("DID001-M07", "DID001-M08"):
            self.assertEqual(records[key]["actor_role"]["status"], "value")
        self.assertIn("voorafgaande vragen bij introductie", records["DID001-P01"]["evidence_scope"])

    def test_review_status_and_singleton_registration(self):
        decisions = load(REPO / "knowledge/index/identity-decisions.json")
        new_groups = [g for g in decisions["comparisons"] if int(g["id"].split("-")[1]) > 348]
        self.assertEqual(len(new_groups), 36)
        self.assertTrue(all(len(g["record_ids"]) == 1 for g in new_groups))
        self.assertTrue(all("geen vergelijking tussen twee records" in g["basis"] for g in new_groups))
        manifest = load(DIR / "manifest.json")
        self.assertFalse(manifest["quality_results"]["release_admission"])
        self.assertEqual(manifest["quality_results"]["previous_validation"]["head"],
                         "947365f278ba6095016fb1a6530be4d4333b7da5")
