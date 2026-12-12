"""Sample fixed public resources linked in a small subset of captured pages. Never execute scripts."""
import time
import datetime as dt
import socket
import ipaddress
import json
from .collect import HERE, allowed, fetch, now, save

SAMPLES = {'www.dorvexa.cn':['/tongji.js','/facai.js'],
           'www.zenvon.cn':['/facai.js'],
           'lenrix.cn':['/c/1.html','/sitemap.xml']}


def run(batch,remaining=False,chat=False):
    sources = SAMPLES
    if chat:
        sources={host:[path,'/sitemap.xml'] for host,path in [
            ('www.pelron.cn','/91-21a4f2.html'),('www.corlen.cn','/51-00d4e7.html'),
            ('www.pernik.cn','/p-1f906b.html'),('www.fenrix.cn','/p-37ce93.html')]}
    if remaining:
        parent=HERE/'evidence'/batch
        sources={d.name:['/facai.js'] for d in parent.iterdir()
                 if d.name not in SAMPLES and (d/'root.bin').exists()
                 and b'src="/facai.js"' in (d/'root.bin').read_bytes()}
        sources['lenrix.cn']=['/m/1.html']
    stamp = now().replace(':','').replace('-','').split('.')[0]+'Z'
    dest = HERE / 'evidence' / stamp
    for host,paths in sources.items():
        src = HERE / 'evidence' / batch / host
        root = (src/'root.bin').read_bytes()
        body = (src/'robots.bin').read_bytes()
        folder = dest/host
        folder.mkdir(parents=True)
        addresses = [p[4][0] for p in socket.getaddrinfo(host,443,type=socket.SOCK_STREAM)]
        if not all(ipaddress.ip_address(x).is_global for x in addresses):
            continue
        save(folder/'manifest.json',dict(host=host,at=now(),source='system getaddrinfo',addresses=addresses,
             confidence='local resolver, one snapshot',parent=batch,cohort='linked'))
        for path in paths:
            policy=json.loads((src/'robots.json').read_text())
            age=dt.datetime.now(dt.timezone.utc)-dt.datetime.fromisoformat(policy['at'])
            if policy['status']!=200 or not 0<=age.total_seconds()<3600:
                raise ValueError('Need a fresh successful robots check')
            if path.encode() not in body and path.encode() not in root:
                raise ValueError('Missing source link')
            ok,wait=allowed(200,body,path)
            if ok:
                time.sleep(wait)
                print(host,path,fetch(folder,host,path,path[1:].replace('/','_'),addresses[0])['status'])


if __name__=='__main__':
    import sys
    run(sys.argv[1], '--remaining' in sys.argv, '--chat' in sys.argv)
