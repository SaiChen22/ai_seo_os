"""Reconcile scoped dashboard extracts and compare fixed captures without network calls."""
from collections import Counter, defaultdict
from itertools import combinations
import json
import re
from .analyze import HERE, build, data, digest, extract, read, similarity


def reconcile(ui, inventory):
    trend = ui['trend?comId=97059']
    source = ui['refer?comId=97059']
    engine = ui['refer/search_engine?comId=97059']
    detail = ui['visit_detail?comId=97059']
    by_host, by_domain, by_source, days = Counter(), Counter(), Counter(), defaultdict(list)
    configured = set(inventory['explicit']) | set(inventory['overrides'])
    if detail['daily_totals'].keys() != detail['groups'].keys():
        raise ValueError('Missing detail date')
    for date, groups in detail['groups'].items():
        total = 0
        for ref, counts in groups.items():
            for host, n in counts.items():
                if not isinstance(n, int) or n <= 0 or not re.fullmatch(r'[a-z0-9.-]+',host):
                    raise ValueError('Use positive session counts and exact hosts only')
                key = host.removeprefix('www.')
                by_source[ref] += n
                by_host[host] += n
                by_domain[key] += n
                days[key].append(date)
                total += n
        if total != detail['daily_totals'][date] or total > trend['daily'][date][1]:
            raise ValueError('Inconsistent daily detail')
    if any(sum(d[i] for d in trend['daily'].values()) != trend[k][4]
           for i,k in enumerate(trend['daily_session_columns'])):
        raise ValueError('Trend mismatch')
    if (sum(by_host.values()) != engine['baidu'][4]
            or sum(row[4] for row in engine.values()) != source['search'][4]
            or source['search'][4] != trend['search'][4]
            or sum(row[4] for row in source.values()) != trend['all'][4]):
        raise ValueError('Unreconciled scope or channel totals')
    return dict(app=ui['app'], observed=ui['observed_utc'], period=ui['range'],
                inventory_at=inventory['at'], configured_count=len(configured),
                all_sessions=trend['all'][4], search_label=trend['search'][4],
                engine_baidu=engine['baidu'][4], by_referrer=by_source,
                exact_hosts=by_host, www_folded=dict(by_domain.most_common()),
                active_days={k:len(set(v)) for k,v in days.items()},
                configured_baidu_label=sum(n for h,n in by_host.items()
                    if h in configured or h.removeprefix('www.') in configured),
                cache_hits=sum(inventory['cache'].get(h) is True for h in by_host),
                entry_minus_sessions=ui['content/src?comId=97059']['all_channel_entries']-trend['all'][4],
                human_organic_sessions=None, incremental_sessions=None,
                confidence='UI reconciliation only. www folding is descriptive. No ownership or causal inference.')


def body_features(html):
    # Exclude archive replay head injections, script data and closing comments.
    match = re.search(r'<body\b([^>]*)>(.*?)</body\s*>',html,re.I|re.S)
    if not match:
        raise ValueError('Missing body')
    layout = re.search(r'\bs[0-9a-f]+-s-([\w-]+)',match[1])
    content = re.sub(r'<script\b.*?</script\s*>','',match[2],flags=re.I|re.S)
    _,sets = extract(content,'https://example.invalid/')
    return layout[1] if layout else None, sets


def overlap(a,b):
    return dict(text=similarity(a[0],b[0]),tags=similarity(a[1],b[1]))


def compare():
    history = HERE.parent/'history/evidence'
    batch = build(HERE/'evidence','20261212T200947Z')
    hosts = batch['hosts']
    manifest = read(history/'archive-20261212T200709Z/manifest.json')
    registry = {r['domain']:r['registration'] for r in map(json.loads,
                (history/'registration-20261212T200010.jsonl').read_text().splitlines())}
    rows, old, new = {}, {}, {}
    for item in manifest:
        domain = item['name']+'.cn'
        apex, www = hosts[domain], hosts['www.'+domain]
        raw = (HERE.parent/item['raw_body']).read_bytes()
        if digest(raw) != item['sha256']:
            raise ValueError('Archive digest mismatch')
        early = raw.decode('utf8','replace')
        html = data(HERE/apex['raw_dir']/'root.json').decode()
        layout, new[domain] = body_features(html)
        prior_layout, old[domain] = body_features(early)
        p = www['page']
        files = HERE/'evidence/20261212T200947Z'/www['host']
        sitemap = data(files/'sitemap.xml.json').decode()
        locs = re.findall(r'<loc>(.*?)</loc>',sitemap)
        pages = [s for s in p['sample_paths'] if s.endswith('.html')]
        sample = next(x for x in batch['linked'] if x['source'].startswith('https://'+www['host']+'/')
                      and x['source'].endswith('.html') and x['raw_dir'].endswith('200947Z/'+www['host']))
        rows[domain] = dict(registration_clock=registry[domain],archive=item['url'],
            archive_sha256=item['sha256'],archive_layout=prior_layout,layout=layout,
            archive_analytics=extract(early,'https://'+domain+'/')[0]['analytics_hashes'],
            archive_same_title=p['title'] in early,
            archive_link_path_matches=sum(path in early for path in pages),
            body_overlap=overlap(old[domain],new[domain]),
            observed=apex['root_at'],www_observed=www['root_at'],
            apex_www_bytes_equal=apex['root_sha256']==www['root_sha256'],
            canonical=p['canonical'],analytics=p['analytics_hashes'],
            homepage_html_paths=pages,sitemap_locs=len(locs),
            exact_sitemap=set(locs)=={'https://'+www['host']+s for s in ['/']+pages},
            sampled_inner_page=sample['source'],status=sample['status'],title=sample['parsed']['title'],
            sample_canonical=sample['parsed']['canonical'])
    pairs = [dict(a=a,b=b,archive=overlap(old[a],old[b]),current=overlap(new[a],new[b]))
             for a,b in combinations(rows,2)]
    fingerprints = defaultdict(list)
    ids = Counter()
    for h,r in hosts.items():
        if r['cohort'] in ('screen','chat'):
            ids.update(r['page']['analytics_hashes'])
            text = data(HERE/r['raw_dir']/'root.json').decode()
            fp = re.search(r'data-template-fingerprint="([a-f0-9]+)"',text)
            if fp:
                fingerprints[fp[1]].append(h)
    return dict(chat=rows,pairs=pairs,shared_template_markers={k:v for k,v in fingerprints.items() if len(v)>1},
                analytics_markers=ids,confidence='Static captures only. Layout names are site-authored. Archive and live body shingle sets exclude scripts.')


if __name__ == '__main__':
    owner = reconcile(read(HERE/'owner/analytics-97059.json'),read(HERE/'owner/scope-20261212.json'))
    result = dict(owner=owner, public=compare())
    (HERE/'followup.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(owner,indent=2))
