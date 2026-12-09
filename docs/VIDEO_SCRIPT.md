# Video script: the board briefing

> **Simulated.** The hotel group, its people and its budgets are simulated, and all data is synthetic. Independent portfolio project, Stage 13. Tags as in the other documents: `{Cnn}` measured or stated in an earlier stage ([evidence register](generated/evidence-register.md)) · `{P}` projection · `{M}` output of the [cost model](generated/cost-model.md).

## The video

- **What it is:** a board briefing, 2:43, narrated by me (Vamsi Alla) in my own voice. It covers the decision asked of the executive committee, the three measured results it rests on, the operating model, the first 90 days and the year-one budget.
- **Where:** on the [case study](https://vamsialla.com/projects/ai-strategy.html#demo), with a captions track and the full narration as a transcript. The site hosts the MP4; this repository keeps only this script.
- **How it was made:** Playwright scrolled the case study (a local preview of the published version) through the video-kit pipeline. I recorded the narration myself from a read-aloud version of the script, in my own words. The video was then re-cut to my pacing: each scene starts with its narration and holds its last frame for as long as I speak. Two sentences were re-recorded and spliced in ("The decision rests on three measured results." and "My model gate rejected a model that cost about one-eighth as much."), and a 2.1-second hesitation after "Third," was shortened to about half a second. Captions are timed from my own words (faster-whisper, local) and checked against the recording. No paid service and no generated voice were used, and no model was called.
- **Label:** "Narrated by Vamsi Alla" on the title card and in a corner label throughout. The first version (1:58, 2026-12-03) used a local AI voice (Kokoro) and was labelled "AI-narrated"; this one replaced it on 2026-12-08.

## Shot list

Times are from the start of the video; a 3-second title card comes first.

| Time | On screen | Step |
|---|---|---|
| 0:03 | Top of the case study: title, dates, lede | intro |
| 0:16 | Section 04, the decision paragraph outlined | decision |
| 0:33 | The evidence table, row 1 (fix the tools first) outlined | tools |
| 0:58 | Row 3 (no model change outside the gate) | gate |
| 1:31 | Row 5 (stop self-hosting) | selfhost |
| 1:42 | The operating-model diagram, hub and spokes | opmodel |
| 1:58 | The first 90 days table | days |
| 2:13 | The budget table, total row outlined | budget |
| 2:26 | Limitations, then back to the top | close |

## Narration (as spoken in the video)

These are my words as recorded, the same as the captions; `/` marks a caption break.

| Step | Narration |
|---|---|
| intro | This is a board briefing on a hotel group's AI programme. / The hotel group is simulated and the data is made up. / Every number you will hear is checked against its source. |
| decision | Here's the decision I am asking for. / One year, a team that grows from three people to six. / Three staff assistants moved from simulated cases to real ones. / On one platform for every model call. |
| tools | The decision rests on three measured results. / First, I ran 80 held-out cases. / The old tool got 41 right. / Better tools with no AI got 71. / Better tools with AI got 78. / So most of the gain came from the tools. |
| gate | Second, my model gate rejected a model that cost about one-eighth as much. / Its accuracy was level, but on prompt injection, it scored 87 out of 90. / And on safety, 83 out of 84, the mark for both is 100%. / The current model misses those marks too, / so I add guardrails. / I don't lower the mark. {C51} {C54} |
| selfhost | Third, self-hosting drafted 17 out of 20. / The rule is 90%, so I stop it. {C35} |
| opmodel | The operating model is hub and spoke. / A platform team owns the gateway, the evaluation harness, and the model gate. / Engineers sit inside loyalty and guest services, and they own the use cases. |
| days | The first 90 days: stop what evidence rules out, / put the controls in, and measure a baseline, / then run one real pilot with an honest scorecard. |
| budget | Year one is a projection. / It's about a million dollars across two properties. / The models are $98 of that. / The team is the budget. {M} |
| close | Every result here came from synthetic cases I wrote, / so the first real number will come from the pilot. / The documents and the checks are on GitHub. / Thank you. |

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
