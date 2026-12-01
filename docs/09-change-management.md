# Change management and adoption

> **Simulated.** The hotel group, its people and its budgets are simulated, and all data is synthetic. No real stakeholder was interviewed. Independent portfolio project, Stage 13. Tags: `{Cnn}` measured or stated in an earlier stage ([evidence register](generated/evidence-register.md)) · `{P}` projection · `{A}` assumption · `{T}` target or policy · `{M}` output of the [cost model](generated/cost-model.md).

## The decision

**Roll out by workflow, with the people who do the work, and measure adoption as carefully as accuracy.** A tool that staff route around has no value however well it scores. Each rollout starts with the non-AI improvements, because those help on day one and earn the trust the AI step needs.

## Stakeholder map

Stage 9 assumed 6 agents and 2 supervisors in loyalty support {C14}; other team sizes are not specified in this simulation.

| Stakeholder | What they care about | What worries them | What we ask of them | How we keep them informed |
|---|---|---|---|---|
| **Operations** (VP Operations, property managers) | Faster, more consistent answers; fewer escalations | A tool that slows the desk at a busy time | A named owner per use case; staff time for the pilot | Monthly portfolio review; scorecard |
| **Loyalty** (Director of Loyalty Operations) | Correct points, fewer repeat contacts | Over-crediting; members told the wrong thing | Supervisors to approve and to label cases | Weekly during the pilot, then monthly |
| **Legal and privacy** | Lawful use of guest data; correct classification | A use case drifting in scope; a provider's terms | Review at intake and at every scope change | Governance board; data contracts |
| **Security** | No new path to data or systems | Prompt injection; keys spread across apps | Provider review; a seat on the board | Gateway audit logs; incident register |
| **Finance** | Spend inside caps; value that is real | Savings claimed and never seen | A finance partner at the quarterly review | Cost ledger; value scorecard |
| **Frontline staff** (agents, front desk, supervisors) | Less retyping; confidence in what they send | Being replaced; being blamed for the tool's mistake | Honest feedback; rejecting bad drafts | Team briefings; a feedback button; their supervisor |
| **Executive committee** | Value, risk, reputation | An incident in the press | Decisions on the roadmap and risk appetite | Quarterly board pack |
| **Guests and members** | A right answer, soon | Talking to a machine without knowing | Nothing: they are not asked to change anything this year | A notice only if a guest-facing use ever starts |

## What we say to frontline staff

Said by their own manager, early, and kept true:

1. **You approve; it drafts.** Nothing is sent or credited without you.
2. **You can always say no.** Reject, edit, escalate, or use the tool without the AI step.
3. **You are not blamed for rejecting a draft.** Rejections are how it improves.
4. **This is about the messy cases and the retyping.** Stage 9's main gain from AI was fewer handoffs, not fewer people {C12}.
5. **We will tell you what we measure**, and show you the results, including where it did worse.

We do not promise that roles will never change. We promise that changes will be discussed with the people affected before they happen.

## Communication plan

| When | Audience | Message | Channel | Owner |
|---|---|---|---|---|
| Before discovery | The team whose workflow is studied | Why we are looking, what we will measure, what we will not do | Team meeting, with their manager | Business owner |
| Before the pilot | Pilot users and supervisors | What changes Monday; how to reject and escalate; who to call | Training session ([08](08-team-and-talent.md)) | Embedded engineer and supervisor |
| Weekly during the pilot | Pilot users | What you told us; what we changed; one number | Five minutes in the team briefing | Supervisor |
| End of pilot | The business unit | Results as measured, good and bad; the decision | Written note and a session | Business owner |
| Monthly | All business owners | Portfolio decisions; incidents and what changed | Portfolio review notes | Head of AI |
| Quarterly | Executive committee | Scorecard, risks, decisions needed | [Board pack](12-board-pack.md) | Head of AI |
| On any S1 or S2 incident | Affected staff and their managers | What happened, what we did, what changes | Direct, the same day | Business owner and Head of AI |

## Training

Covered in [08](08-team-and-talent.md): an hour for users on their own cases, ninety minutes with drills for approvers, half a day for business owners. Three rules:

- Training happens **before first use**, in the team's own workflow, with their supervisor in the room.
- Each team has a **champion**: a respected user with time set aside, who is the first call and the voice of the team at the portfolio review.
- Training includes **the tool being wrong**. Staff see a planted wrong proposal and practise rejecting it.

## Feedback loops

| Loop | What is captured | Who acts | How fast |
|---|---|---|---|
| Per draft | Accepted, edited or rejected; a reason on rejection | Embedded engineer reviews weekly | Weekly {T} |
| Per week | The champion's top three problems | Embedded engineer and supervisor | Reply at the next briefing {T} |
| Per incident | Blameless review | Governance board | Ten business days {T} |
| Per quarter | Short staff survey: is it useful, do you trust it, what would you stop | Business owner and Head of AI | Results shared with the team |
| Rejected drafts | Become evaluation cases, after review | Evaluation engineer | Next gate run |

Staff must see their feedback change something. The weekly "what you told us; what we changed" is the most important item in the plan.

## Adoption metrics

Targets are set per use case at pilot start, from the baseline, and written into its registration {T}. None is measured yet.

| Metric | What it tells us | Read with |
|---|---|---|
| Active users ÷ eligible users, weekly | Are people using it at all | Team size |
| Share of eligible cases where a draft was requested | Is it part of the workflow, or an occasional toy | Case mix |
| Draft outcome: accepted as is, edited, rejected | Is it useful; is trust calibrated | A very high accept rate needs checking as much as a low one |
| Time from draft to approval | Does review take real time | Planted-proposal drills |
| Override and escalation rate | Is the fallback used | Incident register |
| Staff survey: useful, trusted | Sentiment | Rejection reasons |
| Use of the non-AI path | Are people routing around it | Rejection reasons |

**Adoption floor.** A use case whose weekly active share stays under its registered floor for two quarters is reviewed for a kill ([02](02-use-case-portfolio.md)).

**The metric to distrust most** is a rising accept rate with falling review time. That is what over-trust looks like, and it is the condition under which a complete-looking wrong proposal gets through ([05](05-governance-and-responsible-ai.md), R10).

## Risks to adoption

| Risk | Sign | Response |
|---|---|---|
| The tool is slower than doing it by hand | Staff stop requesting drafts at busy times | Template routing for routine cases; in Stage 11's sealed runs it cut the median wait for a draft from 9.95 s to 1.05 s {C64} |
| Drafts need heavy editing | High edit rate with long edits | Fix the workflow and the templates first; then the prompt |
| Staff fear for their jobs | Low survey trust; rumours | Managers say the five things above, and keep saying them |
| A visible mistake early | One story repeated | Tell the team what happened and what changed, the same day |
| Managers measure staff by AI use | Gaming the numbers | Adoption metrics are never an individual's performance measure |
