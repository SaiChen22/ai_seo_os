"""Recalculate descriptive metrics from hand-transcribed rows. Never infer sessions from PV."""
import datetime as dt
from pathlib import Path
import json
import hashlib
import tempfile

FILES=['fb81e2d8-f977-4b21-b392-664d20da3580','d51456b2-8d05-4217-af23-f9eb41cc454c',
       '14f947a5-f667-4aac-9e4b-aa5b70c93902','989b9e2b-1d0f-4dd3-b7b0-f007be67783e',
       '6d50709d-3da7-4d24-b58b-0fcc96b16176']
DEC1='dorvexa arvelona qorniva ponpix monvexa winvex tervina vetrora xalnira nivlora'
DEC5='lenrix dorvexa zenvon ponpix tervina arvelona zenvion zenviko monvexa vetrora'
READINGS=[
    dict(day=None,clock='21:50',today_ips=112252,yesterday_ips=62347,top_two=[46116,43931]),
    dict(day='2026-12-07',clock='19:40',ips=6561,uv=6721,pv=9904,sessions=7069,baidu_mobile_source_uv=3320),
    dict(day='2026-12-05',clock='19:24',app_suffix='916',root_pv=dict(zip(DEC5.split(),[1584,1446,1173,563,522,468,369,250,207,185]))),
    dict(day=None,clock='14:30',app_suffix='916',root_pv=dict(zip(DEC1.split(),[4272,720,585,319,311,177,158,139,135,106]))),
    dict(day='2026-12-01',clock='22:19',app_suffix='916',ips=4764,uv=5770,pv=8668,baidu_mobile_source_uv=2650,
         direct_uv=2461,root_pv=dict(zip(DEC1.split(),[4071,655,524,298,263,167,149,126,123,102])))]
HERE=Path(__file__).resolve().parent


def calculate():
    dec=READINGS[-1]['root_pv']
    return dict(top10_pv=[sum(x['root_pv'].values()) for x in READINGS[2:]],
                dec1_dorvexa_to_qorniva=round(dec['dorvexa']/dec['qorniva'],3),
                dec1_dorvexa_to_tervina=round(dec['dorvexa']/dec['tervina'],3),
                dec1_dec5_overlap=sorted(dec.keys() & READINGS[2]['root_pv'].keys()))


if __name__=='__main__':
    rows=[]
    for uid,raw in zip(FILES,READINGS):
        p=Path(tempfile.gettempdir())/('codex-clipboard-'+uid+'.png')
        rows.append(dict(source=p.name,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),fields=raw))
    output=dict(transcribed_at=dt.datetime.now(dt.timezone.utc).isoformat(),sources=rows,parsed=calculate(),
        confidence='Manual transcription of selected cells. Keys are domain stems, clock is phone clock. Original user attachments stay in chat. Filters, exact cutoffs and traffic origin unknown.')
    with (HERE/'screens.json').open('x') as f:
        json.dump(output,f,indent=2)
