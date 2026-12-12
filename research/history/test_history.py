import unittest
from .inspect_history import parse
from .compare_snapshots import extract

class HistoryEvidenceTests(unittest.TestCase):
    def test_missing_snapshot_is_not_a_domain_absence_claim(self):
        result = parse(b'{"archived_snapshots": {}}')
        self.assertEqual(result["state"], "no_snapshot_returned")

    def test_bad_response_is_unknown(self):
        self.assertEqual(parse(b'bad')["state"],"unparseable_response")

    def test_snapshot_includes_returned_date(self):
        result = parse(b'{"archived_snapshots":{"closest":{"available":true,"timestamp":"20261119","status":"200","url":"https://example.org"}}}')
        self.assertEqual(result["snapshot_time"],"20261119")

    def test_title_and_identifier_redaction(self):
        result = extract(b'<TITLE> A &amp; B </TITLE><script>LA.init({id:"sensitive",ck:"sensitive"})</script>')
        self.assertEqual(result["title"],"A & B")
        self.assertEqual(len(result["la_id_hash_prefixes"]),1)
        self.assertNotIn("sensitive",str(result))

    def test_absence_is_empty_list(self):
        self.assertEqual(extract(b"<title>x</title>")["la_id_hash_prefixes"], [])

if __name__=="__main__": unittest.main()
