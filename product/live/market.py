"""Research priorities and matched search observations. No implicit attribution."""
import csv
from datetime import datetime,timezone,timedelta,date
import hashlib
from pathlib import Path
import sys
from demand import screen
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parents[1]/'firstparty'))
from lift import estimate


def iso(s):
    t=datetime.fromisoformat(s)
    if t.tzinfo is None:
        raise ValueError('Include the time zone')
    return t


def query_export(path):
    """Owner-approved joint keyword export, two adjacent seven-day windows per query."""
    raw=path.read_bytes()
    rows=[]
    seen=set()
    for r in csv.DictReader(raw.decode('utf-8-sig').splitlines()):
        if r['permission']!='approved_for_model' or r['coverage']!='complete':
            raise ValueError('Require reviewed public query and complete data')
        name=r['query'].strip()
        screen(name+' '+r['category'])
        key=(r['source'],r['device'],r['observed'],r['end_date'],r['engine'])
        if rows and key!=scope:
            raise ValueError('Use one source, engine, device and calendar window')
        scope=key
        if name in seen or not r['source'].strip() or r['device'] not in ('mobile','desktop','all'):
            raise ValueError('Duplicate query or unscoped input')
        seen.add(name)
        t=iso(r['observed'])
        if t>datetime.now(timezone.utc) or date.fromisoformat(r['end_date'])>=t.date():
            raise ValueError('Use complete dates only')
        prev,imp,clicks=[int(r[k]) for k in ('previous_7d_impressions','impressions','clicks')]
        if min(prev,imp,clicks)<0 or clicks>imp:
            raise ValueError('Impossible metrics')
        direction='up' if imp>prev else 'down' if imp<prev else 'flat'
        rows.append(dict(id=f'Q{len(rows)+1}',title=name,category=r['category'],
            observed_impressions=imp,previous_7d_impressions=prev,clicks=clicks,
            impression_change=direction,observed_ctr=clicks/imp if imp else None))
    if len(rows)<2:
        raise ValueError('Need at least two eligible query rows')
    return dict(source=scope[0],device=scope[1],observed=scope[2],end_date=scope[3],engine=scope[4],
        rows=rows,sha256=hashlib.sha256(raw).hexdigest(),
        confidence='Owner-reported property impressions over two 7-day windows. No market volume inference.')


def contrast(path,scope,closed,as_of):
    if as_of < iso(closed)+timedelta(days=7):
        return dict(state='pending',scope=scope)
    result=estimate(path.read_bytes())
    a=result['differences']['A-D']['total']
    r=result['differences']['A-R']['total']
    return dict(state='review' if a>0 and r>0 else 'hold',scope=scope,estimate=result,closed=closed,
                expires=(iso(closed)+timedelta(days=56)).isoformat(),
                note='Descriptive A vs deferred and rule. No automatic promotion.')


def rank(snapshot,advice,hours,days,memory=None,as_of=None):
    at=as_of or datetime.now(timezone.utc)
    if min(hours,days)<0 or iso(snapshot['observed'])>at:
        raise ValueError('Invalid budget or future input')
    rows={r['id']:r for r in snapshot['rows']}
    imported='engine' in snapshot
    stale=at-iso(snapshot['observed'])>timedelta(days=8 if imported else 1)
    rule=sorted(rows,key=lambda k:-rows[k]['observed_impressions'] if imported else rows[k]['board_rank'])
    options=[]
    for o in advice.options:
        try:
            screen(o.query)
        except ValueError:
            continue
        if o.risk=='block':
            continue
        facts=[rows[i] for i in o.evidence]
        fmt='comparison' if o.intent=='compare' and len(facts)>=2 else o.format
        effort,lead={'guide':(3,2),'comparison':(4,2),'directory':(5,3)}[fmt]
        exact=next((r for r in facts if r['title']==o.query and imported),None)
        signal=max((r['observed_impressions'] for r in facts),default=0) if imported else max(
            1/r['board_rank'] for r in facts)
        # These points rank research work, never traffic. Cap the influence of popularity.
        fit={'compare':4,'learn':2,'discover':2,'navigate':1}[o.intent]
        confidence=3 if exact and exact['observed_impressions']>0 else 1
        strength=signal/(signal+100) if imported else signal
        score=round((fit+strength)*confidence*max(0,days-lead)/max(1,days)/effort,4)
        reason=None
        if fmt=='comparison' and len({frozenset(r['category'].split('、')) for r in facts})<2:
            reason='no differentiating attribute in evidence'
        elif hours<effort or days<=lead:
            reason='outside resource envelope'
        elif stale:
            reason='refresh expired evidence'
        elif imported and signal==0:
            reason='no observed exposure'
        if memory and memory.get('state') in ('hold','pending') and memory['scope']==fmt and (
                'expires' not in memory or iso(memory['expires'])>at):
            reason='wait for outcome or independent review'
        options.append(dict(**o.model_dump(),execution_format=fmt,hours=effort,build_days=lead,
            research_score=score,hold=reason,term_evidence=exact,search_volume=None,
            competition='unknown mobile SERP',time_to_traffic=None,retention=None,incremental_sessions=None,
            demand='observed property metrics' if exact else 'unverified query, adjacent evidence only'))
    options.sort(key=lambda o:-o['research_score'])
    best=next((o for o in options if not o['hold']),None)
    return dict(baseline_top_signal=rule[0],candidates=options,selected=best,
                decision='preview only' if best else 'wait',release=False,incremental_sessions=None)


def cluster(snapshot):
    groups={}
    for row in snapshot['rows']:
        for label in row['category'].split('、'):
            groups.setdefault(label,[]).append(row['id'])
    return groups
