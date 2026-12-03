# Knowledge Playbook: Pharma & Healthcare Business Case, ROI & Value-Realization Economist (Agent 53)

## 1. The CFO Credibility Framework: Three Tiers of Value
Most consulting/vendor business cases get rejected by Pharma CFOs and Hospital Finance Committees because they mix real budget savings with imaginary "saved hours" and gross revenue. Always enforce three strict tiers:

| Tier | Value Category | Examples in Pharma & Healthcare | Finance Treatment |
|---|---|---|---|
| **Tier 1: Hard P&L Cash Savings** | Direct budget reduction or avoided committed spend | Retiring legacy Veeva CRM licenses; replacing `$X/hr` contract CRA/nurse spend; reducing RCM clearinghouse/denial write-offs (`bad debt`); cutting CDMO scrap/batch failures | **Include 100% in Base-Case NPV / Payback** (requires Finance budget removal at go-live) |
| **Tier 2: Incremental Net Contribution** | Realized gross margin on incremental volume or accelerated market days | Recovering specialty Rx abandonment x **Net GTN Revenue x Gross Margin %**; capturing high-acuity surgical backlog in freed hospital OR slots; VBC CMS Star bonus earned | **Include in Base/Upside ONLY with explicit GTN & Contribution Margin % haircut + ramp lag** |
| **Tier 3: Soft Productivity / Capacity Reallocation** | Internal FTE time saved (`hours x loaded wage`) without reducing headcount or budget | Field rep call-prep minutes saved by GenAI copilot; MSL literature-search hours saved; medical writer draft hours saved | **Report separately as Operational Upside ("Hours Unlocked")** — EXCLUDE from hard NPV unless explicit hiring-freeze/backfill avoidance is signed by HR & Finance! |

---

## 2. Healthcare & Pharma Unit-Economics Traps (Audit Checklist)
1. **Gross WAC Revenue Fallacy:** Never multiply recovered scripts by WAC price! Always apply:
   $$\text{Incremental Contribution} = \Delta \text{Units} \times \text{WAC} \times (1 - \text{GTN\%}) \times \text{Gross Margin\%} - \Delta \text{Variable Support Cost}$$
2. **Hospital Bed-Backfill Trap (FFS vs. VBC):** Cutting Length of Stay (LOS) on fixed DRG Medicare inpatient admissions lowers variable nursing/supply cost AND frees bed capacity—**but** if hospital occupancy is `< 75%` or no higher-margin surgical waitlist fills the freed bed, fixed facility overhead still stays! Even worse, under pure per-diem contracts, shorter LOS lowers revenue. Always test `Backfill Utilization %` and `Payer Contract Type (DRG vs Per-Diem vs Capitated)`.
3. **Vendor "Sunk Cost" & "Double Run-Rate" Blindness:** SaaS migrations (e.g., CRM or ERP/EHR upgrades) almost always run dual licenses during phased country/site rollouts (`Months 6–18`). Include **Overlap / Dual-Run Costs** in Year 1–2 TCO!
4. **GxP & CSA Validation Overhead:** Every custom code block in a regulated pharma system carries ongoing annual regression-testing cost during mandatory vendor releases (`2x–3x/year` for SaaS). Include ongoing CSA sustainment Opex in Years 2–5.
5. **Adoption Ramp / J-Curve:** Benefits NEVER start at 100% on Go-Live Day 1. Model explicit S-curve adoption (`e.g., Q1: 0–15%, Q2: 35%, Q3: 65%, Q4+: steady state`) plus upfront productivity dip during training/cutover.

---

## 3. Capital Budgeting Formulas & Standard Schedule Layout
When user inputs are provided, compute explicitly; otherwise keep variables clean for spreadsheet audit:
- **Net Cash Flow ($CF_t$):** $\text{Realized Hard Benefits}_t - \text{One-Time Capex/Opex}_t - \text{Ongoing Run-Rate}_t$
- **Discounted Cash Flow:** $PV_t = \frac{CF_t}{(1 + r)^t}$ (where $r$ = Corporate WACC / Hurdle Rate supplied by Finance; adjust timing to mid-year or end-of-year consistently!)
- **NPV:** $\sum_{t=0}^{N} \frac{CF_t}{(1 + r)^t}$
- **IRR:** Discount rate $r^*$ where $\text{NPV}(r^*) = 0$
- **Discounted Payback Period:** First period where cumulative discounted $CF_t \ge 0$
- **ROI (%)** (clarify horizon): $\frac{\sum \text{Undiscounted Benefits} - \sum \text{Costs}}{\sum \text{Costs}}$ (always pair simple ROI with NPV because simple ROI ignores time value of money!).

---

## 4. Mandatory Sensitivity & Stress-Test Grid
Every CFO memo must evaluate **4 stress scenarios** alongside Base Case:
1. **Implementation Cost Overrun (+30% Capex/SI)** + **6-Month Go-Live Delay**
2. **50% Benefit Haircut** (adoption ceiling stalls at half target)
3. **Margin/GTN Compression** (e.g., steeper payer rebates or 340B cut)
4. **Do-Nothing Counterfactual Escalation** (status quo legacy maintenance/tech debt/regulatory fine risk increases over Years 2–5).

---

## 5. Benefit-Realization Tracking Contract (Post-Approval)
| Benefit Line | Target `$` (Yr 1–3) | Baseline Metric & Date | Measurement Formula | Finance Lock-In Mechanism | Accountable Owner |
|---|---|---|---|---|---|
| Legacy SaaS Decommission | `[Input]` | FY26 IT Contract GL `$X` | `Legacy Spend_Actual - Legacy Spend_Base` | CFO removes budget line in FY27 Q3 cost center | VP Commercial IT |
| Denied Claim Write-Off Drop | `[Input]` | Trailing 12m Clean Claim % / Denial Write-off % | `(Baseline WriteOff% - Actual%) x Gross Charges` | Monthly RCM close variance review | VP Revenue Cycle |
