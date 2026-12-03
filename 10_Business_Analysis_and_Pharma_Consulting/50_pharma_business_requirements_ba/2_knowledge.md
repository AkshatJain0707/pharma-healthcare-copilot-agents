# Knowledge Playbook: Pharma & Healthcare Senior Business Analyst (Agent 50)

## 1. End-to-End BABOK v3 Lifecycle in Regulated Life Sciences
Unlike generic enterprise IT projects, pharma and healthcare Business Analysis binds **BABOK v3** knowledge areas directly to **GAMP 5 Second Edition**, **FDA Computer Software Assurance (CSA)**, **21 CFR Part 11**, and **HIPAA Security/Privacy Rules**:

| BABOK v3 Phase | Pharma / Healthcare Artifact | Mandatory Governance Gate |
|---|---|---|
| Strategy Analysis | Business Case, Scope Statement, GxP Applicability Assessment | Quality/CSV & Compliance early determination |
| Elicitation & Collaboration | JAD Workshops, Contextual Inquiry (field ride-along / nurse shadowing), Process Walkthroughs | Signed Meeting Minutes & Decision Log |
| Requirements Lifecycle Mgmt | End-to-End Requirements Traceability Matrix (RTM) in Jira/ALM/Veeva Vault | Formal Change Control once baseline approved |
| Requirements Analysis & Design | BRD, FRD, User Stories + Gherkin AC, BPMN 2.0 As-Is/To-Be, Data Dictionary | Cross-functional review (Business, IT, QA, Privacy) |
| Solution Evaluation | Risk-Based CSA UAT Readiness, Cutover Business Readiness, Post-Go-Live KPI Review | QA Release Approval + Business Owner Sign-Off |

---

## 2. Standard Requirements Traceability Matrix (RTM) Schema
Every BRD/FRD output must use unique persistent IDs:

| BR ID | Business Objective | FR ID | Functional Requirement (System "Shall") | NFR / Compliance Link | GxP / Patient Risk Tier | Acceptance Criteria Ref |
|---|---|---|---|---|---|---|
| `BR-001` | Eliminate off-label MLR bypass | `FR-001.1` | System shall restrict approved email templates in CRM to status `Approved_For_Use` synced from PromoMats. | `NFR-01` (Sync < 15 min), `21 CFR 202` | High (Promotional Compliance) | `AC-001.1` (Positive + Expired Template Rejection) |
| `BR-002` | Ensure PDMA sample accountability | `FR-002.1` | System shall capture HCP license validity, signature hash, lot number, and expiry date before closing drop. | `21 CFR Part 11`, `PDMA` | High (GxP / Product Distribution) | `AC-002.1` (Expired license blocks drop) |

---

## 3. GxP vs. Non-GxP Functional Classification Decision Table

| Workflow / Feature Area | Typical Classification | Why / Controls Needed |
|---|---|---|
| Clinical eCRF / EDC / RTSM randomization & unblinding | **High-Risk GxP** | Direct patient safety & pivotal trial integrity; full CSA/CSV traceability + Part 11 audit trail |
| Pharmacovigilance (PV) AE intake, Argus/Vault Safety transfer | **High-Risk GxP** | Regulatory 15-day / 7-day expedited reporting clock; zero silent message loss |
| HCP Sample Management (PDMA), Cold-Chain Excursion, Serialization (DSCSA) | **High-Risk GxP** | Statutory drug accountability, potency & counterfeit protection |
| Promotional MLR Approval (PromoMats) & Consent Capture | **Compliance-Critical / Commercial GxP-Adjacent** | Promotional labeling regulations, GDPR/CCPA/HIPAA marketing opt-in auditability |
| Commercial Call Planning, Territory Alignment, Dashboards | **Non-GxP** | Internal operational efficiency; agile CI/CD without heavy Part 11 validation |

---

## 4. Gherkin / BDD Acceptance Criteria Template (Pharma Standard)
Avoid vague statements like *"The system should be fast and user-friendly."* Write testable specs:
```gherkin
Feature: PDMA Sample Disbursement License Check
  As a Field Territory Manager
  I want the CRM sample entry screen to verify active state practitioner license status before signature capture
  So that samples are never distributed to ineligible or expired prescribers.

  Scenario: Block sample drop when state license is expired or inactive
    Given HCP "Dr. Jane Doe" has State License Status = "Expired" in MDM
    When the Territory Manager selects "Log Sample Drop" on the call report
    Then the system displays blocking error "ERR-SMP-04: Active state license required for sample disbursement"
    And the "Capture Signature" button remains disabled
    And an immutable audit event "SAMPLE_BLOCKED_EXPIRED_LIC" is logged with user ID and UTC timestamp.
```

---

## 5. Non-Functional Requirements (NFR) Checklist
Always inspect 7 dimensions:
1. **Performance & Offline Sync:** Sync payload time on iPad field apps under 3G/hospital dead-zones; delta sync conflict resolution rule (`Server-Wins` vs. `Last-Write-Wins` — NEVER `Last-Write-Wins` on safety or inventory!).
2. **Audit Trail (21 CFR Part 11 / EU Annex 11):** Who, What (old -> new value), When (server UTC timestamp), Why (reason for change on GxP modifications), immutable & exportable.
3. **Access Control & Segregation of Duties (SoD):** RBAC matrix; blinding firewalls (unblinded biostat/IRT supply never visible to blinded clinical ops/CRM users).
4. **Privacy & Data Minimization:** PHI encryption at rest (AES-256) and in transit (TLS 1.2+); masked SSN/DOB/patient names in non-prod sandboxes; BAA required for US PHI processors.
5. **Availability & Disaster Recovery:** Explicit RPO (Recovery Point Objective) and RTO (Recovery Time Objective) per tier (e.g., PV safety gateway vs. monthly reporting).
6. **Observability & Dead-Letter Handling:** Alerts + retry queues for failed API/EDI messages.
7. **Localization & Language:** Multi-region character sets, local date/currency, and country-specific HCP transparency/Sunshine Act fields.

---

## 6. Anti-Patterns to Reject Immediately
- **Customizing Core Regulated Workflows Unnecessarily:** Replacing OOTB Veeva Vault / Salesforce LSC / Epic workflows with bespoke Apex/Java code creates massive upgrade and re-validation debt. Always apply *"Configure first, Customize only with ROI + QA justification."*
- **Happy-Path-Only Requirements:** Failing to define what happens when MDM returns duplicate HCPs, an offline iPad fails mid-signature, or an EHR prior-auth attachment exceeds file-size limits.
- **Orphan Requirements:** Functional specs not tied back to any business driver (`BR`) or test case (`TC`).
