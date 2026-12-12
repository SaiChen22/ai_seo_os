"""Small fixed-sample, public page collector. All response bytes are untrusted."""
import csv
import datetime as dt
import hashlib
import http.client
import ipaddress
import json
from pathlib import Path
import re
import socket
import ssl
import sys
import time
from urllib.parse import urlsplit
from urllib.robotparser import RobotFileParser

HERE = Path(__file__).parent
AGENT = 'TrafficResearch/1.0'
LIMIT = 1_000_000
HEADERS = {'content-type', 'location', 'last-modified', 'date', 'content-language',
           'content-encoding', 'link', 'x-robots-tag', 'cache-control', 'content-length'}


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def save(path, obj):
    with path.open('x') as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write('\n')


def allowed(status, body, target):
    if status in (404, 410):
        return True, 2
    if status != 200 or b'<html' in body.lower() or len(body) > LIMIT:
        return False, None
    lines = body.decode('utf-8-sig', 'replace').splitlines()
    parser = RobotFileParser()
    parser.parse(lines)
    rate = parser.request_rate(AGENT)
    pause = max(2, parser.crawl_delay(AGENT) or 0, rate.seconds if rate else 0)
    # Conservatively block wildcard exclusions even when stdlib ignores them.
    for line in lines:
        k, _, v = line.partition('#')[0].partition(':')
        v = v.strip()
        if k.strip().lower() == 'disallow' and v and ('*' in v or '$' in v):
            if re.match(re.escape(v.rstrip('$')).replace(r'\*', '.*') + ('$' if v.endswith('$') else ''), target):
                return False, None
    return parser.can_fetch(AGENT, target) and pause <= 30, pause


def fetch(folder, host, path, label, addr):
    record = dict(source='https://' + host + path, at=now(), status=None, confidence='unknown',
                  user_agent=AGENT, redirects_followed=False)
    conn = http.client.HTTPSConnection(host, timeout=9)
    try:
        # Connect to the previously checked public address, retaining TLS hostname checks.
        with socket.create_connection((addr, 443), timeout=7) as sock:
            context = ssl.create_default_context()
            if not context.cert_store_stats()['x509_ca'] and Path('/etc/ssl/cert.pem').exists():
                context.load_verify_locations('/etc/ssl/cert.pem')
            record['trusted_ca_count'] = context.cert_store_stats()['x509_ca']
            conn.sock = context.wrap_socket(sock, server_hostname=host)
            conn.request('GET', path, headers={'User-Agent':AGENT, 'Accept-Encoding':'identity'})
            response = conn.getresponse()
            record.update(status=response.status, headers={k.lower():v for k,v in response.getheaders()
                           if k.lower() in HEADERS}, confidence='direct response, single vantage')
            data = response.read(LIMIT + 1)
            raw = folder / (label + '.bin')
            raw.write_bytes(data)
            record.update(bytes=len(data), sha256=hashlib.sha256(data).hexdigest(),
                          truncated=len(data)>LIMIT, raw=raw.name)
    except (OSError, http.client.HTTPException) as exc:
        record.update(error=str(exc), confidence='unknown')
    finally:
        conn.close()
    record['end'] = now()
    save(folder / (label + '.json'), record)
    return record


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
