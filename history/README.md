# Public registration and archive evidence

Collected on 2026-12-12 in UTC. The sample uses the screenshot host for each domain. It does not cover other scheme, subdomain or path variants. We requested one availability result per host at a deliberately low rate. The availability endpoint returns one closest snapshot and cannot establish the first capture or complete history. The first attempt failed TLS verification in the local Python certificate store. The saved [error records](evidence/wayback-20261212T192922Z.json) remain part of the audit. The retry used system curl's verified trust store.

**F** The [successful availability responses](evidence/wayback-20261212T193006Z.json) report seven snapshots and five empty results. Snapshot dates range from November 19 to December 5, 2026. These are observations returned by the archive, not verified traffic. Empty results do not establish that no other scheme, host or snapshot exists. The response for three www queries identifies an apex snapshot, as recorded in the raw response.

**F** The archive replay returned seven historical pages, including apex variants. The [structured comparison](evidence/archive_comparison.json) shows titles equal to the December 12 current responses for each. ponpix's old and current captured HTML contain the same 51.LA initialization identifier hash. zenvon, zenviko, arvelona, zenvion and vetrora have no matching initialization text in the historical replay but do in the present response. lenrix has none in either captured HTML. Replay modifies markup and can omit or alter scripts. Absence in replay does not prove the tag was absent at origin or establish when it was installed.

**U** These few documents do not establish content continuity, first registration date, first indexation, search queries, real organic traffic or effects on traffic. A repeated title is no proof that content or SEO strategy stayed unchanged. A repeated analytics ID is not evidence of common ownership or causal benefit.

**F** The [IANA RDAP bootstrap downloaded on December 12](evidence/iana-rdap-bootstrap-manifest.json), published December 2, contains no exact .cn service entry. That fact concerns this bootstrap file, not the existence of every alternative lookup. CNNIC describes its public [WHOIS query](https://www.cnnic.cn/n4/2022/0919/c90-10604.html). The [CNNIC homepage](https://www.cnnic.cn/) displayed a CAPTCHA in this session. No CAPTCHA was solved and no registrant details were collected. The separate public WHOIS service designated by [IANA](https://www.iana.org/domains/root/db/cn.html) returned registration timestamps for all 12 names. [Lifecycle records](evidence/registration-20261212T193352.jsonl) retain exact public date lines, request times, registry URLs and digests. Full responses containing contacts were discarded. Timezone, prior registrations and ownership history remain **Unknown**.

## Reproduce

- `python3 history/registration.py` fetches lifecycle dates only, stopping on a missing date or service restriction. It waits five seconds between lookups.

- `python3 history/inspect_history.py` makes at most 12 public availability requests, sleeping between requests and stopping at 403 or 429. Network access is required. Fresh output has its own timestamp.
- `python3 history/fetch_samples.py` fetches the three fixed replay examples. Network access is required. Use the optional --remaining argument for three other samples. The separate zenviko sample and response headers with cookies and client-location fields removed are `evidence/zenviko-archive-body.bin` and `evidence/zenviko-archive-headers.txt`.
- `python3 history/compare_snapshots.py` compares existing archived bodies to the fixed current snapshots. It makes no network requests. It will fail clearly if those inputs are absent.
- `python3 -m unittest discover -s history -p 'test_*.py' -v` tests parsing, missing data and identifier hashing.

Raw pages are archived public content and may contain tracking identifiers. Limit handling to authorized research. Do not load archived scripts or share identifiers beyond the necessary comparison. Sources document the [availability endpoint](https://archive.org/developers/tutorial-get-snapshot-wayback.html) and [RDAP bootstrapping](https://github.com/icann/icann-rdap/wiki/RDAP-command).
