# First 90 days as Head of AI

> **Simulated.** The hotel group, its people and its budgets are simulated, and all data is synthetic. Independent portfolio project, Stage 13. This is the plan a new Head of AI would bring; "Head of AI" is the simulated role this document is written for, not a title its author holds. Tags: `{Cnn}` measured or stated in an earlier stage ([evidence register](generated/evidence-register.md)) · `{P}` projection · `{A}` assumption · `{T}` target or policy · `{M}` output of the [cost model](generated/cost-model.md).

## The plan in one line

**Days 1 to 30: listen and stop the things that should stop. Days 31 to 60: put the controls in. Days 61 to 90: start one real pilot and show the first honest scorecard.**

## What success looks like on day 90

1. Every production model call goes through one gateway with a budget, for at least the first use case.
2. One pilot is running on real cases at one property, with a baseline measured before it started.
3. The governance board has met three times, and the risk register has an owner on every row.
4. The executive committee has seen a scorecard that says "not measured yet" where that is true.
5. Two things have been stopped, in writing, with the evidence.

## Days 1 to 30: listen, read, stop

**Goal:** understand the work and the evidence before changing anything, and make the two stop decisions that the evidence already supports.

| Do | With | Output |
|---|---|---|
| Sit with each team that uses or will use an assistant: a shift at the front desk, a day with loyalty support | Frontline staff, supervisors | Notes on the real workflow; a list of what annoys people today |
| Meet every stakeholder in the [map](09-change-management.md) one to one | Operations, loyalty, legal, security, finance | What each wants, fears and can offer |
| Read every result file behind the six findings, not the summaries | Alone, then with the engineers | A list of what is measured, what is mock, what is projection |
| Inventory every model call, key, prompt and provider in the group | Security, engineers | The model inventory; keys found outside a secret store are rotated |
| Stop self-hosting work and answer caching in claims workflows | Executive sponsor | Two ADRs ([13](13-decision-log.md)); the evidence is {C35}: 17 of 20 (85%) against 90%, and {C09}: 0 of 910 |
| Agree the risk appetite statement | Executive committee, legal | [05](05-governance-and-responsible-ai.md) adopted |
| Open the first two requisitions | People team | Staff platform engineer; embedded engineer for loyalty |

**Not in the first 30 days:** a new use case, a reorganisation, a vendor contract, any promise of savings.

**Checkpoint, day 30.** A short memo to the executive sponsor: what I found, what I stopped, what I will do next, what I need.

## Days 31 to 60: put the controls in

**Goal:** make the next use case cheaper and safer to ship than the last one.

| Do | With | Output |
|---|---|---|
| Choose the gateway data plane; run the procurement and security review | Security, legal, finance | A decision, and the knowledge assistant calling through it with a budget and cost per team |
| Switch prompt caching on for loyalty support, under Stage 9's four conditions | Security, loyalty operations | First-week watch complete; cost per case at or below $0.001723 {C03} |
| Hold the first governance board and the first portfolio review | Business owners, security, legal, finance | Risk register v1 with owners; intake open |
| Fix what the first gate run exposed: measure latency one call at a time; keep answer text for the synthetic safety set | Platform engineer | A new registration, committed before any new run |
| Decide what to do about the incumbent model missing the safety and injection marks (81 of 84 and 85 of 90) {C54} {C51} | Platform engineer, security | A plan: guardrails around the model, or a candidate that passes. Not a lower mark |
| Measure the pilot baseline: handoff cost and handling time on real loyalty cases | Loyalty supervisors | Four weeks of baseline data {T} |
| Build a sealed set of real cases with independent labels | Loyalty operations, evaluation engineer | A set nobody on the build team has seen |
| Start AI literacy sessions for pilot users and approvers | Supervisors | Every pilot user trained before first use {T} |

**Checkpoint, day 60.** The first scorecard ([10](10-metrics-and-value.md)), with most rows "not measured yet", and the model inventory at zero unknown keys.

## Days 61 to 90: one real pilot, one honest scorecard

**Goal:** real cases, real staff, a baseline to compare against, and nothing claimed that is not measured.

| Do | With | Output |
|---|---|---|
| Start the loyalty support pilot at one property | Director of Loyalty Operations, supervisors, the champion | Drafts on real cases; a supervisor approves every adjustment |
| Run the weekly "what you told us; what we changed" | Supervisor, embedded engineer | Feedback visibly acted on |
| Run Stage 10's one live investigator run, inside its cap | Site Reliability Lead | A result reported as measured, of a $3 cap {C23} |
| Run one drill: kill switch and non-AI fallback, with staff | Business owner | A timed drill, recorded |
| Move the guest request agent behind the gateway, if streaming and tool use are ready | Platform engineer | Second tenant, or a dated plan |
| Present to the executive committee | Executive sponsor | The [board pack](12-board-pack.md): findings, scorecard, risks, three decisions |
| Confirm the year's roadmap and the next two hires | Finance, people team | [03](03-roadmap.md) approved or amended |

**Checkpoint, day 90.** The five success statements at the top, each marked done or not done, with the reason.

## Who I meet in week one

| Person (simulated role) | The one question I ask |
|---|---|
| Chief Operating Officer (sponsor) | What would make you regret funding this in a year? |
| Director of Loyalty Operations | Which cases do your supervisors dread? |
| VP Operations | Where does a wrong answer hurt a guest most? |
| General Counsel | Which use would you stop today if you could? |
| Chief Information Security Officer | Where are the keys, and who can read the prompts? |
| Finance partner | Which number in the last business case did you not believe? |
| A front-desk agent and a loyalty agent | What do you retype every day? |
| The engineers who built Stages 9 to 12 | What did you measure that surprised you? |

## Early risks to the 90 days

| Risk | Sign | Response |
|---|---|---|
| Pressure to announce savings | A slide with a dollar figure appears | Every figure so far is from synthetic cases; the first measured number comes from the pilot |
| The pilot starts without a baseline | "We can measure it later" | No baseline, no pilot. This is the one schedule I will slip |
| Hiring takes longer than a quarter | No offers by day 60 | Contract help for the gateway integration only; never for governance or evaluation ownership |
| A shiny new use case arrives from an executive | "Can we just try..." | It goes through intake like every other request, and gets an answer in five business days {T} |
| Nobody owns the use case in the business | The AI team is asked to "own" loyalty support | No named business owner, no build |

## What I will not do in the first 90 days

- Launch anything guest-facing.
- Change a model outside the gate.
- Promise a head-count saving.
- Buy a platform before the review in [07](07-vendor-and-data-strategy.md) is done.
- Report a mock result as a model result.
