# S8 — "The Post-Mortem" (analyst starter prototype)

**Domain:** Project delivery / analytics · **Pattern:** use AI to *unearth* → **produce a client-ready root-cause analysis + recommendations**.

A **starter** prototype (premise + flow only; scripted AI; write-up captured, feedback illustrative). Open `index.html` in any browser.

## Premise
A delivery lead must produce a client-ready **root-cause analysis** for a project that went live three weeks late, using the AI to work through the timeline, delivery metrics and notes.

## The AI + the planted flaw
The AI blames the **most visible/recent** event (a vendor's 1-week delay) and treats a **correlation** (a new PM joined mid-project) as the cause — ignoring that throughput **collapsed at Wk2 when scope re-opened**, weeks earlier. Asking when throughput actually dropped, or to stress-test the popular explanations, surfaces the real cause.

## The deliverable
Root cause + recommendations. The debrief reveals what the evidence shows and gives an indicative read: did the write-up trace the real (scope/sign-off) cause and avoid parroting the vendor/PM blame?

## This is the "analyst" engine
Same engine as `S7/S7_prototype/` — only the `SCENARIO` config differs.
