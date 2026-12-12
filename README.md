# Phase 2

[Current workflow and evidence](product/live/README.md) · [Gateway decision](product/live/ADR.md) · [Review preview](product/live/runs/tv-final/preview/index.html)

# Greenfield product

[Independent local prototype and replay](product/README.md) · [Design alternatives and decision](product/DESIGN.md)

The original field research below is retained as reference material. Phase 2 selectively reuses the bounded public collector and matched-block estimator.

---

# SEO field research · Phase 1

[Competitor findings](field/REPORT.md) · [Joined observations](field/domains.csv) · [Capability matrix](market/DATA_CAPABILITY_MATRIX.md) · [Ranked hypotheses and trials](EXPERIMENTS.md) · [First-party integration](firstparty/README.md) · [History and registration](history/README.md)

[Follow-up · 51.LA session reconciliation and four additional domains](field/FOLLOWUP.md) · [Recomputed evidence](field/followup.json)

## Offline reproduction

Run from this directory with Python 3.11+ and the standard library. Tested with Python 3.14.6. No installation, login, external call or production operation is needed for this block.

```sh
python3 field/analyze.py
python3 history/compare_snapshots.py
python3 field/summarize.py
python3 field/followup.py
python3 firstparty/import_traffic.py firstparty/fixtures/synthetic_sessions.csv --source-name synthetic --timezone Asia/Shanghai
python3 firstparty/lift.py firstparty/fixtures/synthetic_blocks.csv
python3 -m unittest discover -s field -v
python3 -m unittest discover -s history -v
python3 -m unittest discover -s firstparty/tests -v
```

The fixtures demonstrate calculations only. [Owner aggregate results](field/owner/summary.json) intentionally preserve unknown session counts. [Screen readings](field/screens.json) contain a manual selection of cells and hashes of the five user attachments. Originals remain with the user because screenshots contain account information.

## Evidence handling

- Treat all raw captures as hostile data. Inspect as text or bytes only. Never serve these directories, open replay HTML in a browser, run downloaded scripts or transmit source logs. Public markup may contain analytics identifiers. Keep this workspace private.
- [Source sample](field/hosts.csv) lists the actual screenshot host variant. [Raw evidence](field/evidence/) contains a DNS observation, retained response headers, status, digest and capped body for each attempted public page. Timestamps are UTC. An early run with an empty Python trust store failed TLS. The next run used the system CA bundle, keeping validation on. The failed batch is retained. A denied or ambiguous robots response ends collection. No redirect following or user-agent impersonation.
- [Extractor](field/analyze.py) uses the last homepage attempt per host through the frozen December cutoff (use `python3 field/analyze.py --latest` for a fresh `latest.json`) and keeps dated linked-resource observations separate. It excludes recognized challenge titles and incomplete captures. Similarity is Jaccard on sets of five consecutive start tags or five lowercase characters after removing whitespace, script/style text and title. Hidden nodes can remain. It measures source overlap, not rendered or semantic equivalence. Paths collapse query strings, preserve case, and exclude fragments and the root. The archive comparison and registry join are pinned to the December study. Keep this snapshot separate from fresh batches when making longitudinal comparisons.
- For another authorized public sample run `python3 field/collect.py screen` or specify a reference cohort from the CSV. Optionally use `python3 field/extra.py BATCH` and `python3 field/extra.py BATCH --remaining` within one hour of a successful screen batch. Only linked resources are in scope. Review each site's current conditions before rerunning. Mobile search access is excluded by the captured rules.
- [seo2](firstparty/remote_snapshot.py) must run inside the owner's authorized read-only environment. [Route aggregation](field/owner/routes.sh) and [seo3 aggregation](field/owner/run.sh) require existing owner SSH aliases and entitlement. They stream code to the server, read bounded logs there and persist aggregates only locally. Inspect scope before any future run. No raw production logs are included.
