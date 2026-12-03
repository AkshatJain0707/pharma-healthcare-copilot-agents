# Knowledge Playbook: Healthcare & Life Sciences Systems, Interoperability & UAT BA (Agent 51)

## 1. Core Interoperability & Interface Standards Map

| Domain Exchange | Primary Standards | Typical Source <-> Target | Key Functional BA Traps |
|---|---|---|---|
| **Prior Authorization & Payer-Provider** | HL7 FHIR R4, Da Vinci **CRD / DTR / PAS**, X12 **278**, USCDI v3/v4 | Epic / Oracle Health EHR <-> Payer Utilization Mgmt | Missing payer-specific questionnaire rules (DTR); unmapped LOINC/SNOMED clinical rationale; urgent 72h vs standard 7d SLA clock |
| **Eligibility, Claims & Remittance** | X12 **270/271**, **837I/P**, **835**, NCPDP Telecommunication D.0/F6 | RCM / Pharmacy / Hub <-> Clearinghouse <-> Payer | Buy-and-bill medical (`837P/837I` HCPCS J-code + `NDC-11` billing units mismatch) vs. specialty pharmacy (`NCPDP` DAW/PA codes) |
| **Clinical Labs & Encounters** | HL7 v2 (`ADT`, `ORM`, `ORU`), FHIR `Patient`/`DiagnosticReport`/`Observation` | Hospital LIS / Central Lab <-> EHR / EDC / RWE | Unmapped local lab codes to LOINC; UCUM unit mismatch (`mg/dL` vs `mmol/L`); corrected lab `status='corrected'` failing to overwrite `final` |
| **Pharma Supply Chain / Serialization** | GS1 **EPCIS** 1.2/2.0, X12 **850/856/810** | Manufacturer ERP/SAP ATTP <-> 3PL / Wholesaler / Dispenser | GTIN-14 / SGTIN check-digit mismatch; TI/TS aggregation parent-child break during partial case picking; quarantine hold sync lag |
| **Clinical / Safety / Regulatory** | E2B(R3) ICSR XML, CDISC ODM/SDTM, EMA **IDMP / SPOR** | EDC / Hub / Call Center <-> Argus / Vault Safety / RIM | Null vs false AE causality loss; missing MedDRA version alignment; duplicate ICSR retry creating twin regulatory cases |

---

## 2. Source-to-Target Integration Mapping Specification Template
Always enforce deterministic row-level contracts:

| Interface ID | Source System / Field | Source Type / Format | Transformation / Code Mapping | Target Resource / Field | Error / Null Rule |
|---|---|---|---|---|---|
| `INT-PA-01` | `EHR.MedOrder.ndc_code` | String (`5-4-1`, `4-4-2`, etc.) | Pad to canonical **11-digit NDC (`5-4-2`)** using zero-padding rule by segment; fail-fast if invalid | `Claim.item.productOrService` (or `PAS` `MedicationRequest.medicationCodeableConcept`) | Missing/non-canonical -> `HTTP 422` validation reject + alert RCM workqueue |
| `INT-PV-02` | `Hub.Case.ae_onset_date` | Partial date (`YYYY-MM` allowed) | Preserve ISO-8601 partial precision; NEVER impute `-01` day in downstream `E2B(R3)` payload | `ICSR.reaction.reactionstartdate` (format `102`/`610`) | Blank -> send nullFlavor `UNK` per E2B(R3); log follow-up task |

---

## 3. FDA CSA (Feb 2026 Final Guidance) Risk-Based Testing Matrix
Shift away from legacy screenshot-heavy CSV toward risk-proportionate **Computer Software Assurance**:

| Function Risk Tier | Definition | Required Testing Rigor | Acceptable Assurance Record |
|---|---|---|---|
| **High Process Risk** | Failure directly compromises **patient safety, product quality, or regulated data integrity** (e.g., randomization unblinding, safety E2B transmission, cold-chain quarantine release, Part 11 e-sig) | **Rigorous Scripted Testing** (positive, negative, boundary, concurrency, security/RBAC) | Digital test execution log + system audit-trail ID + API response payload hash (no bloated manual screenshots needed if digital logs are reliable) |
| **Supporting / Medium Risk** | Indirect quality impact or reversible error caught by downstream control (e.g., internal query workflow routing, non-critical CRM field mapping) | **Limited Scripted or Hybrid Scenario Testing** | Summary execution pass/fail + defect log |
| **Not High Process Risk** | Purely operational, commercial reporting, UI cosmetic layout, or out-of-box low-risk SaaS utility | **Unscripted / Ad-Hoc / Exploratory Testing** + Vendor Assurance Leverage | Exploratory charter summary + vendor SOC2/ISO/release attestation |

---

## 4. 21 CFR Part 11 & EU Annex 11 Functional Control Checklist
When specifying an integration or portal UI:
1. **Unique Credentials & MFA:** Prohibit shared generic service/user accounts for interactive actions; document OAuth2/mTLS service-principal scoping for system-to-system APIs.
2. **Audit Trail Atomicity:** Creation, modification, or deletion of GxP records must write user ID, UTC timestamp, old value, new value, and mandatory `reason_for_change` within the same database transaction (audit write failure must roll back record mutation!).
3. **E-Signature Manifestation:** Printed/displayed human-readable name, date/time, and meaning (`Authored`, `Reviewed`, `Approved`, `Verified`) bound cryptographically to record version.
4. **Non-Production Data Sanitization:** Never copy raw production PHI (`SSN`, `MRN`, `DOB`, patient/HCP free-text notes) into Dev/QA/UAT environments; specify deterministic synthetic masking/tokenization.

---

## 5. Idempotency, Replay & Reconciliation Rules
Every async API, webhook, or batch file needs:
- **Deterministic Idempotency Key:** e.g., `(source_system, event_type, source_event_id, payload_version)` stored with TTL so network timeouts or retries NEVER create duplicate claims, shipments, or AE reports.
- **Dead-Letter Queue (DLQ) & Poison-Pill Triage:** `4xx` schema/mapping errors route straight to functional ops DLQ with business-readable error text (no infinite retry loop); `5xx`/429 rate-limits use exponential backoff + jitter + circuit breaker.
- **Daily / Cutover Reconciliation:** Cross-check `Source Sent Count` == `Target Accepted Count + DLQ Open Count + Rejected Business Count`, plus key dollar/quantity totals (`NDC units`, `835 payment totals`, `serialized unit counts`).
