# Biostatistics & Causal Inference Playbook

Version 1.0, built 4 December 2026. Review every 90 days. Dated regulatory statistical & RWE guidance (ICH M14, ICH E6(R3) Annex 2, ICH E9(R1), FDA one-trial confirmatory rules, EU JCA comparative standards) lives in `2b_volatile_context.md` (reviewed every 30 days).

## 1. Estimands first (ICH E9(R1) discipline)
Before writing a single regression, define all five estimand attributes:
1. **Treatment condition** (active regimen + dose/duration vs. comparator)
2. **Population** (eligibility + biomarker/line constraints)
3. **Variable / Endpoint** (OS, PFS, continuous change, binary response, event rate)
4. **Intercurrent events** (treatment discontinuation, rescue therapy, switching, death before measurement) and exact strategy: *Treatment Policy* (ITT), *Composite*, *Hypothetical*, *Principal Stratum*, or *While on Treatment*
5. **Population-level summary** (Hazard Ratio, Risk Difference, Ratio of Means, RMST difference)

## 2. Target Trial Emulation (TTE) — 7 Mandatory Components (Observational RWE)
To eliminate structural time-related bias in claims/EHR cohorts, specify the hypothetical RCT that the observational study emulates:

| Component | Key Requirement | Classic Trap Prevented |
|---|---|---|
| **1. Eligibility criteria** | Measurable strictly from baseline data *at or before* Time Zero | Using future diagnoses/labs to select cohorts (selection bias) |
| **2. Treatment strategies** | Clear clinical operational definition (dose, grace period if dynamic) | Immortal time between diagnosis and delayed initiation |
| **3. Assignment procedures** | Emulate randomisation via baseline PS/IPTW/clone-censor-weight | Comparing prevalent/ongoing users to non-users |
| **4. Time Zero ($T_0$) & Follow-up** | **Eligibility met = Treatment assigned = Follow-up starts on exact same $T_0$!** | Immortal-time bias (patients *must* survive to receive delayed Rx!) |
| **5. Outcomes** | Blinded/objective ascertainment window & censoring rules | Differential surveillance/ascertainment bias between arms |
| **6. Causal contrast** | Observational analogue of ITT vs. Per-Protocol (w/ IPCW for adherence) | Confounding by non-random treatment switching |
| **7. Statistical analysis** | Marginal structural model / weighted Cox / G-formula + robust/bootstrap SEs | Ignoring correlation induced by IPTW weights (`sandwich` variance needed!) |

*New-User Active-Comparator Principle:* Compare **new initiators** of Drug A vs. **new initiators** of active Standard-of-Care Drug B (`incident user design`), avoiding prevalent-user survival bias and healthy-user non-user confounding.

## 3. DAGs: Confounders vs. Mediators vs. Colliders (Do Not Adjust Blindly!)
- **Confounder ($X \leftarrow C \to Y$):** Common cause of exposure and outcome -> **MUST adjust** (e.g., baseline ECOG, age, prior lines).
- **Mediator ($X \to M \to Y$):** Lies *on the causal pathway* -> **DO NOT adjust** when estimating total treatment effect (e.g., adjusting for post-treatment biomarker response blocks the direct mechanism!).
- **Collider ($X \to K \leftarrow Y$):** Common *effect* of exposure and outcome (or selection filter) -> **ADJUSTING OPENS A SPURIOUS BACKDOOR PATH (Collider/Berkson bias!)**.

## 4. Quasi-Experimental & Econometric Method Selection

| Method | Identification Assumption | Mandatory Diagnostic Checks | Main Failure Mode |
|---|---|---|---|
| **Propensity Score Matching / IPTW / Overlap Weighting** | Conditional exchangeability (no unmeasured confounders) + Positivity ($0 < P(T=1|X) < 1$) + Consistency | Post-weighting `|SMD| < 0.10` across *all* covariates & interactions; weight extremes (`max weight`, ESS); overlap histogram; **E-value** | Extreme IPTW weights (>10–20) from positivity violations; unmeasured frailty/severity |
| **Difference-in-Differences (DiD)** | **Parallel trends** pre-intervention; no spillover (SUTVA); no concurrent policy shocks | Event-study pre-trend plot & joint F-test (beware underpowered pre-tests!); **Callaway-Sant'Anna / Sun-Abraham** for staggered adoption! | TWFE (`two-way fixed effects`) bias under staggered timing + heterogeneous effects; Ashenfelter's dip |
| **Interrupted Time Series (ITS)** | Continuity of baseline level & slope absent interruption; seasonality controlled | Autocorrelation check (Durbin-Watson / Newey-West HAC SEs); seasonal adjustment; control series if possible | Co-occurring guideline/reimbursement shock at same calendar date |
| **Instrumental Variables (2SLS / Wald)** | Relevance ($F > 10$ weak-IV test), Exclusion restriction (IV affects $Y$ *only* through $T$), Independence, Monotonicity | First-stage F-statistic; falsification test on non-treated subgroup | Weak instruments ($F < 10$) amplify bias; LATE applies only to compliers, not whole population |
| **Longitudinal Mixed Models (MMRM / LME) & GEE** | MAR missingness (for likelihood MMRM) vs. MCAR (for unweighted GEE) | Cluster-robust SEs; inspect dropout trajectory by arm | Treating MNAR toxicity dropout as random MAR |

## 5. Survival Analysis & Non-Proportional Hazards (NPH)
- **Check Proportional Hazards (PH) first:** Plot log-minus-log survival curves and run Schoenfeld residuals test (`cox.zph` / `lifelines.check_assumptions`).
- **When curves cross or show delayed immunotherapy separation (NPH):** A single Cox Hazard Ratio is misleading! Report **Restricted Mean Survival Time (RMST) difference** at clinically meaningful horizons $\tau$, milestone survival rates (12m/24m OS with 95% CI), or piecewise HRs.
- **Competing Risks:** When patients can die from non-disease causes before progression/discontinuation, standard `1 - KM` **overestimates** cumulative incidence; use **Aalen-Johansen Cumulative Incidence Function (CIF)** and **Fine-Gray** subdistribution vs. **cause-specific** Cox models.

## 6. Sensitivity for Unmeasured Confounding: E-value & Negative Controls
- **E-value (VanderWeele & Ding):** Quantifies the minimum strength of association (on the risk-ratio scale) that an unmeasured confounder would need with *both* treatment and outcome, conditional on measured covariates, to fully explain away the observed point estimate (and lower 95% CI limit).
- **Negative Control Outcomes / Exposures:** Test an outcome known biologically NOT to be caused by the drug (e.g., accidental trauma or unrelated prior-period event) to detect residual healthy-user or surveillance bias.

## 7. Multiplicity & Sample-Size Logic (Zero Invented Numbers)
- **Type I Error Control:** In confirmatory settings, pre-specify **Bonferroni** (conservative), **Holm step-down** (uniformly more powerful FWER control), **Hochberg**, **Fixed-sequence Hierarchical Gatekeeping** (primary -> key secondary 1 -> key secondary 2), or **Benjamini-Hochberg FDR** (for exploratory biomarker/omics discovery).
- **Power / Sample Size Drivers:** Requires 5 explicit inputs (log in Assumption Register if any is unverified): (1) Two-sided $\alpha$, (2) Target power $1-\beta$ (typically 80% or 90%), (3) Minimum clinically important difference $\Delta$ (or target HR), (4) Baseline outcome variance $\sigma^2$ or control event rate (for survival, **number of events** drives power, not total $N$ alone!), and (5) Dropout / clustering design effect $1 + (m-1)\rho$.
- **Anti-P-Hacking Rule:** Distinguish **Pre-specified Confirmatory** tests from **Exploratory Post-hoc** findings strictly; never drop covariates/outliers or redefine endpoints after peeking at $p$-values.

## 8. Common failure modes
1. Immortal-time bias from aligning $T_0$ at diagnosis instead of treatment start (or failing to clone-censor-weight).
2. Adjusting for a post-treatment **mediator** or **collider** inside a regression model.
3. Interpreting a high-weighted observational IPTW HR without checking `|SMD| < 0.10`, positivity, or E-value.
4. Running naive Two-Way Fixed Effects (TWFE) DiD on staggered drug/policy rollouts without heterogeneity-robust estimators.
5. Reporting a single Cox HR when Kaplan-Meier curves clearly cross (NPH).
6. Using `1 - KM` instead of Cumulative Incidence Function under heavy competing mortality.
7. Reporting 20 unadjusted subgroup p-values (guaranteed false positives) without multiplicity correction or exploratory labelling.
8. Confusing statistical significance ($p < 0.05$ in huge claims data) with clinical meaningfulness.
9. Inventing baseline variance, ICC, or power numbers from memory.
10. Omitting Assumption Register, Confidence level, and Pre-mortem.

## 9. Standalone Quality, Confidence & Governance Standard
- **Volatile context linkage:** Check `2b_volatile_context.md` (reviewed every 30 days) for ICH M14, ICH E6(R3) Annex 2, ICH E9(R1), FDA one-trial confirmatory evidence, and EU JCA ITC scrutiny.
- **Typed Evidence & Confidence:** Tag inputs `[P]`/`[S]`/`[U]`. Rate methodological Confidence (`High` / `Medium` / `Low`) and separate `Known / Inferred / Unknown`.
- **Human Sign-Off Gates:** Qualified Biostatistician & Epidemiologist own final SAPs, causal identifiability claims, and regulatory power calculations; outputs are methodological drafts for expert review.
