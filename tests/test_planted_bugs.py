"""Planted bugs: each test breaks the explorer in one realistic way and asserts a check catches it.

A check that cannot fail proves nothing. Every mutation here must be caught by `explorer.audit.run()` (the data
layer) or by the app checks in tests/apptools.py (labels and the number trace). Run alone to see the tally:

    python -m pytest tests/test_planted_bugs.py -v
"""

from __future__ import annotations

import apptools
import pytest

from explorer import audit, budget, evidence, plan, portfolio, sources


def _audit_catches() -> bool:
    return bool(audit.run())


# --- data layer: caught by the audit -----------------------------------------------------------------------------------


def bug_risk_weight_ignored(mp):
    mp.setattr(portfolio, "weighted_priority", lambda case, weights: case["value"] * case["feasibility"])


def bug_tie_break_reversed(mp):
    original = portfolio.ranking

    def ranking(weights=None, cases=None):
        rows = original(weights, cases)
        rows.sort(key=lambda r: (-round(r["priority"], 9), -r["risk"], r["id"]))  # higher risk first among ties
        for rank, row in enumerate(rows, start=1):
            row["rank"] = rank
        return rows

    mp.setattr(portfolio, "ranking", ranking)


def bug_portfolio_section_dropped(mp):
    mp.setattr(portfolio, "SECTIONS", {k: v for k, v in portfolio.SECTIONS.items() if k != "Stop, and won't do"})


def bug_team_sizes_swapped(mp):
    mp.setattr(budget, "TEAMS", {"lean": "high", "base": "base", "large": "low"})


def bug_range_uses_the_base_total(mp):
    original = budget.view

    def view(props, team):
        out = original(props, team)
        out["range_low"] = out["range_high"] = out["total"]
        return out

    mp.setattr(budget, "view", view)


def bug_unit_citation_swapped(mp):
    swapped = dict(budget.UNIT_SOURCE)
    swapped["guest_email"], swapped["knowledge_question"] = swapped["knowledge_question"], swapped["guest_email"]
    mp.setattr(budget, "UNIT_SOURCE", swapped)


def bug_link_to_a_private_repo(mp):
    original = evidence.link
    # vamsialladev/stage12-ai-platform-public -> vamsialladev/stage12-ai-platform, the private repository
    mp.setattr(evidence, "link", lambda source, pins=None: (original(source, pins) or "").replace("-public/blob/", "/blob/"))


def bug_link_to_main_not_the_commit(mp):
    mp.setattr(sources, "pins", lambda: {})


def bug_evidence_row_dropped(mp):
    original = evidence.rows
    mp.setattr(evidence, "rows", lambda: original()[:-1])


def bug_raci_role_lost(mp):
    original = plan.raci

    def raci():
        table = original()
        lost = table["roles"][-1]
        return {"roles": table["roles"][:-1], "rows": [{**r, "letters": {k: v for k, v in r["letters"].items() if k != lost}} for r in table["rows"]]}

    mp.setattr(plan, "raci", raci)


def bug_roadmap_quarter_empty(mp):
    original = plan.quarters
    mp.setattr(plan, "quarters", lambda: [{**q, "milestones": []} if q["quarter"] == "Q3" else q for q in original()])


AUDIT_BUGS = [
    bug_risk_weight_ignored,
    bug_tie_break_reversed,
    bug_portfolio_section_dropped,
    bug_team_sizes_swapped,
    bug_range_uses_the_base_total,
    bug_unit_citation_swapped,
    bug_link_to_a_private_repo,
    bug_link_to_main_not_the_commit,
    bug_evidence_row_dropped,
    bug_raci_role_lost,
    bug_roadmap_quarter_empty,
]


@pytest.mark.parametrize("plant", AUDIT_BUGS, ids=lambda f: f.__name__)
def test_audit_catches(plant, monkeypatch):
    assert not _audit_catches(), "the audit must pass before the bug is planted"
    plant(monkeypatch)
    assert _audit_catches(), f"{plant.__name__} was not caught"


# --- app layer: caught by the label check or the number trace ----------------------------------------------------------

APP_BUGS = {
    "projection_label_removed": ('PROJECTION = "Projection: ', 'PROJECTION = "Estimate: '),
    "simulated_note_softened": ('"**Simulated organisation, synthetic data.** ', '"**About this app.** '),
    "total_metric_unlabelled": ('a.metric("Year-one total (projection)"', 'a.metric("Year-one total"'),
    "figure_typed_into_the_app": (
        'a.metric("Year-one total (projection)", money(view["total"]))',
        'a.metric("Year-one total (projection)", "$1,234,567")',
    ),
    "per_property_doubled": ('money(view["per_property"])', 'money(view["per_property"] * 2)'),
}


@pytest.fixture(scope="module")
def allowed():
    return apptools.allowed_numbers()


@pytest.mark.parametrize("name", list(APP_BUGS))
def test_app_checks_catch(name, tmp_path, allowed):
    old, new = APP_BUGS[name]
    code = apptools.APP.read_text(encoding="utf-8")
    assert code.count(old) == 1, f"{name}: the code to mutate is not in streamlit_app.py exactly once"
    clean = apptools.render()
    assert apptools.label_problems(clean) == [] and apptools.untraced(clean, allowed) == set() and apptools.budget_problems(clean) == []
    mutant = tmp_path / "streamlit_app.py"
    mutant.write_text(code.replace(old, new), encoding="utf-8")
    at = apptools.render(mutant)
    assert not at.exception
    caught = apptools.label_problems(at) or apptools.untraced(at, allowed) or apptools.budget_problems(at)
    assert caught, f"{name} was not caught"
