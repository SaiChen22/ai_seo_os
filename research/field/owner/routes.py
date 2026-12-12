"""Sample recent transport events locally on seo2. Retain only aggregate counts."""
import collections
import datetime
import json
import os
import subprocess
import re


def route(target):
    path=target.partition('?')[0]
    if path in ('/', '/robots.txt','/sitemap.xml'):
        return path
    if path.startswith('/films/'):
        return 'films'
    if path.startswith('/Movies/'):
        return 'Movies'
    if path.startswith(('/assets/','/static/')):
        return 'asset'
    return 'other'


def sample(name):
    groups=collections.Counter()
    bad=refs=0
    first=last=None
    p=subprocess.run(['docker','logs','--tail','15000','--since','6h',name],
                     stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=30)
    if p.returncode:
        return dict(source=name, error='log unavailable')
    for line in p.stdout.splitlines():
        try:
            e=json.loads(line)
            if e['event']!='crawl_event':
                continue
            site=e['site_id']
            if not re.fullmatch('site-[a-z0-9-]+',site):
                continue
            group=route(e['request_target'])
            status=int(e['status'])
            when=e['observed_at']
            agent=e.get('user_agent','')
        except (ValueError,TypeError,KeyError,AttributeError):
            bad+=1
            continue
        first=min(first or when,when)
        last=max(last or when,when)
        refs+=int('referer' in e or 'referrer' in e)
        label='declared_baidu' if 'baiduspider' in agent.lower() else 'other_or_unknown'
        groups[site,group,status,label]+=1
    return dict(source=name, first=first,last=last,other_lines=bad,events_with_referrer_field=refs,
                counts=[dict(site=s,route=r,status=c,claim=a,requests=n) for (s,r,c,a),n in sorted(groups.items())])


if __name__=='__main__':
    os.nice(15)
    print(json.dumps(dict(at=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        confidence='Last 15000 combined output lines per container within 6h. Different coverage. UA claims only.',
        samples=[sample(n) for n in ('mr-generation','mr-six-generation','mr-daily-sites-live-generation')]),indent=1))
