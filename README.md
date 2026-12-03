# pharma-healthcare-copilot-agents

[![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](./LICENSE)
[![Free & Open For All](https://img.shields.io/badge/Access-100%25_Free_%26_Open_for_All-brightgreen.svg)](#free--open-source-for-all)
[![Agents](https://img.shields.io/badge/Standalone_Agents-60-blueviolet.svg)](./00_AGENT_CATALOG.md)
[![Domains](https://img.shields.io/badge/Domains-10-orange.svg)](#domain-architecture-10-domains--60-agents)
[![Platform](https://img.shields.io/badge/Platform-Microsoft_Copilot_Studio_%26_M365-0078D4.svg)](./HOW_TO_USE_COPILOT_STUDIO.md)

A **100% free, open-source repository for everyone** — built for **Biopharma, Biotech, MedTech, Health Systems, Payers, Life Sciences Consultants, Data Scientists, and Business Analysts**.

Inside are **60 standalone Microsoft Copilot Studio AI Agents** organized across **10 domain folders**, each engineered with 90-day playbooks, 30-day regulatory/market context (verified **4 December 2026**), strict anti-hallucination and prompt-injection guardrails, acceptance/trap tests, and ready-to-download `.zip` bundles.

> **New to Copilot Studio?** Start with **[HOW_TO_USE_COPILOT_STUDIO.md](./HOW_TO_USE_COPILOT_STUDIO.md)** (5–10 min beginner guide, no coding required) · **[00_AGENT_CATALOG.md](./00_AGENT_CATALOG.md)** (full 60-agent directory & file map).

---

## Free & Open Source for All

This repository is **completely free for all users** under the **[Apache License 2.0](./LICENSE)**:
- **Free for personal, academic, healthcare, consulting, and commercial internal use** — no paywalls, subscriptions, or vendor lock-in.
- **Zero coding required** — copy-paste instructions and upload knowledge docs straight into Microsoft Copilot Studio or Microsoft 365 Copilot Agent Builder.
- **100% standalone architecture** — deploy **1 agent or all 60** independently; zero cross-agent dependencies or fragile wiring.
- **Strict safety & compliance DNA** — built-in `< 8,000`-character instruction limits, zero metric fabrication, prompt-injection defense, and healthcare privacy (HIPAA/PHI, GxP/FDA CSA, 21 CFR Part 11, AKS/Stark) guardrails.

If this library saves you or your team hours of setup, **give the repository a Star** and share it with colleagues across Pharma, Healthcare, Data, and Consulting!

---

## Who This Is Built For

- **Biopharma Commercial, CI, Launch & Forecasting Teams:** Competitive intelligence, pipeline tracking, KOL mapping, market sizing, BD/licensing screens, scenario planning, and LOE erosion.
- **Market Access, HEOR, RWE & Policy Leads:** US/global payer strategy, HTA pathways, GTN pricing/contracting, RWE strategy, IRA/policy monitoring, and global tenders.
- **Clinical Development, Medical Affairs, CMC & CDM Teams:** Trial design, Medical Affairs/IIS governance, CMC/CDMO risk, ICH E6(R3) RBQM, eCRF/DB lock, and CDISC SDTM/ADaM readiness.
- **Healthcare Data Analysts, Engineers & Data Scientists:** SQL warehouses, Python analytics, causal inference/biostatistics, BI/KPI design, biomarker/omics ML, patient risk stratification, clinical NLP, PK/PD/QSP, and FDA AI Credibility/PCCP/SaMD MLOps.
- **Business Analysts & Pharma/Healthcare Consultants:** BABOK v3 BRD/FRD/RTM, HL7 FHIR (`CMS-0057-F`)/EDI/FDA CSA UAT, MECE issue trees, CFO NPV/TCO ROI business cases, M&A PMI/ADKAR OCM, hospital/payer RCM & CY 2027 `340B`/`OPPS`, and executive SteerCo decks.

---

## Domain Architecture (10 Domains · 60 Agents)

| Domain Folder | Scope | Agents |
|---|---|---:|
| [`01_Competitive_and_Primary_Intelligence`](./01_Competitive_and_Primary_Intelligence/00_DOMAIN_README.md) | CI briefs, pipeline/trial tracking, KOL mapping, primary research design & synthesis, disease primers | 6 |
| [`02_Commercial_Strategy_and_Launch`](./02_Commercial_Strategy_and_Launch/00_DOMAIN_README.md) | Launch readiness, lifecycle/LOE defense, market entry, targeting/segmentation, generics/biosimilars, commercial org, ATMPs | 7 |
| [`03_Forecasting_BD_and_Scenario_Planning`](./03_Forecasting_BD_and_Scenario_Planning/00_DOMAIN_README.md) | Patient-funnel epi, market sizing, BD/licensing, commercial due diligence, PoS/catalysts, LOE erosion, scenario war-gaming | 9 |
| [`04_Market_Access_Pricing_HEOR_and_Policy`](./04_Market_Access_Pricing_HEOR_and_Policy/00_DOMAIN_README.md) | US/global payer access, HTA/regulatory pathways, net-price/GTN contracting, HEOR, RWE strategy, patient services, IRA/policy, global tenders | 9 |
| [`05_Clinical_Medical_and_CMC_Strategy`](./05_Clinical_Medical_and_CMC_Strategy/00_DOMAIN_README.md) | Phase I–III clinical development, Medical Affairs/publications/IIS, CMC & CDMO manufacturing strategy | 3 |
| [`06_Clinical_Data_Operations_and_CDM`](./06_Clinical_Data_Operations_and_CDM/00_DOMAIN_README.md) | Clinical DMP/eCRF data flow, ICH E6(R3) RBQM & central monitoring, query/DB lock readiness, enrollment ops, CDISC SDTM/ADaM submission readiness | 5 |
| [`07_Data_Engineering_BI_and_Analytics`](./07_Data_Engineering_BI_and_Analytics/00_DOMAIN_README.md) | Healthcare SQL warehouses, Python analytics, biostatistics/causal inference (PSM/IPTW/DiD), BI/KPI architecture, ETL/ELT governance | 5 |
| [`08_Pharma_Healthcare_Data_Science_and_ML`](./08_Pharma_Healthcare_Data_Science_and_ML/00_DOMAIN_README.md) | Precision medicine/omics ML, patient risk stratification & fairness, clinical NLP/medical LLM, PK/PD/QSP & Project Optimus, FDA AI Credibility/PCCP/SaMD MLOps | 5 |
| [`09_Consulting_QA_and_AI_Governance`](./09_Consulting_QA_and_AI_Governance/00_DOMAIN_README.md) | Engagement scoping & storylines, RFP/proposal builder, deliverable red-team QA, enterprise AI use-case governance | 4 |
| [`10_Business_Analysis_and_Pharma_Consulting`](./10_Business_Analysis_and_Pharma_Consulting/00_DOMAIN_README.md) | BABOK v3 BRD/FRD/RTM, HL7 FHIR/EDI/Part 11/FDA CSA UAT, MECE issue trees, CFO NPV/TCO ROI, M&A PMI/TSA/ADKAR OCM, hospital/payer RCM & 340B, SteerCo alignment | 7 |

---

## Standard Package Structure (Per Agent)

Each agent directory contains:
1. `1_instructions.txt` (or `*_instructions.txt`) — System prompt strictly `< 8,000` characters for Microsoft Copilot Studio.
2. `2_knowledge.md` (or `*_knowledge.md`) — 90-day domain playbook, formulas, and anti-patterns.
3. `2b_volatile_context.md` (or `*_volatile_context.md`) — 30-day regulatory, policy, and market context (FDA/EMA/CMS/IRA/EU AI Act).
4. `3_config_and_tests.md` (or `*_config_and_tests.md`) — Copilot Studio name, description, settings (`Allow ungrounded responses: OFF`), starters, and 6+ trap/acceptance tests.
5. `<agent_folder>.zip` — Ready-to-download bundle paired alongside each folder (unzip to get the 4 setup files).

Additional reference docs:
- [`_shared_references`](./_shared_references) — Preserved shared evidence, ethics, and forecasting standards.

---

## Quick Start in 60 Seconds

```bash
git clone https://github.com/AkshatJain0707/pharma-healthcare-copilot-agents.git
```

Or download any single `.zip` directly from GitHub, unzip it, and follow **[HOW_TO_USE_COPILOT_STUDIO.md](./HOW_TO_USE_COPILOT_STUDIO.md)**.

## Contributing & Community

Contributions, updated `2b_volatile_context.md` regulatory patches, and new standalone domain agents are welcome via Pull Requests and Issues!

## License

Free and open source for all under the **[Apache License 2.0](./LICENSE)**.
