# Verification log

> Stage 13 of a simulated hotel-group engagement; synthetic data. Every check run on this repository, with its command and result. Full outputs are under `results/local/`. GitHub Actions was blocked by billing, so every row is a local run on the owner's laptop, not CI. Tags: `{T}` target.

## Final run, 2026-11-30 04:15 UTC

Output: `results/local/check-2026-11-30.txt`, `results/local/markdownlint-2026-11-30.txt`, `results/local/pip-audit-2026-11-30.txt`.

| # | Check | Command | Result |
|---|---|---|---|
| 1 | Lint | `python -m ruff check .` | Pass: no findings |
| 2 | Format | `python -m ruff format --check .` | Pass: 29 files already formatted |
| 3 | Tests | `python -m pytest` | Pass: 69 passed, 0 skipped, coverage 85.62% of `tools/` against a gate of 70% {T} |
| 4 | Cost model output is current | `python tools/cost_model.py --check` | Pass |
| 5 | Use-case ranking is current | `python tools/portfolio_score.py --check` | Pass: 15 candidates; the portfolio document names each one |
| 6 | Links | `python tools/check_links.py --external` | Pass: 177 internal links, 0 broken. 3 external links requested once; LinkedIn answered 999, which it does to every automated checker (warning only) |
| 7 | Numbers against their sources | `python tools/verify_numbers.py` | Pass: 54 citations, all used; 77 quotes found in their source files; 121 values inside their quotes; 17 documents; 241 tagged lines; 331 numbers checked |
| 8 | Markdown lint | `npx --yes markdownlint-cli2@0.24.2 "**/*.md" "#node_modules"` | Pass: 23 files, 0 issues |
| 9 | Dependency audit | `python -m pip_audit -r requirements-dev.txt` | Pass: no known vulnerabilities |

## Second run, 2026-11-30 05:33 UTC (after the EU AI Act check and the sensitivity tables)

Output: `results/local/check-2026-11-30-b.txt`, `results/local/markdownlint-2026-11-30-b.txt`.

| # | Check | Command | Result |
|---|---|---|---|
| 10 | Lint and format | `python -m ruff check .`; `python -m ruff format --check .` | Pass |
| 11 | Tests | `python -m pytest` | Pass: 74 passed, 0 skipped, coverage 86.74% against a gate of 70% {T} |
| 12 | Generated files current | `python tools/cost_model.py --check`; `python tools/portfolio_score.py --check` | Pass, both |
| 13 | Links | `python tools/check_links.py --external` | Pass: 181 internal links, 0 broken. 15 external links requested once; LinkedIn answered 999 and the Council's press page 403 (warnings; both refuse automated requests) |
| 14 | Numbers against their sources | `python tools/verify_numbers.py` | Pass: 56 citations, all used; 83 quotes found in their source files; 125 values inside their quotes; 17 documents; 354 numbers checked |
| 15 | Markdown lint | `npx --yes markdownlint-cli2@0.24.2 "**/*.md" "#node_modules"` | Pass: 23 files, 0 issues |

## Third run, 2026-11-30 19:13 UTC (source statement for the EU AI Act; EUR-Lex check skipped)

Output: `results/local/check-2026-11-30-c.txt`.

| # | Check | Command | Result |
|---|---|---|---|
| 16 | Everything in `scripts\check.ps1` | `powershell -ExecutionPolicy Bypass -File scripts\check.ps1` | Pass: lint, format, 74 tests (coverage 86.74% against a gate of 70% {T}), generated files current, 184 internal links with 0 broken, numbers |
| 17 | Numbers against their sources | `python tools/verify_numbers.py` | Pass after two updates: 57 citations, all used; 88 quotes found; 362 numbers checked |
| 18 | Markdown lint | `npx --yes markdownlint-cli2@0.24.2 "**/*.md" "#node_modules"` | Pass: 0 issues |
| 19 | No claim of a EUR-Lex verification | A search of every document, and of the draft site page, for "verified against" or "checked against" with EUR-Lex or "official" | Only negations ("Not verified directly against EUR-Lex") and the owner's original instruction, quoted in the decision log |

Before row 17 passed, the number check failed twice, both because Stage 11 had moved on: its spend total changed, and its arm B report now says the colleague-question gap is closed by rule v3 (a second look at the sealed split, not a fresh held-out result). Stage 12 had also built two guardrail steps against mocks. The documents were updated to match each.

## Public snapshot dry run, 2026-11-30

A throwaway build in the session scratchpad with `python scripts/export_public.py --out <scratchpad folder>`. Nothing was created on GitHub and nothing was pushed. Plan: [public-snapshot-plan.md](public-snapshot-plan.md).

| # | Check | Result |
|---|---|---|
| 20 | Export | 49 files kept, 3 left out (the working notes, the export script and its test), 5 rewritten; scan clean; one local commit by the noreply address, no remote |
| 21 | The scan's own test, before the first build | **Failed** on its first run: three saved pytest outputs printed the repository's folder on the author's laptop. The export now writes it as `<repository>`, with a test |
| 22 | Snapshot: lint, format, markdown lint | Pass |
| 23 | Snapshot: tests | Pass after this section was added (the first build failed one test: the plan linked here before this section existed). One test skips by design: the source check needs the earlier stages beside the repository |
| 24 | Snapshot: generated files, links | Pass |
| 25 | Snapshot: number check with `--registry-only` | Pass; it prints that the sources were NOT RUN, as designed |
| 26 | Snapshot: search for local paths, the private email, secret shapes | 0 hits |
| 27 | Not run | gitleaks (not installed; it runs in CI on the first push) |

## Before the public release, 2026-12-01

| # | Check | Result |
|---|---|---|
| 28 | Publishing condition (`check_publishable`) on the 57 citations | Failed on all 17 Stage 11 citations while they pointed at the private repository; passed once they pointed at the public snapshot, where every quote was found. No citation comes from a sealed or held-out path |
| 29 | Release build, searched for local paths, the private email, secret shapes, sealed case IDs and Stage 11's seed | **Caught a leak before anything was pushed:** the first version of the publishing check carried Stage 11's private sealed-split seed as a literal pattern, and its test used a real sealed case ID. Both would have gone public. The check now looks for any seed literal, the test uses a made-up ID, and the export's own scan (which never goes public) refuses the real seed and real sealed IDs. The release was rebuilt |
| 30 | Release build checks after the fix | Local: 88 tests passed; lint, format, links, markdown lint and the number check (`--registry-only`) passed; 0 hits for local paths, the private email, the seed or real sealed IDs |
| 31 | Public repository created empty, then protections | `vamsialladev/stage13-ai-strategy-public`: secret scanning and push protection on before the first push (read back from the API: both enabled); Dependabot alerts on (API answered 204) |
| 32 | First push | One commit, `bcfa706`, author the noreply address |
| 33 | Public CI, run 46656999377 | **Green, all four jobs:** lint, tests, numbers and links; markdown lint; lychee (local links 0 errors, external links 0 errors); gitleaks over the whole history: 1 commit scanned, no leaks found. The number check printed that the sources were NOT RUN, as designed |

## Private CI restored, 2026-12-01

| # | Check | Result |
|---|---|---|
| 34 | First CI runs on the private repository | **Two jobs failed.** Tests: the export test expected the laptop's folder in saved outputs, and the CI runner's folder differs. Secret scan: gitleaks read a made-up AWS-shaped value in the export test as a key (commit `4d06203`; not a real key). Both fixed in `d3cc816`; `.gitleaksignore` names the one historical commit |
| 35 | CI on pull request 1 after the fix, run 46736450479 | Green, all four jobs, gitleaks included. Pull request 1 merged (`dcebd57`) |
| 36 | Refresh script tests (`tests/test_refresh_public.py`) | 9 passed, against local git repositories standing in for GitHub: mirror and removal, one commit on top with history kept, no commit when nothing changed, a failed guard or forbidden content stops before any commit, only `main` is published, no force option in the script |

## Stage 12 public, 2026-12-01

| # | Check | Result |
|---|---|---|
| 37 | Refresh commit `277985d` pushed to the public repository | Fast-forward `bcfa706..277985d`, no force |
| 38 | Stage 12 citations against `vamsialladev/stage12-ai-platform-public` (clone at `1f09183`) | 17 entries, not the 14 reported earlier. 7 quotes were found as they stood. 10 entries quoted Stage 12's working notes, which the public copy leaves out; their results were found in the public run notes, ADR 0013 and the stored gate report and re-quoted from there. Stage 12's own correction changed one reading: the planted-label counts are now quoted from its ADR 0013, whose totals differ from the working notes. C57 moved to Stage 12's then-latest planted-bug proof; it moved again on 2026-12-02 (row 52). The per-1,000 gate costs are not public; the measured spend for the same requests is cited instead. No quote names a case or comes from a sealed path |
| 39 | Number check against every source, then `--pin --write-register` | Pass: 57 citations, 88 quotes found, 364 numbers checked; 22 source files pinned |
| 40 | `scripts\check.ps1` and markdown lint | Pass: 117 tests, none skipped (the source check now runs), coverage 87.27% against a gate of 70% {T}; 0 markdown issues |
| 41 | CI on pull request 3, run 46760581094 | Green, all four jobs; merged as `b0be63d` |
| 42 | Refresh from `b0be63d`: `python scripts/refresh_public.py --workdir <scratch folder> --push` | Every guard passed in the clone (lint, format, 88 tests passed and 1 skipped by design, generated files, links, numbers with `--registry-only`, markdown lint, the export scan). Pushed `277985d..de636e1`, fast-forward |
| 43 | Public CI on `de636e1` | Green, all four jobs, gitleaks included |
| 44 | Site draft (pull request 23, not this repository) | Links now point at the public repositories of stages 9 to 13; `main` merged in; html-validate and site sync pass; site CI green; full-page screenshots at 1280 and 375 pixels posted on the pull request. Still a draft, auto-merge off |
| 45 | Merged branches, listed before deletion (owner's permission, 2026-12-01) | `feat/stage13-strategy` (pull request 1, merge `dcebd57`), `feat/public-refresh` (pull request 2, `84c1b41`), `feat/stage12-public-citations` (pull request 3, `b0be63d`), and `docs/branch-cleanup-log`, which carries this row, once it is merged. Each is deleted locally and on GitHub only after `git branch --merged` confirms it is in `main` |

## Case study published, 2026-12-02

| # | Check | Result |
|---|---|---|
| 46 | Site pull request 23 (owner approved publishing, 2026-12-01) | Indexable; link preview `assets/og-ai-strategy.png` (1200 by 630, the site's fonts; every number on it is on the page); Stage 13 card first on Projects, status Published; sitemap entry; analytics as on the other case studies. Site CI green; merged as `fd02e2a`; GitHub Pages built it |
| 47 | Live page and card, headless Chromium at 1280 and 375 pixels | Page and preview image answer 200; sitemap lists the page; no robots tag; no console errors or failed requests; no sideways scroll; Projects shows the Stage 13 card first with its image loaded and "Published" in the stage list |
| 48 | Lighthouse 13.6.0, mobile, live, median of 5 runs | Case study: performance 94, accessibility 100, best practices 100, SEO 100, CLS 0 (a second set of 5 also gave 94). Projects: 95, 100, 100, 100, CLS 0. **The case study misses the site's 95 bar by one point.** Only total blocking time varies (113 to 457 milliseconds); the Stage 11 case study measured 96 in the same session with more main-thread work, so the gap is run-to-run variance on the laptop, not a page change. Reported as measured, not tuned |
| 49 | Review branch on the site repository, listed before deletion | `review/stage13-screenshots` (commit `15a397d`, two screenshots for the owner's review, never merged). Owner said delete it after publishing, 2026-12-01. The pull request comment that showed its images will no longer display them |

## Polish, 2026-12-03 (UTC)

| # | Check | Result |
|---|---|---|
| 50 | CI on pull request 5 | The first runs never started (a GitHub Actions outage: "workflow file issue", no jobs). Closed and reopened the pull request; run 47004469093 green, all four jobs; merged as `7b0849d` |
| 51 | `review/stage13-screenshots` on the site repository | Deleted on GitHub after row 49 listed it, at the listed commit `15a397d` |
| 52 | The new pre-push hook, first real run | It refused: the tests failed on the source check, and nothing after them ran. Cause: Stage 12's README now reads "110 of 110 planted bugs were caught, across 19 guards" {C57}. C57 re-quoted, documents 05 and 10 updated, `--pin --write-register` re-run. ADR 0013's status line still says steps 1 and 2 are built against mocks and no real-model run has used a guardrail, so C67 stands |
| 53 | `scripts\check.ps1` stops at the first failure | Each step exits at once on failure, and markdown lint (the CI version) is now a step: pull request 5 had passed locally and failed CI on markdown. The hook in `.githooks/pre-push` runs it before every push. Tested for real: a fake `python` fails one chosen step and the test confirms that no later step ran |
| 54 | Board briefing video, 1:58, AI-narrated | Recorded with Playwright from the local preview of the case study through the video-kit pipeline (Kokoro voice); the kit's modules were only read, and its work folder pointed at a scratch folder. Every step's frame checked: each marked table row sits clear of the captions. Loudness -16.5 LUFS, peak -1.2 dBFS. One line re-recorded: the first take said "an eighth of the cost" where {C63} says "about an eighth", with 43% more input tokens. Script and sources in [VIDEO_SCRIPT.md](VIDEO_SCRIPT.md); the master stays out of git |
| 55 | Number check against every source, then `--pin --write-register` | Pass, 20 documents. Stage 10's handoff changed again on 2026-12-02 (another session's work); every quote from it was still found |
| 56 | Refresh from `577c9b5`: `python scripts/refresh_public.py --workdir <scratch folder> --push` | Every guard passed in the clone: lint, format, 93 tests passed and 1 skipped by design, generated files current, links, numbers with `--registry-only`, markdown lint, the export scan. Pushed `4bce5ad..2b0d745`, fast-forward; public CI green (run 47011880395) |
| 57 | Explorer audit: `python -m explorer.audit` | PASS. The default ranking equals `portfolio_score.ranked` and the stored ranking; every team total, range end, models-and-evaluation figure and unit cost with its citation equals `docs/generated/cost-model.md` at 2, 20 and 100 properties; all 57 evidence links point to a public repository at a 40-character commit; the RACI holds 8 roles and 12 activities with one accountable role each |
| 58 | Planted bugs: `python -m pytest tests/test_planted_bugs.py` | All 16 caught: 11 by the audit (risk weight ignored, tie-break reversed, a docs/02 section dropped, team sizes swapped, range from the base total, a unit citation swapped, a link to the private Stage 12 name, links to `main`, an evidence row dropped, a RACI role lost, an empty quarter) and 5 by the app checks (projection note removed, simulated note softened, total metric unlabelled, a figure typed into the app, per-property doubled) |
| 59 | What the planted bugs found in the checks themselves | Three of the first runs were not caught, and each was a gap in a check, not in the app. The audit read the team mapping from the module under test, so a swap passed; it now has its own mapping. A reversed tie-break is invisible at the default weights, which have no ties of different risk; the audit now checks the ordering rule at three probe weightings. A per-property figure doubled at two properties equals the total, which the number trace accepts; a slot check now compares each budget cell with the cost model's figure for that choice. The trace itself first flagged 70 false numbers, because table cells joined by commas read as one number; cells are now joined by a bar |
| 60 | Full local check: `scripts\check.ps1` on `feat/strategy-explorer` | ALL CHECKS PASSED: ruff, format, 168 tests (coverage gate met), generated files current, links, numbers against every source (one source changed since its pin, every quote still found), markdown lint over 26 files |
| 61 | Private pull request 9 (the explorer) | All four CI jobs green, the explorer audit now among them; merged as `328e3fe` |
| 62 | Refresh from `328e3fe`: `python scripts/refresh_public.py --workdir <scratch folder> --push` | Every guard passed in the clone: lint, format, 140 tests passed and 1 skipped by design, cost model and ranking current, the explorer audit, links, numbers with `--registry-only`, markdown lint, the export scan. The push was refused: the public `main` now requires the four CI checks on the exact commit (branch protection, admins included). Not bypassed: the guarded commit `05682f9` went to a branch, public pull request 1 ran CI on it (all four green), and `main` was fast-forwarded to that same commit, `2b0d745..05682f9`. No force push |
| 63 | Live app, headless (Playwright, Chromium), <https://stage13-ai-strategy.streamlit.app/> | All four tabs load; the simulated note shows; the risk weight at 0 moves 8 candidates and the reset restores the published ranking; the budget total changes across 2, 20 and 100 properties ($1,008,098 at 2 {M}); quarter Q3 and the hub-and-spoke diagram render; search filters the register; no exception box and no console error. Evidence: the grid draws on a canvas, so its link cells were read from its accessible table (22 distinct source files, all equal to the deployed code's links), one link clicked opened its public file at the pinned commit, and every link the deployed code builds returned HTTP 200. Found: the Source column sits off-screen at a laptop width, after the long Claim column; moved next to ID |
| 64 | `refresh_public.py` publishes through a pull request | The push now goes to `refresh/<private commit>`, a pull request is opened with `gh`, its checks are polled, and on green `main` is fast-forwarded to the same commit. Tests with a fake `gh` and a local bare remote: green publishes; checks still running are waited for; a failed or cancelled check, no checks, or a timeout leaves `main` alone and the pull request open; a pull request that cannot be opened stops before `main`; `main` moving meanwhile is refused, not forced |
| 65 | Pre-push hook on `feat/refresh-via-pr`, first try | Refused the push: 178 passed, 1 failed. The suite took 34 minutes instead of about 6 while the laptop was busy, and one run of `scripts/check.ps1` under test hit the test's own 120-second limit. Alone it passed in 13 seconds. The limit is now 600 seconds; the next hook run passed |
| 66 | First refresh with the pull-request flow, from `0265e85` | Stopped by the guards in the public clone, nothing committed or pushed: a new published test imported the export script, which the export leaves out (141 passed, 1 failed). Moved that check into the private export tests, and added a guard there that fails if any published code file names a file the export drops, so this is caught before a refresh |
| 67 | Refresh from `cf98c47`, pull-request flow, no manual step | Every guard passed in the clone (141 tests passed, 1 skipped by design). The script pushed `refresh/cf98c47`, opened public pull request 2, waited for its four checks (all green), and fast-forwarded public `main` `05682f9..c0f8878`; GitHub shows the pull request merged. Public CI on `main` green |
| 68 | Dependabot's first pull requests: 12 (ruff 0.17.6), 13 (pytest 9.2), 14 (pytest-cov 7.1) | Merged one at a time, each on green CI. 13 and 14 were rebased by Dependabot after the one before was merged, so each ran CI with the earlier bumps in; all four jobs green each time. None broke a check, none closed, no test changed. Local tools updated to match; the full check passes on them |
| 69 | Dependabot grouping (portfolio audit, 2026-12-05): pull request 17, then refresh pull request 7 on the public repository | `.github/dependabot.yml`: pip and GitHub Actions, weekly, minor and patch updates grouped, at most 3 open. Pull request 17: all four CI jobs green, merged as `b347552`. Refresh through the pull-request flow: guards passed (141 tests passed, 1 skipped by design), public pull request 7 green, public `main` fast-forwarded `f275ec8..5fff139`. On `5fff139`: gitleaks passed (both runs), GitHub's own validation of `.github/dependabot.yml` passed, lint and tests, markdown lint and lychee passed |
| 70 | Closing checks, 2026-12-06 | The live app loads with its four tabs, no exception and no page error. The briefing video on the case study loads and plays (1:58, caption track present). Secrets: neither repository has an Actions or Dependabot secret, a variable, an environment or a deploy key; the only webhook is Streamlit Cloud's deploy hook on the public repository, which the live app needs; no `.env` or secrets file exists locally and no code reads a key. Not checked here: the Streamlit and Anthropic dashboards (the app was deployed with no secrets, and Stage 13 never used a model key) |

## Own-voice briefing, 2026-12-08

| # | Check | Result |
|---|---|---|
| 71 | Board briefing re-made in the owner's own voice (narrated by Vamsi Alla; two sentences re-recorded and spliced) | Before any change, the AI-narrated video, captions and poster were backed up with SHA-256 sums (`backup/`, git-ignored); the original stayed unchanged through every build (hash checked each time). A voice-conversion pilot (OpenVoice) was dropped: an independent speaker model scored the converted voice 0.10 against the owner's own 0.86. The owner recorded the narration instead, and re-recorded two sentences. The storyboard was re-cut to the recording, and sections were found by transcribing it (faster-whisper, local) and matching it to the script. Splices were matched to the first take: tone within 1.8 dB per octave band except one band at 2.5 dB, pause noise within 1 dB (-64.1 against -65.0 and -63.4 against -63.8 dB), speech level within 0.1 dB (`out/splice.json` in the re-cut folder); no clicks at any join. Gaps between sections are filled with the owner's room noise (-63.1 to -60.5 dB), with no digital silence. Final file, 2:43: -16.4 LUFS, true peak -1.0 dBTP, audio in sync with the edit plan (offset zero), every scene moves within 50 milliseconds of its start; 35 captions from the owner's words, all speech covered, longest line 41 characters. Approved by the owner 2026-12-08. No paid service, no generated voice, no model call |
| 72 | Site pull request 55 and the live page | Every check green (site checks, browser check with axe, gitleaks over the full history, Lighthouse), twice: before and after merging the new `main`, which had moved (Stage 16's stage-count fix; one generated-file conflict in `projects.html`, resolved by taking `main` and re-applying the label, then `site_sync.py --check` passed). Merged as `d1d5891`; Pages built that commit. Live: the case study heading reads "Watch the briefing (2:43, narrated by Vamsi Alla)" and the Projects card matches; the live MP4, downloaded, has the approved master's SHA-256 (`39de9959…`); in a browser the video loads and plays, seeking works, the caption track has 35 cues, the cue on screen at 0:34 is "The decision rests on three measured results.", and the console shows no error |

### EU AI Act: what was read (2026-11-30)

| Source | Result |
|---|---|
| EUR-Lex, three addresses for Regulation (EU) 2024/1689, and the Official Journal PDF | Not readable by the automated reader: an empty response each time. Not retried in a loop |
| European Commission AI Act Service Desk: Articles 2, 3, 4, 5, 6, 26, 50, 113 and Annex III | Read. The pages state they show the EUR-Lex consolidated version as at 27 July 2026 and mark the Digital Omnibus changes |
| Same site: Article 25 and the timeline page | Not read (rate limited). Article 25 is not relied on |
| European Commission AI Act policy page, last updated 27 November 2026 | Read: the application timeline |
| Council press release of 7 May 2026 | Found by search; not read in full |

The pages were read by a fetch agent that returned short quotes and summaries, so the wording in `docs/05` is quoted only where it shows quotation marks. The check of the legal text is therefore weaker than the number check, and `docs/05` says so.

## What the checks caught on the way

| # | What failed | Cause | Fix |
|---|---|---|---|
| 1 | Number check: a spend total was not in its source | Stage 11 published a new total while this stage was being written | Read the new file; the registry and documents now cite the published figures |
| 2 | Number check: four lines cited an entry without any of its numbers | My writing: a citation with no figure beside it | Added the figure to each line |
| 3 | Number check: the regulation number of the EU AI Act read as a fraction | A pattern that was too broad | Added to the short allowed list, with a test |
| 4 | One test: compared a dictionary that also holds a reason | My test | Compares the three figures only |
| 5 | Markdown lint: bold lines used as headings; two headings ending in a full stop | My writing | Real headings; rephrased |
| 6 | Link check: the README linked to this file before it existed | Order of writing | This file |
| 7 | Number check: Stage 12's spend line was not in its source | Stage 12 published a correction and a mechanics test during the second session | Read the new handoff; two registry entries added; the wording about what the gate's misses mean was corrected in six documents |
| 8 | One new test asserted the wrong rank on a tie | My test | Worked the tie through by hand and fixed the expectation |

## Not run

| Check | Why | What stands in for it |
|---|---|---|
| GitHub Actions CI | Blocked by billing on private repositories until 2026-12-01 | Rows 1 to 9, locally. CI has run since: rows 34 and 35 |
| lychee, gitleaks locally | Not installed; Docker avoided while another stage used the laptop | Both run in CI (rows 33 to 35) |
| Source check in CI | The earlier stages are not in this repository | CI will run `--registry-only`, which prints that sources were NOT RUN. Row 7 is the only source check |

## Source files as pinned

`data/source-pins.json` holds the hash of each of the cited source files and its repository's commit at the time of row 7. Three source files changed during the session (Stage 10's handoff, Stage 11's decisions and spend); they were re-read and re-pinned after the change.
