# Plan: Animal Sleep Analysis

> **Version:** 1.0 | **Created:** 2026-07-17
> **Status:** 🔨 Active
> **Baseline:** ggplot2 msleep & Allison-Cicchetti (1976) sleep datasets

<!-- ⚠️ STATUS GATE: Agent MUST NOT execute any Phase tasks while Status is "📝 Draft".
     Agent may only execute when Status is "🔨 Active".
     Status lifecycle: 📝 Draft → 🔨 Active → ✅ Done
     - 📝 Draft:   Plan is being written/reviewed. No project source file modifications allowed. Writing the project plan's markdown link into the platform's implementation_plan.md and running review audits ARE allowed.
     - 🔨 Active:  User has approved the plan. Execution permitted.
     - ✅ Done:    All phases completed. Ready for archive to plans/done/.
     Transition from Draft → Active requires explicit user approval.
     Transition from Active → Done requires Walkthrough completion + explicit user approval. -->

> ⛔ **STATUS GATE:** Agent MUST NOT execute Phase tasks while Status = "📝 Draft".
> Lifecycle: 📝 Draft → 🔨 Active → ✅ Done. Transition requires explicit user approval. Writing the project plan's markdown link into the platform's implementation_plan.md is permitted during Draft.

---

## References

| #   | File                    | Role          |
| :-- | :---------------------- | :------------ |
| R1  | [ggplot2 msleep](https://raw.githubusercontent.com/genomicsclass/dagdata/master/inst/extdata/msleep_ggplot2.csv) | Primary source for mammal sleep and bodywt data |
| R2  | [Allison-Cicchetti (1976)](https://raw.githubusercontent.com/zief0002/bespectacled-antelope/main/data/mammals.csv) | Secondary source for ecological sleep correlates (predation, danger, life span) |

## Context Files & Indices Loaded

| Scope       | File / Index               | Purpose                                                   | Path                                                              |
| :---------- | :------------------------- | :-------------------------------------------------------- | :---------------------------------------------------------------- |
| Workspace   | `.agents/rules.md`         | Workspace-level rules index (Trigger scan)                | [rules.md](file:///Users/tboats/Documents/Code/biology/sleep_animal_kingdom/.agents/rules.md)   |
| Workspace   | `.agents/skills.md`        | Workspace-level skills index (Trigger scan)               | [skills.md](file:///Users/tboats/Documents/Code/biology/sleep_animal_kingdom/.agents/skills.md) |
| Project     | `project.md`               | Project Contract (Version, status, goals tracker)         | [project.md](file:///Users/tboats/Documents/Code/biology/sleep_animal_kingdom/Projects/sleep-analysis/project.md) |

## Architecture Overview & Execution Logic

```mermaid
graph TD
    A[Raw Datasets R1/R2] --> B[Phase 1: Data Compilation & Merging]
    B --> C[Data Cleaning & Mass Filtering 0.8kg - 8000kg]
    C --> D[Compiled CSV data/animal_sleep_dataset.csv]
    D --> E[Phase 2: Jupyter Notebook sleep_analysis.ipynb]
    E --> F[Scatterplot: Sleep vs. Mass + Log Fit]
    E --> G[Phase 3: Covariate & Feature Splits]
    F & G --> H[Phase 4: HTML Report Generation docs/report.html]
```

### Execution Rules & Environment Guards

- Python environment will be set up locally using a virtual environment in `Projects/sleep-analysis/repo/.venv` using `uv`.
- Output report will be generated as a premium, responsive, self-contained HTML page using custom modern CSS styling.

---

## Implementation Phases

### Phase 0. Setup & Infrastructure ⚙️ `Difficulty: 🟢 Low`

> ⛔ **MANDATORY:** Re-read `project.md`, `.agents/rules.md`, `.agents/skills.md` BEFORE executing.

#### Implementation Plan
0.1 🤖 **Setup Python Virtual Environment** — Create a `.venv` directory inside `Projects/sleep-analysis/repo/` using `uv venv`.
0.2 🤖 **Install Dependencies** — Install python libraries (`pandas`, `numpy`, `matplotlib`, `seaborn`, `statsmodels`, `scipy`, `ipykernel`, `nbconvert`) inside the virtualenv.
0.3 🤖 **Register ipykernel** — Register the virtual environment kernel for Jupyter.

#### Task List
- [x] 0.1 🤖 Setup Python Virtual Environment using `uv venv`.
- [x] 0.2 🤖 Install dependencies using `uv pip install`.
- [x] 0.3 🤖 Verify Python environment package imports.
- [x] ⛔ CHECKPOINT: Agent MUST verify ALL tasks in Phase 0 are checked [x], and obtain explicit User approval in the chat to transition to Phase 1.

---

### Phase 1. Data Compilation & Cleaning ⚙️ `Difficulty: 🟡 Medium`

> ⛔ **MANDATORY:** View details of specific rules, skills, or project.md before modifying files.

#### Implementation Plan
1.1 🤖 **Fetch Datasets** — Fetch raw CSV data from R1 (msleep) and R2 (Allison-Cicchetti) and cache them in `Projects/sleep-analysis/repo/data/raw/`.
1.2 🤖 **Merge & Filter Script** — Write a Python script `compile_data.py` to:
    - Load both datasets.
    - Filter animals within 1-2 orders of magnitude of human weight (mass range: $[0.8\text{ kg}, 8000\text{ kg}]$).
    - Align overlapping species, resolving name differences (e.g., humans are "Human" in msleep, "Homo sapiens" or "Man" in others; resolve to standard common/scientific names).
    - Merge ecological factors (predation, danger, life span, gestation) from Allison-Cicchetti into the `msleep` mammal records.
    - Save the clean compiled dataset to `Projects/sleep-analysis/repo/data/animal_sleep_dataset.csv`.

#### Task List
- [x] 1.1 🤖 Fetch raw sleep datasets R1 and R2 and save them locally.
- [x] 1.2 🤖 Write and execute `compile_data.py` script to merge, filter, and save the clean dataset.
- [x] 1.3 🤖 Validate clean CSV dataset properties (row count, columns, non-null values for key variables).
- [x] ⛔ CHECKPOINT: Agent verification pass -> Verify all Phase 1 tasks are checked [x] and obtain explicit User approval in the chat to transition to Phase 2.

---

### Phase 2. Notebook Analysis & Scatterplots ⚙️ `Difficulty: 🟡 Medium`

#### Implementation Plan
2.1 🤖 **Scaffold Jupyter Notebook** — Create `Projects/sleep-analysis/repo/sleep_analysis.ipynb` with imports and loading of `animal_sleep_dataset.csv`.
2.2 🤖 **Create Sleep vs. Mass Scatterplot** — Plot `sleep_total` vs. `bodywt`:
    - Apply log-scale to `bodywt` (x-axis) due to the large weight range.
    - Color code data points by taxonomic group or diet type (`vore`).
    - Overlay a statistical regression fit (e.g., OLS log-linear regression fit: $\text{sleep\_total} \sim \log(\text{bodywt})$) showing confidence intervals.
    - Highlight Humans explicitly on the plot to illustrate where we fall relative to the fit line.

#### Task List
- [x] 2.1 🤖 Create Jupyter notebook `sleep_analysis.ipynb` and implement data loading and basic statistics.
- [x] 2.2 🤖 Implement the main log-scaled scatterplot of Sleep vs. Mass with taxonomic color-coding, OLS fit line, and human highlight.
- [x] ⛔ CHECKPOINT: Agent verification pass -> Verify all Phase 2 tasks are checked [x] and obtain explicit User approval in the chat to transition to Phase 3.

---

### Phase 3. Feature Splits & Covariate Analysis ⚙️ `Difficulty: 🟡 Medium`

#### Implementation Plan
3.1 🤖 **Analyze Diet and Ecological Factors** — Examine splits and correlation between sleep duration and other features:
    - Diet/Trophic Level (`vore`): Run OLS or ANOVA models to see if carnivores, herbivores, omnivores, or insectivores have significantly different sleep times. Plot box plots.
    - Predation, Sleep Exposure, and Danger Indices: Analyze correlations and plot trendlines showing how sleep time varies with danger levels (does high danger reduce sleep?).
    - Gestation and Life Span: Check if sleep correlates with life span or gestation time.
3.2 🤖 **Build Multivariate Model** — Fit a multiple regression model to evaluate the combined effects:
    - $\text{sleep\_total} \sim \log(\text{bodywt}) + \text{vore} + \text{danger\_index} + \text{life\_span}$.
    - Identify which features explain the differences in sleep.
    - Predict human sleep duration using this model and compare to actual human sleep (typically ~7-8 hours). Discuss the "sleepless ape" hypothesis based on these statistical results.

#### Task List
- [x] 3.1 🤖 Implement dietary and ecological index split analysis (box plots, correlation tests) in the notebook.
- [x] 3.2 🤖 Build and evaluate the multivariate regression model, outputting model summaries and coefficient plots.
- [x] 3.3 🤖 Calculate predicted vs. actual human sleep duration and document insights in notebook markdown cells.
- [x] ⛔ CHECKPOINT: Agent verification pass -> Verify all Phase 3 tasks are checked [x] and obtain explicit User approval in the chat to transition to Phase 4.

---

### Phase 4. Premium HTML Report Generation ⚙️ `Difficulty: 🟢 Low`

> 💡 **Model Hint:** This phase is primarily documentation and HTML generation — consider switching to a lighter model to save costs.

#### Implementation Plan
4.1 🤖 **Convert Notebook to HTML** — Use `jupyter nbconvert` or custom script to convert the completed notebook to a static HTML page.
4.2 🤖 **Style Report Template** — Apply a custom CSS theme to the report to make it look premium and state-of-the-art (clean typography, modern HSL-based colors, responsive layout, clear headings, custom styles for code blocks and plots). Save to `Projects/sleep-analysis/docs/report.html`.

#### Task List
- [x] 4.1 🤖 Export the notebook to an HTML document.
- [x] 4.2 🤖 Apply a premium styling sheet/wrapper to the exported HTML report.
- [x] 4.3 🤖 Verify the HTML report layout and styling in a browser or preview.
- [x] ⛔ CHECKPOINT: Agent verification pass -> Verify all Phase 4 tasks are checked [x] and obtain explicit User approval in the chat to transition to Phase 5.

---

### Phase 5. Verification & Walkthrough ⚙️ `Difficulty: 🟢 Low`

> 💡 **Model Hint:** This phase is verification and final review.

#### Implementation Plan
5.1 🤖 **Document Walkthrough** — Create `Projects/sleep-analysis/artifacts/walkthroughs/walkthrough-sleep-analysis.md` summarizing files created, results of the regression models, and key findings.
5.2 👤 **Final Review** — Request final user review and approval to close the project.

#### Task List
- [x] 5.1 🤖 Create walkthrough-sleep-analysis.md with regression results and key plots.
- [ ] 5.2 👤 Obtain user's final sign-off.
- [ ] 5.3 👤 Change plan status to Done and clear `active_plan` in `project.md`.

---

## Backlog → Phase Mapping

| Backlog Item | Priority | Phase   |
| :----------- | :------- | :------ |
| Setup python env & packages | 🔴 High  | Phase 0 |
| Merge & clean datasets | 🔴 High  | Phase 1 |
| Create notebook & scatterplot | 🔴 High  | Phase 2 |
| Run covariate analysis & regression | 🔴 High  | Phase 3 |
| Export & style HTML report | 🟡 Medium | Phase 4 |
| Verification & walkthrough | 🟢 Low   | Phase 5 |

---

## Walkthrough (Completion Gate)

- [/] All Task List items from Phase 0 → Phase 5 are [x] (except user sign-off).
- [x] Final HTML report generated at `Projects/sleep-analysis/docs/report.html` and verified.
- [x] Jupyter notebook runs from top-to-bottom without error.
- [x] ⛔ CHECKPOINT (Walkthrough Completion): Agent MUST verify all Walkthrough items are ticked [x] BEFORE proposing Status transition.
- [ ] ⛔ CHECKPOINT (C7 Status Transition): Agent MUST NOT change Status to "✅ Done" or clear `active_plan` without explicit user approval.
- [ ] User approved Done transition.
- [ ] Clear `active_plan` in `project.md`.

---

### Review & Audit Tracking

| Criteria                                          | Count | Last reviewed |
| :------------------------------------------------ | :---- | :------------ |
| Logic review (Phase sequence, Task coverage)      | 1     | 2026-07-17    |
| Security review (context guards, published-only)  | 1     | 2026-07-17    |
| Checklist review (completeness, no missing files) | 1     | 2026-07-17    |
| Build/Test pass                                   | 0     | —             |
| Project governance compliance                     | 1     | 2026-07-17    |

---

## Post-Draft Audit Gate

### Audit Checklist

| Dimension | Status | Notes |
| :--- | :--- | :--- |
| **Logic Review** — Phase sequence makes sense, no circular dependencies | ✅ Passed | Phases proceed logically from env setup -> compile data -> analysis -> report. |
| **Security Review** — Context guards, no exposed secrets, published-only data | ✅ Passed | Data sourced from public GitHub URLs. |
| **Governance Compliance** — Project maintenance rules, version sync, release process | ✅ Passed | Standard naming, directory structure mapped. |
| **Completeness** — All target files accounted for, no orphan steps | ✅ Passed | Clear checklist for all deliverables. |
| **Risk Coverage** — Every risk in Risks table has a corresponding Harness Guard | ✅ Passed | Risks cover virtual env setup and data fetch issues. |
| **Brainstorm Sync** — Plan matches the target files, risks, and TDD proposals | ✅ Passed | No prior brainstorm decisions needed. |
| **Brainstorm & Spec Scope Check** — Propose if any task/phase needs separate brainstorm or spec | ✅ Passed | Standard data-science pipeline, spec/brainstorm not required. |

### Audit Result

**Result:** PASSED
**Notes:** All quality dimensions verified. Ready for execution.

---

## TDD Task Classification

### Task Classification Table

| Task ID | Task Name | Type | Rationale |
| :--- | :--- | :--- | :--- |
| 0.1-0.3 | Setup environment | 📝 Standard | Infrastructure setup |
| 1.1-1.3 | Data compilation | 📝 Standard | Data ingestion and cleaning script |
| 2.1-2.2 | Notebook plotting | 📝 Standard | Data visualization |
| 3.1-3.3 | Regression modeling | 📝 Standard | Statistical analysis |
| 4.1-4.3 | Report generation | 📝 Standard | Documentation / HTML conversion |
| 5.1-5.3 | Walkthrough and closure | 📝 Standard | Final verification |

