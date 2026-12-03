# Stage 13: AI Strategy and Operating Model

**A one-year AI strategy for a hotel group, written for its executives, in which every number is checked against the measured result it came from.**

> **Simulated.** Stage 13 of an independent portfolio simulation for a fictional hotel group (Beach Resort, Mountain Lodge). The organisation, its people and its budgets are simulated, and all data is synthetic. No real customers, users or savings. Documents and small tools only; nothing in this stage calls a model.
>
> **A published snapshot of a private working repository**, made with one fresh commit. The earlier stages' source files are not here, so the number check runs with `--registry-only`: it checks every document against the registry and says plainly that the sources were not read. `data/source-pins.json` records what was read, and when.

<!-- DEMO-VIDEO -->
**Board briefing (1:58, AI-narrated):** [watch it on the case study](https://vamsialla.com/projects/ai-strategy.html#demo), with captions and a transcript. The decision, the three measured results it rests on, the operating model and the first 90 days. Narration and shot list: [docs/VIDEO_SCRIPT.md](docs/VIDEO_SCRIPT.md). The narrator is an AI voice (Kokoro); my own-voice version will replace it.

Tags used in every document: `{Cnn}` measured or stated in an earlier stage ([evidence register](docs/generated/evidence-register.md)) · `{P}` projection · `{A}` assumption · `{T}` target or policy · `{M}` output of the [cost model](docs/generated/cost-model.md).

## At a glance

| | |
|---|---|
| **Problem** | Twelve stages produced working assistants, a gateway and a model gate, each with measured results. Nobody had said what to fund, what to refuse, who owns it and what it costs |
| **Solution** | Fourteen documents for an executive committee: strategy memo, use-case portfolio, roadmap, operating model, governance, budget, vendor and data strategy, team, change management, metrics, a 30/60/90 plan, a board pack, a decision log and a case-study draft |
| **Measured quality** | Not applicable: this stage measures nothing new. It cites 57 registry entries from Stages 1, 2, 9, 10, 11 and 12, and a script checks each against its source file |
| **Cost** | No spend. No model was called and no service was used |

## The problem

A hotel group that has proved several AI use cases on synthetic data faces leadership questions that code cannot answer. Which use cases get people and money? Which get stopped, even though they were interesting? Who can change a model, and who can say no? What does the board need to see each quarter?

## What it contains

| # | Document | The decision it leads with |
|---|---|---|
| 01 | [Executive strategy memo](docs/01-executive-strategy-memo.md) | Run AI where a person approves the outcome; fund a small platform team; stop two things; refuse a short list |
| 02 | [Use-case portfolio](docs/02-use-case-portfolio.md) | Fifteen candidates scored on value, feasibility and risk, each with an owner, metrics and kill criteria |
| 03 | [Twelve-month roadmap](docs/03-roadmap.md) | Platform and proof first, scale second |
| 04 | [Operating model](docs/04-operating-model.md) | Hub and spoke, one RACI, one model-change path |
| 05 | [Governance and responsible AI](docs/05-governance-and-responsible-ai.md) | The model proposes; a named person approves |
| 06 | [Budget and FinOps](docs/06-budget-and-finops.md) | Budget for people, cap the models, watch unit costs |
| 07 | [Vendor and data strategy](docs/07-vendor-and-data-strategy.md) | One primary provider behind our gateway, a contracted fallback |
| 08 | [Team and talent](docs/08-team-and-talent.md) | Three people growing to six; hire for evaluation and judgment first |
| 09 | [Change management and adoption](docs/09-change-management.md) | Roll out by workflow, with the people who do the work |
| 10 | [Metrics and value realisation](docs/10-metrics-and-value.md) | Report value only when a pilot has measured it |
| 11 | [First 90 days as Head of AI](docs/11-first-90-days.md) | Listen and stop; put the controls in; one real pilot |
| 12 | [Board pack](docs/12-board-pack.md) | One page, ten slides, ten hard questions |
| 13 | [Decision log](docs/13-decision-log.md) | Ten strategy ADRs with alternatives and trade-offs |
| 14 | [Case-study page draft](docs/14-case-study-draft.md) | Draft for the site; not published |

Generated, never edited by hand: [evidence register](docs/generated/evidence-register.md) · [cost model output](docs/generated/cost-model.md) · [use-case ranking](docs/generated/portfolio-scores.md). How it works: [architecture](docs/ARCHITECTURE.md). State of the work: [verification log](docs/verification-log.md) · [public snapshot plan](docs/public-snapshot-plan.md).

## How the numbers are kept honest

```mermaid
flowchart LR
    S[Stages 1, 2, 9 to 12<br/>result files, read-only] -->|quote and path| R[data/citations.json]
    A[data/assumptions.json<br/>each with a reason] --> CM[tools/cost_model.py]
    R --> CM
    CM --> G[docs/generated/cost-model.md]
    R --> V[tools/verify_numbers.py]
    G --> V
    D[docs/01 to 14 and README<br/>numbers carry a tag] --> V
    V -->|PASS, FAIL or NOT RUN| O[verification log]
```

1. A number from an earlier stage goes into `data/citations.json` with its file path and the exact text around it.
2. `tools/verify_numbers.py` confirms every quote is still in its source file, then reads every document line. A number with a unit ($, %, ×, "N of M", N/M, seconds) must carry a tag, and a `{Cnn}` line may only use that entry's numbers.
3. Projections come from `tools/cost_model.py`: measured unit costs times the assumptions in `data/assumptions.json`. A dollar figure tagged `{M}` must be in its output.
4. A check that finds nothing to check reports NOT RUN and fails. It never passes on an empty input.

## Results

This stage produces no measurement. The figures the strategy rests on, each from an earlier stage:

| Finding | Number | Source |
|---|---|---|
| Prompt caching, same quality | 26.0% lower cost per case | {C01} |
| The model gate rejected a cheaper model | 87 of 90 on injection cases and 83 of 84 on safety recall, against marks of 100% | {C51} {C54} |
| Template routing against the API for every case | $0.00056 a case against $0.00177, with 78/80 in every run of both arms | {C48} |
| Self-hosting on a single GPU | 17 of 20 drafts (85%) against a 90% rule | {C35} |
| The investigator's safety gates (**mock**, not a model) | 17/18 wrong recoveries requested, 0/18 reached a person | {C21} |

**Business value (projection, nothing measured).** Who benefits: loyalty and front-desk staff, their supervisors, and the executives who must fund or refuse AI work. The strategy puts no savings figure forward, because none has been measured; a pilot with a baseline would measure handling time and handoffs. The one budget finding: models and evaluation are $98.00 of a projected $1,008,098 first year at two properties. {M}

## Design at scale

- **Model choice.** Claude Haiku 5.5 is the model the earlier stages measured. This strategy does not pick a model; it says how one gets changed ([04](docs/04-operating-model.md)).
- **PII and tenant isolation.** Least data to the model, redaction before logging, data contracts per use case ([07](docs/07-vendor-and-data-strategy.md)). **Roadmap:** none of it is deployed.
- **From 2 to 100 properties.** What breaks first is people, not spend: one worker fell behind at the 100-property rate in Stage 11, and the team is the budget at every size ([06](docs/06-budget-and-finops.md)).
- **Monitoring and off-brand detection.** Gate marks, production sampling and the scorecard ([10](docs/10-metrics-and-value.md)). **Roadmap.**
- **Failure and rollback.** Kill switch and non-AI fallback per use case; automatic rollback for model changes ([04](docs/04-operating-model.md)). Built in Stage 12 against mocks, and run once on real traffic as a mechanics test, not a promotion.

## Run the checks (Windows PowerShell, Python 3.12)

```powershell
python -m pip install -r requirements-dev.txt
```

```powershell
powershell -ExecutionPolicy Bypass -File scripts\check.ps1
```

That runs the linter, the tests, the freshness checks for the generated files, the link check, the number check and markdown lint (the same version as CI; it needs Node.js). It stops at the first failure, so nothing after a failed check runs. To run it before every push, and refuse the push when it fails, enable the hook once per clone:

```powershell
git config core.hooksPath .githooks
```

The number check needs the earlier stages beside this folder (`..\loyalty-support-modernization` and so on). Without them it reports NOT RUN; CI uses `--registry-only`, which checks the documents against the registry and says plainly that the sources were not read.

macOS / Linux: the same commands are listed in `scripts/check.ps1`; run each with `python`.

## Limitations and roadmap

- Every cited result was measured on synthetic cases written by the person who built the systems.
- The organisation, the roles, the head counts and the people costs are simulated. Scores in the portfolio are judgment.
- The legal classifications are a first reading, not advice. No control has been audited.
- The source files live in other repositories, some private. The pins in `data/source-pins.json` record each file's hash and commit; a reader without those folders cannot re-run the source check.
- GitHub Actions was blocked by billing when this was written, so CI has not run. Local results are in the [verification log](docs/verification-log.md).
- Next: a pilot on real cases with a baseline taken first ([03](docs/03-roadmap.md)).

## Skills demonstrated

| Skill | Where it shows |
|---|---|
| Turning measured results into decisions | [01](docs/01-executive-strategy-memo.md), [13](docs/13-decision-log.md) |
| Saying no with evidence | The stop list in [02](docs/02-use-case-portfolio.md) and [03](docs/03-roadmap.md) |
| Operating model and governance design | [04](docs/04-operating-model.md), [05](docs/05-governance-and-responsible-ai.md) |
| Budgeting from unit economics | [06](docs/06-budget-and-finops.md), `tools/cost_model.py` |
| Writing for executives and a board | [12](docs/12-board-pack.md) |
| Keeping claims honest with tooling | `tools/verify_numbers.py`, [evidence register](docs/generated/evidence-register.md) |

## Author

Vamsi Alla · [vamsialla.com](https://vamsialla.com) · [GitHub](https://github.com/vamsialladev) · [LinkedIn](https://www.linkedin.com/in/vamsi-alla/)

Current title: Senior Software Engineer. "Head of AI" in these documents is the simulated role they are written for.

## License

MIT. See [LICENSE](LICENSE).
