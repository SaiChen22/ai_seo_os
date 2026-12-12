# What the 41 Baidu-labelled sessions tell us

Observed 2026-12-12 UTC. This update supersedes the missing application-level evidence in the initial report. The objective remains additional genuine organic sessions. That outcome is **unknown**.

## First-party evidence

**Fact.** The supplied [51.LA application](https://v6.51.la/report/overview?comId=97059) is labelled seo3. It is separate from the competitor screenshots. We read the trend, source, engine, entry and visit detail views. [Selected aggregate transcriptions](owner/analytics-97059.json) preserve the displayed units and paths. The report window shows December 6–12. Timezone and finalization are unverified. The first three days show zeros, which could reflect missing tracking. Never annualize this series.

| Report date | All sessions | Search label | Mobile device × search | Baidu label |
|---|---:|---:|---:|---:|
| Dec 6–8 | 0 | 0 | 0 | 0 by subtraction |
| Dec 9 | 702 | 5 | 5 | 3 |
| Dec 10 | 1,203 | 10 | 7 | 4 |
| Dec 11 | 1,122 | 35 | 28 | 19 |
| Dec 12 | 1,653 | 27 | 24 | 15 |
| Total | 4,680 | 77 | 64 | 41 |

**Fact.** Direct-labelled 4,525 (96.69%), search 77 (1.65%) and external 78 reconcile. Baidu accounts for 41 (0.88% of all sessions). The last daily change was +531 overall and −4 Baidu. The entry report has 4,687 entries, seven above trend sessions. We use the reconciled trend denominator. The 1,124 HTTPS and 60 HTTP entries on www.no-town.com have no matching Baidu-labelled detail rows. Direct-labelled traffic can include lost attribution. High bounce alone cannot classify bots.

**Fact.** [Visit details](https://v6.51.la/report/visit_detail?comId=97059) filtered to Baidu match the engine total. All 41 displayed root entries and no usable keyword. 39 showed m.baidu.com and two www.baidu.com. Referrer host and device are separate fields. [Grouped counts](followup.json) cover 18 exact hosts or 15 after removing a single www prefix. The top three are lan-s.com (9), 987lx.net (8) and dsfjlw.com (8), together 25/41. Only four groups appear on multiple dates. Do not infer persistence from this short window.

**Fact.** [Live server inventory](owner/scope-20261212.json) found ten site directories with seo.txt and no overrides. Zero of 41 landed on those names or their www variants. All 18 exact entry hosts had a words.tmp cache. The hashes of the deployed resolver, front controller and shared head matched the local generic_directory files. The resolver can select defaults when no site preset exists. A [bounded metadata count](owner/scope-counts-20261212.json) stopped at the 20,000-entry limit in the cache directory. Directory entries can reflect arbitrary Host input. They are unsuitable as a denominator of owned, live or indexed domains.

**Inference.** Default-host processing plausibly explains why traffic spans so many hosts. The evidence does not show that a default template beats explicit configuration. Eligibility, registration history, ownership, exposure time and the number of zero-result properties differ or are missing. The previous [shared log](owner/summary.json) covers different hours and counts requests. Do not subtract its 58 from 41.

**Unknown.** No independent human, paid exclusion, verified-site impression, specific query or counterfactual is available. UI records are retained for 15 days per the visible notice. We retained aggregate fields only. Cross-domain session deduplication remains unknown.

## Competitor evidence

**Fact.** The [seven messages](chat.json) supply leads. Only corlen, pernik and fenrix appear in the final three-name list. Pelron occurs in a quoted line. No completed service or treatment assignment was observed. [CNNIC registration readings](../history/evidence/registration-20261212T200010.jsonl) fall within 117 seconds on December 2, timezone unspecified. [Wayback availability](../history/evidence/wayback-20261212T200016Z.json) and [retrieved bodies](../history/evidence/archive-20261212T200709Z/manifest.json) give the following comparisons.

| Host | Registry clock | Sample archive UTC | Current layout label | One linked page sampled |
|---|---|---|---|---|
| pelron.cn | 15:46:20 | Dec 2 14:03 | hero-center | Browser access |
| corlen.cn | 15:45:14 | Dec 3 16:43 | app-showcase | Finding an entry |
| pernik.cn | 15:44:51 | Dec 4 12:50 | app-showcase | Finding an entry |
| fenrix.cn | 15:44:23 | Jun 8 11:28 | minimal-doc | Usage guidance |

**Fact.** All [apex](evidence/20261212T200008Z/) and [www](evidence/20261212T200736Z/) root requests returned 200. The two bodies for each domain matched byte for byte and declared the www canonical. Each [sitemap](evidence/20261212T200947Z/) exactly matched the www root plus six HTML links. One lexicographically first HTML link per domain returned 200 with a self-canonical. We did not test every target. A common 51.LA ID fingerprint appears on all four sampled inner pages and 15 of the 16 sampled roots, counting one host per domain. Shared instrumentation does not establish legal control.

**Fact.** The first three December captures already contain all six respective paths, the same title and unchanged sets of five body tags and five body characters after script exclusion. No matching analytics initializer was extracted there. Archive rewriting limits negative evidence. The June [fenrix capture](https://web.archive.org/web/20260608112827/http://fenrix.cn/) contains a manufacturing article predating the current registration. Its operator and any retained search value remain unknown. These archive times establish public availability at specific moments only.

**Inference.** Corlen and pernik use different signatures yet share a layout label. Their body tag overlap is 74.87%, text overlap 8.17% in both captures. The earlier dorvexa, qorniva and tervina group has an identical explicit template fingerprint today. Distinct IDs, distinct markup, distinct answers and distinct search demand are four different variables. Neither cohort isolates the effect of a template at first indexing.

**Fact.** [IIS7 and desktop search readings](secondary.json) preserve the 28-domain ordinary report, including its 28 failed tasks and selected rows. All ten configured domains show a negative inclusion flag, while wukongktv.cn also shows total 1. Two existing views show 48 and 74 for gulfjobsbank.com without reliable query times. Fresh ordinary pages were blocked by the browser. No competitor batch was submitted. A pre-existing desktop Baidu site query for lenrix.cn displayed two host variants with the same title. This provides no evidence of two independent opportunities, mobile position or first appearance.

**Unknown.** The chat claims about two to four days, the ambiguous percentage, IP per domain and paid crawler tiers have no validated trial denominator. [Baidu's published guidance](https://ziyuan.baidu.com/college/documentinfo?id=1689&page=4) discusses update frequency and server pressure. It does not substantiate the claimed numerical tiers. Track launch, verified fetch, first observed search display and first screened session independently. Mark already-visible properties left-censored and unseen properties right-censored. Keep failures, prior-use names and uncertain launch dates separate.

## Decision

**Hypotheses in order.** Use [E0–E3](../EXPERIMENTS.md). First test whether specific queries on already visible owned pages can gain visits through better answers. Next isolate useful contextual navigation to existing answers from adding new answer pages. Finally compare equal editorial effort on an established property and a distinct unused owned property. No evidence supports a fixed page count or a purchase now. The first new evidence that would change the order is an authorized domain roster and search report showing sustained, query-specific exposure on a different cohort.
