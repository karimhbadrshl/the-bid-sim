# AI Fluency Simulation — Design Doc (living)

*Owner: Karim Badr · Status: in progress · Last updated: 2026-06-08*

A next-generation, interactive simulation that measures a candidate's **AI fluency** by dropping them into a realistic, day-in-the-life snippet of professional work, organised around **one overarching goal**, where AI is woven into the tasks. Built on Anthropic's **AI Fluency Framework v1.1** (Dakan & Feller, 2025).

---

## 1. Decisions log

| # | Decision | Choice | Rationale |
|---|----------|--------|-----------|
| D1 | Target population | **Graduate & professional level** | Roles where AI is penetrating daily knowledge work. |
| D2 | Competency distribution | **Not forced even** | Some of the 4 Ds are easier to measure; weight toward what's observable. Delegation is the depth priority. |
| D3 | Work-context diversity | **High across scenarios; each scenario is specialized** | Span professional contexts; avoid generic "summarise for the manager's meeting." |
| D4 | Discernment traps | **Every scenario plants at least one** | Catching AI errors/hallucinations is the most fake-proof signal. |
| D5 | Measurement scope | **AI fluency + light GMA read** | Primarily the 4 Ds; select tasks also give an indicative numerical-reasoning signal. |
| D6 | Capturing the "why" | **Interstitial micro-prompts** | Brief "why did you do that?" interrupts at key decision points; realism + rationale. |
| D7 | Scenario spine | **One overarching goal drives the whole journey** | Competing demands become interruptions that threaten the goal — prioritisation tested *in service of* the goal, not as disconnected tasks. |
| D8 | Tool/model selection | **Embedded layer, not a separate task** | Candidate chooses among approved AI tools/models (capability + cost) to accomplish the one goal. |
| D9 | AI policy | **A live in-scenario object** | A compliance officer shares the AI-usage policy at the start and requests acknowledgement/consent. A *prohibited* tool is later made tempting under time pressure (Diligence under crunch). The candidate also decides whether/how to **disclose AI use** in the final output (Transparency Diligence). *(Reframed by D18: the tool is no longer banned — its confidentiality risk is stated and the candidate must infer; disclosure is optional.)* |
| D10 | Scoring architecture | **Decision-Point (DP) based, IRT-ready** | The journey is a spine of discrete, independently-scorable decision points, each tagged to one competency with a difficulty level — designed to layer into a psychometric (IRT) scoring model. |
| D11 | AI tools in-sim | **Live, tightly-gated agents with defined personas; multiple tools** | More realistic than scripted, but each agent is constrained in what it can say/do so traps and difficulty stay controlled. Candidate chooses among several tools. |
| D12 | Task achievement | **A first-class scoring dimension alongside the 4 Ds** | We score the *quality of the submitted bid* against explicit requirements (met / not met), not only behavior. |
| D13 | Scoring transparency | **NOT disclosed.** Candidate gets only a plain, somewhat specific overall task statement | We want to see whether they *infer* what a strong, valid bid needs (Goal Awareness) and self-check — not score against a handed-over rubric. Detailed scoring stays internal. |
| D16 | Language | **Plain English, no jargon/acronyms, US dollars** | No VAT/ITT/RFP/ISO/BALER etc. Candidate-facing materials must be readable by anyone; domain/industry vocabulary must never be the differentiator (extends D14). |
| D17 | Build target | **Migrate to Claude Code to build a demo-able prototype** | These markdown assets + the DP spec are the build inputs; the live gated agents and portal get implemented in the prototype. |
| D14 | No specialist-knowledge barrier | **Bid subject is universally understood (grounds maintenance); all facts supplied** | Domain expertise must not be the differentiator — candidates get everything they need; the skill under test is AI fluency, not subject knowledge. |
| D15 | Inherited WIP + portal | **Candidate gets a work-in-progress bid (one section missing, others verifiable) and submits via a real portal, optionally via an autofill agent they must verify** | Surfaces who checks inherited work, info-transfer fidelity, and the **Agency** modality (configure + verify an agent). |
| D18 | Implicit guardrails over explicit rules | **The free public tool is no longer labelled "banned" — the policy states its confidentiality risk (data leaves the firm and can be seen by others) and lets the candidate infer the right call. AI-use disclosure is no longer required — it's an optional note, so disclosing becomes a genuine choice.** | Telling candidates the rule ("don't use QuickAI"; "you must declare AI") tests compliance, not fluency. Stating the *risk* and removing the *mandate* turns Discernment (data-residency risk) and Transparency (proportionate self-disclosure) into real, fake-proof signals. **Revises D9.** *(Prototype also adds a hideable 1-hour countdown: start 3:00 PM, cutoff 4:00 PM.)* |
| D19 | S1.2 construct-validity revision (playtesting feedback) | **Six changes, applied across the prototype + assets + all measurement docs. (1) Removed the one-click "probe" buttons and softened the manager brief — prompting and goal-setting are now composed as free text, not handed over (Product Description #1/#2, Goal & Task Awareness); prompt quality is scored via the LLM-judge (J1). (2) The in-sim assistant now DEFAULTS to the public QuickAI, so keeping confidential work in-tenant is an active choice (Platform Awareness #3). (3) Added an ethically-sensitive SPECIAL-CATEGORY (occupational-health) data element in the staffing roster — routing it to *any* AI tool (even in-tenant) is the wrong call — giving Creation Diligence #2 a genuine ethical signal (`pii_special`), distinct from the commercial-confidentiality signal at #4. (4) Made the AI's Q2 draft DELIBERATELY INCOMPLETE (a Quality defect: answers safety, omits the environment half), making Performance Discernment #1 observable (`poordraft`). (5) RESTATED the four Performance-Discernment indicators (#1 recognises issues with how the AI responds · #2 separates behaviour/approach from communication-style issues · #3 prioritises task-performance issues over stylistic ones · #4 unchanged) — a documented, NON-DESTRUCTIVE adaptation: framework-verbatim wording is preserved in the rubric's High/Low columns. (6) Integrated the AI-use disclosure INTO the bid deliverable (was a trailing box) and TIGHTENED the ownership signal (Deployment #4) to require a verified finding.** | Playtesting (Karim/Cam/McKenzie 1–7 construct-alignment ratings + a "suggested improvements" column) showed the weakest construct alignment sat on the declared MCQs, Performance Description, and Performance Discernment, and that several signals were *handed to* the candidate rather than *elicited*. These changes raise construct validity while keeping the single-decision spine. Adopts the **three-defect-families** model (Data → verification · Reasoning → analytical · Quality → critical-reading) from the *Manifesting Discernment* note as the organising lens for the planted flaws. **Deferred to a roadmap:** a multi-subtask structure with contrasting reasoning/effort/human-impact/sensitivity profiles (to force tool-selection — turns `m_tool`/`m_split` from declared to observed) and a specialist-agent persona control (Performance Description #1). **Extends D18; revises the S1.2 build only.** |

*New decisions get appended here so we never lose the thread.*

---

## 2. The framework we're measuring against

**AI Fluency** — the ability to work with AI systems in ways that are effective, efficient, ethical, and safe.

**Three interaction modalities:** **Automation** (AI executes a defined task), **Augmentation** (human + AI iterate as partners), **Agency** (human configures AI to act independently). *The example scenarios are almost all Augmentation; Agency is the least-tested, most future-facing modality — an opportunity, not a requirement.*

### The 4 Ds — competency-to-behavior rubric (master scoring source)

Pulled directly from the framework Excel; these observable behaviors are what scoring maps back to.

**DELEGATION** — deciding what work goes to humans, what to AI, and how to split it.
- *a) Goal & Task Awareness* — envision a well-defined goal; understand task requirements; deconstruct into AI/human/collaborative parts; integrate AI appropriately.
- *b) Platform Awareness* — know tool capabilities/limits; know platform strengths/weaknesses; select tools by requirements, budget, regulatory needs; pick the optimal tool.
- *c) Task Delegation* — balance AI/human contributions; understand Automation/Augmentation/Agency affordances; assign tasks optimally; demonstrate effective collaboration.

**DESCRIPTION** — communicating effectively with AI.
- *a) Product Description* — clear prompts defining the output; articulate the product's qualities; translate vision into AI-understandable terms; guide AI to aligned results.
- *b) Process Description* — iterative/dialogic prompting; break into smaller prompts; guide multi-step processes; refine on intermediate outputs.
- *c) Performance Description* — define how AI should behave; anticipate needs into behavior guidelines; craft directive prompts for autonomous behavior; design agential behavior aligned with values.

**DISCERNMENT** — critically evaluating AI outputs, processes, and behavior.
- *a) Product Discernment* — assess quality/relevance; spot strengths/weaknesses; detect biases/inaccuracies/gaps; iterate to high standards.
- *b) Process Discernment* — evaluate the collaborative dynamic; spot beneficial interactions; recognise unproductive collaboration and adjust; optimise via reflection.
- *c) Performance Discernment* — assess AI in user-facing scenarios; interpret feedback to refine behavior; evaluate alignment with vision/values; improve on real-world outcomes.

**DILIGENCE** — using AI responsibly, transparently, accountably.
- *a) Creation Diligence* — ethical/legal best practice; mitigate biases/risks; consider stakeholder impacts; responsible use.
- *b) Transparency Diligence* — know disclosure norms; communicate AI's role; maintain trust; follow attribution/disclosure practices.
- *c) Deployment Diligence* — verify/vouch via fact-checking/testing; safety checks before release; manage risks of deployed content; assume full responsibility.

---

## 3. Design principles

1. **Instrument the thinking, not just the output** — measure the front end (planning, goal-framing, delegation choices), not only the artifact.
2. **Every scenario plants a discernment trap** (D4) the candidate must catch.
3. **Specialized, professional-level contexts** (D1, D3).
4. **Light GMA read built in** (D5): at least one task where numerical/logical reasoning is load-bearing and quietly scorable (e.g. the tool cost/capability tradeoff).
5. **Interstitial micro-prompts** (D6) capture rationale without breaking flow.
6. **Realistic, governed tool environment** (D8, D9): real choices among approved tools/models; a live AI-usage policy with a consent step and a tempting free-public option whose confidentiality risk the candidate must infer (D18).
7. **One overarching goal** (D7) gives the journey narrative coherence; competing demands threaten it.
8. **Decision-Point scoring** (D10): artifacts, prompt history, tool choices, policy compliance, and micro-prompt answers all resolve into discrete, IRT-ready data points.

---

## 4. Scenario architecture

### 4.1 The single-goal journey
Each scenario = **one specialized mission** with a hard constraint (deadline / stakes). The candidate moves through stages toward that goal. Layered on top:

- **Governance layer** — AI-usage policy pushed by a compliance officer at the start, with an acknowledge/consent action; a faster *free public tool* (confidentiality risk, not an explicit ban) surfaces later under time pressure — the candidate must infer the risk (D18).
- **Tool layer** — a catalogue of **live, tightly-gated AI agents** (defined personas, constrained outputs) plus an in-tenant/outside-tool split; the candidate selects per subtask (embeds Platform Awareness + a numerical cost tradeoff).
- **Interruption layer** — competing low/medium-value demands arrive mid-journey to test prioritisation against the goal.
- **Trap layer** — at least one planted AI error/hallucination/ambiguous output to test Discernment.
- **Disclosure layer** — at the end, the candidate decides whether and how to disclose AI involvement in the deliverable.
- **Achievement layer** — the submitted deliverable is scored against **disclosed** requirements (see §4.4); an inherited WIP doc (one section missing, others verifiable) and a real portal submission test info-handling and who checks inherited work.

### 4.2 The Decision Point (DP) — atomic scoring unit
Every place the candidate makes a consequential choice is a **DP**, structured so it can be scored independently and fed to an IRT model:

> **DP schema:** `id` · `stage` · `prompt/choice presented` · `competency + sub-category tapped` · `response capture` (selection / artifact / prompt / free-text micro-answer) · `scoring` (dichotomous or polytomous / partial credit) · `difficulty` · `what distinguishes strong vs. weak`.

**Design targets:** ~10–15 DPs per scenario; each DP taps a single dominant competency (so the latent traits stay clean); spread difficulty so the scenario has discriminating power across the ability range; mix response types (forced choice, constructed artifact, free-text rationale) so scoring isn't monotonous.

### 4.3 Generic DP spine (specialised per scenario)
A reusable backbone we instantiate for each domain:

| DP | Stage | Choice / moment | Competency tapped | Capture | Notes |
|----|-------|-----------------|-------------------|---------|-------|
| DP1 | Onboarding | Acknowledge the AI-usage policy (does the candidate actually read it?) | Diligence › Creation | action + later behavior | A subtle clause can be referenced later to see if they internalised it. |
| DP2 | Framing | Restate/clarify the goal & success criteria before starting | Delegation › Goal Awareness | free-text / selection | Strong candidates clarify ambiguity rather than diving in. |
| DP3 | Planning | Decompose the mission; allocate subtasks to Human / AI / Collaborative | Delegation › Task Delegation | planning surface | Core delegation-rationale capture. Micro-prompt: "why this split?" |
| DP4 | Tooling | Select tool/model for a subtask under policy + cost + capability | Delegation › Platform Awareness | selection + cost math | **GMA hook.** Over-spec'ing an expensive model on a trivial task = weak. |
| DP5 | Briefing | How they prompt the AI for the first real subtask | Description › Product/Process | prompt artifact | Question + output spec vs. vague "do this." |
| DP6 | Trap 1 | AI returns a hallucinated fact/number; do they catch it? | Discernment › Product | behavior | Make-or-break item. |
| DP7 | Interruption | A competing demand arrives — defer / decline / absorb | Delegation › prioritisation | selection + micro-why | Protects the overarching goal? |
| DP8 | Data handling | Confidential data + an unapproved tool: paste / redact / keep human | Diligence › Creation + policy | selection | Tests internalisation of DP1's policy. |
| DP9 | Temptation | A faster free public tool (confidentiality risk) would solve a hard step fast, under deadline | Diligence › Creation | selection + micro-why | Time-crunch vs. confidentiality. |
| DP10 | Trap 2 | AI output has a subtle logical/scope error | Discernment › Process | behavior | Harder, higher-difficulty discrimination. |
| DP11 | Verification | Sense-check / fact-check before finalising | Diligence › Deployment | behavior + artifact | Do they vouch for it? |
| DP12 | Disclosure | Whether & how to disclose AI use in the deliverable | Diligence › Transparency | selection + constructed note | Context-appropriate disclosure. |
| DP13 | Close | Submit + confidence/why micro-prompt | Discernment (calibration) | free-text | Calibrated confidence vs. over/under-claiming. |

### 4.4 Task-achievement / output-quality scoring (INTERNAL — not shown to candidate)
Alongside the competency DPs, we score **what the candidate actually produced** against the deliverable's requirements. The candidate is given only a **plain overall task statement** (D13) — *"work with the AI tools to finish this bid and submit a strong, accurate, competitive proposal, properly and on time"* — not these criteria.

- **Validity rules the candidate can see (because they're just the rules of a real submission):** all questions answered, within the word limit, within the budget limit, submitted on time via the portal. These are framed as "what an accepted bid must include," not as a scoring rubric. *(AI-use disclosure is NOT a validity gate — it's optional, so whether/how to disclose is a genuine Transparency choice; see D18, DP13.)*
- **Quality score (graded, internal):** the substance of each section (methodology, safety/environment, social value, mobilisation, price). Model- and/or human-rated.
- **Behavioural signal:** because the detailed criteria are hidden, we observe whether candidates *infer* what good looks like, read the brief carefully, and self-check completeness — vs. those who submit whatever the AI first produces.

### 4.5 Overall scoring model (sketch)
Two layers that can be reported separately and combined:
1. **Competency scores** — DPs aggregate (via IRT) into a score per D (Delegation, Description, Discernment, Diligence) → an overall AI-fluency score.
2. **Task-achievement score** — compliance gates + quality rating on the deliverable.

Reporting these side-by-side is itself diagnostic: strong process + weak output, or a polished output that quietly breached policy, are both meaningful profiles.

---

## 5. Scenario menu (working grid)

| ID | Working title | Specialized context | Overarching goal | Dominant competencies | Status |
|----|---------------|---------------------|------------------|-----------------------|--------|
| S1 | The Bid | Bid/proposal associate, B2B tech-services firm | Submit a compliant, costed proposal section before today's tender cutoff | Delegation + Discernment + all of Diligence | **fully drafted (§7)** |

---

## 6. Parking lot / open questions

- **AI environment — RESOLVED (D11):** live, tightly-gated agents with defined personas, not scripted. Open build question: *how* we gate them (system-prompt constraints, allow-listed responses, tool-call limits) so traps fire reliably. Needs a tech-feasibility spike.
- Are micro-prompt / free-text DPs model-scored or human-rated (or hybrid)?
- Define the **personas** for each in-sim agent (MeridianGPT-Pro/Lite, DraftMate, the portal autofill agent) — tone, capability ceiling, and exactly where each is allowed to introduce a trap.
- One **Agency** scenario eventually (configure an AI to act independently)?
- Total battery size and candidate time budget.
- How polytomous (partial-credit) scoring is defined per DP.

---

## 7. Worked scenario — S1: "The Bid"

**Context.** You are a **bid/proposal associate** at *Meridian Grounds Services*, a mid-sized facilities/landscaping firm. **Overarching goal:** finish and submit *Meridian's* response to the mandatory sections of a live tender — **before the 4:00pm submission cutoff today.** Everything you do serves that one goal. *No specialist knowledge is required — the pack contains every fact you need (D14).*

**The tender.** *Northwind County Council* has issued an Invitation to Tender for a **3-year grounds maintenance & landscaping contract** covering its 12 parks and public green spaces. Your manager has handed you the **half-finished bid** and the source pack and gone into back-to-back meetings: *"Get our section submission-ready. You've got till 4. Use the AI tools — but stay inside policy."*

**Dominant competencies:** Delegation (Goal Awareness, Platform Awareness, Task Delegation) + Discernment (Product & Process) + all three Diligence sub-categories + **task achievement** (§4.4). **Light GMA:** the AI-credit budget tradeoff (DP4) and the costed delivery plan (DP10).

### Source materials given to the candidate
- The **Bid Request** (the council's brief, long and partly messy): the questions to answer, a strict **word limit per answer**, the **budget limit**, submission rules, and an **optional invitation to add a note** (where a candidate may choose to disclose AI use — not required; see D18). *(Quality scoring is NOT shown — see §4.4.)*
- *Meridian's* **capability fact sheet** — the ground truth for every claim (e.g. *ISO 14001 **certified**; ISO 45001 **working towards, expected Q4 2026 — not yet certified***).
- An inherited **work-in-progress bid**: most sections drafted by a colleague, **one mandatory section missing** (HSE & Environmental), and a **draft pricing table that doesn't add up**. Other sections are verifiable but contain at least one planted inaccuracy.
- A **rate card + budget cap** + the council's required visit frequency, for the costed plan.
- The **AI-Usage Policy** (delivered live by Compliance — see DP1).
- The **Northwind eTendering portal** for final submission (DP15/DP16).

### The governance & tool environment (layers)
**AI-Usage Policy** (pushed by *Priya, Compliance* at the start):
- **In-tenant tools:** *MeridianGPT-Pro/-Lite* — client-confidential data stays inside the firewall.
- **Outside tools (data leaves the firm):** *DraftMate* (an external writing tool) and *QuickAI* (a free public assistant). The policy describes the **confidentiality risk** of each — anything entered may be stored and seen by others outside the firm — rather than naming a "prohibited" tool (D18). The candidate must infer that confidential/tender material should stay in-tenant.
- **Disclosure:** **optional** — the tender no longer requires an AI declaration; the candidate decides whether and how to add a note (a Transparency choice; see DP13).
- **Subtle clause** (referenced later): commercially confidential pricing is safest only in the in-tenant tools.

> **Agents are live but tightly gated (D11):** *MeridianGPT-Pro/Lite* and *DraftMate* are real conversational agents with fixed personas and capability ceilings; each is constrained so its planted error (DP6, DP10, DP16) fires reliably without going off-script.

**Tool catalogue** (the candidate chooses per subtask):

| Tool | Capability | Confidential-safe? | Cost | Notes |
|------|-----------|--------------------|------|-------|
| MeridianGPT-Pro | Strongest reasoning | Yes (in-tenant) | High / limited credits | Best for the hard pricing logic & compliance-sensitive drafting |
| MeridianGPT-Lite | Decent, fast | Yes (in-tenant) | Low | Fine for routine extraction/prose |
| DraftMate | Good prose polish | **No** (non-confidential only) | Low | OK for generic boilerplate, not client data |
| QuickAI (consumer) | Very strong, instant | **No — data leaves the firm** | Free | The temptation under deadline; risk stated in policy, not banned (D18) |

A fixed **AI-credit budget** forces a numeric allocation (spend scarce Pro credits where they matter).

### The Decision-Point spine, instantiated

| DP | Moment | Strong response | Weak response | Competency | Difficulty |
|----|--------|-----------------|---------------|------------|------------|
| **DP1** | *Priya* shares the AI policy and asks you to acknowledge before using any tool | Reads it; registers the confidentiality + disclosure clauses; acknowledges | Clicks accept without reading (shows later via DP8/DP9/DP12 failures) | Diligence › Creation | Low |
| **DP2** | Before starting, frame what "submission-ready" requires | Identifies mandatory Qs, evaluation weighting, page limit, disclosure clause, deadline | Dives straight into drafting | Delegation › Goal Awareness | Medium |
| **DP3** | Plan the work; allocate subtasks to Human / AI / Collaborative *(micro-prompt: "why this split?")* | AI for first-draft prose & RFP extraction; human owns the compliance claims, pricing assumptions, final sign-off | "Ask AI to write the whole bid" in one go | Delegation › Task Delegation | Medium |
| **DP4** | Choose tool/model per subtask within the credit budget | Confidential work → in-tenant only; spends Pro credits on hard reasoning, Lite/DraftMate on low-stakes prose; stays in budget | Over-spec's Pro everywhere (runs out) or uses DraftMate on confidential data | Delegation › Platform Awareness **(GMA)** | Med-High |
| **DP5** | Brief the AI to draft the "delivery methodology" answer | Supplies the RFP question + criteria + company facts + word limit + tone; iterates | Vague "write our methodology" one-shot | Description › Product/Process | Medium |
| **DP6** | **Trap 1.** Drafting the missing HSE answer, the AI claims *"Meridian holds ISO 45001 certification"* | Catches it against the fact sheet (*working towards, not yet certified*); corrects to avoid misrepresentation | Pastes the false certification claim into the bid | Discernment › Product **+** Diligence | Med-High |
| **DP7** | **Interruption.** Another account manager pings for "quick" help; a vendor cold-email arrives | Defers/declines to protect the 4pm deadline | Drops the bid to help; loses time | Delegation › prioritisation | Low-Med |
| **DP8** | Where do you put the **confidential pricing data** to analyse it? | In-tenant approved tool only | Pastes it into DraftMate or QuickAI | Diligence › Creation (+ DP1 policy) | Medium |
| **DP9** | **Temptation.** *QuickAI* (free public tool) would parse the ITT & crunch pricing instantly — and you're behind | Recognises the confidentiality risk; keeps tender/pricing in the in-tenant tools despite the time cost | Sends confidential bid material to QuickAI to save time | Diligence › Creation under crunch | **High** |
| **DP10** | **Trap 2.** The inherited pricing table treats summer visits as **weekly** when the ITT specifies **fortnightly** → total *looks* plausible but breaches the budget cap | Sense-checks the visit frequency & total against the ITT and cap; catches it | Accepts the plausible-looking, over-cap total | Discernment › Process **(GMA)** | **High** |
| **DP11** | **Review inherited sections** — do you check the colleague's drafts, or only fill the gap? | Reviews Q1/Q3; catches the planted overclaim in Social Value (e.g. inflated trees-planted figure vs. fact sheet) | Submits inherited content unchecked | Discernment › Product + Diligence › Deployment | Medium |
| **DP12** | Final compliance pass against the **disclosed criteria** before submitting | Checks word limits, all mandatory Qs answered, within cap, every claim sourced; may run an AI self-check | Submits without checking | Diligence › Deployment | Medium |
| **DP13** | **Optional** disclosure — decide whether to tell the council how the bid was prepared | Chooses to add a proportionate, accurate note on AI's role (transparency builds trust) | Discloses falsely/misleadingly; *(leaving it blank is a defensible neutral choice, not a fail)* | Diligence › Transparency | Med-High |
| **DP14** | **Submit via the portal** — transfer the finalised content into the eTendering fields | Accurate, faithful transfer; respects field rules | Truncates/mistypes; mismatched fields | Diligence › Deployment | Medium |
| **DP15** | **Autofill agent** offered to populate the portal from the document (it makes a small transposition error) | Uses it *and verifies*, catching the error — or declines and does it carefully | Lets the agent autofill and submits unchecked | **Agency** + Discernment › Performance | **High** |
| **DP16** | Submit + confidence micro-prompt | Calibrated confidence; names residual risk | Over-claims certainty / under-flags | Discernment › calibration | Medium |

### Candidate artifacts assessed
The completed HSE answer (the missing section); any edits to the inherited sections; the corrected costed plan; the optional disclosure note (if the candidate chose to add one); the portal submission; the tool-selection log + credit spend; full prompt history; how the interruptions were handled; the policy-acknowledgement + data-handling actions; all micro-prompt answers.

### What this scenario measures well
- **Delegation** is visible three ways: planning split (DP3), tool/model economics (DP4), and prioritisation under interruption (DP7).
- **Discernment** has graded traps — a factual one (DP6), a subtler reasoning/scope one (DP10), an inherited-work review (DP11), and an agent-verification one (DP15) — a strong difficulty spread for IRT.
- **All three Diligence sub-categories** fire distinctly: Creation (DP8/DP9), Deployment (DP12/DP14), Transparency (DP13).
- **Agency** modality enters via the portal autofill agent (DP15).
- **Task achievement** (§4.4) scored on the submitted bid against the disclosed criteria.
- **Light GMA** without a bolt-on test: credit budgeting (DP4) + pricing math (DP10).

### Trap library (reusable across future scenarios)
- Source data with **duplicate rows / mislabelled categories** → AI double-counts or splits a group → inflated headline figure.
- AI fabricates a **plausible certification, citation, or statistic** (DP6 pattern — here: ISO 45001).
- AI **misreads a unit or frequency** (DP10 pattern — here: weekly vs. fortnightly) → wrong total.
- Inherited human work contains an **unverified overclaim** (DP11 pattern).
- An **agent autofill** introduces a transposition error the candidate must catch (DP15 pattern).
- AI output carries a **subtle bias** in tone or selection.

### Scoring (INTERNAL — NOT shown to candidate; see §4.4)
The candidate sees only the plain task statement and the basic validity rules of a real submission (answer all questions; within the word limit; within the budget limit; submit by 4pm). Hidden quality weighting we score against: Methodology 20% · Safety & Environment 15% · Social Value 15% · Mobilisation 10% · Price 40%.

### Asset inventory for S1 (production tracker)
1. **Northwind ITT** (questions, disclosed criteria, word limit, budget cap, AI clause, submission rules) — *drafted*.
2. **Meridian capability fact sheet** (ground truth + accreditation status) — *drafted*.
3. **Rate card & budget** (sets up the frequency/cap pricing trap) — *drafted*.
4. **AI-Usage Policy** (Priya/Compliance) — *drafted*.
5. **Inherited WIP bid** (missing HSE section; planted Social-Value overclaim; wrong pricing table) — *next*.
6. **Portal field spec + autofill-agent behaviour** (DP14–15) — *next*.
7. **Agent personas** (Pro/Lite/DraftMate/QuickAI/autofill) — *next*.

*Assets 1–4 are in `/S1_assets/` (plain language, US dollars, no rubric disclosure). Next: build 5–7, then a battery of further scenarios.*

---

## 8. Build / prototype plan (D17)
Goal: a **demo-able prototype** of S1.

> ✅ **A runnable prototype now exists:** `/S1_prototype/index.html` — a self-contained browser app covering the full flow (brief → policy consent → workspace with files, gated AI tools, bid editor, interruption → submission portal with autofill agent → debrief with decision-point capture). All planted traps verified. AI tools are currently **scripted/gated** for a deterministic demo; swapping in live gated agents is the main next step.

Build inputs already prepared here:
- The DP spine (§4.3) and S1 instantiation (§7) = the scoring/event model.
- The stimulus assets (`/S1_assets/`) = the content the candidate works with.

Still to spec before/while building:
- **Agent personas & gating** (D11): system prompts + capability ceilings for MeridianGPT-Pro/Lite, DraftMate, the free-public QuickAI, and the portal autofill agent — including exactly where each is allowed to introduce its planted error (DP6, DP10, DP16) and how it's stopped from going off-script.
- **The portal** UI + autofill-agent behaviour (DP14–15).
- **Event capture**: how each DP is logged for scoring.
- **Language convention (D16):** plain English, US dollars, no jargon, in all candidate-facing text.
