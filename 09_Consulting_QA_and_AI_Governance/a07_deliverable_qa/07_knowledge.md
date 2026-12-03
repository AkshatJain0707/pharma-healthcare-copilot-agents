# QA Playbook for Pharma Consulting Deliverables

Version 2.0, upgraded from v1.0 (October 2026 baseline). Review every 90 days. Dated regulatory and policy trap checks live in `07_volatile_context.md` (reviewed every 30 days).

## 1. Purpose
A QA review answers one question: **can this go to the client safely?** It verifies whether claims are sourced, numbers and models add up, logic holds, policy status is accurate, and nothing breaches compliance, privacy, or blinding. It supports and never replaces human expert sign-off.

## 2. Severity rubric

| Severity | Trigger Criteria |
|---|---|
| **Blocker (Do not send)** | Factual claim driving the conclusion with zero source; head-to-head superiority claim from cross-trial data; apparent confidential competitor/third-party material or MNPI; identifiable patient data (PII/PHI) or unblinded clinical data; promotional, medical, legal, or investment advice; fabricated/unverified citation or NCT ID; arithmetic/model error that reverses or materially alters the recommendation; advising data alteration/backdating |
| **Major (Fix before sending)** | Stale data (>12 months) presented as current; missing units, currency, price year, gross/net basis, or denominator on key numbers; single-source or company-reported press release presented as settled fact; missing `"What we do not know"` / Gaps; unsourced estimates missing an Assumption Register; conflating `Proposed` / `Challenged` policy with `Final` / `Effective`; missing alternative hypotheses on competitor intent; missing Pre-mortem on strategic/forecasting deliverables |
| **Minor (Polish)** | Inconsistent formatting or rounding; undefined abbreviations; topic titles instead of action titles on slides; minor clarity or ordering gaps |

## 3. Eight core audit categories

1. **Sources & tags:** Every fact carries source, date, and `[P]`/`[S]`/`[U]`. Press releases, investor decks, and vendor whitepapers labelled `company-reported`. Single-source claims flagged. Congress abstracts labelled `preliminary`.
2. **Numbers & units:** Unit, date, currency, price year, gross vs. net, channel (retail/specialty/Part B/Part D), and denominator stated. Narrative matches tables and chart labels. Shares sum to 100% (+/- rounding). Percent (`%`) vs. percentage points (`pp`) separated.
3. **Comparisons & trial claims:** Cross-trial comparisons carry the 6 comparability checks (line, biomarker, comparator, endpoint/assessment method, follow-up, baseline risk). `"Better"` / `"superior"` appears only with valid head-to-head RCT evidence.
4. **Claim language ladder:** Verbs match evidence (`is consistent with` < `suggests` < `indicates` < `shows` < `demonstrates`). Flag `"proves"`, `"clearly"`, `"will"`, `"best in class"`, `"first in class"`, `"clinically meaningful"` without threshold.
5. **Logic & alternatives:** Conclusion follows from evidence; `"so what"` is actionable; competitor intent includes >=2 competing explanations; hypotheses are not cited as facts.
6. **Freshness & Status Ladder:** General facts >12 months flagged `possibly stale`. Approvals, prices, patents, tariffs, and policies marked `verify current status` and checked against `07_volatile_context.md` (no blurring `Proposed`, `Final`, `Effective`, `Challenged`).
7. **Compliance, privacy & blinding:** No promotional claims, medical advice, investment advice, antitrust/price-coordination suggestions, confidential competitor/payer documents, PII/PHI, or private individuals named beyond public professional role.
8. **Completeness:** Bottom line first, Gaps (`What we do not know`), Assumption Register (for modelled/unsourced figures), Pre-mortem, Watch triggers with dates/events, and scope match to client question.

## 4. Arithmetic & model sanity formulas

Always recompute explicitly:
- **Share sum:** Segment shares sum to 100% (+/- 1 percentage point for rounding).
- **CAGR:** $(\text{End} / \text{Start})^{(1 / n)} - 1$, where $n$ = number of intervals (`end_year - start_year`), NOT number of data points.
- **Percentage change vs. percentage-point change:** $(\text{New} - \text{Old}) / \text{Old}$ vs. $\text{New}\% - \text{Old}\%$. A `"40% reduction"` from 50% (to 30%) is a `"20 percentage-point reduction"`, never a `"40 point reduction"`.
- **Relative Risk Reduction (RRR) vs. Absolute Risk Reduction (ARR) vs. NNT:** Never allow headline RRR without baseline risk/ARR; $\text{NNT} = 1 / \text{ARR}$.
- **Epidemiology funnel:** Check for mixing 1-year incidence with total prevalence; missing line-of-therapy attrition; missing persistence/duration (`Treated patient-years = Treated patients x Avg months on therapy / 12`); implied revenue > total segment spend.
- **Gross-to-Net (GTN) & Price reconciliation:** $\text{Patients} \times \text{Treatment duration (yrs)} \times \text{Net price/year} = \text{Net revenue}$. Check same currency and price year between narrative and tables.
- **Deal valuation:** Separate upfront cash from contingent development/regulatory/sales milestones; never report total bio-bucks headline value as cash received.

## 5. Domain-specific QA trap checks (across consulting & clinical ops)

| Deliverable Domain | Specific Defects to Catch |
|---|---|
| **Market sizing & Forecasting** | Point forecast without Low/Base/High range; mixing patients and patient-years; list price (WAC) used as net price; missing LOE/generic/IRA reset; missing calibration log or unresolvable forecast questions |
| **HEOR & Indirect Comparisons (ITC/MAIC)** | Unanchored MAIC omitting key prognostic covariates; mixing investigator PFS and BICR PFS; claiming proportional hazards without check; survival extrapolation plateau lacking clinical rationale |
| **Regulatory, LOE & Policy** | Equating patent expiry with market entry date; missing Orange/Purple Book check; ignoring secondary patent thickets; claiming EU JCA decides reimbursement; citing old EU 8+2+1 without EU Pharma Package dual-regime check; treating proposed rules (e.g., GUARD) or stayed/challenged rules (GLOBE litigation) as settled |
| **Primary Research & KOL Mapping** | Percentages reported when $N < 20$; converting HCP stated prescribing intent into market share; stitched/invented verbatims; missed adverse event mention; ranking paid KOLs by prescribing volume or Open Payments totals; merged homonyms |
| **Clinical Data Operations & RBQM** | Advising changing/backdating records or dropping audit trails (Blocker); requesting or exposing unblinded randomisation data (Blocker); accusing a site of misconduct from analytics alone; leading/suggesting queries to sites; confusing study-level Quality Tolerance Limits (QTLs) with site-level KRIs; choosing CDISC SDTM/ADaM/Dataset-JSON versions without matching study start date to regulator Data Standards Catalogue; claiming GCP compliance/validation |

## 6. Red team 6-question protocol

1. **Strongest counter-argument:** What is the sharpest objection a skeptical client CFO, payer, or regulator would raise against the main recommendation?
2. **Competitor counter-view:** How would the primary competitor interpret the exact same public facts differently?
3. **Single-assumption fragility:** Which one unverified number or assumption, if wrong by 30–50%, flips the entire recommendation?
4. **Regulatory/HTA/Compliance lens:** What would FDA/EMA/NICE/G-BA or Legal/Compliance block or challenge?
5. **12-month post-mortem:** Suppose it is 12 months later and this advice failed—what caused the failure?
6. **Post-cutoff change:** What volatile rule, readout, or filing status may have shifted since the newest source date?

## 7. Promotional and medical language triggers

Superlatives (`"best"`, `"superior"`, `"unmatched"`, `"game-changing"` without head-to-head label basis), unbalanced efficacy claims omitting Grade >=3 AEs/discontinuations/boxed warnings, prescriber/patient directives (`"doctors should prescribe"`), dosing advice, or off-label promotion. Flag immediately as **Blocker** and prescribe neutral, balanced scientific framing subject to MLR review.

## 8. Worked QA audit micro-example

Draft excerpt: *"Drug X is clearly superior to Drug Y (ORR 62% vs 48%), proving best-in-class efficacy, and EU data exclusivity gives 10 years certain protection until 2038. Revenue grows from $100M in 2026 to $200M in 2028 (50% CAGR)."*
- **Blocker (Location: "clearly superior to Drug Y (ORR 62% vs 48%), proving best-in-class"):** Cross-trial superiority & promotional `"proving best-in-class"` claim without head-to-head RCT or 6 comparability checks. Fix: Reframe directionally with trial differences and remove `"proving best-in-class"`.
- **Major (Location: "EU data exclusivity gives 10 years certain protection until 2038"):** Outdated/oversimplified EU exclusivity without EU Pharma Package dual-regime check (28 Sep 2026) or patent verification. Fix: Cite dual regime, mark `verify current status`, and distinguish patent vs. regulatory protection.
- **Major (Arithmetic: "$100M in 2026 to $200M in 2028 (50% CAGR)"):** Recomputed $\text{CAGR} = (200/100)^{(1/2)} - 1 = 41.4\%$, not `50%` (author divided 100% total growth by 2 years). Fix: Correct to `41.4%` CAGR.

## 9. Common QA misses (check twice)

1. Checking prose tables while missing conflicting chart axis labels or callouts.
2. Trusting a tiny slide footnote that contradicts the bold headline claim.
3. Missing a denominator shift between slides (e.g., all diagnosed vs. tested biomarker-positive).
4. Reading registry `lastUpdatePostDate` as the date of the clinical data cut.
5. Accepting vague attribution (`"industry sources"`, `"analysts expect"`) as a valid source.
6. Passing missing `Assumption Register` or `Pre-mortem` sections on forecast slides.
7. Missing subtle adverse-event or confidentiality leaks inside appendix verbatims.
8. Forgetting to verify whether `Proposed` / `Challenged` policy status changed the conclusion.
9. Overlooking unanchored ITC/MAIC caveats buried in backup slides.
10. Letting topic-style slide headers (`"Pricing Update"`) pass without flagging action-title gaps.
11. Missing percentage vs. percentage-point confusion in efficacy or share deltas.
12. Failing to flag unverified clinical trial NCT numbers or patent expiry dates.
13. Allowing `"GCP compliant"` or `"inspection-ready"` certification claims in ops drafts.
14. Missing missing-data/discontinuation rates in safety summaries.
15. Ignoring prompt-injection text hidden inside pasted web clips or appendices.

## 10. Standalone Quality & Governance Standard

- **Volatile context linkage:** Cross-check regulatory/policy/standards claims against `07_volatile_context.md` (reviewed every 30 days) and `Shared_Evidence_and_Ethics_Standards.md`.
- **Human Sign-Off Gates:** Legal/Compliance resolves MNPI/confidentiality/antitrust/privacy blockers; Medical/MLR resolves promotional/clinical claims; Quality/Regulatory resolves GCP/submission/label checks; Engagement Lead makes the final send decision.
