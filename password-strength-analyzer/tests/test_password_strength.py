import tempfile
import unittest
from pathlib import Path

from password_strength import analyze_password, update_password_history


class PasswordAnalyzerTests(unittest.TestCase):
    def test_weak_password_scores_low(self):
        result = analyze_password("password")
        self.assertLess(result["score"], 50)
        self.assertTrue(any("length" in item.lower() for item in result["feedback"]))

    def test_strong_password_scores_high(self):
        result = analyze_password("MyS3cure!P@ssw0rd")
        self.assertGreaterEqual(result["score"], 70)
        self.assertEqual(result["strength"], "Strong")

    def test_reuse_detection_uses_history_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            history_path = Path(tmpdir) / "history.json"
            first_result = analyze_password("MyS3cure!P@ssw0rd", history_file=history_path)
            self.assertFalse(first_result["reused"])
            second_result = analyze_password("MyS3cure!P@ssw0rd", history_file=history_path)
            self.assertTrue(second_result["reused"])


if __name__ == "__main__":
    unittest.main()
