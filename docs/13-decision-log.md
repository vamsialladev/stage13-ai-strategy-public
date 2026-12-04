# Decision log: strategy ADRs

> **Simulated.** The hotel group, its people and its budgets are simulated, and all data is synthetic. Independent portfolio project, Stage 13. Each record is a proposal to the simulated executive committee; "decided while owner away" marks choices the author made alone while writing this stage. Tags: `{Cnn}` measured or stated in an earlier stage ([evidence register](generated/evidence-register.md)) · `{P}` projection · `{A}` assumption · `{T}` target or policy · `{M}` output of the [cost model](generated/cost-model.md).

Ten decisions shape the strategy; an eleventh records how the explorer app is built. Each record gives the context, the decision, the alternatives, the trade-off accepted, and what would change it.

| ID | Decision | Status |
|---|---|---|
| ADR-S13-01 | Hub-and-spoke operating model | Proposed |
| ADR-S13-02 | Serve models through an API; stop self-hosting | Proposed |
| ADR-S13-03 | Adopt a gateway data plane; own the policy and the gate | Proposed |
| ADR-S13-04 | One primary provider, a contracted fallback | Proposed |
| ADR-S13-05 | Prompt caching on; no answer cache where a member's records are read | Proposed |
| ADR-S13-06 | No model change outside the gate; marks are never loosened to pass | Proposed |
| ADR-S13-07 | A person approves anything with money or guest impact | Proposed |
| ADR-S13-08 | Non-AI baseline first; templates for routine work | Proposed |
| ADR-S13-09 | Value is reported only when measured against a baseline | Proposed |
| ADR-S13-10 | Every number in these documents is checked by a script | Accepted (decided while owner away) |

## ADR-S13-01: Hub-and-spoke operating model

**Context.** Stage 12 began from apps each calling a provider on their own, with no shared limits or cost view. Stage 9 showed the largest gain came from fixing a workflow, which needs someone close to the work {C11}.

**Decision.** A central platform team owns the gateway, evaluation harness, gate, registry and standards. AI engineers embedded in business units own use cases. Details in [04](04-operating-model.md).

| Alternative | For | Against |
|---|---|---|
| Central team builds everything | One standard | Far from the workflow; becomes a queue |
| Fully embedded | Close to the business | Controls repeated or skipped per team |
| Outsource to a partner | Fast start | The evaluation sets and the judgment leave with the partner |

**Trade-off accepted.** Embedded engineers have two lines of reporting, which needs a clear RACI and a Head of AI who settles disputes.

**What would change it.** More than about five business units with their own engineers: then the hub needs a product manager per platform product and a formal guild.

## ADR-S13-02: Serve models through an API; stop self-hosting

**Context.** Stage 11 measured a self-hosted open-weight model on two GPUs against a rule fixed in advance.

**Decision.** API serving. Self-hosting work stops.

**Evidence.** 16 drafts out of 20 (80%) on one L4, with a false approval {C33}. On a faster GPU, 17 of 20 (85%) against a rule of 90%, with the same false approval {C35}. Cost 12× to 56× the API per case at 100 properties {C39} {P}. Stage 11's own decision record says the same: API serving wins this workload {C46}.

| Alternative | For | Against |
|---|---|---|
| Self-host on a faster or larger GPU | Data stays in-house | Speed improved and quality did not; cost is fixed whether or not requests arrive |
| Self-host a different model | Might pass | A new experiment with no evidence yet; not this year |
| Hybrid: self-host for some traffic | Residency for sensitive cases | Two systems to evaluate and run for a small team |

**Trade-off accepted.** Case text, redacted, goes to a provider under contract.

**What would change it.** A hard requirement that case text never leaves our infrastructure, or volume near Stage 11's projected break-even of about 450,000 cases a month {C40}. Either reopens it as a new test with a different model.

## ADR-S13-03: Adopt a gateway data plane; own the policy and the gate

**Context.** Stage 12 built a gateway to show and test each control. It is one process with in-memory state and no streaming or tool use, and its own ADR says a real company would adopt a proven gateway {C62}.

**Decision.** Buy or adopt the data plane. Keep the quota and budget policy, the model registry and the model-change pipeline as our own code behind a thin adapter.

**Evidence.** Three-year projection: $440,000 to harden ours against $144,500 to adopt one, from assumed engineer time {M} {A}. No vendor has been priced.

| Alternative | For | Against |
|---|---|---|
| Harden Stage 12's gateway | Full control; already understood | Engineer time better spent on evaluation and use cases |
| Buy an end-to-end platform including the gate | Least work | The pass marks and sealed sets are the part we must own |
| No gateway | Nothing to run | Leaves keys, budgets, failover and cost per team unsolved |

**Trade-off accepted.** A vendor dependency in the request path, with an exit plan ([07](07-vendor-and-data-strategy.md)).

**What would change it.** No vendor passing the security review, or a gateway whose added latency breaks a use case's target.

## ADR-S13-04: One primary provider, a contracted fallback

**Context.** Prompts, tools and evaluation sets are tuned to a model. A second model in production doubles evaluation work.

**Decision.** One provider and one alias per use case in normal running. A second provider is contracted for failover by quarter three and must pass the same gate.

**Evidence.** Mock only: with the primary down, the gateway answered 200 of 200 by failover and direct calls answered 0 of 200 {C56}.

| Alternative | For | Against |
|---|---|---|
| Single provider, no fallback | Simplest | An outage stops every assistant |
| Best model per use case across providers | Might gain quality | Contracts, reviews and evaluations multiply for a small team |
| Active-active across two providers | Resilience | Two sets of behaviour for staff to learn to trust |

**Trade-off accepted.** Some dependence on one provider's roadmap and prices.

**What would change it.** A fallback that cannot pass the gate (then the non-AI tool is the fallback), or a use case with a measured need only another provider meets.

## ADR-S13-05: Prompt caching on; no answer cache where a member's records are read

**Context.** Stage 9 measured both ideas before building either.

**Decision.** Prompt caching on for every agent loop, under Stage 9's four conditions {C16}. No answer cache in any workflow that reads a member's own records.

**Evidence.** 26.0% lower cost per case {C01} at 78 of 80 case success with 0 false approvals in all six runs {C02}. 0 of 910 look-alike pairs share a correct answer {C09}.

| Alternative | For | Against |
|---|---|---|
| Semantic answer cache | Skips model calls | Would return another member's answer to a look-alike question |
| No caching | Nothing to watch | Leaves a free saving on the table |

**Trade-off accepted.** The saving is small in dollars: $8.43 a month at 100 properties {C06} {P}. It is taken because it is free and reversible, not because it matters to the budget.

**What would change it.** A workflow of public questions with real repeat traffic: there an answer cache keyed by property and policy version may fit ([02](02-use-case-portfolio.md), U10).

## ADR-S13-06: No model change outside the gate; marks are never loosened to pass

**Context.** The first real gate run rejected a cheaper candidate whose accuracy was level.

**Decision.** Every model change follows the path in [04](04-operating-model.md). A pass mark changes only in a new registration before a new run.

**Evidence.** Accuracy 957 of 990 against 959 of 990 {C50}; cost $0.0209 against $0.1694 for the same gate requests {C53}; rejected at 87 of 90 on injection and 83 of 84 on safety {C51} {C54}.

| Alternative | For | Against |
|---|---|---|
| Promote on accuracy and cost | Cheaper at once | Ships a model that failed the safety set |
| Let the business owner overrule the gate | Flexibility | The gate then measures who argues best |
| Lower the marks to what models achieve | Something passes | The marks stop meaning anything |

**Trade-off accepted.** Slower model changes, and the uncomfortable fact that the incumbent misses the same marks (85 of 90 and 81 of 84) {C51} {C54}. Stage 12's follow-up read the stored answers and concluded that neither model meets the marks alone, so the platform needs guardrails around any model {C65}.

**What would change it.** Evidence that a mark is badly specified. Then it is re-registered in the open, as Stage 12 did with its exposure bound, and the old result stays recorded.

## ADR-S13-07: A person approves anything with money or guest impact

**Context.** Agents that can act are where AI risk becomes financial risk.

**Decision.** The model reads and proposes. Deterministic code decides eligibility and executes. A named person approves; recovery needs a second person.

**Evidence.** Without Stage 9's shared safeguards, 45 duplicate credits appeared; with them, a supervisor approving everything still could not execute 9 planted wrong proposals {C13}. Mock only: Stage 10's gate let 0/18 wrong recoveries through, of 17/18 requested {C21}.

| Alternative | For | Against |
|---|---|---|
| Auto-approve small amounts | Saves supervisor time | A threshold becomes the thing to attack |
| Auto-approve when the model is confident | Faster | Confidence is not correctness; the false approval looked complete |

**Trade-off accepted.** Supervisor time is the largest running cost of the assistants.

**What would change it.** Nothing this year. A later proposal would need a year of real-case evidence and a decision by the governance board.

## ADR-S13-08: Non-AI baseline first; templates for routine work

**Context.** Two stages found the same thing from different directions.

**Decision.** Every use case builds and measures a non-AI baseline before an AI arm. Routine work goes to templates filled by rules; the model handles the rest.

**Evidence.** Legacy 41, non-AI 71, AI 78 right out of 80 {C11}. Templates first matched the model on quality at $0.00056 a case against $0.00177 {C48}. Its one gap, a dropped question about another member, is closed by a revised rule in a second look (4/4), not yet on fresh cases {C49}.

| Alternative | For | Against |
|---|---|---|
| AI first, everywhere | One system | Pays for a model, and waits for one, on cases a rule can answer |
| Rules only | Cheapest, predictable | Leaves the messy cases to a person |

**Trade-off accepted.** Two paths to maintain and a routing rule that can be wrong.

**What would change it.** A false-routine rate the routing rule cannot hold down on real cases.

## ADR-S13-09: Value is reported only when measured against a baseline

**Context.** Every result so far is on synthetic cases.

**Decision.** The scorecard uses three states: measured, projected, not measured yet. Nothing is reported to the board as value until a pilot has measured it and finance has agreed it ([10](10-metrics-and-value.md)).

| Alternative | For | Against |
|---|---|---|
| Report projected savings | Easier to fund | The first missed projection costs more trust than the number earned |
| Report model metrics as value | Available today | Accuracy on synthetic cases is not a business result |

**Trade-off accepted.** A first-year case that rests on evidence quality and risk control, not on a savings figure.

**What would change it.** Nothing. Measured results replace projections as they arrive.

## ADR-S13-10: Every number in these documents is checked by a script

**Context.** Fourteen documents repeat figures from four earlier stages. One wrong digit in a board pack undoes the rest.

**Decision.** Each sourced number sits in `data/citations.json` with its file and the exact text around it. `tools/verify_numbers.py` checks the quotes against the source files and every tagged line against the registry. Projections come from `tools/cost_model.py`. A number with a unit and no tag fails the check.

| Alternative | For | Against |
|---|---|---|
| Careful proofreading | No tooling | Fails silently when a source changes |
| Link to sources only | Light | The sources are in other repositories; links would not resolve |

**Trade-off accepted.** Tags in the text, and one paragraph per line so the check can read it.

**What would change it.** Documents moving into a system with its own sourcing. It proved useful at once: Stage 11 published a new total while this stage was being written, and the check failed until the figure was updated.

## ADR-S13-11: The explorer app reads the documents; it holds no numbers of its own

**Context.** An executive asked to explore the strategy, not read fourteen documents. A second copy of the figures inside an app would drift from the checked documents the first time either changed.

**Decision.** The app reads the same files the documents are checked against: the data files, the Markdown tables in docs/02, 03 and 04, and the published cost model and ranker. It is built in this repository and published through the same export and refresh as the documents, so a refresh carries it rather than overwriting it. An audit compares its output with the stored generated tables; tests trace every number on every page; planted bugs prove each check fails when it should. No model call, no key, no analytics.

| Alternative | For | Against |
|---|---|---|
| Build the app in the public repository only | Quicker to start | The next refresh from this repository would overwrite or delete it |
| Copy the figures into the app | Simple code | A second set of numbers with no check |
| A static page on the portfolio site | No hosting | No sliders or filters without a build step the site does not have |

**Trade-off accepted.** The app breaks if a document's table changes shape, and the tests fail first; Markdown tables are parsed, so a row with the wrong number of cells stops the app rather than showing a wrong value. The number trace accepts any number written somewhere in the sources, so a right number in the wrong place needed its own slot check, found by a planted bug.

**What would change it.** The documents moving to a structured store, which the app would read instead of Markdown.

## Owner's decisions, 2026-11-30

Answers to the decisions listed in the session handoff. Items 3 to 6 are the author's recommendations, applied on the owner's instruction to apply and record them.

| # | Decision | Answer | What was done |
|---|---|---|---|
| 1 | EU AI Act classifications | Verify each against the official text, cite article and annex, check the current application dates, mark anything uncertain | [05](05-governance-and-responsible-ai.md) rewritten: provisions, amended dates (Annex III high-risk obligations from 2 December 2027), a basis per use case, and "needs legal review" where the text did not settle it. Checked against the Commission's AI Act Service Desk, which reproduces the consolidated text; not verified directly against EUR-Lex, which neither the automated reader nor the owner could open. The owner then decided to skip the EUR-Lex check |
| 7 | Legal review | No lawyer for a portfolio project: keep the labels and say plainly that this is not legal advice | Labels kept; [05](05-governance-and-responsible-ai.md) opens with the owner's not-legal-advice line and states its sources in the owner's words |
| 2 | Use-case scores; head counts at 20 and 100 properties | Keep as labelled assumptions; add low, base and high sensitivity | Sensitivity tables in [02](02-use-case-portfolio.md) and [06](06-budget-and-finops.md), generated by the tools, with tests |
| 3 | Merge the pull request | Leave it open until GitHub CI works, then merge on green | Nothing merged |
| 4 | Publish the case study | Not yet; decide once Stages 9 to 12 are on the site | [14](14-case-study-draft.md) stays a draft; nothing on the site was touched |
| 5 | Simulated people costs | Keep the three figures as fully-loaded US costs, salary × about 1.3, with the formula shown | In [06](06-budget-and-finops.md) and the cost model since the previous session |
| 6 | Portfolio standards not met (no Dockerfile, `.env.example`, video script, architecture document) | Accept for a documents repository with no app and no settings | Recorded here. The README's diagram shows how the numbers are checked |

## Decided while owner away

Routine choices made while writing this stage, recorded so the owner can overrule any of them.

| # | Choice | Why |
|---|---|---|
| 1 | Numbers are tagged in the text and checked by a script (ADR-S13-10) | "Cited by path" needs a check that can fail |
| 2 | The case-study page is a Markdown draft, not HTML | The site's pages need CSP hashes and a site sync; a draft should not touch the site |
| 3 | Link check is a small Python script locally; lychee is configured for CI | lychee is not installed, and Docker would load a shared laptop |
| 4 | Stage 1 and Stage 2 unit costs are cited as well as Stages 9 to 12 | The budget needs every live use case |
| 5 | Quarters are relative (Q1 to Q4), with no calendar dates | A simulated organisation has no start date |
| 6 | Use-case scores are the author's judgment, kept in `data/use_cases.json` | They are inputs to a discussion, labelled as such |
| 7 | Head counts at 20 and 100 properties are labelled assumptions | The scale decision in quarter four replaces them |
| 8 | Only Stages 1, 2, 3 and 9 to 12 are referenced | Those are the stages with stored results this strategy uses |
| 9 | "Head of AI" is used only as the simulated role the documents are written for | The author's title is Senior Software Engineer |
