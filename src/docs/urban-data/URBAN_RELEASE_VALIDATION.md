# STROLLANE · NYC: urban data expansion, stage acceptance

Recorded 2026-10-24T21:40:00.842919+00:00. Version checked against the real API and in a real browser: `11e6185e1c5f9e37e537a366316faee153520b11`. For the deployment of the later patches (mobile controls and evidence markers only), the acceptance update in PR #23 is authoritative.

This stage added 11 traceable sources and 1,771,190 retained or aggregated records; the full registry lists 125 datasets. These are source records and thematic data, not a de-duplicated count of businesses. The 12 dimension definitions, the geometry, raw indicators and numeric scores of all 10,533 street segments, and the Manhattan OSM network are unchanged.

| Test | Status | Actual evidence and limits |
|---|---|---|
| 1 Crime high | PASS | Real AI → 5 real candidates; recommended 3.712 km, 3,611 complaints within 100 m, 972.765 per route km. |
| 2 Crime low | PASS | Same start and end: recommended 3.561 km, 2,208 complaints, 620.051 per km; geometry differs from the high-density route. |
| 3 Architecture | PASS | Architecture high/low preference scores 84/74; independent check: 43/30 designated landmark lots within 100 m (a count of lots, not a claim about distinct buildings or styles). |
| 4 Nature | PASS | Nature high/low scores 33/15; real inventory points within 30 m 370/148, 98.562/37.247 points per km; includes the source's condition flags, and cannot be read as measured shade. |
| 5 Bagel + Cappuccino | PASS | Real AI, two recommendations and the itinerary all HTTP 200; one real waypoint (Zucker's) keeps the menu evidence for both items. 1.199 km / 15 min walk; the time spent at the stop is an estimate. |
| 6 Architecture + Nature + Coffee | PASS | A real browser request keeps the Architecture and Nature weights and the required coffee stop; official COFFEE menu evidence passes and the real OSM itinerary succeeds. |
| 7 Waterfront reversal | PASS | In one session, from "prefer the waterfront" to "avoid the waterfront": share of sampled length near water 98.38 % → 6.01 %; the path changes and no unrequested attraction is added. |
| 8 Five-borough routing | NOT IMPLEMENTED | Five-borough tree queries pass; 15 real MTA queries (3 kinds × 5 boroughs) pass. Manhattan routing returns 200; Brooklyn/Queens/Bronx return 422 and Staten Island 400, each stating the network coverage limit. |
| 9 Production concurrency | BLOCKED | A single client running the whole chain did not trigger OOM; the current cgroup OOM count is 0. RSS is still close to the limit; multi-user concurrency waits until the next task adds resource limits and then verifies them. |
| 10 Data quality | PASS | A fixed random sample of 12 NYPD and 8 tree records matches the fields of the official live API; coordinates, times, unique IDs, duplicates and missing rates have a separate full-snapshot audit. Not a record-by-record field survey. |

## Data and execution path

- [New source inventory](URBAN_DATA_INVENTORY.csv), [full existing inventory](DATA_AUDIT_REPORT.md), [expansion method and gaps](URBAN_DATA_EXPANSION_REPORT.md).
- NYPD: 844,984 unique complaint IDs kept, 2025-01-01 to 2026-07-01 (end date exclusive); the default is the most recent 365 available days. 4 records reported before they occurred are quarantined; UNKNOWN boroughs are not guessed.
- 897,619 Forestry full-structure points are a queryable inventory that includes Dead/Unknown; "Full" is not written as "Living". The new tree queries do not quietly change the existing Nature values.
- Raw points → partitions by date and type plus a spatial index → contiguous grid/date reads → de-duplicated complaint counts within 100 m of the actual route → separate preference matching and ranking. The grid layer shows whole aggregated cells and must not be confused with counts in the route buffer.
- Raw water geometry → samples ≤ 25 m apart → share within 100 m of water → real edge costs and ranking. Includes lakes and coastline; it does not represent a visible water view, open access points or live flooding.
- MTA: 496 stations, 2,120 entrances; 23,218 route–stop relations merged into 13,735 stops by official stop ID and identical coordinates, keeping routes and validity periods. They are a queryable map background; the existing Transit values did not become live GTFS.
- Building footprints/PLUTO, construction permits, seating and similar sources are kept clearly apart: background data versus actual scoring inputs. Nothing claims that every downloaded dataset is used for optimisation. A construction permit's date range does not prove the sidewalk is closed at all times.

## Fixes made

1. One structured contract; crime and waterfront kept separate from the 12 dimensions; weights and directions validated in pairs; unknown fields and invalid numbers rejected. The real OpenAI model only interprets the request; the network and the city data compute the path.
2. Fixed the density-query latency caused by random primary-key lookups; identical raw points are now read clustered by grid and date, keeping the exact 100 m standard. Indexes and default fields are prepared before taking traffic; the startup preparation time is reported, not hidden as free.
3. After a request ends, only the navigation geometry (at most 4 MiB / 200 entries) is kept, not the full scored route object; the client's existing recovery snapshot still works.
4. Removed live conversation examples the model would copy; hotel and attraction bindings with no basis in the user's words are rejected; the POIs, menu items and multi-turn preferences actually asked for are kept.
5. Known real menu locations enter the search before the distance cut-off for candidates; expired records count only as leads to verify, not as meeting the request. Fresh, usable evidence is reused first; the menu cache holds at most 256 items.
6. Controls and map design are kept; fixed the layering where the phone side panel covered its own toggle button; the separate water target and the complaint filter-range marker stay explainable. Mobile patches need their own deployment acceptance.

## Levels of verification

- Local: 231 Python tests and 9 JavaScript/DOM scripts pass. Mock API error tests are recorded separately from real index/geometry tests; no assertion was deleted or skipped.
- Production: real gpt-4o-mini calls, menu sources, routing/itineraries and the desktop WebGL map pass; all 13 Explore views and the Inspector were actually switched. Preference tests gained "must not add attractions" and new-route-ID assertions, so an old result cannot be mistaken for success.
- Real phones, continuous GPS tracks and actually walking the routes: BLOCKED. A cloud browser or touch viewport does not stand in for on-device field acceptance.
- Render's managed logs are not accessible. Early gateway errors and process cache resets are recorded, but the OOM root cause is not confirmed by guesswork; current readable RSS, uptime and cgroup counts are.

## Memory and latency

- RSS/high-water after this stage's latest API sequence: 477.0 MiB; the instance cgroup limit is 512 MiB; OOM/kill counts in the observation window are 0. File page cache also counts towards the cgroup, so RSS is not the whole memory use.
- This stage's full food flow in the browser: 13.22 s; the combined-preference flow: 6.50 s. Both include the AI, search and route computation, not a single menu fetch.
- On the same local machine, warm crime queries before/after clustering: about 1.10/0.28 s; with four concurrent requests, maximum about 12.34/1.24 s. This does not replace a Render concurrency acceptance. With preparation moved to startup, first-API latency and startup preparation time are recorded separately.
- The early production 90 s timeout, the 36.6 s cold request and the browser result that brought in extra attractions are all kept as failed observations; not only the successful screenshots were kept.

## Not finished

Highest priority: concurrency headroom under 512 MiB, the memory cost of DOHMH outside Manhattan, and long-term regression guards, to be handled in later tasks. A five-borough walking network, measured shade, live rail transit, elevator status, reliable wheelchair connectivity, and commercial ratings, room inventory or exact budgets are not claimed as done. Official menus are not live stock; OSM opening hours are not live observations of whether a place is open.

Reproduction details: [production evidence JSON](../../data/urban/research/production-acceptance.json), [source sample](../../data/urban/research/live-source-sample.json), [query plans](../../data/urban/research/crime-query-plans.json), [local performance range](../../data/urban/research/local-performance.json). PRs: [#19](https://github.com/ElianMu/streetwise/pull/19), [#20](https://github.com/ElianMu/streetwise/pull/20), [#21](https://github.com/ElianMu/streetwise/pull/21), [#22](https://github.com/ElianMu/streetwise/pull/22), [#23](https://github.com/ElianMu/streetwise/pull/23).
