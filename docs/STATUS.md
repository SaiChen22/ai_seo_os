# Session handoff · 2026-12-12

- Milestone 2.5 complete. Stable local release marker `phase-2.5`. Phase 3 is paused.
- Branch `refactor/repository-structure`. Last stable commit `phase-2.5^{commit}` includes code from `4dc930e` and workflow from `bd802f7`. Local baseline `phase-2` at `be54666` on main. No remote.
- No active task. ENG-02 established the workflow and ENG-01 moved the application and archived assets. See [migration and recovery](adr/0004-repository.md).
- Verified locally with Python 3.14.6 and Node 24.18.0. The full suite passed 61 Python tests and 436 solver checks. A source-only export passed 54 Python tests and skipped seven private checks. Both recorded decisions, input packets, audits and HTML matched the prior outputs byte for byte. Five regenerated research outputs matched. The restored baseline passed 59 Python tests.
- Copilot runtime authentication and included-capacity preflight passed during this session. No new inference. Account status can change. Compatible provider coverage remains mocked. Synthetic stress results matched the stored run.
- Limits include private local archives, unverified demand and incremental sessions, historical-only replay, and absent live attribution. The existing runtime still holds configured terms during screening. Broad research exploration permission leaves that behavior unchanged.
- After explicit resumption start [OBS-01](BACKLOG.md) offline. Real baseline work awaits scoped authorized data. Publication and spend require separate approval.

## Reproduce

Run the [quick start and full checks](../README.md) from the root with fresh output paths. For a populated cache use `UV_CACHE_DIR="$PWD/.uv-cache" uv sync --locked --offline`. On the authorized workstation run `.venv/bin/python -m scripts.check_archive`. A clean source-only test uses `git archive HEAD` unpacked to a fresh directory with the cache variable pointing to the original absolute cache directory. Never copy private data into the source-only test.
