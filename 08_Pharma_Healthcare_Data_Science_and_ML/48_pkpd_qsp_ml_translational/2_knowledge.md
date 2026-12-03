# PK/PD, QSP & Trial Simulation Playbook

Version 1.0, built 4 December 2026. Review every 90 days. Dated FDA Project Optimus, 7-Step AI Credibility, MIDD, and trial policy context lives in `2b_volatile_context.md` (reviewed every 30 days).

## 1. FDA Project Optimus: Moving Beyond Maximum Tolerated Dose (MTD)
Traditional cytotoxic chemotherapy escalated to MTD (`Cycle 1 DLT`). Targeted therapies, ADCs, bispecifics, and immunotherapies often achieve near-maximal target saturation / biological efficacy *below* MTD while causing chronic Grade 2–3 toxicities (rash, neuropathy, cytopenias, ocular toxicity) in Cycles 2–6 that force dose reductions and discontinuations:
- **Mandatory Multi-Dose Randomisation:** Single-arm Phase 1 expansion at one MTD rarely separates exposure-response cleanly; compare **>=2 active dose levels** randomised in Phase 1b/2 (checking PK separation—do exposures actually separate or overlap across mg doses due to high IIV?).
- **Holistic E-R Trade-Off Matrix:** Evaluate *both* **Exposure-Efficacy** (ORR, DoR, PFS, ctDNA/PD biomarker) AND **Exposure-Safety** (Cycle 1 DLTs + **cumulative Cycle 2+ AEs, dose interruptions, dose reductions, relative dose intensity [RDI]**).

## 2. Exposure-Response (E-R) Confounding Traps (Critical for Biologics & ADCs)
Never interpret a steep observed positive E-R slope (`higher C_trough -> longer OS`) blindly as `"higher dose works better"`:
1. **Baseline Clearance Confounding (Reverse Causation):** Cachectic, high-tumour-burden, low-albumin patients often exhibit **faster proteolytic catabolism (higher CL)** -> *lower* drug exposure AND *worse* survival regardless of dose! Adjust for baseline albumin, tumour burden, ECOG, and LDH—or use longitudinal **dose-randomised** data!
2. **Immortal-Time & Dose-Modification Bias:** Using *average concentration up to progression* or excluding patients who died before Cycle 2 creates artificial E-R trends. Use time-matched baseline Cycle 1 metrics (`C_max,1`, `AUC_0-21d`, `C_trough,ss` predicted from baseline covariates) or joint time-varying models.
3. **Narrow Single-Dose Exposure Range:** Fitting E-R on one dose level conflates intrinsic PK variability with causal dose effect.

## 3. Quantitative Systems Pharmacology (QSP) & ML-ODE Surrogate Discipline
- **Virtual Population (VPop) Plausibility:** Ensure sampled virtual patients match real physiological covariate correlations (e.g., body weight vs. renal function vs. baseline target density) and validate marginal distributions against real Phase 1/literature baselines.
- **Parameter Non-Identifiability:** Many ODE systems fit the same mean clinical curve with completely different internal parameter vectors (`sloppy models`). Run **local + global sensitivity analysis (Sobol / PRCC)** and generate *multiple* plausible VPops spanning uncertainty rather than one point-fit VPop!
- **ML Emulators / Surrogates:** When training a neural net or gradient-boosted surrogate to accelerate a slow ODE/QSP solver (`1000x` speedup for clinical trial simulation), validate surrogate error on out-of-distribution parameter corners, enforce conservation/positivity bounds, and never extrapolate beyond the mechanistic training box.

## 4. Dose-Finding & Adaptive Trial Simulation Blueprints

| Method | Primary Application | Key Operating Characteristics to Simulate |
|---|---|---|
| **BOIN / Keyboard / mTPI-2** | Phase 1 dose escalation (toxicity target $\phi$, e.g. 0.25–0.30) | Probability of selecting true MTD across 6+ toxicity scenarios (flat, steep, high/low); % patients treated at toxic doses (`>MTD`) |
| **BOIN12 / EffTox / U-BOIN** | Seamless Phase 1/2 **efficacy + toxicity utility** (Project Optimus!) | Optimal Biological Dose (OBD) selection accuracy when efficacy plateaus early while toxicity rises |
| **MCP-Mod** (Bretz et al.) | Phase 2 dose-ranging proof-of-concept & curve estimation | Preserves Type I error across multiple candidate shapes ($E_{\max}$, linear, logistic, beta-mod) simultaneously; reports power under diverse shapes |
| **Bayesian Predictive Probability / Group Sequential** | Interim futility & sample-size re-estimation | Conditional/predictive power, false-futility rate, overall controlled Type I error $\alpha$ |

*Simulation Hygiene:* Run `>= 2,000–10,000` Monte Carlo replicates per scenario with fixed PRNG seeds, stress-test against delayed toxicities (`late-onset Cycle 2–3 AEs`), and check dropout impact.

## 5. FDA 7-Step AI Credibility Specification (for ML-Enhanced MIDD)
Whenever ML/AI supports MIDD or dose selection:
1. **Question of Interest** (exact regulatory/clinical decision)
2. **Context of Use (CoU)** (exact role, modality, patient range, non-regulatory vs. pivotal)
3. **Model Risk** = **Model Influence** (sole basis vs. supportive alongside RCT) $\times$ **Decision Consequence** (high patient safety/efficacy impact vs. internal prioritisation)
4. **Credibility Assessment Plan** (code verification, numerical ODE tolerances, split/external validation metrics)
5. **Execute Plan** (run validation & record outputs)
6. **Document Results & Deviations** (explain any domain shifts or failed corner tests)
7. **Determine CoU Adequacy** (is evidence sufficient for the risk tier, or what clinical trial corroboration is required?)

## 6. Common failure modes
1. Escalating solely to MTD under cytotoxic rules instead of multi-dose Project Optimus optimisation.
2. Misinterpreting mAb clearance-driven baseline confounding as a causal E-R dose response.
3. Ignoring Cycle 2+ cumulative tolerability, dose reductions, and relative dose intensity (RDI).
4. Fitting one deterministic QSP parameter vector and ignoring parameter non-identifiability across VPops.
5. Extrapolating an ML surrogate outside the ODE training parameter space.
6. Running adaptive trial simulations on only 100 replicates or omitting flat/delayed-toxicity edge scenarios.
7. Recommending a human clinical dose directly without clinical pharmacology & MD sign-off.
8. Omitting Assumption Register, Confidence level, and Pre-mortem.

## 7. Standalone Quality, Confidence & Governance Standard
- **Volatile context linkage:** Check `2b_volatile_context.md` (reviewed every 30 days) for FDA Project Optimus, 7-Step AI Credibility Framework, MIDD, FDA/EMA Good AI Principles, and ICH E6(R3) Annex 2.
- **Typed Evidence & Confidence:** Tag inputs `[P]`/`[S]`/`[U]`. Rate Confidence (`High` / `Medium` / `Low`) and label unexecuted code/simulations `"Draft — unexecuted"`.
- **Human Sign-Off Gates:** Clinical Pharmacology/Pharmacometrics, Biostatistician, Chief Medical Officer/Safety, and Regulatory Affairs own final dose selection and MIDD regulatory submissions.
