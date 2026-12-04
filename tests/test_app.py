"""The app itself: every tab renders without an exception, every interaction works, every number on every page traces
to the documents, data or the published code, and the simulated / projection labels are always on screen."""

from __future__ import annotations

import ast

import apptools
import pytest

from explorer import budget, evidence, portfolio

LAYOUT_NUMBERS = {0, 1, 2, 3, 4, 0.25, 0.6}  # 0.0 and 2.0 compare equal to 0 and 2  # column counts and ratios, tab indexes, slider bounds and step


@pytest.fixture(scope="module")
def app():
    return apptools.render()


@pytest.fixture(scope="module")
def allowed():
    return apptools.allowed_numbers()


def test_every_tab_renders_without_an_exception(app):
    assert not app.exception
    assert [t.label for t in app.tabs] == ["Portfolio", "Budget", "Roadmap and operating model", "Evidence"]
    assert len(app.dataframe) >= 10


def test_labels_are_on_screen(app):
    assert apptools.label_problems(app) == []
    assert "No model calls" in apptools.page_text(app)


def test_default_view_shows_the_published_ranking_and_base_budget(app):
    ranked = app.dataframe[0].value
    assert list(ranked["ID"]) == [r["id"] for r in portfolio.ranking()]
    assert set(ranked["Change"]) == {"same"}
    assert app.metric[0].value == budget.money(budget.view(2, "base")["total"])


def test_moving_a_weight_changes_the_ranking_and_reset_restores_it():
    at = apptools.render()
    at.slider(key="w_risk").set_value(0.0).run()
    order = list(at.dataframe[0].value["ID"])
    assert order == [r["id"] for r in portfolio.ranking({"value": 1.0, "feasibility": 1.0, "risk": 0.0})]
    assert "different rank" in at.caption[0].value
    at.button[0].click().run()
    assert list(at.dataframe[0].value["ID"]) == [r["id"] for r in portfolio.ranking()]
    assert not at.exception


def test_budget_choices_show_the_cost_model_figures():
    at = apptools.render()
    at.radio(key="props").set_value(100)
    at.radio(key="team").set_value("large")
    at.run()
    view = budget.view(100, "large")
    assert at.metric[0].value == budget.money(view["total"])
    text = apptools.page_text(at)
    assert budget.money(view["range_low"]) in text and budget.money(view["range_high"]) in text


def test_evidence_filters_and_links():
    at = apptools.render()
    frame = at.dataframe[-1].value
    assert len(frame) == len(evidence.rows())
    assert all(link.startswith("https://github.com/vamsialladev/") for link in frame["Source"])
    assert list(frame.columns)[:2] == ["ID", "Source"]  # the link stays on screen at a laptop width
    at.multiselect(key="stages").set_value([12]).run()
    assert set(at.dataframe[-1].value["Stage"]) == {12}
    at.text_input(key="search").input("no such words anywhere xyz").run()
    assert len(at.dataframe[-1].value) == 0
    assert "Showing 0 of 57" in apptools.page_text(at)


def test_every_number_on_every_page_traces_to_a_source(allowed):
    at = apptools.render()
    states = [at, *apptools.interact(apptools.render())]
    for state in states:
        assert not state.exception
        assert apptools.untraced(state, allowed) == set()
        assert apptools.label_problems(state) == []


def test_the_app_code_types_no_figures():
    """No number in streamlit_app.py beyond layout; no dollar amount or percentage in its strings."""
    tree = ast.parse(apptools.APP.read_text(encoding="utf-8"))
    numbers = {n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, int | float) and not isinstance(n.value, bool)}
    assert numbers <= LAYOUT_NUMBERS
    strings = [n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)]
    for text in strings:
        if apptools.re.fullmatch(r"#[0-9A-Fa-f]{6}", text):
            continue  # a theme colour, not a figure
        assert not apptools.re.search(r"\$\d|\d%|\d{3,}", apptools.URL.sub("", text)), text


def test_number_trace_catches_a_typed_figure(allowed):
    assert apptools.tokens("A total of $1,234,567 and 41.7%") - allowed == {"1234567", "41.7"}
