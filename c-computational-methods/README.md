# c. Computational Methods

The core method is **multi-objective shortest-path search on a scored pedestrian graph**. The walking network comes from OpenStreetMap (785,328 directed edges across three boroughs). Twenty indicators from NYC Open Data are computed on the city's LION street centerlines and turned into 0–100 percentile ranks, then grouped into twelve dimensions. A matching step carries the scores from LION streets onto OSM walking edges; crossings, park paths and bridges, which have no LION segment, are measured directly with the same indicator code. An **A\*** search then minimises a cost that mixes distance with whichever dimensions the walker chose, plus heat on hot days, within a hard limit on walking time.

What this makes possible: routes are *searched* rather than *re-ranked*. Most apps pick between a few fixed alternatives; here, a walker's priorities change the cost of every edge in the city, so a quiet route can exist that no fixed alternative would have found.

A **schema-constrained language model** turns a sentence into structured preferences. The schema has an explicit `unsupported` field, so when someone asks for something no dataset measures (smells, lighting, live crowds), the model names it instead of quietly mapping it onto the nearest dimension. A **route benchmark** (19 trips × 12 dimensions on the real engine) checks whether choosing a priority actually moves the route's score; it never assumes the preference route is better.

---

<!-- nav -->
[← b. Project Description](../b-project-description/) · [↑ Overview](../) · [d. Design Methods →](../d-design-methods/)
