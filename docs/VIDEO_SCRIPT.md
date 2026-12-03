# Video script: the two-minute board briefing

> **Simulated.** The hotel group, its people and its budgets are simulated, and all data is synthetic. Independent portfolio project, Stage 13. Tags as in the other documents: `{Cnn}` measured or stated in an earlier stage ([evidence register](generated/evidence-register.md)) · `{P}` projection · `{M}` output of the [cost model](generated/cost-model.md).

## The video

- **What it is:** a board briefing, 1:58, AI-narrated. It covers the decision asked of the executive committee, the three measured results it rests on, the operating model, the first 90 days and the year-one budget.
- **Where:** on the [case study](https://vamsialla.com/projects/ai-strategy.html#demo), with a captions track and the full narration as a transcript. The site hosts the MP4; this repository keeps only this script.
- **How it was made:** Playwright scrolled the case study (a local preview of the published version) while a local AI voice (Kokoro `af_heart`) read the narration below. The captions are the narration, timed to the voice. No model was called.
- **Label:** "AI-narrated" on the title card, in a corner label throughout, in the heading and under the button. My own voice will replace it when I record one.

## Shot list

Times are from the start of the video; a 3-second title card comes first.

| Time | On screen | Step |
|---|---|---|
| 0:03 | Top of the case study: title, dates, lede | intro |
| 0:14 | Section 04, the decision paragraph outlined | decision |
| 0:27 | The evidence table, row 1 (fix the tools first) outlined | tools |
| 0:43 | Row 3 (no model change outside the gate) | gate |
| 1:05 | Row 5 (stop self-hosting) | selfhost |
| 1:12 | The operating-model diagram, hub and spokes | opmodel |
| 1:26 | The first 90 days table | days |
| 1:38 | The budget table, total row outlined | budget |
| 1:48 | Limitations, then back to the top | close |

## Narration (used in the video)

`/` marks a pause; numbers are spelled out the way they are spoken.

| Step | Narration |
|---|---|
| intro | This is a board briefing on a hotel group's AI programme. / The group is simulated, and the data's made up. / Every number is checked against its source. |
| decision | The decision: / one year, a team growing from three to six, / three staff assistants taken from simulated cases to real ones, / and one platform for every model call. |
| tools | It rests on three measured results. / First, on eighty held-out cases: forty-one right with the old tool, / seventy-one with better tools and no AI, / seventy-eight with AI. / Most of the gain came from the tools. |
| gate | Second, our gate rejected a model at about an eighth of the cost. / Accuracy was level, / but it scored eighty-seven of ninety on injection, and eighty-three of eighty-four on safety, / against hundred percent marks. / Today's model misses them too, / so we add guardrails, not a lower mark. |
| selfhost | Third, self-hosting drafted seventeen of twenty, against a ninety percent rule. / So we stop it. |
| opmodel | The operating model is hub and spoke. / A platform team owns the gateway, the evaluation harness and the model gate. / Engineers embedded in loyalty and guest services own the use cases. |
| days | The first ninety days: / stop what the evidence rules out, / put the controls in and measure a baseline, / then one real pilot, and an honest scorecard. |
| budget | Year one is a projection: about a million dollars at two properties, / and the models are ninety-eight dollars of it. / The team is the budget. |
| close | Every result here came from synthetic cases I wrote, / so the first real number comes from the pilot. / The documents and checks are on GitHub. |

## Where each spoken number comes from

| Spoken | Source |
|---|---|
| Better tools and AI on 80 held-out cases: 41, 71 and 78 right out of 80 | {C11} |
| A model at about an eighth of the cost, from measured tokens, although it used 43% more input tokens | {C63} |
| Level accuracy: 957 of 990 against 959 of 990 | {C50} |
| Injection: 87 of 90, against a 100% mark | {C51} |
| Safety: 83 of 84, against a 100% mark | {C54} |
| Today's model misses the same marks | {C65} |
| Self-hosting: 17 of 20 drafts against a 90% rule | {C35} |
| Year one at two properties: $1,008,098, of which models and evaluation $98.00 | {M} |
| A team growing from three to six people; the first 90 days | The plan in [11](11-first-90-days.md) and [12](12-board-pack.md), simulated; nothing measured |
