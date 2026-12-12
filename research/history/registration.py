"""Low-rate lookup of public lifecycle fields via IANA's designated CN WHOIS service."""
import datetime
import hashlib
import json
import socket
import time
from pathlib import Path
import csv
import re

SERVER = 'whois.cnnic.cn'
ROOT = Path(__file__).resolve().parent


def main(cohort="screen"):
    target = ROOT / 'evidence' / datetime.datetime.now(datetime.timezone.utc).strftime('registration-%Y%m%dT%H%M%S.jsonl')
    target.parent.mkdir(exist_ok=True)
    with (ROOT.parent/'field/hosts.csv').open() as f, target.open('x') as out:
        for r in csv.DictReader(f):
            if r['cohort'] != cohort:
                continue
            name = r['host'].removeprefix('www.')
            if not re.fullmatch('[a-z]+[.]cn',name):
                raise ValueError(name)
            row = dict(source='whois://'+SERVER+'/'+name, at=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                       domain=name,confidence='unknown', registration=None)
            try:
                with socket.create_connection((SERVER,43),timeout=7) as sock:
                    sock.sendall((name+'\r\n').encode('ascii'))
                    raw = sock.makefile('rb').read(65536)
                row['sha256']=hashlib.sha256(raw).hexdigest()
                lines=raw.decode('utf-8','replace').splitlines()
                row['raw_public_lines']=[s for s in lines if s.startswith(('Domain Name:','Registration Time:','Expiration Time:'))]
                for s in row['raw_public_lines']:
                    if s.startswith('Registration Time:') and ('domain name: '+name) in [k.lower().strip() for k in lines]:
                        row.update(registration=s.split(': ',1)[-1],confidence='public registry reply, timezone unstated')
                if any(re.search('limit exceeded|denied|forbidden|not permitted|too many|quota exceeded',s,re.I) for s in lines):
                    row['stop']='restricted'
            except OSError as exc:
                row['error']=str(exc)
            print(json.dumps(row),file=out,flush=True)
            print(name,row['registration'],flush=True)
            if not row['registration'] or 'stop' in row:
                break
            time.sleep(5)


if __name__=='__main__':
    import sys
    main(sys.argv[1] if len(sys.argv)>1 else "screen")
