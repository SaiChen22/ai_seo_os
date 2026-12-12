import asyncio
from pathlib import Path
from unittest import TestCase
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import hashlib
import subprocess
import sys
from seo_os.paths import CONFIG, ROOT
from seo_os.cli import TV, run
from seo_os.demand import read


class EndToEnd(TestCase):
    def setUp(self):
        temp=TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.out=Path(temp.name)/'trial'
        self.args=SimpleNamespace(direction=TV,registry=CONFIG/'replay.json',queries=None,snapshot=None,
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
        self.args.direction='中国大陆手机端电影题材筛选与无剧透选片'
        self.args.registry=CONFIG/'film-replay.json'
        asyncio.run(run(self.args))
        result=read(self.out/'decision.json')
        self.assertEqual(len(result['rejected_comparisons']),1)
        self.assertTrue(read(self.out/'audit.json')['preview_pass'])

    def test_no_budget_no_call(self):
        self.args.hours=1
        self.assertEqual(asyncio.run(run(self.args)),'wait')
        self.assertFalse((self.out/'model.json').exists())

    def test_package_entry_point(self):
        result = subprocess.run(
            [sys.executable, "-m", "seo_os", "--direction", TV, "--hours", "6",
             "--days", "14", "--out", str(self.out)],
            cwd=ROOT, capture_output=True, text=True, check=True,
        )
        self.assertEqual(result.stdout.strip(), "preview only")
        self.assertEqual(read(self.out / "decision.json")["execution_mode"], "replay")
        self.assertTrue((self.out / "preview/index.html").is_file())
