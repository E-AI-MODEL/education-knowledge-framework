"""Check the project-level relation matrix against the published catalogue."""
from collections import Counter
import json
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
REPO = ROOT.parent


class MacroIllustrationTests(unittest.TestCase):
    def test_family_relation_matrix_matches_catalogue(self):
        catalog = json.loads((ROOT / "index/catalog.json").read_text(encoding="utf-8"))
        families = {r["id"]: r["type_id"].split(".")[0]
                    for r in catalog["records"] if r["kind"] == "candidate_record"}
        relations = [r for r in catalog["relations"] if r["kind"] == "candidate_relation"]
        counts = Counter(tuple(sorted((families[r["subject_id"]], families[r["object_id"]])))
                         for r in relations)
        svg = ET.parse(REPO / "docs/illustraties/kennisfamilies.svg").getroot()
        cells = [x for x in svg.iter() if "data-family-a" in x.attrib]
        expected_families = sorted(set(families.values()))
        expected_cells = {(a, b) for i, b in enumerate(expected_families)
                          for a in expected_families[:i + 1]}
        actual = {(x.attrib["data-family-a"], x.attrib["data-family-b"]):
                  int(x.attrib["data-relations"]) for x in cells}
        self.assertEqual(len(cells), len(actual))
        self.assertEqual(set(actual), expected_cells)
        self.assertEqual(actual, {key: counts[key] for key in expected_cells})
        self.assertEqual(sum(actual.values()), len(relations))
        # Verify the displayed counts, not only the data attributes.
        ns = {"s": "http://www.w3.org/2000/svg"}
        for cell in cells:
            count = int(cell.attrib["data-relations"])
            label = cell.find("s:text", ns)
            self.assertEqual(label.text if label is not None else "", str(count) if count else "")
        # One labelled bar per family, following the register's family order.
        labels = {x.attrib["y"]: x.text for x in svg.findall(".//s:text", ns)
                  if x.attrib.get("x") == "730" and x.attrib.get("text-anchor") == "end"}
        record_counts = Counter(families.values())
        for i, f in enumerate(expected_families):
            self.assertEqual(labels[str(198 + i * 35)], str(record_counts[f]))

    def test_micro_examples_live_in_the_guides(self):
        readme = (REPO / "README.md").read_text(encoding="utf-8")
        use = (REPO / "docs/USE.md").read_text(encoding="utf-8")
        data = (REPO / "docs/DATA-MODEL.md").read_text(encoding="utf-8")
        self.assertNotIn("kennisrelaties.svg", readme)
        self.assertNotIn("technische-vindroute.svg", readme)
        self.assertIn("illustraties/kennisrelaties.svg", use)
        self.assertIn("illustraties/technische-vindroute.svg", data)
