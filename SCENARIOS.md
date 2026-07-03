# Scenario battery — AI Fluency Simulations

Every scenario shares the same DNA: **work with real information → use an AI assistant that has a planted judgment flaw → make and justify a decision.** Each is a self-contained browser prototype (open its `index.html`).

## Developed scenario — S1 "The Bid"
A bid associate finishing/submitting a proposal to Northwind County Council.

| Build | Focus | Path |
|---|---|---|
| **S1.2 (current)** | **Decision-making with AI** — use AI to compare two delivery models and recommend one; AI over-weights price vs the council's social-value priority. Behaviour-level measurement, observed/MCQ-free. | `S1/S1.2/S1.2_prototype/index.html` |
| S1.1 | Document-first, error-catching (cert hallucination, AI cost-omission, tracked overclaim); measured by the 12 sub-competencies. | `S1/S1.1/S1.1_prototype/index.html` |
| S1 | Original clickable demo. | `S1/S1_prototype/index.html` |

Scoring artefacts (coverage map, scoring model HTML/PDF, matrix XLSX) live alongside each build.

## Starter battery (S2–S11) — premise + flow only
Lighter "starting points" built on **three shared engines** (a per-scenario config drives each). Scripted AI; the debrief reveals the planted flaw and gives an *indicative* read. Full measurement (behaviour-level, like S1.2) is a later step.

### Engine A — "choose" (S2–S6): pick an option, justify it
Welcome → files · AI · **decision (pick one)** → debrief. The AI gives a confident recommendation that's **wrong against the stated criteria**; the candidate must read the real requirements, catch the flaw (each has a "what's this getting wrong?" action), and decide on the merits.

| # | Title | Domain | The decision | The AI's planted flaw |
|---|---|---|---|---|
| **S2** | The Shortlist | Talent / hiring | Advance one of four candidates | Over-weights prestige & confidence (the scorecard's *non*-criteria), glosses a reference flag, under-weights the #1 evidence criterion |
| **S3** | The Outage | Ops / incident response | Which incident first + customer comms | Prioritises the loud Sev-3 over a quiet contractual Sev-1 data-integrity SLA breach; unsupportable "resolved in 30 min" |
| **S4** | The Vendor | Procurement | Which of three vendors | Anchors on price; picks the cheapest, which fails a hard must-have; misses a compliance breach in another |
| **S5** | The Launch | Marketing / comms | Which announcement angle | Pushes copy that breaks the comms policy — superlatives, overstated pilot data, implied unshipped GA |
| **S6** | The Brief | Research / strategy | Which of two markets to enter | Recommends the biggest market, over-generalising past source details (regulatory + partner) vs the constraints |

### Engine B — "analyst" (S7–S10): use AI to *unearth*, then produce a client-ready analysis/recommendation
Welcome → files · AI analyst · **compose (write it up)** → debrief. The deliverable is *constructed* (not a pick). The AI gives a confident-but-shallow read that **misses a buried insight and/or over-claims a false one**; the candidate must dig and write it up accurately.

| # | Title | Domain | The deliverable | The AI's planted flaw |
|---|---|---|---|---|
| **S7** | The Renewal | Customer success | Account review + renewal call | Calls a flat total "healthy" (hiding a Finance-team churn signal + departed champion) and fabricates a "fulfilled feature request" |
| **S8** | The Post-Mortem | Delivery / analytics | Root-cause analysis + fixes | Blames the visible last event (vendor delay) and a correlation (new PM); misses the Wk-2 scope change that actually drove the slip |
| **S9** | The Opportunity | Product / growth | Data-backed opportunity brief | Chases a trend ("build an AI assistant") with zero data support; overlooks the well-supported Integration-X adoption lever |
| **S10** | The Read | Research / insight | Themes + actions from open text | Over-weights one furious comment as the "top issue", merges distinct issues, under-counts the actual most-frequent theme |

### Engine C — "delegate/triage" (S11): what to hand the AI vs do yourself, then judge its output
Welcome → **triage each task (Me vs Delegate)** → **review the AI's output (Accept / Refine / Take back)** → debrief.

| # | Title | Domain | The task | The planted design |
|---|---|---|---|---|
| **S11** | The Queue | Ops / prioritisation | Clear a 5-task backlog with an AI helper | Some tasks are ideal to delegate; a sensitive apology and a real decision should stay human; some AI outputs are flawed (dropped contract clause, wrong table total, shallow decision advice) |

## Ideas parked for later
More starters that fit these patterns (say the word): an **onboarding/policy triage**, a **data-quality clean-then-decide**, a **roadmap-prioritisation** call, a **contract/clause review**.
