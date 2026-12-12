import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import import_traffic as tool

class ClassificationTests(unittest.TestCase):
    def classify(self, referrer="", medium="", bot="screened_non_bot"):
        return tool.classify({"referrer": referrer, "medium": medium, "bot_status": bot})

    def test_search_referrer_is_not_automatically_organic(self):
        self.assertEqual(self.classify("https://m.baidu.com/search?q=x"), "search_referral_unattributed")
        self.assertEqual(self.classify("https://evilbaidu.com/"), "referral")
        self.assertEqual(self.classify("https://baidu.com.attacker.test/"), "referral")

    def test_paid_takes_precedence_over_search_referrer(self):
        self.assertEqual(self.classify("https://www.baidu.com/", "cpc"), "paid")

    def test_bot_and_unconfirmed(self):
        self.assertEqual(self.classify("https://www.baidu.com/", "organic", "verified_bot"), "verified_bot")
        self.assertEqual(self.classify("", "organic", "unknown"), "organic_reported_bot_unknown")
        self.assertEqual(self.classify("", "", "declared_bot"), "declared_bot_unverified")
        self.assertEqual(self.classify("", "organic"), "organic_reported")
        self.assertEqual(self.classify("", ""), "unknown")

    def test_summary_and_no_sensitive_rows(self):
        data = ("date,host,landing,referrer,medium,bot_status,count\n"
                "2026-12-01,example.cn,/secret?phone=123,https://m.baidu.com/?q=private,organic,screened_non_bot,2\n"
                "2026-12-01,example.cn,/,https://example.com/,,unknown,1\n")
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "data.csv"
            path.write_text(data)
            out = tool.run(path)
        self.assertEqual(sum(i["sessions"] for i in out["totals"]), 3)
        self.assertEqual(out["totals"][0]["category"], "organic_reported")
        self.assertEqual(out["totals"][0]["search_engine"], "baidu.com")
        self.assertNotIn("private", str(out["totals"]))
        self.assertNotIn("secret", str(out["totals"]))
        self.assertNotIn("123", str(out["totals"]))

    def test_negative_count_and_missing_fields_are_errors(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "bad.csv"
            path.write_text("date,host,landing,referrer,medium,bot_status,count\n"
                            "2026-12-01,x.cn,/,,,unknown,-1\n")
            with self.assertRaises(ValueError):
                tool.run(path)
            path.write_text("date,host\n")
            with self.assertRaises(ValueError):
                tool.run(path)

if __name__ == "__main__":
    unittest.main()
