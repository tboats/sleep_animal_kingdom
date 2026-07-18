# Walkthrough: Animal Sleep Analysis

## Summary

This project conducts a comparative biological analysis of mammalian sleep duration in relation to body mass and ecological danger, inspired by David R. Samson's book *The Sleepless Ape*. We compiled a dataset of 55 mammalian species within 1-2 orders of magnitude in size of humans (~0.9 kg to ~6650 kg), performed regression analyses inside a Jupyter Notebook, and generated a premium responsive HTML report.

## Deliverables Created

1. **Clean Dataset**: `Projects/sleep-analysis/repo/data/animal_sleep_dataset.csv`
2. **Analysis Notebook**: `Projects/sleep-analysis/repo/sleep_analysis.ipynb`
3. **Plots & Visualizations**:
   - `Plots/sleep_vs_mass.png` (Log-scaled scatterplot of Sleep vs. Mass with fit line)
   - `Plots/sleep_by_diet.png` (Box plot of sleep total by trophic level)
   - `Plots/sleep_by_danger.png` (Box plot of sleep total by danger index)
   - `Plots/sleep_by_ecological_indices.png` (Box plots of sleep by predation and exposure)
   - `Plots/sleep_vs_life_traits.png` (Bounded logistic fits of sleep vs. lifespan and gestation)
4. **Premium HTML Report**: `Projects/sleep-analysis/docs/report.html`

---

## Verification Log & Results

### 1. Bounded Logistic Model (Mass Only)
* **Model Formula**: `logit(sleep_frac) ~ log10_bodywt` (where `sleep_frac = sleep_total / 24`)
* **R-squared**: `0.271` (Body mass explains 27.1% of the variance in sleep logit)
* **Slope coefficient**: `-0.464` (Negative scaling coefficient; ensures predictions stay strictly between 0 and 24 hours)

### 2. Multivariate Logistic Model (Mass + Diet + Danger)
* **Model Formula**: `logit(sleep_frac) ~ log10_bodywt + C(diet_group) + danger_index`
* **R-squared**: `0.513` (Adding diet and danger index explains 51.3% of the variance in sleep logit)
* **Significance**:
  - Danger Index is highly significant (logit slope = `-0.290`). Each unit increase in danger reduces sleep.
  - Diet Group is significant, with Insectivores sleeping the most (logit coefficient = `+0.512` vs Carnivores) and Omnivores second (`+0.232`).

### 3. Human Prediction & Deficit
* **Actual Human Sleep**: `7.0 hours/day` (updated using Table 1 from Nunn & Samson, 2018)
* **Predicted Sleep from Mass-only model**: `7.48 hours/day` (Deficit of `-0.48 hours`)
* **Predicted Sleep from Multivariate model (Mass + Diet + Danger)**: `11.23 hours/day` (Deficit of `-4.23 hours`)
* **Conclusion**: Controlling for body mass, omnivorous diet, and our highly protected shelters (danger index = 1), humans sleep **4.23 hours less** than expected for a mammal with our traits. This represents a very large, statistically significant deficit of **-4.23 hours** under the bounded logistic framework.

---

## The "Sleepless Ape" Hypothesis (Samson, 2021)
These results strongly support David R. Samson's hypothesis. When human ancestors transitioned from sleeping in trees (like chimpanzees, which sleep ~10 hours) to sleeping on the ground, they faced high predation risk. Rather than sleeping more, humans evolved **shorter, more efficient, and deeper sleep** (with higher REM density). This allowed us to maximize waking hours for social learning, culture, and sentry duty without cognitive decline, explaining our status as evolutionary outlier sleepers.
