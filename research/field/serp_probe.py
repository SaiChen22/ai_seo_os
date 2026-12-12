"""Single public search sample, conditional on robots access. Never interact with challenges."""
from .collect import HERE, fetch, save, now, allowed
from urllib.parse import quote
import ipaddress
import socket
import time


def main():
    host='m.baidu.com'
    query='高口碑纪录片推荐'
    path='/s?word='+quote(query)
    folder=HERE/'evidence'/now().replace(':','').replace('-','').split('.')[0]/host
    folder.mkdir(parents=True)
    addresses=[r[4][0] for r in socket.getaddrinfo(host,443,type=socket.SOCK_STREAM)]
    if not all(ipaddress.ip_address(x).is_global for x in addresses):
        return
    log=dict(host=host, at=now(), source='system getaddrinfo',addresses=addresses,
             confidence='single network, no device emulation',cohort='search',query=query,outcome='unknown')
    r=fetch(folder,host,'/robots.txt','robots',addresses[0])
    if 'raw' in r:
        ok,pause=allowed(r['status'],(folder/'robots.bin').read_bytes(),path)
        if ok:
            time.sleep(pause)
            v=fetch(folder,host,path,'sample',addresses[0])
            log.update(outcome='inspect manually, no rank inferred',status=v['status'])
        else:
            log.update(outcome='robots denied or inconclusive, skipped')
    save(folder/'manifest.json',log)
    print(log['outcome'])


if __name__=='__main__':
    main()
