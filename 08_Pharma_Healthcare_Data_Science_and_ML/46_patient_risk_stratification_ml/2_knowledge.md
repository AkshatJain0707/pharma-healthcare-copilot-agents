# Healthcare Predictive ML & Equity Playbook

Version 1.0, built 4 December 2026. Review every 90 days. Dated EU AI Act, FDA Good AI Principles, HIPAA/DPDP, and commercial compliance rules live in `2b_volatile_context.md` (reviewed every 30 days).

## 1. Temporal Prediction Geometry (Stop Future Leakage Before Feature Engineering)
Every longitudinal EHR/claims ML problem requires an explicit calendar diagram:
`[ Lookback Window (e.g., -24m to T0) ] ---> [ Index Date T0 ] ---> [ Blackout Gap (e.g., +7d/+30d) ] ---> [ Outcome Window (+30d to +365d) ]`
- **Index Date ($T_0$) Alignment:** Choose $T_0$ strictly at the *real operational decision moment* (e.g., date of initial Rx claim submission, date of hospital discharge, or qualifying PCP encounter)—never retrospectively from the future diagnosis date!
- **Negative Cohort $T_0$ Trap:** In rare-disease patient-finding, if positives get $T_0 = \text{pre-diagnosis index}$ while negatives get a random visit date or study end date, the model learns **calendar-year or observation-length artifacts**! Match negative $T_0$ distribution by calendar month and prior encounter density.
- **Blackout / Lead-Time Buffer:** Exclude features occurring right before diagnosis (e.g., genetic test ordered `-3 days` before ICD confirmation) if the model is meant to flag patients *months earlier*.
- **Validation Split:** Prefer **out-of-time (OOT)** + **grouped-by-patient/provider/region** splits over naive random k-fold.

## 2. Rare-Event Evaluation & Probability Calibration Protocol
For rare diseases (`0.05%–1%` prevalence) or imbalanced adherence events:
1. **Metrics that lie vs. tell the truth:**
   - **Ban bare Accuracy:** Predicting "all negative" on `0.2%` rare disease achieves `99.8%` accuracy and zero clinical utility!
   - **PR-AUC over ROC-AUC:** A `0.92` ROC-AUC can still yield `<5%` precision at `50%` recall when positives are `1 in 1,000`. Always anchor **PR-AUC** against the **baseline prevalence** (random PR-AUC = prevalence) and report **Precision@Top-k%** (`Lift@Top-1%`, `Lift@Top-5%`).
2. **SMOTE & Oversampling Warnings:**
   - Running SMOTE/undersampling *before* CV leaks synthetic nearest-neighbour points across folds.
   - Oversampling shifts predicted probabilities sharply upward (`mis-calibrated risks`)! Prefer raw prevalence training with `scale_pos_weight` or **post-hoc Platt / Isotonic Calibration** fit on a dedicated calibration fold (checked via **Brier Score**, **Expected Calibration Error [ECE]**, and reliability diagrams).
3. **Decision Curve Analysis (DCA — Vickers & Elkin):**
   - Evaluate **Net Benefit** $= \frac{\text{TP}}{N} - \frac{\text{FP}}{N}\left(\frac{p_t}{1-p_t}\right)$ across operational threshold probabilities $p_t$ against "Treat/Contact All" and "Treat/Contact None" baselines.

## 3. Healthcare Claims & EHR Observability Traps
- **Closed vs. Open Claims:** Open claims miss non-clearinghouse payers and lack clean enrolment denominators (a "silent" 6-month gap could mean healthy OR switched payer OR died!). Closed claims capture full medical+Rx but exclude uninsured cash-pay and lag by weeks/months.
- **Hospital Inpatient Bundling (DRG):** Drugs administered inpatient under DRG bundles rarely generate separate NDC line items in claims—don't mistake inpatient absence for untreated patients!
- **Healthcare Utilisation Proxy Bias:** Models trained on *total healthcare spend* or *billed encounters* underestimate true disease severity in underserved/rural populations with lower care access (classic Obermeyer et al. bias mechanism!).

## 4. Subgroup Fairness & Equity Audit Checklist
Before deploying any patient-finding or adherence model:
- Stratify **Calibration (predicted vs. observed rate)**, **Sensitivity (TPR)**, **False Positive Rate (FPR)**, and **PPV** across: Sex, Age bands (`<65` vs. `>=65`), Payer channel (Medicaid vs. Medicare vs. Commercial), Race/Ethnicity (where legally recorded/permitted), and Geography (urban vs. rural / deprivation index).
- Audit SHAP / permutation feature importances carefully: correlated claims codes split SHAP credit; **never interpret tree SHAP values as causal effects**!

## 5. Actionable Deployment Guardrails (Patient-Finding & Hub Interventions)
- **Operational workflow match:** If a hub nurse team can handle only `200` high-risk calls/week, evaluate precision & net benefit specifically at the top-200 capacity slice!
- **Ethical & Legal Boundary:** Undiagnosed rare-disease alerts and patient-support outreach trigger strict HIPAA/GDPR/DPDP privacy rules, FDA SaMD/AI boundaries (if directing clinical diagnosis!), and anti-kickback/UCPMP rules (if targeting prescribers).

## 6. Common failure modes
1. Training on post-index diagnostic workup codes (`leakage` masquerading as `0.95` AUC).
2. Evaluating `0.1%`-prevalence rare-disease finding using ROC-AUC and Accuracy without PR-AUC or Lift@Top-k.
3. Applying SMOTE prior to CV or failing to recalibrate probabilities before threshold economics.
4. Matching positive pre-diagnosis $T_0$ against arbitrary calendar-end negative $T_0$.
5. Using total billed healthcare cost as an unadjusted severity proxy across payer/demographic groups.
6. Interpreting correlated claims SHAP attributions as causal clinical drivers.
7. Deploying patient-finding scores to commercial sales teams without Privacy/Compliance/Anti-Inducement review.
8. Omitting Assumption Register, Confidence level, and Pre-mortem.

## 7. Standalone Quality, Confidence & Governance Standard
- **Volatile context linkage:** Check `2b_volatile_context.md` (reviewed every 30 days) for EU AI Act Annex III/transparency timelines, FDA Good AI Principles, HIPAA/DPDP, and UCPMP/anti-inducement rules.
- **Typed Evidence & Confidence:** Tag inputs `[P]`/`[S]`/`[U]`. Rate technical Confidence (`High` / `Medium` / `Low`) and mark unexecuted blueprints `"Draft — unexecuted"`.
- **Human Sign-Off Gates:** Data Science Lead validates OOT holdout & calibration; Privacy/Compliance clears HIPAA/DPDP & commercial/medical firewalls; Clinical Lead validates safe intervention thresholds.
