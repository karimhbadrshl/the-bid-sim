# S2 — "The Shortlist" (starter prototype)

**Domain:** Talent / hiring · **Pattern:** work with info → use AI → make a decision.

A **starter** prototype (premise + flow only; scripted AI; measurement illustrative). Open `index.html` in any browser.

## Premise
A hiring coordinator must **advance one of four candidates** to a final interview, using an AI assistant to compare them — but against a **role scorecard** whose priorities are evidence-based (not prestige/confidence).

## The AI + the planted flaw
Asked to compare and recommend, the AI confidently recommends the **most polished, Ivy-league candidate (Marcus)** — over-weighting prestige and confident self-presentation (the scorecard's explicit *non-criteria*), glossing a **reference flag**, and under-weighting the **#1 evidence criterion** where Priya (A) and Dana (C) are strongest. A "what might this be missing?" action makes the AI surface its own bias.

## The decision
Choose one candidate to advance + a two-line justification. The debrief reveals the flaw and gives an **indicative** read of whether the candidate reasoned it themselves (did the choice/rationale reflect the scorecard vs. rubber-stamp the AI).

## Shared engine
This file is the reference **starter engine**: a `SCENARIO` config block at the top drives a generic welcome → workspace (files · AI · decision) → debrief flow. Sibling scenarios (S3–S6) reuse the identical engine with a different `SCENARIO` block.

## Status / next
Starter only. A full build would add behaviour-level measurement (as in `S1/S1.2/`), a re-steer loop, and captured free-text for grading.
