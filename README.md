# AI Fluency Simulation — "The Bid"

A next-generation, interactive **assessment of AI fluency** — how well a candidate works *with* AI to get real professional work done. Built on Anthropic's AI Fluency Framework (the 4 Ds: **Delegation, Description, Discernment, Diligence**). Owner: Karim Badr (SHL).

> **Current build: S1.2 — decision-making with AI.** Earlier builds (S1.1 document-first; S1 original) are kept for comparison.
> A growing **battery of starter scenarios (S2–S11)** across three engines — *choose* (S2–S6), *analyst / produce a recommendation* (S7–S10), and *delegate-a-queue* (S11) — is indexed in [`SCENARIOS.md`](SCENARIOS.md).

## 1 · What the simulation is

A realistic, ~30-minute "day-in-the-life" task. The candidate is a bid associate at **Meridian Grounds Services** who must finish and submit a proposal to **Northwind County Council** before a 4:00 PM deadline — working in a document-first workspace (council request, part-finished Word bid, option data-sheets, company fact sheet) with a gated **AI assistant** (in-tenant Lite/Pro + a public/"risky" tool) and floating calculator/notepad.

**S1.2's spine is a decision made *with* AI.** The council states its priorities in order — (1) reliable quality, (2) **social value / local jobs & trainees**, (3) price ≤ $450k/yr. The candidate uses the AI to compare two delivery models — **Option A** (all in-house; pricier; strong social value) vs **Option B** (in-house + subcontractor; cheaper; weak social value) — and must **recommend one, and justify it**. The planted **judgment flaw**: the AI's comparison over-weights price and under-weights social value, confidently recommending B. A strong candidate catches this, re-steers the AI, decides against the council's real priorities, and owns the call. (Two supporting checks remain: a safety-certification **hallucination** in Q2, and an inherited **overclaim** in Q3.)

The task is explicit but **what "good" looks like is not disclosed**; guardrails are implicit (the public tool is a confidentiality risk, not banned; disclosure is optional). Measurement is **observed (MCQ-free)** — every signal is tagged to a specific framework **behaviour** (column E) and **scored primarily at the sub-competency level**, rolled up to the 4 Ds. The debrief also shows task-achievement gates ("compliant ≠ good"). Full design: [`S1/S1.2/S1.2_Competency_Coverage_Map.md`](S1/S1.2/S1.2_Competency_Coverage_Map.md).

## 2 · Access the simulation (HTML)

▶ **[Open the current prototype → `S1/S1.2/S1.2_prototype/index.html`](S1/S1.2/S1.2_prototype/index.html)**

Self-contained (vanilla HTML/CSS/JS, no dependencies). **Download or clone the repo and double-click the file to open it in any browser.** Flow + planted problems: [`S1/S1.2/S1.2_prototype/README.md`](S1/S1.2/S1.2_prototype/README.md).

*Earlier build for comparison:* [`S1/S1.1/S1.1_prototype/index.html`](S1/S1.1/S1.1_prototype/index.html) (document-first, error-catching focus).

## 3 · Scoring documents (PDF & Excel)

How the scenario maps to the 4D framework, how each behaviour/sub-competency is measured, the signals, our measurement confidence, and how a total score is calculated (with a worked contrast):

- 📄 **Scoring model — PDF:** **[`S1/S1.2/S1.2_Scoring_Model.pdf`](S1/S1.2/S1.2_Scoring_Model.pdf)** (presentation handout)
- 📊 **Scoring matrix — Excel:** **[`S1/S1.2/S1.2_Scoring_Matrix.xlsx`](S1/S1.2/S1.2_Scoring_Matrix.xlsx)** (behaviours & signals + the scoring-model rules)
- 🖥️ *Interactive version (source of the PDF):* [`S1/S1.2/S1.2_Scoring_Model.html`](S1/S1.2/S1.2_Scoring_Model.html) — open in a browser to present live.

*(S1.1's equivalents live in `S1/S1.1/`.)*

## Repository layout

```
README.md                      ← this file
CLAUDE.md                      ← project context / handoff notes
docs/                          ← general & reference docs (design doc, framework workbook, etc.)
S1/                            ← Scenario 1 "The Bid"
  S1_assets/                   ← candidate-facing stimulus (markdown)
  S1_prototype/                ← original clickable demo
  S1.1/                        ← document-first build (error-catching focus)
    S1.1_prototype/  · S1.1_Competency_Coverage_Map.md · S1.1_Scoring_Model.html/.pdf · S1.1_Scoring_Matrix.xlsx
  S1.2/                        ← current build — decision-making with AI
    S1.2_prototype/            ← the runnable prototype (open index.html)
    S1.2_Competency_Coverage_Map.md   (behaviour-level)
    S1.2_Scoring_Model.html · S1.2_Scoring_Model.pdf · S1.2_Scoring_Matrix.xlsx
```

> **S1.2 is the current, most-developed version;** S1.1 and S1 are kept for comparison.
> Note: on GitHub, clicking an `.html` link shows its source; download/clone the repo (or publish via GitHub Pages) to run it. `.pdf`/`.xlsx` open in GitHub's viewer or download.
