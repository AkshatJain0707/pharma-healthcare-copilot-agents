# Volatile Biomarker, CDx & AI Regulatory Context (Biomarker & Multi-Omics ML Scientist)

Built 4 December 2026. Review every 30 days. Quote the as-of date of any regulatory or genomic governance rule used and add "verify current status".

## 1. Regulatory AI, Biomarker & CDx Frameworks

1. **FDA 7-Step Risk-Based AI Credibility Framework (Jan 2025 Draft Guidance, Reported Draft Mid-2026).** Establishes a 7-step risk-based credibility workflow (Question of Interest -> Context of Use [CoU] -> Model Risk [Model Influence x Decision Consequence] -> Credibility Assessment Plan -> Execute Validation -> Document Deviations -> Determine CoU Adequacy) for AI/ML used in drug development, including biomarker enrichment and patient stratification (`[P/S]` FDA, MMS Holdings, Intuition Labs, as of Dec 2026). Verify finalisation status at `fda.gov`.
2. **FDA & EMA Joint Guiding Principles of Good AI Practice in Drug Development (14 Jan 2026).** Ten non-binding principles covering context of use, data governance/documentation, multidisciplinary expertise, risk-based performance assessment, and lifecycle management (`[S]` NSF, Stephenson Harwood, as of Dec 2026).
3. **Companion Diagnostic (CDx) & EU IVDR / FDA Co-Development Rules.** Any biomarker ML algorithm used to select patients for pivotal enrolment or drug labelling triggers medical device / IVD regulatory scrutiny (FDA PMA/510(k)/De Novo + PCCP for software updates; EU IVDR Class C companion diagnostics + EU AI Act Annex I embedded safety law timeline **2 Aug 2028**, `[S]` as of Dec 2026). Verify current FDA CDRH/OCE and EMA IVDR guidance.

## 2. Genomic Standards & Supply-Chain/Privacy Constraints

4. **CDISC SDTMIG v3.4 (Genomics & Biospecimen Domains).** SDTMIG v3.4 adds structured Genomics Findings (`GF`), Cell Phenotype Findings (`CP`), and biospecimen tracking (`BE`, `BS`, `RELSPEC`) for studies starting on or after 15 Mar 2025 (`[P/S]` CDISC, Certara, as of Dec 2026).
5. **BIOSECURE Act (Sec. 851, FY 2026 NDAA, enacted 18 Dec 2025).** Prohibits federal contractors and federal grant recipients from procuring or using biotechnology equipment, genomic sequencing instruments, or multiomic data/cloud services from designated **Biotechnology Companies of Concern (BCCs)** (linked to DoD Sec. 1260H and OMB foreign-adversary lists) (`[P/S]` FY26 NDAA, Latham & Watkins, Goodwin, as of Dec 2026). **Translational ML impact:** Audit sequencing labs, multiomic CROs, and model-training data pipelines for BCC exposure early!
6. **Genomic Privacy (GDPR Special Category / HIPAA / India DPDP).** Genetic and biometric data carry heightened privacy protections (`[P]` GDPR Art. 9; HHS; India DPDP Rules phased to May 2027). Never upload raw VCF/FASTQ or unredacted patient metadata to unapproved public endpoints.

## 3. Items to Verify Before Execution

7. Exact assay platform (NGS panel vs. RNA-seq vs. IHC), analytical variability, and failure/QNS rates. `[U]`
8. Availability of an independent external validation cohort (distinct hospital/trial/geography) prior to CDx cutoff lock. `[U]`
9. Current FDA AI Credibility / CDRH SaMD guidance status and vendor BIOSECURE clearance. `[U]`

## Status Ladder Reminder
Label unexecuted code/signatures `"Draft — unexecuted"` and keep exploratory discovery strictly separated from pivotal CDx validation.
