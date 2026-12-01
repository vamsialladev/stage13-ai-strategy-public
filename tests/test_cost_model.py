"""Tests for tools/cost_model.py: the arithmetic, on small made-up inputs."""

from __future__ import annotations

from decimal import Decimal

import cost_model as cm
import pytest

MEASURED = {
    "knowledge_assistant_cost_per_1000": Decimal("0.20"),
    "guest_agent_cost_per_1000": Decimal("1.00"),
    "loyalty_cost_per_case_nocache": Decimal("0.002"),
    "loyalty_cost_per_case_cached": Decimal("0.001"),
    "arm_a_cost_per_case": Decimal("0.002"),
    "arm_b_cost_per_case": Decimal("0.0005"),
    "gate_run_cost": Decimal("0.25"),
    "loyalty_eval_run_cost": Decimal("0.10"),
}
ASSUMPTIONS = {
    "properties": [2, 100],
    "volume_per_property_per_month": {
        "loyalty_cases": {"low": 100, "base": 200, "high": 400},
        "knowledge_questions": {"low": 500, "base": 1000, "high": 2000},
        "guest_emails": {"low": 250, "base": 500, "high": 1000},
    },
    "overhead_multiplier": {"value": 2.0},
    "evaluation_runs": {
        "model_change_gate_runs_per_year": 4,
        "regression_runs_per_use_case_per_month": 2,
        "use_cases_with_regression_runs": 3,
    },
    "people": {
        "loaded_cost_per_fte_year": {"low": 130000, "base": 260000, "high": 390000},
        "loading_factor": {"value": 1.3},
        "fte_years_in_year_one": {"2": 4.5, "100": 10.0},
        "fte_years_sensitivity": {"2": {"low": 3.0, "base": 4.5, "high": 6.0}, "100": {"low": 8.0, "base": 10.0, "high": 15.0}},
    },
    "tooling_per_month": {"low": 100, "base": 1000, "high": 2000},
    "guardrail_multiple": {"value": 3},
    "pricier_model_multiple": {"value": 10},
    "gateway_build_vs_buy": {
        "years": 3,
        "build": {"engineer_months_to_harden": 6, "fte_to_run": 0.5, "subscription_per_month": 0},
        "adopt": {"engineer_months_to_integrate": 3, "fte_to_run": 0.25, "subscription_per_month": 500},
    },
}
ORIGIN = dict.fromkeys(MEASURED, "C00")


@pytest.mark.parametrize(
    ("value", "text"),
    [
        ("0", "$0"),
        ("0.00056", "$0.000560"),
        ("0.0012745", "$0.001275"),
        ("3.176", "$3.18"),
        ("999.994", "$999.99"),
        ("1375.4", "$1,375"),
        ("1008098.004", "$1,008,098"),
    ],
)
def test_money_keeps_enough_decimals_for_small_unit_costs(value: str, text: str) -> None:
    assert cm.money(Decimal(value)) == text


def test_percent_is_rounded_to_two_places() -> None:
    assert cm.percent(Decimal("0.000097")) == "0.01%"
    assert cm.percent(Decimal("0.01224")) == "1.22%"


def test_unit_costs_turn_per_thousand_prices_into_one_unit() -> None:
    units = cm.unit_costs(MEASURED)
    assert units["knowledge_question"] == Decimal("0.0002")
    assert units["guest_email"] == Decimal("0.001")
    assert units["loyalty_case_template_routing"] == Decimal("0.0005")


def test_monthly_spend_is_unit_cost_times_volume_times_properties() -> None:
    units = cm.unit_costs(MEASURED)
    row = cm.monthly_model_spend(units, ASSUMPTIONS, 2, "base")
    assert row["knowledge"] == Decimal("0.4")  # 0.0002 x 1,000 x 2
    assert row["guest"] == Decimal("1.0")  # 0.001 x 500 x 2
    assert row["loyalty"] == Decimal("0.4")  # 0.001 x 200 x 2, caching on
    assert row["total"] == Decimal("1.8")


def test_spend_scales_in_a_straight_line_with_properties() -> None:
    units = cm.unit_costs(MEASURED)
    two = cm.monthly_model_spend(units, ASSUMPTIONS, 2, "high")["total"]
    hundred = cm.monthly_model_spend(units, ASSUMPTIONS, 100, "high")["total"]
    assert hundred == two * 50


def test_evaluation_spend_counts_gate_runs_and_regression_runs() -> None:
    # 4 gate runs x 0.25, plus 2 runs x 3 use cases x 12 months x 0.10
    assert cm.evaluation_spend_per_year(MEASURED, ASSUMPTIONS) == Decimal("8.20")


def test_the_annual_model_budget_doubles_the_year_and_adds_evaluation() -> None:
    units = cm.unit_costs(MEASURED)
    assert cm.annual_model_budget(MEASURED, units, ASSUMPTIONS, 2, "base") == Decimal("51.40")  # 1.8 x 12 x 2 + 8.20


def test_year_one_budget_adds_people_tools_and_models() -> None:
    units = cm.unit_costs(MEASURED)
    row = cm.year_one_budget(MEASURED, units, ASSUMPTIONS, 2, "base")
    assert row["people"] == Decimal("1170000")  # 4.5 x 260,000
    assert row["tooling"] == Decimal("12000")
    assert row["total"] == Decimal("1182051.40")
    assert row["model_share"] == Decimal("51.40") / Decimal("1182051.40")


def test_head_count_sensitivity_moves_only_the_team_then_everything_at_the_corners() -> None:
    units = cm.unit_costs(MEASURED)
    rows = cm.headcount_sensitivity(MEASURED, units, ASSUMPTIONS, 2)
    assert rows["base"]["total"] == cm.year_one_budget(MEASURED, units, ASSUMPTIONS, 2, "base")["total"]
    assert rows["low"]["people"] == Decimal("780000")  # 3.0 x 260,000, the base cost per person
    assert rows["high"]["total"] - rows["base"]["total"] == Decimal("390000")  # 1.5 more FTE-years, nothing else moves
    low_corner = cm.year_one_budget(MEASURED, units, ASSUMPTIONS, 2, "low")
    assert rows["corner_low"]["people"] == Decimal("390000")  # 3.0 x 130,000
    assert rows["corner_low"]["total"] == Decimal("390000") + low_corner["tooling"] + low_corner["model"]
    assert rows["corner_low"]["total"] < rows["low"]["total"] < rows["high"]["total"] < rows["corner_high"]["total"]


def test_the_real_base_head_counts_agree_between_the_two_tables() -> None:
    people = cm.load_inputs()[2]["people"]
    for properties, fte in people["fte_years_in_year_one"].items():
        if properties != "why":
            assert people["fte_years_sensitivity"][properties]["base"] == fte


def test_build_against_adopt_counts_engineer_time_and_subscription() -> None:
    result = cm.gateway_build_vs_buy(ASSUMPTIONS)
    assert result["build"]["fte_years"] == Decimal("2.0")  # 6/12 + 0.5 x 3
    assert result["build"]["total"] == Decimal("520000")
    assert result["adopt"]["fte_years"] == Decimal("1.0")  # 3/12 + 0.25 x 3
    assert result["adopt"]["total"] == Decimal("278000")  # 260,000 + 500 x 36


def test_the_output_says_what_is_measured_and_what_is_projected() -> None:
    text = cm.render(MEASURED, ORIGIN, ASSUMPTIONS)
    assert "Simulated engagement" in text
    assert "## 1. Unit costs (measured" in text
    assert text.count("(projection") >= 5
    assert "fully-loaded cost = salary × about 1.3" in text
    assert "| base | $260,000 | $200,000 |" in text  # the salary a loaded cost implies


def test_the_real_inputs_load_and_every_measured_cost_names_its_citation() -> None:
    measured, origin, assumptions = cm.load_inputs()
    assert set(MEASURED) <= set(measured)
    assert all(origin[name].startswith("C") for name in measured)
    assert assumptions["properties"] == [2, 20, 100]
    loaded = assumptions["people"]["loaded_cost_per_fte_year"]
    assert [loaded[name] for name in cm.SCENARIOS] == [180000, 220000, 280000]  # the owner's figures
    assert assumptions["people"]["loading_factor"]["value"] == 1.3


def test_the_stored_output_matches_a_fresh_run(capsys: pytest.CaptureFixture) -> None:
    assert cm.main(["--check"]) == 0
    assert "PASS" in capsys.readouterr().out
