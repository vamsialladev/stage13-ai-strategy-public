# Use-case portfolio

> **Simulated.** The hotel group, its people and its budgets are simulated, and all data is synthetic. Independent portfolio project, Stage 13. Tags: `{Cnn}` measured or stated in an earlier stage ([evidence register](generated/evidence-register.md)) · `{P}` projection · `{A}` assumption · `{T}` target or policy · `{M}` output of the [cost model](generated/cost-model.md).

## The decision

Fifteen candidates were scored. **Run seven, pilot two, build one next, buy one, and say no to four** (one later, one not this year, two never), and stop one that was measured and failed. The ranked table is generated: [portfolio-scores.md](generated/portfolio-scores.md).

## How candidates are scored

- **Value** (1 to 5): how much it helps a guest, a member or a member of staff, and how often.
- **Feasibility** (1 to 5): do we have the data, the baseline, the evaluation set and the owner.
- **Risk** (1 to 5): what happens when it is wrong, and who is hurt.
- **Priority** = value × feasibility × (6 − risk). The highest possible is 125.
- Scores are judgment, not measurement. They are set at the monthly portfolio review ([04](04-operating-model.md)) and kept in `data/use_cases.json`.
- Every candidate has one named owner in the business, success metrics, and kill criteria written **before** work starts. A candidate that meets a kill criterion stops; it does not get a new target.

## The candidates

Owners are simulated roles. Unit-cost ceilings are three times the measured cost ([06](06-budget-and-finops.md)).

### Run: built, measured, human-approved

| ID | Candidate | Build, buy or partner | Owner | Success metrics | Kill criteria |
|---|---|---|---|---|---|
| U01 | Loyalty support drafts; a supervisor approves every adjustment | Build | Director of Loyalty Operations | On a sealed set of real cases: case success at or above the non-AI tool; zero false approvals; cost per case at or under $0.003825 {M} {T} | Any false approval that reaches execution; or case success below the non-AI tool in two reviews running |
| U02 | Prompt caching on every agent loop | Build (a provider feature we switch on) | AI Platform Lead | Cost per case at or below the no-cache figure in the first week; cache read on most later calls, as in the test (95.9%) {C05} | Cost per case not lower over a week of real traffic; or the security sign-off fails |
| U05 | Model-change gate: evaluation, shadow, canary, rollback | Build | AI Platform Lead | Every model change has a gate record; no change reaches users without one; rollback at the first failed check | A model reaches users without a gate record: stop all changes until the cause is fixed |
| U06 | Knowledge assistant for staff, with citations | Build | VP Operations | Answer accuracy and refusal marks hold on the release set; cost per question at or under $0.000540 {M} {T} | Usage below the adoption floor in [09](09-change-management.md) for two quarters; or a wrong safety answer in production |
| U07 | Guest request email drafts; staff approve before sending | Build | Director of Guest Services | Escalation, injection and no-promise marks stay at 100% {T}; cost per email at or under $0.003720 {M} {T} | A reply sent without approval; or a promise the hotel did not authorise reaches a guest |
| U08 | Shared evaluation harness and release gates | Build | Head of AI | Every live use case has a sealed set and a gate in its release path | A use case ships twice without its gate: the harness is not doing its job |

### Pilot: promising, not yet proven

| ID | Candidate | Build, buy or partner | Owner | Success metrics | Kill criteria |
|---|---|---|---|---|---|
| U03 | Templates first for routine loyalty cases; the model for the rest | Build | Director of Loyalty Operations | On real cases, not worse than the model-for-everything arm on case success and draft rate, as in the sealed runs (78/80 in every run of both arms) {C48}; zero false approvals; every question about another person declined, as the revised rule did in its second look (4/4) {C49} | A template sent on a case that needed a question first, or one that drops part of what the guest asked, more than once in a review period |
| U09 | Points-posting incident investigator: read-only, recovery approved by a second person | Build | Site Reliability Lead | Its registered hypotheses pass on held-out incidents with a real model; zero wrong recoveries reach a person; cost inside the cap ($3 for the first live run) {C23} | A wrong recovery is executed; or the investigator does no better than the rules baseline on held-out incidents (in mock runs both name the root cause in 12/18) {C22} |

### Build next

| ID | Candidate | Build, buy or partner | Owner | Success metrics | Kill criteria |
|---|---|---|---|---|---|
| U04 | One AI gateway: keys, quotas, failover, cost per team | Buy the data plane, build the policy | AI Platform Lead | All live use cases call through it; cost per team reported monthly; availability at the draft target of 99.9% {C60} {T} | Added latency above the draft target (25 ms at p95) with no fix in a quarter {C60} {T}; or two use cases still bypass it after two quarters |

### Later, or not this year

| ID | Candidate | Build, buy or partner | Owner | What would change the answer |
|---|---|---|---|---|
| U10 | Answer cache for public policy questions, in front of the knowledge assistant | Build, inside the gateway | AI Platform Lead | Real traffic showing public questions repeat often. One public dataset gives a first hint: 148 of 1,713 hotel turns ask a public question {C10} |
| U12 | Guest-facing chat with no staff member in the loop | Partner | Director of Guest Services | Two quarters of staff-approved drafts on real traffic with the safety marks held, a transparency notice design, and legal sign-off |
| U15 | Room pricing and revenue management model | Buy from a specialist vendor | Chief Revenue Officer | Nothing. This is a buy. The AI team reviews the vendor against [07](07-vendor-and-data-strategy.md) and does not build it |

### Stop, and won't do

| ID | Candidate | Verdict | Owner of the decision | Why |
|---|---|---|---|---|
| U11 | Self-hosted open-weight model for loyalty drafts | Stop | Head of AI | It made 17 of 20 drafts (85%) against a 90% rule on the faster GPU, with a repeated false approval {C35}. Reopen only for a data-residency requirement, with a different model |
| U13 | Points adjustments or refunds with no human approval | Won't do | Chief Operating Officer | A person approves anything with money or guest impact. This is a rule, not a score |
| U14 | AI screening of job applicants | Won't do | Chief People Officer | High-risk under the EU AI Act: Article 6(2) with Annex III point 4(a) ([05](05-governance-and-responsible-ai.md)); unfair outcomes are hard to detect and hard to undo |

## What the ranking says

- The two highest scores are not products. They are the **gate** (U05) and the **evaluation harness** (U08). Everything else is only as trustworthy as these two.
- The staff-facing assistants score well because a person approves the outcome. That is what holds their risk down.
- High value does not save a risky candidate. U13 would save staff time and scores near the bottom.
- U15 has the highest value score and we still do not build it. Value decides whether to do something; sourcing decides who does it.

## Sensitivity: how much do the scores matter?

The scores are labelled assumptions, kept as such by the owner's decision of 2026-11-30. So the useful question is whether a wrong score would change a decision. Two tests, both generated in [portfolio-scores.md](generated/portfolio-scores.md): **low** scores a candidate one point lower on value and feasibility and one point higher on risk; **high** is the reverse.

**Test 1: one candidate mis-scored, the rest unchanged.** Rank is out of the fifteen candidates.

| ID | Candidate (short) | Verdict | Rank if scored low | Base rank | Rank if scored high |
|---|---|---|---|---|---|
| U05 | Model-change gate | Run | 8 | 1 | 1 |
| U08 | Evaluation harness | Run | 8 | 2 | 1 |
| U01 | Loyalty support drafts | Run | 8 | 3 | 1 |
| U06 | Knowledge assistant | Run | 9 | 4 | 2 |
| U03 | Template routing | Pilot | 10 | 5 | 1 |
| U04 | AI gateway | Build next | 10 | 6 | 1 |
| U07 | Guest request drafts | Run | 10 | 7 | 1 |
| U02 | Prompt caching | Run | 11 | 8 | 4 |
| U09 | Incident investigator | Pilot | 12 | 9 | 4 |
| U15 | Pricing model | Buy, not build | 13 | 10 | 8 |
| U10 | Answer cache | Later | 13 | 11 | 8 |
| U12 | Guest-facing chat | Not this year | 15 | 12 | 9 |
| U13 | Unapproved financial actions | Won't do | 15 | 13 | 10 |
| U14 | Screening job applicants | Won't do | 15 | 14 | 12 |
| U11 | Self-hosted model | Stop | 15 | 15 | 12 |

**Test 2: every candidate scored low, or every candidate scored high.**

| Scenario | Top seven | Bottom five |
|---|---|---|
| Low | U05, U08, U01, U06, U03, U04, U07 | U10, U13, U12, U14, U11 |
| Base | U05, U08, U01, U06, U03, U04, U07 | U10, U12, U13, U14, U11 |
| High | U01, U03, U04, U05, U07, U08, U06 | U10, U15, U12, U13, U14, U11 (six shown: U10 and U15 swap) |

What the two tests say:

- **No refusal is one point away from a yes.** Scored as kindly as the test allows, U13, U14 and U11 rise no higher than tenth.
- **No "run" is one point away from the bottom.** Scored as harshly as the test allows, the seven leading candidates fall to between eighth and tenth, still above every refusal at base.
- **The same seven lead in all three scenarios**, in a different order. The order inside that group is not something these scores can settle, and the roadmap does not depend on it: its sequence comes from dependencies (the gate and the gateway before the use cases).
- **The middle is where a score could change a decision.** U02, U09, U10 and U15 move by three to five places. Those are the candidates to argue about at the portfolio review.
- **The refusals do not rest on the score.** U13 and U14 are ruled out by policy and law; the score only agrees.

## Portfolio rules

1. No candidate enters build without a non-AI baseline, a sealed evaluation set and a named business owner.
2. Kill criteria are written with the success metrics and reviewed every quarter.
3. At most two pilots run at once per embedded engineer.
4. A stopped candidate keeps its report. "We measured it and it failed" is a result.
