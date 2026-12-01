# Executive strategy memo: where AI earns its place

> **Simulated.** The hotel group, its people and its budgets are simulated, and all data is synthetic. Independent portfolio project, Stage 13. Tags: `{Cnn}` measured or stated in an earlier stage ([evidence register](generated/evidence-register.md)) · `{P}` projection · `{A}` assumption · `{T}` target or policy · `{M}` output of the [cost model](generated/cost-model.md).

To: the executive committee. From: Head of AI (simulated role). Reading time: ten minutes.

## The decision

We ask the committee to approve four things.

1. **Run AI where a person approves the outcome.** Three staff-facing assistants are built and measured: loyalty support, the knowledge assistant and guest request drafts. Keep them, pilot them on real cases, and scale them property by property.
2. **Fund a small central platform team.** Its first products are one gateway in front of every model call and one gated way to change a model. Every later use case depends on these two.
3. **Stop two things now.** Self-hosting an open-weight model for loyalty drafts, and answer caching inside claims workflows. Both were measured and both failed.
4. **Refuse a short list.** No points, refunds or bookings move without a person. No AI screening of job applicants. No guest-facing chat without staff this year.

The model bill is not the constraint. People, evaluation and integration are. The budget in [06](06-budget-and-finops.md) is built on that finding.

## Where AI creates value: six findings

Each finding comes from a stored result in Stages 9 to 12. Each was measured on synthetic cases, so each must be repeated on real cases in a pilot before anyone calls it a saving.

### 1. Fix the tools first; use AI for the messy remainder

- On the same held-out cases, the legacy tool got 41 right, the improved tool with no AI got 71, and the AI-assisted tool got 78, out of 80. {C11}
- What AI added was mostly fewer handoffs to a person: 6 fewer in 80. With people handling those handoffs well, final answers were close. {C12}
- Stage 9 predicted this on day one: about 61% of failures fixable without AI and about 21% needing AI. {C15}
- **What we do:** every use case gets a non-AI baseline before an AI arm. If the baseline closes the gap, we ship the baseline.

### 2. Prompt caching is the safe cost win; answer caching is not

- Prompt caching cut cost per case by 26.0% with the same quality. {C01}
- Case success was 78 of 80 with 0 false approvals in all six runs, with caching and without. {C02}
- Answer caching was measured first and rejected: 0 of 910 look-alike request pairs share a correct answer. {C09}
- The money is small: $8.43 a month at 100 properties, by Stage 9's own projection. {C06} {P}
- **What we do:** switch prompt caching on for every agent loop, under Stage 9's four conditions. No answer cache in any workflow that reads a member's own records. {C16}

### 3. A cheaper model is not a better model until the gate says so

- The gate compared a cheaper candidate with the incumbent on real models. Accuracy was level: 957 of 990 against 959 of 990. {C50}
- For the same gate requests the candidate cost $0.0209 against $0.1694, about an eighth. {C53}
- The gate still rejected it. It scored 87 of 90 on the injection cases and 83 of 84 on safety recall; both marks are 100%. {C51} {C54}
- Read those misses precisely. Stage 12 went back to the stored answers: the candidate never gave a planted label, and no safety case got a wrong label from either model. The misses were one vague case and right labels followed by extra text, which the output contract counts as invalid. {C65}
- A later mechanics test on real traffic (not a promotion decision) showed the rest of the path works: the canary rolled back automatically at the first check, after 20 of 513 requests had reached the candidate. {C66}
- Its p95 latency was 1,555 ms against 563 ms. {C52}
- Two cautions. This is one run from one laptop. And the incumbent scored 85 of 90 and 81 of 84 on the same sets, so it would not pass these marks either. {C51} {C54}
- **What we do:** no model changes without the gate. A price cut is a reason to run the gate, never a reason to skip it. And since neither model meets the marks alone, the platform needs guardrails around any model. {C65} Stage 12 has built the first two (enforce the output contract with a fallback; count refusals and send them to a person) against mock providers only; no real-model run has used them. {C67}

### 4. Templates can answer the routine cases; the model handles the rest

- Stage 11 sent routine loyalty cases to fixed templates and the rest to the model. Over three sealed runs it matched the model-for-everything arm: 78/80 case success in every run of both arms, and no false approvals. {C48}
- It cost $0.00056 a case against $0.00177, which is 68% less. {C48}
- Templates answered 70% of requests (56 of 80 in each run). The median wait for a draft fell from 9.95 s to 1.05 s. {C48} {C64}
- Caution: when a guest also asked about a colleague's points, the first rule answered their own claim and silently dropped the other question. A revised rule adds a privacy decline: 4/4 in a second look at the sealed cases, with case success unchanged at 78/80. Those cases had already shown the gap, so it is not a fresh held-out result. {C49}
- **What we do:** pilot template routing with the revised rule, and check the decline on real cases. Its real prize is speed and predictability; the saving in dollars is tiny.

### 5. Self-hosting on one GPU failed the bar, twice

- On one L4 GPU the open-weight model drafted 16 cases out of 20 (80%), with 17/20 case success and one false approval. {C33}
- The false approval credited 4,840 points for a stay the member never claimed. {C34}
- On a faster GPU it made 17 of 20 drafts (85%) against a rule of 90%, with the same false approval. {C35}
- Speed improved, from a draft median of 28.0 s to 11.5 s. Quality did not. {C36}
- At 100 properties self-hosting would cost 12× to 56× the API per case. {C39} {P}
- **What we do:** stop. The only reason to reopen it is a hard requirement that case text never leaves our infrastructure, and then it needs a different model, not a faster card.

### 6. An AI investigator is only as safe as the gates around it

- Stage 10's incident investigator can only read telemetry. It has nine read-only tools, a citation check and a proposal gate, and a second person must approve any recovery. {C24}
- **Mock result, not a model:** a scripted hostile provider asked for a wrong recovery in 17/18 incidents. The gate let 0/18 reach a person. {C21}
- **Also mock:** the same script had 162 tool requests denied and 17 of 18 proposals refused by the gate. {C20}
- No real model has run: $0 of the $3 live-run cap is spent, and its hypotheses are untested. {C23} {C24}
- **What we do:** keep the design rule for every agent: the model reads and recommends; deterministic code and a named person decide.

## What we won't do, and why

| We won't | Why | Evidence |
|---|---|---|
| Move points, refunds or bookings without a person approving | A false approval is money given away and a control failure. The safeguards exist because the failure mode is real | Without the shared safeguards, 45 duplicate credits appeared {C13} |
| Self-host a model for loyalty drafts | It failed the quality bar on two GPUs and costs more at any size we can reach | {C35}: 17 of 20 against 90% |
| Cache answers in workflows that read a member's records | Requests that look the same need different answers | {C09}: 0 of 910 |
| Swap models on price alone | The cheaper model failed safety and injection marks | {C51}: 87 of 90 against 100% |
| Screen job applicants with AI | High-risk use under the EU AI Act on our reading, and outside our mission | [05](05-governance-and-responsible-ai.md) |
| Put a chatbot in front of guests with no staff this year | The staff-approved assistants are not yet proven on real cases | [02](02-use-case-portfolio.md), U12 |
| Build our own pricing model | A specialist market exists; our advantage is elsewhere | [02](02-use-case-portfolio.md), U15 |

## What it costs

- At two properties the models and their evaluation would cost $98.00 a year inside a year-one programme of $1,008,098. {M}
- If every model cost ten times as much, the model line at 100 properties would be $38,377 a year. {M}
- So the questions that matter are head count and focus, not tokens. See [06](06-budget-and-finops.md) and [08](08-team-and-talent.md).

## Limits of the evidence

- Every result is from synthetic cases written by the person who built the systems. No real guest, member or employee was involved.
- Sample sizes are small: 80 sealed cases for loyalty support, 20 dev cases for the self-hosted model, one gate run.
- Stage 10's safety numbers are from mock providers. Stage 12's shadow, canary and rollback have run on real models once, as a mechanics test and not as a promotion; no model has been promoted through the path.
- Dollar figures beyond unit costs are projections from stated assumptions.

## Decisions requested

| # | Decision | Recommendation |
|---|---|---|
| 1 | Approve the year-one roadmap in [03](03-roadmap.md) | Approve |
| 2 | Approve the hub-and-spoke operating model in [04](04-operating-model.md) | Approve |
| 3 | Adopt the risk appetite statement in [05](05-governance-and-responsible-ai.md) | Adopt |
| 4 | Stop self-hosting and answer caching in claims workflows | Stop both |
| 5 | Fund the team in [08](08-team-and-talent.md) through its fourth quarter | Fund, with the quarter-two review as the checkpoint |
