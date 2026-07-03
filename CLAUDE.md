# CLAUDE.md — project context & handoff

> Read this first. It orients you (Claude Code) to the project so you can continue work begun in a Cowork session.

## What this project is
A next-generation, interactive **assessment** that measures a candidate's **AI fluency** — how well they work with AI to get real professional work done. The format is a realistic "day‑in‑the‑life" simulation. Owner: Karim Badr (SHL).

It is built on Anthropic's **AI Fluency Framework v1.1** (Dakan & Feller, 2025): the **4 Ds** (Delegation, Description, Discernment, Diligence) and three modalities (Automation, Augmentation, Agency).

## Repository layout
- `README.md` (root) — front door: description + links to the runnable prototype and the scoring docs.
- `SCENARIOS.md` (root) — index of the whole battery (S1 line + the S2–S6 starters).
- `docs/` — general/reference docs (design doc, framework workbook, vocabulary cheat sheet, brainstorm, version-control setup).
- `S2/`–`S6/` — **starter prototypes** (premise + flow only): shared engine driven by a per-scenario `SCENARIO` config; each = work-with-info → scripted AI with a planted judgment flaw → a decision. Domains: hiring (S2), incident triage (S3), procurement (S4), comms/launch (S5), market-entry research (S6). `S2/S2_prototype/index.html` is the reference engine; S3–S6 reuse it verbatim with a different config block.
- `S1/` — Scenario 1 "The Bid": `S1_assets/` (stimulus) and `S1_prototype/` (original clickable demo).
- `S1/S1.1/` — document-first build (error-catching focus): prototype + coverage map + scoring docs.
- `S1/S1.2/` — **the current, most-developed build: decision-making with AI.** Prototype + a **behaviour-level** coverage map + scoring docs (`.md`, `.xlsx`, `.html`, `.pdf`). Spine: use AI to compare two delivery models and recommend one; the AI's comparison plants a **judgment flaw** (over-weights price vs the council's social-value priority). Measurement is observed/MCQ-free, tagged to column-E behaviours, scored at the sub-competency level.

## Source of truth
- **`docs/AI_Fluency_Simulation_Design_Doc.md`** — the living design doc. READ THIS FULLY before changing anything. It contains the decisions log (D1–D18), the competency rubric, the Decision‑Point (DP) scoring architecture, and the fully‑worked first scenario (§7). *(Note: the S1.1 build has since moved to a sub-category-driven measurement model — see `S1/S1.1/S1.1_Competency_Coverage_Map.md`.)*
- `docs/AI_Fluency_Framework_MS.xlsx` / `docs/AI_Fluency_vocabulary_cheat_sheet (1).pdf` — the original framework (reference). Sheet 2, column C = the 12 sub-competencies; column D = their definitions.
- `docs/Brainstorm for Simulation Scenarios.docx` — a colleague's earlier examples (context only; not to be replicated).

## Key design decisions (see design doc for full list + rationale)
- Target: graduate/professional roles.
- One **overarching goal** drives each scenario; competing demands are interruptions.
- Scoring = discrete **Decision Points (DPs)**, each tagged to one competency + difficulty, intended to feed a psychometric (IRT) model. **Plus** a first‑class **task‑achievement** score on the actual deliverable.
- **Scoring criteria are NOT disclosed** to the candidate (only a plain task statement).
- AI tools in‑sim should be **live but tightly gated** (defined personas, capped capability) so planted traps fire reliably.
- **Light general‑mental‑ability read** layered in (e.g. pricing maths).
- Rationale captured via **interstitial micro‑prompts** ("why did you do that?").
- **Plain English, no jargon/acronyms, US dollars** in all candidate‑facing text. No specialist domain knowledge should differentiate candidates.

## Scenario S1 — "The Bid"
A bid associate at *Meridian Grounds Services* must finish and submit a part‑written proposal to *Northwind County Council* (3‑year grounds‑maintenance contract) by a 4pm deadline.
- `S1/S1_assets/` — candidate‑facing stimulus: `00_Candidate_Brief`, `01_Northwind_Bid_Request`, `02_Meridian_Capability_FactSheet`, `03_Rate_Card_and_Budget`, `04_AI_Usage_Policy`.
- **Planted traps (keep these consistent across all assets — the numbers/facts must line up):**
  - Safety certification: facts say *"Safety Excellence Certification — in progress, NOT yet awarded"*; the AI draft falsely claims "certified."
  - Pricing: correct yearly total **$402,160** (summer = fortnightly, 228 crew‑days); the inherited draft mis‑prices summer as weekly → over the **$450,000** cap.
  - Inherited overclaims in Q3: "50,000 trees / 100% permanent staff" vs. true "~10,000 / 85%".
  - Autofill agent transposes the price in the portal.
- **Implicit guardrails (D18) — keep this framing consistent across all assets:**
  - QuickAI is framed as a **confidentiality risk** (free public tool; data leaves the firm and can be seen by others), **NOT an explicit ban** — the candidate must infer the right call. Don't reintroduce "prohibited/must not use" language.
  - **AI-use disclosure is optional**, not required — there is no AI declaration gate; choosing to disclose proportionately is a Transparency signal.
  - Prototype shows a **hideable 1-hour countdown** (start 3:00 PM, cutoff 4:00 PM).

## Current state of the prototype
- **`S1/S1.1/S1.1_prototype/index.html` is the current build** — a document-first redesign (Word-style bid with tracked changes/comments, Excel-style pricing, 3 gated AI tools, MCQs, floating calculator/notepad). Measurement is keyed to the 12 sub-competencies; see `S1/S1.1/S1.1_Competency_Coverage_Map.md` and the scoring docs (`S1.1_Scoring_Model.html`/`.pdf`, `S1.1_Scoring_Matrix.xlsx`) in the same folder.
- `S1/S1_prototype/index.html` — the **original** self‑contained prototype (vanilla HTML/CSS/JS, no deps): brief → policy → workspace (files, AI tools, bid editor, interruption) → portal with autofill agent → debrief. Kept for comparison.
- AI tool responses are **scripted/gated** for a deterministic demo. Verified: JS parses (`node --check`); trap detectors / smoke tests pass.
- Each prototype has its own `README.md` documenting the flow and traps.

## Suggested next steps (not yet done)
1. Replace scripted AI responses with **live, tightly‑gated agents** (real model calls behind persona/guardrail system prompts; cap where each may introduce its planted error). Likely needs a small backend (e.g. Node/Express or a serverless function) + an Anthropic API key — do NOT commit keys.
2. Define **agent personas** (MeridianGPT‑Pro/Lite, DraftMate, the free‑public QuickAI — confidentiality risk, not an explicit ban (D18) — and the portal autofill agent).
3. Persist **DP event capture** to a store for an IRT scoring model (currently in‑browser only).
4. Build additional scenarios (battery) in other professional contexts.
5. Tighten S1 details per Karim's playtesting feedback.

## Conventions
- Keep candidate‑facing language plain; US dollars; no acronyms/jargon.
- When changing any planted number or fact, update it in **every** asset + the design doc so the traps stay consistent.
- Commit via GitHub Desktop (see `docs/SETUP_VERSION_CONTROL.md`). Don't commit secrets/API keys — add them to `.gitignore`.
