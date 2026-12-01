"""Check that the unified index retains the original routes and source identities."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
HISTORY = ROOT / "sources" / "history" / "register"


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


class HistoricalIntegrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = load(ROOT / "index" / "registry.json")
        cls.sources = {x["provenance"]["original_id"]: x
                       for x in cls.registry["sources"] if x["provenance"]["original_id"] is not None}
        cls.locators = {x["provenance"]["original_id"]: x
                        for x in load(ROOT / "index" / "archive-locators.json")["locators"]}
        cls.artifacts = {x["id"]: x for x in cls.registry["artifacts"]}

    def test_original_source_index_and_aliases_preserved(self):
        old = load(HISTORY / "source-index.json")
        self.assertEqual(len(old["sources"]), 88)
        for row in old["sources"]:
            with self.subTest(source=row["id"]):
                source = self.sources[row["id"]]
                self.assertEqual(source["provenance"]["blob_sha"], row["blob_sha"])
        self.assertEqual(len(old["aliases"]), 5)
        for row in old["aliases"]:
            matches = [a for a in self.registry["aliases"]
                       if a["alias"] == row["id"]
                       and self.artifacts[a["batch_artifact_id"]]["provenance"]["path"]
                       == "knowledge/" + row["scope"]]
            self.assertEqual(len(matches), 1)
            self.assertEqual(matches[0]["source_id"], self.sources[row["source_id"]]["id"])
            self.assertEqual(matches[0]["source_blob_sha"], row["blob_sha"])

    def test_original_taxonomy_routes_preserved(self):
        old = load(HISTORY / "source-locator-taxonomy-index.json")
        self.assertEqual(len(old["locators"]), 814)
        for row in old["locators"]:
            with self.subTest(locator=row["id"]):
                route = self.locators[row["id"]]
                self.assertEqual(route["source_id"], self.sources[row["source_id"]]["id"])
                self.assertEqual(route["selector"], row["source_locator"])
                self.assertEqual(route["family_ids"], row["family_ids"])
                self.assertEqual(route["taxonomy_parent_ids"], row["parent_ids"])
                self.assertEqual(route["candidate_type_ids"], row["candidate_type_ids"])
                self.assertFalse(route["production_admitted"])

    def test_original_source_reviews_preserved(self):
        old = load(HISTORY / "historical-source-review-083.json")
        self.assertEqual(len(old["rows"]), 83)
        for row in old["rows"]:
            with self.subTest(review=row["id"]):
                source = self.sources[row["source_id"]]
                route = self.locators[row["id"]]
                self.assertEqual(source["provenance"]["blob_sha"], row["source_blob_sha"])
                self.assertEqual(route["source_id"], source["id"])
                self.assertEqual(route["selector"], row["source_locator"])
                self.assertEqual(route["family_ids"], row["topic_family_ids"])
                self.assertEqual(route["taxonomy_parent_ids"], row["topic_parent_ids"])
                self.assertFalse(route["production_admitted"])


if __name__ == "__main__":
    unittest.main()
