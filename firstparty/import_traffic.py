#!/usr/bin/env python3
"""Summarize locally supplied session-level CSV without retaining identifiers."""
import argparse
from collections import Counter
import csv
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
from urllib.parse import urlsplit

SEARCH = {"baidu.com", "sogou.com", "so.com", "google.com", "bing.com"}
PAID_MARKERS = {"cpc", "ppc", "paid", "paid_search", "sem"}


def search_engine(referrer):
    try:
        host = (urlsplit(referrer).hostname or "").lower().rstrip(".")
    except ValueError:
        return "unknown"
    for suffix in sorted(SEARCH):
        if host == suffix or host.endswith("." + suffix):
            return suffix
    return "unknown"
REQUIRED = {"date", "host", "landing", "referrer", "medium", "bot_status", "count"}


def classify(row):
    bot = row["bot_status"].strip().lower()
    medium = row["medium"].strip().lower()
    referrer = row["referrer"].strip()
    if bot == "verified_bot":
        return "verified_bot"
    if bot == "declared_bot":
        return "declared_bot_unverified"
    if bot not in ("screened_non_bot", "unknown"):
        raise ValueError("bot_status must be verified_bot, declared_bot, screened_non_bot or unknown")
    if medium in PAID_MARKERS:
        category = "paid"
    elif medium == "organic":
        category = "organic_reported"
    elif medium in ("direct", "(none)") and not referrer:
        category = "direct"
    elif referrer:
        try:
            host = (urlsplit(referrer).hostname or "").lower().rstrip(".")
        except ValueError:
            host = ""
        if not host:
            category = "unknown"
        elif any(host == suffix or host.endswith("." + suffix) for suffix in SEARCH):
            category = "search_referral_unattributed"
        else:
            category = "referral"
    else:
        category = "unknown"
    if category == "organic_reported" and bot == "unknown":
        return "organic_reported_bot_unknown"
    return category


def run(input_path, source_name="unknown", timezone_name="unknown", collected_at="unknown"):
    path = Path(input_path)
    data = path.read_bytes()
    from io import StringIO
    reader = csv.DictReader(StringIO(data.decode("utf-8-sig"), newline=""))
    if not reader.fieldnames or not REQUIRED.issubset(reader.fieldnames):
        raise ValueError("CSV is missing required columns: " + ", ".join(sorted(REQUIRED)))
    totals = Counter()
    rows = 0
    for row in reader:
        rows += 1
        datetime.strptime(row["date"], "%Y-%m-%d")
        count = int(row["count"])
        if count < 0:
            raise ValueError("count must be non-negative")
        host = row["host"].strip().lower()
        if not host or "/" in host:
            raise ValueError("host must be a hostname")
        landing = row["landing"].strip()
        if not landing.startswith("/") or landing.startswith("//"):
            raise ValueError("landing must be a path")
        # Do not persist landing path, query, referrer URL, session IDs or raw records.
        path_only = landing.split("?", 1)[0]
        group = "root" if path_only == "/" else "deep"
        totals[(row["date"], host, group, search_engine(row["referrer"]), classify(row))] += count
    return {
        "schema": "firstparty-traffic-summary-v1",
        "observed_at_utc": datetime.now(timezone.utc).isoformat(),
        "source_path": str(path),
        "source_name": source_name,
        "source_timezone": timezone_name,
        "source_collected_at": collected_at,
        "source_sha256": hashlib.sha256(data).hexdigest(),
        "input_rows": rows,
        "confidence": "Provider classification and bot screening are assertions supplied by the input owner. They require separate validation.",
        "limitations": [
            "Input counts must already represent non-overlapping sessions. No deduplication or cross-domain stitching is performed.",
            "Search referral without a reliable organic/paid medium remains unattributed.",
            "Distinct hosts are not necessarily distinct people. No estimate of causal increment is made.",
            "Raw input can contain personal data and must be stored and processed privately."
        ],
        "totals": [{"date": d, "host": h, "landing_group": g, "search_engine": e, "category": c, "sessions": n}
                   for (d,h,g,e,c), n in sorted(totals.items())],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path")
    parser.add_argument("--source-name", default="unknown")
    parser.add_argument("--timezone", default="unknown")
    parser.add_argument("--collected-at", default="unknown", help="Original export timestamp with timezone, if known")
    args = parser.parse_args()
    try:
        print(json.dumps(run(args.csv_path, args.source_name, args.timezone, args.collected_at), ensure_ascii=False, indent=2))
    except (ValueError, OSError, KeyError, csv.Error) as exc:
        parser.exit(2, f"Invalid input: {exc}\n")


if __name__ == "__main__":
    main()
