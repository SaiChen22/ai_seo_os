#!/usr/bin/env python3
"""Collect Internet Archive availability evidence for a short allowlisted sample."""
import argparse
import datetime as dt
import hashlib
import json
import pathlib
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request

HOSTS = [
    "lenrix.cn", "www.dorvexa.cn", "www.zenvon.cn", "www.ponpix.cn",
    "www.tervina.cn", "arvelona.cn", "www.zenvion.cn", "zenviko.cn",
    "monvexa.cn", "vetrora.cn", "www.qorniva.cn", "www.winvex.cn",
]
def now():
    return dt.datetime.now(dt.timezone.utc).isoformat()

def parse(body):
    try:
        obj = json.loads(body)
        snapshots = obj.get("archived_snapshots", {})
        closest = snapshots.get("closest")
        if not closest:
            return {"state": "no_snapshot_returned", "confidence": "bounded_api_response"}
        return {"state": "snapshot_returned", "available": closest.get("available"),
                "snapshot_time": closest.get("timestamp"), "snapshot_status": closest.get("status"),
                "snapshot_url": closest.get("url"), "confidence": "bounded_api_response"}
    except (ValueError, AttributeError, TypeError):
        return {"state": "unparseable_response", "confidence": "unknown"}

def collect(hosts, out):
    out.mkdir(parents=True, exist_ok=True)
    records=[]
    for i, host in enumerate(hosts):
        if i:
            time.sleep(1.2)
        query = "https://" + host + "/"
        url = "https://archive.org/wayback/available?" + urllib.parse.urlencode({"url":query})
        stamp=now()
        record={"requested_at_utc":stamp,"source_url":url,"input_url":query,
                "source":"Internet Archive Wayback availability API","raw_body":None,"http_status":None}
        try:
            result = subprocess.run(["/usr/bin/curl", "--silent", "--show-error", "--max-time", "15",
                                     "--max-filesize", "250000", "--user-agent",
                                     "PublicResearch/1.0 (single availability sample)",
                                     "--write-out", "\n%{http_code}", url],
                                    capture_output=True, timeout=18, check=False)
            raw, separator, code = result.stdout.rpartition(b"\n")
            if not separator or len(code) != 3 or not code.isdigit():
                raise ValueError("curl returned no parseable HTTP status")
            record["http_status"]=int(code)
            record["curl_exit"]=result.returncode
            if result.returncode:
                record["error"]=result.stderr.decode("utf-8","replace")[:500]
                record["parsed"]={"state":"source_error","confidence":"unknown"}
            else:
                record["raw_body"]=raw.decode("utf-8","replace")
                record["raw_sha256"]=hashlib.sha256(raw).hexdigest()
                record["parsed"]=parse(raw) if record["http_status"] == 200 else {"state":"source_error","confidence":"unknown"}
            if record["http_status"] in (403,429):
                records.append(record)
                break
        except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
            record["error"]=str(exc)
            record["parsed"]={"state":"source_error","confidence":"unknown"}
        records.append(record)
        print(host,record["parsed"]["state"],flush=True)
    target=out/("wayback-"+dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")+".json")
    target.write_text(json.dumps(records,ensure_ascii=False,indent=2)+"\n")
    print(target)
if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--output", type=pathlib.Path, default=pathlib.Path(__file__).resolve().parent / "evidence")
    args=parser.parse_args()
    collect(HOSTS,args.output)
