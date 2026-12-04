"""Validate the French application card in the same version as its knowledge references."""
import unittest

from engineering.export_trial import FRENCH_CASE, ROOT, load_package, read


class FrenchTrialCardTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data, _ = load_package(ROOT)
        cls.card = cls.data["trial_cases"][0]["data"]

    def test_trial_card_is_exported_verbatim(self):
        self.assertEqual(self.card, read(ROOT / FRENCH_CASE))

    def test_phases_and_routes(self):
        phases = self.card["phases"]
        self.assertEqual([p["task"]["id"] for p in phases], self.card["task_ids"])
        self.assertEqual(len(set(self.card["task_ids"])), len(phases))
        self.assertEqual([p["next_phase"] for p in phases],
                         [p["id"] for p in phases[1:]] + [None])
        observations = set(self.card["observations"])
        for p in phases:
            with self.subTest(phase=p["id"]):
                self.assertTrue(observations <= p["routes"].keys())
                self.assertTrue(set(p["routes"].values()) <= self.card["messages"].keys())
                self.assertTrue(p["knowledge_refs"])
                self.assertEqual(p["advance_on"], "teacher_confirmed" if p["next_phase"] else None)

    def test_guided_hint_is_not_independent_feedback(self):
        phases = {p["id"]: p for p in self.card["phases"]}
        self.assertEqual(phases["guided"]["routes"]["known_agreement_error"], "cue_agreement")
        self.assertEqual(phases["guided"]["routes"]["ambiguous"], "ask_subject")
        independent = phases["independent"]
        self.assertEqual(set(independent["routes"].values()), {"keep_trying", "no_feedback_yet"})
        self.assertEqual(independent["task"]["id"], self.card["evidence_rules"]["independent_task"])
        self.assertIn("no_substantive_help", self.card["evidence_rules"]["required"])
        self.assertEqual(self.card["evidence_rules"]["claim_ceiling"], "candidate_observation_not_mastery")
