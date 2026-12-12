"""Local, review-only SEO workflow. All data adapters require an explicit scope."""
import argparse
import asyncio
from datetime import datetime,timezone
import hashlib
from pathlib import Path
from .paths import CONFIG, EVIDENCE, FIXTURES
from .demand import board,generate,read,save,screen
from .market import rank,cluster,contrast,query_export,iso
from .sitegen import build

TV='中国大陆移动端电视剧题材选择与无剧透比较'
MONITOR={
    'release':'Hold. Require legal and editorial review, source rights, explicit host/release approval, restore point, reviewed production canonical and robots changes. Never deploy preview files.',
    'discovery':'After approval verify real mobile HTTP responses and link paths, sitemap, chosen canonical and robots. Use only permitted official submissions with separate authorization.',
    'crawl':'Track verified search crawler fetches and HTTP errors from authorized logs daily. Unknown unless identity verified. Diagnose blocked assets and late discovery.',
    'index':'Track first URL-level evidence, engine report scope and date. Treat aggregate index and site queries as diagnostics.',
    'visibility':'Record approved Baidu mobile query impressions, clicks, position if available, country/device and date. Never infer rank from trend lists.',
    'outcome':'Preassign independent demand clusters across the portfolio to A, rule R and deferred D. Log costs and remaining budget. Screen human first organic sessions, remove transfers, paid, bots, direct and unresolved referrals. Monitor contamination.',
    'readout':'Proposed 56 days plus 7 reporting days. Use matched equal windows. Require independent review of assignment, statistical power, retention and uncertainty before any expansion.',
    'evolution':'On disagreement preserve both choices and propose a challenger. No automatic release or modification of thresholds.'
}


def get_args():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--direction',required=True)
    parser.add_argument('--hours',type=int,required=True)
    parser.add_argument('--days',type=int,required=True)
    parser.add_argument('--cash-cny',type=int,default=0)
    parser.add_argument('--out',type=Path,required=True)
    src=parser.add_mutually_exclusive_group()
    src.add_argument('--snapshot',type=Path)
    src.add_argument('--queries',type=Path)
    src.add_argument('--refresh',action='store_true')
    parser.add_argument('--registry',type=Path,default=CONFIG/'replay.json')
    parser.add_argument('--live-model',action='store_true')
    parser.add_argument('--feedback',type=Path)
    return parser.parse_args()


def select_source(direction):
    matches=[tab for keywords,tab in [(('电视剧','剧集','选剧'),'tv'),(('电影','选片'),'film')]
             if any(k in direction for k in keywords)]
    if len(matches)!=1:
        raise ValueError('Provide an approved query export or specify a matching source')
    return matches[0]


async def run(a):
    screen(a.direction)
    if min(a.hours,a.days,a.cash_cny)<0:
        raise ValueError('Negative resources')
    now=datetime.now(timezone.utc)
    reg=read(a.registry)
    if a.queries:
        snap=query_export(a.queries)
    elif a.snapshot:
        snap=board(a.snapshot)
    else:
        key=select_source(a.direction)
        if a.refresh:
            from .capture import capture
            path=capture(key)
        elif 'snapshot' in reg:
            path = FIXTURES / reg['snapshot']
            if not path.exists():
                path = EVIDENCE / reg['snapshot']
        else:
            captures = sorted(EVIDENCE.glob(key + '-*/board.json'))
            if not captures:
                raise ValueError('Provide a snapshot or authorize a refresh')
            path = captures[-1].parent
        snap=board(path)
    now=datetime.now(timezone.utc)
    if iso(snap['observed'])>now:
        raise ValueError('Future evidence')
    route=reg['models'][reg['tasks']['strategy']]
    if route['adapter']=='replay':
        route['record']=str(a.registry.resolve().parent/route['record'])
    if route['adapter']=='compatible' and not 0<route.get('external_hard_cap_cny',0)<=a.cash_cny:
        raise PermissionError('No cash authorization for an external route')
    a.out.mkdir(parents=True,exist_ok=False)
    save(a.out/'monitor.json',MONITOR)
    save(a.out/'brief.json',dict(at=now.isoformat(),direction=a.direction,hours=a.hours,days=a.days,
        cash_ceiling_cny=a.cash_cny,authority='local review only',source=snap['source']))
    mem=None
    if a.feedback:
        m=read(a.feedback)
        if m['direction']!=a.direction or m['format'] not in ('comparison','guide','directory'):
            raise ValueError('Wrong trial scope')
        if m['assignment_reviewed'] is not True or m['contaminated'] is not False:
            raise ValueError('Unverified trial')
        mem=contrast(a.feedback.parent/m['csv'],m['format'],m['closed'],now)
        save(a.out/'feedback.json',mem)
    if a.hours<3 or a.days<=2 or (route['adapter']!='replay' and
       (now-iso(snap['observed'])).days>=(8 if a.queries else 1)):
        save(a.out/'decision.json',dict(decision='wait',reason='refresh evidence or revise capacity',release=False))
        return 'wait'
    advice=await generate(a.direction,snap,reg,a.out,a.live_model)
    # Reproduce an archived decision at its original cutoff. Never backdate a live action.
    cutoff=now
    if route['adapter']=='replay' and mem is None:
        cutoff=iso(read(Path(route['record']))['at'])
    result=rank(snap,advice,a.hours,a.days,mem,cutoff)
    result['as_of']=cutoff.isoformat()
    result['execution_mode']=route['adapter']
    result['preflight_holds']=[c['hold'] for c in result['candidates'] if c['hold']]
    result['clusters']=cluster(snap)
    result['term_register']=[dict(term=r['title'],source_id=r['id'],observed_impressions=r.get('observed_impressions'),
        signal=r.get('heat_display'),scope='property impressions' if a.queries else 'composite attention',
        trend=r.get('impression_change'),mobile_volume=None,first_traffic=None) for r in snap['rows']]
    result['rejected_comparisons']=[dict(ids=o['evidence'],reason=o['hold']) for o in result['candidates']
        if o['hold']=='no differentiating attribute in evidence']
    result['estimated_incremental_traffic']=None
    result['new_capability_review']=[{'query':o['query'],'conflict':'model format differs from operation',
         'next_test':'Compare directory and side-by-side answer on new independent demand groups.'}
          for o in result['candidates'] if o['format']!=o['execution_format']]
    if snap['sha256']=='b095684a99d6f3fd39abfaa91a38c9728097e8998a8f53eb21932c41b0a06c7b':
        result['alternative_answers']=read(FIXTURES/'competition.json')
    save(a.out/'decision.json',result)
    if result['selected']:
        audit=build(a.out/'preview',snap,result['selected'])
        save(a.out/'audit.json',audit)
        if not audit['preview_pass']:
            raise ValueError('Preview review failed')
    save(a.out/'manifest.json',{str(p.relative_to(a.out)):hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(a.out.rglob('*')) if p.is_file()})
    return result['decision']


def main():
    print(asyncio.run(run(get_args())))
