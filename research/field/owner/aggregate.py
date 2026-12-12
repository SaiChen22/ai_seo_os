"""Read one fixed local combined log. Emit counts only, never log lines or identifiers."""
import collections
import datetime
import os
import re
import json
from urllib.parse import urlsplit

SOURCE = '/www/wwwlogs/no-town.com.log'
LIMIT = 128 * 1024 * 1024
BOT = re.compile(r'bot|spider|crawl|slurp|headless|python|curl|wget|httpclient|scrapy|go-http|requests|preview',re.I)
SEARCH = {'m.baidu.com','baidu.com','www.baidu.com','www.sogou.com','m.sogou.com',
          'www.so.com','m.so.com','www.bing.com','cn.bing.com','www.google.com'}
PAID = re.compile(r'[?&](?:utm_medium=(?:cpc|paid|ppc|sem)(?:&|$)|gclid=|bd_vid=|msclkid=)',re.I)
ASSET = re.compile(r'\.(?:jpe?g|css|js|png|gif|ico|webp|svg|woff2?|xml|txt|mp4|map|json)$',re.I)


def classify(line):
    parts=line.split('"')
    if len(parts)!=7:
        return None
    when=parts[0].partition('[')[2].partition(']')[0]
    req=parts[1].split()
    status=parts[2].split()
    if not req or len(req)<2 or not status or not status[0].isdigit() or len(when)<20:
        return None
    target=req[1]
    path=target.partition('?')[0]
    key='other'
    if BOT.search(parts[5]):
        key='declared_or_tool'
    elif req[0]!='GET' or ASSET.search(path):
        key='non_document_or_other_method'
    elif PAID.search(target):
        key='campaign_marker'
    elif parts[3] in ('','-'):
        key='no_referrer'
    else:
        try:
            host=(urlsplit(parts[3]).hostname or '').lower().rstrip('.')
        except ValueError:
            host=''
        if host in SEARCH:
            key='baidu_referrer' if host.endswith('baidu.com') else 'other_search_referrer'
        elif not host:
            key='malformed'
    return when, key, 'root' if path=='/' else 'other_path',status[0]


def main():
    os.nice(15)
    groups=collections.Counter()
    bad=0
    begin=end=None
    with open(SOURCE,'rb') as f:
        size=os.fstat(f.fileno()).st_size
        start=max(size-LIMIT,0)
        f.seek(start)
        if start:
            f.readline()
        while f.tell()<size:
            line=f.readline(65536)
            if not line:
                break
            if f.tell()>size or not line.endswith(b'\n'):
                bad+=1
                break
            res=classify(line.decode('utf-8','replace'))
            if res is None:
                bad+=1
                continue
            when,key,path,code=res
            begin=begin or when
            end=when
            groups[when[:11],key,path,code]+=1
    print(json.dumps(dict(source=SOURCE, at=datetime.datetime.utcnow().isoformat()+'Z',
        file_bytes=size,start_offset=start,first=begin,last=end,rejected=bad,
        confidence='Log request counts only. Host and human identity unavailable. Includes non-owner hostnames on default site. Partial edges.',
        rows=[dict(day=d,category=k,path=p,status=c,requests=n) for (d,k,p,c),n in sorted(groups.items())]),indent=1))


if __name__=='__main__':
    main()
