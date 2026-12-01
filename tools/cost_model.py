"""Cost model for the AI programme: measured unit costs times assumed volumes.

Inputs: the measured unit costs in data/citations.json ("numeric" fields) and the
assumptions in data/assumptions.json. Output: docs/generated/cost-model.md.
Every dollar figure it prints is a PROJECTION unless the table says "measured".

    python tools/cost_model.py            write the tables
    python tools/cost_model.py --check    fail if the stored tables are stale

Standard library only. Simulated engagement, synthetic data.
"""

from __future__ import annotations

import argparse
import json
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "generated" / "cost-model.md"
SCENARIOS = ("low", "base", "high")


def load_inputs(root: Path = ROOT) -> tuple[dict[str, Decimal], dict[str, str], dict]:
    """Return measured unit costs by name, the citation each came from, and the assumptions."""
    registry = json.loads((root / "data" / "citations.json").read_text(encoding="utf-8"))
    measured: dict[str, Decimal] = {}
    origin: dict[str, str] = {}
    for entry in registry["citations"]:
        for name, value in entry.get("numeric", {}).items():
            measured[name] = Decimal(value)
            origin[name] = entry["id"]
    assumptions = json.loads((root / "data" / "assumptions.json").read_text(encoding="utf-8"))
    return measured, origin, assumptions


def money(value: Decimal) -> str:
    """Dollars, with enough decimals for small unit costs."""
    if value == 0:
        return "$0"
    if value < Decimal("0.01"):
        return f"${value.quantize(Decimal('0.000001'), ROUND_HALF_UP)}"
    if value < Decimal("1000"):
        return f"${value.quantize(Decimal('0.01'), ROUND_HALF_UP)}"
    return f"${value.quantize(Decimal('1'), ROUND_HALF_UP):,}"


def percent(value: Decimal) -> str:
    return f"{(value * 100).quantize(Decimal('0.01'), ROUND_HALF_UP)}%"


def unit_costs(measured: dict[str, Decimal]) -> dict[str, Decimal]:
    """Cost of one unit of work for each way of serving it."""
    return {
        "knowledge_question": measured["knowledge_assistant_cost_per_1000"] / 1000,
        "guest_email": measured["guest_agent_cost_per_1000"] / 1000,
        "loyalty_case_no_cache": measured["loyalty_cost_per_case_nocache"],
        "loyalty_case_cached": measured["loyalty_cost_per_case_cached"],
        "loyalty_case_api_stage11": measured["arm_a_cost_per_case"],
        "loyalty_case_template_routing": measured["arm_b_cost_per_case"],
    }


def monthly_model_spend(units: dict[str, Decimal], assumptions: dict, properties: int, scenario: str) -> dict:
    """Model spend a month for the three live use cases, loyalty with prompt caching on."""
    volume = assumptions["volume_per_property_per_month"]
    rows = {
        "knowledge": units["knowledge_question"] * volume["knowledge_questions"][scenario] * properties,
        "guest": units["guest_email"] * volume["guest_emails"][scenario] * properties,
        "loyalty": units["loyalty_case_cached"] * volume["loyalty_cases"][scenario] * properties,
    }
    rows["total"] = sum(rows.values(), Decimal(0))
    return rows


def evaluation_spend_per_year(measured: dict[str, Decimal], assumptions: dict) -> Decimal:
    runs = assumptions["evaluation_runs"]
    gate = measured["gate_run_cost"] * runs["model_change_gate_runs_per_year"]
    regression = measured["loyalty_eval_run_cost"] * runs["regression_runs_per_use_case_per_month"] * runs["use_cases_with_regression_runs"] * 12
    return gate + regression


def annual_model_budget(measured: dict, units: dict, assumptions: dict, properties: int, scenario: str) -> Decimal:
    """A year of model spend with the overhead multiplier, plus evaluation runs."""
    month = monthly_model_spend(units, assumptions, properties, scenario)["total"]
    overhead = Decimal(str(assumptions["overhead_multiplier"]["value"]))
    return month * 12 * overhead + evaluation_spend_per_year(measured, assumptions)


def year_one_budget(measured: dict, units: dict, assumptions: dict, properties: int, scenario: str) -> dict:
    people = assumptions["people"]
    fte = Decimal(str(people["fte_years_in_year_one"][str(properties)]))
    rows = {
        "fte": fte,
        "people": fte * people["loaded_cost_per_fte_year"][scenario],
        "tooling": Decimal(assumptions["tooling_per_month"][scenario]) * 12,
        "model": annual_model_budget(measured, units, assumptions, properties, scenario),
    }
    rows["total"] = rows["people"] + rows["tooling"] + rows["model"]
    rows["model_share"] = rows["model"] / rows["total"]
    return rows


def headcount_sensitivity(measured: dict, units: dict, assumptions: dict, properties: int) -> dict:
    """Year-one totals when only the team size moves, and at the two corners (lean and cheap, large and dear).

    "low", "base", "high": that head count at the base cost per person, base tools and base volumes.
    "corner_low", "corner_high": low head count with low costs and volumes, high with high.
    """
    people = assumptions["people"]
    fte = {name: Decimal(str(people["fte_years_sensitivity"][str(properties)][name])) for name in SCENARIOS}
    rows = {}
    for name in SCENARIOS:
        base = year_one_budget(measured, units, assumptions, properties, "base")
        cost = fte[name] * people["loaded_cost_per_fte_year"]["base"]
        rows[name] = {"fte": fte[name], "people": cost, "total": cost + base["tooling"] + base["model"]}
    for name in ("low", "high"):
        other = year_one_budget(measured, units, assumptions, properties, name)
        cost = fte[name] * people["loaded_cost_per_fte_year"][name]
        rows[f"corner_{name}"] = {"fte": fte[name], "people": cost, "total": cost + other["tooling"] + other["model"]}
    return rows


def gateway_build_vs_buy(assumptions: dict, scenario: str = "base") -> dict:
    spec = assumptions["gateway_build_vs_buy"]
    rate = Decimal(assumptions["people"]["loaded_cost_per_fte_year"][scenario])
    years = spec["years"]
    result = {}
    for option in ("build", "adopt"):
        detail = spec[option]
        months = detail.get("engineer_months_to_harden", detail.get("engineer_months_to_integrate"))
        fte_years = Decimal(str(months)) / 12 + Decimal(str(detail["fte_to_run"])) * years
        result[option] = {
            "fte_years": fte_years,
            "people": fte_years * rate,
            "subscription": Decimal(detail["subscription_per_month"]) * 12 * years,
        }
        result[option]["total"] = result[option]["people"] + result[option]["subscription"]
    return result


def render(measured: dict[str, Decimal], origin: dict[str, str], assumptions: dict) -> str:
    units = unit_costs(measured)
    props = assumptions["properties"]
    volume = assumptions["volume_per_property_per_month"]
    out: list[str] = []
    add = out.append

    add("# Cost model output")
    add("")
    add("> Simulated engagement for a fictional hotel group; synthetic data. **Generated** by")
    add("> `python tools/cost_model.py`. Do not edit by hand. Unit costs are **measured** in earlier stages")
    add("> (citation IDs in brackets; see [evidence-register.md](evidence-register.md)). Every other dollar figure")
    add("> is a **projection**: a measured unit cost times an assumed volume, or an assumed cost of people and")
    add("> tools. Assumptions and their reasons: `data/assumptions.json`.")
    add("")

    add("## 1. Unit costs (measured, list prices, Claude Haiku 5.5)")
    add("")
    add("| Unit of work | Cost | From |")
    add("|---|---|---|")
    add(f"| One staff question, knowledge assistant | {money(units['knowledge_question'])} | {origin['knowledge_assistant_cost_per_1000']} |")
    add(f"| One guest email, guest request agent | {money(units['guest_email'])} | {origin['guest_agent_cost_per_1000']} |")
    add(f"| One loyalty case, no caching | {money(units['loyalty_case_no_cache'])} | {origin['loyalty_cost_per_case_nocache']} |")
    add(f"| One loyalty case, prompt caching on | {money(units['loyalty_case_cached'])} | {origin['loyalty_cost_per_case_cached']} |")
    add(f"| One loyalty case, API for every case (Stage 11 arm A) | {money(units['loyalty_case_api_stage11'])} | {origin['arm_a_cost_per_case']} |")
    add(
        f"| One loyalty case, templates first (Stage 11 arm B, 3 sealed runs) | "
        f"{money(units['loyalty_case_template_routing'])} | {origin['arm_b_cost_per_case']} |"
    )
    add("")

    add("## 2. Model spend a month, base volumes (projection)")
    add("")
    add(
        f"Base volumes per property per month: {volume['knowledge_questions']['base']:,} staff questions, "
        f"{volume['guest_emails']['base']:,} guest emails, {volume['loyalty_cases']['base']:,} loyalty cases."
    )
    add("")
    add("| Properties | Knowledge assistant | Guest request agent | Loyalty support (cached) | Total a month |")
    add("|---|---|---|---|---|")
    for count in props:
        row = monthly_model_spend(units, assumptions, count, "base")
        add(f"| {count} | {money(row['knowledge'])} | {money(row['guest'])} | {money(row['loyalty'])} | {money(row['total'])} |")
    add("")

    add("## 3. Loyalty support a month, by way of serving (projection, base volume)")
    add("")
    add("| Properties | Cases a month | No caching | Prompt caching | Templates first |")
    add("|---|---|---|---|---|")
    for count in props:
        cases = volume["loyalty_cases"]["base"] * count
        add(
            f"| {count} | {cases:,} | {money(units['loyalty_case_no_cache'] * cases)} | "
            f"{money(units['loyalty_case_cached'] * cases)} | {money(units['loyalty_case_template_routing'] * cases)} |"
        )
    add("")

    overhead = assumptions["overhead_multiplier"]["value"]
    evals = evaluation_spend_per_year(measured, assumptions)
    add("## 4. Model budget a year (projection)")
    add("")
    add(
        f"Twelve months of section 2, times {overhead} for shadow traffic, retries and experiments, plus "
        f"{money(evals)} a year of evaluation runs (measured run costs, assumed run counts)."
    )
    add("")
    add("| Properties | Low volume | Base volume | High volume |")
    add("|---|---|---|---|")
    for count in props:
        cells = " | ".join(money(annual_model_budget(measured, units, assumptions, count, s)) for s in SCENARIOS)
        add(f"| {count} | {cells} |")
    add("")

    people = assumptions["people"]
    loading = Decimal(str(people["loading_factor"]["value"]))
    add("## 5. Year-one programme budget (projection; people and tools are simulated)")
    add("")
    add(
        f"People cost is an assumption: fully-loaded cost = salary × about {loading} (benefits, payroll taxes, "
        "equipment), for a senior engineer in the USA."
    )
    add("")
    add("| Scenario | Fully-loaded cost a year (assumed) | Salary it implies (cost ÷ loading) |")
    add("|---|---|---|")
    for scenario in SCENARIOS:
        loaded = Decimal(people["loaded_cost_per_fte_year"][scenario])
        add(f"| {scenario} | {money(loaded)} | {money(loaded / loading)} |")
    add("")
    add("| Properties | Scenario | People (FTE-years) | People | Tools | Models and evaluation | Total | Model share |")
    add("|---|---|---|---|---|---|---|---|")
    for count in props:
        for scenario in SCENARIOS:
            row = year_one_budget(measured, units, assumptions, count, scenario)
            add(
                f"| {count} | {scenario} | {row['fte']} | {money(row['people'])} | {money(row['tooling'])} | "
                f"{money(row['model'])} | {money(row['total'])} | {percent(row['model_share'])} |"
            )
    add("")

    multiple = Decimal(assumptions["pricier_model_multiple"]["value"])
    add(f"## 6. Stress test: every model {multiple} times the price (projection, base scenario)")
    add("")
    add("| Properties | Models and evaluation | Total | Model share |")
    add("|---|---|---|---|")
    for count in props:
        row = year_one_budget(measured, units, assumptions, count, "base")
        model = row["model"] * multiple
        total = row["people"] + row["tooling"] + model
        add(f"| {count} | {money(model)} | {money(total)} | {percent(model / total)} |")
    add("")

    guard = Decimal(assumptions["guardrail_multiple"]["value"])
    add(f"## 7. Unit-cost ceilings: {guard} times the measured cost (policy)")
    add("")
    add("| Unit of work | Measured | Ceiling |")
    add("|---|---|---|")
    add(f"| One staff question | {money(units['knowledge_question'])} | {money(units['knowledge_question'] * guard)} |")
    add(f"| One guest email | {money(units['guest_email'])} | {money(units['guest_email'] * guard)} |")
    add(f"| One loyalty case (cached) | {money(units['loyalty_case_cached'])} | {money(units['loyalty_case_cached'] * guard)} |")
    add("")

    spec = assumptions["gateway_build_vs_buy"]
    compare = gateway_build_vs_buy(assumptions)
    add(f"## 8. Gateway data plane: build or adopt, over {spec['years']} years (projection, base rate)")
    add("")
    add("| Option | Engineer time (FTE-years) | People | Subscription | Total |")
    add("|---|---|---|---|---|")
    for option, label in (("build", "Harden Stage 12's gateway ourselves"), ("adopt", "Adopt a proven gateway")):
        row = compare[option]
        add(
            f"| {label} | {row['fte_years'].quantize(Decimal('0.001'))} | {money(row['people'])} | "
            f"{money(row['subscription'])} | {money(row['total'])} |"
        )
    add("")
    add("The policy and the model-change pipeline stay custom either way and are left out of both rows.")
    add("")

    add("## 9. Head-count sensitivity: year-one total when the team size is wrong (projection)")
    add("")
    add(
        "Head counts are assumptions. The first three columns move only the team size (FTE-years), at the base cost per "
        "person, base tools and base volumes. The last two are the corners: a lean team at the low cost per person, "
        "and a large team at the high cost per person."
    )
    add("")
    add(
        "| Properties | FTE-years: low / base / high | Total: low team | Total: base team | Total: high team | "
        "Corner: lean and low cost | Corner: large and high cost |"
    )
    add("|---|---|---|---|---|---|---|")
    for count in props:
        row = headcount_sensitivity(measured, units, assumptions, count)
        add(
            f"| {count} | {row['low']['fte']} / {row['base']['fte']} / {row['high']['fte']} | {money(row['low']['total'])} | "
            f"{money(row['base']['total'])} | {money(row['high']['total'])} | {money(row['corner_low']['total'])} | "
            f"{money(row['corner_high']['total'])} |"
        )
    add("")
    add("In every cell, models and evaluation are the same small line as in section 5; the team size moves the total almost one for one.")
    add("")
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="fail if the stored output is stale")
    args = parser.parse_args(argv)
    text = render(*load_inputs())
    if args.check:
        if not OUT.is_file() or OUT.read_text(encoding="utf-8") != text:
            print("FAIL  docs/generated/cost-model.md is stale: run python tools/cost_model.py")
            return 1
        print("PASS  docs/generated/cost-model.md matches a fresh run")
        return 0
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8", newline="\n")
    print(f"Wrote {OUT.relative_to(ROOT).as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
