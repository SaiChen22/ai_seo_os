import sys
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from lift import estimate

class ContrastTests(unittest.TestCase):
    data=(ROOT/'fixtures/synthetic_blocks.csv').read_bytes()

    def test_absolute_and_relative(self):
        x=estimate(self.data)['differences']
        self.assertEqual([x[k]['total'] for k in ('A-D','R-D','A-R')],[60,40,20])

    def test_incomplete_or_incompatible(self):
        for a,b in [(b'complete',b'partial'),(b'gamma',b'beta'),(b'D,7',b'D,6'),
                    (b'A,7',b'D,7'),(b'screened_organic_sessions',b'pv')]:
            with self.assertRaises(ValueError):
                estimate(self.data.replace(a,b))
        with self.assertRaises(ValueError):
            estimate(b'\n'.join(self.data.splitlines()[:-1]))
