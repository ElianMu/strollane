# h. Proof of Concept

The prototype is a **working, deployed web app**, not a mock-up: [elianmu.github.io/strollane](https://elianmu.github.io/strollane/). The 68-second demo video ([16:9](https://github.com/ElianMu/strollane/releases/download/colloquium-2/STROLLANE-Demo-16x9.mp4) · [vertical](https://github.com/ElianMu/strollane/releases/download/colloquium-2/STROLLANE-Demo-vertical.mp4)) is recorded from the live site.

### One walk, start to finish

![Columbus Park to Tompkins Square Park: the greenest walk against the fastest](route.jpg)

*"A quiet, green walk from Columbus Park to Tompkins Square Park."* The greenest walk goes through Sara D. Roosevelt Park: **Nature 64 vs 46** and **Quiet 23 vs 15** against the fastest walk, for **93 m (3.6 %) more** distance (2.69 km vs 2.59 km).

### Twelve ways to read a street

![Explore map: Overall and the 12 dimensions on every street segment](maps.jpg)

Explore colours every street segment by the Overall score or by any of the 12 dimensions. Tapping a street opens its raw indicator values, how each is measured and the source. Example: Bleecker Street (segment MN-1072) scores Nature 96, from 275 recorded street trees per kilometre.

### Does a priority change the walk?

![Route benchmark: mean gain on the chosen dimension and mean detour, by dimension](benchmark.png)

19 fixed Manhattan trips × 12 single-dimension priorities, run on the real engine ([`ROUTE_BENCHMARK.md`](../src/benchmarks/ROUTE_BENCHMARK.md)). Across all 228 runs the preference route gains **+6.8 points** on the chosen dimension for a **3.6 %** mean detour. A second set of 19 trips in Brooklyn, Queens and across the East River ([`ROUTE_BENCHMARK_AREAS.md`](../src/benchmarks/ROUTE_BENCHMARK_AREAS.md)): **+7.2 points for 4.3 %** over 228 runs. No preference route scored below the shortest route on the requested dimension. These are the engine's own scores: a gain shows the router moved its metric, not that a walker notices it.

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

<!-- nav -->
[← g. Storyboard](../g-storyboard/) · [↑ Overview](../) · [i. Data →](../i-data/)
