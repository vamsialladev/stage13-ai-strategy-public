# Public snapshot plan: `vamsialladev/stage13-ai-strategy-public`

> **Simulated** engagement, synthetic data. Prepared 2026-11-30; **approved by the owner on 2026-12-01, rows 1 to 4, with a condition on row 3** (below). The draft case study (site pull request 23) stays a draft until Stage 12's public repository exists, so its links work.

## Approval checklist

| # | Decision | Owner's answer |
|---|---|---|
| 1 | Publish a **fresh** public repository `vamsialladev/stage13-ai-strategy-public` from `scripts/export_public.py` (one commit, no history), not a history rewrite and not a visibility change of this private repository | Yes |
| 2 | What is left out, as listed below (the working notes in `docs/session-handoff.md`) | Yes |
| 3 | **Quotes from other repositories become public.** `data/citations.json`, the evidence register and the documents quote result files from earlier stages. When this was approved, Stage 9 and Stage 10 were public, Stage 11 had a public snapshot, and Stage 12 was private | Yes, **on condition**: quotes from the private repositories may include only aggregate results, decisions and documented findings, never sealed held-out cases, labels, expected answers, prompts from sealed sets, or secrets. A check must fail if any quote comes from a sealed or held-out path. Where a public snapshot exists, cite it instead of the private repository |
| 4 | The files the request named are in place: `SECURITY.md`, `CHANGELOG.md`, `docs/ARCHITECTURE.md` (new). Not added, as decided on 2026-11-30 for a documents repository: `Dockerfile`, `.env.example`, `docs/VIDEO_SCRIPT.md` | Yes |
| 5 | After publishing: secret scanning, push protection and Dependabot alerts on; About text, topics and the website link; the CI run green, including the gitleaks job; only then may the case study link to it | Secret scanning and push protection on **before** the first push |

## How the row 3 condition is enforced

`check_publishable` in `tools/verify_numbers.py` runs on every number check, in the private repository, in the export and in the public CI. It fails when:

- a citation's source path is a sealed or held-out path (`sealed/`, `heldout`, `held-out`, a `labels/` folder, anything named `expected`);
- a quote holds a sealed held-out or stress case ID (`HO-…`, `ST-…`), a label field (`expected_outcome` and the like), a sealed path, the private seed, or a secret shape;
- a citation points at a private repository that has a public snapshot (today: Stage 11). The registry cites `stage11-public-release/`, a clone of `vamsialladev/stage11-draft-serving-public`, and every Stage 11 quote was confirmed in that public copy.

The evidence register says, for each entry, which public repository it comes from or that the repository is private. On 2026-12-01 that first left only Stage 12 private, with 17 entries (an earlier count of 14 was stale). Later that day Stage 12's public repository, `vamsialladev/stage12-ai-platform-public`, was published; all 17 now cite it, every quote was found in the public copy, and none comes from a sealed path or names a case. Ten had cited Stage 12's working notes, which its public copy leaves out; they now cite the public run notes, ADR 0013 and the stored gate report, which hold the same results. Every source is now public.

Tests plant each kind of forbidden source and quote and require the check to fail.

## Why a fresh repository

Stage 11's plan set the pattern: a fresh repository from an export is simpler to check than rewriting history. Stage 13's history holds nothing sealed, but it does hold working notes (billing, local folders, the owner's to-do list) in earlier versions of the handoff. A fresh commit leaves all of that behind, and the private repository stays the working copy with its history and pull request untouched.

## What the export does (`scripts/export_public.py`)

| Item | Public snapshot | Why |
|---|---|---|
| `docs/session-handoff.md` | **left out** | Working notes for the owner and the next session, not part of the deliverable |
| `scripts/export_public.py`, `tests/test_export_public.py` | left out | They build the snapshot; they mean nothing inside it |
| README | the handoff link removed; one line added: a published snapshot of a private working repository, and the number check runs with `--registry-only` because the earlier stages' files are not there | So a reader knows why the source check cannot run |
| `lychee.toml` | the self-exclusion points at the public name | The link check should not skip the wrong repository |
| Saved check outputs in `results/local/` | the repository's own folder, which pytest prints as "rootdir", is written as `<repository>` | It is a path on the author's laptop |
| Every other tracked file | copied as it is at the commit | |
| Scan | every kept text file is searched for secret shapes (Anthropic, GitHub and AWS keys, private keys, quoted secret assignments), Windows user or project paths, and email addresses other than the published one and GitHub's noreply address. **Any hit stops the export** | A last check before anything leaves the machine |
| Author | `Vamsi Alla <339370878+vamsialladev@users.noreply.github.com>` | No private address in the commit |

`tests/test_export_public.py` plants each kind of forbidden content and requires the scan to find it, and checks the real tracked files pass.

## Built and checked locally (2026-11-30, no GitHub)

A throwaway build in the session scratchpad, results in the [verification log](verification-log.md#public-snapshot-dry-run-2026-11-30):

- The export ran, the scan found nothing, and it made one local commit with no remote.
- The snapshot's own checks: lint, format, tests, generated files current, links, and the number check with `--registry-only`.
- Searched before export, in every tracked file: no sealed case ID (`HO-…`, `ST-…`), no private seed, no `sealed/` path, no secret shape. Local paths: one in the evidence register's header (removed from the source) and three in saved pytest outputs (rewritten by the export; the scan caught them on its first run).

## Not covered by this plan

- **gitleaks did not run locally** (not installed; Docker avoided on a shared laptop). It runs in CI over the whole history, as in Stage 11's public repository, together with GitHub's push protection, which is turned on before the first push. The export's own scan is the local stand-in.
- **The source check cannot run in public.** The pins say which file and commit each quote came from. For Stages 9, 10 and 11 a reader can open the public file; since 2026-12-01 the same holds for Stage 12.
- **Links to private repositories.** The documents name repositories by path, not by link, so no public link points at a 404.

## Steps to publish (approved 2026-12-01)

The order matters: create the repository empty, turn on secret scanning and push protection, then push.

Build the snapshot from a clean working tree, into a folder outside the repository:

```powershell
python scripts\export_public.py --out ..\stage13-public-release
```

Create the repository (public):

```powershell
gh repo create vamsialladev/stage13-ai-strategy-public --public --description "AI strategy and operating model for a simulated hotel group, with every number checked against its source (synthetic data)" --homepage https://vamsialla.com
```

Add the remote:

```powershell
git -C ..\stage13-public-release remote add origin https://github.com/vamsialladev/stage13-ai-strategy-public.git
```

Push the one commit:

```powershell
git -C ..\stage13-public-release -c credential.helper= -c "credential.helper=!gh auth git-credential" push -u origin main
```

Then: turn on secret scanning, push protection and Dependabot alerts; add the topics (ai-engineering, forward-deployed-engineering, llm, evaluation, ai-governance, python); confirm CI is green, gitleaks included; and only then add the repository link to the case study and take the page out of draft.
