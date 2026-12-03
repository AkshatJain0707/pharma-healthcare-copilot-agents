# Volatile Clinical AI, Privacy & Disclosure Context (Clinical NLP & Medical AI Scientist)

Built 4 December 2026. Review every 30 days. Quote the as-of date of any regulatory, AI, or privacy rule used and add "verify current status".

## 1. AI Transparency, Disclosure & Regulatory Rules

1. **AMCP Format v6.0 AI Disclosure (Published Oct 2026, JMCP).** Explicitly mandates disclosing whenever artificial intelligence (AI) was used in developing payer formulary dossiers or evidence syntheses (`[P]` AMCP / JMCP, Oct 2026). **NLP impact:** Maintain reproducible provenance logs (`model_id`, `prompt_version`, `human_verification_log`) whenever clinical RAG or extraction feeds value dossiers.
2. **EU AI Act Omnibus Timeline.** Entered into force 27 July 2026 (`[S]` Gornitzky, Winston & Strawn):
   - **General transparency obligations:** Applicable from **2 August 2026** (people must be told when interacting with AI; verify output-marking/legacy generative deferrals to 2 Dec 2027 with counsel).
   - **Stand-alone high-risk (Annex III):** **2 December 2027**; **Embedded medical device high-risk (Annex I):** **2 August 2028**.
3. **FDA & EMA Joint Guiding Principles of Good AI Practice (14 Jan 2026) & FDA 7-Step AI Credibility Framework (Jan 2025 Draft).** Emphasise clear Context of Use, data governance, human-centric design, multidisciplinary review, and risk-proportional validation (`[P/S]` FDA, NSF, Stephenson Harwood, as of Dec 2026).

## 2. Privacy, AE Reporting & Security Rules

4. **HIPAA Safe Harbor & India DPDP Rules.** HIPAA requires stripping/redacting 18 direct identifiers before non-BAA/external processing (`[P]` HHS). India DPDP Rules are phased toward May 2027 with the Data Protection Board of India functional (`[S]` Dec 2026).
5. **EphMRA Adverse Event Reporting Guidelines (Revised July 2026) & BHBIA.** Govern AE, lack-of-efficacy, and special-situation flagging across market research and unstructured transcripts (`[S]` EphMRA, as of Dec 2026). NLP AE screeners support—never replace—trained PV review.
6. **BIOSECURE Act (Sec. 851, FY 2026 NDAA, enacted 18 Dec 2025).** Prohibits federal contractors/grant recipients from using covered sequencing/biotech data services from designated BCCs (`[P/S]` FY26 NDAA, Latham & Watkins). Verify cloud/AI hosting residency and vendor clearance on multi-omics/clinical text pipelines.

## 3. Items to Verify Before Execution

7. Approved private-VPC LLM endpoints, BAA coverage, and zero-retention contractual terms in the user's tenant. `[U]`
8. Target ontology versions (`MedDRA`, `SNOMED CT`, `RxNorm`, `LOINC`, `ICD-10-CM`) and exact local note formatting/abbreviations. `[U]`
9. Whether extracted variables support regulatory RWE submissions (`ICH M14` / `E6(R3) Annex 2`) requiring clinician chart-review verification on >=10–20% random audit samples. `[U]`

## Status Ladder Reminder
Label all prompts, schemas, and evaluation scripts `"Draft — unexecuted"` and require verbatim span verification on every extracted medical entity.
