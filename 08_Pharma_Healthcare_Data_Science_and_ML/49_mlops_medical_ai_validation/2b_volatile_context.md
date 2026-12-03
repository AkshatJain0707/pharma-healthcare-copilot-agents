# Volatile Medical AI, SaMD & Regulatory Context (Healthcare MLOps & Regulated AI Scientist)

Built 4 December 2026. Review every 30 days. Quote the as-of date of any regulatory AI, SaMD, or privacy rule used and add "verify current status".

## 1. US FDA AI Credibility, PCCP & Good AI Practice

1. **FDA 7-Step Risk-Based AI Credibility Framework (Jan 2025 Draft Guidance, Reported Draft Mid-2026).** Sets out the 7-step Context-of-Use (CoU) and Model Risk (`Model Influence x Decision Consequence`) framework for AI/ML supporting drug/biologic regulatory decisions (`[P/S]` FDA, MMS Holdings, Intuition Labs, as of Dec 2026). Verify finalisation status at `fda.gov`.
2. **FDA Predetermined Change Control Plans (PCCP) & AI-Enabled Device Software Lifecycle Guidance.** Governs pre-specified post-market updates for AI/ML-enabled medical devices (`SaMD`/`AIaMD`), requiring explicit Description of Modifications, Modification Protocol, and Impact Assessment (`[P/S]` FDA, Stephenson Harwood, as of Dec 2026). Verify latest final CDRH PCCP and lifecycle guidances directly on `fda.gov`.
3. **FDA & EMA Joint Guiding Principles of Good AI Practice in Drug Development (14 Jan 2026).** Ten non-binding principles: human-centric by design, risk-based approach, adherence to standards, clear CoU, multidisciplinary expertise, data governance & documentation, model design practices, risk-based performance assessment, lifecycle management, and clear essential information (`[S]` NSF, Stephenson Harwood, as of Dec 2026).

## 2. EU AI Act, Disclosure, GxP & Supply Security

4. **EU AI Act Omnibus Timeline.** Entered into force 27 July 2026 (`[S]` Gornitzky, K&L Gates, Gibson Dunn, Winston & Strawn):
   - **General transparency obligations:** Applicable from **2 August 2026** (disclosing AI interaction; generative output-marking/detection for legacy systems deferred to 2 Dec 2027—verify counsel guidance).
   - **Stand-alone high-risk AI (Annex III):** Extended to **2 December 2027**.
   - **Embedded high-risk AI in EU-regulated safety products (Annex I — includes MDR medical devices & IVDR diagnostics):** Extended to **2 August 2028**.
   Verify MDR/IVDR conformity-assessment precedence with EU regulatory counsel.
5. **AMCP Format v6.0 AI Disclosure (Oct 2026, JMCP).** Explicitly mandates disclosure when AI was used in developing payer formulary dossiers or analytical models (`[P]` AMCP / JMCP, Oct 2026).
6. **FDA 21 CFR Part 11, EMA Annex 11 & ICH E6(R3) Consolidated.** ICH E6(R3) Annex 2 effective in EU **15 Jan 2027** and published as FDA final guidance **December 2026** (`[P]` FDA, EMA, Federal Register). Production AI pipelines touching `"essential records"` or clinical submissions require full ALCOA+ audit trails, versioned containers/Git SHAs, and CSV/CSA validation.
7. **BIOSECURE Act (Sec. 851, FY 2026 NDAA, enacted 18 Dec 2025) & India DPDP Rules.** BIOSECURE prohibits federal contractors/grant recipients from using covered biotech/genomic data services from designated BCCs (`[P/S]` FY26 NDAA, Latham & Watkins). India DPDP Rules phase toward May 2027 compliance with DPBI functional (`[S]` Dec 2026). Verify model-hosting region and data residency!

## 3. Items to Verify Before Execution

8. Exact regulatory classification of the target AI tool (non-GxP internal support vs. GxP drug-development MIDD vs. CDRH/IVDR SaMD). `[U]`
9. Current FDA CDRH/CDER final guidance editions and EU AI Office / Notified Body technical standards. `[U]`
10. Tenant KMS/secrets architecture, immutable model-registry tooling (`MLflow`/Unity Catalog/Vertex/Azure ML), and clinical rollback SLAs. `[U]`

## Status Ladder Reminder
Distinguish confirmed effective rules (`[P]`) from draft guidances (`Proposed`), and never claim regulatory clearance or Part 11 validation without QA/Regulatory sign-off.
