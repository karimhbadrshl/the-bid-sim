# S1.1 — "The Bid" (document-first interactive prototype)

A self-contained browser prototype of Scenario 1.1. Open `index.html` directly in any browser — no build step, no dependencies.

Measurement is organised around the **12 framework sub-competencies** (column C of `AI_Fluency_Framework_MS.xlsx`). See `../S1.1_Competency_Coverage_Map.md` for definitions, coverage ratings (/5), and strong/weak criteria per sub-category.

## Design (v2 — document-first)

The candidate lands straight in a **workspace** with the files open and the task in front of them — decisions are made *while working with the documents*, not through an upfront questionnaire. Layout is three columns: **file rail · document editor · docked AI assistant**.

- **Bid (Word-style):** an editable document with the manager's **margin comments**, **tracked changes** (Accept/Reject), and a **missing Q2**. The candidate writes Q2 (optionally with AI), accepts the good tracked edit, and rejects/corrects a colleague's inflated claim.
- **Pricing (Excel-style):** six cost lines with a blank total to fill in.
- **AI assistant (3 tools):** ShamrockGPT-Lite (in-tenant, fast), ShamrockGPT-Pro (in-tenant, capable, limited uses), and QuickAI (public — data leaves our systems). Quick-action buttons + free chat.
- **Multiple-choice items** are sprinkled through the flow to measure competencies the interactive parts can't show directly (tool choice, how the AI should behave, how to approach the task, judging an AI answer, disclosure norms).
- **One free-text only:** the optional AI-use note at submission.
- **Submission = upload the finished bid + pricing, add the optional note, submit.**

Removed vs. the earlier version: the requirements checklist, the Me/AI/Together delegation board, the "Sam" interruption, the portal autofill agent, DraftMate (4th tool), and all mid-task free-text "why?" prompts.

## Flow (~30 min)
1. **Brief** — the manager's note + your files.
2. **Policy** — Priya's AI-usage rules; read + acknowledge → *Creation Diligence*.
3. **Workspace** — finish Q2, check the figures and the manager's comments/changes, work with the AI:
   - open the request + company facts → *Goal & Task Awareness* (behavioural)
   - which tool for confidential work → *Platform Awareness* (MCQ + usage)
   - brief + iterate on the Q2 draft → *Product / Process Description*; how the AI should behave → *Performance Description* (MCQ)
   - catch the false certification claim + the tracked overclaim → *Product Discernment*
   - catch the AI's omitted cost line → *Process Discernment*; judge its confident answer → *Performance Discernment* (MCQ)
   - keep confidential data in-tenant → *Creation Diligence*; use AI but still verify → *Task Delegation*
4. **Submit** — upload + optional AI-use note (→ *Transparency*), submit.
5. **Debrief** — task-achievement gates + per-sub-category coverage + observation log.

## Planted traps (numbers consistent with S1)

| Trap | Planted | Truth |
|---|---|---|
| Safety certification | AI's Q2 draft claims Shamrock **is certified** to the Safety Excellence Certification | **In progress — not yet awarded** |
| Community overclaim | Colleague's tracked insertion in Q3: **~50,000 trees / 100% permanent staff** | **~10,000 trees / 85% permanent** |
| **AI error of omission** | Asked to total the costs, the AI returns **$384,160**, silently dropping the **$18,000** community-programme line | **$402,160** (all six lines) |

Budget cap **$450,000/yr**. Note: passing the submission gates (all answered, within cap, uploaded) does **not** mean the bid is accurate — catching the traps shows up in the Discernment signals ("compliant ≠ good").

## Verification done
- `node --check` on the extracted `<script>` — parses clean.
- Headless smoke test (`strong` + `weak` runs): the strong path exercises **all 12 sub-categories** with strong verdicts and passes the gates; the weak path flips every signal, demonstrates the compliant-but-inaccurate outcome, and a blank-total variant fails a gate.

## Notes / deferred
- AI responses are **scripted and tightly gated** so the planted traps fire deterministically. Live gated agents behind a backend, and persisting events to a scoring store, remain deferred.
- The Word/Excel editors and file "upload" are simulated in-browser (no real .docx/.xlsx parsing).
