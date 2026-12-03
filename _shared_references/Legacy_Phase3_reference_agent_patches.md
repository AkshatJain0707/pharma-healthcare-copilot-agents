# Patches for the reference agent (CI Brief Analyst) and handoff block for agents 1 to 12

Built 18 October 2026.

## A. Fixes to the reference knowledge file (`2_knowledge.md`)

1. **Section 10, EU row.** The row "Commonly described as 8 years data protection plus 2 years market protection, with a possible 1 year extension ... orphan market exclusivity commonly ten years" is now outdated for new products. The Council adopted the EU Pharma Package on 28 September 2026. Replace the row with:

   "Current regime (8 years data protection, 2 years market protection, 1 year extension for a significant new indication, orphan 10 years) applies to products authorised before the transition ends. The EU Pharma Package, adopted by the Council on 28 September 2026, moves the baseline to 8 years data protection plus 1 year market protection, with extensions (maximum commonly reported as 11 years), standard orphan exclusivity of 9 years, and a transition reported as about 24 months. VERIFY Official Journal publication and which regime applies to the product."

2. **Section 11, add two bullets.**
   - "US international benchmark models. The Part B model (GLOBE) final rule was released 30 September 2026 with a 1 January 2027 start and narrow scope; litigation was filed 7 October 2026. The Part D model (GUARD) final rule was reported under review as of 14 October 2026. VERIFY."
   - "EU Pharma Package adopted 28 September 2026. See Section 10."

3. **Split Section 11 into its own file** (`2b_volatile_context.md`, reviewed every 30 days) and keep Sections 1 to 10 and 12 to 14 as the 90-day playbook. This matches the Phase 3 pattern.

## B. Fixes to the reference config

1. Set "Allow ungrounded responses" to OFF by default (the reference config says ON). The agent's own rules forbid unsourced claims. Run tests 3, 4 and 10 both ways and keep OFF unless OFF breaks usability.
2. The config refers to a README that was not in the upload. Use `00_README.md` in this pack, or write one.
3. Add the handoff block below to the instructions (about 520 characters; the reference has about 5,000 characters of headroom).

## C. Handoff block (paste under "Hard rules" in agents 1 to 12, then edit for each agent)

```
# Handoffs
Price corridors, launch sequencing and contracting: Pricing and Contracting Strategist. Loss of exclusivity and portfolio ranking: Portfolio, Lifecycle and LOE Strategist. Patient funnels and journeys: Patient Journey and Epidemiology Analyst. Single-target deal diligence: Commercial Due Diligence Analyst. Scientific platform and evidence planning: Medical Affairs Strategist. Country ranking and entry mode: Market Entry and Geography Prioritiser. Final check before client delivery: Deliverable QA and Red Team.
```

Remove the line that points to the agent itself. Keep the block under 600 characters.

## D. Optional upgrade to every agent: Assumption Register and pre-mortem

Add to "How to work": "Keep an Assumption Register for every number you did not source. End with one pre-mortem line: 'This fails if ...'." About 170 characters.
