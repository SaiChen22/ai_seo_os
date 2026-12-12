"""Offline extraction and pairwise comparison of untrusted static captures."""
from collections import Counter
import hashlib
from html.parser import HTMLParser
from itertools import combinations
import json
from pathlib import Path
import re
from urllib.parse import urljoin, urlsplit

HERE = Path(__file__).resolve().parent


def digest(b):
    return hashlib.sha256(b).hexdigest()


def read(path):
    return json.loads(path.read_text())


def data(path):
    record = read(path)
    raw = (path.parent / record['raw']).read_bytes()
    if digest(raw) != record['sha256']:
        raise ValueError('Digest mismatch: '+str(path))
    return raw


class Document(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags, self.text, self.links, self.scripts, self.headings = [],[],[],[],[]
        self.meta = {}
        self.canonical = None
        self.title = ''
        self.active = ''
        self.skip = False
        self.jsonld = 0

    def handle_starttag(self, tag, attrs):
        a={k:v or '' for k,v in attrs}
        self.tags.append(tag)
        if tag in ('style','script'):
            self.skip=True
        if tag=='script':
            if 'src' in a:
                self.scripts.append(a['src'].split('?')[0])
            self.jsonld += a.get('type')=='application/ld+json'
        if tag=='meta':
            self.meta[a.get('name','').lower()] = a.get('content')
        if tag=='a' and 'href' in a:
            self.links.append(a['href'].strip())
        if tag=='link' and 'canonical' in a.get('rel','').lower().split():
            self.canonical=a.get('href')
        if tag=='title':
            self.active='title'
        if tag=='h1':
            self.active='h1'
            self.headings.append('')

    def handle_endtag(self,tag):
        if tag in ('style','script'):
            self.skip=False
        if tag==self.active:
            self.active=''

    def handle_data(self,chunk):
        if self.skip or not chunk.strip():
            return
        if self.active=='title':
            self.title+=chunk.strip()
        else:
            if self.active=='h1':
                self.headings[-1]+=chunk.strip()
            self.text.append(chunk.strip())


def shingles(seq,n):
    return {tuple(seq[i:i+n]) for i in range(len(seq)-n+1)}


def similarity(a,b):
    return round(len(a&b)/len(a|b),4) if a and b else None


def extract(html, url):
    doc=Document()
    doc.feed(html)
    doc.close()
    counts=Counter()
    paths=set()
    external=set()
    for href in doc.links:
        try:
            u=urlsplit(urljoin(url,href))
            if not href or href.startswith('#'):
                counts['fragment_or_empty']+=1
            elif u.scheme not in ('http','https'):
                counts['other_scheme']+=1
            elif u.hostname==urlsplit(url).hostname:
                counts['same_host']+=1
                if (u.path or '/') != '/':
                    paths.add(u.path)
            else:
                counts['off_host']+=1
                external.add(u.hostname or '')
        except ValueError:
            counts['invalid']+=1
    text=re.sub(r'\s+','',''.join(doc.text)).lower()
    ids=re.findall(r'''LA\.init\(\s*\{\s*['"]?id['"]?\s*:\s*['"]([^'"]+)''',html)
    rec=dict(title=doc.title, description=doc.meta.get('description'), keywords=doc.meta.get('keywords'),
             canonical=doc.canonical, self_canonical=doc.canonical==url, robots=doc.meta.get('robots'),
             h1=doc.headings, viewport=doc.meta.get('viewport'), json_ld_blocks=doc.jsonld,
             static_text_characters=len(text), anchors=len(doc.links), link_types=dict(counts),
             unique_same_host_nonroot_paths=len(paths), sample_paths=sorted(paths)[:8],
             external_hosts=sorted(external)[:10],scripts=doc.scripts,
             analytics_hashes=sorted({digest(i.encode())[:12] for i in ids}),
             jump_mode=re.findall(r'''window\.JUMP_MODE\s*=\s*["'](\w+)''',html),
             tag_sequence_hash=digest(' '.join(doc.tags).encode())[:12])
    return rec, (shingles(text,5),shingles(doc.tags,5))


def build(folder, through=None):
    latest={}
    links=[]
    sets={}
    for manifest in sorted(folder.glob('*/*/manifest.json')):
        d=manifest.parent
        if through and d.parent.name>through:
            continue
        row=read(manifest)
        host=row['host']
        row.update(raw_dir=str(d.relative_to(folder.parent)))
        if row['cohort']=='search':
            continue
        if row['cohort']=='linked':
            for path in sorted(d.glob('*.json')):
                if path==manifest:
                    continue
                rec=read(path)
                rec.update(raw_dir=row['raw_dir'])
                if rec.get('status')==200 and 'raw' in rec:
                    body=data(path).decode('utf8','replace')
                    if path.name.endswith('html.json'):
                        rec['parsed']=extract(body,rec['source'])[0]
                    if path.name.endswith('xml.json'):
                        locs=re.findall(r'<loc>([^<]+)</loc>',body)
                        rec['parsed']=dict(loc_count=len(locs),unique=len(set(locs)),
                            by_path_family=dict(Counter(urlsplit(x).path.split('/')[1] or 'root' for x in locs)))
                    if path.name.endswith('js.json'):
                        code=re.sub(r'(?m)^\s*//.*$', '', body)
                        rec['parsed']=dict(iframe="createElement('iframe')" in code,early_bot_return=bool(re.search(r'if\s*\(spiderReg\.test\(ua\)\)\s*return',code)),
                            mode_gate="mode === 'mobile'" in code,external_target=bool(re.search(r"target\s*=\s*'https://",code)))
                links.append(rec)
            continue
        latest[host]=row
        sets.pop(host,None)
        if (d/'robots.json').exists():
            r=read(d/'robots.json')
            row['robots_status']=r['status']
            if 'raw' in r and r['status']==200:
                row['sitemaps']=re.findall(r'(?im)^sitemap:\s*(\S+)',data(d/'robots.json').decode('utf8','replace'))
        row['root_status']=None
        if (d/'root.json').exists():
            r=read(d/'root.json')
            row.update(root_status=r['status'],root_sha256=r.get('sha256'),root_at=r['at'])
            if r['status']==200 and 'raw' in r and not r['truncated'] and 'html' in r['headers'].get('content-type',''):
                raw=data(d/'root.json')
                encoding=re.search(br'charset=["\x27]?([\w-]+)',raw[:2000],re.I)
                codec=encoding.group(1).decode() if encoding else 'utf-8'
                try:
                    html=raw.decode(codec,'replace')
                except LookupError:
                    html=raw.decode('utf-8','replace')
                row['page'],sets[host]=extract(html,r['source'])
                if re.search(r'403 Forbidden|access denied|captcha|verify you are human', row['page']['title'],re.I):
                    sets.pop(host)
                    row['excluded_title']=row.pop('page')['title']
                    row['page_confidence']='unknown, access or challenge page'
                else:
                    row['page_confidence']='single static response, no runtime verification'
    pairs=[]
    for a,b in combinations(sorted(sets),2):
        pairs.append(dict(a=a,b=b,text=similarity(sets[a][0],sets[b][0]),
                          structure=similarity(sets[a][1],sets[b][1])))
    return dict(hosts=latest, linked=links, pairwise=pairs,
                pairwise_scope='Jaccard of distinct 5-character or 5-start-tag sequences. Static source only. See host timestamps.')


if __name__=='__main__':
    import argparse
    cli=argparse.ArgumentParser()
    cli.add_argument('--latest', action='store_true', help='Write latest.json instead of frozen December report')
    args=cli.parse_args()
    result=build(HERE/'evidence',None if args.latest else '20261212T193539Z')
    (HERE/('latest.json' if args.latest else 'comparison.json')).write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
    for h,r in result['hosts'].items():
        p=r.get('page',{})
        print(h, r['root_status'],p.get('anchors'),p.get('link_types'),p.get('unique_same_host_nonroot_paths'),
              p.get('analytics_hashes'), p.get('jump_mode'), p.get('self_canonical'),p.get('tag_sequence_hash'),
              r.get('sitemaps'),str(p.get('title'))[:20])
    print(sorted(result['pairwise'],key=lambda p:p['structure'] or 0, reverse=True)[:8])
    for v in result['linked']:
        print(v['source'],str(v.get('parsed'))[:180])
