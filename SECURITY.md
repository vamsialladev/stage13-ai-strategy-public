# Security

> Simulated engagement for a fictional hotel group; synthetic data. This repository holds documents, four small Python tools and a read-only Streamlit app. It calls no model, holds no secret and needs no environment variable.

## Reporting

Email <vamsialla.dev@gmail.com>. Please do not open a public issue for a security problem.

## What is here, and what could go wrong

| Risk | How likely here | What limits it |
|---|---|---|
| A secret committed by mistake | Low: nothing here uses one | `.gitignore` excludes `.env` files; the export scans every file before it leaves the machine; a gitleaks job in CI over the whole history; GitHub secret scanning and push protection on the public repository |
| A document states a number its source does not support | The main risk of a strategy repository | `tools/verify_numbers.py` fails on a number without a tag, on a tag whose numbers differ, and on a quote missing from its source |
| A quote publishes sealed evaluation data from an earlier stage | Low | `check_publishable` fails on any citation from a sealed or held-out path, on quotes holding sealed case IDs, label fields, the private seed or a secret shape, and on a private source that has a public snapshot to cite instead |
| A projection read as a measurement | Medium | Every projection carries `{P}` or `{M}`; generated files say so in their first lines |
| Mock results read as model results | Medium | Stage 10's numbers say "mock" wherever they appear; the registry records each entry's kind |
| A tool reads or writes outside the repository | Low | The tools write only under `docs/generated/` and `data/source-pins.json`; the link check refuses a link that leaves the repository; the number check only reads the earlier stages |
| Network access | Low | Only `tools/check_links.py --external`, which requests the public links found in the documents and nothing else |
| The explorer app shows a wrong or unlabelled figure | Medium: it is the public face of the numbers | It reads the checked files and types no figure; `python -m explorer.audit` and the tests trace every number and check the simulated and projection labels; planted bugs prove the checks fail |
| The app leaks something or is abused | Low | Read-only: no model call, no secret, no sign-in, no upload, no write, no analytics (`gatherUsageStats = false`). Visitor input is three sliders, two radio choices, selections and a search box over the registry; search is a substring match, never evaluated. Markdown shown comes from this repository's own files. The host's free tier may sleep; that is the worst availability case |
| An evidence link points at a private repository | Low | Links are built only from the public repository list in `tools/verify_numbers.py`, pinned to a commit; the audit fails on a private name or a link to `main` |
| Private details in documents | Low | People and organisations are simulated roles; no real guest, member or employee data |

## OWASP Top 10 for LLM applications

This repository contains no LLM application, so no item applies to its own code. The strategy it describes addresses them in the earlier stages' systems:

| Item | Where the strategy handles it |
|---|---|
| Prompt injection | Injection cases in every model-change gate with a pass mark of all cases; text from outside is data, not instructions (`docs/05`). The explorer app has no model, so nothing to inject into |
| Sensitive information disclosure | Least data, redaction before logging, data contracts (`docs/07`) |
| Supply chain | Provider selection, pinned model versions, exit plans (`docs/07`) |
| Data and model poisoning | Sealed evaluation sets; evaluation data provenance (`docs/07`) |
| Improper output handling | Output-contract validity as a gate mark; deterministic validation before any action (`docs/05`) |
| Excessive agency | The model proposes; code decides; a person approves (`docs/05`, ADR-S13-07) |
| System prompt leakage | No secret in a prompt; keys held only by the gateway (`docs/04`) |
| Vector and embedding weaknesses | Tenant-scoped caches; no answer cache where a member's records are read (ADR-S13-05) |
| Misinformation | Citations, refusal cases, grounding checks in the assistants; human review (`docs/05`). The explorer labels every projection and traces every figure it shows |
| Unbounded consumption | No spend without a cap; quotas and unit-cost ceilings (`docs/06`) |
