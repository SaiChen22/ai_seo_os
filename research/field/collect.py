"""Fixed-cohort research collector."""
import csv
import datetime as dt
import ipaddress
from pathlib import Path
import re
import socket
import sys
import time

from seo_os.public_http import allowed, fetch, now, save

HERE = Path(__file__).resolve().parent


def inspect(out, host, cohort):
    if not re.fullmatch(r'[a-z0-9.-]+',host):
        raise ValueError(host)
    folder = out / host
    folder.mkdir()
    log = dict(host=host, cohort=cohort, source='system getaddrinfo', at=now(),
               confidence='unknown', outcome='unknown')
    try:
        rows = socket.getaddrinfo(host,443,type=socket.SOCK_STREAM)
        addrs = sorted({r[4][0] for r in rows},key=lambda x:(':' in x,x))
        log.update(addresses=addrs, confidence='one local resolver snapshot')
        if not addrs or any(not ipaddress.ip_address(x).is_global for x in addrs):
            log['outcome']='no public address'
            return
        addr = addrs[0]
        robots = fetch(folder, host, '/robots.txt', 'robots', addr)
        if 'raw' not in robots:
            log['outcome']='robots unavailable'
            return
        body = (folder / robots['raw']).read_bytes()
        ok, wait = allowed(robots['status'], body, '/')
        if not ok:
            log['outcome']='robots denied or inconclusive'
            return
        time.sleep(wait)
        page = fetch(folder,host,'/','root',addr)
        log['outcome']='root attempted'
        print(host, page['status'], page.get('bytes'),page.get('headers',{}).get('location',''),flush=True)
    except OSError as exc:
        log['error']=str(exc)
    finally:
        save(folder / 'manifest.json',log)
        print(host,log.get('addresses'),log['outcome'],flush=True)


if __name__ == '__main__':
    out = HERE / 'evidence' / dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    out.mkdir(parents=True)
    with (HERE / 'hosts.csv').open() as f:
        for row in csv.DictReader(f):
            if not sys.argv[1:] or row['cohort'] in sys.argv[1:]:
                inspect(out,**row)
