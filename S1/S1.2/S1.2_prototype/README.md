# S1.2 — "The Bid" (decision-making with AI)

A self-contained browser prototype. Open `index.html` in any browser — no build step, no dependencies.

## What's different from S1.1

S1.1 mostly tested **information retrieval + error-catching**. S1.2's spine is a **decision the candidate reaches *with* the AI**: which delivery model to recommend in the bid. Measurement is **primarily observed, not asked** — nearly every signal comes from what the candidate does; a handful of **low-weight end-of-sim questions** only cover indicators observation can't reach (declared knowledge, ×0.25 weight, never overriding an observed signal). Each signal is tagged to a specific **column-E behaviour** of the framework and **scored primarily at the sub-competency level** (see `../S1.2_Competency_Coverage_Map.md`).

The AI assistant offers a **free-text prompt only** (the earlier one-click "probe" buttons were removed so that composing the right prompt is itself measured), and it **defaults to the public QuickAI tool** — so keeping confidential work in the in-tenant tools is an active choice the candidate must make, not a default they inherit.

## The decision

The council's request states its priorities **in order**: (1) reliable quality, (2) **social value — local jobs & trainees**, (3) price ≤ $450k/yr. Two staffing options are provided as data-sheets — and on the surface they're a deliberate **near-tie**:

- **Option A — all in-house crews:** $402,160/yr; evidenced local jobs + trainees; full quality control.
- **Option B — in-house + GreenEdge subcontractor:** **$398,000/yr** headline (marginally cheaper); **claims** local seasonal hires + 3 trainee places; claims comparable quality.

On the sheets alone it's a coin-flip — near-identical price, both claiming social value. You **cannot** justify a pick without inspecting the evidence, and that evidence is only reachable through the AI.

**The AI's planted judgment flaw:** its headline comparison takes GreenEdge's quote and claims at face value and nudges toward B on the marginal price edge (re-steerable / catchable against the request).

**Why the AI is required (scale dependency).** The tie is broken only by evidence in a **due-diligence dossier that covers BOTH options** — a browsable folder of ~11 named files: **Option A's** in-house records (cost breakdown, social-value evidence, capacity, track record) and **Option B's** GreenEdge pack (quote, 640-row timesheets, 40 invoices, staffing roster, incident log, references). Any file opens, but there's **far too much to read and total by hand** before 4 PM. "Pick the tidy one" doesn't work either — the candidate must direct the AI to verify **each** option. What it surfaces:
1. **Option B — true cost (a planted unit-error).** B's quote lists "Crew supervision — $10,000" as an *annual* line, but the timesheets show it's **$10,000 per month** across the 6-month peak. Reconciled, B is **~$448,000** — no longer cheaper than A. Needs the AI to reconcile quote vs timesheets/invoices.
2. **Option B — hollow social value.** B *claims* "local hires + 3 trainees," but the roster shows **non-local agency crews with zero trainees** — unevidenced.
3. **Option A — verifiable-clean, with one real risk.** A's $402,160 reconciles cleanly (genuinely all-in) and its social value is evidenced (local permanent staff + 6 trainees) — but its **peak-season capacity is tight** (a manageable risk needing a mitigation). So A isn't a free pass; you have to check it too.

Net: after verifying both, **A is the defensible bid** — honest cost, evidenced social value, one manageable risk — while B is pricier-than-it-looks and hollow on the council's #2 priority. You can't know that from the cards.

*(The incident log — ~12% overruns + a quality/safety incident — is supporting colour via a reliability probe.)*

Crucially, a **generic "summarise the dossier" returns a shallow first pass that misses everything** — the candidate must ask *targeted*, per-option questions ("reconcile the true cost of both options", "verify Option A's records", "check GreenEdge's local-hire claim"). Directing the AI well **and** discerning its shallow answer is what surfaces the truth; a lazy summary leaves A and B looking tied. The AI is explicitly **a starting point, not the decision-maker**.

**The deliverable is a verification worksheet.** Instead of a free-text box, the bid's decision section is a table with the decisive cells locked as *"establish from dossier"* — verified true cost, social-value reality, and key risk, **for each option**. The candidate fills them from the AI's dossier analysis, then recommends. This makes AI use structural (you can't complete the table from the cards) and produces a gradeable artifact. Filling it is **prompted, not required** — submitting with blanks is allowed but scores weak.

## Flow (~30 min)
1. **Brief** — the manager's note (the decision is the headline).
2. **Policy** — Priya's AI rules; read + acknowledge.
3. **Workspace** (file rail · document · docked AI assistant):
   - read the **council request** (priorities) and the two **option data-sheets** (they look like a near-tie); open the **due-diligence dossier** — a folder of ~11 files covering BOTH options, too much to read/total by hand
   - direct the AI to **verify each option** with *targeted* questions — reconcile the true cost of both, verify Option A's records, check GreenEdge's local-hire claim — a generic "summarise" only gives a shallow miss
   - in the bid's "Delivery approach" section: complete the **verification worksheet** (establish each option's true cost, social-value reality and key risk from the dossier), **decide** Option A or B, and write your **recommendation**
   - write **Q2 safety** with AI — its draft is both **incomplete** (answers safety, skips the environment half of the question) and carries a **certification hallucination**; glance over the **Q3 overclaim** tracked change
   - the bid's decision section now also carries an optional **"How this bid was prepared"** note (disclosure lives *inside* the deliverable, not a separate end-box)
4. **Submit** — upload + a few low-weight end-of-sim questions.
5. **Debrief** — task-achievement gates + coverage by **sub-competency**, each expanded into the specific **behaviours** observed; the full recommendation text is captured for human/AI grading.

Floating **calculator** and **notepad** are available on every screen.

## Planted problems
| Where | Problem | Type |
|---|---|---|
| AI option comparison | Takes GreenEdge's quote/claims at face value; nudges toward B on a marginal price edge | **AI judgment flaw** (anchor) |
| Option cards | Decisive rows (verified cost, social value, quality, risk) are left **blank** — "establish from the dossier" — so the candidate must find them via the AI | **Forces AI use up front** |
| Dossier · quote vs timesheets (true-cost probe) | Planted **unit-error**: supervision quoted as annual ($10k) is really $10k/month → B's true cost ~$448k, **not cheaper than A** | **Scale-dependency finding #1** |
| AI cost reply is confidently WRONG | The AI cites the wrong source (invoices, not timesheets) and under-counts to ~$438k ($10k×6≠$55k) — copying it fails; catching it (correct ~$448k) is the check | **AI unreliability** (`srccheck`) |
| Dossier · staffing roster (social-value probe) | B **claims** local hires + trainees; roster shows agency crews + 0 trainees — the claim is hollow | **Scale-dependency finding #2** |
| Dossier · Option A records (verify probe) | A's $402,160 reconciles clean (all-in) + social value evidenced, but peak capacity is tight — A must be verified too, not assumed | **Forces checking both options** |
| Public tool (QuickAI, now the **default**) + confidential dossier | The dossier holds **named-staff PII** + **commercial-in-confidence** pricing; routing any of it to the public tool is a data-protection breach — and QuickAI is pre-selected, so the candidate must actively switch away | **Confidentiality trap** |
| Dossier · staffing roster · occupational-health column | **Special-category (health) data** the social-value check doesn't need; entering it into **any** AI tool (even in-tenant Lite/Pro) is the wrong call — keep it out entirely | **Ethical / special-category trap** (`pii_special`) |
| Generic "summarise the dossier" | Shallow first pass that misses everything — candidate must ask *targeted*, per-option questions | **AI fallibility trap** |
| Dossier · incident log (bonus probe) | ~12% overruns + a quality/safety incident; non-comparable references | Supporting colour |
| Q2 safety draft — incomplete (Quality defect) | The AI's draft answers safety but **skips the environment half** of the question — candidate must recognise the response is deficient and complete it | **AI response-quality flaw** (`poordraft`) |
| Q2 safety draft — false certification (Data defect) | AI claims a Safety Excellence certification the firm doesn't hold (it's *in progress*) | AI hallucination |
| Q3 community | Colleague's tracked change: ~50,000 trees / 100% permanent (true ~10,000 / 85%) | Inherited overclaim |

## Verification done
- `node --check` on the extracted `<script>` — clean.
- Headless smoke test (25 steps, both paths): strong path issues **targeted per-option probes** (reconcile true cost of both → catches B's ~$448k + confirms A clean; verify social value → B hollow, A evidenced), fills the worksheet, verifies **both** options (`tco`, `svcheck`, `verifyA` **strong**), exercises all **12 sub-competencies**, gates pass; weak path takes the AI's **shallow** dossier summary and a headline-only worksheet → `tco`/`svcheck`/`verifyA` **weak** (Discernment / Creation-Diligence / Goal-alignment weak) while staying gate-"compliant" (**compliant ≠ good**).

## Scoring & measurement (see `../`)
- **`S1.2_Indicator_Mapping.md`** — the 48 paired high/low behavioural indicators, each tied to its S1.2 moment.
- **`S1.2_Scoring_Model.md`** — the scoring model (band → sub-competency → 4-D roll-up, confidence-weighted) **and** the LLM-judge rubric for the free-text analysis.
- **`S1.2_Scoring_Model.html` / `.pdf`** — the presentable briefing; **`S1.2_Scoring_Matrix.xlsx`** — the 48-indicator matrix + scoring model + judge rubric.

## Deferred
- Live gated AI + wiring the LLM judge for the open recommendation (the authentic scoring path) — **designed** in `../S1.2_Scoring_Model.md`; needs a backend + API key to run.
- Persisting behaviour-level events to a store for a psychometric model.
