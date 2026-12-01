# i. Data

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

**Sample: one scored street segment** ([`src/data/dimensions/manhattan/segments.geojson`](../src/data/dimensions/manhattan/segments.geojson))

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

Methodology and limits for every dimension: [`METHODOLOGY.md`](../src/docs/research/METHODOLOGY.md).

---

<!-- nav -->
[← h. Proof of Concept](../h-proof-of-concept/) · [↑ Overview](../) · [j. Materials / Sensors →](../j-materials-sensors/)
