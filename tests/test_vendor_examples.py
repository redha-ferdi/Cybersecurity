# Author: Redha Ferdi | Brand: pinkred | 2026
import json, unittest, xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class ExampleTests(unittest.TestCase):
    def test_splunk_parity(self):
        a=ROOT/"05-SIEM-Cloud/Splunk-Cloud/SPL-Queries"
        b=ROOT/"06-SIEM-OnPremise/Splunk-Enterprise/SPL-Queries"
        self.assertEqual(len(list(a.glob("*.spl"))),8)
        self.assertEqual({f.name:f.read_bytes() for f in a.glob("*.spl")},{f.name:f.read_bytes() for f in b.glob("*.spl")})
    def test_yaral_files(self):
        files=list((ROOT/"05-SIEM-Cloud/Google-Chronicle/YARA-L-Rules").glob("*.yaral"))
        self.assertEqual(len(files),8)
        for f in files:
            text=f.read_text();self.assertIn("condition:",text);self.assertEqual(text.count("{"),text.count("}"))
    def test_udm_fixture(self):
        rows=[json.loads(line) for line in (ROOT/"05-SIEM-Cloud/Google-Chronicle/UDM/udm-events.jsonl").read_text().splitlines()]
        self.assertEqual(len(rows),100)
        self.assertEqual(len({r["metadata"]["productLogId"] for r in rows}),100)
    def test_wazuh_xml(self):
        root=ET.parse(ROOT/"06-SIEM-OnPremise/Wazuh/Rules/local_rules.xml").getroot()
        ids=[r.attrib["id"] for r in root.findall("rule")]
        self.assertEqual(len(ids),9);self.assertEqual(len(ids),len(set(ids)))
        self.assertEqual(root.find("./rule[@id='110101']").attrib["frequency"],"5")
    def test_qradar_files(self):
        files=list((ROOT/"06-SIEM-OnPremise/IBM-QRadar/AQL-Queries").glob("*.aql"))
        self.assertEqual(len(files),8)
        for f in files:self.assertIn("FROM events",f.read_text())
