# Board pack

> **Simulated.** The hotel group, its board, its people and its budgets are simulated, and all data is synthetic. No real customer, user or saving. Independent portfolio project, Stage 13. Tags: `{Cnn}` measured or stated in an earlier stage ([evidence register](generated/evidence-register.md)) · `{P}` projection · `{A}` assumption · `{T}` target or policy · `{M}` output of the [cost model](generated/cost-model.md).

Three parts: a one-page summary, a ten-slide outline, and the ten hard questions with answers.

## Part 1: one-page summary

**The ask.** Approve a one-year AI programme: a team growing from three to six people, three staff-facing assistants taken from simulation to real cases, and one platform that governs every model call.

**Why now.** The building blocks exist and have been measured on synthetic cases. What is missing is proof on real cases, and one set of controls instead of one per app.

**What the evidence says.**

| Finding | Number | Source |
|---|---|---|
| Better tools did most of the work; AI settled the messy remainder | 41, 71 and 78 right out of 80 for the legacy, non-AI and AI tools | {C11} |
| Prompt caching lowers cost at the same quality | 26.0% lower cost per case | {C01} |
| Our gate rejected a model that cost about an eighth as much | 87 of 90 on injection and 83 of 84 on safety, against marks of 100% | {C51} {C54} |
| Templates can serve routine cases at the same quality | $0.00056 a case against $0.00177, with 78/80 in every run of both arms | {C48} |
| Self-hosting failed the quality bar on two GPUs | 17 of 20 drafts (85%) against a 90% rule, with a false approval | {C35} |
| The incident investigator's gates held against a hostile script (mock) | 17/18 wrong recoveries requested; 0/18 reached a person | {C21} |

**What it costs.** About $1,008,098 in year one at two properties in the base case, of which models and evaluation are $98.00. {M} The team is the budget.

**What we will not do.** Move money without a person. Self-host. Cache answers in claims work. Screen job applicants. Put a chatbot in front of guests this year.

**The main risk.** Every number above is from synthetic cases written by the builder. The first quarter's job is a baseline and a sealed set of real cases, so that the second quarter can measure something true.

**Decisions for the board.** (1) Approve the programme and its first-year budget. (2) Adopt the risk appetite statement. (3) Note the two stop decisions.

## Part 2: ten-slide outline

| # | Slide title (the takeaway) | What is on it | Source |
|---|---|---|---|
| 1 | We are asking for a small team and one year to prove AI on real cases | The ask, the three decisions | [01](01-executive-strategy-memo.md) |
| 2 | AI earns its place where a person approves the outcome | The three assistants; what "human-approved" means in each | [02](02-use-case-portfolio.md) |
| 3 | Six things we measured, including two that failed | The findings table above, with the failures in the same size type | [01](01-executive-strategy-memo.md) |
| 4 | What we will not do | The refusals and the reason for each | [01](01-executive-strategy-memo.md) |
| 5 | Fifteen candidates, ranked: the top two are controls, not products | The ranking; run, pilot, buy, stop | [Ranking](generated/portfolio-scores.md) |
| 6 | The year by quarter: platform and proof first, scale second | Four quarters; what ships, what stops | [03](03-roadmap.md) |
| 7 | One hub, embedded engineers, and a gate nobody can talk their way past | Hub and spoke; the model-change path | [04](04-operating-model.md) |
| 8 | Our risk appetite, and the register behind it | The statement; the top five risks with owners | [05](05-governance-and-responsible-ai.md) |
| 9 | The team is the budget; the models are a rounding error | Year-one budget; the ten-times-price stress test | [06](06-budget-and-finops.md) |
| 10 | How you will know it is working | The scorecard, with "not measured yet" where true; the next three decisions and their dates | [10](10-metrics-and-value.md) |

Appendix slides, held back for questions: vendor and data policy ([07](07-vendor-and-data-strategy.md)); team and hiring ([08](08-team-and-talent.md)); adoption plan ([09](09-change-management.md)); the evidence register.

Slide rules: one message per slide, said in the title; every number carries its source; mock results say "mock" on the slide; projections say "projection".

## Part 3: executive FAQ: ten hard questions

### 1. What is the return on this?

Not known yet, and we will not guess. Every result so far is on synthetic cases. The pilot measures handling time and handoffs against a baseline taken first. What we can say: the programme's cost is almost entirely people, and the model bill is $98.00 a year at two properties in the base case. {M}

### 2. The cheapest model was as accurate, so why not use it?

It was: 957 of 990 against 959 of 990. {C50} It was also rejected, because it scored 87 of 90 on the injection cases and 83 of 84 on safety recall, and both marks are 100%. {C51} {C54} Looked at closely, it never followed a planted instruction and never put a safety case in the wrong category; its misses were one vague case and a right answer with extra text after it. {C65} We still do not wave it through. The marks were written before the run, and a mark changed after a result is not a mark.

### 3. The model we use today scored worse, so is it safe?

On those two sets, it did: 85 of 90 and 81 of 84. {C51} {C54} That is the most important thing the gate told us: neither model meets the marks on its own. {C65} No safety case got a wrong label from either model; the failures were answers that broke the output format. The answer is not a lower mark. It is rules that catch emergencies before the model sees them, which the assistants already have, and guardrails around whichever model is used. Stage 12 has built the first two against mock providers; no real-model run has used them. {C67} This is on the day-31-to-60 list.

### 4. Why not run our own model and keep the data in-house?

We tried, twice. It made 17 of 20 drafts (85%) against a 90% rule and repeated the same false approval. {C35} At 100 properties it would cost 12× to 56× as much per case. {C39} {P} If a regulator ever requires that case text stays on our infrastructure, we reopen it with a different model and a new test.

### 5. Could the AI give away points or money by mistake?

Not on its own. It drafts; a supervisor approves the exact amount; plain code checks eligibility and refuses a second credit. In the loyalty runs there were 0 false approvals at 78 of 80 case success. {C02} The risk that remains is a person approving a wrong proposal that looks complete, which is why approvers are trained with planted wrong proposals.

### 6. Are we replacing staff?

No, and the programme is not measured that way. The measured gain from AI was fewer handoffs, 6 fewer in 80, not fewer people. {C12} Most of the improvement came from fixing the tools.

### 7. What happens when the provider has an outage?

Today, each app stops. With the gateway, requests fail over to a second provider: 200 of 200 answered in a mock outage. {C56} That is a mock result; the real drill is in quarter four. Each assistant also has a non-AI fallback that staff practise.

### 8. What about regulation?

We classify every use case against the EU AI Act, whether or not it applies to us, and checked each on 2026-11-30 against the European Commission's AI Act Service Desk, which reproduces the consolidated text. It was not verified directly against EUR-Lex. The assistants are not in the Act's high-risk list (Annex III). A guest-facing chatbot would carry the transparency duty in Article 50(1). Screening job applicants is high-risk under Annex III point 4(a), which is one reason we will not do it. The high-risk obligations now apply from 2 December 2027, after a postponement. Several points are marked for legal review. This is not legal advice; a real deployment would need counsel's review. We map our controls to the NIST AI Risk Management Framework and ISO/IEC 42001 and claim no certification.

### 9. How do we know these numbers are not flattering?

Some of them were, and the method caught it. A model that scored 60/60 on the cases it was built with scored 19/40 on sealed ones. {C59} So pass marks are written before a run, sealed cases are kept out of the builders' sight, and failures are reported in the same table as the successes.

### 10. What would make you come back and ask us to stop?

Any of these: a false approval that reaches execution; the pilot showing no gain over the non-AI tool on real cases; staff routing around the assistants for two quarters; or a safety mark we cannot meet with any model or guardrail. Each use case has its kill criteria written down already. {T}
