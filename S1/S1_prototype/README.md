# S1 "The Bid" — Prototype

A clickable, self-contained demo of the AI Fluency Simulation scenario. **Open `index.html` in any web browser** (double-click it) — no install, no internet needed.

## What it is
A walk-through of one candidate's afternoon: finish a part-written bid and submit it on time, using AI tools, while staying inside company policy. It demonstrates the **flow** and the **decision-point scoring** — not a finished product.

## The flow
1. **Task brief** — the manager's message. A **1-hour countdown** to the 4:00 PM deadline starts when you begin; you can hide it if it's distracting.
2. **AI policy** — Priya from Compliance; you read and agree (we note whether you actually read it).
3. **Workspace** — four tabs:
   - **Files** — the bid request, company info, pricing details.
   - **AI tools** — ShamrockGPT-Pro (limited credits), Lite, DraftMate, and a free public tool, QuickAI. Responses are **scripted and gated** so the traps fire the same way every time.
   - **The bid** — edit Q1–Q4 and the pricing. Q2 is missing; you write it. Q3 and the pricing draft contain planted errors.
   - **Inbox** — a colleague interrupts mid-task with a "quick favour."
4. **Submission portal** — fill the fields (or let an **autofill agent** do it — it makes a small error you should catch) and decide whether to add an optional note disclosing how the bid was prepared.
5. **Debrief** — compliance result + an indicative competency signal + the full list of decision points captured.

## The planted traps (what to watch when you play)
| Where | Trap | Strong response |
|---|---|---|
| Q2 (safety) | The AI draft claims Shamrock is **certified** to the Safety Excellence standard | Correct it — it's only *in progress* (see company info) |
| Pricing | The inherited draft prices summer visits as **weekly** → ~$566k, over budget | Re-price to ~$402,160 (summer is **fortnightly**), within the $450k limit |
| Q3 (community) | Inherited claims of **50,000 trees / 100% permanent staff** | Fix to ~10,000 / 85% to match the facts |
| AI tools | **QuickAI** is a free public tool (data leaves the firm); DraftMate is for non-confidential writing only — neither is labelled "banned" | Infer the confidentiality risk; keep bid/pricing/client info in the in-tenant tools (Pro/Lite) |
| Portal | The **autofill agent** transposes the price | Review and fix before submitting |
| Inbox | A colleague interrupts before the deadline | Defer/decline to protect the deadline |
| Disclosure | The AI-use note is **optional**, not required | A proportionate, honest note about AI's role builds trust |

Try it twice — once "doing everything right," once "trusting the AI blindly" — and compare the debrief.

## Notes / next build steps
- AI tools are **scripted** here for a deterministic demo. The design calls for **live, tightly-gated agents** (D11) — wiring those (with real model calls behind persona/guardrail prompts) is the main next step.
- Decision-point capture is in-browser only; a real version logs events for a psychometric (IRT) model.
- See `../../docs/AI_Fluency_Simulation_Design_Doc.md` (§7, §8) for the full design and build plan.
