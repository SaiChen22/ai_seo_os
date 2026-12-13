# First-party data research

## Current finding

**Fact.** On 2026-12-12 at 19:31:14 UTC, an authenticated, read-only SQLite transaction on seo2 exported the existing crawler aggregate as [evidence](evidence/seo2-20261212-crawl-aggregate-v2.json). Its SHA-256 is `d92bf1dec5e4bd10efbef67640399e94b26318bea508fa7a23ffdef4be30c578`. The previous snapshot remains in the evidence folder. Both contain only site, day, status, declared agent category, current cache classification, collector health and gap summaries. No IP, agent string, URL, referrer, credential or database file is exported. The source was `/var/lib/movie-replica-access-stats/stats.sqlite`, using [remote_snapshot.py](remote_snapshot.py).

The requested interval was Dec 5–11 UTC. Only Dec 6–11 have daily rows. The existing collector retains today and the previous six UTC days. The missing rows for Dec 5 indicate a coverage gap. They are not proof of zero traffic. The three collector sources reported no current errors. Nine container-transition gaps were recorded in the query window. Unknown events around those transitions cannot be reconstructed.

| UTC day | Site | Retained requests | 200 | 429 | 503 | Claimed Baiduspider | Claimed requests whose source cache says verified and unexpired at export |
|---|---|---:|---:|---:|---:|---:|---:|
| Dec 10 | dailiba.net | 507,952 | 28,634 | 478,914 | 255 | 1 | 0 |
| Dec 11 | dailiba.net | 596,789 | 28,219 | 568,208 | 356 | 0 | 0 |
| Dec 10 | wxlle.com | 362,121 | 361,906 | 0 | 191 | 1 | 0 |
| Dec 11 | wxlle.com | 574,781 | 574,655 | 0 | 62 | 101 | 33 |
| Dec 10 | jibinmovie.com | 256,273 | 256,126 | 0 | 130 | 4 | 0 |
| Dec 11 | jibinmovie.com | 193,171 | 193,123 | 0 | 38 | 10 | 8 |
| Dec 10 | sicuremi.com | 10,449 | 10,248 | 0 | 0 | 353 | 157 |
| Dec 11 | sicuremi.com | 3,861 | 3,745 | 0 | 0 | 208 | 94 |
| Dec 10 | zaixianmovie.com | 589 | 309 | 0 | 0 | 466 | 212 |
| Dec 11 | zaixianmovie.com | 103 | 58 | 0 | 0 | 79 | 35 |

**Fact.** Of retained dailiba requests, 94.3% on Dec 10 and 95.2% on Dec 11 returned 429. Across Dec 6–11, the status rows include 5,003,318 responses of 503 and 2,838,321 of 429. For wxlle, 503 counts fell from 1,628,673 of 1,727,157 requests on Dec 8 to 62 of 574,781 on Dec 11. The observations span container transitions. They cannot isolate the cause or measure current behavior after Dec 11.

**Inference.** dailiba rate limiting is a high-priority measurement question. There is insufficient evidence to change its controls. The existing aggregates cannot cross-tab status by referrer, crawler identity, method, path, browser or visitor, so the share of organic human entries affected is unknown. A drop in server errors is not itself proof of organic traffic growth.

**Confidence and interpretation.** Request totals reflect the retained source and known gaps. Identity columns use a cached forward-confirmed reverse DNS decision valid at the later export time. They are not proof the identity was verified at request time. Expired or absent cache is unknown, not fake. A claimed spider with zero matching current cache remains unknown. The source stores neither session identifiers nor referrers in these aggregates. Real organic sessions, visitor count, pageviews, indexing, ranking, click-through and incremental traffic remain unknown. All time windows are UTC, not China local days.

## Run the importer

The local tool accepts an owner-authorized, privacy-controlled CSV. Use only session counts that have already been deduplicated and assigned to the first external landing. The file can contain sensitive referrer queries. Process and store it privately, and avoid committing it.

```sh
.venv/bin/python -m research.firstparty.import_traffic research/firstparty/fixtures/synthetic_sessions.csv \
  --source-name synthetic --timezone Asia/Shanghai \
  --collected-at 2026-12-11T00:00:00+08:00

.venv/bin/python -m unittest discover -t . -s research/firstparty/tests -v
```

Columns are `date,host,landing,referrer,medium,bot_status,count`. The output includes the input SHA-256, source description, timezone, original collection timestamp, export timestamp, observed counts by date, host, root/deep landing, recognizable engine and category, and limitations. The raw CSV remains in its original private location. The tool does not save raw records. Record the reporting period and source retention alongside the input.

`bot_status` accepts `verified_bot`, `declared_bot`, `screened_non_bot`, or `unknown`. `medium=organic` is an assertion by the data provider. A search referrer alone maps to `search_referral_unattributed`, because it may include paid traffic. Known paid media take precedence. An unverified crawler declaration remains separate. An organic provider classification with unknown bot screening is separate. The labels reflect the supplied data and do not establish source correctness, human identity or causal lift. `screened_non_bot` means only that the input provider applied its documented screening.

The importer has no browser, network, session stitching, raw log collection, IP address verification or click-to-session attribution. It cannot infer absent sessions or paid status. Never add unique visitor or IP totals across hosts and call them unique users. Uncertain channels and bots remain in the report.

## Integration sequence

1. Obtain one read-only owner export with daily session counts by host, first landing, source, medium, crawler filtering and time zone. Check whether these are true joint dimensions and whether paid versus organic can actually be distinguished. Never fabricate a joint table from separate reports.
2. Reconcile a complete day with the dashboard at matching scope. Check duplicate tags, shared analytics IDs, redirects, unknown referrers and paid campaign markers. Use a reporting delay and repeated exports to measure revisions.
3. Process data locally through the importer. Keep raw data and source permissions outside version control. Supply source, timestamp and timezone to the command. Unknown provenance lowers confidence.
4. For dailiba, obtain source-by-status and user-agent-by-status aggregates on a bounded interval from a permitted logging source. Protect IP and query strings. Inspect a few owner-controlled pages independently and compare edge/origin logs before proposing any fix. Do not weaken the protective limit without separate authorization.
5. For causal estimates, freeze a cohort of all affected hosts, record first external search entry and the intervention date. Compare before/after change against a concurrent, reasonably comparable control. Include sibling-host displacement. Report the uncertainty interval and total incremental sessions. No reliable control means descriptive trend only.

## Follow-up and effect calculation

The [51.LA follow-up](../field/FOLLOWUP.md) now supplies aggregate session labels. For E0, preserve the last 14 complete report dates while available, confirm the timezone, reconcile the owned inventory including inactive sites, and match day, host, landing path and engine against authorized search reports. Keep unmatched, paid and suspicious cohorts separate. The UI notice limits detail to 15 days. Run the offline join with `.venv/bin/python -m research.field.followup` from the project root. The grouped input lacks user-level identifiers and cannot be re-sessionized.

The [additional local-only classification](../field/owner/summary.json) closed part of step 4. The [seo2 route sample](../field/owner/seo2-routes-20261212T193658Z.json) lacks referrer fields. The [seo3 shared log](../field/owner/seo3-20261212T193215Z.json) carries referrer hints without reliable host/session attribution. The owner log classifier uses a simple list of agent strings, request types and campaign markers. Remaining records are unverified. Requests without referrers stay separate from confirmed direct sessions. Keep both samples separate from analytics.

For evaluation, assign independent groups to AI (A), rule (R) or deferred (D) before acting. Enter one row per assigned unit with screened, deduplicated first-entry counts for two complete equal windows. Include all eligible sibling hosts, failures and waits. Keep missing days unknown. The [offline calculator](lift.py) rejects incomplete blocks and incompatible counts. It reports changes relative to each concurrent comparator. It cannot validate causal assumptions or uncertainty. Use the [trial procedure](../docs/VALIDATION_PLAN.md) before making an efficacy claim.

```sh
.venv/bin/python -m research.firstparty.lift research/firstparty/fixtures/synthetic_blocks.csv
```

The example is synthetic. It should produce A−D of 60, R−D of 40 and A−R of 20 sessions over seven days. The actual values are unknown.
