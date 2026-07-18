---
name: "sleep-analysis"
version: "0.1.0"
status: "active"
created: "2026-07-17"
goal: "Analyze animal sleep behavior in relation to body mass and other features, producing a Python notebook and an HTML report."
deadline: "2026-07-20"
downstream: []
dod:
  - "Complete dataset compiled with sleep hours, mass, and groupings of animals within 1-2 orders of magnitude of humans"
  - "Scatterplot of sleep hours vs mass with color-coding by group and a statistical fit"
  - "Analysis of additional features explaining sleep differences (e.g. trophic level, sleep exposure, life span)"
  - "Jupyter notebook (.ipynb) containing the complete data retrieval, cleaning, and modeling"
  - "Stunning, premium HTML report containing the final visualizations and conclusions"
active_plan: "artifacts/plans/plan-2026-07-17-sleep-analysis.md"
strategy: ~
roadmap: ~
csa:
  spec_threshold: 90
  doc_threshold: 50
  doc_gate: soft
has_rules: false  # DEPRECATED v1.6.2 — kept for backward compat
last_reviewed: "2026-07-17"
tags: ["biology", "data-analysis", "sleep"]
milestones: []
---

# Project: sleep-analysis

## Goal

Compile and analyze sleep behavior (typical sleep hours) vs. body mass and other features (trophic level, sleep exposure, etc.) for animals within 1-2 orders of magnitude of human mass. Deliver a Jupyter notebook and a premium HTML report.

## Scope

- **In-Scope**:
  - Mammals/other creatures within 1-2 orders of magnitude of human mass (~0.8 kg to ~8000 kg, centered around human ~80 kg). Let's target creatures ranging from ~1 kg (e.g. small rabbits, large rodents) up to ~1000 kg (large mammals like horses, cows) or up to 8000 kg (elephants).
  - Sleep parameters: average sleep time (hours/day).
  - Comparative analysis of humans vs. other animals.
  - Scatterplot of sleep time vs. mass, log-scaled mass, colored by mammalian group/order, with statistical fits.
  - Investigation of features explaining differences (e.g. diet/trophic level, predation risk, sleep exposure).
  - Python notebook (`sleep_analysis.ipynb`) and static responsive HTML report.
- **Out-of-Scope**:
  - Very small insects or extremely large whales far beyond the size range.
  - Sleep physiology/EEG analysis (only gross sleep duration).

## Definition of Done

- A clean CSV dataset under `Projects/sleep-analysis/repo/data/` or compiled programmatically.
- Scatterplot with log-transformed mass, color-coded by taxonomic group, with a fitted regression model (e.g., ordinary least squares or phylogenetic generalized least squares if simple, or simple log-linear fit).
- Statistical analysis of other covariates (e.g. predation risk, trophic level) showing their significance.
- Fully running Jupyter notebook `Projects/sleep-analysis/repo/sleep_analysis.ipynb`.
- Self-contained, responsive, beautifully styled HTML report generated at `Projects/sleep-analysis/docs/report.html` (or in `Projects/sleep-analysis/repo/`).

## Links

- Backlog: [backlog.md](file:///Users/tboats/Documents/Code/biology/sleep_animal_kingdom/Projects/sleep-analysis/artifacts/tasks/backlog.md)
- Sessions: [sessions/](file:///Users/tboats/Documents/Code/biology/sleep_animal_kingdom/Projects/sleep-analysis/sessions/)
