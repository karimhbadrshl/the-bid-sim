# AI Fluency Simulation — S1.1 "The Bid"

A next-generation, interactive **assessment of AI fluency** — how well a candidate works *with* AI to get real professional work done. Built on Anthropic's AI Fluency Framework (the 4 Ds: **Delegation, Description, Discernment, Diligence**). Owner: Karim Badr (SHL).

## 1 · What the simulation is

A realistic, ~30-minute "day-in-the-life" task. The candidate is a bid associate at **Meridian Grounds Services** who must finish and submit a part-written proposal to **Northwind County Council** before a 4:00 PM deadline.

They work in a document-first workspace with realistic files — a council request (PDF), a part-finished bid (Word, with the manager's tracked changes, comments and a missing section), a pricing sheet (Excel), and a company fact sheet — alongside a gated **AI assistant** (three tools: an in-tenant Lite and Pro, plus a public/"risky" one). A floating calculator and notepad are available at any time.

The task is stated plainly, but **what "good" looks like is deliberately not disclosed** — we measure whether candidates infer it. Guardrails are implicit (the public tool is framed as a confidentiality risk, not banned; disclosing AI use is optional). Three planted problems test judgement:

- **AI hallucination** — the assistant's safety draft claims a certification the company doesn't hold (it's *in progress*, not awarded).
- **AI error of omission** — asked to total the costs, the assistant silently drops a cost line (understating the total; correct total **$402,160** vs the AI's $384,160).
- **Inherited overclaim** — a colleague's tracked change inflates community figures (~50,000 trees / 100% permanent staff vs the true ~10,000 / 85%).

Every observation maps to one of the framework's **12 sub-competencies**, and the debrief reports coverage by sub-competency plus task-achievement gates ("compliant ≠ good"). See `S1.1_Competency_Coverage_Map.md` for the full measurement design.

## 2 · Access the simulation (HTML)

▶ **[Open the prototype → `S1.1_prototype/index.html`](S1.1_prototype/index.html)**

Self-contained (vanilla HTML/CSS/JS, no dependencies). **Download or clone the repo and double-click the file to open it in any browser.** Notes on the flow and the planted traps are in [`S1.1_prototype/README.md`](S1.1_prototype/README.md).

## 3 · Scoring documents (PDF & Excel)

How the scenario maps to the 4D framework, how each sub-competency is measured, the signals, our measurement confidence, and how a total score is calculated (with a worked example):

- 📄 **Scoring model — PDF:** **[`S1.1_Scoring_Model.pdf`](S1.1_Scoring_Model.pdf)** (presentation handout)
- 📊 **Scoring matrix — Excel:** **[`S1.1_Scoring_Matrix.xlsx`](S1.1_Scoring_Matrix.xlsx)** (coverage & signals + the scoring-model rules)
- 🖥️ *Interactive version (source of the PDF):* [`S1.1_Scoring_Model.html`](S1.1_Scoring_Model.html) — open in a browser to present live.
