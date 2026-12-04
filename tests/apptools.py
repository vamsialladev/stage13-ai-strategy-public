"""Helpers the app tests and the planted-bug tests share: render the app, read its text, trace its numbers."""

from __future__ import annotations

import re
from pathlib import Path

from streamlit.testing.v1 import AppTest

from explorer import ROOT, budget, plan, portfolio, sources

APP = ROOT / "streamlit_app.py"
NUMBER = re.compile(r"\$?\d[\d,]*(?:\.\d+)?%?")
URL = re.compile(r"https?://\S+")
WEIGHT_SETS = [portfolio.DEFAULT, {"value": 1.0, "feasibility": 1.0, "risk": 0.0}, {"value": 2.0, "feasibility": 0.5, "risk": 1.25}]


def render(path: Path = APP) -> AppTest:
    return AppTest.from_file(str(path), default_timeout=60).run()


def page_text(at: AppTest) -> str:
    """Every piece of text a visitor reads: headings, prose, notes, metrics and every table cell (links removed)."""
    parts: list[str] = []
    for kind in ("title", "header", "subheader", "markdown", "caption", "info", "warning", "error", "success"):
        parts += [str(element.value) for element in getattr(at, kind)]
    for metric in at.metric:
        parts += [metric.label, str(metric.value)]
    for frame in at.dataframe:
        parts.append(frame.value.to_csv(index=False, sep="|"))  # commas would join neighbouring cells into one number
    return URL.sub(" ", "\n".join(parts))


def norm(token: str) -> str:
    return token.replace("$", "").replace(",", "").rstrip("%")


def tokens(text: str) -> set[str]:
    return {norm(t) for t in NUMBER.findall(URL.sub(" ", text))}


def allowed_numbers() -> set[str]:
    """Numbers a page may show: those written in the documents and data files, and those the explorer computes
    from them with the published code (the audit checks the computed ones against the stored cost model)."""
    allowed: set[str] = set()
    for path in [*(ROOT / "docs").rglob("*.md"), *(ROOT / "data").glob("*.json")]:
        allowed |= tokens(path.read_text(encoding="utf-8"))
    for props in budget.properties():
        for team in budget.TEAMS:
            view = budget.view(props, team)
            shown = [
                budget.money(view[k])
                for k in (
                    "people",
                    "tooling",
                    "model",
                    "total",
                    "per_property",
                    "model_per_property",
                    "total_per_request",
                    "model_per_request",
                    "range_low",
                    "range_high",
                )
            ]
            shown += [budget.percent(view["model_share"]), str(view["fte"]), f"{view['requests_a_year']:,}", str(props)]
            shown += [budget.money(v) for v in view["monthly_model"].values()]
            shown += [budget.money(u["cost"]) for u in view["units"].values()]
            allowed |= {norm(s) for s in shown}
    for weights in WEIGHT_SETS:
        rows = portfolio.ranking(weights)
        allowed |= {portfolio.show_priority(r["priority"]) for r in rows} | {str(r["rank"]) for r in rows} | {str(abs(r["moved"])) for r in rows}
        allowed.add(str(len(rows)))
    allowed |= {str(len(plan.role_duties(role))) for role in plan.raci()["roles"]} | {str(len(plan.raci()["rows"]))}
    allowed |= {str(n) for n in range(len(sources.citations()) + 1)}  # "Showing n of 57 entries"
    return allowed


def untraced(at: AppTest, allowed: set[str]) -> set[str]:
    return tokens(page_text(at)) - allowed


def label_problems(at: AppTest) -> list[str]:
    """The simulated-organisation note and the projection labels a visitor must see."""
    problems = []
    if not any("Simulated organisation" in w.value and "projection" in w.value and "not a measurement" in w.value for w in at.warning):
        problems.append("the simulated-organisation note is missing")
    if not any("Projection" in i.value and "Not a measurement" in i.value for i in at.info):
        problems.append("the budget's projection note is missing")
    if not any("(projection)" in m.label for m in at.metric):
        problems.append("the year-one total is not labelled a projection")
    if not any("(projection)" in s.value for s in at.subheader):
        problems.append("the budget heading is not labelled a projection")
    return problems


def budget_problems(at: AppTest, props: int = 2, team: str = "base") -> list[str]:
    """Slot check: each budget figure sits in its own place. The number trace only proves a figure exists somewhere;
    a per-property figure doubled at 2 properties equals the total, which the trace accepts."""
    view = budget.view(props, team)
    money = budget.money
    problems = []
    metrics = [m.value for m in at.metric]
    expected = [money(view["total"]), money(view["people"]), money(view["tooling"]), money(view["model"])]
    if metrics != expected:
        problems.append(f"budget metrics {metrics} are not {expected}")
    economics = next((f.value for f in at.dataframe if "Projected" in f.value.columns), None)
    want = [
        money(view["per_property"]),
        money(view["model_per_property"]),
        f"{view['requests_a_year']:,}",
        money(view["total_per_request"]),
        money(view["model_per_request"]),
    ]
    if economics is None or list(economics["Projected"]) != want:
        problems.append("unit economics differ from the cost model's figures")
    return problems


def interact(at: AppTest) -> list[AppTest]:
    """Walk every choice a visitor can make that changes numbers; return each state's page for checking."""
    states = []
    for weights in WEIGHT_SETS:
        for name, value in weights.items():
            at.slider(key=f"w_{name}").set_value(value)
        states.append(at.run())
    for props in budget.properties():
        for team in budget.TEAMS:
            at.radio(key="props").set_value(props)
            at.radio(key="team").set_value(team)
            state = at.run()
            problems = budget_problems(state, props, team)
            if problems:
                raise AssertionError(f"{props} properties, {team} team: {problems}")
            states.append(state)
    for quarter in ("Q1", "Q2", "Q3", "Q4"):
        at.segmented_control(key="quarter").set_value(quarter)
        states.append(at.run())
    for role in plan.raci()["roles"]:
        at.selectbox(key="role").set_value(role)
        states.append(at.run())
    return states
