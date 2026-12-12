# Local search investment lab

[Architecture choice and evidence](DESIGN.md) · [Cold-start replay](runs/cold-start/summary.json) · [Displacement replay](runs/displacement/summary.json) · [Stress cases](runs/stress.json) · [Open an offline calculator](runs/displacement/adaptive-032-0.html)

All opportunities, prices, hours, examples, cartons, outcome counts and forecasts are **synthetic**. Packing is an arbitrary low-risk test of whether a repeated search task benefits from computation. There is no claim about demand in this market. This directory runs on its own. It never imports research data, contacts a model or search service, installs anything, or publishes. Real incremental sessions remain null.

## Reproduce

From the repository root, use Python 3.11+ and a fresh output directory. The JavaScript solver checks optionally use an existing Node runtime. The generated HTML runs locally without a server.

```sh
python3 product/run.py --packet-day 0
python3 product/run.py --out product/runs/my-run
python3 product/run.py --world product/runs/cold-start/outcomes.json --out product/runs/my-cold-run
python3 product/run.py --model-output product/examples/interpretation.json --out product/runs/my-replay
python3 product/stress.py
python3 -m unittest discover -s product/tests -v
cat product/packing.js product/tests/packing.js | node
```

A run contains exact input copies, dated decisions, excluded alternatives, selected local artifacts, settled and pending observations, learned evidence references, a review queue, comparisons and SHA-256 hashes. Creation is exclusive. A partial run without a manifest is invalid. The manifest detects accidental changes when compared to a trusted copy. It supplies no signature or access control. Roll back locally by selecting the prior complete directory and matching code version. Recompute corrected outcomes into a new directory. Never mix decisions from separate simulations.

## What actually runs

- **Inputs.** A structured owner brief with a Chinese direction, allowed local scope, horizon, costs and dated opportunities. Raw demand discovery and estimating the fraction of inadequate answers are upstream research questions. Here the inputs are invented counts and percentages. A case belongs to a substitution group across all hosts. Its field `available` gates observation. The demo expects independent one-shot trial cells. New independent cohorts can share an operation type.
- **Interpretation.** The default model retrieves the closest of 12 synthetic Chinese questions by character bigram cosine. Weak or ambiguous matches abstain. It learns no general language understanding. The optional alternate file is an assistant-authored example of structured model output. For a replacement model, expose only each day's packet, collect evidence-bound proposals, then provide the merged responses with `--model-output`. Only three approved operations are accepted. Text cannot set budgets, emit executable code or select a destination. Schema checks do not validate factual truth. The prototype requires the operator to structure the brief. It has no autonomous general-purpose LLM, live search feed or publishing adapter.
- **Decision.** All policies use the same feasible local actions, daily opportunities, per-round and total budgets. Exposure is demand × gap fraction × remaining usable fraction of a 14-day window. Opportunity expiry and delivery lag reduce it. The rule ranks by exposure at a constant capture fraction, naturally favoring a fast table. The frozen model uses operation-specific assumed capture fractions. The adaptive model updates those priors with a clipped mean of net sessions per unit exposure, using two prior observations for shrinkage. These are ranking heuristics. None is a calibrated forecast. Exhaustive enumeration selects the maximum score under cash and labor limits, one choice per group, including waiting. This is a per-round optimizer with an externally specified cap. It does not solve the full horizon. No online exploration is justified by this simulation.
- **Action.** The executor renders a table, a right-angle fit checker or a smallest-volume selector. The examples use fictional internal dimensions, a noindex directive and no tracker. The solver is tested against independent enumeration of all six orientations. It assumes a single rectangular object including padding. It makes no shipping guarantee.
- **Feedback.** Each policy sees only the realized action after two weeks plus reporting lag. The simulator holds invented outcomes for alternatives so different policies can be replayed. Within each seven-day bin, estimated contrast = target change + other affected portfolio change − matched independent control change. The pre-period has the same bin lengths. One control represents the combined treated scope. This arithmetic assumes matched common trends and no cross-cell spillovers. It supplies no causal proof or uncertainty estimate. A wait has zero treatment effect by construction. Missing, future or confounded selected outcomes keep the final total unknown. A measured zero counts.
- **Learning.** Only active evidence for the same operation and action updates the next adaptive score. Two distinct groups with negative net or second-week effects suspend that pairing while evidence is active. After 45 days evidence expires. A repeated loss emits a predefined rival capability for offline review. This is a diagnostic trigger, not automatic invention or deployment. The learner starts afresh per replay. On disk history permits explicit replay, no cross-run inheritance. A later reversal shows why expiry and independent review matter.

## What the counterexamples establish

In the displacement fixture the first checker gains 25 target entries. Siblings change by −20 and the control grows by 10, leaving −5. A second −5 changes the day-32 choice to a minimum-volume selector on another task. The adaptive replay uses 22 hours and CNY 70 of simulated resources, under equal ceilings of 24 hours and CNY 90. Actual policy spending differs. Compare by equal opportunity budget, with unused resources retained. The four rounds are a 62-day decision horizon plus two reporting days. Outcome windows cover 14 days per trial, with no model of traffic outside those windows. Early and tail fields aggregate relative trial weeks. They do not measure long-run persistence.

| Synthetic world | Rule | Frozen | Adaptive | Interpretation |
|---|---:|---:|---:|---|
| No prior sites or spillover | 49 | 110 | 110 | Learning adds zero in this fixture |
| Displacement | 28 | 12 | 40 | Visible target gains can conceal losses |
| Common matched shock | 28 | 12 | 40 | A shared additive change cancels |
| Late reversal | 28 | 90 | 40 | Stopping early misses a recovery |
| Strong static answers | 110 | 12 | 40 | A simple rule can dominate |
| Late reporting | unknown | unknown | unknown | No fabricated zero |
| Insufficient hours | 0 | 0 | 0 | No action taken |

The values are sums of simulated matched contrasts. Their distribution was chosen to test behavior. Do not average the scenarios, claim a win rate or infer lift.

## First real experiment and acceptance criteria

**No spending or release is authorized.** The following thresholds are proposals to register before seeing outcomes.

1. **Choose a task, without assuming a site.** Obtain a direction, mainland target audience, excluded topics, deadline, maximum labor and cash. Request one permitted mainland search-demand sample with collection date, device, geography, source and limitations. Confirm the task independently through a second source such as an authorized query sample or observed user questions. Review current mobile answers lawfully, including cases resolved without a visit. Reject if demand or a material answer gap cannot be demonstrated. For a changing source, date both availability and effective time. Never equate a trend score to searches.
2. **Establish feasibility.** Require licensed source facts, verified examples, an owner-authorized new or existing publication surface, an accountable reviewer and a reversible release path. Include hosting, validation, inference, discovery, maintenance and retirement in the same cap. Test two competing artifacts locally against independently specified boundary cases. Proposed gate is all required cases correct, no unsupported claims and no deceptive or device-dependent substitution. A one-site cold start can establish feasibility, not strategy superiority.
3. **Make visits countable.** Secure an authorized session source with first external landing, channel, device, day, coverage and a way to reconcile cross-host hops at source. Count one screened human organic entry per session. Separate paid markers, crawlers, internal tests, duplicates, direct, external and unknown sources. Document consent, retention, timezone and deletion limits. Aggregate before export. Compare independently with search clicks at compatible scope. Keep those units separate. Report a strict series and sensitivity including unresolved visits. Stop inference if discrepancies could reverse the decision.
4. **Design a fair trial.** Group overlapping queries and substitutable surfaces together. Block independent groups by pre-launch demand, age and geography/device mix. Randomly assign entire groups to deferred action, a frozen conventional rule, or the challenger with the same rights, delivery team and resource ceilings. A stronger baseline uses observed opportunity × feasible reach after delivery per constrained hour, with a verified static answer and the option to defer. Record assignment probability, seed, evidence cutoff and version before exposure. Never vary content by bot or visitor. Evaluate all assignments, including failures. If data are sparse, first run two arms for product feasibility and postpone policy claims.
5. **Fix endpoints and power.** Proposed horizon 56 days from assignment, report day 7/14 onset descriptively, final 14-day retained rate and a seven-day reconciliation delay. Count cumulative portfolio sessions over the full horizon, including delivery delays and related-site losses. With no prehistory use randomized blocked post-period differences. With validated prehistory preregister a baseline adjustment. Set minimum worthwhile incremental sessions from the owner's budget and next-best use. Estimate group variance and lag from an initial blinded feasibility cohort, then simulate block randomization for 80% power at a familywise 5% level. If too few independent units, report descriptive results only.
6. **Decide once.** Use assignment-level randomization inference with simultaneous intervals for challenger versus delay and versus rule. Require the lower bounds to exceed the registered practical thresholds, no substantial late decline relative to the predeclared margin, intact coverage, and no budget or rights breach. Randomize updated versus frozen on a fresh cohort to test learning separately. Re-test in an independent cohort before expanding scope. Monitor only safety, factual drift, outages and rights during the trial. Stop and revert for harm or permission loss. Mark material contamination inconclusive. Retain negative results.

Without an authorized roster or surface, run only the offline workflow. No prior server, competitor, analytics vendor or specific search engine account is required for design or local validation.
