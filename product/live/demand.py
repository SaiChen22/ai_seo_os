"""Public metadata only. Search volume, position and CTR are never inferred from board heat."""
import json
import hashlib
from datetime import datetime,timezone,timedelta
from pathlib import Path
from bs4 import BeautifulSoup
import re
import unicodedata

ROOT=Path(__file__).resolve().parent
HELD=[r[0] for r in json.loads((ROOT/'seeds.json').read_text())['records']]


def screen(text):
    text=''.join(c for c in unicodedata.normalize('NFKC',text) if not c.isspace() and unicodedata.category(c)!='Cf')
    if any(x.casefold() in text.casefold() for x in HELD) or re.search(
            '网盘|盗版|色情|偷拍|未成年|吃瓜|黑料|泄露|黄色|成人|下载|免费|在线观看|裸照|校园大赛',text):
        raise ValueError('Held for risk review')
    if not 1<=len(text.strip())<=180:
        raise ValueError('Invalid text')


def board(folder):
    meta=json.loads((folder/'board.json').read_text())
    raw=(folder/'board.bin').read_bytes()
    if (meta['status']!=200 or meta['truncated'] or hashlib.sha256(raw).hexdigest()!=meta['sha256']
        or meta['source'] not in ['https://top.baidu.com/board?tab='+s for s in ('teleplay','movie','novel')]):
        raise ValueError('Unverified snapshot')
    soup=BeautifulSoup(raw.decode(),'html.parser')
    rows=[]
    for row in soup.select('main [data-category-rank-row]'):
        def cell(selector):
            return row.select_one(selector).get_text(strip=True)
        name=cell('[data-category-rank-title]')
        label=cell('[data-category-rank-meta] span').removeprefix('类型：')
        rank=int(cell('[data-rank-badge]'))
        heat=cell('[data-category-rank-count] div')
        if not re.fullmatch(r'\d+(?:\.\d+)?万?',heat):
            raise ValueError('Unknown heat units')
        try:
            screen(name+' '+label)
        except ValueError:
            continue
        rows.append(dict(id='B'+str(rank),title=name,category=label,heat_display=heat,board_rank=rank))
    if len(rows)<2 or len({r['id'] for r in rows})!=len(rows):
        raise ValueError('Insufficient visible board rows')
    return dict(source=meta['source'],observed=meta['at'],sha256=meta['sha256'],rows=rows,
                confidence='Observed composite attention only. No device breakdown or search volume.')


def packet(direction,snapshot):
    screen(direction)
    return dict(direction=direction,rows=[{k:r[k] for k in ('id','title','category')} for r in snapshot['rows']])


def read(path):
    return json.loads(path.read_text(encoding='utf8'))


def save(path,obj):
    with path.open('x',encoding='utf8') as f:
        json.dump(obj,f,ensure_ascii=False,indent=2)


async def generate(direction,snapshot,registry,out,live=False):
    from gateway import Gateway
    request=packet(direction,snapshot)
    log={'at':datetime.now(timezone.utc).isoformat()}
    save(out/'evidence.json',snapshot)
    save(out/'packet.json',request)
    try:
        return await Gateway(registry,allow_network=live).ask(request,log)
    except Exception as e:
        log['error']=type(e).__name__
        raise
    finally:
        save(out/'model.json',log)
