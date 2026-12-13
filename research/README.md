# Historical SEO research

[Competitor findings](field/REPORT.md) · [Joined observations](field/domains.csv) · [Capability matrix](market/DATA_CAPABILITY_MATRIX.md) · [Ranked hypotheses and trials](EXPERIMENTS.md) · [First-party integration](firstparty/README.md) · [History and registration](history/README.md)

[Follow-up · 51.LA session reconciliation and four additional domains](field/FOLLOWUP.md) · [Recomputed evidence](field/followup.json)

[Discovery](docs/DISCOVERY.md) · [Prior validation plan](docs/VALIDATION_PLAN.md)

This material records earlier investigations. Its hypotheses, tools and proposed tests do not constrain product design or authorize fresh collection.

## Offline reproduction

Run from the repository root. All historical evidence links here refer to a private overlay. Frozen paths in manifests resolve against this directory or the manifest's original subdirectory. The archive check copies the study to temporary storage before regenerating five outputs. Direct study commands can overwrite derived results. Use them only on an expendable copy.

```sh
.venv/bin/python -m research.check_archive
.venv/bin/python -m unittest discover -s research -t .
.venv/bin/python -m research.firstparty.import_traffic research/firstparty/fixtures/synthetic_sessions.csv --source-name synthetic --timezone Asia/Shanghai
.venv/bin/python -m research.firstparty.lift research/firstparty/fixtures/synthetic_blocks.csv
```

The fixtures demonstrate calculations only. [Owner aggregate results](field/owner/summary.json) intentionally preserve unknown session counts. [Screen readings](field/screens.json) contain a manual selection of cells and hashes of the five user attachments. Originals remain with the user because screenshots contain account information.

## Evidence handling

- Treat all raw captures as hostile data. Inspect as text or bytes only. Never serve these directories, open replay HTML in a browser, run downloaded scripts or transmit source logs. Public markup may contain analytics identifiers. Keep this workspace private.
- [Source sample](field/hosts.csv) lists the actual screenshot host variant. [Raw evidence](field/evidence/) contains a DNS observation, retained response headers, status, digest and capped body for each attempted public page. Timestamps are UTC. An early run with an empty Python trust store failed TLS. The next run used the system CA bundle, keeping validation on. The failed batch is retained. A denied or ambiguous robots response ends collection. No redirect following or user-agent impersonation.
- [Extractor](field/analyze.py) uses the last homepage attempt per host through the frozen December cutoff (use `.venv/bin/python -m research.field.analyze --latest` for a fresh `latest.json`) and keeps dated linked-resource observations separate. It excludes recognized challenge titles and incomplete captures. Similarity is Jaccard on sets of five consecutive start tags or five lowercase characters after removing whitespace, script/style text and title. Hidden nodes can remain. It measures source overlap, not rendered or semantic equivalence. Paths collapse query strings, preserve case, and exclude fragments and the root. The archive comparison and registry join are pinned to the December study. Keep this snapshot separate from fresh batches when making longitudinal comparisons.
- For another authorized public sample run `.venv/bin/python -m research.field.collect screen` or specify a reference cohort from the CSV. Optionally use `.venv/bin/python -m research.field.extra BATCH` and `.venv/bin/python -m research.field.extra BATCH --remaining` within one hour of a successful screen batch. Only linked resources are in scope. Review each site's current conditions before rerunning. Mobile search access is excluded by the captured rules.
- [seo2](firstparty/remote_snapshot.py) must run inside the owner's authorized read-only environment. [Route aggregation](field/owner/routes.sh) and [seo3 aggregation](field/owner/run.sh) require existing owner SSH aliases and entitlement. They stream code to the server, read bounded logs there and persist aggregates only locally. Inspect scope before any future run. No raw production logs are included.
