import asyncio
from pathlib import Path
from unittest import TestCase
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import sys
import hashlib
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from main import ROOT, TV, read, run


class EndToEnd(TestCase):
    def setUp(self):
        temp=TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.out=Path(temp.name)/'trial'
        self.args=SimpleNamespace(direction=TV,registry=ROOT/'replay.json',queries=None,snapshot=None,
             live_model=False,feedback=None,refresh=False,days=14,hours=6,cash_cny=0,out=self.out)

    def test_tv_and_hashes(self):
        self.assertEqual(asyncio.run(run(self.args)),'preview only')
        result=read(self.out/'decision.json')
        self.assertEqual(len(result['term_register']),10)
        self.assertIsNone(result['estimated_incremental_traffic'])
        self.assertFalse(result['release'])
        for name,digest in read(self.out/'manifest.json').items():
            self.assertEqual(hashlib.sha256((self.out/name).read_bytes()).hexdigest(),digest)
        with self.assertRaises(FileExistsError):
            asyncio.run(run(self.args))

    def test_different_direction(self):
        self.args.direction=read(ROOT/'runs/film-live/packet.json')['direction']
        self.args.registry=ROOT/'film-replay.json'
        asyncio.run(run(self.args))
        result=read(self.out/'decision.json')
        self.assertEqual(len(result['rejected_comparisons']),1)
        self.assertTrue(read(self.out/'audit.json')['preview_pass'])

    def test_no_budget_no_call(self):
        self.args.hours=1
        self.assertEqual(asyncio.run(run(self.args)),'wait')
        self.assertFalse((self.out/'model.json').exists())
