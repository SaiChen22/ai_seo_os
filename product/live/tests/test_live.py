import asyncio
import json
import sys
from tempfile import TemporaryDirectory
from datetime import datetime,timezone,timedelta
from pathlib import Path
import unittest
from unittest.mock import patch
import httpx2
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from main import ROOT,TV,run
from market import rank,contrast,query_export,iso
from gateway import Advice,Gateway,check,compatible
from demand import screen,packet,read,board
from sitegen import audit,build

class Tests(unittest.TestCase):
    def setUp(self):
        self.s=board(ROOT/'evidence/tv-20261212T213044Z')
        self.f=board(ROOT/'evidence/film-20261212T213126Z')
        self.m=read(ROOT/'runs/live-tv-2/model.json')['response']
        self.p=packet(TV,self.s)
        self.a=Advice.model_validate(self.m)
        self.t=iso(self.s['observed'])+timedelta(minutes=5)
        self.d=TemporaryDirectory()
        self.addCleanup(self.d.cleanup)
        self.dir=Path(self.d.name)

    def test_public_source(self):
        self.assertEqual(len(self.s['rows']),10)
        self.assertEqual(len(self.f['rows']),10)
        self.assertEqual(self.s['rows'][0]['heat_display'],'9.55万')
        self.assertNotIn('heat_display',str(self.p))
        self.assertIsNone(rank(self.s,self.a,6,14,as_of=self.t)['selected']['term_evidence'])

    def test_tamper(self):
        src=ROOT/'evidence/tv-20261212T213044Z'
        (self.dir/'board.json').write_bytes((src/'board.json').read_bytes())
        (self.dir/'board.bin').write_bytes(b'changed')
        with self.assertRaises(ValueError):
            board(self.dir)

    def test_held(self):
        for term,*_ in read(ROOT/'seeds.json')['records']:
            with self.assertRaises(ValueError):
                screen(' '.join(term))

    def test_scope_and_cost(self):
        for h,d,t in [(0,10,self.t),(8,1,self.t),(8,14,self.t+timedelta(days=2))]:
            self.assertIsNone(rank(self.s,self.a,h,d,as_of=t)['selected'])
        self.assertEqual(rank(self.s,self.a,3,14,as_of=self.t)['selected']['execution_format'],'guide')

    def test_mock_and_call_cap(self):
        reg=read(ROOT/'registry.json')
        reg['tasks']['strategy']='fixture'
        gw=Gateway(reg,mock=self.m)
        self.assertEqual(asyncio.run(gw.ask(self.p,{})),self.a)
        with self.assertRaises(RuntimeError):
            asyncio.run(gw.ask(self.p,{}))

    def test_no_network_default(self):
        with self.assertRaises(PermissionError):
            asyncio.run(Gateway(read(ROOT/'registry.json')).ask(self.p,{}))

    def test_reject_fabrication(self):
        self.a.options[0].evidence=['invented']
        with self.assertRaises(ValueError):
            check(self.a,self.p)
        self.m['options'][0]['volume']=99999
        with self.assertRaises(ValueError):
            Advice.model_validate(self.m)

    def test_replay_guard(self):
        reg=read(ROOT/'replay.json')
        reg['models']['recorded']['record']=str(ROOT/'runs/live-tv-2/model.json')
        with self.assertRaises(ValueError):
            asyncio.run(Gateway(reg).ask(packet(TV,self.f),{}))

    def test_openai_client_offline(self):
        def handle(req):
            self.assertEqual(req.url.host,'test.invalid')
            data=json.loads(req.content)
            self.assertEqual(data['response_format']['type'],'json_schema')
            return httpx2.Response(200,json=dict(id='test',created=1,model='local',
              object='chat.completion',choices=[dict(index=0,finish_reason='stop',message=dict(
              role='assistant',content=json.dumps(self.m)))],usage=dict(prompt_tokens=3,completion_tokens=2,total_tokens=5)))
        cfg=dict(model='test',key_env='TEST_ONLY',base_url='https://test.invalid/v1')
        usage={'usage':[]}
        with patch.dict('os.environ',TEST_ONLY='not-a-secret'):
            client=httpx2.AsyncClient(transport=httpx2.MockTransport(handle))
            ans=asyncio.run(compatible(self.p,cfg,usage,client))
        self.assertEqual(ans,self.a)
        self.assertEqual(usage['usage'][0]['input_tokens'],3)

    def test_behavior_on_competing_answers(self):
        advice=Advice.model_validate(read(ROOT/'runs/film-live/model.json')['response'])
        plan=rank(self.f,advice,6,14,as_of=self.t)
        self.assertEqual(plan['selected']['execution_format'],'guide')
        self.assertIn('no differentiating',plan['candidates'][0]['hold'])

    def test_render_and_audit(self):
        dest=self.dir/'site'
        selected=rank(self.s,self.a,6,14,as_of=self.t)['selected']
        self.s['rows'][0]['title']='<script>alert(3)</script>'
        report=build(dest,self.s,selected)
        self.assertTrue(report['preview_pass'])
        self.assertFalse(report['publish_ready'])
        page=dest/'index.html'
        self.assertNotIn('<script>alert',page.read_text())
        page.write_text(page.read_text().replace('noindex','index'))
        self.assertFalse(audit(dest,self.s,[self.s['rows'][1],self.s['rows'][8]])['preview_pass'])

    def test_delayed_feedback(self):
        fixture=ROOT.parents[1]/'firstparty/fixtures/synthetic_blocks.csv'
        self.assertEqual(contrast(fixture,'comparison',self.t.isoformat(),self.t)['state'],'pending')
        at=self.t+timedelta(days=8)
        positive=contrast(fixture,'comparison',self.t.isoformat(),at)
        self.assertEqual(positive['estimate']['differences']['A-R']['total'],20)
        path=self.dir/'negative.csv'
        path.write_text(fixture.read_text().replace('480','320'))
        mem=contrast(path,'comparison',(self.t-timedelta(days=8)).isoformat(),self.t)
        self.assertEqual(mem['state'],'hold')
        self.assertEqual(rank(self.s,self.a,6,14,mem,self.t)['selected']['execution_format'],'guide')

    def test_other_sector_export(self):
        p=self.dir/'data.csv'
        header=(ROOT/'export-header.csv').read_text()
        rows=''.join(f'{q},维修,synthetic,mobile,2026-01-20T00:00:00+08:00,2026-01-18,baidu,12,27,3,approved_for_model,complete\n'
                     for q in ['自行车轮胎规格','自行车链条长度'])
        p.write_text(header+rows)
        s=query_export(p)
        self.assertEqual(s['rows'][0]['impression_change'],'up')
        self.assertEqual(s['device'],'mobile')
        p.write_text(header+rows.replace('approved_for_model','missing'))
        with self.assertRaises(ValueError):
            query_export(p)
