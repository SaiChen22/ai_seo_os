import json
from pathlib import Path
import tempfile
import unittest

from . import analyze
from .collect import allowed
from .owner import aggregate,routes
from .screen_readings import calculate


class FieldTests(unittest.TestCase):
    def test_disallow(self):
        rules=b'User-agent: *\nDisallow: /s\nDisallow: /private/*\n'
        self.assertFalse(allowed(200,rules,'/s?word=test')[0])
        self.assertFalse(allowed(200,rules,'/private/x')[0])
        self.assertTrue(allowed(200,rules,'/')[0])
        for code in (None,302,403,429,500):
            self.assertFalse(allowed(code,b'','/')[0])
        self.assertFalse(allowed(200,b'<HTML>error','/')[0])

    def test_links_and_scripts(self):
        html='''<title>T</title><h1>A<b>B</b></h1><script>ignore</script><style>ignore</style>
        <a href="#x"></a><a href="/one?q=1"></a><a href="//x.cn/one"></a>
        <a href="https://y.cn"></a><a href="javascript:void(0)"></a>'''
        row,_=analyze.extract(html,'https://x.cn/')
        self.assertEqual(row['unique_same_host_nonroot_paths'],1)
        self.assertEqual(row['h1'],['AB'])
        self.assertEqual(row['static_text_characters'],2)
        self.assertEqual(row['link_types'],dict(same_host=2,fragment_or_empty=1,other_scheme=1,off_host=1))

    def test_no_false_identity_on_empty_text(self):
        self.assertIsNone(analyze.similarity(set(),set()))
        self.assertEqual(analyze.similarity({1,2},{2,3}),.3333)

    def test_bad_hash(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/'page.json'
            path.write_text('{"raw":"page.bin","sha256":"wrong"}')
            path.with_suffix('.bin').write_bytes(b'example')
            with self.assertRaises(ValueError):
                analyze.data(path)

    def test_access(self):
        line='- - - [12/Dec/2026:12:00:00 +0800] "GET / HTTP/1.1" 200 1 "https://m.baidu.com/" "Browser"'
        self.assertEqual(aggregate.classify(line)[1: ],('baidu_referrer','root','200'))
        self.assertEqual(aggregate.classify(line.replace('m.baidu.com','baidu.com.x.cn'))[1],'other')
        self.assertEqual(aggregate.classify(line.replace('Browser','Baiduspider'))[1],'declared_or_tool')
        self.assertEqual(aggregate.classify(line.replace('GET /','GET /?utm_medium=cpc'))[1],'campaign_marker')
        self.assertIsNone(aggregate.classify('bad line'))
        self.assertEqual(routes.route('/films/abc?private=1'),'films')

    def test_screen(self):
        self.assertEqual(calculate()['top10_pv'],[6767,6922,6478])
        self.assertEqual(len(calculate()['dec1_dec5_overlap']),6)

    @unittest.skipUnless((analyze.HERE / "evidence").exists(), "Private capture archive absent")
    def test_captured_evidence_hashes(self):
        for item in (analyze.HERE/'evidence').glob('*/*/*.json'):
            if 'raw' in analyze.read(item):
                analyze.data(item)

class StudyChecks(unittest.TestCase):
    """Verify the frozen December case separately from the live collector."""
    def test_challenge_and_study_counts(self):
        import tempfile
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            folder=root/'20261212'/'example.cn'
            folder.mkdir(parents=True)
            (folder/'manifest.json').write_text('{"cohort":"test","host":"example.cn"}')
            raw=b'<title>403 Forbidden</title>'
            (folder/'root.bin').write_bytes(raw)
            (folder/'root.json').write_text(json.dumps(dict(source='https://example.cn/',status=200,
                at='2026-12-12',headers={'content-type':'text/html'},raw='root.bin',
                truncated=False,sha256=analyze.digest(raw))))
            result=analyze.build(root)
            self.assertNotIn('page',result['hosts']['example.cn'])

    @unittest.skipUnless((analyze.HERE / "evidence").exists(), "Private capture archive absent")
    def test_initial_observations(self):
        import datetime
        d=analyze.HERE/'evidence'
        cohort=[p.parent for p in (d/'20261212T192942Z').glob('*/manifest.json')
                if analyze.read(p)['cohort']=='screen']
        self.assertEqual(len(cohort),12)
        features={}
        for folder in cohort:
            path=folder/'root.json'
            features[folder.name]=analyze.extract(analyze.data(path).decode(),analyze.read(path)['source'])[0]
        self.assertTrue(all(p['self_canonical'] for p in features.values()))
        self.assertEqual(sum(p['unique_same_host_nonroot_paths']==0 for p in features.values()),11)
        self.assertEqual(sum(p['analytics_hashes']==['b042a6de6265'] for p in features.values()),11)
        scripts=[analyze.digest(analyze.data(f)) for batch in ('20261212T193105Z','20261212T193539Z')
                 for f in (d/batch).glob('*/facai.js.json')]
        self.assertEqual((len(scripts),len(set(scripts))),(11,1))
        from .summarize import REGISTRY
        registry={r['domain']:datetime.datetime.fromisoformat(r['registration'])
                  for r in map(json.loads,REGISTRY.read_text().splitlines())}
        self.assertEqual(len(registry),12)
        self.assertEqual((registry['qorniva.cn']-registry['tervina.cn']).total_seconds(),184)
