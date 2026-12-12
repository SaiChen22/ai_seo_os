#!/usr/bin/env python3
"""Compare a few archived documents against the separately captured current responses."""
import hashlib
import json
import pathlib
import re
from html import unescape

ROOT = pathlib.Path(__file__).resolve().parent.parent
TODAY = ROOT / "field/evidence/20261212T192942Z"
ARCHIVE = ROOT / "history/evidence/archive_samples"
CASES = [
    ("lenrix", "lenrix.cn", "20261204003236"),
    ("zenvon", "www.zenvon.cn", "20261127203714"),
    ("ponpix", "www.ponpix.cn", "20261205130328"),
    ("arvelona", "arvelona.cn", "20261124072021"),
    ("zenvion", "www.zenvion.cn", "20261127210539"),
    ("vetrora", "vetrora.cn", "20261128233509"),
    ("zenviko", "zenviko.cn", "20261119112049"),
]

def extract(raw):
    text = raw.decode("utf-8", "replace")
    match = re.search(r"<title[^>]*>(.*?)</title\s*>", text, re.I | re.S)
    title = re.sub(r"\s+", " ", unescape(match.group(1))).strip() if match else None
    ids = sorted(set(re.findall(r"(?i)LA\.init\(\{\s*id\s*:\s*['\"]([^'\"]+)", text)))
    return {"sha256":hashlib.sha256(raw).hexdigest(), "title":title, "script_path_present":"/facai.js" in text,
            "la_id_hash_prefixes":[hashlib.sha256(i.encode()).hexdigest()[:12] for i in ids]}

def main():
    out=[]
    for name, host, captured in CASES:
        archived = ARCHIVE / (name+".html") if name != "zenviko" else ROOT / "history/evidence/zenviko-archive-body.bin"
        if name in ('arvelona','zenvion','vetrora'):
            archived = ROOT/"history/evidence/archive-20261212T193540Z"/(name+".bin")
        current = TODAY / host / "root.bin"
        info=TODAY / host / "root.json"
        a,b=extract(archived.read_bytes()),extract(current.read_bytes())
        meta=json.loads(info.read_text())
        out.append({"host":host,"archive_captured_utc":captured,"archived_raw":str(archived.relative_to(ROOT)),
                    "current_observed_utc":meta["at"],"current_source":meta["source"],
                    "current_status":meta["status"],"current_raw":str(current.relative_to(ROOT)),
                    "archive":a,"current":b,"title_equal":a["title"] is not None and a["title"]==b["title"],
                    "la_code_evidence":"presence in captured HTML text only",
                    "confidence":"bounded single archived and current response"})
    target=ROOT/"history/evidence/archive_comparison.json"
    target.write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
    print(target.relative_to(ROOT))
if __name__=="__main__": main()
