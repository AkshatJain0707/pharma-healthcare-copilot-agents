# Research Log

Checked on 18 October 2026. Each row says what was checked, what it supported, and how fast it can go stale. Items marked "re-check quarterly" are the ones most likely to be wrong first.

## Copilot Studio platform

| Source | What it supported | Stale risk |
|---|---|---|
| Microsoft Learn, "Configure high-quality instructions for generative orchestration" (page updated April 2026) | Instruction structure, use of numbered steps and Markdown, guardrails, follow-up question behaviour, "keep instructions simple and short", retrieval cannot be changed by instructions, fallback message lives in the Fallback topic, multilingual not guaranteed | Re-check quarterly |
| Microsoft Q&A thread on instruction length error (April 2026) | A combined internal length limit exists beyond the visible 8,000 character field | Re-check quarterly |
| Third-party summaries of Copilot Studio limits (fast.io, Agent Builder guide) | Reported 8,000 character instruction cap; knowledge file caps reported but not confirmed on Microsoft pages | Treat numbers as unconfirmed |

## Agent 1: Competitive intelligence

| Source | What it supported | Stale risk |
|---|---|---|
| FDA news release, 10 July 2025 on publishing complete response letters; openFDA CRL database; FDA later release for unapproved applications; law firm briefings (Debevoise April 2026, Hogan Lovells); IntuitionLabs dataset summary (September 2026) | CRL database exists and is on openFDA; count of 458 records as of 13 August 2026 per a secondary source; real-time publication paused April 2026 and resumed 10 July 2026 per that source; a proposed rule was targeted for October 2026 | Re-check quarterly. The policy is in flux |
| CMS and KFF pages on the Medicare Drug Price Negotiation Program | IPAY 2026, 2027, 2028 structure; the IPAY 2028 list of 15 drugs announced 27 January 2026 with Part B drugs included for the first time; Tradjenta selected for renegotiation | Re-check at each CMS cycle milestone |
| General domain knowledge: exclusivity periods, PTE, Paragraph IV, SCIP code | Patent and exclusivity basics | Low, but verify specific expiry dates in Orange Book and Purple Book |

## Agent 2: Payer and access

| Source | What it supported | Stale risk |
|---|---|---|
| CMS fact sheets (IPAY 2027, 2028), KFF, Medicare Rights Center, Milliman, Cardinal Health | IRA negotiation facts above | Re-check at each cycle |
| European Commission HTA pages via ICON, UBC, PMC articles on JCA | Regulation (EU) 2021/2282; JCA operational 12 January 2025 for new active substance oncology products and ATMPs; orphan medicines from January 2028 and all centrally authorised medicines from 2030; PICO scoping; first JCA reports published in 2026; year one saw 10 JCAs and 7 JSCs; JCA covers clinical assessment only, not value judgements | Re-check twice a year |
| AMCP Format page and public comment notice | Format 5.0 released April 2024; Format 6.0 final version anticipated October 2026; the Format is guidance, not a mandate | Check whether 6.0 has been published |

## Agent 3: Pipeline and trial watch

| Source | What it supported | Stale risk |
|---|---|---|
| ClinicalTrials.gov API field definitions (AACT mirror) | Field path example for primary completion date | Re-check if the API version changes |
| EMA and Commission pages on CTIS | All EU trials under the Clinical Trials Regulation since 31 January 2025; CTIS is the sole entry point; transparency rules from 18 June 2024 | Low |
| FDA CRL sources above | Use of CRLs as a signal source | Re-check quarterly |

## Agent 4: Primary research synthesis

| Source | What it supported | Stale risk |
|---|---|---|
| EphMRA Adverse Event Reporting Guidelines (revised July 2026; previous revisions September 2025, 2024, 2022) | AE, product complaint and special reporting situation definitions; process agreed before fieldwork; reporting at the end of the interview; MAH responsibility for syndicated research; reference to an EphMRA checklist on AI in healthcare market research | Re-check annually, the guideline is revised often |
| Vendor purchasing terms from research agencies (infas, Ipsos) | How agencies operationalise EphMRA and BHBIA requirements | Low |
| Qualitative methods literature (framework analysis, thematic analysis, saturation research) | Method descriptions and sample size heuristics, described in the knowledge file as heuristics | Low |

## Agent 5: Launch readiness

| Source | What it supported | Stale risk |
|---|---|---|
| L.E.K. launch excellence publications | Launch planning begins up to about 36 months before marketing authorisation and runs to about 24 months after; deliverables grouped under strategic themes; readiness reviews should not be tick-box exercises | Low |
| Alacrita and other consultancy pages; a June 2026 launch planning guide | Cross-functional workstreams; supply chain can be rate limiting and needs attention from Phase 2; common gap of no pre-launch baseline | Low |
| The workstream model in the knowledge file | Synthesised by the pack author from the sources above and general practice. It is not any firm's proprietary framework | n/a |

## Agent 6: KOL mapping

| Source | What it supported | Stale risk |
|---|---|---|
| IntuitionLabs KOL and HCP mapping guides (revised March 2026); Huron Open Payments article; EFPIA disclosure methodology notes | Data sources used in mapping; network analysis use; Open Payments and EFPIA disclosure context; mapping before launch | Low to medium |
| HHS OIG Special Fraud Alert on speaker programs (November 2020) | Compliance flag on selection criteria | Low |

## Facts to re-check every quarter

1. IRA negotiation lists, dates and any rule changes
2. EU HTA JCA scope dates and the PICO process
3. FDA CRL publication policy and any final rule
4. AMCP Format version (6.0 expected October 2026)
5. EphMRA Adverse Event Reporting Guidelines version
6. Copilot Studio instruction, knowledge and tool limits
7. NICE cost-effectiveness threshold and any change to HTA body procedures

## Known unverified items

- Public website knowledge source URL count limit in Copilot Studio
- Whether `.md` files are accepted as knowledge in every tenant
- Whether the optional ClinicalTrials.gov tool spec imports cleanly in every tenant
- The current NICE threshold wording
