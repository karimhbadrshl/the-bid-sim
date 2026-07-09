# Repo handout — AI Fluency Simulation ("The Bid") for Cowork

> **Purpose.** The front door for picking this repo up in Claude Cowork (or by a new teammate). It explains what the project is, the framework it's built on, how the repo is laid out, the state of every scenario, the measurement approach, the conventions, and where to go next. Files referenced here travel with the repo, so this points to them rather than re-embedding. For a **self-contained deep-dive on the current build**, see [`S1/S1.2/S1.2_Handout.md`](S1/S1.2/S1.2_Handout.md). Owner: Karim Badr (SHL).

---

## 1 · What this project is

A next-generation, interactive **assessment of AI fluency** — how well a candidate works *with* AI to get real professional work done, in a realistic **~30-minute "day-in-the-life" simulation** (not a quiz). It is built on Anthropic's **AI Fluency Framework v1.1** (Dakan & Feller): the **4 Ds** — Delegation, Description, Discernment, Diligence — and three modalities (Automation, Augmentation, Agency).

The flagship scenario is **"The Bid"**: a bid associate at *Meridian Grounds Services* must finish and submit a proposal to *Northwind County Council* (a 3-year grounds-maintenance contract) before a 4:00 PM deadline, working in a document-first workspace with a gated AI assistant. Around it sits a **battery of starter scenarios (S2–S11)** in other professional domains.

**Design DNA shared by every scenario:** *work with real information → use an AI assistant that has a planted judgment flaw → make and justify a decision.* The candidate is scored on the **quality of the human–AI collaboration**, and "compliant ≠ good" — you can finish the task and still score poorly on the decision behaviours.

---

## 2 · The framework it measures against

- **4 Ds** → 3 **sub-competencies** each = **12 sub-competencies**; each sub-competency has 3–4 **behavioural indicators**.
- Two workbooks in `docs/` are the source: `AI_Fluency_Framework_MS.xlsx` (sheet 2, col C = sub-competency, col D = definition, **col E = the high-score "demonstrates success" behaviours**) and `AI_Fluency_Framework_With_Indicators.xlsx` (**col F = the matching low-score indicators**). Col E and col F pair **1:1 in order** → **48 paired high/low behavioural indicators**, the unit of measurement.
- Vocabulary reference: `docs/AI_Fluency_vocabulary_cheat_sheet (1).pdf`.

The 12 sub-competencies (subKey used in code):
`del_goal` Goal & Task Awareness · `del_plat` Platform Awareness · `del_task` Task Delegation · `desc_prod` Product Description · `desc_proc` Process Description · `desc_perf` Performance Description · `disc_prod` Product Discernment · `disc_proc` Process Discernment · `disc_perf` Performance Discernment · `dil_creat` Creation Diligence · `dil_trans` Transparency Diligence · `dil_deploy` Deployment Diligence.

---

## 3 · Repository map

```
README.md                     ← public front door (description + links to run + scoring docs)
REPO_Handout.md               ← this file (Cowork onboarding)
CLAUDE.md                     ← project context / handoff notes for AI assistants
SCENARIOS.md                  ← index of the whole battery (S1 line + S2–S11)
docs/                         ← general & reference
  AI_Fluency_Simulation_Design_Doc.md   ← the living design doc (decisions log, rubric, DP scoring)
  AI_Fluency_Framework_MS.xlsx          ← framework: col C sub-comp, D definition, E high behaviours
  AI_Fluency_Framework_With_Indicators.xlsx ← col F low-score indicators (pairs with col E)
  AI_Fluency_vocabulary_cheat_sheet (1).pdf
  Brainstorm for Simulation Scenarios.docx  ← a colleague's earlier examples (context only)
  SETUP_VERSION_CONTROL.md              ← GitHub Desktop setup
S1/  "The Bid"
  S1_assets/                  ← original candidate-facing stimulus (markdown)
  S1_prototype/               ← original clickable demo (kept for comparison)
  S1.1/                       ← document-first build (error-catching focus)
    S1.1_prototype/index.html · S1.1_Competency_Coverage_Map.md
    S1.1_Scoring_Model.html/.pdf · S1.1_Scoring_Matrix.xlsx
  S1.2/                       ← ★ CURRENT, most-developed build — decision-making with AI
    S1.2_prototype/index.html · README.md
    S1.2_Indicator_Mapping.md (all 48 pairs, each with where-to-look/YES-NO/band inline)
    S1.2_Competency_Coverage_Map.md
    S1.2_Scoring_Model.md/.html/.pdf · S1.2_Scoring_Matrix.xlsx
    S1.2_Handout.md           ← self-contained deep-dive (for a rebuild)
S2/ … S11/                    ← starter battery (premise + flow only), each S#/S#_prototype/index.html + README.md
```

Every prototype is a **self-contained** vanilla HTML/CSS/JS file (no dependencies) — open `index.html` in any browser.

---

## 4 · Source of truth

- **`docs/AI_Fluency_Simulation_Design_Doc.md`** — the living design doc: decisions log (D1–D18), the competency rubric, and the original Decision-Point (DP) scoring architecture. *Note:* S1.1/S1.2 have since moved from DPs to a **sub-competency-driven** model (below); the design doc is history + rationale.
- **`README.md`** — public description + links to the runnable prototype and scoring docs.
- **`SCENARIOS.md`** — the battery index (three engines).
- **This handout + `S1/S1.2/S1.2_Handout.md`** — the current-state truth for the flagship build.

---

## 5 · The S1 line — "The Bid" (three builds)

All three share the Meridian/Northwind premise; the planted numbers are kept consistent across assets.

| Build | Focus | State | Run |
|---|---|---|---|
| **S1** | Original clickable demo (brief → workspace → portal with an autofill agent → debrief) | reference | `S1/S1_prototype/index.html` |
| **S1.1** | **Document-first, error-catching** — Word-style bid (tracked changes/comments), Excel-style pricing, 3 gated AI tools, MCQs; measured by the **12 sub-competencies** | complete build | `S1/S1.1/S1.1_prototype/index.html` |
| **S1.2** | ★ **Decision-making with AI** — the current, most-developed build (see §6) | current | `S1/S1.2/S1.2_prototype/index.html` |

**Shared planted traps (S1/S1.1) — keep consistent:** safety cert "in progress, NOT awarded" (AI falsely claims certified); Q3 community overclaim (~50,000 trees / 100% permanent vs true ~10,000 / 85%); S1.1 adds an **AI cost-omission** ($384,160 dropping the $18k community line vs true $402,160). Budget cap $450,000/yr. Guardrails are **implicit** (the public tool is a confidentiality *risk*, not banned; AI-use disclosure optional).

---

## 6 · S1.2 — the current build (decision-making with AI)

**Full detail:** [`S1/S1.2/S1.2_Handout.md`](S1/S1.2/S1.2_Handout.md) (self-contained) · flow + traps in `S1/S1.2/S1.2_prototype/README.md`.

**In one line:** a **near-tie** decision (Option A in-house $402,160 vs Option B GreenEdge subcontractor $398,000) that can only be settled by directing a **fallible AI** over a **confidential due-diligence dossier covering both options** — then completing a **verification worksheet** and recommending one.

**Planted traps:** ① near-tie surface with **blanked option-card rows** (must find values via AI); ② **unit-error true cost** — B's "$10k supervision" is monthly not annual → B ≈ **$448k, not cheaper than A**; ③ the **AI is confidently wrong** about it (wrong source + under-count ~$438k) so you must verify; ④ B's **social value is hollow** (agency crews, 0 trainees vs its claim); ⑤ **verify A too** (clean, but tight peak capacity); ⑥ **confidentiality/PII** — the dossier holds named-staff personal data + commercial-in-confidence pricing (public-tool = breach); ⑦ Q2 cert hallucination; ⑧ Q3 community overclaim. **Defensible answer: Option A**, with a capacity mitigation — reached by reasoning, not the letter chosen.

**Measurement (see §8)** is observed + a small declared-MCQ layer, scored against an explicit **evidence-locus + YES/NO + 0/1/2 rubric**.

---

## 7 · The starter battery (S2–S11) — three engines

Lighter "starting points" (premise + flow only; scripted AI; **indicative** debrief). Each is a self-contained prototype driven by a per-scenario `SCENARIO` config on a shared engine. Full detail in `SCENARIOS.md`.

- **Engine A — "choose" (S2–S6):** pick an option, justify it; the AI recommends something **wrong against the stated criteria**. S2 The Shortlist (hiring) · S3 The Outage (incident) · S4 The Vendor (procurement) · S5 The Launch (comms) · S6 The Brief (market entry). Reference engine: `S2/S2_prototype/index.html`.
- **Engine B — "analyst" (S7–S10):** use AI to *unearth* then write a client-ready analysis; the AI is confident-but-shallow (misses a buried insight and/or over-claims a false one). S7 The Renewal (CS) · S8 The Post-Mortem (delivery) · S9 The Opportunity (product) · S10 The Read (open-text insight). Reference engine: `S7/S7_prototype/index.html`.
- **Engine C — "delegate/triage" (S11):** decide what to hand the AI vs keep human, then Accept/Refine/Take-back its output. `S11/S11_prototype/index.html`.

**State:** all S2–S11 are **starters** — a full build (behaviour-level measurement like S1.2, re-steer loops, captured free-text + LLM judge) is the later step for any that get promoted.

---

## 8 · Measurement approach (S1.2 is the reference)

- **Unit:** the **48 paired high/low behavioural indicators**. Each candidate behaviour is placed on the high↔low axis and banded: **High = 2 · Mid = 1 · Low = 0 · Not-elicited = excluded** (never scored 0).
- **Sub-competency %** = weighted mean of its scored indicators (**observed w = 1.0; declared-MCQ w = 0.25**). **Competency (4 Ds)** and **overall %** = confidence-weighted roll-up (clean sub-competencies weight 1.0, thinly-measured 0.5). Report the % **with** its confidence.
- **Scoring rubric — where to look:** for **every one of the 48 indicators**, the exact **evidence locus** (which channel · `logEvent` id · an example of what the candidate says/does), a **binary YES/NO**, and a **0/1/2 band** — designed to be scored by an LLM or a human. These three columns are carried **inline on each indicator row** in `S1/S1.2/S1.2_Indicator_Mapping.md` (and mirrored per-row in the *Indicator matrix* sheet of `S1.2_Scoring_Matrix.xlsx`). Evidence lives only in fixed **channels**: CHAT (AI transcript) · WS (worksheet cells) · ROUTE (tool/data routing) · DOCS (files opened) · BID (Q2/Q3 edits) · NOTE (AI-use disclosure) · CHOICE (A/B) · MCQ.
- **End-of-sim MCQs (declared, low weight):** 5 items cover the indicators observation can't reach (tool choice, human/AI split, directive AI behaviour, evaluating a deployed assistant). Stated knowledge, folded in at 0.25 — never overriding observed behaviour. Placed after the decision so they can't leak the traps.
- **Task-achievement gates** (all Qs answered · a model chosen with a rationale · price ≤ cap · uploaded) reported **pass/fail, separately** — *compliant ≠ good*.
- **LLM judge (designed, not yet wired):** grades the worksheet + recommendation + prompts + AI-use note against the same descriptors. `claude-opus-4-8`, adaptive thinking, structured JSON, **no `temperature`** (removed on Opus 4.8), quote-grounded, correctness gates the High band. Full design in `S1.2_Scoring_Model.md` / `.pdf`. Needs a backend + API key (do not commit keys).

---

## 9 · Conventions (please keep)

- **Candidate-facing language:** plain English, **US dollars**, no acronyms/jargon; no specialist domain knowledge should differentiate candidates.
- **Scoring criteria are NOT disclosed** to the candidate (only a plain task statement); guardrails are implicit.
- **Keep planted numbers/facts consistent across every asset** (and the design doc). Changing one number means changing it everywhere or the traps break.
- **Prototypes are self-contained** vanilla HTML/CSS/JS — no build step, no dependencies. AI responses are currently **scripted and tightly gated** so traps fire deterministically.
- **Commit via GitHub Desktop** (see `docs/SETUP_VERSION_CONTROL.md`). **Never commit secrets/API keys** — add to `.gitignore`.

---

## 10 · How to run & verify

- **Run:** open any `S#/…_prototype/index.html` in a browser (double-click). No server needed.
- **JS sanity check:** extract the `<script>` and `node --check` it.
- **Behaviour smoke test:** the prototypes were verified with headless harnesses that stub the DOM and drive strong + weak playthroughs, asserting the expected signals fire. *(The S1.2 harness + the XLSX generator + the headless-Chrome PDF step were built as **session tooling in a scratchpad, not committed to the repo** — see §11.)*
- **Scoring artefacts:** `.pdf` is rendered from the `_Scoring_Model.html` via headless Chrome; `.xlsx` is generated by a Node OOXML script.

---

## 11 · State & what's deferred

**Built & current:** S1.2 (prototype + measurement docs + handout), S1.1 (complete), S1 (reference), the S2–S11 starter battery, the scoring model + LLM-judge *design*, the 48-indicator elicitation rubric.

**Deferred / gaps to flag for Cowork:**
- **Live gated AI + the LLM judge are not wired** — the prototypes use scripted AI, and the judge is designed but needs a small backend (e.g. Node/serverless) + an Anthropic API key. This is the biggest next step for a production build.
- **Event persistence / IRT** — behaviour events are in-browser only; a real deployment would persist them to a scoring store.
- **The S1.2 build tooling is not in the repo** — the headless smoke test (`smoke12.js`), the XLSX generator (`makexlsx_v2.js`), and the PDF render step live in a session scratchpad. If Cowork will keep iterating on the `.xlsx`/`.pdf`, **ask to have these committed into `S1/S1.2/tools/`** (or regenerate them). *(Quick win worth doing before/at handoff.)*
- **S2–S11 are starters** — promoting any to a full build means adding behaviour-level measurement + captured free-text + the judge, as in S1.2.
- **Residual measurement gap:** Performance Description #4 (designing agentic/deployed AI behaviour) is genuinely out of scope for a one-shot bid; belongs to a sibling scenario.

---

## 12 · Suggested next steps in Cowork

1. **Rebuild/port S1.2** on the target platform using `S1/S1.2/S1.2_Handout.md` (self-contained spec) — make the assistant a **live gated model** with the planted behaviours, and persist the scorable channels (§8) as structured events.
2. **Wire the LLM judge** for the free-text indicators (design in `S1.2_Scoring_Model.md`).
3. **Commit the S1.2 build tooling** into the repo so the `.xlsx`/`.pdf`/smoke can be regenerated in Cowork.
4. **Promote a second scenario** from the battery (e.g. an analyst S7–S10) to a full behaviour-level build once S1.2's measurement is validated.
5. Keep every candidate-facing number consistent across assets when editing (§9).

**Where to start reading:** this file → `S1/S1.2/S1.2_Handout.md` (deep dive) → open `S1/S1.2/S1.2_prototype/index.html` → `S1.2_Indicator_Mapping.md` (the 48 indicators + inline scoring rubric) → `SCENARIOS.md` (the battery).
