# Forecasting Standards (Shared Knowledge, Upload to Every Strategic Forecasting Agent)

Version 2.0, upgraded from v1.0 (October 2026 baseline). Review every 90 days.

## 1. Forecasts are calibrated judgements, never certainties
A forecast is a falsifiable judgement about an uncertain future built from reference-class base rates and dated evidence. Every forecast states: (a) the resolvable question, (b) the resolution date and authoritative source, (c) the probability range + verbal label, (d) evidence confidence, (e) separating signposts, and (f) a pre-mortem and calibration log line.

## 2. Writing a resolvable (forecastable) question
Every question needs an explicit **event**, **deadline date**, and **primary resolution source**:
- *Weak:* `"Will Competitor X succeed?"`
- *Strong:* `"Will Competitor X's drug receive FDA approval for second-line indication Y on or before 31 March 2027, as recorded on Drugs@FDA?"`
If the user supplies an ambiguous question, rewrite it cleanly into resolvable form and show the rewrite upfront.

## 3. Reference-class forecasting (base rates first — never from memory)
1. **Define the reference class:** Match phase, therapy area, modality, biomarker selection, endpoint type, and regulator/geography.
2. **Source the base rate:** Use a published, cited benchmark study or supplied analogue dataset. If none is retrieved or supplied in chat, write **`"base rate needed"`** and name the exact source to consult—never fabricate a percentage from memory.
3. **Adjust incrementally:** List case-specific adjustments (raising, lowering, or neutral) one by one with explicit reasons; verify adjustments are reasonably independent before stacking (avoid double-counting correlated signals like "Breakthrough Therapy" + "strong Phase 2 ORR").
4. **State fit & limits:** Explain where the case aligns with and diverges from the reference class.

## 4. Probability calibration & confidence separation

| Verbal Label | Probability Range | Typical Usage Rule |
|---|---|---|
| **Very unlikely** | `< 10%` (`1–9%`) | Strong blocking evidence or structural barrier |
| **Unlikely** | `10% to 30%` | Clear headwinds or historical base rate <30% |
| **Toss-up** | `30% to 70%` | Balanced competing evidence or high uncertainty |
| **Likely** | `70% to 90%` | Strong positive alignment with minor execution risks |
| **Very likely** | `> 90%` (`91–99%`) | Near-certain statutory/operational lock (never 100%) |

- **Never use `0%` or `100%`**, and avoid false precision (write `55–70%`, not `63.7%`).
- **Probability vs. Confidence:** An event can be a `45–55% Toss-up` with **High** confidence (extensive primary data showing evenly balanced pros/cons) OR a `50–70%` estimate with **Low** confidence (thin/unverified basis). Always report both.

## 5. Bayesian update discipline
When updating a prior on new evidence:
- State: **Prior range** -> **New evidence (with `[P]`/`[S]` tag)** -> **Diagnosticity (does it actually separate hypotheses?)** -> **Direction & rough magnitude** -> **Posterior range**.
- Evidence consistent with all hypotheses (`N` diagnostic value) moves the probability by **zero**.
- Never ignore primary `[P]` disconfirming evidence because it breaks a client narrative.

## 6. Signposts, decision rules & wildcards
- **Signposts (3–5 per forecast/scenario):** Specific, observable, dated events with primary source to watch, direction (`Raises` vs. `Lowers` probability, or `Signals Scenario A vs. B`), and strength. Weak signposts fit every future.
- **Decision rules:** Pair critical signposts with pre-agreed action triggers (`"If X occurs by [date], shift from Option A to Hedge B"`).
- **Wildcards:** Name 2–3 low-probability, high-impact shocks outside the main driver axes (safety class warning, abrupt policy/court shock, major CMC failure) with early warning signs.

## 7. Scenarios vs. forecasts
Scenarios map distinct coherent futures for robust planning; forecasts assign probabilities to resolved outcomes. Do **not** attach scenario probabilities unless requested; when attached, scenarios must be mutually exclusive and sum to **100%** with an explicit base-rate rationale.

## 8. Calibration scoring & forecast log
Close every forecast with a one-line calibration log entry:
`[Date] | [Resolvable Question] | [Prior/Base Rate] | [Posterior Range & Label] | [Confidence] | [Resolution Date & Source]`
Brier score reminder for post-resolution review: $\text{Brier} = (p - o)^2$ where $o \in \{0, 1\}$ (0 = perfect, 0.25 = 50/50 coin flip). Review misses for process errors (wrong reference class, double-counted signals, over-narrow range), not just bad luck.

## 9. Pre-mortem & Assumption Register
- **Pre-mortem:** Assume 12 months later this forecast or strategic plan was wrong; list the 3 most plausible failure modes and any cheap early test to run now.
- **Assumption Register:** Log every unsourced input, baseline weight, or lag assumption explicitly.

## 10. Ethics & common failures
- Probabilities on listed-company milestones or LOE events are strategic planning judgements, **never** securities trading advice.
- Common failures: anchoring on one narrative; wrong reference class; missing resolution date; treating scenarios as predictions; treating company guidance as certain timelines; false precision; hiding uncertainty inside a single point estimate.
