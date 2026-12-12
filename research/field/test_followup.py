import unittest
from .followup import HERE, read, reconcile, compare


@unittest.skipUnless((HERE / "owner/analytics-97059.json").exists(), "Private owner export absent")
class FollowupTests(unittest.TestCase):
    def setUp(self):
        self.ui = read(HERE/'owner/analytics-97059.json')
        self.inventory = read(HERE/'owner/scope-20261212.json')

    def test_reconciliation(self):
        r = reconcile(self.ui,self.inventory)
        self.assertEqual((r['all_sessions'],r['search_label'],r['engine_baidu']), (4680,77,41))
        self.assertEqual((len(r['exact_hosts']),len(r['www_folded']),r['cache_hits']), (18,15,18))
        self.assertEqual(r['www_folded']['987lx.net'],8)
        self.assertEqual(r['configured_baidu_label'],0)
        self.assertEqual(r['entry_minus_sessions'],7)
        self.assertIsNone(r['human_organic_sessions'])
        self.assertIsNone(r['incremental_sessions'])

    def test_membership_is_exact_with_one_www_alias(self):
        self.inventory['explicit'] = ['987lx.net','an-s.com','video.cc']
        self.assertEqual(reconcile(self.ui,self.inventory)['configured_baidu_label'],8)

    def test_missing_day(self):
        del self.ui['visit_detail?comId=97059']['groups']['2026-12-11']
        with self.assertRaises(ValueError):
            reconcile(self.ui,self.inventory)

    def test_restatement(self):
        self.ui['refer/search_engine?comId=97059']['baidu'][4] += 1
        with self.assertRaises(ValueError):
            reconcile(self.ui,self.inventory)

    def test_frozen_capture(self):
        evidence = compare()
        self.assertEqual(evidence['analytics_markers']['b042a6de6265'],15)
        for host,r in evidence['chat'].items():
            self.assertTrue(r['exact_sitemap'] and r['apex_www_bytes_equal'])
            self.assertEqual(len(r['homepage_html_paths']),6)
            self.assertEqual(r['sampled_inner_page'],r['sample_canonical'])
            self.assertEqual(r['archive_link_path_matches'],0 if host=='fenrix.cn' else 6)
