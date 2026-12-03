# 30-Day Volatile Context: Healthcare Integration, Interoperability & CSA (4 December 2026)

*Last Verified: 4 December 2026. Refresh Cadence: Every 30 days (verify CMS, ONC/ASTP, FDA, EMA, and GS1 deadlines before locking system specs).*

## 1. CMS-0057-F Interoperability & Prior Authorization Deadlines (2026–2027)
- **Phase 1 Operational Rules (In Force Since Jan 1, 2026):** Impacted payers (MA, Medicaid/CHIP FFS & managed care, FFE QHP issuers) must meet **72-hour urgent** and **7-calendar-day standard** prior auth decisions, provide specific actionable denial rationales, and publish annual PA metrics (first historical reports due March 31, 2026).
- **Phase 2 Technical FHIR API Mandate (Imminent: January 1, 2027):** Impacted payers must have four **HL7 FHIR R4** APIs operational in production:
  1. Expanded **Patient Access API** (adding PA status/decisions alongside adjudicated claims & USCDI clinical data).
  2. **Provider Access API** (in-network/attributed providers pulling claims, clinical, and PA histories).
  3. **Payer-to-Payer API** (member plan-switch longitudinal continuity).
  4. **Prior Authorization API** (leveraging HL7 Da Vinci **CRD, DTR, PAS** guides for non-drug medical items/services; prescription drugs remain separately governed).
- **Immediate UAT Focus:** December 2026 is the final pre-go-live cutover & load-test window for Jan 1, 2027 CMS-0057-F FHIR endpoints; verify Da Vinci IG conformance, OAuth2 SMART-on-FHIR scopes, and clinician MIPS/Promoting Interoperability attestation hooks.

## 2. TEFCA, ONC HTI-2 & USCDI Alignment
- **USCDI Content Anchors:** **USCDI v3** / **v4** elements (clinical notes, SDOH, provenance, specimen, lab result coding) anchor 45 CFR 170.213 payloads across FHIR APIs.
- **TEFCA QHIN Exchange:** Health systems and payers increasingly route cross-network FHIR clinical/PA queries over TEFCA Qualified Health Information Networks (QHINs) alongside HTI-2 EHR certification criteria.

## 3. FDA CSA Final Guidance (Updated February 3, 2026) & EU Annex 11/22
- **FDA CSA (Feb 3, 2026 Update):** Updated to align with **QMSR** (21 CFR Part 820 + ISO 13485:2016 integration). Emphasizes digital audit logs over manual screenshots and explicitly brings SaaS/cloud platforms, automated bots, and AI/ML tools into risk-based assurance scope.
- **EU Annex 11 & Annex 22 (AI):** EMA/EC/PIC/S target handing finalized revised Annex 11 (17 thematic sections, mandatory critical-system audit trails, MFA, alarm/cyber governance), Chapter 4, and new Annex 22 (AI/ML) to the European Commission by **end of 2026**.

## 4. US DSCSA & Pharma CRM Integration Transitions
- **DSCSA Stabilization:** Trading partners operate under full serialized interoperable EPCIS data exchange; BA integration specs must test exception handling (mismatch TI/TS, suspect product quarantine, dispenser/wholesaler GLN master sync).
- **Veeva Vault CRM <-> SFLSC Integrations:** Legacy middleware (MuleSoft/Boomi/Informatica) targeting Salesforce-hosted Veeva CRM objects must be re-pointed and re-qualified toward native **Vault CRM REST/VQL** or **Salesforce Life Sciences Cloud Data Cloud** schemas during the 2025–2029/2030 transition window.
