# Ranked experiments and hypothesis registry

> Historical study only. These proposals have no current authority.

**Decision date · 2026-12-12.** Proposed limits are planning assumptions, not observed prices or spending authority. No intervention has run. F and I refer to [field evidence](field/REPORT.md). H marks a testable claim. U covers unknowns. Rankings favor information per hour and reversibility. The first row buys measurement. It earns no traffic credit.

## E0 update · December 12

**F.** [Application reconciliation](field/FOLLOWUP.md) matched all 41 Baidu-labelled sessions to entry hosts, zero to the ten explicitly configured names. This closes the UI attribution check only. **U.** Ownership of other hosts, tracking coverage, paid exclusion and human validation remain open. The first three positive host groups supply 25 sessions, selected after observation. Use them for diagnostics only. Freeze an eligible inventory with zeros before assigning any growth test.

## Experiment backlog

| Priority | Decision and assignment | Baseline and window | Maximum new cash and effort | Success and stop |
|---|---|---|---|---|
| E0 · Read only | Reconcile one owned analytics property against site inventory and one search report. Freeze host × first landing × channel × device × day, including zeros. Use an existing export and approved local processing. | Current baseline U. [Logs](field/owner/summary.json) contain 58 Baidu-referrer candidates on seo3, zero referrer fields in the seo2 sample. Use 14 complete local days if retained. Re-pull a week after 1, 3 and 7 days. | CNY 0, 2 analyst hours initially | Pass only with a reconciled session series and a known uncertainty bound below the worthwhile increment. Stop by hour 2 if the source cannot separate host, paid and automation. Record the missing dimension and request a scoped export. |
| E1 · H1 | Existing property. Compare a specific user-question title with a broad title on independent matched intent clusters. Same useful answer, unchanged page type and content, deferred control. Split by query family before assignment. | 28 full pre-days per cluster, then 28 days plus reporting lag. Use E0 data extended to 28 days. | CNY 0, 3 hours for pilot | Apply common gate below. Stop for weak demand evidence, misleading copy, broken rendering or no independent comparisons. |
| E2 · H2 | Existing properties. First compare direct contextual links to existing useful targets against deferred links. In a fresh cohort with equal discovery support, randomize a comparable original answer to an eligible homepage section, topic hub or detail page, plus a deferred arm. Only one treatment per intent. | 28 pre-days for all competing URLs. Two separate 28-day pilots. New URLs have no history, so measure whole pre-existing intent groups. | CNY 0, 4 hours for links and 8 for placement | Link discovery is a mechanism check. Require joint portfolio traffic lift for each claim. Stop for substantial overlap, unstable identity or a page type that cannot answer the question honestly. |
| E3 · H3 | Fixed staff-time contest. Compare a new section on an established host against a genuinely distinct new property on an already controlled unused domain. Defer a third matched group. Randomize different matched jobs and use separate original material. | 28 pre-days for the whole relevant portfolio. 56 post-days including launch and discovery delays. Use the same horizon for both arms. | CNY 0 incremental infrastructure, 8 hours per active arm. No domain purchase. | Require new property to beat existing and deferred arms after sibling losses under the same budget. Stop if rights, readiness, analytics separation or independent groups fail. Skip if the existing-host test has no signal. |

**Common gate for E1–E3.** Obtain separate approval for each public change. Freeze exact assets, rights, guardrails, budget, assignment, analysis date, comparable groups and rollback before exposure. All traffic baselines are currently **U**. Demand scope must be defensible from joint reporting. If query labels are unavailable, use disjoint landing groups and limit the claim to those groups. Do not infer query-level traffic.

Use the [registered comparison method](docs/VALIDATION_PLAN.md) with the actual arms of each test. Count one screened organic session at its first external landing, with consistent cross-host rules. Estimate the difference in changes versus waiting, including untouched siblings. Report cumulative incremental sessions, first seven days, final two full weeks, uncertainty, and hours used. For equal budgets the winner maximizes cumulative lift. Require a positive final-fortnight estimate and a simultaneous 95% lower bound above zero for the primary gain, with a positive margin over any active rival claimed inferior. Correct for all planned contrasts. Set a minimum worthwhile gain and test power on observed variance before launch. An underpowered pilot tests feasibility only. Halt on safety, rights, loss of measurement or resource caps. No weekly winner selection.

## Hypothesis registry

### H1 · Specific demand may explain more than the page shell

- **H.** On existing pages with demonstrated impressions and a supportable answer, naming a concrete selection criterion such as runtime or genre will add organic entries relative to broad wording. Preselect separate film-list and single-title review strata from owner queries. Require original editorial evidence.
- **F · Support.** [Three near-matched pages](field/REPORT.md) show a 27.3-fold root PV range in one screenshot despite similar current structure. [Captured titles](field/comparison.json) span selection, reviews and navigation. This warrants separating demand from template effects.
- **Counterevidence and U.** No query-to-entry join exists for these sites. Paid acquisition, changing content and routing are viable explanations. No impression data confirms a demand advantage. Confidence is low.
- **Expected impact.** Direction positive if an answer matches an observed query gap. Numeric lift unknown. Plan a range using eligible impressions × assumed absolute CTR change × reconciled sessions per click, with downside and displacement. For illustration, 1,000 impressions × 0.01 × 0.8 yields eight sessions before losses. This is arithmetic, not a forecast.
- **Resources, method and decision.** E0 plus an editor, verified rights and fixed preapproved wording. Use E1's budget, window and stopping rules. Key risk is misleading the searcher. A sustained adverse or precisely negligible contrast retires this title rule for the tested segment.

### H2 · Discovery and answer placement may constrain long-tail traffic

- **H.** Adding relevant navigation to hard-to-find useful pages increases organic sessions. Once discovery is comparable, a focused topic hub may outperform homepage or individual article placement for multi-part questions. These are separate contrasts.
- **F · Support.** [Lenrix](field/domains.csv) has 22 non-root link paths. Three ordinary references have 22–89. The [earlier owned-path recount](docs/DISCOVERY.md) found target retrieval could remain unobserved despite homepage activity.
- **Counterevidence and U.** Eleven sampled homepages have no comparable static deep paths yet appear in dashboard lists. No observed lift favors the deeper structure. Retrieval might be healthy already. Confidence in the observed structure is high, in traffic effects low.
- **Expected impact.** Unknown. Bound the addressable pool using observed landing groups, visits per comparable discoverable page and losses to siblings. Assume zero gain in the no-demand scenario. Verified fetches are never converted directly into visits.
- **Resources, method and decision.** E0, stable owner URLs, reviewed navigation and verified retrieval evidence. Run E2 stages independently with their own approval, budget and window. If discovery improves but visits remain inconclusive, do not scale. Risks include dilution and moving visits between pages.

### H3 · Existing distribution may beat another domain for speed

- **H.** Equal editorial time spent on an existing, relevant property yields more cumulative genuine organic visits in 56 days than launching another site. A new property can win if it serves incremental demand.
- **F · Support.** [Registration and PV evidence](field/domains.csv) shows large performance dispersion among similarly timed registrations. Portfolio-level displacement and launch overhead are plausible costs.
- **Counterevidence and U.** Several newly registered names appear in the Dec 1 and Dec 5 lists. This is compatible with fast acquisition. First appearance, channel, previous domain history and failed sites are unknown. Confidence is very low.
- **Expected impact.** Unknown, potentially negative for either arm. If both earn the same daily gain after discovery, each extra week of launch delay costs seven times that daily gain over the fixed horizon. Measure the actual lag and total loss rather than assigning a ranking premium to age.
- **Resources, method and decision.** E3 requires independent demand groups, an existing unused domain with a real separate purpose, a rights-cleared editor, owner approval and analytics for all affected hosts. Risks include duplicated efforts, launch delay and displacement. If no comparable groups exist, document cost and defer any superiority claim.

**Policy comparison.** Do not change both decision policy and page treatment in a single small trial. After identifying a feasible action, run the [rule versus AI versus wait design](docs/VALIDATION_PLAN.md) with identical evidence and limits. One result can reprioritize a local retest only.
