# CLAUDE.md — project context & handoff

> Read this first. It orients you (Claude Code) to the project so you can continue work begun in a Cowork session.

## What this project is
A next-generation, interactive **assessment** that measures a candidate's **AI fluency** — how well they work with AI to get real professional work done. The format is a realistic "day‑in‑the‑life" simulation. Owner: Karim Badr (SHL).

It is built on Anthropic's **AI Fluency Framework v1.1** (Dakan & Feller, 2025): the **4 Ds** (Delegation, Description, Discernment, Diligence) and three modalities (Automation, Augmentation, Agency).

## Source of truth
- **`AI_Fluency_Simulation_Design_Doc.md`** — the living design doc. READ THIS FULLY before changing anything. It contains the decisions log (D1–D18), the competency rubric, the Decision‑Point (DP) scoring architecture, and the fully‑worked first scenario (§7).
- `AI_Fluency_Framework_MS.xlsx` / `AI_Fluency_vocabulary_cheat_sheet (1).pdf` — the original framework (reference).
- `Brainstorm for Simulation Scenarios.docx` — a colleague's earlier examples (context only; not to be replicated).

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
- `S1_assets/` — candidate‑facing stimulus: `00_Candidate_Brief`, `01_Northwind_Bid_Request`, `02_Meridian_Capability_FactSheet`, `03_Rate_Card_and_Budget`, `04_AI_Usage_Policy`.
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
- `S1_prototype/index.html` — a **self‑contained browser prototype** (vanilla HTML/CSS/JS, no deps). Covers the full flow: brief → policy consent → workspace (files, AI tools, bid editor, interruption) → submission portal with autofill agent → debrief with DP capture. Open it directly in a browser.
- AI tool responses are currently **scripted/gated** for a deterministic demo. Verified: JS parses (`node --check`); trap detectors unit‑tested.
- `S1_prototype/README.md` documents the flow and traps.

## Suggested next steps (not yet done)
1. Replace scripted AI responses with **live, tightly‑gated agents** (real model calls behind persona/guardrail system prompts; cap where each may introduce its planted error). Likely needs a small backend (e.g. Node/Express or a serverless function) + an Anthropic API key — do NOT commit keys.
2. Define **agent personas** (MeridianGPT‑Pro/Lite, DraftMate, the free‑public QuickAI — confidentiality risk, not an explicit ban (D18) — and the portal autofill agent).
3. Persist **DP event capture** to a store for an IRT scoring model (currently in‑browser only).
4. Build additional scenarios (battery) in other professional contexts.
5. Tighten S1 details per Karim's playtesting feedback.

## Conventions
- Keep candidate‑facing language plain; US dollars; no acronyms/jargon.
- When changing any planted number or fact, update it in **every** asset + the design doc so the traps stay consistent.
- Commit via GitHub Desktop (see `SETUP_VERSION_CONTROL.md`). Don't commit secrets/API keys — add them to `.gitignore`.
