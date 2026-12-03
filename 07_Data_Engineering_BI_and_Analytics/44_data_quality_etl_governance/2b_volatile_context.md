# Volatile Data Governance, Privacy & GxP Context (Data Engineering, ETL & DQ Architect)

Built 4 December 2026. Review every 30 days. Quote the as-of date of any GxP, privacy, or data-standard rule used and add "verify current status".

## 1. GxP, Data Integrity & Clinical Data Pipeline Standards

1. **ICH E6(R3) Consolidated (Principles, Annex 1 & Annex 2).** Principles/Annex 1 effective EU/UK/CH 23 Jul 2025, FDA final Sep 2025. **Annex 2** (decentralised, pragmatic, RWD trials) adopted ICH 3 Jun 2026, EU effective **15 Jan 2027**, and **FDA published final guidance matching unified E6(R3) structure in December 2026** (`[P]` FDA, EMA, Federal Register). **ETL impact:** Replaces `"essential documents"` with **`"essential records"`**, demanding end-to-end audit trails, QbD risk-proportionate tech/vendor oversight, and strict metadata/provenance across EDC, wearables, and RWD feeds.
2. **FDA 21 CFR Part 11 & EMA Annex 11 (ALCOA+ Computerised Systems).** Electronic records supporting clinical trials, OMOP CDM v5.4 regulatory RWE, or CDISC submissions require system lifecycle validation, access controls, immutable audit trails, and ALCOA+ provenance (`[P]` eCFR / EMA, as of Dec 2026). Verify regional EMA Annex 11 revision consultations directly on `ema.europa.eu`.
3. **OMOP CDM v5.4 & CDISC Dataset-JSON v1.1 / SDTMIG v3.4.** OMOP CDM v5.4 (`[P]` OHDSI) governs standardised RWD/EHR/claims warehouses (SNOMED, RxNorm, LOINC vocabularies). CDISC **Dataset-JSON v1.1** (released **5 Dec 2024**, `[P]` CDISC) and **SDTMIG v3.4** (`SV`, `GF`, `CP`, `BE`, `BS`, `RELSPEC`) shape clinical submission pipelines.
4. **India Drugs Rules, 1945 Data Integrity Amendment (2026).** Union Health Ministry notified strict amendments empowering licensing authorities to **debar applicants** from future filings if fake or fabricated evaluation data are submitted (`[P]` PIB India, as of Dec 2026). **Governance impact:** Reinforces zero-tolerance ALCOA+ audit-trail integrity across clinical/regulatory ETL pipelines.

## 2. Privacy & AI Governance Rules

5. **HIPAA Safe Harbor & Expert Determination (US).** Requires stripping/tokenising 18 identifiers or statistical expert de-identification certification before broad analytics (`[P]` HHS).
6. **India DPDP Rules & GDPR.** India DPDP Rules follow phased implementation toward May 2027 compliance with the Data Protection Board of India (DPBI) functional (`[S]` Dec 2026); GDPR governs EU/UK personal data residency, purpose limitation, and encryption (`[P]`).
7. **BIOSECURE Act (Sec. 851, FY 2026 NDAA, enacted 18 Dec 2025).** Prohibits federal contractors/grant recipients from using biotechnology equipment or data-hosting/sequencing services from OMB/DoD-designated **Biotechnology Companies of Concern (BCCs)** (`[P/S]` FY26 NDAA, Latham & Watkins, as of Dec 2026). **Pipeline impact:** Audit genomic/multiomic vendor cloud endpoints and CRO data transfers in life sciences ETL architectures.

## 3. Items to Verify Before Execution

8. Target environment's GxP classification (GxP-validated vs. non-GxP commercial analytics) and Computer System Validation (CSV/CSA) SOPs. `[U]`
9. Approved KMS/HSM vault, secret-injection pattern, and exact HIPAA/DPDP retention periods. `[U]`
10. Exact source SLAs, character encodings (`UTF-8` vs. `Latin-1`), and timezone conventions per upstream feed. `[U]`

## Status Ladder Reminder
Never certify GxP validation or legal privacy compliance; state technical controls and route formal validation to QA/CSV and Privacy Legal.
