# Phase 2 · Evidence to reviewable SEO assets

[Gateway decision](ADR.md) · [Held seeds](seeds.json) · [TV comparison](runs/tv-final/preview/index.html) · [Film guide](runs/film-final/preview/index.html) · [Original film model response](runs/film-live/model.json)

## Reproduce without network access

The project-local virtual environment is installed in this workspace. Use fresh output names. Existing runs are retained.

```sh
cd product/live
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python main.py --direction '中国大陆移动端电视剧题材选择与无剧透比较' --hours 6 --days 14 --out runs/check-tv
.venv/bin/python main.py --direction '中国大陆手机端电影题材筛选与无剧透选片' --registry film-replay.json --hours 6 --days 14 --out runs/check-film
```

Replay checks the exact input and instruction fingerprints and uses the captured decision time. These are real prior model responses, not new calls. No refresh is implied. The new rules are retrospective and have not been independently evaluated. The earlier product simulation remains isolated. The new adapters reuse field/collect.py and firstparty/lift.py within this repository.

To rebuild the environment use Python 3.14, uv and the pinned [requirements](requirements.txt). Download the official runtime only for authorized SDK tests.

```sh
uv venv --python 3.14 .venv
uv pip install -r requirements.txt
COPILOT_CLI_EXTRACT_DIR="$PWD/.copilot-runtime" .venv/bin/python -m copilot download-runtime
.venv/bin/python account.py
```

## Live testing and permissions

Only run under an authorized account with included capacity. The following example refreshes one permitted board and sends its screened titles and categories plus the direction for one development prompt. Real calls consume allowance. No paid overage, submissions or deployment. Use only public, non-sensitive inputs.

```sh
.venv/bin/python main.py --direction '中国大陆移动端电视剧题材选择与无剧透比较' --refresh --hours 6 --days 14 --out runs/new-review --registry registry.json --live-model
```

Without refresh the source is a stored snapshot. A live board beyond the one-day freshness limit or a query extract beyond eight days is deferred. Hours, build days, thresholds and scores are proposed assumptions. No monetary spend is authorized by an input budget. One request per run, timeouts and an entitlement check protect the development path. A call can contain multiple model turns. The compatible route is disabled. To switch after separate approval, configure its model, HTTPS or loopback base URL, environment variable name, billing value externally_capped and the actual positive upstream hard ceiling external_hard_cap_cny within the approved cash limit. Point tasks.strategy at that route. The operator must enforce the cap upstream. No financial guarantee follows from local configuration. Keep secrets out of files. Treat input exports, runs and SDK caches as private.

## What is measured

- **Fact.** Two public board samples provided 20 entity labels and heat displays. [Baidu's rules](https://top.baidu.com/board?page=rule&tab=homepage) describe a composite signal. Both robots checks returned 404. Only visible metadata was parsed. No videos, posters, synopses or access links were rendered. [Public alternative answers](evidence/competition.json) corroborate some entity coverage. Their relative position, demand for the proposed long tails and mobile competition remain unknown. Prior [mobile access rules](../../field/evidence/) excluded automated search-result collection.
- **Inference.** A comparison may provide a reason to visit if it distinguishes choices. AI suggested a film comparison where both observed categories were identical. The [original run](runs/film-live/decision.json) accepted it. A subsequent gate rejects that comparison and [prefers a guide](runs/film-final/decision.json). TV retained a comparison despite the model labelling it a directory. The tests check the changed behavior. No traffic conclusion follows.
- **Hypothesis.** Compare a metadata filter against a static, verified list and a deferred group on independently assigned topics. The baseline highest signal ID is a research comparator only. Neither strategy has shipped.
- **Unknown.** Absolute search volume, newness, expected visits, cost per added session, time to first traffic and persistence need new observations. A high rank on a board is not an organic ranking. The heuristic multiplies assumed intent fit plus capped adjacent evidence by exact-term support and usable time, then divides by staff hours. Only the top eligible local preview is built. A live decision remains on hold. Source-alignment checks do not establish rights, accuracy outside the source, browser behavior or mobile search performance.

## New business direction and feedback

TV and film use built-in source selection. For a different subject supply a scoped authorized CSV with --queries, matching [this header](export-header.csv). Use two adjacent complete seven-day periods in one timezone, one engine, one property and one device segment. Include current impressions and clicks, previous impressions, observation timestamp with UTC offset, last complete date, permission approved_for_model and coverage complete. At least two unique, manually screened public questions are required. Never include visitor data, secrets or private search terms. Counts stay local. Only the query and category are provided to the model. Reviewed keywords may appear in the local HTML. A change in property impressions can reflect visibility shifts. Board adapters do not provide market volume. Risk screening is preliminary and cannot replace legal review.

For later authorized experiments use --feedback with a JSON record containing direction, format, closed (timestamp with offset), assignment_reviewed true, contaminated false and csv (relative file). The matched CSV fields are block, unit, arm, days_per_period, before, after, metric, coverage. Use one unique unit per A, R and D per block and equal windows. Metric must be screened_organic_sessions and coverage complete. Assign whole overlapping topics across authorized sites and remove internal transfers. Delay readout seven days. A nonpositive descriptive difference versus either rule or delay holds the tested format for review until expiry. A positive result requires independent review before any increase. No auto-promotion. [Monitoring plan](runs/tv-final/monitor.json) covers production prerequisites. Real traffic is absent.

## Audit

Retain raw public snapshots, timestamps, hashes, selected metadata, candidate IDs, model output, decision, regression tests and blocked cases. [Initial SDK attempt](runs/live-tv/model.json) failed before inference because the tool decorator was misconfigured. [Corrected call](runs/live-tv-2/model.json) succeeded. The incomplete tv-preview run failed during output formatting and was superseded by tv-final. Only completed previews with an audit and manifest should be reviewed. Open the HTML locally. It is deliberately noindex with a blocked robots file and an invalid canonical placeholder. Do not deploy these artifacts.
