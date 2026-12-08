# City-bike-Visual-Analysis
A Visual Analysis of Weekday–Weekend Hotspots and Flows in NYC Bike Share

## Visualizations

### Web version (primary deliverable)

[Open the web version](https://lsy0421.github.io/City-bike-Visual-Analysis/). Each question page (Q1–Q4) presents the interactive D3 chart and its analysis, followed by expandable source code. The [findings page](docs/findings.html) summarizes the four comparisons.

The web pages embed the same D3 views as the notebook (`milestone4/q1.js`–`q4.js`), so both versions have the same interactions: an hour slider and comparison table for Q1 and Q2, and a station menu and detail table for Q3 and Q4.

### Jupyter notebook (reproducible version)

[milestone4/team17-m4.ipynb](milestone4/team17-m4.ipynb) contains the same questions, views, code and findings. To run it, from the repository root with Python 3.12:

```sh
python3.12 -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
python -m pip install -r milestone4/requirements.txt
python -m jupyter lab milestone4/team17-m4.ipynb
```

Then select **Kernel → Restart Kernel and Run All Cells**. More detail: [milestone4/README.md](milestone4/README.md).

### Rebuilding the web version

The web views are generated from the notebook code. After changing `milestone4/`, run `python docs/build_data.py` (same environment as the notebook) and commit `docs/`. To preview locally: `python -m http.server 8000 --directory docs`, then open http://localhost:8000.

## Data

Q1–Q4 use the [September 2026 Manhattan data and processing instructions](manhattan-data/README.md). Every included trip starts and ends within the Manhattan borough boundary. The earlier NYC-wide tables remain available in [processed/](processed/).

## Milestone history

Each milestone's submission is kept unchanged in the repository. [milestones/README.md](milestones/README.md) lists what was submitted for each milestone and where it is:

- **M1 proposal:** [milestones/m1.md](milestones/m1.md)
- **M2 data processing and design notes:** [milestones/m2.md](milestones/m2.md)
- **M3 first draft:** [milestones/m3.md](milestones/m3.md). The notebook is in [milestone3/](milestone3/), and the website as submitted is [archived online](https://lsy0421.github.io/City-bike-Visual-Analysis/m3/). The git tag `m3-submission` marks the exact M3 commit.
- **M4 (current):** [milestones/m4.md](milestones/m4.md) lists the changes made in response to the M3 feedback.

## AI use

We used two AI coding assistants. Every AI-generated change was reviewed by a team member before it was merged.

| Tool | Model | Used by | What it helped with |
|---|---|---|---|
| Codex (OpenAI) | not recorded | Xi Qiao | Manhattan data pipeline (`manhattan-data/`: processing, validation, documentation); D3 implementation of the Q1 and Q3 views; station-ID checks; first draft of the Milestone 3 notebook |
| Claude Code (Anthropic) | Claude Opus 5.5 | Shiyu Liu | D3 implementation of the Q2 and Q4 views; the web version (`docs/`); merging the notebook and web work; findings write-ups for Q2 and Q4 and the web pages; README and documentation edits |

**Work done by the team:** the research question and hypothesis; the scope (Manhattan, September 2026, Labor Day excluded, three-hour time windows); the visual-encoding design for each view ([Visualization_Design_Notes.md](Visualization_Design_Notes.md)); the choice of deliverable; and review and editing of all code and text.

**How we verified AI-assisted work:**
- The data pipeline runs automated checks ([validation.json](manhattan-data/data/processed/validation.json)): all five monthly files read, row counts, hourly shares summing to one, net-flow definition, disjoint time windows, and reconciled exclusion counts ([audit.json](manhattan-data/data/processed/audit.json)).
- Every number quoted in the findings was recomputed independently with pandas from the processed CSV tables.
- The notebook was executed end to end without errors.
- Every view was checked in a browser: rendering, hover, sliders, station menus, and the browser console for errors.
- The web version and the notebook were cross-checked to show identical values.

## Group Details

- **Team name:** team17
- **Group members:**
  - Xi Qiao (`xq816`)
  - Shiyu Liu (`sl13528`)

## Problem Statement and Background

### Research Question

This project examines how Citi Bike usage in New York City differs between weekdays and weekends. We compare where rides concentrate (hotspots) and how riders travel between locations (flows).

Our working hypothesis is that weekday riding is primarily driven by commuting, with sharper peaks, more predictable travel directions, and greater activity around business districts. Weekend riding is expected to be more leisure-oriented, spread throughout the day, and directed toward parks and waterfronts, with a higher share of casual riders.

### Why This Matters

Bike share is an important part of New York City's transportation system, and its usage patterns reflect the city's daily rhythms. Citi Bike trip data lets us examine how those patterns change between weekdays and weekends.

The findings may also inform system operations. If demand shifts to different locations on weekends, bike rebalancing—the movement of bikes from full stations to empty ones—and station planning may need to account for day-of-week differences.

This question is well suited to visualization because it combines time, geography, and network flows, patterns that are difficult to identify in tables alone.

### Context

Citi Bike launched in 2013 and is operated by Lyft under an agreement with the New York City Department of Transportation. The network covers large parts of Manhattan, Brooklyn, Queens, the Bronx, and Jersey City and Hoboken. Data for the New Jersey service area is published in separate files.

Riders are classified as **members** (annual subscribers, who may be more likely to commute) or **casual riders** (single-ride or day-pass users, who may be more likely to be tourists or occasional riders).

The system offers classic bikes and e-bikes. Because bikes are docked at stations, trips between stations affect where bikes are available across the network.

## Dataset

### Citi Bike Trip History Data

This study focuses on trips that started between **September 1 and September 30, 2026**. We will use Citi Bike trip history data for September 2026, available from the [official Citi Bike System Data website](https://citibikenyc.com/system-data).
