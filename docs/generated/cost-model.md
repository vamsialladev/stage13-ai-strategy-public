# Cost model output

> Simulated engagement for a fictional hotel group; synthetic data. **Generated** by
> `python tools/cost_model.py`. Do not edit by hand. Unit costs are **measured** in earlier stages
> (citation IDs in brackets; see [evidence-register.md](evidence-register.md)). Every other dollar figure
> is a **projection**: a measured unit cost times an assumed volume, or an assumed cost of people and
> tools. Assumptions and their reasons: `data/assumptions.json`.

## 1. Unit costs (measured, list prices, Claude Haiku 5.5)

| Unit of work | Cost | From |
|---|---|---|
| One staff question, knowledge assistant | $0.000180 | C70 |
| One guest email, guest request agent | $0.001240 | C71 |
| One loyalty case, no caching | $0.001723 | C03 |
| One loyalty case, prompt caching on | $0.001275 | C03 |
| One loyalty case, API for every case (Stage 11 arm A) | $0.001770 | C32 |
| One loyalty case, templates first (Stage 11 arm B, 3 sealed runs) | $0.000560 | C48 |

## 2. Model spend a month, base volumes (projection)

Base volumes per property per month: 1,500 staff questions, 900 guest emails, 160 loyalty cases.

| Properties | Knowledge assistant | Guest request agent | Loyalty support (cached) | Total a month |
|---|---|---|---|---|
| 2 | $0.54 | $2.23 | $0.41 | $3.18 |
| 20 | $5.40 | $22.32 | $4.08 | $31.80 |
| 100 | $27.00 | $111.60 | $20.40 | $159.00 |

## 3. Loyalty support a month, by way of serving (projection, base volume)

| Properties | Cases a month | No caching | Prompt caching | Templates first |
|---|---|---|---|---|
| 2 | 320 | $0.55 | $0.41 | $0.18 |
| 20 | 3,200 | $5.51 | $4.08 | $1.79 |
| 100 | 16,000 | $27.57 | $20.40 | $8.96 |

## 4. Model budget a year (projection)

Twelve months of section 2, times 2.0 for shadow traffic, retries and experiments, plus $21.68 a year of evaluation runs (measured run costs, assumed run counts).

| Properties | Low volume | Base volume | High volume |
|---|---|---|---|
| 2 | $48.75 | $98.00 | $250.64 |
| 20 | $292.40 | $784.88 | $2,311 |
| 100 | $1,375 | $3,838 | $11,470 |

## 5. Year-one programme budget (projection; people and tools are simulated)

People cost is an assumption: fully-loaded cost = salary × about 1.3 (benefits, payroll taxes, equipment), for a senior engineer in the USA.

| Scenario | Fully-loaded cost a year (assumed) | Salary it implies (cost ÷ loading) |
|---|---|---|
| low | $180,000 | $138,462 |
| base | $220,000 | $169,231 |
| high | $280,000 | $215,385 |

| Properties | Scenario | People (FTE-years) | People | Tools | Models and evaluation | Total | Model share |
|---|---|---|---|---|---|---|---|
| 2 | low | 4.5 | $810,000 | $6,000 | $48.75 | $816,049 | 0.01% |
| 2 | base | 4.5 | $990,000 | $18,000 | $98.00 | $1,008,098 | 0.01% |
| 2 | high | 4.5 | $1,260,000 | $48,000 | $250.64 | $1,308,251 | 0.02% |
| 20 | low | 8.0 | $1,440,000 | $6,000 | $292.40 | $1,446,292 | 0.02% |
| 20 | base | 8.0 | $1,760,000 | $18,000 | $784.88 | $1,778,785 | 0.04% |
| 20 | high | 8.0 | $2,240,000 | $48,000 | $2,311 | $2,290,311 | 0.10% |
| 100 | low | 14.0 | $2,520,000 | $6,000 | $1,375 | $2,527,375 | 0.05% |
| 100 | base | 14.0 | $3,080,000 | $18,000 | $3,838 | $3,101,838 | 0.12% |
| 100 | high | 14.0 | $3,920,000 | $48,000 | $11,470 | $3,979,470 | 0.29% |

## 6. Stress test: every model 10 times the price (projection, base scenario)

| Properties | Models and evaluation | Total | Model share |
|---|---|---|---|
| 2 | $980.02 | $1,008,980 | 0.10% |
| 20 | $7,849 | $1,785,849 | 0.44% |
| 100 | $38,377 | $3,136,377 | 1.22% |

## 7. Unit-cost ceilings: 3 times the measured cost (policy)

| Unit of work | Measured | Ceiling |
|---|---|---|
| One staff question | $0.000180 | $0.000540 |
| One guest email | $0.001240 | $0.003720 |
| One loyalty case (cached) | $0.001275 | $0.003825 |

## 8. Gateway data plane: build or adopt, over 3 years (projection, base rate)

| Option | Engineer time (FTE-years) | People | Subscription | Total |
|---|---|---|---|---|
| Harden Stage 12's gateway ourselves | 2.000 | $440,000 | $0 | $440,000 |
| Adopt a proven gateway | 0.575 | $126,500 | $18,000 | $144,500 |

The policy and the model-change pipeline stay custom either way and are left out of both rows.

## 9. Head-count sensitivity: year-one total when the team size is wrong (projection)

Head counts are assumptions. The first three columns move only the team size (FTE-years), at the base cost per person, base tools and base volumes. The last two are the corners: a lean team at the low cost per person, and a large team at the high cost per person.

| Properties | FTE-years: low / base / high | Total: low team | Total: base team | Total: high team | Corner: lean and low cost | Corner: large and high cost |
|---|---|---|---|---|---|---|
| 2 | 3.5 / 4.5 / 6.0 | $788,098 | $1,008,098 | $1,338,098 | $636,049 | $1,728,251 |
| 20 | 6.0 / 8.0 / 12.0 | $1,338,785 | $1,778,785 | $2,658,785 | $1,086,292 | $3,410,311 |
| 100 | 10.0 / 14.0 / 22.0 | $2,221,838 | $3,101,838 | $4,861,838 | $1,807,375 | $6,219,470 |

In every cell, models and evaluation are the same small line as in section 5; the team size moves the total almost one for one.
