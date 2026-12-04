"""Unit tests for the explorer package: each module reads its sources and reproduces the published figures."""

from __future__ import annotations

import portfolio_score
import pytest

from explorer import ROOT, audit, budget, evidence, plan, portfolio, sources


def test_audit_passes():
    assert audit.run() == []
    assert audit.main() == 0


# --- sources ---------------------------------------------------------------------------------------------------------


def test_plain_turns_tags_and_links_into_reader_text():
    assert sources.plain("At $0.003 {M} {T}, see [the log](x.md) {C35}") == "At $0.003 [cost model] [target], see the log [C35]"
    assert sources.plain("**Build**") == "Build"
    assert sources.tags("a {C01} b {P} c {A}") == ["C01", "P", "A"]


def test_tables_parse_every_row_and_raise_on_a_bad_row(tmp_path, monkeypatch):
    found = sources.table("02-use-case-portfolio.md", "Run: built, measured, human-approved")
    assert found["columns"][0] == "ID" and found["rows"]
    (tmp_path / "bad.md").write_text("# H\n\n| a | b |\n|---|---|\n| 1 | 2 | 3 |\n", encoding="utf-8")
    (tmp_path / "good.md").write_text("# H\n\n| a | b |\n|---|---|\n| 1 | 2 |\n", encoding="utf-8")
    monkeypatch.setattr(sources, "DOCS", tmp_path)
    sources.tables.cache_clear()
    try:
        with pytest.raises(ValueError, match="3 cells, expected 2"):
            sources.tables("bad.md")
        assert sources.table("good.md", "H")["rows"] == [{"a": "1", "b": "2"}]
        with pytest.raises(KeyError):
            sources.table("good.md", "No such heading")
    finally:
        sources.tables.cache_clear()


# --- portfolio -------------------------------------------------------------------------------------------------------


def test_default_ranking_is_the_published_one():
    cases = sources.use_cases()
    assert [r["id"] for r in portfolio.ranking()] == [c["id"] for c in portfolio_score.ranked(cases)]
    assert all(r["moved"] == 0 for r in portfolio.ranking())
    assert [r["id"] for r in portfolio.ranking()][:3] == ["U05", "U08", "U01"]


def test_every_candidate_has_sourcing_owner_and_a_stop_rule():
    rows = portfolio.ranking()
    assert len(rows) == 15
    for row in rows:
        assert row["sourcing"] and row["rule"] and row["section"] in portfolio.SECTIONS


def test_weights_change_the_order_but_never_the_scores():
    before = {r["id"]: (r["value"], r["feasibility"], r["risk"]) for r in portfolio.ranking()}
    no_risk = portfolio.ranking({"value": 1.0, "feasibility": 1.0, "risk": 0.0})
    assert {r["id"]: (r["value"], r["feasibility"], r["risk"]) for r in no_risk} == before
    assert any(r["moved"] for r in no_risk)
    # with risk ignored, a high-risk candidate can no longer be held down by its risk score
    assert portfolio.weighted_priority({"value": 5, "feasibility": 2, "risk": 5}, {"value": 1, "feasibility": 1, "risk": 0}) == 10


def test_weighted_priority_keeps_the_published_validation():
    with pytest.raises(ValueError):
        portfolio.weighted_priority({"id": "X", "value": 9, "feasibility": 1, "risk": 1}, portfolio.DEFAULT)


def test_show_priority():
    assert portfolio.show_priority(20.0) == "20"
    assert portfolio.show_priority(37.416) == "37.4"


# --- budget ----------------------------------------------------------------------------------------------------------


@pytest.mark.parametrize(("props", "low", "high"), [(2, "$636,049", "$1,728,251"), (100, "$1,807,375", "$6,219,470")])
def test_budget_range_is_the_cost_model_corners(props, low, high):
    view = budget.view(props, "base")
    assert (budget.money(view["range_low"]), budget.money(view["range_high"])) == (low, high)


def test_budget_team_sizes():
    totals = {team: budget.money(budget.view(2, team)["total"]) for team in budget.TEAMS}
    assert totals == {"lean": "$788,098", "base": "$1,008,098", "large": "$1,338,098"}
    view = budget.view(2, "base")
    assert view["people"] + view["tooling"] + view["model"] == view["total"]
    assert 0 < view["model_share"] < 1


def test_budget_rejects_choices_it_has_no_figures_for():
    with pytest.raises(ValueError):
        budget.view(3, "base")
    with pytest.raises(ValueError):
        budget.view(2, "huge")


def test_every_unit_cost_carries_its_registry_citation():
    ids = {c["id"] for c in sources.citations()}
    for unit in budget.view(2, "base")["units"].values():
        assert unit["citation"] in ids and unit["cost"] > 0


# --- plan ------------------------------------------------------------------------------------------------------------


def test_roadmap_has_four_quarters_with_milestones():
    quarters = plan.quarters()
    assert [q["quarter"] for q in quarters] == ["Q1", "Q2", "Q3", "Q4"]
    assert all(q["milestones"] and q["theme"] for q in quarters)
    assert plan.stopped()


def test_spokes_are_the_embedded_hires_in_the_team_plan():
    team_plan = (ROOT / "docs" / "08-team-and-talent.md").read_text(encoding="utf-8")
    for spoke in plan.SPOKES:
        assert f"Embedded AI engineer, {spoke}." in team_plan


def test_raci_roles_and_the_diagram():
    table = plan.raci()
    assert len(table["roles"]) == 8 and len(table["rows"]) == 12
    assert set(plan.HUB_ROLES + plan.SPOKE_ROLES) <= set(table["roles"])
    dot = plan.diagram("Head of AI")
    assert dot.startswith("digraph") and dot.count("{") == dot.count("}")
    assert '"Head of AI" [label="Head of AI", shape=box, style="rounded,filled", fillcolor="#1E4636"' in dot
    for role in table["roles"]:
        assert f'label="{role}"' in dot


def test_role_duties_explain_the_letters():
    duties = plan.role_duties("Head of AI")
    assert duties and all(d["meaning"] for d in duties)
    assert all("I" not in d["role"].split(", ") for d in duties)


def test_operating_model_tables():
    assert len(plan.ownership()) >= 5
    assert len(plan.model_change_path()) == 6
    assert plan.alternatives()


# --- evidence --------------------------------------------------------------------------------------------------------


def test_every_entry_links_to_a_public_repo_at_a_commit():
    rows = evidence.rows()
    assert len(rows) == 57
    for row in rows:
        assert row["link"] and row["link"].startswith("https://github.com/vamsialladev/")
        assert "/blob/main/" not in row["link"]


def test_link_is_none_for_a_private_folder_and_main_without_a_pin():
    assert evidence.link("not-a-public-folder/x.md") is None
    folder = next(iter(evidence.verify_numbers.PUBLIC_REPOS))
    assert "/blob/main/" in evidence.link(f"{folder}/README.md", pins={})


def test_search_filters():
    rows = evidence.rows()
    assert evidence.search(rows) == rows
    assert all(r["stage"] == 12 for r in evidence.search(rows, stages=[12]))
    hit = evidence.search(rows, text=rows[0]["id"].lower())
    assert rows[0] in hit
    assert evidence.search(rows, text="no such words anywhere xyz") == []
