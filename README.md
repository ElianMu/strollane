# STROLLANE · NYC

![STROLLANE · NYC — find your kind of walk](a-project-brief/cover.jpg)

**Elian Mu** · ARCHA4145 Computational Design Practices Colloquium 2 · Columbia GSAPP · Fall 2026

**Try it:** [elianmu.github.io/strollane](https://elianmu.github.io/strollane/) (phone browser, no install) · **Project page:** [elianmu.github.io/strollane/project](https://elianmu.github.io/strollane/project/) · **Demo video:** [16:9](https://github.com/ElianMu/strollane/releases/download/colloquium-2/STROLLANE-Demo-16x9.mp4) / [vertical](https://github.com/ElianMu/strollane/releases/download/colloquium-2/STROLLANE-Demo-vertical.mp4) · **Poster:** [PDF, 24 × 36 in](https://github.com/ElianMu/strollane/releases/download/colloquium-2/STROLLANE_poster_24x36.pdf)

> The route server runs on a free host that sleeps when idle. The first request after a pause can take up to a minute; the app says so while it waits.

**Can a city's public records tell us how a street feels to walk, and can a route planner be honest about what they can't?**

<!-- contents:start -->
## Project page

Each part of the project page is a folder in this repository.

| | Section | What it covers |
|---|---|---|
| a | [Project Brief](a-project-brief/) | The project in one question |
| b | [Project Description](b-project-description/) | The problem, why it matters, new practices, scales |
| c | [Computational Methods](c-computational-methods/) | Scored pedestrian graph, A\* search, language model, benchmark |
| d | [Design Methods](d-design-methods/) | Problem solving, with a critical layer |
| e | [System Diagram](e-system-diagram/) | Data → scoring → routing → what the walker sees |
| f | [Precedents](f-precedents/) | Happy Maps, Green Paths, Go Jauntly, Citymapper, Footways |
| g | [Storyboard](g-storyboard/) | Choose, Set, Plan, Compare, Explain, Walk, Reflect |
| h | [Proof of Concept](h-proof-of-concept/) | The working app, one walk, the Explore map, the route benchmark |
| i | [Data](i-data/) | Datasets, a sample record, what is still needed, provenance and politics |
| j | [Materials / Sensors](j-materials-sensors/) | The phone's own sensors |
| k | [Research / Bibliography](k-research-bibliography/) | Eight annotated references |
| l | [Final Review Materials](l-final-review-materials/) | Slides, video, poster, reviewer handouts |
<!-- contents:end -->

---

## Next Steps: Colloquium 3

1. **Test it with walkers.** Run the study already written in [`RESEARCH_PROTOCOL.md`](src/docs/research/RESEARCH_PROTOCOL.md): participants from each of the three user types walk the recommended route and the shortest one without being told which is which. The central question: *does the score difference match what people notice?*
2. **Turn on the feedback loop** so post-walk ratings and street reports are stored, and use them to recalibrate the dimensions the evidence shows are weak.
3. **Fill the biggest data gaps:** tree canopy, street lighting, sidewalk width.
4. **Fewer dimensions.** Every precedent that reached real users offers one to three choices; the study should show which of the twelve people actually use.
5. **Extend to the Bronx and Staten Island**, within the memory limits of the free server.

**Open questions.** Can a percentile rank of public records ever stand in for experience, or only start a conversation about it? How should a tool use police data without repeating its biases? Should the output be a route at all, or a map that walkers read for themselves?

---

## Repository

| Folder | Contents |
|---|---|
| `a-…` to `l-…` | The project page, one section per folder (with its images; the slide deck is in [`l-final-review-materials/slides/`](l-final-review-materials/slides/)) |
| [`src/`](src/) | The working app: web front end, Python route server, routing engine, data, tests |
| [`src/docs/`](src/docs/) | Technical documentation: architecture, methodology, data audits, deployment, build reports |

Large media (demo videos, poster PDFs, reviewer handouts, slide PDF) are attached to the [`colloquium-2` release](https://github.com/ElianMu/strollane/releases/tag/colloquium-2), not stored in the repository.

**Run it locally** (Python 3.11 or newer; no packages needed to run the server):

```bash
cd src
python3 server.py        # then open http://127.0.0.1:8080
```

Setup, tests and every feature in detail: [`src/docs/DEVELOPER_GUIDE.md`](src/docs/DEVELOPER_GUIDE.md).
