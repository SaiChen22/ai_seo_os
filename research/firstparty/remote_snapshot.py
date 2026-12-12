"""Read-only, privacy-preserving export from the existing seo2 aggregate database."""
import datetime as dt
import json
import sqlite3
import time


def main():
    path = "/var/lib/movie-replica-access-stats/stats.sqlite"
    now = dt.datetime.now(dt.timezone.utc)
    end = now.date()
    start = end - dt.timedelta(days=7)
    con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    con.execute("PRAGMA query_only=ON")
    con.execute("BEGIN")
    bounds = (start.isoformat(), end.isoformat())
    def get(sql, params=()):
        c = con.execute(sql, params)
        cols = [x[0] for x in c.description]
        return [dict(zip(cols, row)) for row in c.fetchall()]
    payload = {
        "schema": "firstparty-crawler-aggregate-v1",
        "observed_at_utc": now.isoformat(),
        "period": {"start_inclusive_utc": bounds[0], "end_exclusive_utc": bounds[1]},
        "source": "seo2 existing access-stats SQLite; single read transaction; mode=ro",
        "daily": get("SELECT day,site,requests,first_at,last_at,path_overflow FROM daily WHERE day>=? AND day<? ORDER BY day,site", bounds),
        "statuses": get("SELECT day,site,status,requests FROM statuses WHERE day>=? AND day<? ORDER BY day,site,status", bounds),
        "agents": get("SELECT day,site,category,requests FROM agents WHERE day>=? AND day<? ORDER BY day,site,category", bounds),
        "identity_counts": get("""SELECT r.day,r.site,r.claimed,COALESCE(s.state,'missing') AS cache_state,
          CASE WHEN s.valid_until>? THEN 'unexpired_at_export' WHEN s.valid_until IS NULL THEN 'no_cache' ELSE 'expired_at_export' END AS cache_freshness,
          SUM(r.requests) AS requests FROM bot_requests r LEFT JOIN bot_sources s ON r.subject=s.subject AND r.claimed=s.family
          WHERE r.day>=? AND r.day<? GROUP BY r.day,r.site,r.claimed,cache_state,cache_freshness
          ORDER BY r.day,r.site,r.claimed,cache_state,cache_freshness""", (time.time(), *bounds)),
        "source_status": get("SELECT source,last_scan,CASE WHEN last_error='' THEN 0 ELSE 1 END AS has_error FROM source_state ORDER BY source"),
        "coverage_gaps": get("SELECT at,reason FROM coverage_gaps WHERE at>=? ORDER BY at", (bounds[0],)),
        "limitations": ["Requests are not organic sessions, PV or indexing.",
            "Crawler identity is a current cached DNS observation, not proof of identity when a historical request occurred.",
            "Cache entries can be expired or missing. Per-path identity, method and referrer are not present in these aggregates.",
            "Retained logs and collector gaps limit completeness. The current day is excluded."],
    }
    observed_days = sorted({r["day"] for r in payload["daily"]})
    expected_days = [(start + dt.timedelta(days=i)).isoformat() for i in range(7)]
    payload["coverage_days"] = {
        "observed_any_rows": observed_days,
        "days_without_rows": [d for d in expected_days if d not in observed_days],
        "note": "No rows can indicate missing retention or no recorded activity. It is not a zero-traffic proof."
    }
    con.rollback()
    con.close()
    print(json.dumps(payload,ensure_ascii=False,indent=2))


if __name__ == "__main__":
    main()
