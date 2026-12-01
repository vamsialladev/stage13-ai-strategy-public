# Twelve-month roadmap

> **Simulated.** The hotel group, its people and its budgets are simulated, and all data is synthetic. Independent portfolio project, Stage 13. Tags: `{Cnn}` measured or stated in an earlier stage ([evidence register](generated/evidence-register.md)) · `{P}` projection · `{A}` assumption · `{T}` target or policy · `{M}` output of the [cost model](generated/cost-model.md).

## The decision

**Platform and proof first, scale second.** Quarters one and two put every model call behind one gateway and one gate, and prove the three assistants on real cases at one property. Quarters three and four extend to the second property and decide, on evidence, whether to scale further. Quarters are relative to the programme's start; no calendar dates are set in this simulation.

## The year on one page

| Quarter | Theme | Ships | Stops |
|---|---|---|---|
| Q1 | Foundations | Gateway decision and first tenant; prompt caching on; governance board; Stage 10's one live run | Self-hosting; answer caching in claims workflows |
| Q2 | Prove it on real cases | Loyalty support pilot at one property; all three assistants behind the gateway; first full model change | Direct provider keys in apps |
| Q3 | Second property | Loyalty and guest drafts at both properties; template routing pilot; investigator in shadow mode | Manual model swaps of any kind |
| Q4 | Decide on scale | Scale decision for 20 properties; second-provider drill; year-two plan | Any pilot that has not met its metrics |

## Quarter one: foundations

| Milestone | Depends on | Exit criterion |
|---|---|---|
| Choose and adopt a gateway data plane ([13](13-decision-log.md), ADR-S13-03) | Security and procurement review ([07](07-vendor-and-data-strategy.md)) | The knowledge assistant calls models only through the gateway, with a budget and cost per team |
| Prompt caching on for loyalty support | Security sign-off on the provider's handling (Stage 9's condition 3) | First-week watch done; cost per case at or below the no-cache figure, $0.001723 {C03} |
| AI governance board formed; risk appetite adopted | Executive approval of [05](05-governance-and-responsible-ai.md) | First monthly review held; risk register has an owner per row |
| Stage 10's one live investigator run | Owner's go-ahead; price re-checked | Run complete inside its $3 cap, reported as measured whatever it shows {C23} |
| Intake process open | [04](04-operating-model.md) approved | First three requests triaged within five business days {T} |
| Baselines for the pilot | Loyalty operations lends two supervisors | Handoff cost and handling time measured on real cases for four weeks {T} |

## Quarter two: prove it on real cases

| Milestone | Depends on | Exit criterion |
|---|---|---|
| Loyalty support pilot, one property | Q1 baselines; a sealed set of real cases, labelled independently | Case success at or above the non-AI tool; zero false approvals; supervisors approve every adjustment |
| Guest request agent and loyalty support behind the gateway | The gateway supports streaming and tool use (Stage 12 names both as missing) | No app holds a provider key |
| First model change through the full path | Gate fixes from Stage 12: latency measured one call at a time; answer text kept for the synthetic safety set | One candidate goes through gate, shadow and canary at 5%, 25% and 50%, or is rejected with a record {C61} |
| AI literacy sessions for pilot staff | [09](09-change-management.md) | Every pilot user has completed the session before first use {T} |

## Quarter three: second property

| Milestone | Depends on | Exit criterion |
|---|---|---|
| Loyalty support and guest drafts at both properties | Q2 pilot met its metrics | Same marks held at the second property for six weeks {T} |
| Template routing pilot (U03) | The revised rule's privacy decline (4/4 in a second look, not a fresh held-out result) {C49}; template wording, the decline included, approved by loyalty operations | Not worse than the model-for-everything arm; no template drops part of a guest's question |
| Investigator in shadow mode (U09) | Q1 live run passed its registered thresholds | On-call engineers rate its diagnoses for one quarter; it proposes, nobody executes from it |
| Two workers per queue at scale-test load | Stage 11 measured one worker falling behind at the 100-property rate (p95 54 s) and two keeping up (p95 17.6 s) {C44}. With templates first, the one-worker median stayed at 1.5 s against 27.5 s {C64} | Queue wait inside target at the projected peak |

## Quarter four: decide on scale

| Milestone | Depends on | Exit criterion |
|---|---|---|
| Scale decision: stay at two properties, or plan for 20 | Two quarters of real-traffic metrics; the scorecard in [10](10-metrics-and-value.md) | A written decision with the measured unit costs and adoption, not projections |
| Second-provider failover drill | Multi-provider policy in [07](07-vendor-and-data-strategy.md) | Primary provider disabled in a drill; requests answered by the fallback, as the mock run showed (200 of 200) {C56} |
| ISO/IEC 42001 gap assessment | Governance records from three quarters | Gap list with owners; no certification is claimed |
| Guest-facing chat (U12): decide to start discovery or not | Safety marks held on real traffic for two quarters | A yes or no, recorded as an ADR |
| Year-two plan and budget | Quarterly budget reviews | Approved by the executive committee |

## What gets stopped, and when

| Stopped | When | Why |
|---|---|---|
| Self-hosted model experiments (U11) | Q1, day one | Failed the quality rule on two GPUs {C35}: 17 of 20 (85%) against 90% |
| Answer caching in claims workflows | Q1, day one | 0 of 910 look-alike pairs share a correct answer {C09} |
| Provider keys inside apps | End of Q2 | One place for budgets, failover and audit |
| Manual model swaps | End of Q2 | The gate exists; a swap outside it is an incident |
| Any pilot that missed its metrics | Each quarterly review | Kill criteria are binding ([02](02-use-case-portfolio.md)) |

## Dependencies that can sink the plan

1. **Real cases and independent labels.** Every claim so far is on synthetic cases. Without a labelled real set in Q1, Q2 proves nothing.
2. **Supervisor time.** The pilot needs supervisors to approve and to label. That time is the pilot's largest real cost.
3. **Gateway streaming and tool use.** Two of three apps need them before they can move.
4. **A second provider contract.** The Q4 drill needs it signed by Q3.

## How the roadmap changes

The roadmap is reviewed at each quarterly business review. A change needs an entry in the [decision log](13-decision-log.md). Dates move; exit criteria do not get easier.
