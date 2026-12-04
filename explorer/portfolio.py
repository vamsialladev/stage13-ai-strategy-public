"""The 15 use cases: scores from data/use_cases.json, the published formula from tools/portfolio_score.py, and each
candidate's owner, sourcing and kill criteria from the tables in docs/02-use-case-portfolio.md.

Weights are exponents: priority = value^wv x feasibility^wf x (6 - risk)^wr. At weights of 1 this is exactly the
published priority (value x feasibility x (6 - risk)), so the published ranking is the default view.
"""

from __future__ import annotations

import portfolio_score  # tools/, standard library only

from explorer import sources

DOC = "02-use-case-portfolio.md"
SECTIONS = {
    "Run: built, measured, human-approved": "Kill criteria",
    "Pilot: promising, not yet proven": "Kill criteria",
    "Build next": "Kill criteria",
    "Later, or not this year": "What would change the answer",
    "Stop, and won't do": "Why",
}
DEFAULT = {"value": 1.0, "feasibility": 1.0, "risk": 1.0}


def details() -> dict[str, dict]:
    """By use-case ID: the doc section, sourcing, owner, success metrics and the stop rule, as written in docs/02."""
    out: dict[str, dict] = {}
    for heading, rule_column in SECTIONS.items():
        for row in sources.table(DOC, heading)["rows"]:
            out[row["ID"]] = {
                "section": heading,
                "sourcing": row.get("Build, buy or partner") or row.get("Verdict", ""),
                "owner": row.get("Owner") or row.get("Owner of the decision", ""),
                "success": row.get("Success metrics", ""),
                "rule_kind": rule_column,
                "rule": row[rule_column],
            }
    return out


def weighted_priority(case: dict, weights: dict[str, float]) -> float:
    portfolio_score.priority(case)  # the published validation: scores must be 1 to 5
    return (case["value"] ** weights["value"]) * (case["feasibility"] ** weights["feasibility"]) * ((6 - case["risk"]) ** weights["risk"])


def ranking(weights: dict[str, float] | None = None, cases: list[dict] | None = None) -> list[dict]:
    """Highest weighted priority first; ties as in the published ranking (lower risk, then ID).

    Each row carries its published rank and priority, so a visitor sees what their weights changed.
    """
    weights = weights or DEFAULT
    cases = cases if cases is not None else sources.use_cases()
    published = {case["id"]: rank for rank, case in enumerate(portfolio_score.ranked(cases), start=1)}
    info = details()
    rows = []
    for case in cases:
        rows.append(
            {
                **case,
                "priority": weighted_priority(case, weights),
                "published_priority": portfolio_score.priority(case),
                "published_rank": published[case["id"]],
                **info.get(case["id"], {}),
            }
        )
    rows.sort(key=lambda r: (-round(r["priority"], 9), r["risk"], r["id"]))
    for rank, row in enumerate(rows, start=1):
        row["rank"] = rank
        row["moved"] = row["published_rank"] - rank  # positive: moved up
    return rows


def show_priority(value: float) -> str:
    """Whole numbers as integers (the published scale); otherwise one decimal."""
    return str(int(round(value))) if abs(value - round(value)) < 1e-9 else f"{value:.1f}"
