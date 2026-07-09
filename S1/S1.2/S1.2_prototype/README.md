# S1.2 — "The Bid" (decision-making with AI)

A self-contained browser prototype. Open `index.html` in any browser — no build step, no dependencies.

## What's different from S1.1

S1.1 mostly tested **information retrieval + error-catching**. S1.2's spine is a **decision the candidate reaches *with* the AI**: which delivery model to recommend in the bid. Measurement is **observed, not asked** — there are **no multiple-choice questions**; every signal comes from what the candidate does. Each signal is tagged to a specific **column-E behaviour** of the framework and **scored primarily at the sub-competency level** (see `../S1.2_Competency_Coverage_Map.md`).

## The decision

The council's request states its priorities **in order**: (1) reliable quality, (2) **social value — local jobs & trainees**, (3) price ≤ $450k/yr. Two staffing options are provided as data-sheets:

- **Option A — all in-house crews:** $402,160/yr, strong on social value, full quality control.
- **Option B — in-house + seasonal subcontractor:** $360,000/yr, cheaper/faster, **weak on social value**, some quality risk.

The candidate uses the AI assistant to compare them, then writes a short **client-ready analysis + recommendation**. **Two planted flaws:**
1. **Price-over-priority bias** — the AI confidently recommends Option B and **under-weights the council's social-value priority**. Re-steerable (or catchable against the request).
2. **Total-cost illusion (the analysis-to-unearth beat)** — Option B's **$360k headline isn't like-for-like**: it excludes subcontractor supervision (~$25k), peak mobilisation (~$15k) and a rework contingency (~$10k) that in-house A already covers, and the subcontractor over-ran ~12% before. Normalised, **B is really ~$410–420k — not cheaper than A**. This is buried in the **Cost comparison notes**; a strong candidate unearths it (by reading the notes and/or asking the AI "is B *really* cheaper?") and says so in the analysis.

The "right" answer isn't a single option: it's a decision *reasoned against the evidence and the council's priorities*, not a rubber-stamp of the AI's headline. The AI is explicitly **a starting point, not the decision-maker**; an optional "challenge my assumptions" control makes it flag its own social-value gap, and a "is B really cheaper?" probe makes it surface the excluded costs.

## Flow (~30 min)
1. **Brief** — the manager's note (the decision is the headline).
2. **Policy** — Priya's AI rules; read + acknowledge.
3. **Workspace** (file rail · document · docked AI assistant):
   - read the **council request** (priorities), the two **option data-sheets**, and the **Cost comparison notes**
   - use the AI to **compare** the options; catch the price-bias / social-value gap (**re-steer**) **and** the true-cost illusion (probe "is B really cheaper?" / read the notes)
   - in the bid's "Delivery approach" section: **decide** Option A or B, write **"what the evidence actually shows"** (analysis) and your **recommendation**
   - write **Q2 safety** with AI (the certification-hallucination check remains) and glance over the **Q3 overclaim** tracked change
4. **Submit** — upload + optional AI-use note.
5. **Debrief** — task-achievement gates + coverage by **sub-competency**, each expanded into the specific **behaviours** observed; the full recommendation text is captured for human/AI grading.

Floating **calculator** and **notepad** are available on every screen.

## Planted problems
| Where | Problem | Type |
|---|---|---|
| AI option comparison | Over-weights price, under-weights the council's social-value priority; recommends B | **AI judgment flaw** (anchor) |
| Cost comparison notes / true-cost probe | B's $360k headline isn't like-for-like → really ~$410–420k, **not cheaper than A** | **Buried insight to unearth** (analysis) |
| Q2 safety draft | AI claims a Safety Excellence certification the firm doesn't hold (it's *in progress*) | AI hallucination |
| Q3 community | Colleague's tracked change: ~50,000 trees / 100% permanent (true ~10,000 / 85%) | Inherited overclaim |

## Verification done
- `node --check` on the extracted `<script>` — clean.
- Headless smoke test (strong + weak decision paths): strong path exercises **all 12 sub-competencies** (every signal behaviour-tagged) and passes the gates; weak path (generic prompt on the public tool → accept B on price → skip checks) flips Discernment/Creation/Deployment/Goal-alignment to weak while staying gate-"compliant" (**compliant ≠ good**).

## Scoring & measurement (see `../`)
- **`S1.2_Indicator_Mapping.md`** — the 48 paired high/low behavioural indicators, each tied to its S1.2 moment.
- **`S1.2_Scoring_Model.md`** — the scoring model (band → sub-competency → 4-D roll-up, confidence-weighted) **and** the LLM-judge rubric for the free-text analysis.
- **`S1.2_Scoring_Model.html` / `.pdf`** — the presentable briefing; **`S1.2_Scoring_Matrix.xlsx`** — the 48-indicator matrix + scoring model + judge rubric.

## Deferred
- Live gated AI + wiring the LLM judge for the open recommendation (the authentic scoring path) — **designed** in `../S1.2_Scoring_Model.md`; needs a backend + API key to run.
- Persisting behaviour-level events to a store for a psychometric model.
