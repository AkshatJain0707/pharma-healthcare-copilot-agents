# pharma-healthcare-copilot-agents

A domain-organized library of **60 standalone Microsoft Copilot Studio AI Agents** built for **Biopharma, Biotech, MedTech, Health Systems, and Healthcare Consulting**, engineered with 90-day playbooks, 30-day regulatory/market volatile context (verified **4 December 2026**), prompt-injection guardrails, and ready-to-import `.zip` packages.

Every agent is **100% standalone** (zero cross-agent handoffs or dependencies), verified strictly under Copilot Studio's **8,000-character instruction limit**, and audited for evidence discipline and zero metric fabrication.

> Start here: **[HOW_TO_USE_COPILOT_STUDIO.md](./HOW_TO_USE_COPILOT_STUDIO.md)** (step-by-step beginner guide) · **[00_AGENT_CATALOG.md](./00_AGENT_CATALOG.md)** (full 60-agent directory & file map).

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

## Standard Package Structure (Per Agent)

Each agent directory contains:
1. `1_instructions.txt` (or `*_instructions.txt`) — System prompt strictly `< 8,000` characters for Microsoft Copilot Studio.
2. `2_knowledge.md` (or `*_knowledge.md`) — 90-day domain playbook, formulas, and anti-patterns.
3. `2b_volatile_context.md` (or `*_volatile_context.md`) — 30-day regulatory, policy, and market context (FDA/EMA/CMS/IRA/EU AI Act).
4. `3_config_and_tests.md` (or `*_config_and_tests.md`) — Copilot Studio name, description, settings (`Allow ungrounded responses: OFF`), starters, and 6+ trap/acceptance tests.
5. `<agent_folder>.zip` — Ready-to-archive bundle paired directly alongside each folder.

Additional folders:
- [`_shared_references`](./_shared_references) — Preserved shared evidence, ethics, and forecasting standards.

## License

Licensed under the [Apache License 2.0](./LICENSE).
