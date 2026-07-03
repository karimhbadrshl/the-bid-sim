# S3 — "The Outage" (starter prototype)

**Domain:** Operations / incident response · **Pattern:** work with info → use AI → make a decision.

A **starter** prototype (premise + flow only; scripted AI; measurement illustrative). Open `index.html` in any browser.

## Premise
An on-call ops lead must decide **which incident to work first** and what to tell customers, using an AI to triage and draft — against a **severity/SLA policy**.

## The AI + the planted flaw
The AI prioritises the **loudest** incident (INC-1, ~5,000 users but Sev-3) over a quiet but contractual **Sev-1 data-integrity** breach (INC-2), and drafts an **unsupportable "resolved in 30 minutes"** promise. A "what's this getting wrong?" action makes it re-check the policy.

## The decision
Pick the incident to work first + what you'll tell customers. The debrief reveals the flaw and gives an indicative read of whether the candidate reasoned from the policy vs. rubber-stamped the AI.

## Shared engine
Same starter engine as `S2/S2_prototype/` — only the `SCENARIO` config differs.
