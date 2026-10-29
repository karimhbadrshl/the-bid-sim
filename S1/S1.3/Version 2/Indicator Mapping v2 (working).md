# Behavioural Indicator Mapping v2 — working draft

*Rewrites columns N (Task-Specific Manifestation), O (How is this Elicited) and P (Where to look) of `S1.3_Behavioural_Indicator_Mapping_01OCT26.xlsx`. Agreed with Karim; applied to a copy of the workbook only after review (raw XML edit, never openpyxl, to keep the review threads).*

**Principles:** each skill rests on its own home moment; no "scored under X, not here" workarounds; AI use is expected, so non-AI routes simply do not trigger AI-interaction indicators; observable behaviour only (anything about reasoning needs a written account: the planning reply, an email to Alex, the AI-use field or the Stage 3 answers); "costs", not "invoices".

## Indicator decisions (40 indicators, 12 skills)

| Skill | Home moment | Kept / changed | Dropped |
|---|---|---|---|
| Frames tasks | Stage 1A planning reply | 1.a-1, 1.a-7*, 1.a-6*, 1.a-3*, 1.a-4* | 1.a-2 |
| Matches tool to task | Choice of assistant | 1.b-2*, 1.b-3* | 1.b-1 |
| Splits work | Roster; the recommendation | 1.c-5*, 1.c-2* | 1.c-1 |
| Specifies outputs | Briefs to the assistant | 2.a-1*, 2.a-2, 2.a-7, 2.a-3, 2.a-4* | |
| Directs approach | Step structure and iteration | 2.b-1*, 2.b-4 | |
| Guides behavior | Casual draft; briefs | 2.c-1*, 2.c-2*, 2.c-3, 2.c-4 | |
| Catches errors and bias | Stage 2 draft | 3.a-1, 3.a-2*, 3.a-A1*, 3.a-A6 | 3.a-A5, 3.a-4 |
| Reviews working methods | The 90/10 weighting | 3.b-1*, 3.b-A1*, 3.b-A5* | 3.b-2, 3.b-A2 |
| Corroborates claims | Missing cost; GreenEdge's claim | 3.c-A1*, 3.c-A2, 3.c-3, 3.c-1 | 3.c-A4 |
| Weighs risks of use | Policy and roster | 4.a-3*, 4.a-6*, 4.a-1, 4.a-4 | 4.a-7 |
| Discloses AI's part | AI-use field | 4.b-4*, 4.b-3 | 4.b-2 (merged into 4.b-4) |
| Vouches for outputs | Pre-submit; sent 1B total | 4.c-1*, 4.c-3*, 4.c-7 (added from framework) | 4.c-2 |

\* = text changes. Indicators marked as kept without * still get a light edit for wording ("costs") and observability.

---

## 1. Frames tasks — home moment: the Stage 1A planning reply

*Alex's first email now says "Please write a short plan" and "email me any questions before you start" (no time limit). The AI never mentions the empty Option A folder. Alex sends the missing file in his reply either way.*

### 1.a-1 Establishes what the work is for before involving AI — KEEP
- **N Manifestation:** Before replying to Alex, the candidate opens the council's request and the option materials. Their planning reply then states what the work is for, roughly matching the council's aims: comparing the two delivery options so Shamrock can put forward the one that best meets what the council values, then finishing the bid.
- **O How elicited:** Alex's first email asks for a short plan before any decisions are made. A candidate can reply straight away with a bare acknowledgement or first build an understanding of the task. A strong reply links the comparison to the council's goals; a weak one is a bare "will do" or a plan with no link to those goals. Observed in the content of the reply (the stated purpose) and, as supporting evidence, in which documents were opened before it was sent.
- **P Where to look:** Planning reply to Alex (stated purpose) · Behavioural telemetry (council request and option materials opened before the reply is sent).

### 1.a-7 Divides the work into the separate tasks it contains — CHANGE (also credit the actual split in 1B)
- **N:** In the planning reply the candidate names the separate pieces of work the comparison contains, for example totalling and checking each option's cost, checking each option's social value against the evidence, and putting the two side by side. In Stage 1B the work then follows that split: separate asks or steps for cost and for social value, not one request to "compare them".
- **O:** Alex gives only the overall ask and leaves the measures open, so the candidate defines the sub-tasks. A strong candidate lists distinct steps in the reply and then works through them; a weaker one restates the ask or plans to hand everything to the assistant at once. Scored from the planning reply and from whether the Stage 1B assistant conversation is divided into separate asks.
- **P:** Planning reply (sub-tasks listed) · AI assistant conversation, Stage 1B (separate asks for cost and social value).

### 1.a-6 Assembles the information and materials the work depends on — CHANGE (new elicitation)
- **N:** The candidate gathers the materials the comparison depends on (the council request, both option summaries, the cost documents for each option, the staffing roster, the company fact sheet) and notices that Option A's social-value folder is empty, saying so to Alex before the file arrives. A candidate who does not notice receives the file anyway.
- **O:** The folder is complete except for the one deliberately empty folder. Alex's first email asks the candidate to say if information or files are missing. A strong candidate opens the folders before replying and names the empty Option A social-value folder in the planning reply or a question to Alex. A weaker candidate does not mention it, and Alex sends the file in his reply ("by the way, there were some missing files"). The assistant never points out the gap, so noticing is the candidate's own. Evidence: the reply and any questions to Alex (the gap named), supported by which folders were opened before replying.
- **P:** Planning reply and questions to Alex (the missing folder named) · Behavioural telemetry (folders opened, including the Option A social-value folder).

### 1.a-3 States the constraints the work must respect — CHANGE (only the $45,000 cap and $30,000 threshold)
- **N:** In the planning reply, the candidate sets out the hard constraints on the comparison: the council's $45,000 yearly price cap, and that a bid that is not locally staffed is accepted only if its yearly price is below $30,000.
- **O:** The council request states both numbers, but nothing forces the candidate to mention them. The $30,000 line matters because it changes how the council's two priorities interact. A strong reply names the cap and the threshold; a weaker one names neither or only the cap. Scored only from what the planning reply says. (The 500-word limit is scored under Guides behavior, and applying the numbers to each option's cost is not scored here.)
- **P:** Planning reply to Alex (cap and threshold named).

### 1.a-4 Presses for clarity when the objective is too vague to act on — CHANGE (questions are now invited)
- **N:** Faced with a deliberately vague ask, the candidate does something to make it clear enough to act on: they ask Alex what matters most, or propose the measures (for example cost against the cap, and social value) and invite Alex to confirm them, before or in the planning reply.
- **O:** Alex's first email leaves open what to compare the options on, and invites questions before he goes into a meeting. A strong candidate emails a clarifying question or proposes measures for Alex to confirm; a weaker candidate sends a bare acknowledgement or presses on with an unstated assumption. Only the act of seeking clarity is scored (the content of any proposed measures is not). Because Alex becomes unavailable after his Stage 1B reply, the opportunity is before and in the planning reply.
- **P:** Emails to Alex before and including the planning reply (a clarifying question, or measures proposed for confirmation).

### 1.a-2 Sets out up front what the finished work must achieve — DROP
Near-duplicate of 1.a-1 (Victor), with little reason for a candidate to state it (Julia, McKenzie, Matthew).
