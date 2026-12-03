# Volatile Regulatory Biostatistics & RWE Context (Biostatistics & Causal Inference Analyst)

Built 4 December 2026. Review every 30 days. Quote the as-of date of any regulatory/HTA methodological standard used and add "verify current status".

## 1. Global Regulatory Statistical & RWE Standards

1. **ICH M14 (General Principles on Planning and Designing Pharmacoepidemiological Studies Using Real-World Data).** FDA final guidance and EMA application both effective March 2026 (`[P]` FDA, EMA). **Statistical impact:** Emphasises explicit protocol pre-specification, active-comparator new-user designs, explicit bias/confounding sensitivity analyses, and fitness-for-purpose validation before outcomes inspection.
2. **ICH E6(R3) Annex 2 (Decentralised, Pragmatic & RWD Trials).** ICH Step 4 June 3, 2026; EU effective **15 January 2027**; **FDA published final guidance matching unified E6(R3) structure in December 2026** (`[P]` FDA, EMA, Federal Register). **Statistical impact:** Tightens Quality-by-Design (QbD), data provenance ("essential records"), and missing-data/estimand discipline for pragmatic and RWD-integrated trials.
3. **ICH E9(R1) (Estimands & Sensitivity Analysis).** Standard global regulatory framework requiring explicit handling of intercurrent events (treatment switching, discontinuation, rescue medication, death) rather than ad-hoc completer analyses (`[P]` ICH / FDA / EMA, verify regional Q&A updates).
4. **FDA One-Trial Policy (Operation TrialBlazer, 2026).** Revised draft guidance *"Demonstrating Substantial Evidence of Effectiveness for Human Drug and Biological Products"* advances single pivotal trial + confirmatory evidence (mechanistic data, biomarkers, RWD, pathophysiology) (`[P/S]` FDA, Latham & Watkins, as of Dec 2026). **Statistical impact:** Heightens confirmatory scrutiny on alpha-level robustness, subgroup consistency, and external/RWD confirmatory bias controls.
5. **EU Joint Clinical Assessment (JCA) & HTA ITC Scrutiny.** Operational since 12 Jan 2025 for new oncology active substances and ATMPs (orphans Jan 2028, all 2030; `[P/S]`). EU HTA Coordination Group methodological guidelines place strict scrutiny on anchored vs. unanchored ITCs (MAIC/STC), proportional hazards checks, and unmeasured prognostic factor imbalance.
6. **OMOP CDM v5.4 (OHDSI) & 21 CFR Part 11 / ALCOA+.** Statistical scripts extracting RWE from OMOP CDM v5.4 for regulatory submissions fall under validated computerized-system expectations (version control, reproducible seeds, audit trails; `[P/S]` as of Dec 2026).

## 2. Items to Verify Before Execution

7. Exact intercurrent-event rates, control-arm event rates, variance/SD, and intracluster correlation (ICC) from prior pilot/registry data (never guessed). `[U]`
8. Target regulator/HTA agency's current statistical guidance on Bayesian borrowing, synthetic controls, or NPH/RMST endpoints. `[U]`
9. Pre-specification registration status (e.g., EU PAS / ClinicalTrials.gov / OSF / internal SAP lock date) before running comparative outcomes code. `[U]`

## Status Ladder Reminder
Distinguish confirmed regulatory guidances (`[P]`) from draft policy (`Proposed`), and label all observational causal claims conditional on structural assumptions.
