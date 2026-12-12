"""Render only vetted metadata fields. No arbitrary model HTML, analytics, or publish path."""
from html import escape
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET
from bs4 import BeautifulSoup

BASE='https://preview.invalid/'
ROOT=Path(__file__).resolve().parent


def build(folder,snap,choice):
    folder.mkdir(exist_ok=False)
    catalog={x['id']:x for x in snap['rows']}
    selected=[catalog[k] for k in choice['evidence']]
    tv=snap['source'].endswith('tab=teleplay')
    kind='电视剧' if tv else '电影' if snap['source'].endswith('tab=movie') else '检索主题'
    typ=choice['execution_format']
    label={'comparison':'对照','directory':'索引','guide':'指南'}[typ]
    title=' · '.join(r['title'] for r in selected[:2])+'｜'+kind+'标签'+label
    is_public='engine' not in snap
    intro=('只比较公开题材标签，不透露情节。' if is_public else '仅使用已审核的主题与分类。')
    description=intro+'对照不同条目的共同点和差异，也可以按标签筛选。'
    current=snap['observed'][:10]
    page=(ROOT/'layout.html').read_text()
    def box(r,i):
        tags=''.join('<span>'+escape(tag)+'</span>' for tag in r['category'].split('、'))
        return f'<article><small>0{i+1}　/　{kind}</small><h2>{escape(r["title"])}</h2><div class="tags">{tags}</div></article>'
    cards=''.join(box(r,i) for i,r in enumerate(selected))
    tags=sorted({t for r in snap['rows'] for t in r['category'].split('、')})
    compare=''
    if typ=='comparison':
        common=set.intersection(*(set(r['category'].split('、')) for r in selected))
        result='共同标签为 '+ '、'.join(sorted(common)) if common else '这些条目没有完全相同的标签'
        compare=f'<aside>{escape(result)}。分类以本次样本为准，未标注的类型仍有可能出现。</aside>'
    elif typ=='guide':
        compare='<aside>先挑一个偏好的标签，再检查同一条目的其他标签。标签只提供筛选线索，不能判断整体质量。</aside>'
    options=''.join('<option>'+escape(t)+'</option>' for t in tags)
    items=''.join(f'<li data-tags="{escape(r["category"])}"><strong>{escape(r["title"])}</strong><span>{escape(r["category"])}</span></li>' for r in snap['rows'])
    attribution=(f'<a href="{escape(snap["source"])}">百度热搜 · {kind}榜 ↗</a>' if is_public
                 else '已审核的查询分类样本')
    content={'TITLE':escape(title),'LABEL':label,'KIND':kind,'TIME':escape(current),'INTRO':intro,
        'DESC':description,'CARDS':cards,'SUMMARY':compare,'OPTIONS':options,'ITEMS':items,
        'SOURCE':attribution,'COUNT':str(len(catalog)),'CANONICAL':BASE}
    import re
    rendered=re.sub(r'@@([A-Z]+)@@',lambda m:content[m[1]],page)
    (folder/'index.html').write_text(rendered)
    (folder/'robots.txt').write_text('User-agent: *\nDisallow: /\n')
    (folder/'sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>'+BASE+'</loc></url></urlset>')
    return audit(folder,snap,selected)


def audit(folder,snap,selected):
    html=(folder/'index.html').read_text()
    page=BeautifulSoup(html,'html.parser')
    canon=page.select_one('link[rel=canonical]')
    rows=page.select('li[data-tags]')
    observed=[(r.strong.get_text(),r['data-tags'],r.span.get_text()) for r in rows]
    expected=[(r['title'],r['category'],r['category']) for r in snap['rows']]
    cards=[(r.h2.text,[s.text for s in r.select('.tags span')]) for r in page.select('article')]
    check=dict(language=page.html.get('lang')=='zh-CN',
        mobile=bool(page.select_one('meta[name=viewport]')),
        single_h1=len(page.select('h1'))==1,
        title=bool(page.title and 5<len(page.title.text)<100),
        description=bool(page.select_one('meta[name=description][content]')),
        placeholder_canonical=bool(canon and canon['href']==BASE),
        sitemap=ET.parse(folder/'sitemap.xml').findtext('.//{*}loc')==BASE,
        robots_blocked='Disallow: /' in (folder/'robots.txt').read_text(),
        noindex='noindex' in page.select_one('meta[name=robots]')['content'],
        distinguishing_evidence=('标签对照' not in page.h1.text or
            len({frozenset(t) for _,t in cards})>=2),
        local_links=all(page.find(id=a['href'][1:]) is not None for a in page.select('a[href^="#"]')),
        no_external_scripts=not page.select('script[src],iframe,form,meta[http-equiv=refresh]'),
        source_alignment=observed==expected and cards==[(r['title'],r['category'].split('、')) for r in selected],
        no_duplicates=len(set(observed))==len(observed),no_unresolved_fields='@@' not in html)
    return dict(checks=check,preview_pass=all(check.values()),publish_ready=False,
                live_http=None,crawl=None,index=None,ranking=None,manual_review_required=True)
