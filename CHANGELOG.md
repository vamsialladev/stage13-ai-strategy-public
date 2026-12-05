# Changelog

Simulated engagement for a fictional hotel group; synthetic data. Format: Keep a Changelog; versions follow semantic versioning.

## [1.7.1] - 2026-12-05

### Changed

- Dependabot groups minor and patch updates into one pull request per ecosystem (pip, GitHub Actions), weekly, with at most 3 open pull requests each. Major updates still come one by one.
- Dependencies: ruff 0.17.6, pytest 9.2, pytest-cov 7.1 (Dependabot pull requests 12 to 14, merged on green).

## [1.7.0] - 2026-12-04

### Changed

- `scripts/refresh_public.py --push` publishes through a pull request, because the public `main` is now protected: it pushes the guarded commit to `refresh/<private commit>`, opens a pull request with `gh`, waits for every public check, and on green fast-forwards `main` to the same commit. Red, missing or slow checks leave `main` untouched and the pull request open. Still no force option.
- The Evidence tab shows the Source link next to the ID, so it is on screen at a laptop width.
- The README links the live app.

### Added

- `.github/dependabot.yml`: weekly update pull requests for the CI actions and pip. The refresh carries it to the public copy.
- A test that fails if any published code file names a file the export leaves out. The first refresh with the new flow was stopped in the public clone by exactly that mistake.

## [1.6.0] - 2026-12-04

### Added

- The AI Strategy Explorer, `streamlit_app.py`: a read-only Streamlit app in four tabs (portfolio with weight sliders, budget with properties and team size, roadmap and operating model, evidence). No model calls, no keys, no analytics. It reads the data files, the tables in documents 02 to 04 and the published tools; it types no figure.
- `explorer/`: one module per tab, a shared reader for JSON and Markdown tables, and `explorer/audit.py` (`python -m explorer.audit`), which compares the app's output with the stored cost model, the stored ranking and the registry, and checks the ordering rule at three probe weightings.
- Tests: unit tests per module; every tab rendered with `AppTest`; every choice walked; a number trace over every page; a slot check for budget figures; an AST check that the app code holds no figures; 16 planted bugs, each caught (11 by the audit, 5 by the app checks).
- `requirements.txt` (Streamlit), `.streamlit/config.toml` (site colours, usage statistics off). `requirements-dev.txt` installs both.
- ADR-S13-11, the app's architecture section, and its threat-model rows.

### Changed

- The README no longer says CI has not run; it has run since 2026-12-01.
- The explorer audit is a step in CI, in `scripts/check.ps1` (so the pre-push hook runs it) and in the public refresh's guards.
- The export's README banner marker follows the new banner wording.
- Published to the public snapshot at `05682f9` through the refresh's guards and the public repository's protected-branch checks.

## [1.5.0] - 2026-12-03

### Changed

- `scripts/check.ps1` stops at the first failing check and exits non-zero; nothing after it runs. Markdown lint, at the version CI uses, is now one of its steps.
- C57 follows Stage 12's public README: 110 of 110 planted bugs caught across 19 guards. Documents 05 and 10 updated; sources re-pinned.

### Added

- A pre-push hook, `.githooks/pre-push`, that runs the full check and refuses the push if it fails. Enable it with `git config core.hooksPath .githooks`.
- Tests that run the check script under PowerShell with a fake `python` and confirm it stops at the failing step.
- `docs/VIDEO_SCRIPT.md`: the two-minute AI-narrated board briefing on the case study, with its shot list, exact narration and the source of every spoken number. The README links it from the video slot.

## [1.4.0] - 2026-12-01

### Changed

- Every Stage 12 citation (17 entries; earlier reports said 14, a stale count) now cites Stage 12's public repository, `vamsialladev/stage12-ai-platform-public`; every quote was found in the public copy. Every source of this stage is now public.
- Ten entries had cited Stage 12's working notes, which its public copy leaves out. They now cite the public run notes, ADR 0013 and the stored gate report, which hold the same results, in their wording: accuracy as 957 of 990 against 959 of 990; injection and safety as "87 of 90" and "83 of 84"; cost as the measured spend for the same gate requests, $0.0209 against $0.1694 (the per-1,000 figures are not in the public copy); planted-bug proofs at Stage 12's latest, 90 of 90 across 17 guards.
- The publishing check refuses the private Stage 12 name, as it does Stage 11's.

## [1.3.0] - 2026-12-01

### Added

- A refresh script for the public snapshot, kept in the private repository: it exports `main`, mirrors the export over a fresh clone of the public repository, runs the public CI's checks plus the export scan inside the clone, and commits only when every guard passes. It pushes only with `--push`, as a plain push that can only fast-forward; there is no force option.

### Fixed

- CI's first run on the private repository (billing restored) failed two jobs: the export test expected the laptop's folder in saved outputs, and gitleaks read a made-up AWS-shaped test value as a key. The rewrite now replaces pytest's folder line on any machine; the test builds the value from two pieces, and the one historical commit is listed in `.gitleaksignore`.

## [1.2.0] - 2026-12-01

### Added

- `check_publishable` in the number check: fails on any citation from a sealed or held-out path, on quotes holding sealed case IDs, label fields, the private seed or a secret shape, and on a private source that has a public snapshot (the owner's condition for publishing, 2026-12-01). Tests plant each case.
- The evidence register says where each source is published.
- `docs/ARCHITECTURE.md`, `docs/public-snapshot-plan.md` and `scripts/export_public.py` (left out of the public snapshot).

### Changed

- Stage 11 citations point at its public snapshot, `vamsialladev/stage11-draft-serving-public`; every quote was confirmed there.
- Stage 11's rule v3 (a privacy decline, 4/4 in a second look) and Stage 12's guardrail steps (built against mocks) are reflected in the documents.
- CI runs gitleaks over the whole history in a pinned container, as Stage 11's public repository does.

## [1.1.0] - 2026-11-30

### Changed

- EU AI Act section of `docs/05` checked on 2026-11-30 against the European Commission's AI Act Service Desk, not directly against EUR-Lex: an article or annex basis per use case, the application dates as amended by the Digital Omnibus on AI (Annex III high-risk obligations from 2 December 2027), and "needs legal review" where the text did not settle a point.
- Stage 12 published a correction and a mechanics test during the session. The registry (now 56 entries) and the documents follow it: the gate's misses were one vague case and right labels with extra text, and shadow, canary and rollback have run once on real traffic.

### Added

- Sensitivity tables: use-case ranking (one candidate mis-scored; all scored low or high) in `docs/02`, and year-one budget by head count in `docs/06`, both generated by the tools, with tests.
- Owner's decisions of 2026-11-30 recorded in `docs/13`.

## [1.0.0] - 2026-11-30

### Added

- Fourteen strategy documents in `docs/`: executive memo, use-case portfolio, roadmap, operating model, governance, budget, vendor and data strategy, team, change management, metrics, first 90 days, board pack, decision log, case-study draft.
- `data/citations.json`: 54 entries from Stages 1, 2, 9, 10, 11 and 12, each with its file path and the text around it; `data/source-pins.json` with each source file's hash and commit.
- `tools/verify_numbers.py`, `tools/cost_model.py`, `tools/portfolio_score.py`, `tools/check_links.py`, with tests.
- Generated files: evidence register, cost model output, use-case ranking.
- CI workflow (not yet run: GitHub Actions was blocked by billing).
