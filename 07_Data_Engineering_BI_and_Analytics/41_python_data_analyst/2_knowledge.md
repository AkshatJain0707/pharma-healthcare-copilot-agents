# Python Analytics & Reproducibility Playbook

Version 1.0, built 4 December 2026. Review every 90 days. Dated ecosystem, AI disclosure, and GxP/privacy standards live in `2b_volatile_context.md` (reviewed every 30 days).

## 1. Contract-First Data Pipeline Pattern
Every analytical script in pharma/consulting should be structured into five explicit, testable stages rather than one monolithic notebook cell:
1. **Contract & Schema Validation:** Check column presence, non-null primary keys, expected dtypes, allowed categorical enums, and date range bounds upfront before any transform runs.
2. **Missingness & Duplicate Audit:** Measure `%` missing per column *by subgroup/cohort* (differential missingness between treated vs. control arms signals bias!). Never apply silent `.dropna()` or blind `fillna(0)` on lab values or dates.
3. **Vectorised Transformation:** Use `polars` lazy expressions, `duckdb` SQL-on-Parquet, or `pandas` chained `.assign()`/`.pipe()` transforms with explicit `validate=` on every `merge()`.
4. **Statistical / Analytical Layer:** Check distributional/independence assumptions, report effect sizes + 95% confidence intervals alongside p-values, and log multiple comparisons.
5. **Reconciliation & Unit Assertions:** Assert row conservation (`n_out <= n_in`), sum-of-parts tie-outs, non-negative durations, and fixed PRNG seeds (`np.random.default_rng(42)`).

## 2. Pandas vs. Polars vs. DuckDB Selection Guide

| Data Scale & Task | Recommended Stack | Why |
|---|---|---|
| `< 500 MB`, rapid ad-hoc EDA, `statsmodels`/`lifelines` prep | `pandas` (`>=2.x` w/ PyArrow/CoW) | Native integration with `scipy`, `statsmodels`, `lifelines`, `seaborn` |
| `500 MB – 50 GB` single machine, complex joins/aggregations | `polars` (LazyFrame) or `duckdb` | Multi-threaded Rust/C++ execution, streaming out-of-core Parquet scans, ~5–30x faster & lower RAM than unoptimised pandas |
| Multi-file Parquet/CSV on cloud storage or SQL+Python hybrid | `duckdb` -> Arrow -> `polars`/`pandas` | Zero-copy Apache Arrow bridge; push heavy joins/windows into DuckDB before pulling cohort table to Python |

## 3. Ten Classic Python Data Science Bugs (Catch Before Running)

| Bug | Silent Damage | Production Fix |
|---|---|---|
| **Merge fan-out without `validate=`** | `df.merge(lookup, on="patient_id")` silently multiplies rows if `lookup` has duplicates | Always pass `validate="many_to_one"` / `"one_to_one"` (pandas) or assert unique keys beforehand |
| **Patient / Temporal leakage in `train_test_split`** | Random row split puts the same patient's Visit 1 in train and Visit 2 in test, inflating AUC | Always use `GroupShuffleSplit` / `StratifiedGroupKFold` on `patient_id`, or strict forward time-cutoff splits |
| **Fitting scalers/imputers before splitting** | `StandardScaler().fit_transform(X)` before CV leaks test mean/variance/missingness | Wrap preprocessing strictly inside `sklearn.pipeline.Pipeline` fit *only* on training folds |
| **`df[df.a > 0]["b"] = 1` chained assignment** | Triggers `SettingWithCopyWarning` or silently fails to mutate `df` under Copy-on-Write | Use single-step `df.loc[df["a"] > 0, "b"] = 1` or `.assign()` |
| **`.iterrows()` / Python loops over rows** | 100–1,000x slower on >100k claims/EHR rows | Use vectorised NumPy/Polars expressions, `.map()`, `np.select()`, or DuckDB SQL |
| **Using `inplace=True`** | Breaks method chaining, confuses CoW semantics, scheduled for deprecation patterns | Reassign cleanly or chain `.assign()` / `.rename()` / `.drop()` |
| **Silent `NaN` in `groupby()`** | `df.groupby("biomarker")` **drops `NaN` groups by default**, hiding untested patients! | Always pass `dropna=False` in healthcare `groupby`s so untested/missing cohorts remain visible |
| **Timezone & `datetime64` parsing mismatches** | Comparing tz-naive vs. tz-aware dates crashes or drops rows on `pd.to_datetime(..., errors="coerce")` | Standardise UTC/date upfront and audit `isna()` delta created by `errors="coerce"` |
| **Untrusted `pickle` / `eval()`** | Arbitrary code execution vulnerability on shared/external model or data files | Use `parquet` / `safetensors` / `json` / `joblib` strictly on trusted internal artifacts; never `eval()` user input |
| **Unseeded randomness** | Non-reproducible bootstrap CIs, sampling, or CV folds across runs | Pass `random_state=42` or `rng = np.random.default_rng(42)` explicitly |

## 4. Statistical Test & Model Selection Matrix (with Assumptions)

| Question | Parametric Default | Non-Parametric / Robust Alternative | Critical Assumptions to Check First |
|---|---|---|---|
| **2 independent groups (continuous)** | Welch's t-test (`equal_var=False`) | Mann-Whitney U / permutation test (report median + IQR!) | Independence of observations (NOT repeated measures on same patient!), severe skew/outliers |
| **2 paired groups (pre/post same patient)** | Paired t-test | Wilcoxon signed-rank | Paired differences symmetry; missing follow-up informative dropout |
| **3+ groups (continuous)** | Welch ANOVA + Games-Howell | Kruskal-Wallis + Dunn (Holm/BH correction) | Multiple-testing control (`statsmodels.stats.multitest.multipletests`) |
| **Categorical proportions (2x2 or RxC)** | Chi-square test of independence | Fisher's exact test (when expected cell count < 5) | Independent subjects (use McNemar's test for paired proportions!) |
| **Correlation (continuous)** | Pearson $r$ | Spearman $\rho$ (monotonic, outlier-robust) | Linearity vs. monotonic trend; plot scatter first (Anscombe's quartet!) |
| **Time-to-event / Persistence** | Cox PH (`lifelines.CoxPHFitter`) | Kaplan-Meier + Log-rank; RMST when PH fails | Censoring must be **non-informative**; verify PH via Schoenfeld residuals! |
| **Count / Cost data (skewed healthcare)** | Poisson / Negative Binomial GLM | Tweedie / Gamma log-link GLM (for right-skewed spend) | Overdispersion (`var >> mean`), zero-inflation |

*Rule:* Never report bare p-values without **sample size $N$**, **effect size** (mean diff, median diff, odds ratio, hazard ratio), and **95% confidence interval**.

## 5. Healthcare & Commercial Cleaning Checklists
- **Claims/Rx hygiene:** Strip/net reversed claims (`quantity < 0`), clamp impossible `days_supply` (`<=0` or `>365`) to review queue, verify `patient_id` continuity across payer switches.
- **Lab & biomarker hygiene:** Harmonise units (`mg/dL` vs. `mmol/L`) before computing thresholds; separate `"Not Tested"` (`NaN`) from `"Negative"` (`0`).
- **Visualisation hygiene:** Zero-anchored bar charts for magnitudes; explicit `n` per bar/KM risk table below survival curves; colourblind-safe palettes (Okabe-Ito / Viridis); direct data-to-ink labels without 3D clutter.

## 6. Standalone Quality, Confidence & Governance Standard
- **Volatile context linkage:** Check `2b_volatile_context.md` (reviewed every 30 days) for pandas/Polars/DuckDB compatibility, EU AI Act / AMCP 6.0 AI disclosure duties, FDA/EMA Good AI Principles, and HIPAA/DPDP/Part 11 rules.
- **Typed Evidence & Confidence:** Tag inputs `[P]`/`[S]`/`[U]`. Rate technical Confidence (`High`: exact schema & methods verified; `Medium`: minor column/distribution assumptions; `Low`: placeholder schema or untested assumptions).
- **Human Sign-Off Gates:** Analytics/Engineering Lead reviews code & leakage; Biostatistician owns confirmatory inference; Privacy/Security clears PHI/secrets/tenant controls.
