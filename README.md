# SEO OS

Local decision and preview application. Start with the [vision](docs/VISION.md), [current handoff](docs/STATUS.md), [backlog](docs/BACKLOG.md) and [architecture](docs/ARCHITECTURE.md). See the [roadmap](docs/ROADMAP.md) for milestone gates and [migration record](docs/adr/0004-repository.md) for layout and recovery.

## Quick start

Run from the checkout root with CPython 3.14 and uv. The tested versions were Python 3.14.6, uv 0.12.19 and Node 24.18.0. Node is only needed for the JavaScript checks. Installation needs a populated cache or access to the Python package index. No SDK runtime, account, application secrets or private research archive is required for replay.

```sh
UV_CACHE_DIR="$PWD/.uv-cache" uv sync --locked
.venv/bin/python -m seo_os --help
.venv/bin/python -m seo_os --direction '中国大陆移动端电视剧题材选择与无剧透比较' --hours 6 --days 14 --out artifacts/runs/check-tv
.venv/bin/python -m seo_os --direction '中国大陆手机端电影题材筛选与无剧透选片' --registry configs/film-replay.json --hours 6 --days 14 --out artifacts/runs/check-film
```

Use a fresh output name each time. Expect `preview only`, with a comparison for TV and a guide for film. Inspect `decision.json`, `audit.json`, `preview/index.html` and `manifest.json` in each new run. Previews are deliberately unsuitable for deployment. The [runbook](docs/RUNBOOK.md) covers optional providers, data and permissions.

## Regression checks

```sh
.venv/bin/python -m unittest discover
cat experiments/greenfield/packing.js experiments/greenfield/tests/packing.js | node
.venv/bin/python -m experiments.greenfield.run --out artifacts/greenfield/check
.venv/bin/python -m experiments.greenfield.stress
```

All commands above use recorded or synthetic inputs after setup. Seven historical checks require local archives and skip in a source-only checkout. On the original authorized workstation also run `.venv/bin/python -m scripts.check_archive`. See [research](research/README.md) and [simulation](experiments/greenfield/README.md) for provenance. Keep the checkout private.
