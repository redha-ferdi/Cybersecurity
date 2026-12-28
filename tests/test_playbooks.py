# Author: Redha Ferdi | Brand: pinkred | 2026
import json,re,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PB=ROOT/"09-Incident-Response/Playbooks"
class PlaybookTests(unittest.TestCase):
    def setUp(self):
        self.catalog=json.loads((PB/"catalog.json").read_text())
    def test_catalogue(self):
        self.assertEqual(len(self.catalog),15)
        self.assertEqual(len({x["id"] for x in self.catalog}),15)
        self.assertEqual(len({x["file"] for x in self.catalog}),15)
    def test_rule_coverage(self):
        rules=json.loads((ROOT/"12-pinkred-SIEM-Simulator/detection-rules/catalog.json").read_text())
        self.assertEqual({x["id"] for x in rules},{x["rule_id"] for x in self.catalog if x["rule_id"]})
        self.assertEqual(sum(x["mode"]=="tabletop_only" for x in self.catalog),7)
    def test_sections_and_links(self):
        for entry in self.catalog:
            f=PB/entry["file"]; self.assertTrue(f.exists())
            body=f.read_text()
            for heading in ["Outils prescrits","Procédure opérationnelle","Décisions et escalade","Preuves à préserver","Exercice et validation"]:
                self.assertIn(heading,body,entry["id"])
            self.assertIn("autorisation",body.casefold())
            for link in re.findall(r"\]\(([^)]+)\)",body):
                if "://" not in link:self.assertTrue((PB/link).exists(),link)
    def test_synthetic_example_evidence(self):
        report=json.loads((ROOT/"12-pinkred-SIEM-Simulator/reports/sample-report.json").read_text())
        a=next(x for x in report["alerts"] if x["rule_id"]=="PR-001")
        body=(PB/"example-PR-001.md").read_text()
        self.assertTrue(all(i in body for i in a["event_ids"]))
        self.assertIn(a["alert_id"],body)
