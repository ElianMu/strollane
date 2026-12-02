# e. System Diagram

![System diagram, input → process → output: built once (street network and city data → segments → 12 dimensions → Explore map) and each walk (request and weather → routing engine → three walks and navigation), with walker reports feeding back](system.png)

**The street layer is built once, from open data.** The street network (NYC LION centerlines, with OpenStreetMap walking paths for routing) is split into about 77,000 street segments. Twenty indicators from city data (street trees, parks, landmarks, 311 noise, collisions, points of interest, subway entrances…) are measured on every segment and ranked 0–100, then grouped into the 12 dimensions walkers care about. A matching step puts those 12 scores back onto the 785k walking edges, so every street the router can use carries them. The Explore map shows them directly.

**Each walk** adds live weather (heat against shade) and the walker's request: a tap on Tourist, Curious Local or Leisure Walker, or a sentence, which a preset or a language model turns into priorities. The routing engine runs A* on the 785k edges; each edge costs 1 + λ(1 − fit) + heat per metre, where *fit* is how well that street matches the walker's priorities, and it schedules stops against opening hours and a time budget. The walker sees route options, why this walk, and navigation.

The loop is already live: after a walk, a report such as "louder than rated" adjusts that street's score, but only once 3+ reports on 2+ different days agree, and never by more than ±15 points (`src/routing/feedback.py`). Next semester, overall ratings tune the priority weights.

---

<!-- nav -->
[← d. Design Methods](../d-design-methods/) · [↑ Overview](../) · [f. Precedents →](../f-precedents/)
