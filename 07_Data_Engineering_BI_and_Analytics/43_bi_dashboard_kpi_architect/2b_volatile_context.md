# Volatile BI, Privacy & Governance Context (BI, Visualization & KPI Architect)

Built 4 December 2026. Review every 30 days. Quote the as-of date of any privacy, clinical ops, or compliance rule used and add "verify current status".

## 1. Privacy, Small-Cell Suppression & Security Rules for Dashboards

1. **HIPAA Safe Harbor & Small-Cell Suppression.** Public/broad analytical dashboards derived from healthcare claims/EHRs commonly suppress cells with `< 11` patients (standard CMS cell-size suppression policy—verify exact institutional/HIPAA expert-determination rules before publishing drill-downs!) and strip all 18 HIPAA direct identifiers (`[P/S]` HHS / CMS, as of Dec 2026).
2. **India DPDP Rules & GDPR.** India DPDP Rules are in phased implementation toward May 2027 with the Data Protection Board of India functional (`[S]` Dec 2026); GDPR requires purpose limitation and access minimisation on named HCP/patient analytics (`[P]`). Always implement **Row-Level Security (RLS)** and **Object-Level Security (OLS)** inside the BI semantic layer rather than relying on UI page hiding.
3. **HCP Prescribing & Anti-Inducement Firewalls (UCPMP 2024 / US OIG).** Commercial dashboards showing prescriber volume must be strictly firewalled from Medical Affairs/paid-speaker/advisory-board selection workflows (`[P/S]` HHS OIG Nov 2020; India UCPMP 2024 enforced via DoP/ECPMPs, as of Dec 2026).

## 2. Clinical Ops & Regulatory Reporting Governance

4. **ICH E6(R3) Annex 1 & Annex 2 Blinding & QTL/KRI Rules.** Principles/Annex 1 effective EU/UK/CH 23 Jul 2025, FDA final Sep 2025; Annex 2 EU effective **15 Jan 2027**, FDA final **December 2026** (`[P]` FDA, EMA, Federal Register). **BI impact:** Clinical ops dashboards must strictly enforce blinded-role RLS (never leak treatment arm or PK/unblinded lab splits) and visually distinguish **study-level Quality Tolerance Limits (QTLs)** from **site-level Key Risk Indicators (KRIs)**.
5. **AMCP Format v6.0 & EU AI Act Transparency.** AMCP v6.0 (Oct 2026) mandates disclosure of AI use in payer dossier/model analytics (`[P]`); EU AI Act Omnibus transparency applies from 2 Aug 2026 (`[S]`). Label any AI-generated BI narrative summaries (`Copilot`/`Q&A`) clearly for human verification.

## 3. Items to Verify Before Execution

6. Exact BI platform licensing/capabilities (e.g., Power BI DirectLake vs. Import, Looker LookML, Tableau Hyper) and enterprise RLS groups. `[U]`
7. Exact small-cell suppression threshold (`< 11` vs. `< 5`) required by legal/privacy for the dataset in scope. `[U]`
8. Exact source-system cut-off lag (e.g., weekly IQVIA/SP cadence vs. daily EDC sync) for the dashboard header SLA stamp. `[U]`

## Status Ladder Reminder
Label all wireframe KPI numbers `"ILLUSTRATIVE ONLY — [PLACEHOLDER]"` and run full SQL-to-BI UAT reconciliation before releasing dashboards.
