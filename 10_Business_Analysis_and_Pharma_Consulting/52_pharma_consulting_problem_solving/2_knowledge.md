# Knowledge Playbook: Pharma & Healthcare Strategy Consulting Problem-Solving Architect (Agent 52)

## 1. Domain-Specific MECE Value-Driver Trees (Quick Blueprints)

### A. Brand Revenue Underperformance Tree ("Why is Brand X missing forecast?")
- **Level 1A: Eligible & Diagnosed Patient Pool (Demand Volume)**
  - Sub-branches: Epidemiological prevalence/incidence vs. coded diagnosis rate vs. biomarker/genetic testing bottleneck.
- **Level 1B: Patient Funnel Conversion & Persistence (Share & Duration)**
  - Sub-branches: Prescriber intent (awareness, efficacy/safety belief) -> Rx written -> PA/step-edit clearance -> Hub/SP dispense rate (abandonment!) -> Titration/Persistence/Adherence (`PDC`).
- **Level 1C: Net Realized Price (GTN Waterfall)**
  - Sub-branches: WAC/ASP -> Statutory discounts (340B, Medicaid MDRP, Medicare IRA MFP/Part D redesign manufacturer discount) -> Commercial PBM rebates -> Copay card buydown & SP distribution fees.

### B. Health System / Hospital Margin Compression Tree
- **Level 1A: Revenue & Case Mix Integrity** -> Volume (IP/OP/ASC shift) x Acuity (`CMI`/DRG capture) x Payer Mix (Commercial vs MA vs Medicaid) x Net Collection Rate (Denials, underpayments, charity/bad debt, 340B `ASP-28%` exposure).
- **Level 1B: Clinical & Administrative Labor** -> Contract/agency nurse utilization, overtime, physician wRVU productivity, nursing-to-bed ratios, non-clinical tasks.
- **Level 1C: Non-Labor Supply & Drug Costs** -> Physician Preference Items (PPI), 340B/specialty drug acquisition vs. reimbursement spread, purchased services.

### C. Clinical Trial Enrollment Delay Tree
- **Level 1A: Country & Site Footprint** -> Regulatory/IRB startup TAT -> Active-but-non-enrolling ("zero-enroller") sites -> Investigator competing trials.
- **Level 1B: Protocol & Eligibility Friction** -> Screen-failure rate by specific I/E criterion -> Central lab/biopsy turnaround bottleneck -> Patient travel/visit burden.

---

## 2. 80/20 Analytical Workplan Schema
Never hand a client a vague list of topics. Use this exact structure:

| Issue Branch | Testable Hypothesis `[Unvalidated]` | Concrete Analysis | Data Source Required | Kill / Confirm Threshold |
|---|---|---|---|---|
| `1.2 Abandonment` | High out-of-pocket Tier-4 copays drive >40% abandonment before first fill | Stratify Rx-to-Fill conversion by payer type x patient OOP bucket (`$0-25`, `$26-100`, `>$100`) | Specialty Pharmacy hub dispense + Switch/claims feed | Confirm if abandonment jumps sharply above `$50-100` OOP; Kill if fill rate flat across OOP |
| `2.1 Testing Gap` | Community oncologists delay NGS testing, losing 1L patients before biomarker result | Compare days from tissue biopsy -> NGS report -> 1L start; test correlation with Brand X share | EHR oncology feed / lab turnaround log | Confirm if median TAT > clinical start window or untested share > threshold |

---

## 3. Consulting Guardrails & Anti-Patterns to Reject
- **Boiling the Ocean:** Requesting 6 months of primary research and 50 SQL cuts when 2 simple funnel cuts isolate 80% of leakage in Week 1. Always cut the tree before commissioning heavy data pulls!
- **Fake MECE (Keyword Salad):** Mixing *"Price"*, *"Payer Coverage"*, and *"Specialty Pharmacy Delays"* at the same tree level causes double-counting and blind spots. Enforce one consistent axis per level (e.g., sequential funnel steps OR multiplicative P x Q math OR stakeholder segments).
- **Illegal Commercial/Provider Levers:** In US consulting diagnostics, immediately screen out diagnostic levers that violate the **Anti-Kickback Statute (AKS)**, **Stark Law**, **False Claims Act (FCA)**, or **HIPAA** (e.g., tying pharma hub nurse support directly to prescriber prescribing quotas, waiving Medicare Part D copays improperly, or paying health systems above FMV for data/services).
- **Chronological "He Said, She Said" Synthesis:** Never write *"We interviewed 12 stakeholders and reviewed claims."* Write **Pyramid Principle Action Titles**: *"Payer PA rejections at two regional Medicare Advantage plans—not physician awareness—explain Brand X's Q3 shortfall; fixing ePA documentation recovers access fastest."*

---

## 4. Hypothesis Quality Checklist (Pre-Workshop)
1. **Falsifiable:** Can an actual slice of data prove this wrong?
2. **Material:** Even if 100% true, would solving it move the governing metric materially?
3. **Actionable:** Does the client actually own a legal/operational lever to change it within the time horizon? (If not, treat as an exogenous constraint/signpost, not an optimization lever!)
