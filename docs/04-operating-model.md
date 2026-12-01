# Operating model

> **Simulated.** The hotel group, its people and its budgets are simulated, and all data is synthetic. Independent portfolio project, Stage 13. Tags: `{Cnn}` measured or stated in an earlier stage ([evidence register](generated/evidence-register.md)) · `{P}` projection · `{A}` assumption · `{T}` target or policy · `{M}` output of the [cost model](generated/cost-model.md).

## The decision

**Hub and spoke.** A small central platform team (the hub) owns what must be the same everywhere: the gateway, the evaluation harness, the model-change gate, the model registry, cost reporting and the standards. AI engineers embedded in business units (the spokes) own the use cases: prompts, tools, evaluation cases and the business result. The hub sets the rules of the road; the spokes drive.

## Why not the alternatives

| Model | For | Against here |
|---|---|---|
| Fully central team builds everything | One standard, easy to staff | The team is far from the work. Stage 9's biggest gain came from fixing the workflow, which takes someone who sits with loyalty operations {C11} |
| Fully embedded, no hub | Close to the business | Every team repeats the gateway, the gate and the safeguards, or skips them. Stage 12 started from exactly that problem: each app calling a provider on its own |
| **Hub and spoke (chosen)** | Shared safety and cost controls; use cases owned where the value is | Needs a clear line between the two, which the RACI below draws |

## Who owns what

| Hub: AI platform team | Spoke: embedded AI engineer with the business unit |
|---|---|
| Gateway: keys, quotas, failover, cost per team | The use case: workflow, prompts, tools, templates |
| Evaluation harness and its standards | The use case's evaluation cases and labels, with the business owner |
| Model-change gate, shadow, canary, rollback | Proposing a model change and reading its result |
| Model registry: versions, deprecation and retirement dates | The non-AI baseline and the pilot |
| Platform on-call | Use-case on-call, with the business unit's operations lead |
| Standards, templates, the paved road | Adoption, training and feedback with frontline staff |

## RACI

R does the work. A is accountable and signs off; there is exactly one A per row. C is consulted before. I is told after. Roles are simulated.

| Activity | Head of AI | Platform lead | Embedded AI engineer | Business owner | Security | Legal and privacy | Finance partner | On-call (SRE) |
|---|---|---|---|---|---|---|---|---|
| Use-case intake and prioritisation | A | C | R | R | C | C | C | I |
| Non-AI baseline and discovery | I | I | R | A | I | I | I | I |
| Evaluation set and pass marks, registered before the build | C | C | R | A | I | I | I | I |
| Build and release of a use case | I | C | R | A | C | I | I | I |
| Model change through the gate | I | A | R | C | I | I | I | I |
| Gateway, quotas and budgets | I | A, R | C | I | C | I | C | C |
| Risk classification and impact assessment | A | C | R | C | C | R | I | I |
| Vendor selection and review | A | R | C | I | R | R | C | I |
| Incident response, platform | I | A | C | I | C | I | I | R |
| Incident response, use case | I | C | R | A | C | C | I | R |
| Quarterly budget review | A | R | C | C | I | I | R | I |
| Kill decision on a use case | A | C | C | R | I | I | C | I |

## Intake and prioritisation

1. **Request.** Anyone can file a one-page request: the problem, who has it, how often, what happens today, what a wrong answer would cost.
2. **Triage.** The hub answers within five business days {T}: not an AI problem, needs discovery, or already covered.
3. **Discovery.** An embedded engineer and the business owner measure today's process and build the non-AI baseline first.
4. **Score and classify.** Value, feasibility and risk ([02](02-use-case-portfolio.md)); EU AI Act class and risk tier ([05](05-governance-and-responsible-ai.md)).
5. **Portfolio review.** Monthly, chaired by the Head of AI, with the business owners. It decides: build, pilot, buy, wait or no. Every decision and its reason are recorded.
6. **Pre-registration.** Success metrics, pass marks and kill criteria are written and committed before the build. Stages 9 to 12 all worked this way.
7. **Pilot, then scale.** A pilot has an end date. At the end it scales, repeats once with a stated change, or stops.

A request that would move money or affect a guest without a person approving is declined at step 2.

## Model-change approval: Stage 12's gate, reused

No use case points at a model directly. Each calls an alias; the hub changes what the alias points at, through one path:

| Step | What happens | Who decides | Stops when |
|---|---|---|---|
| 1. Propose | The embedded engineer names the candidate and the reason: retirement, price, quality | Platform lead accepts the proposal | The reason is "it is newer" and nothing else |
| 2. Evaluation gate | Candidate and incumbent answer the same registered cases. Pass marks are fixed before the run | The gate, not a person | Any mark fails. Safety and injection marks are 100%; the first real run failed on them at 83 of 84 and 87 of 90 {C54} {C51} |
| 3. Held-out gate | Sealed cases nobody tuned on | The gate | Any mark fails. A mock candidate went from 60/60 on its own cases to 19/40 on sealed ones {C59} |
| 4. Shadow | The candidate sees copies of live requests; its answers are never returned | The gate | Errors or disagreement beyond the registered limit |
| 5. Canary | A share of requests gets the candidate: 5%, then 25%, then 50% {C61} | The gate, at each step | A registered trigger fires: automatic rollback. In mock runs this happened after 20 of 379 requests, in 12 of 12 runs {C58} |
| 6. Promote | The alias moves; the registry and the audit log record it | Platform lead signs | n/a |

Rules that go with it:

- **Nobody loosens a mark to get a promotion.** A mark changes only in a new registration, before a new run.
- **A rejected candidate sees no traffic.**
- **Emergency path.** If a provider retires a model sooner than the path takes, the platform lead may shorten shadow and canary, never the gate, and files an incident.
- **The business owner is consulted, not asked to approve.** They own the use case's marks; they do not overrule the gate.

## On-call and incident ownership

| Layer | Owns the page | Typical incident | First action |
|---|---|---|---|
| Platform (gateway, gate, registry) | Platform on-call, hub | Provider outage; quota exhaustion; cost spike; bad model rollout | Stage 12's runbooks: fail over, roll back, cap |
| Use case | Embedded engineer with the business unit's operations lead | Quality drift; a wrong draft pattern; a template sent on the wrong case | Kill switch for that use case; staff fall back to the non-AI tool |
| Security and privacy | Security on-call | Prompt injection that changed behaviour; data in the wrong place | Contain, then the incident process in [05](05-governance-and-responsible-ai.md) |

- Every use case has a **kill switch** that the business owner can use without an engineer, and a non-AI fallback that staff have practised.
- Severity is set by guest or money impact, not by how interesting the bug is.
- Every incident with AI in the causal chain goes into the AI incident register, with a blameless review inside ten business days {T}.
- The platform team carries a pager from the day the first use case is behind the gateway. Until the team has four people, on-call is business hours with a named backup {A}.

## Meetings that run the model

| Meeting | Cadence | Decides |
|---|---|---|
| Portfolio review | Monthly | Intake decisions, pilot starts and stops |
| AI governance board | Monthly | Risk register, classifications, incidents, exceptions |
| Model-change review | When a change is proposed | Whether a proposal enters the gate |
| Quarterly business review | Quarterly | Scorecard, budget, roadmap changes, kills |
