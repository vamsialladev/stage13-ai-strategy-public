# Use-case ranking

> Simulated engagement for a fictional hotel group; synthetic data. **Generated** by
> `python tools/portfolio_score.py` from `data/use_cases.json`. Do not edit by hand. Scores are the
> author's judgment on a 1 to 5 scale, not measurements. Priority = value × feasibility × (6 − risk).

| Rank | ID | Candidate | Value | Feasibility | Risk | Priority | Sourcing | Verdict | State |
|---|---|---|---|---|---|---|---|---|---|
| 1 | U05 | Model-change gate: evaluation, shadow, canary, automatic rollback | 5 | 4 | 1 | 100 | Build | Run | Gate ran once on real models; shadow, canary and rollback run once on real traffic as a mechanics test (Stage 12) |
| 2 | U08 | Shared evaluation harness and release gates | 4 | 5 | 1 | 100 | Build | Run | Built (Stage 3) |
| 3 | U01 | Loyalty support drafts, supervisor approves every adjustment | 4 | 5 | 2 | 80 | Build | Run | Built and measured (Stage 9) |
| 4 | U06 | Knowledge assistant for staff, with citations | 3 | 5 | 1 | 75 | Build | Run | Built and measured (Stages 1 and 4) |
| 5 | U03 | Templates first for routine loyalty cases, model for the rest | 4 | 4 | 2 | 64 | Build | Pilot | Passed its three-run sealed comparison, with one gap to fix (Stage 11) |
| 6 | U04 | One AI gateway: keys, quotas, failover, cost per team | 4 | 4 | 2 | 64 | Buy the data plane, build the policy | Build next | Built against mock providers (Stage 12) |
| 7 | U07 | Guest request email drafts, staff approve before sending | 4 | 4 | 2 | 64 | Build | Run | Built and measured (Stages 2 and 4) |
| 8 | U02 | Prompt caching on every agent loop | 2 | 5 | 1 | 50 | Build (a provider feature we switch on) | Run | Measured (Stage 9, Milestone 13) |
| 9 | U09 | Points-posting incident investigator, read-only, recovery approved by a second person | 4 | 3 | 3 | 36 | Build | Pilot | Built on mock providers; no real model has run (Stage 10) |
| 10 | U15 | Room pricing and revenue management model | 5 | 2 | 3 | 30 | Buy from a specialist vendor | Buy, not build | Not built; outside the AI team's build list |
| 11 | U10 | Answer cache for public policy questions, in front of the knowledge assistant | 2 | 3 | 2 | 24 | Build, inside the gateway | Later | Idea with one supporting count (Stage 9 backlog) |
| 12 | U12 | Guest-facing chat with no staff member in the loop | 4 | 2 | 4 | 16 | Partner | Not this year | Not built |
| 13 | U13 | Points adjustments or refunds with no human approval | 3 | 3 | 5 | 9 | None | Won't do | Ruled out by policy |
| 14 | U14 | AI screening of job applicants | 2 | 3 | 5 | 6 | None | Won't do | Ruled out by policy |
| 15 | U11 | Self-hosted open-weight model for loyalty drafts | 1 | 2 | 4 | 4 | Build | Stop | Measured and failed the bar on two GPUs (Stage 11) |

## Sensitivity: what if one candidate's scores are wrong by a point?

Each row re-scores **that candidate alone**, the others staying at base. Low: value and feasibility one point
lower and risk one point higher. High: the reverse. Scores stay within 1 to 5. The rank is where the
candidate would then sit among the same candidates.

| ID | Candidate | Verdict | Priority: low | base | high | Rank: low | base | high |
|---|---|---|---|---|---|---|---|---|
| U05 | Model-change gate: evaluation, shadow, canary, automatic rollback | Run | 48 | 100 | 125 | 8 | 1 | 1 |
| U08 | Shared evaluation harness and release gates | Run | 48 | 100 | 125 | 8 | 2 | 1 |
| U01 | Loyalty support drafts, supervisor approves every adjustment | Run | 36 | 80 | 125 | 8 | 3 | 1 |
| U06 | Knowledge assistant for staff, with citations | Run | 32 | 75 | 100 | 9 | 4 | 2 |
| U03 | Templates first for routine loyalty cases, model for the rest | Pilot | 27 | 64 | 125 | 10 | 5 | 1 |
| U04 | One AI gateway: keys, quotas, failover, cost per team | Build next | 27 | 64 | 125 | 10 | 6 | 1 |
| U07 | Guest request email drafts, staff approve before sending | Run | 27 | 64 | 125 | 10 | 7 | 1 |
| U02 | Prompt caching on every agent loop | Run | 16 | 50 | 75 | 11 | 8 | 4 |
| U09 | Points-posting incident investigator, read-only, recovery approved by a second person | Pilot | 12 | 36 | 80 | 12 | 9 | 4 |
| U15 | Room pricing and revenue management model | Buy, not build | 8 | 30 | 60 | 13 | 10 | 8 |
| U10 | Answer cache for public policy questions, in front of the knowledge assistant | Later | 6 | 24 | 60 | 13 | 11 | 8 |
| U12 | Guest-facing chat with no staff member in the loop | Not this year | 3 | 16 | 45 | 15 | 12 | 9 |
| U13 | Points adjustments or refunds with no human approval | Won't do | 4 | 9 | 32 | 15 | 13 | 10 |
| U14 | AI screening of job applicants | Won't do | 2 | 6 | 24 | 15 | 14 | 12 |
| U11 | Self-hosted open-weight model for loyalty drafts | Stop | 1 | 4 | 18 | 15 | 15 | 12 |

## Sensitivity: every candidate scored low, or every candidate scored high

| Scenario | Order, highest priority first |
|---|---|
| low | U05, U08, U01, U06, U03, U04, U07, U02, U09, U15, U10, U13, U12, U14, U11 |
| base | U05, U08, U01, U06, U03, U04, U07, U02, U09, U15, U10, U12, U13, U14, U11 |
| high | U01, U03, U04, U05, U07, U08, U06, U09, U02, U10, U15, U12, U13, U14, U11 |
