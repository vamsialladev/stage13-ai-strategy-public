"""Rank the use-case candidates in data/use_cases.json.

priority = value x feasibility x (6 - risk). Scores are judgments on a 1 to 5 scale.

    python tools/portfolio_score.py            write docs/generated/portfolio-scores.md
    python tools/portfolio_score.py --check    fail if the stored table is stale, or if
                                               docs/02-use-case-portfolio.md misses a candidate

Standard library only. Simulated engagement, synthetic data.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "generated" / "portfolio-scores.md"
PORTFOLIO_DOC = ROOT / "docs" / "02-use-case-portfolio.md"
MIN_CANDIDATES, MAX_CANDIDATES = 10, 15


def priority(case: dict) -> int:
    for name in ("value", "feasibility", "risk"):
        if not 1 <= case[name] <= 5:
            raise ValueError(f"{case['id']}: {name} must be 1 to 5, got {case[name]}")
    return case["value"] * case["feasibility"] * (6 - case["risk"])


def ranked(cases: list[dict]) -> list[dict]:
    """Highest priority first; ties keep the lower risk first, then the id."""
    return sorted(cases, key=lambda c: (-priority(c), c["risk"], c["id"]))


def shifted(case: dict, scenario: str) -> dict:
    """The same candidate scored one point harder ("low") or one point kinder ("high"), kept within 1 to 5.

    Low: value and feasibility one lower, risk one higher. High: the reverse. Base: unchanged.
    """
    step = {"low": -1, "base": 0, "high": 1}[scenario]
    clamp = lambda score: max(1, min(5, score))  # noqa: E731
    return {
        **case,
        "value": clamp(case["value"] + step),
        "feasibility": clamp(case["feasibility"] + step),
        "risk": clamp(case["risk"] - step),
    }


def rank_of(cases: list[dict], case_id: str) -> int:
    return [case["id"] for case in ranked(cases)].index(case_id) + 1


def sensitivity(cases: list[dict]) -> list[dict]:
    """For each candidate: its priority and rank if it alone were scored low or high, the rest staying at base."""
    rows = []
    for case in cases:
        row = {"id": case["id"], "name": case["name"], "verdict": case["verdict"]}
        for scenario in ("low", "base", "high"):
            alone = [shifted(c, scenario) if c["id"] == case["id"] else c for c in cases]
            row[f"{scenario}_priority"] = priority(shifted(case, scenario))
            row[f"{scenario}_rank"] = rank_of(alone, case["id"])
        rows.append(row)
    return sorted(rows, key=lambda r: r["base_rank"])


def load(root: Path = ROOT) -> list[dict]:
    cases = json.loads((root / "data" / "use_cases.json").read_text(encoding="utf-8"))["use_cases"]
    ids = [case["id"] for case in cases]
    if len(set(ids)) != len(ids):
        raise ValueError("duplicate use-case id")
    if not MIN_CANDIDATES <= len(cases) <= MAX_CANDIDATES:
        raise ValueError(f"expected {MIN_CANDIDATES} to {MAX_CANDIDATES} candidates, found {len(cases)}")
    return cases


def render(cases: list[dict]) -> str:
    out = [
        "# Use-case ranking",
        "",
        "> Simulated engagement for a fictional hotel group; synthetic data. **Generated** by",
        "> `python tools/portfolio_score.py` from `data/use_cases.json`. Do not edit by hand. Scores are the",
        "> author's judgment on a 1 to 5 scale, not measurements. Priority = value × feasibility × (6 − risk).",
        "",
        "| Rank | ID | Candidate | Value | Feasibility | Risk | Priority | Sourcing | Verdict | State |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for rank, case in enumerate(ranked(cases), start=1):
        out.append(
            f"| {rank} | {case['id']} | {case['name']} | {case['value']} | {case['feasibility']} | {case['risk']} | "
            f"{priority(case)} | {case['sourcing']} | {case['verdict']} | {case['state']} |"
        )
    out += [
        "",
        "## Sensitivity: what if one candidate's scores are wrong by a point?",
        "",
        "Each row re-scores **that candidate alone**, the others staying at base. Low: value and feasibility one point",
        "lower and risk one point higher. High: the reverse. Scores stay within 1 to 5. The rank is where the",
        "candidate would then sit among the same candidates.",
        "",
        "| ID | Candidate | Verdict | Priority: low | base | high | Rank: low | base | high |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    rows = sensitivity(cases)
    for row in rows:
        out.append(
            f"| {row['id']} | {row['name']} | {row['verdict']} | {row['low_priority']} | {row['base_priority']} | "
            f"{row['high_priority']} | {row['low_rank']} | {row['base_rank']} | {row['high_rank']} |"
        )
    out += ["", "## Sensitivity: every candidate scored low, or every candidate scored high", ""]
    out += ["| Scenario | Order, highest priority first |", "|---|---|"]
    for scenario in ("low", "base", "high"):
        order = ", ".join(c["id"] for c in ranked([shifted(c, scenario) for c in cases]))
        out.append(f"| {scenario} | {order} |")
    return "\n".join(out) + "\n"


def missing_from_doc(cases: list[dict], doc: Path = PORTFOLIO_DOC) -> list[str]:
    text = doc.read_text(encoding="utf-8") if doc.is_file() else ""
    return [case["id"] for case in cases if case["id"] not in text]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    cases = load()
    text = render(cases)
    if args.check:
        failed = False
        if not OUT.is_file() or OUT.read_text(encoding="utf-8") != text:
            print("FAIL  docs/generated/portfolio-scores.md is stale: run python tools/portfolio_score.py")
            failed = True
        missing = missing_from_doc(cases)
        if missing:
            print("FAIL  docs/02-use-case-portfolio.md does not mention: " + ", ".join(missing))
            failed = True
        if not failed:
            print(f"PASS  {len(cases)} candidates ranked; the stored table matches and the portfolio names each one")
        return 1 if failed else 0
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8", newline="\n")
    print(f"Wrote {OUT.relative_to(ROOT).as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
