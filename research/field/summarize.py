"""Join the fixed December observations without interpreting unlisted hosts as zero."""
from pathlib import Path
import json
import csv
from collections import Counter
from urllib.parse import urlsplit
from .analyze import HERE,read

HISTORY=HERE.parent/'history/evidence'
REGISTRY=HISTORY/'registration-20261212T193352.jsonl'


def join():
    report=read(HERE/'comparison.json')
    reg={row['domain']:row for row in map(json.loads,REGISTRY.read_text().splitlines())}
    screens=read(HERE/'screens.json')['sources']
    hist={r['host']:r for r in read(HISTORY/'archive_comparison.json')}
    linked={urlsplit(v['source']).hostname:v for v in report['linked'] if v['source'].endswith('/facai.js')}
    for host,raw in report['hosts'].items():
        if raw['cohort']!='screen':
            continue
        domain=host.removeprefix('www.')
        stem=domain.split('.')[0]
        r=reg[domain]
        page=raw.get('page',{})
        script=linked.get(host,{})
        old=hist.get(host,{})
        yield dict(host=host,registry_time_unspecified_zone=r['registration'],registry_query_utc=r['at'],
            capture_utc=raw.get('root_at'),raw_dir=raw['raw_dir'],status=raw['root_status'],
            dns=' '.join(raw.get('addresses',[])),h1=' '.join(page.get('h1',[])),canonical=page.get('canonical'),
            anchors=page.get('anchors'),deep_paths=page.get('unique_same_host_nonroot_paths'),
            sitemap=' '.join(raw.get('sitemaps',[])),tag_hash=page.get('tag_sequence_hash'),
            analytics_id_hash=' '.join(page.get('analytics_hashes',[])),script_digest=script.get('sha256'),
            archived_utc=old.get('archive_captured_utc'),title_equal=old.get('title_equal'),
            pv_dec1=screens[4]['fields']['root_pv'].get(stem),pv_dec5=screens[2]['fields']['root_pv'].get(stem),
            pv_undated=screens[3]['fields']['root_pv'].get(stem),confidence='observations at separate cutoffs; no acquisition label')


def owner():
    source=HERE/'owner/seo3-20261212T193215Z.json'
    logs=read(source)
    totals=Counter()
    for row in logs['rows']:
        totals[row['category']]+=row['requests']
    seo2=read(HERE/'owner/seo2-routes-20261212T193658Z.json')
    rows=[r for s in seo2['samples'] for r in s['counts']]
    return dict(seo3=dict(source=source.name,at=logs['at'],first=logs['first'],last=logs['last'],
                 parsed=sum(totals.values()),unparsed=logs['rejected'],counts=totals,
                 baidu_root_200=sum(r['requests'] for r in logs['rows'] if (r['category'],r['path'],r['status'])==('baidu_referrer','root','200'))),
        seo2=dict(source='seo2-routes-20261212T193658Z.json',at=seo2['at'],events=sum(r['requests'] for r in rows),
                  with_referrer_field=sum(s['events_with_referrer_field'] for s in seo2['samples']),
                  dailiba_429_by_route={k:sum(r['requests'] for r in rows if r['site']=='site-dailiba-net' and r['status']==429 and r['route']==k)
                                        for k in sorted({x['route'] for x in rows})}),
        organic_sessions=None,incremental_sessions=None,
        confidence='descriptive request totals within bounded samples; channels and sessions unknown')


if __name__=='__main__':
    rows=list(join())
    with (HERE/'domains.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    (HERE/'owner/summary.json').write_text(json.dumps(owner(),indent=2)+'\n')
