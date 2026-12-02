# e. System Diagram

![System diagram: data → scoring → routing engine → what the walker sees, with a feedback loop](system.png)

Three kinds of input (city data, live weather, and the walker's request: a tap on Tourist, Curious Local or Leisure Walker, or a sentence) become three things the engine can use (12 street scores, heat × shade, priorities). The routing engine runs A* on 785k walking edges; each edge costs 1 + λ(1 − fit) + heat per metre, where *fit* is how well that street matches the walker's priorities, and it also schedules stops against opening hours and a time budget. The walker sees route options, why this walk, and navigation. The 12 street scores also feed the Explore map directly.

The loop is already live: after a walk, a report such as "louder than rated" adjusts that street's score, but only once 3+ reports on 2+ different days agree, and never by more than ±15 points (`src/routing/feedback.py`). Next semester, overall ratings tune the priority weights.

---

<!-- nav -->
[← d. Design Methods](../d-design-methods/) · [↑ Overview](../) · [f. Precedents →](../f-precedents/)
