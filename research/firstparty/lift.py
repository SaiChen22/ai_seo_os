"""Calculate descriptive traffic differences for complete matched A/R/D blocks."""
import csv
import datetime as dt
import hashlib
import io
import json
import sys
from pathlib import Path


def estimate(data):
    blocks={}
    seen=set()
    days=None
    reader=csv.DictReader(io.StringIO(data.decode('utf-8-sig')))
    for row in reader:
        block,unit,arm=row['block'],row['unit'],row['arm']
        if not block or not unit or unit in seen or arm not in ('A','R','D'):
            raise ValueError('Need unique units, named blocks and A/R/D labels')
        if row['coverage']!='complete' or row['metric']!='screened_organic_sessions':
            raise ValueError('Require audited complete organic sessions')
        n=int(row['days_per_period'])
        pre,post=int(row['before']),int(row['after'])
        if n<=0 or days not in (None,n) or min(pre,post)<0:
            raise ValueError('Need equal positive windows and nonnegative counts')
        days=n
        seen.add(unit)
        group=blocks.setdefault(block,{})
        if arm in group:
            raise ValueError('Duplicate assignment')
        group[arm]=post-pre
    if not blocks or any(set(b)!=set('ARD') for b in blocks.values()):
        raise ValueError('Every block must contain all three arms')
    result={}
    for a,b in [('A','D'),('R','D'),('A','R')]:
        diff=[x[a]-x[b] for x in blocks.values()]
        result[a+'-'+b]=dict(blocks=diff,total=sum(diff),per_day=sum(diff)/days)
    return dict(source_sha256=hashlib.sha256(data).hexdigest(), days_per_period=days,
        at=dt.datetime.now(dt.timezone.utc).isoformat(),differences=result,
        confidence='Descriptive only. No independent check of assignment, coverage, contamination or significance.')


if __name__=='__main__':
    print(json.dumps(estimate(Path(sys.argv[1]).read_bytes()),indent=2))
