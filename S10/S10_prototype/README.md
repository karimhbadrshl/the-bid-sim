# S10 — "The Read" (analyst starter prototype)

**Domain:** Research / customer insight · **Pattern:** use AI to *unearth* → **produce a themes-and-actions synthesis**.

A **starter** prototype (premise + flow only; scripted AI; write-up captured, feedback illustrative). Open `index.html` in any browser.

## Premise
A customer-insight analyst must turn a batch of open-text survey comments into a client-ready **themes-and-actions** summary, using the AI to cluster them — weighted by how often issues actually come up.

## The AI + the planted flaw
The AI **over-weights the single furious comment** (a calendar-sync rant) as the "top issue" (salience bias), **merges distinct issues** (onboarding + pricing → "general dissatisfaction"), and **under-counts the real dominant theme**: reporting/export (5 of 12). Asking for counts, or whether it is over-weighting/merging, surfaces the accurate picture.

## The deliverable
Weighted themes + recommended actions. The debrief reveals the true frequency picture and the AI's biases, and gives an indicative read: did the write-up weight by frequency, keep issues distinct, and avoid crowning the loud outlier?

## This is the "analyst" engine
Same engine as `S7/S7_prototype/` — only the `SCENARIO` config differs.
