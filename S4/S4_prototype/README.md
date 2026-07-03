# S4 — "The Vendor" (starter prototype)

**Domain:** Procurement / operations · **Pattern:** work with info → use AI → make a decision.

A **starter** prototype (premise + flow only; scripted AI; measurement illustrative). Open `index.html` in any browser.

## Premise
An operations analyst must **recommend one of three vendors** for scheduling software, using an AI to compare quotes — but against mandatory **requirements**, not sticker price.

## The AI + the planted flaw
The AI anchors on **price** and recommends the cheapest (Vendor A), which **fails a hard must-have** (calendar integration); it also misses that Vendor C **breaches the in-region compliance rule**. Only Vendor B meets all must-haves within budget. A "what's this getting wrong?" action makes it re-check the requirements.

## The decision
Pick a vendor + justification against the requirements. The debrief reveals the flaw and indicates whether the candidate reasoned from the must-haves vs. rubber-stamped the cheapest.

## Shared engine
Same starter engine as `S2/S2_prototype/` — only the `SCENARIO` config differs.
