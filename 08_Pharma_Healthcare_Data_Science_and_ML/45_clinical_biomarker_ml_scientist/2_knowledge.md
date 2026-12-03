# Precision Medicine & Biomarker ML Playbook

Version 1.0, built 4 December 2026. Review every 90 days. Dated FDA AI credibility, CDx, SDTMIG 3.4, and BIOSECURE genomic rules live in `2b_volatile_context.md` (reviewed every 30 days).

## 1. Prognostic vs. Predictive Biomarkers (The Most Expensive Confusion in Oncology ML)

| Biomarker Type | What It Measures | Study Design Required | Strategic / CDx Mistake if Confused |
|---|---|---|---|
| **Prognostic** | Baseline clinical outcome *independent of treatment* (e.g., high baseline ctDNA -> worse OS on *both* Drug A and SoC) | Single-arm OR multi-arm cohort | Treating a single-arm survival classifier as a "Drug A responder signature" when Drug A has identical relative HR in both biomarker+ and biomarker- patients! |
| **Predictive** | **Differential treatment effect** ($H_0: \beta_{\text{treatment} \times \text{biomarker}} = 0$) | **Two-arm RCT (or carefully emulated TTE comparator)** | Selecting patients for a trial without checking interaction—excluding biomarker- patients who still benefit, or failing Phase 3 confirmatory testing |

*Mandatory Test:* Always fit outcome model with `treatment + biomarker + (treatment * biomarker)` + baseline prognostic covariates, and plot subgroup Kaplan-Meier curves for **all 4 cells** (Treated BM+, Treated BM-, Control BM+, Control BM-).

## 2. Nested Cross-Validation for $p \gg n$ Omics Data (Zero Leakage)
In transcriptomics, proteomics, or radiomics where features $p \approx 2,000\text{–}50,000$ far exceed patients $n \approx 50\text{–}300$:
- **Catastrophic Bug:** Selecting top 50 differentially expressed genes (`t-test` / `limma` / `LASSO`) on all $n$ samples, *then* running 5-fold CV on the 50 selected features produces fake `0.90+` AUCs even on pure random Gaussian noise!
- **Mandatory Nested CV Protocol:**
  1. **Outer Loop** (e.g., 5- or 10-fold stratified/grouped by `patient_id` & `site_id`, or **Leave-One-Site-Out CV** to test batch transportability): strictly untouched during preprocessing/tuning.
  2. **Inner Loop** (inside *each* outer training fold): fit variance filtering, quantile/TPM scaling, `ComBat`/batch adjustment, CoxNet/LASSO/mRMR feature selection, and hyperparameter tuning *exclusively* on the outer-train split.
  3. **Feature Stability Audit:** Record Jaccard similarity / bootstrap selection frequency across outer folds—a signature whose genes swap completely across folds is unstable noise!
  4. **Incremental Clinical Value:** Always benchmark `Clinical Variables Alone` vs. `Biomarker Alone` vs. `Clinical + Biomarker` (delta C-index, Integrated Brier Score, Net Reclassification).

## 3. Batch Effects, Specimen Handling & Confounding Traps
- **Site/Batch Confounding:** If 80% of responders came from Hospital A (sequenced in Run 1) and 80% of non-responders from Hospital B (Run 2), any ML model learns **hospital batch noise**, not tumour biology! Audit batch-by-outcome contingency tables upfront.
- **Pre-analytical Artifacts:** Sample fixation (FFPE vs. fresh frozen), RNA integrity (RIN), cold-ischemia time, and ctDNA tumour fraction frequently correlate with disease burden and batch.
- **Pathology WSI / Imaging:** Always split at **patient/slide level**, never patch level (adjacent tiles from one slide in train and test causes severe memorisation!).

## 4. Survival ML Evaluation (Beyond Static Classification)
Do **not** binarise censored survival data into `alive at 12m` by dropping early-censored patients (introduces bias!). Use proper survival losses/metrics:
- **Models:** Penalised Cox (`CoxNet` L1/L2), Random Survival Forests (`scikit-survival`), Gradient-Boosted Survival Analysis, or DeepSurv/DeepHit (only when $n$ supports deep nets).
- **Metrics:** **Harrell's C-index** & **Uno's IPCW C-index** (handles censoring bias better), **Time-dependent ROC/AUC(t)**, and **Integrated Brier Score (IBS)** (checks *calibration* + discrimination simultaneously!).

## 5. Companion Diagnostic (CDx) Cutoff & Clinical Utility Gate
- **Prevalence-Adjusted Economics:** In early discovery or enriched Phase 2 cohorts (say 50% prevalence), a test with `85%` sensitivity & `80%` specificity yields `PPV = 81%`. When deployed in real-world screening at `5%` prevalence, **PPV collapses to `18.3%`** (>81% of positive screens are false positives!). Always compute PPV/NPV across realistic target-setting prevalence ranges.
- **Screen-Fail & Turnaround Reality:** Factor NGS/IHC assay turnaround time (days to start 1L therapy), tissue inadequacy rates (QNS %), and discordant lab platforms before locking enrichment criteria.
- **Pre-specified Cutoff Lock:** Lock exact locked-assay cutoff in an independent cohort *before* pivotal Phase 3 testing (post-hoc cutoff optimization on Phase 3 data destroys Type I error control!).

## 6. Common failure modes
1. Running univariate/LASSO feature screening *before* train/test or CV splitting ($p \gg n$ leakage).
2. Claiming a prognostic baseline signature (e.g., high LDH/ctDNA) predicts *treatment benefit* without a comparator interaction test.
3. Splitting digital pathology tiles or longitudinal biopsies by sample instead of `patient_id`.
4. Ignoring sequencer/hospital batch correlation with outcome labels.
5. Dropping censored patients to run standard binary logistic/XGBoost classifiers.
6. Presenting uncalibrated discovery Youden cutoffs as pivotal CDx thresholds without prevalence-adjusted PPV/NPV.
7. Reporting complex 100-gene signatures that fail to beat simple clinical baseline covariates (stage, PS, prior lines).
8. Omitting Assumption Register, Confidence level, and Pre-mortem.

## 7. Standalone Quality, Confidence & Governance Standard
- **Volatile context linkage:** Check `2b_volatile_context.md` (reviewed every 30 days) for FDA 7-step AI Credibility, FDA/EMA Good AI Principles, CDx, SDTMIG 3.4, and BIOSECURE genomic rules.
- **Typed Evidence & Confidence:** Tag inputs `[P]`/`[S]`/`[U]`. Rate Confidence (`High` / `Medium` / `Low`)—any single-cohort $p \gg n$ model lacking external replication is capped at `Low`–`Medium` translational confidence.
- **Human Sign-Off Gates:** Translational/Bioinformatics Lead, Biostatistician, CDx/Regulatory Affairs, and Privacy/BIOSECURE Compliance clear external validation, genomic transfers, and pivotal biomarker lock.
