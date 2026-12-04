"""Checks that the explorer shows only what its sources say. Each returns a list of problems; none means it passed.

They compare the explorer's output with independent copies of the truth: the stored tables the cost model and the
ranker wrote (docs/generated/), the registry, and the publishing rules in tools/verify_numbers.py. Planted bugs in
tests/test_planted_bugs.py prove each check can fail.

    python -m explorer.audit      exit 1 on any problem
"""

from __future__ import annotations

import re
import sys

import portfolio_score
import verify_numbers

from explorer import budget, evidence, plan, portfolio, sources

COST_DOC = "generated/cost-model.md"
TEAM_COLUMNS = {"lean": "Total: low team", "base": "Total: base team", "large": "Total: high team"}  # independent of budget.TEAMS
SHA = re.compile(r"^[0-9a-f]{40}$")
PROBE_WEIGHTS = [
    {"value": 1.0, "feasibility": 1.0, "risk": 0.0},
    {"value": 2.0, "feasibility": 0.5, "risk": 1.25},
    {"value": 0.0, "feasibility": 0.0, "risk": 0.0},
]


def _generated(columns_start: str) -> list[dict]:
    for found in sources.tables(COST_DOC):
        if found["columns"][0] == columns_start or " | ".join(found["columns"]).startswith(columns_start):
            return found["rows"]
    raise KeyError(columns_start)


def check_portfolio() -> list[str]:
    problems = []
    cases = sources.use_cases()
    mine = portfolio.ranking()
    published = portfolio_score.ranked(cases)
    if [r["id"] for r in mine] != [c["id"] for c in published]:
        problems.append("portfolio: the ranking at weights of 1 differs from the published ranking")
    for row, case in zip(mine, published, strict=False):
        if row["id"] == case["id"] and portfolio.show_priority(row["priority"]) != str(portfolio_score.priority(case)):
            problems.append(f"portfolio: {row['id']} priority {row['priority']} is not the published {portfolio_score.priority(case)}")
    stored = {r["ID"]: r for r in sources.tables("generated/portfolio-scores.md")[0]["rows"]}
    for row in mine:
        if str(row["rank"]) != stored[row["id"]]["Rank"]:
            problems.append(f"portfolio: {row['id']} rank {row['rank']} is not the stored rank {stored[row['id']]['Rank']}")
        if not row.get("rule"):
            problems.append(f"portfolio: {row['id']} has no kill criteria or reason from docs/02")
        if row.get("sourcing", "") == "":
            problems.append(f"portfolio: {row['id']} has no build, buy or partner answer")
    if len(mine) != len(cases):
        problems.append(f"portfolio: {len(mine)} rows for {len(cases)} use cases")
    for weights in PROBE_WEIGHTS:  # weights a visitor can pick; these create ties the default view does not have
        rows = portfolio.ranking(weights)
        for row in rows:
            expected = row["value"] ** weights["value"] * row["feasibility"] ** weights["feasibility"] * (6 - row["risk"]) ** weights["risk"]
            if abs(row["priority"] - expected) > 1e-9:
                problems.append(f"portfolio: at weights {weights}, {row['id']} priority {row['priority']} is not {expected}")
        keys = [(-round(r["priority"], 9), r["risk"], r["id"]) for r in rows]
        if keys != sorted(keys) or [r["rank"] for r in rows] != list(range(1, len(rows) + 1)):
            problems.append(f"portfolio: at weights {weights}, the order breaks the rule (priority, then lower risk, then ID)")
    return problems


def check_budget() -> list[str]:
    problems = []
    year_one = {(r["Properties"], r["Scenario"]): r for r in _generated("Properties | Scenario | People (FTE-years)")}
    heads = {r["Properties"]: r for r in _generated("Properties | FTE-years: low / base / high")}
    units = {r["Unit of work"]: r for r in _generated("Unit of work | Cost | From")}
    for props in budget.properties():
        p = str(props)
        if set(budget.TEAMS) != set(TEAM_COLUMNS):
            problems.append(f"budget: team choices {sorted(budget.TEAMS)} are not lean, base and large")
            break
        for team, column in TEAM_COLUMNS.items():
            view = budget.view(props, team)
            if budget.money(view["total"]) != heads[p][column]:
                problems.append(f"budget: {props} properties, {team} team: {budget.money(view['total'])} is not the cost model's {heads[p][column]}")
            if budget.money(view["range_low"]) != heads[p]["Corner: lean and low cost"]:
                problems.append(f"budget: {props} properties: the low end of the range is not the cost model's corner")
            if budget.money(view["range_high"]) != heads[p]["Corner: large and high cost"]:
                problems.append(f"budget: {props} properties: the high end of the range is not the cost model's corner")
            if budget.money(view["model"]) != year_one[(p, "base")]["Models and evaluation"]:
                problems.append(f"budget: {props} properties: models and evaluation differ from the cost model")
            if abs(view["per_property"] * props - view["total"]) > 1 or abs(view["model_per_property"] * props - view["model"]) > 1:
                problems.append(f"budget: {props} properties: per-property figures do not add up")
        base = budget.view(props, "base")
        if budget.money(base["total"]) != year_one[(p, "base")]["Total"]:
            problems.append(f"budget: {props} properties, base team: total differs from the cost model's section 5")
    for row in budget.view(2, "base")["units"].values():
        stored = units.get(row["label"])
        if stored is None:
            problems.append(f"budget: unit '{row['label']}' is not in the cost model's table")
        elif stored["Cost"] != budget.money(row["cost"]) or stored["From"] != row["citation"]:
            problems.append(f"budget: unit '{row['label']}' cost or citation differs from the cost model")
    return problems


def check_evidence() -> list[str]:
    problems = []
    rows = evidence.rows()
    registry = sources.citations()
    if len(rows) != len(registry) or {r["id"] for r in rows} != {c["id"] for c in registry}:
        problems.append(f"evidence: {len(rows)} rows for {len(registry)} registry entries")
    public = set(verify_numbers.PUBLIC_REPOS.values())
    for row in rows:
        link = row["link"] or ""
        match = re.fullmatch(r"https://github\.com/([^/]+/[^/]+)/blob/([^/]+)/(.+)", link)
        if not match:
            problems.append(f"evidence: {row['id']} has no public link")
            continue
        repo, ref, path = match.groups()
        if repo not in public:
            problems.append(f"evidence: {row['id']} links to {repo}, which is not a public repository")
        if any(repo.endswith("/" + name) for name in verify_numbers.SNAPSHOT_OF):
            problems.append(f"evidence: {row['id']} links to a private repository name")
        if not SHA.match(ref):
            problems.append(f"evidence: {row['id']} link is not pinned to a commit ({ref})")
        if path != row["source"]:
            problems.append(f"evidence: {row['id']} link path differs from its registry source")
    report = verify_numbers.Report()
    verify_numbers.check_publishable({c["id"]: c for c in registry}, report)
    problems += [f"evidence: {e}" for e in report.errors]
    return problems


def check_plan() -> list[str]:
    problems = []
    quarters = plan.quarters()
    if [q["quarter"] for q in quarters] != ["Q1", "Q2", "Q3", "Q4"] or any(not q["milestones"] for q in quarters):
        problems.append("plan: the roadmap needs Q1 to Q4, each with milestones")
    table = plan.raci()
    if len(table["roles"]) != 8 or len(table["rows"]) != 12:
        problems.append(f"plan: RACI has {len(table['roles'])} roles and {len(table['rows'])} activities, expected 8 and 12")
    for row in table["rows"]:
        accountable = [role for role, letters in row["letters"].items() if "A" in letters]
        if len(accountable) != 1:
            problems.append(f"plan: '{row['activity']}' has {len(accountable)} accountable roles; docs/04 says exactly one")
    if len(plan.ownership()) < 5 or len(plan.model_change_path()) != 6:
        problems.append("plan: hub-and-spoke ownership or the six-step model-change path is incomplete")
    return problems


def run() -> list[str]:
    return check_portfolio() + check_budget() + check_evidence() + check_plan()


def main() -> int:
    problems = run()
    for problem in problems:
        print("FAIL ", problem)
    print("RESULT:", "FAIL" if problems else "PASS")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
