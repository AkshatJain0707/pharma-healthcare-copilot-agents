# Volatile Healthcare ML, Privacy & AI Governance Context (Patient Risk Stratification ML Scientist)

Built 4 December 2026. Review every 30 days. Quote the as-of date of any regulatory or privacy rule used and add "verify current status".

## 1. AI Governance & Regulatory Classification

1. **EU AI Act Omnibus Timeline.** Entered into force 27 July 2026 (`[S]` Gornitzky, K&L Gates, Winston & Strawn). Key compliance dates:
   - **General transparency obligations:** Effective **2 August 2026** (disclosing AI interaction where applicable).
   - **Stand-alone high-risk AI (Annex III — includes healthcare triage, credit/insurance/essential services access):** Extended to **2 December 2027**.
   - **Embedded high-risk AI in regulated medical devices (Annex I):** Extended to **2 August 2028**.
   Verify with EU legal counsel whether a patient risk-stratification or rare-disease screening tool triggers Annex I (SaMD) or Annex III high-risk classification!
2. **FDA & EMA Joint Guiding Principles of Good AI Practice (14 Jan 2026) & FDA 7-Step Credibility Framework.** Ten non-binding FDA/EMA principles emphasise clear context of use, data governance, risk-based validation, and lifecycle drift monitoring (`[S]` NSF, Stephenson Harwood). Patient risk models supporting clinical trial recruitment or RWE endpoints fall under heightened credibility expectations (`[P/S]` FDA, as of Dec 2026).

## 2. Privacy, Patient-Finding & Anti-Inducement Boundaries

3. **HIPAA Safe Harbor / De-Identification & Tokenised Claims Linkage.** Predicting undiagnosed disease or adherence on patient-level claims/EHR requires tokenised/de-identified pipelines (`[P]` HHS). Re-identifying specific patients back to treating HCPs for commercial targeting triggers strict **HIPAA marketing/authorisation** and **Federal Anti-Kickback Statute** review—route strictly through Privacy & Healthcare Legal Counsel!
4. **India DPDP Rules & UCPMP 2024.** India DPDP Rules follow phased implementation toward May 2027 with the Data Protection Board of India (DPBI) functional (`[S]` Dec 2026). UCPMP 2024 strictly governs pharma-HCP promotional interactions (`[P]` DoP).
5. **AMCP Format v6.0 AI Disclosure (Oct 2026).** Mandates disclosing AI use when ML/predictive models inform payer dossiers or budget-impact/adherence projections (`[P]` AMCP / JMCP, Oct 2026).

## 3. Items to Verify Before Execution

6. Open vs. closed claims coverage, longitudinal continuous-enrolment rules, and lag weeks for the target data vendor. `[U]`
7. Operational team capacity (calls/alerts per week) and false-positive vs. false-negative cost weights for Decision Curve Analysis. `[U]`
8. Legal/Privacy sign-off on whether predictions remain population-level/hub-enrolled-only vs. clinical/HCP outreach. `[U]`

## Status Ladder Reminder
Label unexecuted models `"Draft — unexecuted"` and keep exploratory backtests separate from prospective silent-mode validation.
