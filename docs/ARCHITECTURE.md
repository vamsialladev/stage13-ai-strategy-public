# Architecture

> **Simulated.** Stage 13 of a simulated hotel-group engagement; synthetic data. This repository holds documents, four small standard-library Python tools and a read-only Streamlit app, the AI Strategy Explorer. It has no model call, no database, no secret and no settings. "Architecture" here means how a number gets from an earlier stage's result file into a document, and what stops a wrong one.

## The system on one page

```mermaid
flowchart LR
    subgraph Sources[Earlier stages: read-only, not in this repository]
        S1[Result files, decision memos, handoffs]
    end

    subgraph Data[data/]
        C[citations.json<br/>claim, path, exact quote, allowed numbers]
        P[source-pins.json<br/>hash and commit of each source file]
        A[assumptions.json<br/>each with a reason]
        U[use_cases.json<br/>scores are judgment]
    end

    subgraph Tools[tools/]
        V[verify_numbers.py]
        CM[cost_model.py]
        PS[portfolio_score.py]
        L[check_links.py]
    end

    subgraph Docs[docs/]
        D[01 to 14 and README<br/>every number tagged]
        G[generated/<br/>evidence register, cost model, ranking]
    end

    S1 -->|quote copied by hand| C
    S1 -->|hash, commit| P
    C --> CM
    A --> CM
    U --> PS
    CM --> G
    PS --> G
    V --> G
    C --> V
    G --> V
    D --> V
    D --> L
    V -->|PASS, FAIL, NOT RUN| R[verification log]
```

## Components

| Component | Does | Does not |
|---|---|---|
| `data/citations.json` | Holds each sourced figure: the claim in plain words, the source path, the exact text around the number, and the numbers a document may use from it | Hold any figure Stage 13 measured itself: it measured nothing |
| `data/source-pins.json` | Records each cited file's SHA-256 and its repository's commit when it was last read | Prove the file is still the same: the quote check does that |
| `data/assumptions.json` | Holds every assumed volume, cost and multiplier, each with its reason | Hold anything measured |
| `data/use_cases.json` | Holds the fifteen candidates and their 1-to-5 scores | Pretend the scores are measurements |
| `tools/verify_numbers.py` | Checks each quote against its source file; checks every document line's numbers against its tags; writes the evidence register | Read sources it cannot reach: then it says NOT RUN, or, with `--registry-only`, that sources were not read |
| `tools/cost_model.py` | Multiplies measured unit costs by assumptions; writes the projection tables, sensitivity included | Produce a measured dollar figure |
| `tools/portfolio_score.py` | Ranks the candidates; writes the ranking and its sensitivity tables; checks the portfolio document names every candidate | Decide a verdict: verdicts are written by a person |
| `tools/check_links.py` | Checks internal links and heading anchors; optionally requests external links once | Fail on an external site being down (that is a warning) |

## How a number gets into a document

1. Read the earlier stage's result file, not a summary of it.
2. Copy the exact text around the number into `data/citations.json`, with the path and the numbers that may be used.
3. Write the document line with the number and its tag, `{Cnn}`.
4. Run `python tools/verify_numbers.py`. It fails if the quote is not in the file, if the line uses a number the entry does not hold, or if the entry is cited with none of its numbers on the line.
5. A projection is never typed by hand: change `data/assumptions.json`, run `python tools/cost_model.py`, and tag the line `{M}`. The check fails if an `{M}` dollar figure is not in the generated output.

## Tags

| Tag | Meaning | What the check requires |
|---|---|---|
| `{Cnn}` | Measured or stated in an earlier stage | Every number on the line is one of that entry's values, unless a label tag is also present |
| `{P}` | Projection from stated assumptions | A label: the number is allowed and must be read as a projection |
| `{A}` | Assumption about the simulated organisation | A label |
| `{T}` | Target, threshold or policy | A label |
| `{M}` | Output of the cost model | Its dollar figures must appear in `docs/generated/cost-model.md` |

## Failure modes, and what catches them

| Failure | Caught by |
|---|---|
| A source file changes after it was quoted | The quote check fails; the pin check warns. This happened five times while Stage 13 was written |
| A number is typed wrong in a document | The value check fails |
| A projection is edited by hand | The `{M}` check fails, or the stale-output check in `cost_model.py --check` |
| A citation is attached to a line it does not support | "Cited but none of its numbers is on the line" |
| A check runs on nothing and passes | NOT RUN, exit code 3, which fails CI |
| A generated table is edited by hand | `--check` on each generator; a test |
| A heading is renamed and a link breaks | `check_links.py` checks anchors |

## What it does not cover

- **Meaning.** The check proves a number matches its source, not that the sentence around it reads the source fairly. That is review work, and it went wrong once here: a gate result was first described as "resisted planted instructions" when the source's own correction says the misses were not planted labels.
- **Sources it cannot read.** In a public copy the earlier stages are absent, so only `--registry-only` can run. The pins record what was read and when.
- **Legal text.** The EU AI Act classifications were checked by reading, not by a tool.

## The explorer app

The app reads; it never writes and never types a figure. Each tab calls one module in `explorer/`, and each module reads the repository's own files or calls the published tools.

```mermaid
flowchart LR
    subgraph Inputs[Read at start]
        J[data/*.json]
        T[docs/02, 03, 04<br/>Markdown tables]
        TL[tools/cost_model.py<br/>tools/portfolio_score.py<br/>tools/verify_numbers.py]
    end
    subgraph Explorer[explorer/]
        SRC[sources.py<br/>JSON and table reader]
        PF[portfolio.py]
        BU[budget.py]
        PL[plan.py]
        EV[evidence.py]
        AU[audit.py]
    end
    APP[streamlit_app.py<br/>four tabs]
    J --> SRC
    T --> SRC
    SRC --> PF & PL & EV
    TL --> PF & BU & EV
    PF & BU & PL & EV --> APP
    G[docs/generated/<br/>stored cost model and ranking] --> AU
    PF & BU & PL & EV --> AU
```

| Module | Shows | Checked by the audit against |
|---|---|---|
| `explorer/portfolio.py` | Ranking at the visitor's weights: priority = value^w × feasibility^w × (6 − risk)^w; at weights of 1 this is the published formula. Owner, sourcing, success metrics and kill criteria from the tables in docs/02 | `portfolio_score.ranked`, the stored ranking, and the ordering rule at three probe weightings that create ties |
| `explorer/budget.py` | `cost_model.year_one_budget` and `headcount_sensitivity` for the chosen properties and team | Each team total, both range ends, models and evaluation, and every unit cost and its citation, in `docs/generated/cost-model.md` |
| `explorer/plan.py` | Quarters, milestones, stops, ownership, RACI, the six-step model-change path; a Graphviz diagram drawn in the browser | Four quarters with milestones; eight roles and twelve activities with one accountable role each |
| `explorer/evidence.py` | Every registry entry, linked to its file in a public repository at the pinned commit | Same entries as the registry; public repository only, never a private name; a 40-character commit, not `main`; the path equals the registry source; `check_publishable` |

Two further checks live in the tests. The number trace reads every text, metric and table cell on every page, across every choice a visitor can make, and fails on any number not written in `docs/` or `data/` and not computed from them by the published code. A slot check compares each budget metric and unit-economics cell with the cost model's figure for that choice, because the trace alone accepts a right number in the wrong place (a per-property figure doubled at two properties equals the total). An AST test fails if `streamlit_app.py` holds a number beyond layout, or a dollar or percent in a string.

Deployment: Streamlit Community Cloud from the public snapshot, main file `streamlit_app.py`, Python 3.12, no secrets. `.streamlit/config.toml` sets the site's colours and turns usage statistics off.

## Scaling path

This is a pattern for any document that repeats numbers from elsewhere: a board pack, a quarterly report, a sales deck. At a larger organisation the registry would point at a metrics store or a data warehouse instead of files, the quotes would become queries with a pinned snapshot, and the check would run in the same CI that publishes the document.
