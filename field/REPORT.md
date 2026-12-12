# What explains the traffic in the five screenshots?

**12 December 2026 · Read-only field study.** F denotes direct observations at the stated time, I an inference, H a testable proposition and U a missing measurement. The largest unresolved variable is how each visitor arrived. The next spend should secure a trustworthy first-entry breakdown for one owned property.

## Closely matched pages with very different counts

**F.** Three domains registered within 184 seconds on November 26 have identical HTML start-tag sequences on December 12. Their pairwise static text overlap ranges from 94.44% to 97.37%. The December 1 screenshot shows a 27.3-fold difference between the highest and lowest pageview counts.

| Screenshot host | Registry clock, timezone unstated | 1 Dec root views | Undated root views | 5 Dec root views |
|---|---|---:|---:|---:|
| www.tervina.cn | 17:29:23 | 149 | 158 | 522 |
| www.dorvexa.cn | 17:32:19 | 4,071 | 4,272 | 1,446 |
| www.qorniva.cn | 17:32:27 | 524 | 585 | unknown |

Sources include the [screen readings and attachment hashes](screens.json), [CNNIC public lifecycle lines](../history/evidence/registration-20261212T193352.jsonl) and [page features and pairwise similarities](comparison.json). Missing top-ten rows remain blank in the [joined table](domains.csv). Treat an undated image as potentially overlapping another. The public pages were retrieved later than the screenshots. We have no December 1 HTML for these three.

**I.** A shared design and registration cohort give little reason to forecast equal traffic. The observed spread could involve query demand, ranking, promotion, external links, referral loss, repeat views, measurement settings or later page changes. These data cannot isolate any one factor. Ranking the domains by PV would select on the outcome we need to explain.

## What was served

**F.** The [December 12 captures](evidence/20261212T192942Z/) used the named screenshot hosts over verified HTTPS, from a single network without executing JavaScript. Each of 12 returned HTTP 200 with a self-referencing canonical and viewport declaration. Registration dates span November 18 through December 1. The local resolver returned twelve distinct IPv4 addresses, four under 166.75.216 and three under 166.75.241. No inference of ownership, ranking or historical hosting follows.

| Host | Registration | Title or H1 theme, translated | Links / distinct same-host non-root paths | Archived title matched |
|---|---|---|---:|---|
| arvelona.cn | Nov 18 | Interactive live video | 11 / 0 | Nov 24 |
| zenviko.cn | Nov 19 | Documentary and animation lists | 11 / 0 | Nov 19 |
| www.winvex.cn | Nov 20 | Film website roundup | 10 / 0 | Unknown |
| monvexa.cn | Nov 23 | Free site and search tips | 10 / 0 | Unknown |
| www.tervina.cn | Nov 26 | Entertainment gossip | 21 / 0 | Unknown |
| www.dorvexa.cn | Nov 26 | Entertainment gossip | 21 / 0 | Unknown |
| www.qorniva.cn | Nov 26 | Entertainment gossip | 21 / 0 | Unknown |
| www.zenvion.cn | Nov 27 | Film reviews | 165 / 0 | Nov 27 |
| www.zenvon.cn | Nov 27 | Streaming platform | 20 / 0 | Nov 27 |
| vetrora.cn | Nov 28 | Short dramas by genre | 19 / 0 | Nov 28 |
| www.ponpix.cn | Nov 29 | Viewing recommendations | 20 / 0 | Dec 5 |
| lenrix.cn | Dec 1 | Competition replays | 50 / 22 | Dec 4 |

**F · Two structures.** Eleven homepages link only to fragments, empty targets or their own root in static anchors. All eleven include the same 51.LA initialization ID hash prefix and the same script reference. Seven declare an off-host sitemap in robots.txt, including five pointing to monzora.cn. Four declare none. A declared sitemap does not establish submission, validity or crawling. Lenrix has 22 distinct non-root paths. Its [sampled sitemap and category](evidence/20261212T193105Z/lenrix.cn/) and [one detail page](evidence/20261212T193539Z/lenrix.cn/) support a real structural difference. The sitemap lists 23 locations including six categories and twelve detail pages. Lenrix has no matching inline tracking identifier in the captured home HTML. It appears in the Dec 5 screenshot despite that difference.

**F · How the visitor experience can diverge.** The [initial](evidence/20261212T193105Z/) and [remaining](evidence/20261212T193539Z/) eleven linked script bodies are byte-identical, SHA-256 prefix `661d3756e6e6`. Static review shows an early exit for selected crawler declarations and a full-window external frame for other visitors when the setting seen on the homepages is active. The setting also removes the mobile-only condition despite the script comment. No script was run, no third-party destination opened and no tracking beacon intentionally triggered. **U** Browser execution, frame loading, actual visible content, historic behavior, event delivery, paid versus organic acquisition and exact index status.

**I.** A root URL could accumulate views while a visitor sees other content. This is a measurement confound and a user-experience risk. Exclude audience-dependent substitution, forced routing, false brand affiliation and unlicensed media from tests. [Baidu's mobile video guidance](https://ziyuan.baidu.com/college/articleinfo?id=3425) calls for a working page consistent with the title and restricts diversion. No platform enforcement decision was observed.

**F · History.** [Seven retrieved archive bodies](../history/evidence/archive_comparison.json) have matching titles. Only ponpix contains the shared tracking pattern in both versions. Five others show it only in today's response. Archive rewriting, apex versus www, changed scripts or later edits could explain the difference. The [official 51.LA help](https://v6.51.la/help-doc/) describes configuration for up to ten domains. Eleven copies of an identifier cannot establish that all eleven actually reported to one application. Verify receipt per host on owned sites before combining counts.

## Comparators and demand

**F.** We selected eight public Chinese entertainment, film and community references by topic, without using traffic scores. [Sina Entertainment and Douban](evidence/20261212T193105Z/) have 44 and 89 distinct same-host non-root paths. [CineHello](evidence/20261212T193352Z/) has 22. Another response carried a 403 title inside HTTP 200 and was excluded. Four robots checks failed, denied or were inconclusive. Two additional [owned .cn references](evidence/20261212T192942Z/) redirected robots.txt to the root, so the collector stopped. All attempts remain visible in [comparison.json](comparison.json).

**I.** The three usable references illustrate other navigation structures. They differ in age, brand and scale. They have no measured traffic labels and cannot estimate the base success rate of small sites. Retain zero-traffic and failed properties in the next owner cohort. Compare the matched trio and the separate monvexa/winvex pair (89.4% text overlap) before extrapolating to the market.

**H.** Test narrowly answerable requests drawn from observed topics, such as choosing a documentary by runtime, finding a series by genre or comparing reviews of a specific title. Use original commentary and authorized sources. **U.** Titles are supply-side observations. Search volume, query ranking and entry paths remain unobserved. The [mobile search policy capture](evidence/20261212T193352/m.baidu.com/robots.bin) excludes /s. The direct collector skipped the query. The [capability matrix](../market/DATA_CAPABILITY_MATRIX.md) records access failures and alternative sources.

## First-party test of observability

**F.** The [seo2 summary](../firstparty/README.md) shows 568,208 of 596,789 retained dailiba requests returned 429 on December 11 UTC. The [additional route sample](owner/seo2-routes-20261212T193658Z.json) covers three containers over different intervals. None of 37,862 parsed events had a referrer field. In the dailiba slice, 12,260 of 12,335 responses with 429 were in the residual route group. Only three root requests were observed, none with 429. No estimate of affected search visitors follows.

**F.** [seo3](owner/seo3-20261212T193215Z.json) supplied an aggregate of the last 128 MiB of a shared combined log covering parts of two local dates, Dec 12 09:23 through Dec 13 03:32 UTC+8. Of 474,935 parsed lines, 58 document-like GETs retained an exact Baidu referrer after basic exclusions, 52 of them root 200. Another 8,439 lines were rejected. Unknown host attribution, automation, missing referrers and repeat requests prevent a session estimate. The [combined baseline](owner/summary.json) deliberately returns null for both organic sessions and incremental sessions. No production settings were changed.

**Next decision.** Use the [ranked trials](../EXPERIMENTS.md) only after the observation gate. Buy no domains or rank estimates on this evidence.
