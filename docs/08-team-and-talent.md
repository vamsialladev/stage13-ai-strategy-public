# Team and talent

> **Simulated.** The hotel group, its people and its budgets are simulated, and all data is synthetic. No real person or hire is described. Independent portfolio project, Stage 13. Tags: `{Cnn}` measured or stated in an earlier stage ([evidence register](generated/evidence-register.md)) · `{P}` projection · `{A}` assumption · `{T}` target or policy · `{M}` output of the [cost model](generated/cost-model.md).

## The decision

**Start with three people and grow to six over four quarters, hiring for evaluation and judgment before hiring for model expertise.** The first hire after the Head of AI is a staff platform engineer; the second sits with loyalty operations. No research team, no data-science team for its own sake.

## Org design by phase

Head counts are assumptions for the simulated two-property group {A}. They give the 4.5 FTE-years used in [06](06-budget-and-finops.md).

| Phase | Quarter | Team | Hub | Spokes | What the team can do |
|---|---|---|---|---|---|
| 1 Foundations | Q1 | 3 | Head of AI; staff AI platform engineer | AI engineer with loyalty operations | Gateway decision; one use case behind it; governance running |
| 2 Proof | Q2 | 4 | + evaluation and quality engineer | same | Real-case pilot with independent labels; first full model change |
| 3 Second property | Q3 | 5 | same | + AI engineer with guest services | Two business units served; investigator in shadow |
| 4 Scale decision | Q4 | 6 | + AI product manager | same | Intake at pace; value tracking; year-two plan |

Beyond two properties the hub grows slowly and the spokes grow with business units, not with properties {A}. Platform on-call needs at least four people who can carry it; until then it is business hours with a named backup ([04](04-operating-model.md)).

## Roles and levels

| Role | Level | Owns | Reports to |
|---|---|---|---|
| Head of AI | Director or VP | Strategy, portfolio, governance board, budget, kill decisions | Chief Operating Officer |
| Staff AI platform engineer (platform lead) | Staff | Gateway, model-change gate, registry, cost ledger, platform on-call | Head of AI |
| Evaluation and quality engineer | Senior | Evaluation harness, sealed sets, label quality, gate reports | Platform lead |
| AI engineer, embedded | Senior | One business unit's use cases end to end: baseline, build, evaluation cases, pilot | Head of AI, with a dotted line to the business owner |
| AI product manager | Senior | Intake, discovery, adoption, value tracking | Head of AI |
| Business owner (not in the team) | Director | The use case's outcome, its pass marks, its kill switch | Their own line |

Three partner roles are part of the model and sit elsewhere: a security engineer, a privacy and legal counsel, and a finance partner. Each has a seat on the governance board.

### What each level means here

- **Senior:** owns a use case or a platform component end to end, including its evaluation and its on-call.
- **Staff:** owns a system that other teams depend on, sets its standards, and can say no to a release.
- **Head of AI:** owns the portfolio and the risk; accountable for every kill decision.

## Hiring sequence, and why this order

1. **Head of AI.** Someone must own the portfolio and the governance before anything is built.
2. **Staff AI platform engineer.** Every use case depends on the gateway and the gate. Stage 12 found a design bug while building (one circuit breaker per provider would have let a bad canary take healthy models out of rotation); this is staff-level work.
3. **Embedded AI engineer, loyalty operations.** The most complete evidence is here, and Stage 9 showed the largest gain came from fixing the workflow, not from the model {C11}.
4. **Evaluation and quality engineer.** Before the first real-case pilot. Stage 12's lesson was that a candidate scoring 60/60 on its own cases scored 19/40 on sealed ones {C59}; independent evaluation is a job, not a side task.
5. **Embedded AI engineer, guest services.**
6. **AI product manager.** Once intake volume justifies it. Until then the Head of AI does this work.

Not hired in year one: research scientists, a GPU infrastructure engineer (self-hosting is stopped), prompt specialists as a separate role.

## Interview loop

One loop for engineers, with a different weighting per role. Five conversations, each with a written rubric agreed before the first candidate {T}.

| # | Session | What it tests | Signal we want |
|---|---|---|---|
| 1 | Past work, in depth | Ownership and honesty | Can describe a result that was worse than hoped, and what they did about it |
| 2 | Evaluation design | Measurement judgment | Given a use case, proposes a baseline, a held-out set, pass marks before the run, and names how the result could fool them |
| 3 | System design | Engineering | A human-approved agent workflow: where the model proposes, where code decides, idempotency, failure and rollback |
| 4 | Working session with messy data | Practical skill | Reads real-looking logs or cases, finds the measurement bug before blaming the model |
| 5 | Stakeholder conversation | Working with the business | Explains a no to an operations director in plain language, and offers what they can do instead |

Rules for the loop:

- The same questions and rubric for every candidate for a role; written feedback before the debrief; no feedback sharing between interviewers before it is written.
- A take-home is optional and capped at two hours; candidates may bring past work instead.
- Candidates may use AI tools in sessions 3 and 4, and are asked how they checked the output.
- For the Head of AI role, add a portfolio session (prioritise ten candidates, kill two) and a board session (present a rejected model change to non-technical executives).
- No AI screening of applicants ([02](02-use-case-portfolio.md), U14). People read applications.

## Upskilling the engineering team

| Skill | How | Check |
|---|---|---|
| Evaluation and pre-registration | Each engineer writes one registration and has it reviewed before a run | A registration merged before its first result |
| The gate and its runbooks | Each engineer runs a rollback drill on mocks | Drill recorded |
| On-call | Shadow one rotation before carrying the pager | Sign-off by the platform lead |
| Security: injection, data handling | Red-team session each quarter on our own use cases | New cases added to the gate |
| The business | Two days a quarter sitting with the business unit they serve {T} | Notes shared at the portfolio review |

## AI literacy for non-engineers

Staff who use or oversee these systems need enough understanding to use them well and to know when not to trust them. Where the EU AI Act applies, Article 4 asks deployers to take measures that support AI literacy; it does not require certifying any individual ([05](05-governance-and-responsible-ai.md)).

| Audience | What they learn | Format | Before |
|---|---|---|---|
| Frontline staff using an assistant | What it does and does not know; how to read a citation; when to reject, edit or escalate; that they are accountable for what they send | One hour, on their own cases, with their supervisor | First use |
| Supervisors and approvers | What an approval means; how a wrong proposal can look complete; planted wrong proposals in practice | Ninety minutes with drills | First approval |
| Business owners | Pass marks, kill criteria, the kill switch, reading the scorecard | Half a day | Pilot start |
| Executives | The six findings, the risk appetite, how to read a gate result | One hour, with the [board pack](12-board-pack.md) | Roadmap approval |
| Legal, security, finance partners | Data flows, the gate, the cost ledger | Half a day, role-specific | First review |

The approver training exists because of one measured case: a self-hosted model proposed crediting two real stays, both on the member's account, and one was not owed {C34}. A complete-looking proposal is the dangerous kind.

## Retention and continuity

- Two people can perform every platform duty; runbooks are tested by someone who did not write them.
- Pre-registrations, decisions and results live in repositories, not in people's heads.
- Embedded engineers rotate between business units after about a year, by choice, to spread knowledge {A}.
