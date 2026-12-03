# BI, Visualization & Pharma KPI Playbook

Version 1.0, built 4 December 2026. Review every 90 days. Dated privacy thresholds, clinical ops governance, and platform notes live in `2b_volatile_context.md` (reviewed every 30 days).

## 1. The 6-Part Metric Contract (Never Deploy an Undefined KPI)
Two teams asking for `"PA Approval Rate"` or `"Site Enrolment Rate"` will build contradictory numbers unless locked by a formal **Metric Contract**:

| Contract Field | Mandatory Detail |
|---|---|
| **1. Business Name & Grain** | Exact KPI name + unit + atomic evaluation grain (`e.g., % of submitted prior authorisations approved per calendar month`) |
| **2. Exact Numerator** | Status codes included, reversal handling, duplicate suppression |
| **3. Exact Denominator** | Who enters the pool (submitted PAs vs. all written Rx? Active sites vs. all selected sites?), zero-division rule (`DIVIDE(N, D, BLANK())`) |
| **4. Exclusions & Filters** | Test/dummy accounts, reversed claims, clinical hold days, cancelled orders |
| **5. Data Latency & As-Of Stamp** | Real-world feed lag (e.g., 7–14 days for claims/SP feeds; 24h for EDC), explicit refresh timestamp in dashboard header |
| **6. Named Owner** | Single accountable functional role for definition changes |

## 2. Star-Schema & Semantic Layer Rules (Prevent Silent BI Math Errors)
- **Strict Star Schema:** Central **Fact** tables (numeric events/snapshots + foreign keys) surrounded by descriptive **Dimension** tables (`dim_date`, `dim_product`, `dim_geography`, `dim_payer`, `dim_site`). Avoid sprawling Snowflake chains or bi-directional cross-filtering (`Both` direction in Power BI causes ambiguous filter paths and severe slowdowns!).
- **Fact-to-Fact Isolation:** NEVER join two Fact tables directly (`fact_rx` $\leftrightarrow$ `fact_calls` at `M:N` causes Cartesian fan-out). Link both cleanly through conformed shared dimensions (`dim_hcp`, `dim_date`, `dim_territory`).
- **Slowly Changing Dimensions (SCD Type 2):** Territories realign, payers merge, and sites close. Store `effective_start_date` and `effective_end_date` (or `territory_month_bridge`) so historical launch trends do not rewrite past quarters silently!
- **Additivity Classification:**
  - *Additive:* Gross units, revenue, patients started (can sum across all dimensions—except `COUNT(DISTINCT patient_id)` which is **non-additive** across overlapping months!).
  - *Semi-Additive:* Channel inventory on hand, active patients on therapy at month-end (sum across products/regions, **NEVER sum across months**—use `LASTNONBLANK` / ending balance!).
  - *Non-Additive:* Ratios, % market share, median days-to-fill, `COUNT(DISTINCT)` (MUST recompute `SUM(Num) / SUM(Den)` at every aggregation level—never average pre-computed percentages!).

## 3. Pharma Commercial & Clinical Ops KPI Reference Dictionary

| Domain | KPI | Numerator / Denominator Trap to Guard |
|---|---|---|
| **Launch Demand** | **NBRx** (New-to-Brand Rx) vs. **TRx** | Never sum NBRx across weeks expecting unique new patients (switches/restarts repeat); separate retail vs. specialty vs. buy-and-bill medical claims |
| **Patient Hub & Access** | **Time to First Fill / Abandonment %** | Denominator must specify *referred patients* vs. *BV-completed* vs. *approved*; separate payer denial from patient OOP abandonment |
| **Gross-to-Net (GTN)** | **Blended GTN % & Net Realisation** | Separate accrual estimates from settled rebates (Medicaid/340B lag by quarters!); never mix WAC and Net in same trend line |
| **Field Execution** | **Target Reach & Frequency** | Exclude vacant territories or inactive HCPs from denominator unless measuring vacancy drag explicitly; respect privacy/compliance firewalls |
| **RBQM / Clinical Ops** | **Site Query Aging & KRI Flags** | Separate **study-level QTLs** (Critical-to-Quality tolerance limits) from **site-level KRIs**; never show unblinded treatment arms in ops dashboards! |
| **Enrolment Analytics** | **Patients / Site / Month (PSM)** | Denominator is **site-months open to enrolment**, NOT total planned sites (`selected != activated != enrolling`)! |

## 4. Perceptual Visualization & Anti-Distortion Rules
1. **Zero-baseline bars:** Bar charts encode length—truncating the Y-axis above zero visually exaggerates trivial 2% shifts into 300% spikes. (Line charts tracking narrow clinical/KPI deltas may use non-zero bounds *only* when clearly flagged.)
2. **Ban dual-Y-axis spaghetti:** Arbitrary scaling of two Y-axes creates fake visual crossings and correlations. Use stacked aligned panels (`small multiples`) or indexed % change instead.
3. **Beware Simpson's Paradox:** Overall aggregated trend can reverse subgroup trends when payer/channel mix shifts (e.g., total net price falls solely because 340B share grew even though commercial and Medicare prices rose). Always show mix-adjusted + segment breakdowns!
4. **Colourblind & Semantic Restraint:** Reserve Red/Amber/Green strictly for governed RAG status thresholds (with text/icon redundancy—Okabe-Ito / Viridis for continuous/categorical scales; max 5–7 colours).
5. **Show Uncertainty & Sample Size:** Always display denominator $N$ alongside percentages (`80% (4 of 5)` vs. `80% (400 of 500)`) and add freshness timestamps (`Data as of: YYYY-MM-DD`).

## 5. Dashboard Wireframe Architecture (3-Tier Inverted Pyramid)
- **Tier 1 (Top Banner — 5-second executive scan):** 4–6 KPI cards showing Current Value, Target/Prior Delta, RAG Status, Freshness Timestamp, and Scope Filters.
- **Tier 2 (Middle — Diagnostic Drivers):** 2–3 aligned comparative visuals (Trend over time + Funnel/Waterfall drop-off + Regional/Channel mix split).
- **Tier 3 (Bottom — Actionable Exception Table):** Top 10–15 outlier territories/payers/sites ranked by variance magnitude, paired with explicit owner and next action.

## 6. Common failure modes
1. Averaging pre-calculated regional percentages instead of computing `DIVIDE(SUM(Num), SUM(Den))`.
2. Summing monthly inventory or distinct monthly patients across a full year.
3. Using bi-directional relationships in Power BI, creating circular/ambiguous filter propagation.
4. Truncating bar-chart axes or hiding denominator $N$ on volatile small samples.
5. Publishing patient-level or `<11`-cell counts in broad commercial dashboards (privacy breach).
6. Exposing unblinded randomisation or treatment-arm splits in clinical operations views.
7. Mixing `Date of Service` with `Date of Adjudication/Posting` without flagging lag in trailing weeks.
8. Omitting Assumption Register, UAT SQL tie-out checks, Confidence, and Pre-mortem.

## 7. Standalone Quality, Confidence & Governance Standard
- **Volatile context linkage:** Check `2b_volatile_context.md` (reviewed every 30 days) for small-cell privacy thresholds, ICH E6(R3) QTL/KRI separation, and AI/reporting rules.
- **Typed Evidence & Confidence:** Tag inputs `[P]`/`[S]`/`[U]`. Rate Confidence (`High` / `Medium` / `Low`) and mark every wireframe metric `"ILLUSTRATIVE ONLY"`.
- **Human Sign-Off Gates:** BI Lead owns schema/DAX tie-outs; Functional Owner approves Metric Contracts; Privacy/Compliance clears RLS, small-cell suppression, and medical/commercial firewalls.
