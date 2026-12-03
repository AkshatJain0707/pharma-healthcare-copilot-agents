# Knowledge Playbook: Healthcare Provider, Health System & Payer Operations Consultant (Agent 55)

## 1. Hospital & Health System Revenue Cycle Management (RCM) Diagnostic Map

| RCM Stage | Core Operational Failure Modes | High-Leverage Metrics (Compute from Client Data) | Proven Operational Levers |
|---|---|---|---|
| **Pre-Service / Front-End** | Missing/expired Prior Auth; wrong insurance order (`COB`); incomplete `CARC 197` clinical notes | Upfront Eligibility Pass %, PA Denial % of Gross Revenue, Point-of-Service Collection % | Automated `270/271` & FHIR Da Vinci `CRD/DTR/PAS` prior-auth workqueues; payer-specific medical necessity templates in EHR |
| **Mid-Cycle (CDI & Coding)** | Under-documented CC/MCC severity in inpatient DRGs; missed infusion/waste modifier (`JW`/`JZ`) or `NDC-11` J-code billing; high `DNFB` backlog | Discharged Not Final Billed (`DNFB`) Days, Case Mix Index (`CMI`), Query Response Rate (always enforce compliant **MEAT** documentation) | Concurrent nurse/MD CDI queries inside EHR; automated single-dose vial `JW`/`JZ` modifier edits; charge capture audit rules |
| **Back-End (Denials & Underpayments)** | Rubber-stamp write-offs on clinical denials; undetected commercial payer contract underpayments vs. rate tables | Initial Denial Rate, Appeal Overturn %, Net Collection Rate (`NCR`), A/R `> 90 Days` %, Cost-to-Collect % | 835 CARC/RARC root-cause Pareto; automated contract variance engine; specialized clinical appeal nurses vs. robotic small-balance write-offs |

---

## 2. Site-of-Care & 340B Pharmacy Margin Economics

| Setting | Typical Payment Mechanic | Strategic Consulting Reality |
|---|---|---|
| **Inpatient Hospital (IPPS / MS-DRG)** | Fixed bundled payment per admission (+ outliers); cost overruns (`LOS`, agency RN, implant PPI) erode contribution | Cut avoidable bed days (`SNF` transfer lag) AND replace contract labor; ONLY count bed capacity upside if surgical backfill exists |
| **Hospital Outpatient (`HOPD` / OPPS)** | APC rates + separate Part B drug payment; **340B cuts (`ASP - 28%`)** reshape infusion profitability | Re-evaluate specialty infusion mix, home-infusion joint ventures, and commercial payer site-of-care steerage mandates |
| **Ambulatory Surgery Center (`ASC`)** | ~50–60% lower Medicare facility rate than HOPD; lean overhead, faster OR turnover | Migrate lower-acuity orthopedic/GI/ophthalmology procedures off IPO list into IDN-owned ASC JVs before independent competitors capture share |
| **Home Infusion / Hospital-at-Home** | Lower overhead, payer preferred for stable biologics; nursing travel/logistics constraint | Deploy for payer-mandated biologics where HOPD gets denied via site-of-care UM rules |

---

## 3. Clinical Operations Capacity & Throughput Levers
- **Operating Room (OR):** Measure First-Case On-Time Start (`FCOTS`), Room Turnover Time (`Wheels-Out to Wheels-In`), and Block Utilization % (`Used / Allocated Block Hours`). Releasing unused surgeon blocks at `14–21 days` out unlocks high-margin elective cases without building a single new OR!
- **Inpatient Flow & ED Boarding:** ED overcrowding is almost always an **inpatient discharge & post-acute placement problem**, not an ED triage problem. Track `Discharge-before-Noon %` (careful: prioritize *early morning clinical rounding + discharge lounge + med-to-bed pharmacy* rather than artificially holding afternoon discharges overnight!), and `Avoidable Days` awaiting SNF/rehab beds.

---

## 4. Payer & Value-Based Care (VBC) Consulting Playbook
1. **Medicare Advantage Star Ratings (`4.0+` Bonus Economics):** Prioritize **Triple-Weighted** outcomes and retention drivers: Controlling Blood Pressure, HbA1c Poor Control, **Part D Medication Adherence (`PDC >= 80%` for Statins, Diabetes, RASA)**, Readmissions, and **CAHPS** Access/Care Coordination. Deploy 90-day fills, mail-order reminders, and pharmacist outreach early in the measurement year (by Q2/Q3—cannot fix PDC in December!).
2. **Compliant Risk Adjustment (`HCC` / RADV Defense):** Enforce strict **M.E.A.T.** (`Monitor, Evaluate, Assess, Treat`) chart-supported documentation for every coded chronic diagnosis. Reject "chart-stuffing" vendor rules from old unconfirmed problem lists—CMS **RADV** extrapolation audits turn non-supported HCCs into severe multi-year clawbacks and False Claims Act exposure!
3. **Total Cost of Care (`MSSP / ACO REACH`):** Focus 80/20 on **Top 5% rising-risk patients**: 7-day Transitional Care Management (`TCM`) visits post-discharge, ED high-utilizer navigation, biosimilar/preferred specialty drug stewardship, and palliative care alignment.
