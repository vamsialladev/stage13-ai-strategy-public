"""AI Strategy Explorer: Stage 13's strategy as an app. Read-only, no model calls, no keys, no analytics.

Every number comes from this repository's own sources through the explorer package: the citation registry, the
use-case scores, the cost model and the documents' tables. `python -m explorer.audit` checks them.

    streamlit run streamlit_app.py

Simulated engagement for a fictional hotel group; synthetic data.
"""

from __future__ import annotations

import streamlit as st

from explorer import budget, evidence, plan, portfolio, sources

REPO = "https://github.com/vamsialladev/stage13-ai-strategy-public"
CASE_STUDY = "https://vamsialla.com/projects/ai-strategy.html"
SIMULATED = (
    "**Simulated organisation, synthetic data.** The hotel group, its people and its budgets are simulated. "
    "Measured results come from earlier stages on synthetic cases. Every dollar figure except a measured unit cost is "
    "a **projection** from labelled assumptions, not a measurement. Nothing here calls a model."
)
PROJECTION = "Projection: measured unit costs times assumed volumes, plus assumed costs for people and tools. Not a measurement."
WEIGHT_STEP = 0.25
WEIGHT_MAX = 2.0


def reset_weights() -> None:
    for name, value in portfolio.DEFAULT.items():
        st.session_state[f"w_{name}"] = value


def moved(value: int) -> str:
    return f"up {value}" if value > 0 else (f"down {-value}" if value < 0 else "same")


def portfolio_tab() -> None:
    st.subheader(f"{len(sources.use_cases())} candidate use cases, ranked")
    st.markdown(
        "Priority = value^w × feasibility^w × (6 − risk)^w. Scores are the author's judgment on a 1 to 5 scale, "
        "not measurements. At weights of 1 this is the published ranking. Move the weights and watch the order change; "
        "the scores themselves never move."
    )
    cols = st.columns([1, 1, 1, 0.6])
    weights = {}
    for col, name, help_text in zip(
        cols,
        portfolio.DEFAULT,
        ["How much the business value counts", "How much ease of delivery counts", "How much low risk counts"],
        strict=False,
    ):
        with col:
            weights[name] = st.slider(f"Weight on {name}", 0.0, WEIGHT_MAX, portfolio.DEFAULT[name], WEIGHT_STEP, key=f"w_{name}", help=help_text)
    with cols[3]:
        st.write("")
        st.button("Reset to published", on_click=reset_weights)
    rows = portfolio.ranking(weights)
    changed = sum(1 for row in rows if row["moved"])
    st.caption(
        f"{changed} of {len(rows)} candidates sit at a different rank from the published one." if changed else "This is the published ranking."
    )
    st.dataframe(
        [
            {
                "Rank": row["rank"],
                "Change": moved(row["moved"]),
                "ID": row["id"],
                "Candidate": row["name"],
                "Value": row["value"],
                "Feasibility": row["feasibility"],
                "Risk": row["risk"],
                "Priority": portfolio.show_priority(row["priority"]),
                "Build, buy or partner": sources.plain(row["sourcing"]),
                "Verdict": row["verdict"],
            }
            for row in rows
        ],
        hide_index=True,
        width="stretch",
    )
    choice = st.selectbox("Read one candidate's owner, success metrics and kill criteria", [f"{r['id']} · {r['name']}" for r in rows])
    row = next(r for r in rows if choice.startswith(r["id"] + " "))
    with st.container(border=True):
        st.markdown(
            f"**{row['id']}: {row['name']}**  \nVerdict: **{row['verdict']}** · State: {row['state']} · Section in the portfolio: {row['section']}"
        )
        st.markdown(f"**Build, buy or partner:** {sources.plain(row['sourcing'])}  \n**Owner:** {sources.plain(row['owner'])}")
        if row["success"]:
            st.markdown(f"**Success metrics, written before work starts:** {sources.plain(row['success'])}")
        st.markdown(f"**{row['rule_kind']}:** {sources.plain(row['rule'])}")
    st.caption("From docs/02-use-case-portfolio.md and data/use_cases.json. Tags in brackets: [Cnn] is a cited result (see Evidence).")


def budget_tab() -> None:
    st.subheader("Year-one budget and unit economics (projection)")
    st.info(PROJECTION)
    left, right = st.columns(2)
    with left:
        props = st.radio("Properties", budget.properties(), horizontal=True, key="props")
    with right:
        team = st.radio(
            "Team size", list(budget.TEAMS), index=1, horizontal=True, key="team", help="Lean, base or large head count, at the base cost per person"
        )
    view = budget.view(props, team)
    money, percent = budget.money, budget.percent
    a, b, c, d = st.columns(4)
    a.metric("Year-one total (projection)", money(view["total"]))
    b.metric(f"People: {view['fte']} FTE-years", money(view["people"]))
    c.metric("Tools (assumed)", money(view["tooling"]))
    d.metric(
        "Models and evaluation", money(view["model"]), help="Measured unit costs times assumed volumes, doubled for overhead, plus evaluation runs"
    )
    st.markdown(
        f"**Model share of the total: {percent(view['model_share'])}.** The team is the budget. "
        f"Across the head-count corners (a lean team at the low cost per person, a large team at the high), the year-one total "
        f"runs from **{money(view['range_low'])} to {money(view['range_high'])}** at {props} properties."
    )
    st.bar_chart(
        {"Team size": list(view["team_totals"]), "Year-one total ($, projection)": [float(v) for v in view["team_totals"].values()]},
        x="Team size",
        y="Year-one total ($, projection)",
        color="#1E4636",
    )
    st.markdown("**Unit economics (projection)**")
    st.dataframe(
        [
            {"Measure": "Total per property, year one", "Projected": money(view["per_property"])},
            {"Measure": "Models and evaluation per property, year one", "Projected": money(view["model_per_property"])},
            {"Measure": "Requests a year at base volume (questions, emails, loyalty cases)", "Projected": f"{view['requests_a_year']:,}"},
            {"Measure": "Total cost per request", "Projected": money(view["total_per_request"])},
            {"Measure": "Model and evaluation cost per request", "Projected": money(view["model_per_request"])},
        ],
        hide_index=True,
        width="stretch",
    )
    st.markdown("**Unit costs (measured in earlier stages, list prices)**")
    st.dataframe(
        [{"Unit of work": u["label"], "Measured cost": money(u["cost"]), "Evidence": u["citation"]} for u in view["units"].values()],
        hide_index=True,
        width="stretch",
    )
    month = view["monthly_model"]
    st.markdown("**Model spend a month at base volume (projection)**")
    st.dataframe(
        [
            {"Use case": "Knowledge assistant", "A month": money(month["knowledge"])},
            {"Use case": "Guest request agent", "A month": money(month["guest"])},
            {"Use case": "Loyalty support, prompt caching on", "A month": money(month["loyalty"])},
            {"Use case": "Total", "A month": money(month["total"])},
        ],
        hide_index=True,
        width="stretch",
    )
    with st.expander("The assumptions behind these figures, and why"):
        for name, why in view["assumption_notes"].items():
            st.markdown(f"**{name.capitalize()}:** {why}")
        st.caption("From data/assumptions.json. Replace any of them with the organisation's own figure.")


def plan_tab() -> None:
    st.subheader("Twelve-month roadmap")
    st.caption("Platform and proof first, scale second. Quarters are relative to the programme's start; no dates are set.")
    quarters = plan.quarters()
    pick = st.segmented_control("Quarter", [q["quarter"] for q in quarters], default="Q1", key="quarter") or "Q1"
    q = next(item for item in quarters if item["quarter"] == pick)
    st.markdown(f"**{q['quarter']}: {q['theme']}**  \n**Ships:** {sources.plain(q['ships'])}  \n**Stops:** {sources.plain(q['stops'])}")
    st.dataframe(
        [
            {
                "Milestone": sources.plain(m["Milestone"]),
                "Depends on": sources.plain(m["Depends on"]),
                "Exit criterion": sources.plain(m["Exit criterion"]),
            }
            for m in q["milestones"]
        ],
        hide_index=True,
        width="stretch",
    )
    with st.expander("What gets stopped, and when"):
        st.dataframe([{k: sources.plain(v) for k, v in row.items()} for row in plan.stopped()], hide_index=True, width="stretch")

    st.subheader("Operating model: hub and spoke")
    st.caption(
        "A small platform team (the hub) sets the rules of the road; AI engineers embedded with business units "
        "(the spokes) own the use cases. Roles are simulated."
    )
    roles = plan.raci()["roles"]
    role = st.selectbox("Pick a role to see where it is responsible, accountable or consulted", roles, key="role")
    left, right = st.columns([3, 2])
    with left:
        st.graphviz_chart(plan.diagram(role), width="stretch")
    with right:
        duties = plan.role_duties(role)
        st.markdown(f"**{role}**: {len(duties)} of {len(plan.raci()['rows'])} activities")
        st.dataframe([{"Activity": d["activity"], "Role": d["role"], "Means": d["meaning"]} for d in duties], hide_index=True, width="stretch")
    st.dataframe([{k: sources.plain(v) for k, v in row.items()} for row in plan.ownership()], hide_index=True, width="stretch")
    with st.expander("One way to change a model: Stage 12's gate, reused"):
        st.dataframe([{k: sources.plain(v) for k, v in row.items()} for row in plan.model_change_path()], hide_index=True, width="stretch")
    with st.expander("Why hub and spoke, not the alternatives"):
        st.dataframe([{k: sources.plain(v) for k, v in row.items()} for row in plan.alternatives()], hide_index=True, width="stretch")
    st.caption("From docs/03-roadmap.md and docs/04-operating-model.md.")


def evidence_tab() -> None:
    st.subheader("The evidence register")
    st.markdown(
        "Every measured number the strategy uses, with the file it came from. Each link opens the source in its public "
        'repository at the commit that was checked. Results were measured on synthetic cases; "mock" means no model ran.'
    )
    items = evidence.rows()
    left, mid, right = st.columns([2, 1, 2])
    with left:
        text = st.text_input("Search claims, numbers or files", key="search")
    with mid:
        stages = st.multiselect("Stage", sorted({row["stage"] for row in items}), key="stages")
    with right:
        kinds = st.multiselect("Kind", sorted({row["kind"] for row in items}), key="kinds")
    shown = evidence.search(items, text, stages, kinds)
    st.caption(f"Showing {len(shown)} of {len(items)} entries.")
    st.dataframe(
        [
            {
                "ID": r["id"],
                "Stage": r["stage"],
                "Kind": r["kind"],
                "Claim": r["claim"],
                "Numbers": r["numbers"],
                "Repository": r["repo"],
                "Source": r["link"],
            }
            for r in shown
        ],
        hide_index=True,
        width="stretch",
        column_config={"Source": st.column_config.LinkColumn("Source", display_text="open the file")},
    )


def main() -> None:
    st.set_page_config(page_title="AI Strategy Explorer · Stage 13", page_icon="🧭", layout="wide")
    st.title("AI Strategy Explorer")
    st.markdown(f"Stage 13 of a simulated client engagement for a fictional hotel group. [Case study]({CASE_STUDY}) · [Documents and code]({REPO})")
    st.warning(SIMULATED)
    tabs = st.tabs(["Portfolio", "Budget", "Roadmap and operating model", "Evidence"])
    with tabs[0]:
        portfolio_tab()
    with tabs[1]:
        budget_tab()
    with tabs[2]:
        plan_tab()
    with tabs[3]:
        evidence_tab()
    st.divider()
    st.caption("Read-only. No model calls, no keys, no sign-in, no analytics. Simulated organisation; synthetic data. Vamsi Alla.")


if __name__ == "__main__":
    main()
