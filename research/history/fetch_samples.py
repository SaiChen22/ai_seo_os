#!/usr/bin/env python3
"""Retrieve a small fixed set of publicly available Wayback snapshots."""
import datetime as dt
import sys
import hashlib
import json
import pathlib
import subprocess
import time
from urllib.parse import urlsplit


def main():
    samples = [
        ("lenrix", "https://web.archive.org/web/20261204003236/https://lenrix.cn/"),
        ("zenvon", "https://web.archive.org/web/20261127203714/https://zenvon.cn/"),
        ("ponpix", "https://web.archive.org/web/20261205130328/https://ponpix.cn/"),
    ]
    if '--remaining' in sys.argv:
        samples = [
            ("arvelona","https://web.archive.org/web/20261124072021/https://arvelona.cn/"),
            ("zenvion","https://web.archive.org/web/20261127210539/https://zenvion.cn/"),
            ("vetrora","https://web.archive.org/web/20261128233509/https://vetrora.cn/"),
        ]
    if '--chat' in sys.argv:
        samples = [
            ("pelron", "https://web.archive.org/web/20261202140315/https://pelron.cn/"),
            ("corlen", "https://web.archive.org/web/20261203164303/https://corlen.cn/"),
            ("pernik", "https://web.archive.org/web/20261204125056/https://pernik.cn/"),
            ("fenrix", "https://web.archive.org/web/20260608112827/http://fenrix.cn/"),
        ]
    directory = pathlib.Path(__file__).resolve().parent / "evidence"/dt.datetime.now(dt.timezone.utc).strftime('archive-%Y%m%dT%H%M%SZ')
    directory.mkdir(parents=True, exist_ok=False)
    records = []
    for name, url in samples:
        start=dt.datetime.now(dt.timezone.utc).isoformat()
        r = subprocess.run(["/usr/bin/curl", "--silent", "--show-error", "--max-time", "25",
                            "--max-filesize", "1000000", "--user-agent", "PublicResearch/1.0",
                            "--write-out", "\n%{http_code}", url], capture_output=True, timeout=28)
        raw, _, code = r.stdout.rpartition(b"\n")
        status = int(code) if code.isdigit() else None
        entry = {"name":name, "requested_at_utc":start, "url":url, "http_status":status,
                 "curl_exit":r.returncode, "error":r.stderr.decode("utf-8", "replace")[:500],
                 "raw_body":None}
        if status == 200 and r.returncode == 0:
            path = directory / (name + ".bin")
            path.write_bytes(raw)
            entry["raw_body"]=str(path.relative_to(pathlib.Path(__file__).resolve().parents[1]))
            entry["sha256"]=hashlib.sha256(raw).hexdigest()
        records.append(entry)
        print(name,status,r.returncode,flush=True)
        if status in (403,429):
            break
        time.sleep(1.2)
    (directory/"manifest.json").write_text(json.dumps(records,ensure_ascii=False,indent=2)+"\n")


if __name__ == "__main__":
    main()
