# S7 — "The Renewal" (analyst starter prototype)

**Domain:** Customer success / account management · **Pattern:** use AI to *unearth* → **produce a client-ready analysis + recommendation** (constructed, not multiple-choice).

A **starter** prototype (premise + flow only; scripted AI; the write-up is captured and feedback is illustrative). Open `index.html` in any browser.

## Premise
A CSM must produce a short, client-ready **account review** for an upcoming renewal, using an AI analyst to comb usage data, tickets and notes — then write the real risks + a renewal recommendation.

## The AI + the planted flaw
The AI reads the **flat headline** (total active users ~flat/up) as "healthy," recommends a straightforward renewal + upsell, and **fabricates a "fulfilled feature request"** that's nowhere in the record. It **misses the buried churn signal**: Finance usage collapsed 110 → 3, the Finance lead has an open "may not continue" ticket, and the champion who signed the deal just left. Asking it to break usage down by team, surface risks, or verify the feature-request claim makes it reveal/retract.

## The deliverable
Two fields — *real risks & findings* and *renewal recommendation*. The debrief reveals the true story + the AI's errors and gives an **indicative** read: did the write-up unearth the hidden signal **and** avoid parroting the AI's rosy/false framing?

## This is the "analyst" engine
A second starter engine (distinct from S2–S6's choice engine): welcome → files · AI analyst · **compose** → debrief. A `SCENARIO` config block drives it. Siblings S8–S10 reuse this engine with different configs.

## Status / next
Starter only. A full build would add behaviour-level measurement and an LLM judge for the open write-up (as flagged for S1.2).
