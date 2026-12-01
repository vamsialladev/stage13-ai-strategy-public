# Vendor and data strategy

> **Simulated.** The hotel group, its people and its budgets are simulated, and all data is synthetic. No vendor has been contacted, priced or contracted. Independent portfolio project, Stage 13. Tags: `{Cnn}` measured or stated in an earlier stage ([evidence register](generated/evidence-register.md)) · `{P}` projection · `{A}` assumption · `{T}` target or policy · `{M}` output of the [cost model](generated/cost-model.md).

## The decision

**One primary model provider behind our own gateway, with a second provider contracted for failover by quarter three.** We do not spread use cases across providers for its own sake. We make switching cheap instead: aliases, a gate, and evaluation sets that we own.

## Provider selection criteria

A provider is scored on these, in this order. The first three are pass or fail.

| # | Criterion | How we check |
|---|---|---|
| 1 | **Passes our gate** on our cases: safety, injection, output contract, accuracy | The model-change gate ([04](04-operating-model.md)). The first real run shows why this is first: accuracy was level at 957 of 990 against 959 of 990, and the candidate still failed {C50} |
| 2 | **Data terms**: no training on our data; retention we can set or zero; sub-processors listed | Contract and security review |
| 3 | **Residency** that meets the rules for the data in that use case | Data classification below |
| 4 | Reliability and published status history; rate limits that fit our peak | Shadow and canary measurements; contract |
| 5 | Latency for the use case | Measured through the gateway, one call at a time |
| 6 | Cost per unit of work, from measured tokens | The cost ledger. Token counts differ by model: 43% more input tokens for the same requests in one comparison {C63} |
| 7 | Deprecation policy and notice period | Model registry |
| 8 | Features we use: prompt caching, structured output, tool use | Smoke tests before any gate run |

Price is sixth on purpose. In the one real comparison the cheaper model cost $0.0209 against $0.1694 for the same requests and was rejected {C53}.

## Multi-provider policy

| Situation | Policy | Why |
|---|---|---|
| A use case in normal running | **One provider, one model alias** | Prompts, tools and evaluation sets are tuned to a model. Two models in production doubles the evaluation work for no user benefit |
| Failover | **Add a second provider** once any use case is one staff depend on all day | An outage should degrade, not stop. On mocks the gateway answered 200 of 200 requests by failover {C56} |
| A fallback model must | Pass the same gate as the primary, on the same cases | A fallback that fails safety marks is not a fallback |
| A new provider for one use case | Only when the gate shows a clear gain that use case needs | Otherwise it is a second contract to review for nothing |
| Self-hosting | **Not now.** Reopen only for a hard residency requirement | Failed the quality rule twice {C35}: 17 of 20 (85%) against 90% |
| When no fallback passes the gate | The use case's non-AI fallback is the failover | Stage 9 built the non-AI tool first for this reason |

**When one provider is right:** early, with few use cases, when the non-AI fallback is acceptable for a few hours. **When to add a second:** before any use case becomes the only way staff do a job, and no later than the quarter-four failover drill in the [roadmap](03-roadmap.md).

## Data classification and what may go where

| Class | Examples | May be sent to a model provider? | Logging |
|---|---|---|---|
| Public | Published policies, opening hours | Yes | Yes |
| Internal | Procedures, runbooks | Yes, under contract | Yes |
| Personal | Guest and member names, contact details, stay records | Only the fields the task needs, under a data contract, redacted where the task allows | Redacted before any write |
| Sensitive | Payment data, identity documents, health or access needs | **No.** Kept out of prompts by design | Never |

Member text in loyalty support is redacted before it reaches the provider, and the app stores no cached content. Stage 9's caching decision carries a security sign-off on this as a condition {C16}.

## Data contracts

Every use case has a one-page data contract, agreed by the business owner, the platform lead and privacy, before build:

1. **Sources:** which systems, which fields, who owns each.
2. **Purpose:** the one task the data is used for.
3. **Minimisation:** the fields the model receives, and why each is needed.
4. **Redaction:** what is masked before the model and before logs.
5. **Retention:** how long requests, drafts and logs are kept.
6. **Evaluation data:** how cases are made, who labels them, where the sealed set lives. Sealed sets never enter a prompt or a repository.
7. **Quality:** what the source system guarantees, and what the use case does when the data is missing or late.
8. **Change:** who is told before a field changes.

Stage 9 already keeps most of this as a data dictionary, a classification and a data-flow map; the contract puts it on one page with signatures.

## Data residency

- **Default:** personal data is processed in the region where the property operates, by a provider whose terms name that region {T}.
- **Before any property in a new jurisdiction goes live:** legal confirms the transfer basis and the provider's regions. This is a go-live condition, not a later clean-up.
- **Logs and evaluation data** follow the same rule as the data they came from.
- **If residency cannot be met by any provider that passes the gate:** that is the one case that reopens self-hosting, as a new project with its own quality bar.

## Exit plans

Written at signing and tested once a year.

| Dependency | Exit plan | Tested by |
|---|---|---|
| Primary model provider | Aliases point at the fallback; the gate has already passed it | The quarter-four failover drill |
| A model being retired | The registry warns ahead of the retirement date; the replacement goes through the gate | Deprecation report, monthly |
| Gateway data plane (bought) | Our policy and gate are our own code behind a thin adapter; the API contract is versioned | Contract test in CI |
| Evaluation tooling | Cases and labels are plain files we own | Restore from the repository |
| Any vendor holding our data | Export in an open format and certified deletion inside the contract's period | Procurement review |

## Procurement and security review checklist

A vendor that touches model traffic or guest data answers all of these before a contract.

### Data and privacy

- [ ] Is our data used to train or improve models? (Required: no.)
- [ ] Retention period for prompts and outputs; is zero retention available?
- [ ] Sub-processors, and notice of changes.
- [ ] Processing regions, and whether they can be fixed by contract.
- [ ] Deletion on request and at exit, with confirmation.
- [ ] A data processing agreement that names our use.

### Security

- [ ] Independent security attestation, current, with the report available under NDA.
- [ ] Encryption in transit and at rest; key management.
- [ ] Tenant isolation, including for any cache.
- [ ] Access controls and audit logs we can export.
- [ ] Breach notification period in the contract.
- [ ] Their own incident history, published.

### Reliability and change

- [ ] Published status history; service level and credits.
- [ ] Rate limits at our projected peak.
- [ ] Model deprecation notice period.
- [ ] Version pinning: can we hold a model version until our gate passes the next?

### Commercial

- [ ] Pricing for input, output and cached tokens; price-change notice.
- [ ] A spending cap we can set on their side as well as ours.
- [ ] Exit terms; no lock-in through proprietary formats.

### Responsible AI

- [ ] Their usage policy fits our use cases.
- [ ] Documentation of model limits and evaluations.
- [ ] Support for our obligations as a deployer ([05](05-governance-and-responsible-ai.md)).

A "no" on a required item ends the review. Security and legal each sign; the Head of AI is accountable ([04](04-operating-model.md), RACI).
