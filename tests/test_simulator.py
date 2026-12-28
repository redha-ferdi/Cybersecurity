# Author: Redha Ferdi | Brand: pinkred | 2026
import json,sys,tempfile,unittest
from datetime import datetime
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SIM=ROOT/"12-pinkred-SIEM-Simulator"
sys.path.insert(0,str(SIM/"src"))
sys.path.insert(0,str(ROOT/"13-pinkred-SOC-Dashboard/src"))
from pinkred_siem import load_events,normalize,analyze,main
from build_dashboard import render

class SimulationTests(unittest.TestCase):
    def setUp(self):
        self.events=load_events(SIM/"datasets/events.jsonl")
        self.report=analyze(self.events)
    def test_exact_expected(self):
        expected=json.loads((SIM/"datasets/expected.json").read_text())
        self.assertEqual(self.report["event_count"],expected["events"])
        self.assertEqual(self.report["alert_count"],expected["alerts"])
        self.assertEqual(sorted(a["rule_id"] for a in self.report["alerts"]),expected["rule_ids"])
    def test_csv_parity(self):self.assertEqual(self.events,load_events(SIM/"datasets/events.csv"))
    def test_json_array_parity(self):
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/"data.json";f.write_text(json.dumps(self.events))
            self.assertEqual(load_events(f),self.events)
    def test_threshold(self):
        a=next(a for a in self.report["alerts"] if a["rule_id"]=="PR-001")
        self.assertEqual(a["count"],5);self.assertEqual(a["user"],"lab-svc")
    def test_boundaries(self):self.assertNotIn("lab-boundary",[a["user"] for a in self.report["alerts"]])
    def test_benign_events(self):self.assertNotIn("lab-approved",[a["user"] for a in self.report["alerts"]])
    def test_high_severity(self):self.assertEqual(self.report["severity_counts"]["high"],3)
    def test_evidence(self):
        ids={e["event_id"] for e in self.events}
        self.assertTrue(all(set(a["event_ids"])<=ids for a in self.report["alerts"]))
    def test_no_actions(self):
        self.assertFalse(self.report["actions_executed"])
        self.assertTrue(all(a["status"]=="review_required" for a in self.report["alerts"]))
    def test_empty(self):self.assertEqual(analyze([])["alert_count"],0)
    def test_invalid_ip(self):
        with self.assertRaises(ValueError):normalize(dict(self.events[0],source_ip="invalid"))
    def test_invalid_bucket(self):
        with self.assertRaises(ValueError):normalize(dict(self.events[0],lab_bucket="0"))
    def test_timestamp_timezone(self):
        with self.assertRaises(ValueError):normalize(dict(self.events[0],timestamp="2026-12-28T08:00:00"))
    def test_invalid_type(self):
        with self.assertRaises(ValueError):normalize(dict(self.events[0],event_type="unknown"))
    def test_duplicate(self):
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/"data.json";f.write_text(json.dumps([self.events[0]]*2))
            with self.assertRaises(ValueError):load_events(f)
    def test_bad_csv(self):
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/"bad.csv";f.write_text("bad")
            with self.assertRaises(ValueError):load_events(f)
    def test_no_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/"report.json";f.write_text("keep")
            with self.assertRaises(SystemExit) as exc:main([str(SIM/"datasets/events.jsonl"),"--output",str(f)])
            self.assertEqual(exc.exception.code,2);self.assertEqual(f.read_text(),"keep")
    def test_dashboard_markup(self):
        html=render(self.report);self.assertIn("pinkred",html);self.assertIn("data:image/webp;base64,",html);self.assertNotIn("__DATA__",html)
    def test_dashboard_injection_safe(self):
        copy=dict(self.report,events=[dict(self.events[0],message="</script><script>alert(1)</script>")])
        html=render(copy);self.assertNotIn("</script><script>alert(1)</script>",html)
        self.assertIn(r"\u003c/script\u003e",html)
