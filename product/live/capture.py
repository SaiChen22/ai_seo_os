"""Small public board adapter. No logged-in views, discovery of hidden endpoints or redirects."""
import ipaddress
import socket
import sys
import time
from pathlib import Path
from datetime import datetime, timezone

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parents[1]/'field'))
from collect import allowed, fetch

BOARDS={'tv':'teleplay','film':'movie','fiction':'novel'}


def capture(key):
    host='top.baidu.com'
    path='/board?tab='+BOARDS[key]
    target=ROOT/'evidence'/datetime.now(timezone.utc).strftime(key+'-%Y%m%dT%H%M%SZ')
    target.mkdir(exist_ok=False)
    ips=[p[4][0] for p in socket.getaddrinfo(host,443,type=socket.SOCK_STREAM)]
    if not ips or not all(ipaddress.ip_address(ip).is_global for ip in ips):
        raise ValueError('No public route')
    policy=fetch(target,host,'/robots.txt','robots',ips[0])
    body=(target/policy['raw']).read_bytes() if 'raw' in policy else b''
    ok,pause=allowed(policy['status'],body,path)
    if not ok:
        raise ValueError('Stop on denied or uncertain access')
    time.sleep(pause)
    r=fetch(target,host,path,'board',ips[0])
    print(target.name,r['status'],r.get('bytes'))
    return target


if __name__=='__main__':
    capture(sys.argv[1])
