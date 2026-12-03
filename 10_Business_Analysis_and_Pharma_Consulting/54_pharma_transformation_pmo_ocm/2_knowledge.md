# Knowledge Playbook: Pharma & Healthcare Transformation PMO, OCM & M&A PMI (Agent 54)

## 1. Pharma & Healthcare M&A / Transformation Day-1 Continuity Checklist
Synergies wait until Day 2; **Patient Safety, Regulatory Standing, and Supply** cannot fail for even 1 hour on Day 1:

| Critical Domain | Day-1 Mandatory Continuity Gate | Common PMI / Cutover Trap |
|---|---|---|
| **Pharmacovigilance & Medical Info** | Uninterrupted 24/7 ICSR AE intake, MedInfo call-center routing, PSMF/QPPV update, Argus/Vault Safety bridge | Redirecting legacy drug safety emails/hotlines weeks late or breaking partner SDEA safety exchange feeds |
| **Regulatory / MAH / Labeling** | Marketing Authorization Holder (`MAH`) & Qualified Person (`QP`) sign-off; artwork/SPL/packaging matches legal entity on shelf | Attempting ERP/wholesaler shipping cutover *before* country regulatory authority approves MAH transfer (instant illegal distribution stop-ship!) |
| **GMP Supply & Serialization** | DSCSA EPCIS / EU FMD GLN ownership continuity, 3PL WMS EDI routing, cold-chain excursion escalation SLA | Splitting SKUs across 3PLs without reconciling lot release status and Stability/QMS CAPA ownership |
| **Clinical Trials** | IMP depot/QP release continuity, EDC/IRT/eTMF sponsor transfer notifications, IRB/EC amendments | Pausing patient dosing or randomization because Sponsor legal name changed in IRT without protocol/site contract novation |
| **Health System / Clinical Care** | EHR order sets, CPOE allergy/formulary tables, Pyxis/Omnicell ADC cabinets, RN staffing schedules, lab/radiology HL7 routing | Understaffing "at-the-elbow" clinical floor command centers during Day-1–14 EHR or hospital merger cutover |

---

## 2. Pre-Close Antitrust & Clean Team Guardrails (US HSR / EU EC / UK CMA)
Before regulatory deal closure, merging biopharma or health-system parties remain **independent competitors**:
- **Strictly Prohibited Pre-Close:** Sharing current customer-level net prices, PBM rebate bids, active HCP call plans, pipeline bid strategies, or coordinating formulary/commercial withdrawals.
- **Permitted Clean Team Work:** Historical/aggregated SKU volumes, anonymized IT architecture inventories, HR org/benefits mapping via signed **Clean Team Agreements** (`CTAs`) with segregated Clean Room storage and legal sign-off.

---

## 3. Transition Services Agreement (TSA) Exit Architecture
Carve-outs and bolt-on M&A often fail in Year 2 because TSA fees escalate steeply (`+15–50%` step-ups at Months 12/18):

| TSA Service | Typical Hidden Long-Pole Blocker | Safe Exit Sequence |
|---|---|---|
| **ERP / Order-to-Cash / Serialization** | Country tax/e-invoicing registration + wholesaler EDI qualification + DSCSA EPCIS testing | Entity setup -> Master data -> Parallel EDI test -> 3PL physical cutover -> Legacy freeze |
| **Pharmacovigilance & Medical Info** | SDEA partner re-papering + historical case migration (`E2B(R3)` validation) + QPPV handover | Database migration + CSA verification -> Dual-run triage -> Cutover -> Archive legacy |
| **HR / Payroll / Field Fleet** | European Works Council information/consultation timelines (statutory months before move!) | Statutory consultation -> Benefit harmonization -> Payroll parallel test -> Cutover |

---

## 4. Persona-Specific ADKAR Change Management Blueprint
Generic corporate newsletters do NOT move physicians, scientists, or field reps. Match tactic to persona pain:

| Persona | Primary Resistance Driver | Effective ADKAR Intervention | Wrong Metric vs. Right Metric |
|---|---|---|---|
| **Hospital Physicians / Nurses** | Click burden, alert fatigue, loss of clinical autonomy during shifts | Physician champion co-design, specialty-specific order sets, 24/7 floor elbow support | *Wrong:* LMS video completion % -> *Right:* Time-in-EHR after hours ("pajama time"), CPOE override rate |
| **Field Sales Reps / MSLs** | Compensation disruption, losing HCP trust, clunky iPad UI during launch | Territory stability guardrails, 5-min micro-workflows, field advisory board testing | *Wrong:* Rep login count -> *Right:* Call-to-plan sync errors, offline sync drop rate, shadow Excel usage |
| **Clinical Ops / Regulatory / QA** | Fear of FDA inspection citations from rushed process changes | Early QA involvement, clear CSA SOPs, side-by-side deviation comparison tables | *Wrong:* Townhall attendance -> *Right:* Protocol deviation spikes, query turnaround TAT |

---

## 5. Standard Program RAID Escalation Thresholds
- **Red (Immediate SteerCo Escalation < 48h):** Threatens Patient Safety/PV compliance, GMP stop-ship, Day-1 Payroll failure, EHR clinical safety, or >15% Critical-Path slip past fixed TSA/regulatory deadline.
- **Amber (IMO Action Plan < 5 Business Days):** Resource contention, moderate UAT defect cluster, >10% budget variance with active mitigation options.
- **Green:** Within baseline +/-5% schedule and budget tolerances.
