from pathlib import Path
import sys
import tempfile
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from run import BASE, packet, read, run, simulate
from local_model import classify, propose
from decision import estimate, interpret, validate
from preview import render


class LocalTrial(unittest.TestCase):
    def setUp(self):
        self.b = read(BASE/'examples/brief.json')
        self.w = read(BASE/'examples/outcomes.json')
        self.training = read(BASE/'examples/labels.json')
        self.p = propose(self.b,self.training)

    def replay(self, policy='adaptive'):
        return simulate(self.b,self.p,self.w,policy)

    def test_scoped_learning(self):
        r=self.replay()
        self.assertEqual([x['net'] for x in r['measured']],[-5,-5,25,25])
        self.assertEqual(r['measured'][0]['target_change'],25)
        self.assertEqual(r['review'][0]['evidence'],['a','c'])
        self.assertEqual(r['plan'][2]['selected'][0]['id'],'e')
        self.assertEqual(self.replay('frozen')['plan'][2]['selected'][0]['id'],'d')
        self.assertEqual(self.replay('rule')['net'],28)
        self.assertTrue(any(x['reason'] and 'expired' in x['reason']
                           for x in r['plan'][0]['alternatives']))
        self.assertEqual(r['plan'][1]['selected'][0]['learned_from'],['a'])

    def test_expiry_and_non_transfer(self):
        memory=self.replay()['measured']
        self.assertEqual(estimate('adaptive','fit','fit',memory,32)[0],0)
        self.assertEqual(estimate('adaptive','fit','fit',memory,77)[1],[])
        self.assertEqual(estimate('adaptive','minimum','fit',memory,32)[1],[])

    def test_future_data_cannot_change_first_plan(self):
        first=self.replay()['plan'][0]
        self.w['trials']['a']['fit'][0][0]=500
        self.assertEqual(first,self.replay()['plan'][0])
        self.assertNotIn('sibling',str(packet(self.b,0)))
        self.assertEqual(len(packet(self.b,0)['evidence']),2)

    def test_late_data_and_interference(self):
        self.b['cases'][2]['scope']='photo'
        self.w['trials']['a']['available']=80
        r=self.replay()
        self.assertEqual(r['plan'][1]['decision'],'wait')
        self.assertIsNone(r['net'])
        self.assertEqual(len(r['pending']),1)

    def test_incomplete_and_confounding(self):
        self.w['common']['confounded']=True
        r=self.replay()
        self.assertIsNone(r['net'])
        self.assertFalse(r['measured'])
        self.assertFalse(r['review'])
        self.w['common']['confounded']=False
        del self.w['trials']['a']['fit']
        self.assertIsNone(self.replay()['net'])

    def test_cold_start_zero_is_observed(self):
        self.b['cases']=self.b['cases'][:1]
        for k in ('target_before','sibling_before','control_before','control'):
            self.w['common'][k]=[0,0]
        self.w['trials']['a']['fit']=[[0,0],[0,0]]
        r=self.replay()
        self.assertEqual(r['net'],0)
        self.assertEqual(len(r['measured']),1)

    def test_budget_waits(self):
        for field in ('hours','cash_cny'):
            self.b['budget'][field]=0
            self.assertTrue(all(x['decision']=='wait' for x in self.replay()['plan']))

    def test_deadline_and_permission(self):
        self.b['budget']['deadline_day']=7
        self.assertEqual(self.replay()['plan'][0]['decision'],'wait')
        self.b['authority']='publish'
        with self.assertRaises(ValueError):
            validate(self.b)

    def test_assignment_and_caps(self):
        self.b['cases'][4]['scope']='books'
        for p in ['rule','frozen','adaptive']:
            r=self.replay(p)
            self.assertTrue(all(n>=0 for n in r['remaining'].values()))
            for plan in r['plan']:
                choices=plan['selected']
                self.assertEqual(len({c['scope'] for c in choices}),len(choices))
                for key,n in plan['cap'].items():
                    self.assertLessEqual(sum(c[key] for c in choices),n)

    def test_unknown_task_abstains(self):
        self.assertIsNone(classify('颜色是否影响摄影',self.training['examples']))
        self.b['cases'][0]['question']='颜色是否影响摄影'
        self.p=propose(self.b,self.training)
        self.assertEqual(self.replay()['plan'][0]['decision'],'wait')

    def test_unsupported_output_and_untrusted_text(self):
        self.p['proposals'][0]['command']='deploy'
        with self.assertRaises(ValueError):
            interpret(self.p,self.b['cases'])
        self.assertNotIn('<script>bad',render('fit','<script>bad</script>'))
        self.b['cases'][0]['allowed']=False
        self.assertNotIn('photo',str(packet(self.b,0)))

    def test_inverted_world_can_favor_rule(self):
        for row in self.w['trials'].values():
            row['table']=[[25,25],[34,36]]
        self.assertGreater(self.replay('rule')['net'],self.replay()['net'])

    def test_snapshot_is_write_once(self):
        with tempfile.TemporaryDirectory() as tmp:
            d=Path(tmp)/'first'
            run(self.b,self.p,self.w,d)
            self.assertTrue((d/'adaptive-032-0.html').exists())
            self.assertIsNone(read(d/'summary.json')['real_incremental_sessions'])
            with self.assertRaises(FileExistsError):
                run(self.b,self.p,self.w,d)

    def test_no_duplicate_keys(self):
        with tempfile.TemporaryDirectory() as tmp:
            f=Path(tmp)/'ambiguous.json'
            f.write_text('{"hours": 1, "hours": 20}')
            with self.assertRaises(ValueError):
                read(f)

    def test_distribution_shift_and_common_shock(self):
        from stress import stress
        scores = stress()['net']
        self.assertEqual(scores['displacement'],scores['matched_common_shock'])
        self.assertGreater(scores['late_reversal']['frozen'],scores['late_reversal']['adaptive'])
        self.assertEqual(scores['right_censored'],dict.fromkeys(['frozen','adaptive','rule']))

    def test_versioned_proposal_replay(self):
        self.p=read(BASE/'examples/interpretation.json')
        self.assertEqual(self.replay()['net'],40)

    def test_portfolio_displacement_zero(self):
        self.w['trials']['a']['fit']=[[11,14],[23,22]]
        self.assertEqual(self.replay()['measured'][0]['net'],0)
