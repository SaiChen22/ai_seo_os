# ADR 4 · Separate executable source, reproducible examples and private evidence

Accepted 2026-12-12. The starting main branch had no commits, no remote and 508 non-environment files in the reviewed inventory. Separate test discovery paths, script-relative imports, two root meanings for product code and ignored runtime state made a fresh checkout unreliable. The original seed expansion instruction and runtime screening differ in scope. Preserve both pending explicit policy review.

Use one flat application package invoked from the repository root. A packaged src layout would need an installation step and distribution rules for external assets. Reconsider it for a second consumer or wheel deployment. Retaining multiple script roots would preserve import ambiguity. Keep one HTTP implementation and one estimator. Preserve the simulation's synthetic decision model independently because it uses different outcomes.

## Migration map

| Previous location | Current location and role |
|---|---|
| `product/live/main.py`, business modules and layout | `seo_os/` with `__main__.py` and `cli.py` as the application entry path |
| `field/collect.py` and `firstparty/lift.py` | `seo_os/public_http.py` and `seo_os/lift.py`. Cohort collection stays in `research/field/collect.py`. |
| `product/live/tests/` and input settings | `tests/` and `configs/`. Reviewed board bytes and reduced model records live in `fixtures/`. |
| `product/live/requirements.txt`, virtual environment and runtime | `pyproject.toml` with `uv.lock`. Root environment and runtime are ignored. The old freeze remains in the tag. |
| `product/live/smoke.py` and `reuse_check.py` | `scripts/copilot_smoke.py` requires explicit live opt-in. `research/reuse_check.py` handles the separate upstream study. |
| `product/` excluding live and runs | `experiments/greenfield/` including examples, local model, JS solver and tests |
| `field/`, `firstparty/`, `history/`, `market/`, original docs and experiment proposals | `research/` retaining sibling relationships and original evidence path bases. Archive scripts with external effects now run only when invoked. |
| `product/live/README.md` and `ADR.md` | [Runbook](../RUNBOOK.md) and [gateway ADR](0001-gateway.md) |
| `product/live/evidence/`, `product/live/runs/` and `product/runs/` | Local `artifacts/evidence/`, `artifacts/runs/` and `artifacts/greenfield/` respectively. Historical manifests refer to their original code versions. |
| Local research data | Original subpaths under `research/`. Use `research/` for paths beginning with `history/` or `field/`, and the study directory for field-relative paths. |

## Recovery

The local annotated tag `phase-2` preserves 73 reviewed source and documentation files. Raw captures, owner aggregates and prior run outputs stay outside Git. The original workstation also holds `.private/pre-migration/` with all 508 original files, a separate SHA-256 inventory `.private/pre-migration.json` and `.private/phase-2-overlay/` with 435 excluded inputs. These copies share a disk and do not provide disaster recovery. Keep private backups under owner control. The baseline ignore file differs from the original by design.

To inspect and test the old version without disturbing the active branch, start at the repository root after creating the current locked environment. Use a fresh private directory. Never commit the overlay.

```sh
git diff --stat phase-2 HEAD
target=$(mktemp -d "$PWD/.private/recovery.XXXXXX")
git archive phase-2 | tar -xf - -C "$target"
cp -R .private/phase-2-overlay/. "$target/"
python_bin="$PWD/.venv/bin/python"
(
  cd "$target" || exit 1
  for suite in field history firstparty/tests product/tests product/live/tests; do
    "$python_bin" -m unittest discover -s "$suite" || exit 1
  done
  cat product/packing.js product/tests/packing.js | node
)
```

A checkout without the overlay can run the current recorded examples. The old tag alone cannot replay the excluded inputs. Verify current private results with `.venv/bin/python -m scripts.check_archive`. Never change the archived originals to make a regression pass.
