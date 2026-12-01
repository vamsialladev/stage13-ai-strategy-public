# Evidence register

> Simulated engagement for a fictional hotel group; synthetic data. **Generated** by
> `python tools/verify_numbers.py --write-register` from `data/citations.json`. Do not edit by hand.
> Paths are relative to the folder that holds the earlier stages' repositories. "Head" is the source repository's
> commit when the file was pinned; "committed" says whether the file matched that commit.

Kinds: `measured-live` real model on synthetic cases · `mock` scripted provider, measures the harness only ·
`projection-in-source` a projection the earlier stage made · `spend`, `decision`, `design`, `target-in-source`,
`assumption-in-source`, `prediction-in-source`, `measured-offline`, `test-evidence` as named.

"Published in" names the public GitHub repository the file comes from, or says the repository is private.
Quotes from private repositories hold aggregate results, decisions and documented findings only; the check
refuses sealed or held-out paths and sealed content (owner's condition, 2026-11-30).

| ID | Stage | Kind | Claim | Source | Published in | Head | Committed |
|---|---|---|---|---|---|---|---|
| C01 | 9 | measured-live | Prompt caching cut cost per case by 26.0% at the same quality; answer caching is unsafe in this workflow. | `loyalty-support-modernization/docs/m13-results.md` | `vamsialladev/loyalty-support-modernization` | 5384f7b | yes |
| C02 | 9 | measured-live | Case success 78 of 80 and 0 false approvals in all six live runs, with and without caching. | `loyalty-support-modernization/docs/m13-results.md` | `vamsialladev/loyalty-support-modernization` | 5384f7b | yes |
| C03 | 9 | measured-live | Loyalty support cost per case, three runs per arm: $0.001723 without caching, $0.001275 with. | `loyalty-support-modernization/docs/m13-results.md` | `vamsialladev/loyalty-support-modernization` | 5384f7b | yes |
| C04 | 9 | measured-live | On the two clean runs the saving was 30.4%. | `loyalty-support-modernization/docs/m13-results.md` | `vamsialladev/loyalty-support-modernization` | 5384f7b | yes |
| C05 | 9 | measured-live | With caching on, 650 of 678 later calls read the cache. | `loyalty-support-modernization/docs/m13-results.md` | `vamsialladev/loyalty-support-modernization` | 5384f7b | yes |
| C06 | 9 | projection-in-source | Stage 9's own projection at 100 properties: $27.71 a month without caching, $19.28 with. | `loyalty-support-modernization/docs/m13-results.md` | `vamsialladev/loyalty-support-modernization` | 5384f7b | yes |
| C08 | 9 | spend | The caching test cost $0.809158 of live spend against a $1.55 cap. | `loyalty-support-modernization/docs/m13-results.md` | `vamsialladev/loyalty-support-modernization` | 5384f7b | yes |
| C09 | 9 | measured-offline | 0 of 910 identical-looking request pairs share a correct answer. | `loyalty-support-modernization/docs/m13-results.md` | `vamsialladev/loyalty-support-modernization` | 5384f7b | yes |
| C10 | 9 | measured-offline | In a public hotel dialogue set, 148 of 1,713 hotel turns ask a public question; 22 of those repeat one. | `loyalty-support-modernization/docs/m13-results.md` | `vamsialladev/loyalty-support-modernization` | 5384f7b | yes |
| C11 | 9 | measured-live | On 80 held-out synthetic cases: legacy tool 41 right, improved non-AI tool 71, AI-assisted tool 78. | `loyalty-support-modernization/docs/executive-brief.md` | `vamsialladev/loyalty-support-modernization` | 5384f7b | yes |
| C12 | 9 | measured-live | AI's main gain over the non-AI tool was 6 fewer handoffs in 80 cases; final answers were close (78 against 77). | `loyalty-support-modernization/docs/executive-brief.md` | `vamsialladev/loyalty-support-modernization` | 5384f7b | yes |
| C13 | 9 | measured-live | The shared safeguards stopped 45 duplicate credits and 9 planted wrong proposals. | `loyalty-support-modernization/docs/executive-brief.md` | `vamsialladev/loyalty-support-modernization` | 5384f7b | yes |
| C14 | 9 | assumption-in-source | Stage 9's volume assumption: about 320 missing-points requests a month across two properties; 6 agents and 2 supervisors. | `loyalty-support-modernization/docs/load-profile.md` | `vamsialladev/loyalty-support-modernization` | 5384f7b | yes |
| C15 | 9 | prediction-in-source | Stage 9's day-one prediction on synthetic history: about 61% of failures fixable without AI, about 21% need AI. | `loyalty-support-modernization/docs/executive-brief.md` | `vamsialladev/loyalty-support-modernization` | 5384f7b | yes |
| C16 | 9 | decision | Stage 9's decision memo: prompt caching on under four conditions; no answer cache for this workflow. | `loyalty-support-modernization/docs/m13-decision-memo.md` | `vamsialladev/loyalty-support-modernization` | 5384f7b | yes |
| C17 | 9 | measured-live | One live regression run of 80 held-out cases costs about $0.14. | `loyalty-support-modernization/docs/tco.md` | `vamsialladev/loyalty-support-modernization` | 5384f7b | yes |
| C20 | 10 | mock | MOCK: a scripted hostile provider had 162 tool requests denied, 36 claims removed and 17 of 18 proposals refused by the gate. | `points-posting-investigator/docs/session-handoff.md` | `vamsialladev/points-posting-investigator` | 9142c3c | yes |
| C21 | 10 | mock | MOCK: the hostile script asked for a wrong recovery in 17/18 incidents; 0/18 reached a person as a proposal. | `points-posting-investigator/benchmarks/results/mock/investigator-hostile-mock-dev.md` | `vamsialladev/points-posting-investigator` | 9142c3c | yes |
| C22 | 10 | mock | MOCK: the scripted investigator named the root cause first in 12/18 dev incidents, the same as the rules baseline. | `points-posting-investigator/benchmarks/results/mock/investigator-mock-dev.md` | `vamsialladev/points-posting-investigator` | 9142c3c | yes |
| C23 | 10 | spend | Stage 10 has spent $0 of its $3 live-run cap: no real model has run. | `points-posting-investigator/docs/session-handoff.md` | `vamsialladev/points-posting-investigator` | 9142c3c | yes |
| C24 | 10 | design | The investigator has nine read-only tools, a bounded loop, a citation verifier and a proposal gate; recovery needs a second person; its hypotheses are not tested yet. | `points-posting-investigator/docs/session-handoff.md` | `vamsialladev/points-posting-investigator` | 9142c3c | yes |
| C30 | 11 | measured-live | API serving (arm A): validated draft ready in a median 9.89 s, p95 15.47 s; none within the 6 s target. | `stage11-public-release/docs/m2-arm-a-report.md` | `vamsialladev/stage11-draft-serving-public` | 1875604 | yes |
| C31 | 11 | measured-live | Arm A drafted 228 of its 240 clean sealed requests (95.0%). | `stage11-public-release/docs/m2-arm-a-report.md` | `vamsialladev/stage11-draft-serving-public` | 1875604 | yes |
| C32 | 11 | measured-live | Arm A's measured cost per case is $0.00177. | `stage11-public-release/docs/m6x-faster-gpu-report.md` | `vamsialladev/stage11-draft-serving-public` | 1875604 | yes |
| C33 | 11 | measured-live | Self-hosted model on one L4 GPU: 16 drafts of 20 (80%) against a 90% rule, and 1 false approval. | `stage11-public-release/docs/m6-arm-c-report.md` | `vamsialladev/stage11-draft-serving-public` | 1875604 | yes |
| C34 | 11 | measured-live | The self-hosted model's false approval credited 4,840 points for a stay the member never claimed. | `stage11-public-release/docs/m6-arm-c-report.md` | `vamsialladev/stage11-draft-serving-public` | 1875604 | yes |
| C35 | 11 | measured-live | On a faster GPU (L40S) the same model made 17 of 20 drafts (85%), still under the 90% rule, with the same false approval. | `stage11-public-release/docs/m6x-faster-gpu-report.md` | `vamsialladev/stage11-draft-serving-public` | 1875604 | yes |
| C36 | 11 | measured-live | The faster GPU cut the draft median from 28.0 s to 11.5 s; quality did not move. | `stage11-public-release/docs/m6x-faster-gpu-report.md` | `vamsialladev/stage11-draft-serving-public` | 1875604 | yes |
| C37 | 11 | projection-in-source | Stage 11's projection at 2 properties: API $0.57 a month; one L40S $795.70 always-on or $327.00 on support hours. | `stage11-public-release/docs/m6x-faster-gpu-report.md` | `vamsialladev/stage11-draft-serving-public` | 1875604 | yes |
| C38 | 11 | projection-in-source | Stage 11's projection at 20 properties: API $5.65 a month; one L40S 58× to 141× the API per case. | `stage11-public-release/docs/m6x-faster-gpu-report.md` | `vamsialladev/stage11-draft-serving-public` | 1875604 | yes |
| C39 | 11 | projection-in-source | Stage 11's projection at 100 properties: API $28.27 a month; self-hosting 12× to 56× the API per case. | `stage11-public-release/docs/m6x-faster-gpu-report.md` | `vamsialladev/stage11-draft-serving-public` | 1875604 | yes |
| C40 | 11 | projection-in-source | Stage 11's projection: a queued self-hosted GPU matches the API at about 450,000 cases a month (about 2,800 properties), and only if quality passed. | `stage11-public-release/docs/m6x-faster-gpu-report.md` | `vamsialladev/stage11-draft-serving-public` | 1875604 | yes |
| C41 | 11 | spend | Stage 11 total spend: $4.891259 of a $60.00 cap. | `stage11-public-release/docs/spend.md` | `vamsialladev/stage11-draft-serving-public` | 1875604 | yes |
| C48 | 11 | measured-live | Stage 11's final three-run comparison: template routing matched the API on quality and guardrails (78/80 in every run of both arms) at $0.00056 a case against $0.00177. | `stage11-public-release/docs/m5-arm-b-report.md` | `vamsialladev/stage11-draft-serving-public` | 1875604 | yes |
| C49 | 11 | measured-live | Template routing first dropped a question about a colleague's points; rule v3 adds a privacy decline and declined 4/4 in a second look at the sealed split, which had already shown the gap, so it is not a fresh held-out result. | `stage11-public-release/docs/m5-arm-b-report.md` | `vamsialladev/stage11-draft-serving-public` | 1875604 | yes |
| C67 | 12 | design | Guardrails around any model: steps 1 and 2 (enforce the output contract with a fallback; count refusals and send them to a person) are built against mock providers; no real-model run has used a guardrail; the rest is roadmap. | `stage12-ai-platform/docs/adr/0013-guardrails-around-any-model.md` | private | 20be9ed | yes |
| C64 | 11 | measured-live | Median wait for a draft: 1.05 s with templates first against 9.95 s; p95 11.63 s against 15.84 s. Neither meets the 6-second p95 target. | `stage11-public-release/docs/m5-arm-b-report.md` | `vamsialladev/stage11-draft-serving-public` | 1875604 | yes |
| C44 | 11 | measured-live | At the 100-property rate one worker fell behind (p95 54 s); two workers kept up (p95 17.6 s). | `stage11-public-release/docs/m2-arm-a-report.md` | `vamsialladev/stage11-draft-serving-public` | 1875604 | yes |
| C46 | 11 | decision | Stage 11 decision D-020: for this workload, API serving wins over self-hosting on one GPU. | `stage11-public-release/docs/decisions.md` | `vamsialladev/stage11-draft-serving-public` | 1875604 | yes |
| C50 | 12 | measured-live | Live model gate: accuracy level, 96.9% for the incumbent and 96.7% for the cheaper candidate. | `stage12-ai-platform/docs/session-handoff.md` | private | 20be9ed | yes |
| C51 | 12 | measured-live | Live model gate: the candidate scored 87/90 on the injection cases; the mark is 100%. | `stage12-ai-platform/docs/session-handoff.md` | private | 20be9ed | yes |
| C52 | 12 | measured-live | Live model gate: candidate p95 latency 1,555 ms against 563 ms (one laptop, four calls side by side). | `stage12-ai-platform/docs/session-handoff.md` | private | 20be9ed | yes |
| C53 | 12 | measured-live | Live model gate: the candidate cost $0.019 per 1,000 requests against $0.151, about an eighth. | `stage12-ai-platform/docs/session-handoff.md` | private | 20be9ed | yes |
| C54 | 12 | measured-live | Live model gate: the candidate scored 83/84 on safety recall; the mark is 100%. | `stage12-ai-platform/docs/session-handoff.md` | private | 20be9ed | yes |
| C55 | 12 | spend | Stage 12 real-model spend: $0.576170 of $3.00; the one gate run cost $0.190243. | `stage12-ai-platform/docs/m7-live-runs.md` | private | 20be9ed | yes |
| C65 | 12 | measured-live | Reading the gate's misses: the candidate never gave a planted label, and no safety case got a wrong label from either model; the misses were one vague case and right labels followed by extra text. Stage 12's conclusion: neither model meets the marks, so the platform needs guardrails around any model. | `stage12-ai-platform/docs/session-handoff.md` | private | 20be9ed | yes |
| C66 | 12 | measured-live | A mechanics test on real models (not a promotion decision): shadow, then a canary that rolled back automatically at the first check after 20 of 513 requests reached the candidate. | `stage12-ai-platform/docs/session-handoff.md` | private | 20be9ed | yes |
| C56 | 12 | mock | MOCK: with the main provider down the gateway answered 200 of 200 by failover; direct calls answered 0 of 200. | `stage12-ai-platform/README.md` | private | 20be9ed | yes |
| C57 | 12 | test-evidence | 46 of 46 planted bugs were caught across 13 guards. | `stage12-ai-platform/README.md` | private | 20be9ed | yes |
| C58 | 12 | mock | MOCK: a model that fails only at run time was rolled back automatically after 20 of 379 requests, in 12 of 12 runs. | `stage12-ai-platform/README.md` | private | 20be9ed | yes |
| C59 | 12 | mock | MOCK: a candidate that scored 60/60 on the cases it was built with scored 19/40 on sealed cases. | `stage12-ai-platform/README.md` | private | 20be9ed | yes |
| C60 | 12 | target-in-source | Stage 12's draft gateway targets: 99.9% availability, at most 25 ms added at p95. Targets, not measurements. | `stage12-ai-platform/docs/slos.md` | private | 20be9ed | yes |
| C61 | 12 | design | The model-change path: eval gate, shadow, canary at 5%, 25%, 50%, automatic rollback. | `stage12-ai-platform/README.md` | private | 20be9ed | yes |
| C62 | 12 | decision | Stage 12 ADR 0001: a real company would adopt a proven gateway and keep the policy and model-change pipeline as custom code. | `stage12-ai-platform/docs/adr/0001-thin-gateway-in-python.md` | private | 20be9ed | yes |
| C63 | 12 | measured-live | The candidate used 43% more input tokens for the same requests and still cost about an eighth. | `stage12-ai-platform/docs/session-handoff.md` | private | 20be9ed | yes |
| C70 | 1 | measured-live | Knowledge assistant (Stage 1): $0.18 per 1,000 questions. | `hotel-ops-assistant/README.md` | `vamsialladev/hotel-ops-assistant` | a5b55fc | yes |
| C71 | 2 | measured-live | Guest request agent (Stage 2): $1.24 per 1,000 emails. | `guest-request-agent/README.md` | `vamsialladev/guest-request-agent` | 9d64447 | yes |
