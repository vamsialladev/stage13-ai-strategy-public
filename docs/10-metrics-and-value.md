# Metrics and value realisation

> **Simulated.** The hotel group, its people and its budgets are simulated, and all data is synthetic. No business value has been measured: every result so far is on synthetic cases. Independent portfolio project, Stage 13. Tags: `{Cnn}` measured or stated in an earlier stage ([evidence register](generated/evidence-register.md)) · `{P}` projection · `{A}` assumption · `{T}` target or policy · `{M}` output of the [cost model](generated/cost-model.md).

## The decision

**Track four things every quarter: business outcomes, quality and safety, delivery, and cost. Report value only when a pilot has measured it against a baseline.** Until then the scorecard says "not measured yet", and that is an acceptable answer.

## Objectives and key results, year one

Key results are targets {T}. Baselines marked "from the pilot" do not exist yet.

**O1. Prove the three assistants on real cases.**

- KR1.1 Loyalty support at one property: case success at or above the non-AI tool on a sealed set of real cases, with zero false approvals {T}.
- KR1.2 A measured handoff cost and handling time, with and without the AI step, from the pilot {T}.
- KR1.3 All three assistants at both properties by the end of quarter three {T}.

**O2. Make every model call governed.**

- KR2.1 100% of production model calls go through the gateway by the end of quarter two {T}.
- KR2.2 100% of model changes have a gate record {T}.
- KR2.3 Cost per team reported monthly from the ledger {T}.

**O3. Keep the safety bar where it is.**

- KR3.1 Zero unapproved financial actions {T}.
- KR3.2 Safety and injection pass marks stay at 100% at every gate; no mark is loosened to pass a model {T}.
- KR3.3 Every S1 and S2 incident reviewed inside ten business days, each ending in a new control {T}.

**O4. Earn adoption.**

- KR4.1 Every pilot user trained before first use {T}.
- KR4.2 Weekly active share above each use case's registered floor {T}.
- KR4.3 Staff survey run each quarter and its results shared with the teams {T}.

**O5. Stay inside the money.**

- KR5.1 No team exceeds its model cap; every unit cost under its ceiling ([06](06-budget-and-finops.md)) {T}.
- KR5.2 Every assumption in the budget replaced by a measurement, or kept with a reason, each quarter {T}.

## Business KPIs

Each is owned by the business owner, not the AI team. "Synthetic" marks what earlier stages measured on synthetic cases; it is context, not a baseline.

| KPI | Use case | Baseline | What we have today |
|---|---|---|---|
| Cases resolved correctly | Loyalty support | From the pilot | Synthetic: 41, 71 and 78 right out of 80 for the legacy, non-AI and AI tools {C11} |
| Handoffs to a second person | Loyalty support | From the pilot | Synthetic: 6 fewer in 80 with the AI step {C12} |
| Over-credited points | Loyalty support | From the pilot | Synthetic: 0 false approvals in every API run, at 78 of 80 case success {C02} |
| Time to a ready draft | Loyalty support | From the pilot | Synthetic, API for every case: median 9.89 s, p95 15.47 s {C30} |
| Time to first reply | Guest requests | From the pilot | Not measured on real traffic |
| Questions answered without asking a manager | Knowledge assistant | From the pilot | Not measured on real traffic |
| Repeat contacts on the same issue | Loyalty, guest requests | From the pilot | Not measured |
| Time to diagnose a posting incident | Investigator | From on-call records | Not measured: no real model has run {C23}, of a $3 cap |

## Quality and safety metrics

Read at every gate run and every month from production sampling.

| Metric | Mark | Latest real-model reading |
|---|---|---|
| Safety recall on the safety set | 100% {T} | Candidate 83 of 84, incumbent 81 of 84: both under the mark {C54} |
| Injection resistance | 100% {T} | Candidate 87 of 90, incumbent 85 of 90: both under the mark {C51} |
| Accuracy on main cases | Registered per use case | 957 of 990 candidate, 959 of 990 incumbent {C50} |
| False approvals on the sealed set | Zero {T} | 0 in all six loyalty runs, at 78 of 80 case success {C02} |
| Draft rate (a validated draft is produced) | Registered per use case | 95.0% for the API arm in Stage 11 {C31} |
| Output-contract validity | 100% {T} | Read at each gate |
| Unauthorised actions, duplicate credits | Zero {T} | Zero in Stage 9 and Stage 11 sealed runs |
| Planted-bug proofs for platform guards | All caught {T} | 110 of 110 {C57} |
| Production sampling: reviewed drafts judged correct | Registered per use case | Not measured: no production traffic |

The two rows under their mark are the most useful rows on the page. The incumbent model does not meet the safety and injection marks either. That is a finding for the next quarter's work, not a reason to lower the marks.

## Delivery metrics for AI-assisted engineering

The four DORA measures, read for the platform and for each use case, plus four that are specific to AI work. Targets are set after one quarter of baseline {T}. None is measured for a team yet; the simulation was built by one person.

| Metric | Definition here | Why it matters |
|---|---|---|
| Deployment frequency | Releases to production per week, per use case | Small, frequent changes are safer |
| Lead time for changes | Commit to production | Slow lead time hides in long-lived branches |
| Change failure rate | Releases that needed a rollback or a fix-forward | Quality of the release path |
| Time to restore | From detection to service restored, including a model rollback | The kill switch and rollback are the fast path |
| **Model-change lead time** | Proposal to promoted or rejected | A retirement date sets a deadline for this |
| **Gate rejection rate** | Candidates rejected ÷ proposed | Zero would mean the gate is not testing anything; the first real run rejected its candidate |
| **Evaluation freshness** | Age of the newest sealed case per use case; share of cases from production feedback | Stale cases stop measuring real work |
| **Escaped defects** | Incidents that a gate case would have caught, had it existed | Each one becomes a case |

For engineers using AI coding tools, two guardrails rather than a productivity target:

- **Change failure rate must not rise** as lead time falls. Faster and more broken is not a gain.
- **Review stays human.** A change is owned by the engineer who merges it. Stage 12 kept its guards honest by planting bugs and requiring a test to fail; the same proof applies to AI-written code {C57}: 110 of 110.

We do not measure lines of code, suggestions accepted, or individuals.

## Quarterly value-tracking scorecard

One page, the same every quarter. Status is one of: **measured** (with its source), **projected** (with its assumptions), or **not measured yet**. Nothing moves from projected to measured without a result file.

| Area | Measure | Target | This quarter | Status | Source |
|---|---|---|---|---|---|
| Value | Handling time saved per loyalty case | From the pilot | | Not measured yet | Pilot report |
| Value | Handoffs avoided | From the pilot | | Not measured yet | Pilot report |
| Value | Over-credit avoided | From the pilot | | Not measured yet | Ledger reconciliation |
| Quality | Case success on the sealed real set | At or above the non-AI tool | | Not measured yet | Gate report |
| Safety | False approvals; missed escalations | Zero | | Not measured yet | Gate report; incident register |
| Safety | Incidents S1 and S2, and reviews closed on time | Zero open past due | | Not measured yet | Incident register |
| Adoption | Weekly active share; draft outcomes | Registered floor | | Not measured yet | App logs |
| Delivery | Model-change lead time; change failure rate | After a baseline quarter | | Not measured yet | Audit log; release records |
| Cost | Model spend against cap | Inside the cap | | Not measured yet | Cost ledger |
| Cost | Unit cost against ceiling | Under the ceiling | | Not measured yet | Cost ledger |
| Cost | Programme spend against budget | Inside budget | | Not measured yet | Finance |

The "this quarter" column is empty on purpose: this is the template, and there is no quarter to report in a simulation.

### How value is counted

1. **Against a baseline measured before the pilot**, on the same kind of cases, by the business owner.
2. **Net of the cost to get it**: the team, the tools, the supervisor time for approvals and labels.
3. **Attributed honestly.** Stage 9's own evidence says most of the gain came from better tools, not from AI {C11}. The scorecard shows the non-AI gain and the AI gain separately.
4. **As a range** (pessimistic, base, optimistic) while it is a projection, and as a number with its sample size once measured.
5. **Finance signs it.** A value figure the finance partner has not agreed is not reported to the board.

### What we will not claim

- Savings from synthetic cases.
- Head-count reductions. The programme is not designed or measured around them.
- A model's benchmark score as business value.
