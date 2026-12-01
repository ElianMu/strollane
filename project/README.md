# STROLLANE · NYC

![STROLLANE · NYC — find your kind of walk](img/cover.jpg)

**Elian Mu** · ARCHA4145 Computational Design Practices Colloquium 2 · Columbia GSAPP · Fall 2026

**Try it:** [elianmu.github.io/strollane](https://elianmu.github.io/strollane/) (phone browser, no install) · **Code:** [github.com/ElianMu/strollane](https://github.com/ElianMu/strollane) · **Demo video:** [16:9](https://github.com/ElianMu/strollane/releases/download/colloquium-2/STROLLANE-Demo-16x9.mp4) / [vertical](https://github.com/ElianMu/strollane/releases/download/colloquium-2/STROLLANE-Demo-vertical.mp4) · **Poster:** [PDF, 24 × 36 in](https://github.com/ElianMu/strollane/releases/download/colloquium-2/STROLLANE_poster_24x36.pdf)

> The route server runs on a free host that sleeps when idle. The first request after a pause can take up to a minute; the app says so while it waits.

---

## a. Project Brief

**Can a city's public records tell us how a street feels to walk, and can a route planner be honest about what they can't?**

---

## b. Project Description

Navigation apps ask one question about a walk: how fast? In New York, walking is also how people get to know a neighbourhood, unwind after work, or show a visitor the city, and the fastest route serves none of those purposes. STROLLANE · NYC is a pedestrian route planner that asks what *kind* of walk you want. A walker taps one of three entries (Tourist, Curious Local, Leisure Walker), picks from twelve experience dimensions, or types a sentence such as *"a quiet, green walk after work"*. The app then routes them over the real walking network of Manhattan, Brooklyn and Queens and shows, for every route, which public records each score is built from.

**Why it matters.** Much of what makes a street pleasant is already recorded somewhere: street trees, 311 noise complaints, landmark lots, benches, curb ramps, pedestrian crashes. These records are rarely connected to the moment someone decides which way to walk. STROLLANE connects them, and it also shows the limits of that connection. Every score is a rank of proxies, not a measurement of experience: a 311 complaint shows that someone called, not how loud a street is. The project treats that gap as part of the design problem instead of hiding it.

**New practices for the built environment.** For walkers, the qualities of streets become something to choose between, so the walk itself becomes the purpose rather than a cost. For planners and designers, the Explore map shows the same twelve dimensions on every street segment, so one can see where a neighbourhood is green but hard to cross, or full of landmarks with nowhere to sit. Each route also records what was asked for and what the network could offer; that gap points to streets that fall short of the walks people want.

**Scales and dimensions.** The project works at four scales at once: the **street segment** (about 77,000 scored segments), the **route** (a length-weighted path across hundreds of segments), the **neighbourhood** (loops for walkers exploring an area they don't know) and the **city** (one shared percentile scale, so a score of 80 means the same in Midtown and in Flushing). It also works in time: the day's heat changes routes, and evening walks can draw on evening reports.

---

## c. Computational Methods

The core method is **multi-objective shortest-path search on a scored pedestrian graph**. The walking network comes from OpenStreetMap (785,328 directed edges across three boroughs). Twenty indicators from NYC Open Data are computed on the city's LION street centerlines and turned into 0–100 percentile ranks, then grouped into twelve dimensions. A matching step carries the scores from LION streets onto OSM walking edges; crossings, park paths and bridges, which have no LION segment, are measured directly with the same indicator code. An **A\*** search then minimises a cost that mixes distance with whichever dimensions the walker chose, plus heat on hot days, within a hard limit on walking time.

What this makes possible: routes are *searched* rather than *re-ranked*. Most apps pick between a few fixed alternatives; here, a walker's priorities change the cost of every edge in the city, so a quiet route can exist that no fixed alternative would have found.

A **schema-constrained language model** turns a sentence into structured preferences. The schema has an explicit `unsupported` field, so when someone asks for something no dataset measures (smells, lighting, live crowds), the model names it instead of quietly mapping it onto the nearest dimension. A **route benchmark** (19 trips × 12 dimensions on the real engine) checks whether choosing a priority actually moves the route's score; it never assumes the preference route is better.

---

## d. Design Methods

**Problem Solving, with a Critical layer.**

STROLLANE is first a **problem-solving** project. It names a concrete gap (walking directions are optimised only for speed), builds a working tool people can use on the street, and measures whether the tool does what it claims: a mean gain of **+6.8 points** on the requested dimension for a **3.6 %** mean detour over 228 benchmark runs in Manhattan.

It is also **critical** about its own data. Quantifying urban experience runs straight into the politics of measurement. *Access & Safety* uses NYPD complaint reports, which record where policing and reporting happen as much as where harm happens. *Quiet* uses 311 calls, which depend on who feels entitled to call the city. Instead of hiding these proxies behind one "pleasantness" number, the interface surfaces them: *Why this route?* names every indicator, its source and its time window; missing data stays visibly N/A and is never filled with zero; and the system declines requests it cannot measure.

The practice this enables is a **legible, contestable recommendation**. A walker, a planner or a community board can see exactly what a route rests on, and disagree with it. That is the opposite of the black-box "best route" in commercial navigation, and it turns a consumer tool into an instrument for discussing what the city's data does and does not know about its streets.

---

## e. System Diagram

![System diagram: data → scoring → routing engine → what the walker sees, with a feedback loop](img/system.png)

Three kinds of input (city data, live weather, the walker's own words) become three things the engine can use (12 street scores, heat × shade, priorities). The routing engine combines them; the walker sees route options, navigation and an explanation. The 12 street scores also feed the Explore map directly. Walker ratings close the loop next semester.

---

## f. Precedents

| Precedent | Connection | Difference |
|---|---|---|
| **Happy Maps** (Quercia, Schifanella & Aiello, 2014) | The closest research ancestor: routes that are beautiful, quiet or happy rather than short, compared with the shortest path. | Its scores come from 3,300+ people voting on street photos; STROLLANE's come from public records, so they cover every street but are proxies. Happy Maps tested its routes with 30 + 54 participants. STROLLANE has not yet, and that is its main gap. |
| **Green Paths** (Digital Geography Lab, University of Helsinki) | Open-source exposure-aware routing (quieter, cleaner air, greener), always shown against the shortest route. The model for showing what a route exposes you to, not just its length. | Uses real-time air quality and modelled noise; STROLLANE's street scores are a static snapshot, with weather as its only live input. Green Paths optimises three factors; STROLLANE lets the walker combine twelve. |
| **Go Jauntly — Green Routes** (UK) | A consumer app that makes "greener, quieter" a routing option, showing the idea can reach real users. | Single-purpose and UK-only, with inputs that are not published. STROLLANE shows the indicators behind every score. |
| **Citymapper — "Main Roads"** | The only experience-like walking option I found for New York, offered as a proxy for well-lit streets. | One fixed switch with no explanation, and it steers *away* from parks and waterfronts, which STROLLANE's Nature and Scenic dimensions steer *toward*. |
| **Footways** (London) | A hand-drawn network of quiet, interesting streets: a curated version of the same idea. | Chosen by people who walked the city, not computed. Editorial judgement versus coverage of every street; the two could be combined. |

Full comparison with sources: [`BENCHMARKING.md`](../BENCHMARKING.md).

---

## g. Storyboard

**Audience:** New Yorkers and visitors who walk for its own sake: three entries on the first screen, for a **Tourist** (historic architecture and landmarks), a **Curious Local** (a neighbourhood they've never explored) and a **Leisure Walker** (quiet and green). The storyboard follows the Leisure Walker.

![Storyboard: Choose, Set, Plan, Compare, Explain, Walk, Reflect](img/storyboard.jpg)

| # | Step | What happens |
|---|---|---|
| 1 | **Choose** | Tap *Leisure Walker*; the request fills itself in: a quiet, green walk favouring Quiet & Relax and Nature. One more tap plans a loop from where you stand. |
| 2 | **Set** | Or give a start and an end: Columbus Park to Tompkins Square Park. |
| 3 | **Plan** | A\* searches the whole network, weighting quiet, tree-lined streets and park paths. |
| 4 | **Compare** | Three real walks, set against the fastest. |
| 5 | **Explain** | *Why this route?* names each score's indicators and sources. |
| 6 | **Walk** | Turn by turn, with voice; a 3D preview and an AR mode as prototypes. |
| 7 | **Reflect** | "Did it match what you asked for?" Rate it, and read what other walkers said. |

---

## h. Proof of Concept

The prototype is a **working, deployed web app**, not a mock-up: [elianmu.github.io/strollane](https://elianmu.github.io/strollane/). The 68-second demo video ([16:9](https://github.com/ElianMu/strollane/releases/download/colloquium-2/STROLLANE-Demo-16x9.mp4) · [vertical](https://github.com/ElianMu/strollane/releases/download/colloquium-2/STROLLANE-Demo-vertical.mp4)) is recorded from the live site.

### One walk, start to finish

![Columbus Park to Tompkins Square Park: the greenest walk against the fastest](img/route.jpg)

*"A quiet, green walk from Columbus Park to Tompkins Square Park."* The greenest walk goes through Sara D. Roosevelt Park: **Nature 64 vs 46** and **Quiet 23 vs 15** against the fastest walk, for **93 m (3.6 %) more** distance (2.69 km vs 2.59 km).

### Twelve ways to read a street

![Explore map: Overall and the 12 dimensions on every street segment](img/maps.jpg)

Explore colours every street segment by the Overall score or by any of the 12 dimensions. Tapping a street opens its raw indicator values, how each is measured and the source. Example: Bleecker Street (segment MN-1072) scores Nature 96, from 275 recorded street trees per kilometre.

### Does a priority change the walk?

![Route benchmark: mean gain on the chosen dimension and mean detour, by dimension](img/benchmark.png)

19 fixed Manhattan trips × 12 single-dimension priorities, run on the real engine ([`ROUTE_BENCHMARK.md`](../benchmarks/ROUTE_BENCHMARK.md)). Across all 228 runs the preference route gains **+6.8 points** on the chosen dimension for a **3.6 %** mean detour. A second set of 19 trips in Brooklyn, Queens and across the East River ([`ROUTE_BENCHMARK_AREAS.md`](../benchmarks/ROUTE_BENCHMARK_AREAS.md)): **+7.2 points for 4.3 %** over 228 runs. No preference route scored below the shortest route on the requested dimension. These are the engine's own scores: a gain shows the router moved its metric, not that a walker notices it.

### What else is built and tested

- Walking network joined across Manhattan, Brooklyn and all of Queens, including the Brooklyn, Manhattan, Williamsburg, Queensboro and Pulaski Bridges.
- Plain-language requests, multi-stop city walks with opening hours, heat-aware "cooler" routes, a Chinese interface.
- Live GPS navigation: a 13-state map-matching state machine, tested on 14 replayable GPS scenarios.
- Test suites (Python unit tests, GIS reference tests, Node/jsdom tests) gate every deploy.

### What I learned

1. **It pays off on longer walks.** Under 1.5 km, half of the runs (36/72) returned the shortest route and the mean gain was +3.5. Over 3 km it was +9.6. So the tool targets leisure walks of 20 minutes or more, not errands.
2. **Some dimensions belong to streets, some to places.** Nature and Quiet move routes a lot; Scenic (+1.6) and Urban Vibrancy (+2.6) barely do, because viewpoints and busy places are points, not street qualities. For those, a walk should be built around *stops*, which is what the Tourist entry does.
3. **A proxy can fail its test.** Urban Vibrancy was checked against DOT pedestrian counts at 36 Manhattan locations: rank correlation **−0.022**. It does not predict how busy a street is. The result is published next to the dimension rather than removed.
4. **Honesty is a feature.** Showing N/A instead of zero and saying "we can't measure that" is what most clearly separates STROLLANE from commercial apps.

---

## i. Data

| Dataset | Publisher | Used for | Records (Manhattan) |
|---|---|---|---|
| LION Street Centerline | NYC Planning | street segments (the spatial unit) | 10,533 segments |
| Walk network (OSMnx) | OpenStreetMap | routing graph | 122,092 edges (785,328 across 3 boroughs) |
| Forestry Tree Points | NYC Parks | Nature | 174,207 trees |
| Parks Properties | NYC Parks | Nature | 396 |
| Individual Landmark Lots | Landmarks Preservation Commission | Architecture | 995 |
| Points of interest | OpenStreetMap | Culture, Food & Retail, Vibrancy, Scenic | 76,712 |
| 311 noise complaints (12 months) | NYC 311 | Quiet & Relax | 177,034 |
| Sidewalks, seating, curb ramps | NYC DOT | Spatial Comfort, Walkability | 9,730 / 1,194 / 23,668 |
| Motor-vehicle collisions with pedestrians | NYPD | Access & Safety | 4,204 |
| Complaint reports (felony + misdemeanour) | NYPD | Access & Safety | 171,188 |
| Waterfront access + hydrography | NYC Planning | Scenic & Visual | 128 polygons |
| Subway entrances | MTA | Transit Connectivity | 840 |
| Bi-annual pedestrian counts | NYC DOT | **validation only** | 36 locations |
| Weather forecast and alerts | Open-Meteo, NWS | heat-aware routing | live |

**Sample: one scored street segment** (`data/dimensions/manhattan/segments.geojson`)

| Segment | Length | Arch. | Nature | Culture | Quiet | Comfort | Vibrancy | Food | Scenic | Walk. | Safety | Env. | Transit | Overall |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MN-1072 · Bleecker St | 74 m | 79.5 | 95.7 | 71.7 | 44.2 | 45.9 | 94.4 | 84.4 | 85.4 | 87.2 | 25.6 | 32.8 | 78.8 | 68.8 |

Each value is a percentile rank (0–100) among street segments.

**Still needed:** a tree-canopy / land-cover raster (canopy cover is specified but shows N/A until acquired), street lighting (one of the most common requests the system has to decline), sidewalk width and obstructions, and **walker feedback**, the only data that can validate the scores.

**Provenance and politics.** Every source is public, free and documented with its retrieval date. Public is not the same as neutral:

- **NYPD complaint reports** record where crime is *reported and policed*, not where people are at risk. Routing away from them can repeat over-policing patterns and steer walkers away from lower-income neighbourhoods. The app labels the indicator as a report proxy, not a measure of personal safety.
- **311 complaints** reflect who calls the city; calling habits differ between neighbourhoods and change as they gentrify. "Quiet" partly measures civic habits, not sound.
- **Street-tree records** are points, not shade.
- **OpenStreetMap** is more complete where volunteer mappers live and work.

Methodology and limits for every dimension: [`METHODOLOGY.md`](../METHODOLOGY.md).

---

## j. Materials / Sensors

The project starts from data, so it needs no custom hardware. On the walker's side it uses the **phone's own sensors** through the browser: **GPS** for position and off-route detection, the **compass** for the heading cone, the **camera** for the AR arrows, the **microphone** for spoken requests (Web Speech API), and the **Wake Lock API** to keep the screen on while walking. Next semester the walker becomes the sensor: post-walk ratings and street reports.

---

## k. Research / Bibliography

1. **Quercia, D., Schifanella, R., & Aiello, L. M. (2014).** "The Shortest Path to Happiness: Recommending Beautiful, Quiet, and Happy Routes in the City." *Proceedings of the 25th ACM Conference on Hypertext and Social Media.*
   Builds a crowdsourced perception graph of London and recommends routes that are slightly longer but judged more pleasant. STROLLANE's most direct precedent, and the model for its validation study.
2. **Ewing, R., & Handy, S. (2009).** "Measuring the Unmeasurable: Urban Design Qualities Related to Walkability." *Journal of Urban Design*, 14(1), 65–84.
   Turns perceptual qualities (imageability, enclosure, human scale, transparency, complexity) into measurable street features. It shows both what an indicator approach makes possible and what public datasets cannot capture.
3. **Salesses, P., Schechtner, K., & Hidalgo, C. A. (2013).** "The Collaborative Image of the City: Mapping the Inequality of Urban Perception." *PLoS ONE*, 8(7).
   Maps perceived safety from crowdsourced comparisons of street images and shows that perception data carries inequality, which matters for the Access & Safety dimension.
4. **Gehl, J. (2010).** *Cities for People.* Island Press.
   Argues for designing streets at walking speed and human scale; much of the reasoning behind Spatial Comfort, Quiet and Vibrancy.
5. **Lynch, K. (1960).** *The Image of the City.* MIT Press.
   How people build mental maps from paths, edges, districts, nodes and landmarks; the basis for the Curious Local entry.
6. **Jacobs, J. (1961).** *The Death and Life of Great American Cities.* Random House.
   Mixed uses and "eyes on the street" are behind Urban Vibrancy and Food & Retail; her warning against top-down planning is a check on any system that scores streets from above.
7. **D'Ignazio, C., & Klein, L. F. (2020).** *Data Feminism.* MIT Press.
   Asks who collects data, about whom and for whom; it frames this project's provenance and politics, especially the use of police and 311 records.
8. **Debord, G. (1956).** "Theory of the Dérive." *Les Lèvres nues*, 9.
   Drifting through a city by following its atmospheres instead of a destination: the speculative counterpoint to STROLLANE, and a reminder of what no route planner can plan.

---

## l. Final Review Materials

- **Slide deck (5 min):** [web](https://elianmu.github.io/strollane/project/slides/) (arrow keys; N shows speaker notes) · [PDF](https://github.com/ElianMu/strollane/releases/download/colloquium-2/STROLLANE-Review3-slides.pdf)
- **Presentation:** live demo on [elianmu.github.io/strollane](https://elianmu.github.io/strollane/) and the demo video ([16:9](https://github.com/ElianMu/strollane/releases/download/colloquium-2/STROLLANE-Demo-16x9.mp4) · [vertical](https://github.com/ElianMu/strollane/releases/download/colloquium-2/STROLLANE-Demo-vertical.mp4))
- **Poster:** [24 × 36 in PDF, print](https://github.com/ElianMu/strollane/releases/download/colloquium-2/STROLLANE_poster_24x36.pdf) · [smaller PDF, screen](https://github.com/ElianMu/strollane/releases/download/colloquium-2/STROLLANE_poster_24x36_small.pdf)
- **Handouts for reviewers:**
  [1 · Data Source & Methodology Handbook](https://github.com/ElianMu/strollane/releases/download/colloquium-2/1_Data_Source_and_Methodology_Handbook.pdf) ·
  [2 · Route Comparison Case Studies](https://github.com/ElianMu/strollane/releases/download/colloquium-2/2_Route_Comparison_Case_Studies.pdf) ·
  [3 · Benchmark & Validation Report](https://github.com/ElianMu/strollane/releases/download/colloquium-2/3_Benchmark_and_Validation_Report.pdf) ·
  [4 · Research Questions & Future Directions](https://github.com/ElianMu/strollane/releases/download/colloquium-2/4_Research_Questions_and_Future_Directions.pdf)

[![Poster](img/poster.jpg)](https://github.com/ElianMu/strollane/releases/download/colloquium-2/STROLLANE_poster_24x36_small.pdf)

---

## Next Steps: Colloquium 3

1. **Test it with walkers.** Run the study already written in [`RESEARCH_PROTOCOL.md`](../RESEARCH_PROTOCOL.md): participants from each of the three user types walk the recommended route and the shortest one without being told which is which. The central question: *does the score difference match what people notice?*
2. **Turn on the feedback loop** so post-walk ratings and street reports are stored, and use them to recalibrate the dimensions the evidence shows are weak.
3. **Fill the biggest data gaps:** tree canopy, street lighting, sidewalk width.
4. **Fewer dimensions.** Every precedent that reached real users offers one to three choices; the study should show which of the twelve people actually use.
5. **Extend to the Bronx and Staten Island**, within the memory limits of the free server.

**Open questions.** Can a percentile rank of public records ever stand in for experience, or only start a conversation about it? How should a tool use police data without repeating its biases? Should the output be a route at all, or a map that walkers read for themselves?
