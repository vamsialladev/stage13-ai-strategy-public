# Budget and FinOps

> **Simulated.** The hotel group, its people and its budgets are simulated, and all data is synthetic. Independent portfolio project, Stage 13. Tags: `{Cnn}` measured or stated in an earlier stage ([evidence register](generated/evidence-register.md)) · `{P}` projection · `{A}` assumption · `{T}` target or policy · `{M}` output of the [cost model](generated/cost-model.md), which is always a projection unless it repeats a measured unit cost.

## The decision

**Budget for people and evaluation, cap the models, and watch unit costs.** At every size we modelled, model spend is a rounding error next to the team. So the finance controls that matter are head count, a cap on every team's model budget, and a ceiling on the cost of one unit of work.

## What is measured: the cost of one unit of work

All at list prices on Claude Haiku 5.5, on synthetic cases.

| Unit of work | Measured cost | Source |
|---|---|---|
| 1,000 staff questions, knowledge assistant | $0.18 | {C70} |
| 1,000 guest emails, guest request agent | $1.24 | {C71} |
| One loyalty case, no caching | $0.001723 | {C03} |
| One loyalty case, prompt caching on | $0.001275 | {C03} |
| One loyalty case, API for every case (Stage 11) | $0.00177 | {C32} |
| One loyalty case, templates first (Stage 11, three sealed runs) | $0.00056 | {C48} |
| One regression run of 80 held-out loyalty cases | $0.14 | {C17} |
| One model-change gate run on real models | $0.190243 | {C55} |

The caching figure is the three-run average. On Stage 9's two clean runs the fall was larger: $0.001732 to $0.001205, or 30.4% {C04}. The whole caching test cost $0.809158 of live spend against a cap of $1.55 {C08}.

Everything below this line is a projection: these unit costs times assumed volumes, plus assumed costs for people and tools. Assumptions and their reasons are in `data/assumptions.json`; the arithmetic is `tools/cost_model.py`, with tests.

## Model spend at 2, 20 and 100 properties

Assumed base volumes per property per month: 1,500 staff questions, 900 guest emails, 160 loyalty cases {A}. Loyalty volume is Stage 9's own assumption {C14}; the other two have no stored measurement.

| Properties | Knowledge assistant | Guest request agent | Loyalty support (cached) | Total a month | Tag |
|---|---|---|---|---|---|
| 2 | $0.54 | $2.23 | $0.41 | $3.18 | {M} |
| 20 | $5.40 | $22.32 | $4.08 | $31.80 | {M} |
| 100 | $27.00 | $111.60 | $20.40 | $159.00 | {M} |

A year of that, doubled for shadow traffic, retries and experiments {A}, plus $21.68 of evaluation runs {M}:

| Properties | Low volume | Base volume | High volume | Tag |
|---|---|---|---|---|
| 2 | $48.75 | $98.00 | $250.64 | {M} |
| 20 | $292.40 | $784.88 | $2,311 | {M} |
| 100 | $1,375 | $3,838 | $11,470 | {M} |

Stage 9 and Stage 11 made their own projections for loyalty support alone, and ours agree in size: $27.71 a month without caching at 100 properties in Stage 9 {C06} {P}, and $28.27 a month in Stage 11 {C39} {P}.

## Year-one programme budget

People cost is an assumption set by the owner: **fully-loaded cost = salary × about 1.3** (benefits, payroll taxes, equipment), for a senior engineer in the USA {A}.

| Scenario | Fully-loaded cost a year | Salary it implies (cost ÷ 1.3) | Tag |
|---|---|---|---|
| Low | $180,000 | $138,462 | {A} {M} |
| Base | $220,000 | $169,231 | {A} {M} |
| High | $280,000 | $215,385 | {A} {M} |

Team size in year one is 4.5 FTE-years at 2 properties (3, 4, 5, then 6 people by quarter; [08](08-team-and-talent.md)), 8 at 20 and 14 at 100 {A}. Tools are an allowance of $500, $1,500 or $4,000 a month {A}.

| Properties | Scenario | People | Tools | Models and evaluation | Total | Model share | Tag |
|---|---|---|---|---|---|---|---|
| 2 | Low | $810,000 | $6,000 | $48.75 | $816,049 | 0.01% | {M} |
| 2 | Base | $990,000 | $18,000 | $98.00 | $1,008,098 | 0.01% | {M} |
| 2 | High | $1,260,000 | $48,000 | $250.64 | $1,308,251 | 0.02% | {M} |
| 20 | Base | $1,760,000 | $18,000 | $784.88 | $1,778,785 | 0.04% | {M} |
| 100 | Base | $3,080,000 | $18,000 | $3,838 | $3,101,838 | 0.12% | {M} |

**Stress test.** If every model cost ten times as much, the model line at 100 properties would be $38,377 in a total of $3,136,377: 1.22% {M}. The conclusion does not depend on the price of tokens.

### Sensitivity: what if the head counts are wrong?

The head counts are the least certain numbers on this page and the ones that move the total, so they are kept as labelled assumptions (owner's decision, 2026-11-30) and varied here. Low is a leaner team; high is about half as many people again {A}.

| Properties | FTE-years: low / base / high | Total, low team | Total, base team | Total, high team | Tag |
|---|---|---|---|---|---|
| 2 | 3.5 / 4.5 / 6.0 | $788,098 | $1,008,098 | $1,338,098 | {M} {A} |
| 20 | 6.0 / 8.0 / 12.0 | $1,338,785 | $1,778,785 | $2,658,785 | {M} {A} |
| 100 | 10.0 / 14.0 / 22.0 | $2,221,838 | $3,101,838 | $4,861,838 | {M} {A} |

Those columns move only the team size, at the base cost per person. The corners move everything together:

| Properties | Lean team at the low cost per person | Large team at the high cost per person | Tag |
|---|---|---|---|
| 2 | $636,049 | $1,728,251 | {M} {A} |
| 20 | $1,086,292 | $3,410,311 | {M} {A} |
| 100 | $1,807,375 | $6,219,470 | {M} {A} |

Read it this way: at 100 properties the year-one total could plausibly sit anywhere from about $1.8 million to about $6.2 million {P}, and nearly all of that spread is how many people are hired and what they cost. Model spend is the same small line in every cell. The ranking of use cases has its own sensitivity table in [02](02-use-case-portfolio.md).

What this says to finance:

- **The team is the budget.** Decisions about hiring sequence ([08](08-team-and-talent.md)) move the total; decisions about models barely do.
- **Do not staff 20 or 100 properties from this table.** Those head counts are placeholders for scale, labelled assumptions; the quarter-four scale decision replaces them with a plan.
- **Value is not in this document.** Benefits are tracked in [10](10-metrics-and-value.md), and only after a pilot measures them.

## Unit-economics guardrails

A ceiling is three times the measured unit cost {T}. It leaves room for a longer prompt and a retry, and still catches a runaway loop or a silent price change.

| Unit of work | Measured | Ceiling | Tag |
|---|---|---|---|
| One staff question | $0.000180 | $0.000540 | {M} {T} |
| One guest email | $0.001240 | $0.003720 | {M} {T} |
| One loyalty case (cached) | $0.001275 | $0.003825 | {M} {T} |

Rules:

1. **No spend without a cap.** Every team has a monthly model budget at the gateway. A team with no budget is refused. Stage 12 built and tested this rule.
2. **Alert at 80% of a cap {T}; stop at the cap.** Stage 11 ran its paid work this way and stands at $4.891259 of $60.00 {C41}.
3. **A unit cost above its ceiling for a week is an incident (S3)**, owned by the use case.
4. **Prices are re-checked** whenever a model or its price changes, because caching savings depend on the read and write rates (Stage 9's fourth condition).
5. **Compare costs from measured tokens, not price lists.** In the gate run the cheaper model used 43% more input tokens for the same requests {C63}.
6. **Shadow traffic is billed to the platform team**, not to the use case, so a model change never surprises a business unit.

## Build or buy: two comparisons

### Self-host or API (measured, then projected by Stage 11)

| Properties | API a month | One self-hosted L40S, support hours only | Multiple of the API per case | Tag |
|---|---|---|---|---|
| 2 | $0.57 | $327.00 | 578× | {C37} {P} |
| 20 | $5.65 | $327.00 | 58× | {C38} {P} |
| 100 | $28.27 | $654.00 | 23× | {C39} {P} |

Stage 11's own projection puts break-even for a queued GPU at about 450,000 cases a month, about 2,800 properties, and only if the model passed the quality rule, which it did not {C40}. The table leaves out the engineers needed to run a GPU service, which would favour the API further. **Decision: API.**

### Gateway data plane: harden ours or adopt one (projection)

Over three years at the base rate. The policy and the model-change pipeline stay custom either way and are left out of both rows.

| Option | Engineer time | People | Subscription | Total | Tag |
|---|---|---|---|---|---|
| Harden Stage 12's gateway ourselves | 2.0 FTE-years | $440,000 | $0 | $440,000 | {M} {A} |
| Adopt a proven gateway | 0.575 FTE-years | $126,500 | $18,000 | $144,500 | {M} {A} |

The inputs are assumptions: six engineer-months to harden and half a person to run it, against six weeks to integrate and a small share of a person {A}. No vendor has been priced. Stage 12 reached the same conclusion without the arithmetic {C62}. **Decision: adopt the data plane, keep the policy and the gate as our own code** ([13](13-decision-log.md), ADR-S13-03).

## Quarterly budget review

Held with the quarterly business review; chaired by the Head of AI with the finance partner.

| Question | Source |
|---|---|
| Spend against cap, per team and per use case | Gateway cost ledger |
| Unit cost against its ceiling, per use case | Ledger ÷ units of work |
| Volumes against the assumptions in this document | App logs |
| Evaluation and shadow spend | Platform team's line in the ledger |
| Head count against plan | Finance |
| Which assumption was most wrong this quarter | This document, updated |

Each review ends with: caps for next quarter, ceilings re-based on the last quarter's measured unit costs, and any assumption replaced by a measurement.

## What would change these numbers

- A use case that needs a much larger model or far longer prompts. The stress test above covers ten times the price.
- Real volumes far from the assumed ones. The low and high columns cover a third and three times.
- A decision to scale past what a small team can support, which is a people decision first.
