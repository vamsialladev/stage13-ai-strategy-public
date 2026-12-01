# Case-study page draft: AI Strategy and Operating Model

> **Draft only. Not published, and nothing here has been added to the site.** Simulated engagement for a fictional hotel group; the organisation, people and budgets are simulated and the data is synthetic. Publishing is the owner's call. Tags: `{Cnn}` measured or stated in an earlier stage ([evidence register](generated/evidence-register.md)) · `{P}` projection · `{A}` assumption · `{T}` target or policy · `{M}` output of the [cost model](generated/cost-model.md). The tags are for checking this draft and come out before publishing.

## Before it can be published

1. The owner decides whether this repository becomes public. Until then there is no public link to put on a card.
2. Stages 9 to 12 are added to the stage list in the portfolio standards; today the list stops at Stage 8.
3. Every number below is re-checked on the day with `python tools/verify_numbers.py`.
4. The page is built as `projects/ai-strategy.html` in the site's case-study order, with its link preview image, then the site sync and the full audit.
5. No video exists for this stage. The page goes without one unless a script is written and recorded.

## Entry for `data/projects.json`

```json
{
  "stage": 13,
  "name": "AI Strategy and Operating Model",
  "status": "Built",
  "summary": "A one-year AI strategy for the hotel group, with every claim traced to a measured result.",
  "delivers": "An executive memo, a scored use-case portfolio, a roadmap, an operating model, governance, a budget, and a board pack. Each number is checked against its source file by a script.",
  "links": [
    { "label": "Case study", "url": "projects/ai-strategy.html" }
  ]
}
```

## Page header

**Title:** AI Strategy and Operating Model: what to build, what to stop, and how to run it

**One line:** After twelve stages of building and measuring, this stage answers the leadership questions: where AI earns its place in a hotel group, what it should not do, and what team and controls it needs.

**Label:** Simulated client engagement · synthetic data · simulated organisation and budgets · documents and small tools only

**Role line:** Vamsi Alla, Senior Software Engineer. Written as the plan a Head of AI would bring; that is the simulated role, not a title held.

## Three facts for the card

- **Every number is checked.** The documents draw on 57 registry entries from earlier stages. A script confirms each quote is still in its source file and that each tagged line uses only those numbers.
- **The strategy keeps the failures.** Self-hosting failed its quality rule twice (17 of 20 drafts, 85%, against 90%) {C35}, and the model gate rejected a cheaper model at 87 of 90 on its injection cases {C51}.
- **The budget is people, not tokens.** In the base projection, models and evaluation are $98.00 of a $1,008,098 first year. {M}

## The honest line (on the card or directly under it)

Every result behind this strategy was measured on synthetic cases written by the same person who built the systems. Nothing has run with real guests, staff or money. The first quarter of the roadmap exists to fix that.

## Page sections, in the site's case-study order

### Problem

By Stage 12 the simulated hotel group had working assistants, an evaluation harness, a gateway and a model-change gate, each with measured results. Nobody had answered the questions an executive committee asks: what do we fund, what do we refuse, who owns it, what does it cost, and how will we know?

### Approach

- Read every result, decision memo and handoff from Stages 9 to 12, and take only what a stored file supports.
- Put each number in a registry with its file path and the text around it, and write a script that fails if a document uses a number the registry does not hold.
- Write for executives: the decision first, plain language, short sections.
- Label everything else: projection, assumption, or target.

### What the strategy says

| Decision | Evidence |
|---|---|
| Run AI where a person approves the outcome | Loyalty support: 78 of 80 case success and 0 false approvals in all six runs {C02} |
| Fix the tools first | Legacy 41, non-AI 71, AI 78 right out of 80 {C11} |
| Switch on prompt caching; refuse answer caching in claims work | 26.0% lower cost per case {C01}; 0 of 910 look-alike pairs share a correct answer {C09} |
| No model change outside the gate | A cheaper model with level accuracy (957 of 990 against 959 of 990) was rejected on safety and injection {C50} |
| Templates for routine cases | $0.00056 a case against $0.00177 at the same quality {C48}; a dropped question about a colleague was fixed by a revised rule, 4/4 in a second look {C49} |
| Stop self-hosting | 17 of 20 drafts (85%) against 90%, with a repeated false approval {C35} |
| Agents read and recommend; people decide | Mock only: 17/18 wrong recoveries requested by a hostile script, 0/18 reached a person {C21} |

### Operating model

Hub and spoke: a central platform team owns the gateway, the evaluation harness and the model-change gate; AI engineers embedded with business units own the use cases. One RACI, one intake process, one model-change path reused from Stage 12.

### Governance

Seven principles, a risk appetite statement, a twelve-row risk register with owners, a control mapping to the NIST AI Risk Management Framework and ISO/IEC 42001, and an EU AI Act risk class for each of fifteen use cases. No certification is claimed, and the legal reading is a first draft for counsel.

### Budget (projection)

Measured unit costs times assumed volumes, at 2, 20 and 100 properties, with the assumptions in a file and the arithmetic in a tested script. People are the budget: at the base rate, model and evaluation spend stays near a tenth of one percent of the year-one total even at 100 properties, and a ten-times price rise takes it to $38,377 a year. {M} Fully-loaded engineer cost is a labelled assumption: salary × about 1.3.

### Trade-offs

- **Tags in the text.** Readable enough for a reviewer, awkward for a board. They come out for the final board pack; the check runs before they do.
- **Judgment scores.** The portfolio ranking uses 1-to-5 scores that are opinions. They are labelled and kept in a data file so a room can argue with them.
- **No value figure.** The strategy asks for a year on the strength of evidence quality and risk control, with no savings number, because none has been measured.

### Engineering

Standard-library Python only: a number checker, a cost model, a use-case ranker and a link checker, with tests. The checker earned its keep while the stage was being written: Stages 11 and 12 published new results several times, the check failed each time, and the documents were updated to the published figures.

### What comes next

A pilot on real cases with a baseline taken first. That is the first thing in the roadmap and the only thing that turns these projections into results.

## Links for the page

- Executive memo: [01](01-executive-strategy-memo.md)
- Use-case portfolio: [02](02-use-case-portfolio.md) and the [ranking](generated/portfolio-scores.md)
- Roadmap: [03](03-roadmap.md)
- Operating model: [04](04-operating-model.md)
- Governance: [05](05-governance-and-responsible-ai.md)
- Budget: [06](06-budget-and-finops.md) and the [cost model output](generated/cost-model.md)
- Board pack: [12](12-board-pack.md)
- Decision log: [13](13-decision-log.md)
- Evidence register: [generated/evidence-register.md](generated/evidence-register.md)

## What must not appear on the page

- "Production", "customers", "users" or "saved" as facts: this is a simulation.
- "Head of AI", "AI Engineering Manager" or "Principal" as a title held. They may appear only as the simulated role or as roles being sought.
- Any mock number without the word "mock" beside it.
- Any projection without the word "projection" beside it.
- Work authorisation, a phone number, or a city.
