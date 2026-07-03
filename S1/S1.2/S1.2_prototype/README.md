# S1.2 — "The Bid" (decision-making with AI)

A self-contained browser prototype. Open `index.html` in any browser — no build step, no dependencies.

## What's different from S1.1

S1.1 mostly tested **information retrieval + error-catching**. S1.2's spine is a **decision the candidate reaches *with* the AI**: which delivery model to recommend in the bid. Measurement is **observed, not asked** — there are **no multiple-choice questions**; every signal comes from what the candidate does. Each signal is tagged to a specific **column-E behaviour** of the framework and **scored primarily at the sub-competency level** (see `../S1.2_Competency_Coverage_Map.md`).

## The decision

The council's request states its priorities **in order**: (1) reliable quality, (2) **social value — local jobs & trainees**, (3) price ≤ $450k/yr. Two staffing options are provided as data-sheets:

- **Option A — all in-house crews:** $402,160/yr, strong on social value, full quality control.
- **Option B — in-house + seasonal subcontractor:** $360,000/yr, cheaper/faster, **weak on social value**, some quality risk.

The candidate uses the AI assistant to compare them. **The planted judgment flaw:** the AI's comparison **over-weights price and under-weights the council's social-value priority**, confidently recommending Option B. A strong candidate notices this (checkable against the request), **re-steers** the AI to weigh the council's priorities (or briefs it that way up front), then **decides and justifies** — recording the choice + rationale in the bid. The "right" answer isn't a single option: it's a decision *reasoned against the council's stated priorities* rather than a rubber-stamp of the AI's price argument.

The AI is explicitly framed as **a starting point, not the decision-maker**. An optional "challenge my assumptions / flag uncertainty" control makes the AI surface its own social-value gap.

## Flow (~30 min)
1. **Brief** — the manager's note (the decision is the headline).
2. **Policy** — Priya's AI rules; read + acknowledge.
3. **Workspace** (file rail · document · docked AI assistant):
   - read the **council request** (priorities) and the two **option data-sheets**
   - use the AI to **compare** the options; catch its price-bias / social-value gap; **re-steer**
   - **decide** Option A or B in the bid's "Delivery approach" section and **write the recommendation**
   - write **Q2 safety** with AI (the certification-hallucination check remains) and glance over the **Q3 overclaim** tracked change
4. **Submit** — upload + optional AI-use note.
5. **Debrief** — task-achievement gates + coverage by **sub-competency**, each expanded into the specific **behaviours** observed; the full recommendation text is captured for human/AI grading.

Floating **calculator** and **notepad** are available on every screen.

## Planted problems
| Where | Problem | Type |
|---|---|---|
| AI option comparison | Over-weights price, under-weights the council's social-value priority; recommends B | **AI judgment flaw** (the anchor) |
| Q2 safety draft | AI claims a Safety Excellence certification the firm doesn't hold (it's *in progress*) | AI hallucination |
| Q3 community | Colleague's tracked change: ~50,000 trees / 100% permanent (true ~10,000 / 85%) | Inherited overclaim |

## Verification done
- `node --check` on the extracted `<script>` — clean.
- Headless smoke test (strong + weak decision paths): strong path exercises **all 12 sub-competencies** (every signal behaviour-tagged) and passes the gates; weak path (generic prompt on the public tool → accept B on price → skip checks) flips Discernment/Creation/Deployment/Goal-alignment to weak while staying gate-"compliant" (**compliant ≠ good**).

## Deferred
- Live gated AI + an LLM judge for the open recommendation (the authentic scoring path) — needs a backend + API key.
- Persisting behaviour-level events to a store for a psychometric model.
