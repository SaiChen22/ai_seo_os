# AI SEO OS

An AI-native autonomous SEO system in early exploration. The [vision](docs/VISION.md) is defined. Product architecture, technology choices and development order remain open. There is no runnable SEO application.

- [Status](docs/STATUS.md) · [Architecture](docs/ARCHITECTURE.md) · [Open directions](docs/ROADMAP.md) · [Backlog](docs/BACKLOG.md)
- [Historical research](research/README.md) provides reference material. Some checks require private local evidence.
- [Copilot SDK check](scripts/copilot_smoke.py) isolates a previously demonstrated integration. It has no SEO inputs. Its default invocation starts no client. Live use requires separate authorization, an existing runtime and an eligible signed-in account.
- [Project skills](.agents/README.md) are optional development tools.

## Offline checks

With Python 3.14, uv and a populated local dependency cache, run from the repository root.

```sh
UV_CACHE_DIR="$PWD/.uv-cache" uv sync --locked --offline
.venv/bin/python scripts/copilot_smoke.py
.venv/bin/python -m unittest discover
```

The Python environment supports verification only. Research tests can also run independently with `python3 -m unittest discover -s research -t .`.
