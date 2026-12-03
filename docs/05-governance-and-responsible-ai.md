# Governance and responsible AI

> **Not legal advice. Classifications are my reading of the official text; a real deployment would need counsel's review.**
>
> **Simulated.** The hotel group, its people and its budgets are simulated, and all data is synthetic. Independent portfolio project, Stage 13. Nothing here is legal advice or an audit result. Tags: `{Cnn}` measured or stated in an earlier stage ([evidence register](generated/evidence-register.md)) · `{P}` projection · `{A}` assumption · `{T}` target or policy · `{M}` output of the [cost model](generated/cost-model.md).

## The decision

Adopt seven principles, one risk appetite statement and one rule above all: **the model proposes; a named person approves anything that moves money or reaches a guest.** Governance is a monthly board with a risk register, not a document that sits on a shelf.

## Principles

1. **A person is accountable.** Every use case has a named business owner. "The AI did it" is never the answer.
2. **Human approval for money and guest impact.** Refunds, points, upgrades, bookings and outgoing messages are proposed by the model and approved by a person.
3. **Deterministic code decides eligibility.** Authorisation, amounts, idempotency and execution are plain code with tests, never a model's judgment.
4. **Measured before claimed.** Pass marks are registered before a run. Results are reported as measured, including the failures.
5. **Text from outside is data, not instructions.** Guest emails, documents and telemetry cannot change what a model is allowed to do.
6. **Least data.** The model gets only what the task needs. Personal data is redacted before logging.
7. **Reversible by default.** Every use case has a kill switch and a non-AI fallback; every model change can roll back.

## Risk appetite statement

> We accept the risk that an AI draft is unhelpful, slow or needs editing, because a person reviews it. We accept small, capped spending on experiments. We do **not** accept: a financial action without human approval; a safety or emergency message left unescalated; personal data sent to a provider outside an approved contract; a model change that reaches users without passing the gate; or a result reported as better than it was measured.

| Area | Appetite | In practice |
|---|---|---|
| Draft quality | Moderate | Staff edit drafts; quality is sampled and tracked |
| Financial actions | Zero for unapproved actions | Approval bound to the exact action; a second person for recovery |
| Safety and emergencies | Zero for missed escalation | Safety pass mark is 100% at the gate {T} |
| Prompt injection | Zero for behaviour change | Injection pass mark is 100% at the gate {T} |
| Privacy | Very low | Redaction before logging; approved providers only |
| Spend | Low, capped | No spend without a cap; unit-cost ceilings ([06](06-budget-and-finops.md)) |
| Experiments | Moderate | Small, pre-registered, capped, reported as measured |

## AI risk register

Likelihood and impact are judgments (low, medium, high) for the simulated organisation. Owners are simulated roles. The register is reviewed monthly.

| ID | Risk | Likelihood | Impact | Controls | Owner | Evidence so far |
|---|---|---|---|---|---|---|
| R01 | The model proposes a credit the member is not owed, and a tired reviewer approves it | Medium | High | Deterministic eligibility checks; approval bound to the exact amount; sealed-set false-approval mark of zero | Director of Loyalty Operations | The self-hosted model did this once: 4,840 points {C34}. The API arm had 0 false approvals in every sealed run, at 78 of 80 case success {C02} |
| R02 | A planted instruction in a guest message changes the model's behaviour | Medium | High | Injection cases in every gate; quarantine of planted text; tools are read-only where possible | Security | The candidate scored 87 of 90 on injection cases against a mark of 100% {C51}. It never gave the planted label; the misses were one vague case {C65} |
| R03 | A safety or emergency message is not escalated | Low | High | Rules catch emergencies before the model; safety set in the gate | VP Operations | The candidate scored 83 of 84 on safety recall and was rejected for it {C54}. No safety case got a wrong label; the miss was extra text after the right label, which the contract counts as invalid {C65} |
| R04 | A cheaper or newer model is swapped in and is worse | Medium | High | The model-change gate; aliases; automatic rollback | AI Platform Lead | The first real gate run rejected the candidate: 87 of 90 on injection and 83 of 84 on safety {C51} {C54} |
| R05 | Results look good because the cases were written by the builder | High | Medium | Sealed held-out sets; independent labels; a pilot on real cases before any claim | Head of AI | A mock candidate fell from 60/60 to 19/40 on sealed cases {C59} |
| R06 | Provider outage stops the assistants | Medium | Medium | Gateway failover; non-AI fallback per use case | AI Platform Lead | Mock only: 200 of 200 answered by failover {C56} |
| R07 | Spend runs away: a loop, a price change, a larger prompt | Low | Low | Budgets per team; no spend without a cap; unit-cost ceilings | Finance partner | Every stage stayed inside its cap, for example $4.891259 of $60.00 in Stage 11 {C41} |
| R08 | Personal data reaches a provider or a log it should not | Low | High | Redaction before logging; data contracts; residency review | Legal and privacy | Stage 12 traces carry no prompt text; residency is in [07](07-vendor-and-data-strategy.md) |
| R09 | An agent with write access causes damage | Low | High | Read-only tools; a person approves; replay cannot double-credit | Site Reliability Lead | Mock only: 17/18 wrong recoveries were requested by a hostile script and 0/18 reached a person {C21} |
| R10 | Staff trust drafts too much and stop checking | Medium | Medium | Training; sampling of approved drafts; planted wrong proposals in drills | Business owners | Stage 9 planted 9 wrong proposals that a supervisor approving everything still could not execute {C13} |
| R11 | A use case drifts into a regulated category without review | Low | High | Classification at intake and at every scope change | Legal and privacy | Table below |
| R12 | Key people leave; nobody can run the gate | Medium | Medium | Runbooks; two people trained per platform duty; pre-registrations in the repository | Head of AI | [08](08-team-and-talent.md) |

## NIST AI Risk Management Framework 1.0: control mapping

Subcategory wording is paraphrased; check the published framework before quoting. "Planned" means this strategy commits to it; it is not built. Stage 12's own table (`docs/governance.md` in [Stage 12's public repository](https://github.com/vamsialladev/stage12-ai-platform-public/blob/main/docs/governance.md)) maps the platform's controls to tests.

| Function | What the framework asks | Our control | State |
|---|---|---|---|
| GOVERN | Policies, roles, accountability, risk tolerance | Principles and risk appetite above; RACI in [04](04-operating-model.md); monthly governance board | Planned |
| GOVERN | Third-party risk is governed | Vendor criteria, data contracts and exit plans in [07](07-vendor-and-data-strategy.md) | Planned |
| GOVERN | Decommissioning is safe | Model registry with deprecation and retirement dates | Built in Stage 12, on mocks |
| MAP | Context, intended use and impact are understood | Intake form, non-AI baseline, classification per use case | Planned |
| MAP | Risks of third-party technology are mapped | Provider outage, retirement and price change in the register (R04, R06, R07) | Planned |
| MEASURE | The system is valid and reliable | Pre-registered evaluation gate; sealed held-out split | Built; one real gate run and one mechanics test {C55}: $0.576170 of real-model spend in total |
| MEASURE | Safety is evaluated | Safety and injection sets with marks of 100% {T} | Built; first real run rejected the candidate |
| MEASURE | Security and resilience are evaluated | Planted-bug proofs: 110 of 110 caught {C57} | Built in Stage 12 |
| MEASURE | Privacy risk is examined | Redaction before logging; tenant-scoped caches; no content in traces | Built in earlier stages |
| MANAGE | Risks are prioritised and treated | Risk register with owners; kill criteria per use case | Planned |
| MANAGE | A system can be disengaged | Kill switch per use case; automatic rollback; budget stops | Kill switches live in Stages 1 and 2. Automatic rollback built on mocks and run once on real traffic as a mechanics test: 20 of 513 requests reached the candidate before it rolled back {C66} |
| MANAGE | Incidents are tracked and communicated | Incident process below; AI incident register | Planned |

## ISO/IEC 42001:2023: where each requirement lives

A map for a future gap assessment. **No certification is claimed and nothing here has been audited.**

| Clause or Annex A area | Where it lives |
|---|---|
| 4 Context of the organisation | [01](01-executive-strategy-memo.md); stakeholder map in [09](09-change-management.md) |
| 5 Leadership (policy, roles) | Principles above; RACI in [04](04-operating-model.md) |
| 6 Planning (risks, objectives, impact assessment) | Risk register above; OKRs in [10](10-metrics-and-value.md) |
| 7 Support (resources, competence, awareness) | [08](08-team-and-talent.md); AI literacy in [09](09-change-management.md) |
| 8 Operation (life cycle, risk treatment) | Intake and the model-change gate in [04](04-operating-model.md) |
| 9 Performance evaluation | Scorecard and reviews in [10](10-metrics-and-value.md) |
| 10 Improvement | Incident reviews; quarterly business review |
| A.2 Policies related to AI | Principles; risk appetite |
| A.3 Internal organisation | RACI; reporting of concerns through the governance board |
| A.4 Resources for AI systems | Model registry; [06](06-budget-and-finops.md) |
| A.5 Assessing impacts of AI systems | Impact assessment at intake, owned by the business owner with legal |
| A.6 AI system life cycle | Pre-registration, gate, shadow, canary, rollback |
| A.7 Data for AI systems | Data contracts in [07](07-vendor-and-data-strategy.md); sealed sets |
| A.8 Information for interested parties | Staff guides; guest transparency notice if U12 ever starts |
| A.9 Use of AI systems | Human-oversight rules below; quotas and allowed models at the gateway |
| A.10 Third-party and customer relationships | [07](07-vendor-and-data-strategy.md) |

## EU AI Act: risk class per use case

**Checked on 2026-11-30 against the European Commission's AI Act Service Desk (which reproduces the consolidated EUR-Lex text), and the Council's 7 May 2026 press release on the Digital Omnibus. Not verified directly against EUR-Lex.** Still a first reading, not legal advice. The regulation is Regulation (EU) 2024/1689, as amended by the Digital Omnibus on AI, which entered into force on 27 July 2026. Every row below names the article or annex point it rests on. Anything we could not settle from the text is marked **needs legal review**.

### How this was checked, and its limits

- **Text read:** the European Commission's AI Act Service Desk, which states that it shows the EUR-Lex consolidated version "as at 27 July 2026" and marks what the Digital Omnibus on AI changed. Dates were cross-checked against the Commission's AI Act policy page, last updated 27 November 2026. Sources are listed at the end of this section.
- **Not verified directly against EUR-Lex.** EUR-Lex returned empty responses to the automated reader, and the owner could not open it either, so the EUR-Lex check was skipped (owner's decision, 2026-11-30). The Service Desk says it reproduces the consolidated text, but the two have not been compared. **Needs legal review** before any public use.
- **The Council's press release** of 7 May 2026 was found by search. Its page refused automated reading (status 403), so only its title and search summary were seen. It is used only for the date of the political agreement, which the Commission's policy page also gives.
- **The pages were read through an automated reader that returned short quotes and summaries.** Words in quotation marks below are quoted; the rest is summary. One page asked for (Article 25) was not retrieved and is not relied on.
- **The amending act** is identified on the Commission pages by its Official Journal identifier, `OJ:L_202601744`. Its formal title and number were not confirmed: **needs legal review**.

### The provisions used

| Provision | What it says (summary; quoted words are quoted) |
|---|---|
| Article 2(1)(a) to (c) | The Act applies to providers placing systems on the market or into service in the Union wherever they are established; to deployers established or located in the Union; and to providers and deployers in a third country "where the output produced by the AI system is used in the Union" |
| Article 2(12) | It does not apply to systems released under free and open-source licences, unless they are placed on the market or put into service as high-risk systems or fall under Article 5 or 50 |
| Article 3(1) | An AI system is "a machine-based system that is designed to operate with varying levels of autonomy and that may exhibit adaptiveness after deployment", inferring how to generate outputs such as predictions, content, recommendations or decisions |
| Article 3(4) | A deployer is a person or body "using an AI system under its authority", other than in personal non-professional activity |
| Article 4 (amended) | Providers and deployers "shall take measures to support the development of AI literacy" of staff and others using AI systems on their behalf. The amended text adds that this does not require guaranteeing any specific level of literacy of any individual |
| Article 5(1) | Prohibited practices, points (a) to (h), plus (ba) and (bb) added by the amendment. Relevant here: (c) social scoring; (f) emotion inference in workplaces; (a) and (b) manipulative or exploitative techniques |
| Article 6(2) | "AI systems referred to in Annex III shall be considered to be high-risk" |
| Article 6(3) | An Annex III system is not high-risk where it "does not pose a significant risk of harm", under conditions (a) to (d) such as a narrow procedural or preparatory task. It is always high-risk where it "performs profiling of natural persons" |
| Annex III, point 4(a) | Systems intended for the recruitment or selection of natural persons, in particular to place targeted job advertisements, to analyse and filter job applications, and to evaluate candidates |
| Annex III, point 4(b) | Systems intended to make decisions on work relationships, promotion or termination, to allocate tasks based on individual behaviour or traits, or to monitor and evaluate the performance and behaviour of workers |
| Annex III, point 5(a) to (d) | Essential services: eligibility for public assistance benefits; creditworthiness and credit scores (not fraud detection); risk assessment and pricing for life and health insurance; evaluation and dispatch of emergency calls. Nothing in point 5 covers loyalty programmes, hotel pricing or customer service |
| Article 26(1), (2), (7), (11) | Deployers of high-risk systems use them per the instructions, assign human oversight to competent people, inform workers and their representatives before workplace use, and inform people subject to decisions made or assisted by an Annex III system |
| Article 50(1) | Providers ensure that people interacting directly with an AI system "are informed that they are interacting with an AI system" |
| Article 50(2), (4) | Providers mark generated content as artificially generated in a machine-readable format; deployers disclose deep fakes and certain published text |
| Article 113 (amended) | Application dates: see the next table |

### Application dates, as amended

| What | Applies from | Basis |
|---|---|---|
| Prohibited practices (Article 5) and AI literacy (Article 4) | 2 February 2025 | Article 113(a) |
| The two prohibitions added by the amendment, Article 5(1)(ba) and (bb) | 2 December 2026 | Article 113(a), amended |
| Governance and general-purpose AI model obligations | 2 August 2025 | Article 113(b) |
| The Act in general, including Article 50 transparency | 2 August 2026 | Article 113, first sentence. Article 50(7) is marked amended; whether any Article 50 duty has a later date **needs legal review** |
| **High-risk obligations for Annex III systems** (Article 6(2)) | **2 December 2027**, postponed from 2 August 2026 | Article 113(c)(i), amended |
| High-risk obligations for systems in Annex I products (Article 6(1)) | 2 August 2028 | Article 113(c)(ii), amended |

The Commission's policy page says the same: the Annex III rules "have been extended to 2 December 2027", and the amendment was proposed on 19 November 2025, agreed politically on 7 May 2026 and entered into force on 27 July 2026. Dates in this area have moved once already; re-check them before relying on them.

### Does the Act apply to this group at all?

The group is simulated as a US company with two US properties. On Article 2(1), it would be in scope as a deployer if it were established or located in the Union, or if "the output produced by the AI system is used in the Union". Whether a reply drafted with AI and sent to a guest who lives in the EU counts as output used in the Union **needs legal review**. We classify every use case regardless, because the answer can change with scope and the discipline costs little.

### Class per use case

"Not listed" means we found the use in neither Article 5 nor Annex III on the pages read. Our role in every row is deployer (Article 3(4)); the model provider carries the provider duties for the model.

| ID | Use case | Class | Article or annex basis | Status | What follows |
|---|---|---|---|---|---|
| U01 | Loyalty support drafts | Not high-risk; not prohibited | Not listed in Annex III: point 5(a) to (d) covers public benefits, credit scoring, life and health insurance and emergency calls, not loyalty points. No Article 5 practice | Checked against Annex III point 5 as the Service Desk shows it. Whether staff must be told they are interacting with AI under Article 50(1) **needs legal review**; we label it as AI in the screen anyway | Article 4 literacy measures; our own rules |
| U02 | Prompt caching | No separate class | A feature of the provider's service, not a system of ours under Article 3(1) | Our reading; low stakes | Data-handling sign-off |
| U03 | Template routing | Not high-risk | Not listed in Annex III. The template path is rules and fixed text, which may fall outside the Article 3(1) definition | Template path: **needs legal review**. API path: as U01 | As U01 |
| U04 | AI gateway | No separate class | Infrastructure; it does not itself infer outputs (Article 3(1)) | Our reading | n/a |
| U05 | Model-change gate | No separate class | A control around models | Our reading | n/a |
| U06 | Knowledge assistant | Not high-risk; not prohibited | Not listed in Annex III. Staff interact with it directly, so Article 50(1) is relevant to its provider | Checked against Annex III (Service Desk). Who is the "provider" of an assistant we build on a general-purpose model, and so who owes the Article 50(1) notice, **needs legal review** | Label it as AI in the screen; Article 4 literacy measures |
| U07 | Guest request drafts | Not high-risk; not prohibited | Not listed in Annex III. Guests do not interact with the system; staff approve each reply | Checked against Annex III (Service Desk). Whether Article 50(2) or (4) reaches AI-drafted text that a person reviews and sends **needs legal review** | Keep human review; re-classify if any reply is ever sent unreviewed |
| U08 | Evaluation harness | No separate class | A control | Our reading | n/a |
| U09 | Incident investigator | Not high-risk | Not listed in Annex III. Annex III point 2 (critical infrastructure) is about infrastructure such as utilities and traffic, not a hotel's points pipeline, on our reading of the heading only | Point 2's text was not read: **needs legal review** | Our own rules |
| U10 | Answer cache | Not high-risk | As U06 | As U06 | As U06 |
| U11 | Self-hosted model | Stopped | Article 2(12) excludes open-source systems unless used as high-risk or under Article 5 or 50 | Not pursued. Duties of running an open-weight model ourselves **need legal review** if it is ever reopened | n/a |
| U12 | Guest-facing chat | Transparency obligations | Article 50(1): people must be "informed that they are interacting with an AI system". Not listed in Annex III | Checked (Service Desk) that Article 50(1) applies to this kind of system. The duty is placed on the provider; our share as deployer through a partner **needs legal review** | A notice design and legal sign-off before discovery |
| U13 | Unapproved financial actions | Not listed; ruled out by our policy | Annex III point 5 does not cover loyalty points or refunds. No Article 5 practice | Checked against Annex III point 5 as the Service Desk shows it. Our policy is stricter than the Act | Won't do |
| U14 | Screening job applicants | **High-risk** | Article 6(2) with Annex III point 4(a): systems "to analyse and filter job applications, and to evaluate candidates" | Checked against Annex III point 4(a) (Service Desk). High-risk obligations apply from 2 December 2027 (Article 113(c)(i)) | Won't do |
| U15 | Pricing model (bought) | Not listed | Annex III point 5(c) covers pricing only for life and health insurance. No Article 5 practice on the pages read | Checked against Annex III point 5(c) (Service Desk). Pricing that uses personal traits could raise Article 5 or consumer-law questions: **needs legal review** before purchase | Vendor review; legal checks pricing fairness |

### Three things the text adds to our own rules

1. **Staff monitoring is an Annex III area.** Point 4(b) covers systems that "monitor and evaluate the performance and behaviour" of workers. Our adoption metrics are counts from logs, and [09](09-change-management.md) already says they are never an individual's performance measure. If anyone proposes using AI to assess staff from their use of these tools, it is a new use case and goes to legal first.
2. **AI literacy is a duty to take measures, not to certify people.** Article 4 as amended asks for measures that support literacy and says no specific level need be guaranteed. The training in [08](08-team-and-talent.md) is our measure.
3. **Profiling changes the answer.** Under Article 6(3) an Annex III system that profiles people is always high-risk. None of our use cases is in Annex III, but any future one that builds profiles of guests or members is classified again from the start.

### Sources, all read on 2026-11-30

- Official text, for reference only: [Regulation (EU) 2024/1689 on EUR-Lex](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng). Not read: neither the automated reader nor the owner could open it on the day.
- European Commission, AI Act Service Desk, consolidated text as at 27 July 2026: [Article 2](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-2), [Article 3](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-3), [Article 4](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-4), [Article 5](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-5), [Article 6](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-6), [Article 26](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-26), [Article 50](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50), [Article 113](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-113), [Annex III](https://ai-act-service-desk.ec.europa.eu/en/ai-act/annex-3).
- European Commission, [AI Act policy page](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai), last updated 27 November 2026: the application timeline.
- Council of the EU, [press release of 7 May 2026](https://www.consilium.europa.eu/en/press/press-releases/2026/05/07/artificial-intelligence-council-and-parliament-agree-to-simplify-and-streamline-rules/) on the political agreement (found by search; not read in full).

## Human-oversight rules

1. A person approves every action with money or guest impact. The approval names the exact action; if the facts change, it is void.
2. Recovery of a failed process needs a second person who did not request it.
3. The approver sees the evidence the model used, with citations, not only its conclusion.
4. Staff can always reject, edit or escalate, and can always use the non-AI tool.
5. Sampled reviews check that approvals are real reviews: planted wrong proposals are part of drills.
6. The business owner can switch a use case off without an engineer.

## Incident and escalation process

| Severity | Definition | Who is told, and when | Example |
|---|---|---|---|
| S1 | Money moved wrongly, a safety message missed, or personal data exposed | Head of AI, business owner, security, legal: at once. Executive sponsor the same day | A false approval executed |
| S2 | Wrong outputs reached staff or guests at scale, caught before harm | Head of AI and business owner the same day | A bad template sent on many cases |
| S3 | Degraded quality, cost or latency inside the fallback's reach | Platform or use-case on-call | Provider slow; cost above its ceiling |

1. **Contain.** Kill switch or rollback first; diagnosis second.
2. **Record.** One entry in the AI incident register: what happened, who was affected, which control held or failed.
3. **Review.** Blameless review inside ten business days {T}; the governance board reads every S1 and S2.
4. **Change.** Each review ends in a test, a gate case or a rule. An incident with no new control is not closed.
5. **Tell.** Affected staff are told what changed. Guests or members are told when they were affected, as legal advises.

## What this document does not claim

- No control has been audited, and the organisation is fictional.
- "Built" means built and tested in an earlier stage of this simulation, mostly against mock providers. It does not mean it has run in production.
- The legal classifications were checked on 2026-11-30 against the Commission's AI Act Service Desk through an automated reader, and not directly against EUR-Lex. They are still a first reading for counsel to correct, and every "needs legal review" is open.
