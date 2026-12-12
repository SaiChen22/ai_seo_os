# Architecture options | Where can the next unit of work grow traffic?

**Recommendation · Conditional on [measurement feasibility](DISCOVERY.md).** Run the first comparison with an owner export, a decision table and human execution. If that reveals a repeatable decision, automate one bounded choice in a single scheduled process. Keep the rule as the default until the challenger delivers more organic sessions within the same budget. No runtime, vendor or database is selected for installation.

The central object is a **decision at a point in time**. It connects the owner's intent, evidence available then, alternatives including waiting, policy choice, actual action, costs, delayed outcomes and the next policy version. A future reviewer should be able to reconstruct why a different action was rejected.

## Competing approaches

| Approach | Advantage | Failure mode and decision trigger |
|---|---|---|
| A. Owner exports, worksheet, fixed rules, human review | Cheapest way to test data joins and the existence of scarce choices. Works with manual-only consoles. | Human reconciliation becomes inconsistent. **Start here.** Keep it if there are few recurring decisions or no material AI disagreement. |
| B. One scheduled process, durable decision records, optional model call | Same inputs support replay, rules, a challenger and deferred evaluation. Bounded calls and explicit permissions. | Someone must implement recovery and versioning. **Preferred next** after repeated manual cycles show avoidable work or reproducibility errors. Stay with A if automation costs more than the work. |
| C. Fixed keyword → content → publish pipeline | Simple throughput accounting for a proven, homogeneous production task. | Cannot choose to repair measurement, stop or change direction without extra policy. Defer until a specific intervention repeatedly pays and execution is the constraint. |
| D. Autonomous specialists with shared tools and planning | Independent work can proceed concurrently across disjoint domains. | More model calls, competing writes and confounded attribution. Consider only if independent work queues dominate delays and a controlled comparison beats B on time, cost and safety. |
| E. Online bandit or reinforcement learning | Could allocate repeated decisions as rewards accumulate. | Delayed, censored outcomes and overlapping pages complicate reward attribution. Revisit after stable reward definitions, logged assignment probabilities, sufficient independent repeats and a persistent control. |

**I.** B is a control loop. A wake-up may evaluate an old experiment, repair a data gap, request one observation, propose an edit or do nothing. Keyword mining, content generation and site building compete for resources only after each has a measurable outcome and a safe execution path. A new domain or site rebuild is a separate investment decision with long exposure and weak reversibility.

## State sufficient for one decision

Keep a dated table of observations and a second table of decisions with linked follow-ups. Start with ordinary files and a single owner. Keep both records under the same transaction boundary when automated.

| View | Minimum information and uncertainty |
|---|---|
| Traffic and market | Owner, metric version, geography, engine/surface, device, query intent, season, baseline traffic, capacity, budget and deadline. Separate branded, non-branded and unclassified demand where observed. |
| Owned inventory | Analytics application, host, exact URL, root or deep entry, redirect chain, stable entity, content fingerprint, version interval, template, linked neighbors, eligible group, release and incident history. Keep raw identity separate from a versioned normalization rule. A URL changing its subject breaks continuity. |
| Competition | Dated permitted sample, query class, location/device if known, competing domains, answer formats, ads and what need is served. Track entrants and exits across repeated samples. Unknown market share stays unknown. |
| Engine and audience | Separate evidence for discovery signals, verified fetch, reported index scope, impression, click, first external landing and filtered session. Keep IP, visitor and pageview counts at their reported scope. Store the provider's metric definition. Allow several signals to be missing or contradictory. |
| Provenance for every observation | Source reference and digest, coverage denominator, unit, event interval, timezone, first available time, extraction time, revision, permission, confidence basis and freshness limit. Mark observed zero, missing, censored, stale and inapplicable separately. |
| Decision and follow-up | Frozen eligible set and rejected reasons, as-of snapshot, policy/model/prompt versions, predicted range, alternative and falsifier, spend reservation, assignment and probability, approval, exact diff, receipt, exposure check, evaluation date, outcomes and corrections. |

**Example.** A keyword disappears from a top list on Tuesday. Record censoring. A Friday export revises Monday clicks. Keep both versions. Tuesday's replay sees only what was available on Tuesday. Friday's evaluation may supersede an earlier finding. Never join site-level indexing to each page as an affirmative label.

## How opportunities compete

1. **Find a constraint.** Compare a site with its own matched historical periods and peer templates. Also sample unserved customer jobs using permitted customer questions and competing result formats. A deterministic anomaly scan can miss an entirely new need. Reserve a bounded research slot for that blind spot when authorized.
2. **Name a mechanism.** Each candidate states the affected group, observed gap, rival explanation, smallest intervention, expected outcome and horizon, negative evidence, dependencies, resource use and reversal limits. Include alternatives to buy information, wait, or escalate an incident.
3. **Estimate additional traffic.** Estimate the range of incremental organic sessions versus waiting over a common horizon. Use comparable controlled evidence where available. For an exposure-rich page, model impressions × assumed absolute CTR change × observed landing sessions per matching click. Check if the data sources have compatible scope. A peer gap gives headroom only. For a traffic loss from a failed landing, estimate recoverable sessions using a stable pre-incident window and unaffected peers. For unobserved demand, sample it first. Keep costs in CNY and time in minutes.
4. **Allocate.** Compare feasible bundles under cash, time, risk and site limits. Maximize the expected total increase after displacement across all owned hosts. Include AI, observation and recovery costs in the caps. Break ties by lower cost and lower downside. If plausible assumptions change the winner, gather the cheapest evidence that could change the decision or defer. Keep one shared portfolio view even when separate applications track each host.

**Illustrative arithmetic, no measured rates.** Two changes compete for one slot under a CNY 100 cap. A root page with 20,000 impressions, a hypothetical 0.5 percentage point CTR improvement and 0.8 matching sessions per click could add 80 sessions. If sister sites lose 50, the portfolio gains 30. An independent deep page adding 45 at the same cost wins. If displacement is below 35, the root page wins. Measure overlapping demand before expanding. Validate the scenario against a concurrent control.

## Decision rights and recovery

| Owner | Authority |
|---|---|
| Human | Define the traffic target, rights, expenditure and acceptable harm. Review uncertain claims and exact public changes, including recovery scope. Approve expansion or a new class of action. |
| Deterministic code | Check evidence, freshness, permissions, exclusions, conflicts, budget, assignment, arithmetic and timing. Execute only the approved diff through a constrained adapter, verify state and compute the predeclared decision. |
| Model | Infer likely intent from redacted evidence, identify contradictions, suggest a missing observation and choose among the same approved options as the rule. Return candidate ID or wait, supporting evidence IDs, mechanism, counterargument and failure prediction. No credentials or direct writes. |

**Proposed operation.** On each wake-up reconcile prior effects and safety first, evaluate mature decisions, then consider new work. Wake on fresh data, a due date, an incident or owner changes. Persist the next check and release the worker during delays. A missing source creates one bounded recovery task. Repeated failure suspends that scope. No model call is needed while waiting.

- Before acting, reserve cash, review minutes and quota against the same decision ID. Enforce per-run and period caps, including retries, and a kill switch. Reject unsupported evidence references, adversarial instructions from retrieved pages, out-of-scope targets and stale approvals. Invalid model output becomes a recorded abstention in the trial.
- Bind approval to site, version, diff digest, maximum cost, expiry and reversal. Store the prior version, then record pending intent before the effect. A human may perform the write and supply the receipt. On timeout, inspect actual state before any retry. Unknown state blocks further writes. Verify served content, including cache variants, separately from acceptance.
- Stop on incorrect content, delivery faults or exhausted limits. Restore the prior version only within approved recovery authority and if the current version still matches the applied diff. Otherwise escalate. Recheck the served result. External caches, lost visits and engine responses may persist. Keep the original assignment and costs even after reversal.

## Learning without self-confirmation

**Proposal.** Store a scoped claim with population, conditions, comparison, metric, effect interval, costs, observation horizon, source decisions, contrary results, expiry, owner and policy version. Distinguish a diagnostic observation, a tested local effect and a transferable recommendation.

A first mature result may change which hypothesis is retested in the same context. It cannot promote a global default. A null or harmful result remains retrievable. A corrected source, changed template, new reporting definition or expired review date suspends dependent claims and queues re-evaluation. Append a replacement with a reason. Apply approved retention and deletion rules to underlying data. Give the model only applicable claims and their counterevidence. Freeze updates inside an experiment and test the next version on fresh groups.

**Exploration rule.** When evidence is weak, spend only a separately capped learning allowance on reversible comparisons with decision value. Randomize within eligible groups, log probabilities and leave a deferred control. With no allowance, exploit validated choices inside scope or wait. Reopen exploration after drift only if the owner’s loss limit still holds.

## What to reuse and what to postpone

| Decision | Evidence and reversal condition |
|---|---|
| Merge goal management, dynamic planning, opportunity scoring and strategic reasoning into one recorded decision. Keep the world model as the views above. | Split only when separate owners or load require it. Add a graph store only if repeated measured relationship queries defeat the simple representation. |
| Keep governance, experiment assignment and economics explicit from day one. Represent capabilities as a short allowlist with scope, input, price ceiling, effect, approval, verifier and undo support. | Add discovery or a registry when multiple independent adapters actually need negotiation. A tool description cannot grant authority. |
| Reuse the [Agent Skills format](https://agentskills.io/specification) for a reviewed diagnostic checklist or blind adjudication rubric once it repeats. Defer the [Baidu inclusion Skill](https://ziyuan.baidu.com/wiki/3570). | A checklist can be evaluated against past failures. The vendor Skill has a narrow resource scope and submission effects. Inspect provenance, permissions and version before any trial. |
| Use a permitted export first. Consider [Qianfan search](https://cloud.baidu.com/doc/qianfan-api/s/wmwbk70bv) for sampled research only. Defer [MCP tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) until multiple clients need the same read capability. | Compare coverage, cost and review time against manual samples. Tool annotations are [hints](https://blog.modelcontextprotocol.io/posts/2026-03-16-tool-annotations/). Enforce access outside the model. Avoid general browser or shell access for the planner. |
| If B needs atomic local state, evaluate [SQLite](https://www.sqlite.org/whentouse.html). Defer a server database, vector index, queues and dedicated agent services. | A single writer fits the proposed workload. Revisit on measured write contention, distributed ownership or tested retrieval failures. |
| Defer [LangGraph](https://docs.langchain.com/oss/python/langgraph/interrupts) and comparable orchestration frameworks. | Durable interruptions may help with many branching approvals. Resumed nodes can repeat work. Require a crash-recovery comparison against a simple due-date table before adoption. |

Only the evidence contract, decision rights, cost accounting and [test design](VALIDATION_PLAN.md) need agreement now. A model provider, deployment region, scheduler and storage engine remain open until permissions and workload are known.
