"""Year-one budget and unit economics, computed by tools/cost_model.py's own functions (the same code that writes
docs/generated/cost-model.md). Unit costs are measured; every other figure is a projection from labelled
assumptions in data/assumptions.json.
"""

from __future__ import annotations

from decimal import Decimal

import cost_model  # tools/, standard library only

TEAMS = {"lean": "low", "base": "base", "large": "high"}  # what a visitor picks -> the cost model's head-count scenario
UNIT_LABELS = {
    "knowledge_question": "One staff question, knowledge assistant",
    "guest_email": "One guest email, guest request agent",
    "loyalty_case_no_cache": "One loyalty case, no caching",
    "loyalty_case_cached": "One loyalty case, prompt caching on",
    "loyalty_case_api_stage11": "One loyalty case, API for every case (Stage 11 arm A)",
    "loyalty_case_template_routing": "One loyalty case, templates first (Stage 11 arm B, 3 sealed runs)",
}
UNIT_SOURCE = {  # unit cost -> the measured input it is computed from (its registry entry is looked up, not typed)
    "knowledge_question": "knowledge_assistant_cost_per_1000",
    "guest_email": "guest_agent_cost_per_1000",
    "loyalty_case_no_cache": "loyalty_cost_per_case_nocache",
    "loyalty_case_cached": "loyalty_cost_per_case_cached",
    "loyalty_case_api_stage11": "arm_a_cost_per_case",
    "loyalty_case_template_routing": "arm_b_cost_per_case",
}


def inputs():
    measured, origin, assumptions = cost_model.load_inputs()
    return measured, origin, assumptions, cost_model.unit_costs(measured)


def properties() -> list[int]:
    return list(inputs()[2]["properties"])


def view(props: int, team: str) -> dict:
    """Everything the Budget tab shows for one choice, as Decimals (format with cost_model.money)."""
    if team not in TEAMS:
        raise ValueError(f"team must be one of {sorted(TEAMS)}")
    measured, origin, assumptions, units = inputs()
    if props not in assumptions["properties"]:
        raise ValueError(f"properties must be one of {assumptions['properties']}")
    scenario = TEAMS[team]
    base = cost_model.year_one_budget(measured, units, assumptions, props, "base")
    heads = cost_model.headcount_sensitivity(measured, units, assumptions, props)
    chosen = heads[scenario]  # this team size at the base cost per person, base tools and base volumes
    total = chosen["total"]
    month = cost_model.monthly_model_spend(units, assumptions, props, "base")
    volume = assumptions["volume_per_property_per_month"]
    requests_a_year = sum(Decimal(volume[k]["base"]) for k in ("knowledge_questions", "guest_emails", "loyalty_cases")) * props * 12
    return {
        "properties": props,
        "team": team,
        "fte": chosen["fte"],
        "people": chosen["people"],
        "tooling": base["tooling"],
        "model": base["model"],
        "total": total,
        "model_share": base["model"] / total,
        "per_property": total / props,
        "model_per_property": base["model"] / props,
        "requests_a_year": requests_a_year,
        "total_per_request": total / requests_a_year,
        "model_per_request": base["model"] / requests_a_year,
        "range_low": heads["corner_low"]["total"],
        "range_high": heads["corner_high"]["total"],
        "team_totals": {name: heads[TEAMS[name]]["total"] for name in TEAMS},
        "monthly_model": month,
        "units": {name: {"label": UNIT_LABELS[name], "cost": units[name], "citation": origin[UNIT_SOURCE[name]]} for name in UNIT_LABELS},
        "loaded_cost": Decimal(assumptions["people"]["loaded_cost_per_fte_year"]["base"]),
        "assumption_notes": {
            "people": assumptions["people"]["fte_years_sensitivity"]["why"],
            "cost": assumptions["people"]["loaded_cost_per_fte_year"]["why"],
            "tooling": assumptions["tooling_per_month"]["why"],
            "volume": assumptions["scaling_rule"],
            "overhead": assumptions["overhead_multiplier"]["why"],
        },
    }


money = cost_model.money
percent = cost_model.percent
