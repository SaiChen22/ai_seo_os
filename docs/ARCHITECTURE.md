# Current application

One local Python process produces a review decision. [Run it](../README.md) from the checkout root. The project uses a flat package and a locked Python 3.14 environment. No database, remote site or agent service is required for replay.

## Implemented

| Boundary | Actual behavior |
|---|---|
| `seo_os.__main__ → cli.main → run` | Parse direction, staff hours, days, cash ceiling and input paths. Select one board, snapshot or reviewed query CSV. Fail on ambiguity or future evidence. Defer on inadequate resources or stale live data. |
| `paths`, `capture`, `public_http`, `demand` | Resolve repository assets independently of output location. Optional bounded public fetch checks robots and transport. Verify board bytes before parsing with Beautiful Soup. Screen terms and construct a minimal ID/title/category packet. |
| `configs/` and `gateway.Gateway.ask` | Resolve `tasks.strategy` to a configured model. Accept 2–5 typed options with known evidence IDs. Check recorded input and instruction hashes. Mock uses an injected answer. The official Copilot SDK has an explicit development gate. The compatible OpenAI client route is disabled by default. See [ADR 1](adr/0001-gateway.md). |
| `market` | Validate scoped exports, group categories, compute a top-signal comparator, apply resource, differentiation and feedback holds, then select at most one option. The heuristic score prioritizes research. |
| `sitegen` | Escape source fields, render the local template, audit the preview and keep release disabled. The CLI writes the decision, supporting records and a completion manifest for completed evaluation runs. Early waits and interrupted runs can lack a manifest. |
| `lift.estimate` and `market.contrast` | Read complete A/R/D blocks from an optional reviewed local feedback file. Wait seven days after close. Nonpositive contrasts can hold the tested format for 56 days from close. Positive contrasts require review. |

Use [the runbook](RUNBOOK.md) for exact interfaces. `--refresh` can contact a source independently of `--live-model`. An input budget never authorizes expenditure. CLI output directories are exclusive. Store outputs under ignored `artifacts/`.

## Partially implemented

- The only built-in direction mappings are TV and film. Other subjects require reviewed inputs. Archived labels establish historical attention. Demand, competitive gaps, source rights and mobile ranking remain unverified.
- Historical Copilot inference and current offline adapter tests cover a narrow path. Live compatible endpoints, pricing, concurrent limits and availability remain unverified.
- [Descriptive contrasts](adr/0003-measurement.md) rely on externally prepared sessions and assignments. The application cannot verify identity, contamination, causal lift, uncertainty or persistence. Feedback is explicit per run. No automatic policy upgrade occurs.

## Planned

The [roadmap](ROADMAP.md) gates measurement readiness, prospective comparisons and controlled policy changes. Publishing, autonomous budget allocation, portfolio attribution and learning from live traffic remain unimplemented.

## Separation

[Research](../research/README.md) calls the shared HTTP helpers. The estimator has a standalone diagnostic CLI and research tests. Product code has no dependency on research scripts or the isolated [synthetic lab](../experiments/greenfield/README.md). [ADR 2](adr/0002-greenfield.md) records the original design choice. [ADR 4](adr/0004-repository.md) maps the migration and private recovery paths.
