# Volatile Data Source Context (Epidemiology and Journey)

Baseline built October 2026; **Deep-Research Verified Update: 4 December 2026**. Review every 30 days. This file does not hold statistics. It lists what to check so the agent never quotes an outdated edition. Each item shows its tag and what to verify. Always say "verify current edition" when you cite a source family.

## Source families and what to check

1. **GLOBOCAN (cancer incidence and mortality).** Check the current edition year and whether the country has been re-estimated. [U] Do not quote a figure without naming the edition.
2. **Global Burden of Disease (GBD).** Check the latest published cycle and whether your disease and age group are covered. Estimates are modelled. [U]
3. **National cancer registries.** In India, check the national cancer registry programme report year and whether the registry covers the region of interest. Coverage is partial. [U]
4. **Disease-specific registries.** Check enrolment criteria and selection bias. [U]
5. **Claims and panel data.** Check the covered payers, years, and whether public and private sectors are both included. Licensed data only, state the vendor if known. [U]
6. **Clinical guidelines.** Check the guideline year and whether the country has adopted it. In several markets guidelines are updated yearly in oncology. [U]
7. **Regulatory labels.** Eligibility for a drug follows its current label, not the guideline. Check the label date. [U]

## Context that changes how funnels are read

8. **Policy changes affect the treated stage, not the diagnosed stage.** Reimbursement decisions, price control and tender outcomes move treated numbers; flag payer access and pricing assumptions explicitly in the Assumption Register and verify current policy status.
9. **Diagnostics and biomarker testing rules** change the eligible stage. Check testing guidelines and reimbursement for the test.
10. **India.** Treated numbers depend on public versus private sector use and high out-of-pocket spending. Check the latest national health survey and registry reports before using any figure. The 2024 Central Drugs Standard Control Organisation waiver of local trials for certain new drugs approved in major markets (orphan, cell and gene therapy, pandemic use, significant advantage) affects launch timing, which affects the treated stage. [S] reported by RAPS and a market entry guide; verify with CDSCO.
11. **China.** The 2025 reimbursement list update took effect 1 January 2026 and added 114 drugs including 50 Class 1 innovative drugs. A first commercial insurance innovative drug list with 19 drugs took effect on the same date. These change the treated stage for listed drugs. [S] CMS Law; Greenberg Traurig; CRA.

## Items to verify before use (no source in this build)

12. Latest GBD, GLOBOCAN and national registry releases for the disease in scope. [U]
13. Any new national screening programme or testing mandate in the country in scope. [U]

## Verified Deep-Research Updates (As of 4 December 2026)

- **India Regulatory, Pricing & Privacy (2026 Verified Updates).** **DPCO Amendment Order, 2026 (30 Jun 2026 `[P]`):** Amended Paragraph 11 to permit separate ceiling/retail prices by packaging type, pack size, dosage form, or therapeutic rationale, plus Jul 2026 NPPA Form-IA clarifications (`nppa.gov.in`). **Drugs Rules, 1945 Amendment (`[P]` PIB):** Empowers licensing authorities to **debar applicants** for submitting fake or fabricated evaluation data. **Draft Drugs, Medical Devices & Cosmetics Bill, 2026 (`[S]`):** Proposes standalone medical device chapter, MDTAB, and binding central DCGI authority. **UCPMP 2024 (`[P]` DoP):** Bans HCP gifts/cash/travel/hospitality, caps brand reminders at **INR 1,000**, mandates annual online self-declarations & spend disclosures. **DPDP Rules (`[S]`):** Phased timeline toward May 2027 compliance with Data Protection Board of India (DPBI) operational.
- **ICH E6(R3) Consolidated & CDISC Standards (Dec 2026 Update).** ICH E6(R3) Principles & Annex 1 effective EU/UK/CH 23 Jul 2025, FDA final Sep 2025. **Annex 2** (decentralised, pragmatic, RWD trials) adopted ICH 3 Jun 2026, EU effective **15 Jan 2027**, and **FDA published final guidance matching the unified E6(R3) structure in December 2026**—shifting from "essential documents" to **"essential records"**, QbD, and proportionate vendor/tech oversight (`[P]` FDA, EMA, Federal Register). **CDISC Dataset-JSON v1.1** officially released **5 Dec 2024** (`[P]` CDISC) to overcome 8-char SAS XPT v5 limits (piloted alongside ongoing FDA evaluation); **SDTMIG v3.4** expands Subject Visits (`SV`), Genomics Findings (`GF`), Cell Phenotype (`CP`), and biospecimen domains (`BE`, `BS`, `RELSPEC`).

## Status Ladder Reminder
Classify every policy item explicitly (`Rumoured | Proposed | Final | Effective | Challenged | Paused | Reversed`). Never strip pending court challenges or omit as-of dates.
