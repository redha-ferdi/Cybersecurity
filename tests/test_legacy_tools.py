# Author: Redha Ferdi | Brand: pinkred | 2026
import hashlib
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "11-Security-Automation/Python"))
from analyze_auth import analyze
from file_integrity import sha256_file, verify


class DefensiveToolsTests(unittest.TestCase):
    def test_auth_sample(self):
        alerts = analyze(ROOT / "12-pinkred-SIEM-Simulator/datasets/legacy-auth.csv", 5)
        self.assertEqual(alerts, [{"user": "svc-demo", "source_ip": "198.51.100.24", "failures": 5}])

    def test_auth_high_threshold(self):
        self.assertEqual(analyze(ROOT / "12-pinkred-SIEM-Simulator/datasets/legacy-auth.csv", 6), [])

    def test_invalid_threshold(self):
        with self.assertRaises(ValueError):
            analyze(ROOT / "12-pinkred-SIEM-Simulator/datasets/legacy-auth.csv", 0)

    def test_bad_csv(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "invalid.csv"
            path.write_text("wrong,header\na,b\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                analyze(path)

    def test_integrity(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "file"
            path.write_bytes(b"demo")
            expected = hashlib.sha256(b"demo").hexdigest()
            self.assertEqual(sha256_file(path), expected)
            self.assertTrue(verify(path, expected))
            path.write_bytes(b"changed")
            self.assertFalse(verify(path, expected))

    def test_bad_hash(self):
        with self.assertRaises(ValueError):
            verify(Path("unused"), "bad")


if __name__ == "__main__":
    unittest.main()
