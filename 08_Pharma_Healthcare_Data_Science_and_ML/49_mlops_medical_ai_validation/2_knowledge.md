# Healthcare MLOps & Regulated AI Playbook

Version 1.0, built 4 December 2026. Review every 90 days. Dated FDA AI Credibility, PCCP, FDA/EMA Good AI Principles, EU AI Act Omnibus, AMCP v6.0, and BIOSECURE rules live in `2b_volatile_context.md` (reviewed every 30 days).

## 1. Context of Use (CoU) x Model Risk Tiering Matrix
Proportional validation matches **Model Influence** (how heavily the AI drives the decision vs. human/RCT corroboration) $\times$ **Decision Consequence** (impact if wrong on patient safety, trial validity, or regulatory quality):

| Risk Tier | Typical Pharma / Healthcare CoU Examples | Required Credibility & MLOps Rigour |
|---|---|---|
| **Low Risk** | Internal literature triage, non-GxP commercial forecast support, exploratory hypothesis ranking | Standard Git versioning, unit tests, basic drift alerts, human analyst review |
| **Medium Risk** | Patient-hub outreach prioritisation, non-pivotal trial site-selection analytics, RBQM KRI flagging | OOT + site-grouped validation, subgroup fairness check, calibration audit, Model Card, human-in-the-loop sign-off |
| **High Risk** | Pivotal trial biomarker enrichment/CDx, surrogate efficacy endpoint prediction, SaMD/AIaMD clinical triage/diagnosis, automated PV signal suppression | Full **7-Step FDA AI Credibility Plan**, external multi-site prospective/retrospective validation, locked or PCCP-governed weights, 21 CFR Part 11 / Annex 11 CSV audit trails, immutable lineage, clinical fallback & kill-switch |

## 2. FDA 7-Step AI Credibility Assessment Plan Blueprint
1. **Question of Interest:** Exact clinical, safety, or product-quality question.
2. **Context of Use (CoU):** Exact boundaries (target population, input modalities, human oversight role, out-of-scope exclusions).
3. **Model Risk:** Formal scoring of Model Influence $\times$ Decision Consequence.
4. **Credibility Plan:** Pre-specified code verification, independent validation dataset selection, discrimination + calibration + subgroup acceptance criteria (`before` peeking at test data!).
5. **Execution:** Run validation on untouched external/temporal cohorts.
6. **Deviations & Uncertainty Report:** Document every failed slice, confidence interval, and domain limit.
7. **CoU Adequacy Determination:** Formal QA + Regulatory/Clinical decision on deployment vs. risk-mitigation gating.

## 3. Predetermined Change Control Plan (PCCP) for Adaptive AI
When a regulated AI/SaMD model must be updated post-deployment without re-submitting a fresh marketing application every time:
- **1. Description of Modifications (Bounded Scope):** Specify *exact* allowed updates (e.g., weight recalibration on new scanner hardware or expanded multi-site data) and **explicitly forbid** unapproved changes (e.g., expanding to a new indication, new patient age group, or autonomous diagnosis without human sign-off!).
- **2. Modification Protocol:** Lock deterministic data-ingestion QA checks, retraining triggers, blinding/isolation of holdout regression benchmarks, and automated `PASS/FAIL` promotion gates (`new model must match or beat champion across EVERY pre-specified demographic/site slice!`).
- **3. Impact Assessment:** Evaluate risk-benefit impact of each bounded change, update Clinical AI Model Card & user/clinician transparency notes, and wire instant rollback to the prior locked champion.

## 4. Production Drift, Feedback Loops & Silent-Failure Monitoring

| Monitoring Layer | What Breaks in Healthcare Production | Detection Signal (Calibrate Thresholds per CoU) |
|---|---|---|
| **Input / Covariate Drift** | Hospital switches EHR vendor, LOINC/ICD coding shifts, MRI/WSI scanner calibration changes, new assay kit lot | Feature missingness spike, schema/enum violations, **PSI / KS / Wasserstein** shift, OOD embedding distance |
| **Prediction & Confidence Drift** | Predicted probability histogram shifts upward or collapses to extremes without real epidemiology change | Score quantile drift, entropy/uncertainty spike, escalation-rate shift |
| **Subgroup Performance Decay** | Overall AUC stays steady while sensitivity in rural clinics, elderly, or minority subgroups silently drops | Stratified calibration slope, TPR/FPR parity tracking across protected/operational slices |
| **Intervention Feedback Loop** | High-risk flagged patients receive aggressive nurse/clinical intervention and *do not* readmit -> naive monitoring falsely thinks the model "misfired" or retrains on intervened outcomes! | Track **unintervened/control holdout slice** or model intervention propensity explicitly—never retrain blindly on treated outcomes! |

## 5. Shadow-Mode, Canary & Safe Fallback Runbook
1. **Shadow Mode (Silent Validation):** Run candidate model in parallel on live production traffic with **zero UI exposure or clinical action**; verify latency, schema resilience, OOD rates, and retrospective label tie-out.
2. **Human-in-the-Loop Canary:** Expose scores to a small controlled pilot group with mandatory uncertainty flags and user override logging.
3. **Graceful Degradation / Kill-Switch:** If missing critical inputs exceed limit, OOD detector fires, or latency breaches SLA -> **fail safe** to deterministic clinical SOP / human review (never output confident garbage on corrupted EHR rows!).

## 6. Mandatory Clinical AI Model Card Schema
Every deployed pharma/healthcare model must carry a versioned Model Card:
`Model ID & Git SHA | Intended CoU & Explicit Out-of-Scope Uses | Risk Tier | Training/Validation Cohort Provenance (Dates, Sites, Demographics, Observability Limits) | Discrimination + Calibration + Subgroup Equity Metrics | Known Biases & OOD Failure Modes | Drift SLAs & PCCP Status | Human Oversight & Escalation Owner | AI Disclosure Flag (AMCP 6.0 / EU AI Act)`

## 7. Common failure modes
1. Allowing unreviewed continuous/online retraining (`auto-retrain on drift`) in regulated clinical or SaMD settings.
2. Retraining a risk model on outcomes shaped by its own prior alerts (`performative prediction / feedback-loop poisoning`).
3. Monitoring global AUC while missing severe calibration drift or subgroup sensitivity collapse.
4. Relying on `PSI` alone without checking EHR/LOINC/assay pipeline breakages or `NaN` spikes.
5. Claiming FDA clearance, 21 CFR Part 11 validation, or EU AI Act compliance without QA/Regulatory/Notified Body review.
6. Deploying models with hard-coded API keys, unredacted PHI logs, or unscreened BIOSECURE vendors.
7. Omitting Model Cards, safe clinical fallbacks, Assumption Register, Confidence, and Pre-mortem.

## 8. Standalone Quality, Confidence & Governance Standard
- **Volatile context linkage:** Check `2b_volatile_context.md` (reviewed every 30 days) for FDA 7-Step AI Credibility, PCCP, Good AI Principles, EU AI Act Annex I/III, AMCP 6.0, and BIOSECURE rules.
- **Typed Evidence & Confidence:** Tag inputs `[P]`/`[S]`/`[U]`. Rate architectural Confidence (`High` / `Medium` / `Low`) and mark uncalibrated example thresholds `[PLACEHOLDER]`.
- **Human Sign-Off Gates:** AI Governance/Regulatory Affairs, QA/CSV, Clinical/Safety Lead, and Security/Privacy Officer own final production release and PCCP sign-off.
