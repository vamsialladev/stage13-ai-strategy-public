"""The 12-month roadmap (docs/03-roadmap.md) and the hub-and-spoke operating model (docs/04-operating-model.md),
read from the documents' own tables."""

from __future__ import annotations

from explorer import sources

ROADMAP = "03-roadmap.md"
OPERATING = "04-operating-model.md"
QUARTER_HEADINGS = {
    "Q1": "Quarter one: foundations",
    "Q2": "Quarter two: prove it on real cases",
    "Q3": "Quarter three: second property",
    "Q4": "Quarter four: decide on scale",
}
SPOKES = ["loyalty operations", "guest services"]  # the two embedded hires in docs/08-team-and-talent.md (tested)
HUB_ROLES = ["Head of AI", "Platform lead", "On-call (SRE)"]
SPOKE_ROLES = ["Embedded AI engineer", "Business owner"]
RACI_LETTERS = {"R": "does the work", "A": "accountable, signs off", "C": "consulted before", "I": "told after"}


def quarters() -> list[dict]:
    """Q1 to Q4: theme, ships, stops (from the one-page table) and the milestones with dependencies and exits."""
    year = {row["Quarter"]: row for row in sources.table(ROADMAP, "The year on one page")["rows"]}
    out = []
    for quarter, heading in QUARTER_HEADINGS.items():
        out.append(
            {
                "quarter": quarter,
                "theme": year[quarter]["Theme"],
                "ships": year[quarter]["Ships"],
                "stops": year[quarter]["Stops"],
                "milestones": sources.table(ROADMAP, heading)["rows"],
            }
        )
    return out


def stopped() -> list[dict]:
    return sources.table(ROADMAP, "What gets stopped, and when")["rows"]


def ownership() -> list[dict]:
    """Hub and spoke, row by row: what the platform team owns beside what the embedded engineer owns."""
    return sources.table(OPERATING, "Who owns what")["rows"]


def alternatives() -> list[dict]:
    return sources.table(OPERATING, "Why not the alternatives")["rows"]


def raci() -> dict:
    found = sources.table(OPERATING, "RACI")
    roles = found["columns"][1:]
    rows = []
    for row in found["rows"]:
        letters = {role: [part.strip() for part in row[role].split(",")] for role in roles}
        rows.append({"activity": row["Activity"], "letters": letters})
    return {"roles": roles, "rows": rows}


def role_duties(role: str) -> list[dict]:
    """For one role: each activity where it is R, A or C, with what that means."""
    out = []
    for row in raci()["rows"]:
        mine = [letter for letter in row["letters"][role] if letter in RACI_LETTERS and letter != "I"]
        if mine:
            out.append({"activity": row["activity"], "role": ", ".join(mine), "meaning": "; ".join(RACI_LETTERS[x] for x in mine)})
    return out


def diagram(selected: str | None = None) -> str:
    """Graphviz DOT for the hub-and-spoke model; the selected RACI role is highlighted. Rendered in the browser."""
    roles = raci()["roles"]
    advisers = [r for r in roles if r not in HUB_ROLES + SPOKE_ROLES]

    def node(node_id: str, role: str, shape: str = "box") -> str:
        fill, font = ("#1E4636", "#F7F4EE") if role == selected else ("#FFFFFF", "#1C1F1D")
        return f'"{node_id}" [label="{role}", shape={shape}, style="rounded,filled", fillcolor="{fill}", fontcolor="{font}", color="#94702C"];'

    lines = ['digraph G { rankdir=TB; bgcolor="transparent"; node [fontname="Helvetica", fontsize=11]; edge [color="#5B625E"];']
    lines.append('"board" [shape=box, style="rounded", color="#5B625E", label="Executive committee\\nand AI governance board"];')
    lines.append('subgraph cluster_hub { label="Hub: AI platform team"; color="#1E4636"; fontname="Helvetica";')
    lines += [node(role, role) for role in HUB_ROLES]
    lines.append("}")
    for spoke in SPOKES:
        lines.append(f'subgraph "cluster_{spoke}" {{ label="Spoke: {spoke}"; color="#94702C"; fontname="Helvetica";')
        lines += [node(f"{role}|{spoke}", role) for role in SPOKE_ROLES]
        lines.append("}")
    lines.append('subgraph cluster_adv { label="Consulted across both"; color="#E3DDD2"; fontname="Helvetica";')
    lines += [node(role, role, "note") for role in advisers]
    lines.append("}")
    lines.append('"board" -> "Head of AI";')
    for spoke in SPOKES:
        lines.append(f'"Platform lead" -> "Embedded AI engineer|{spoke}" [label="paved road,\\nthe gate"];')
        lines.append(f'"Embedded AI engineer|{spoke}" -> "Business owner|{spoke}" [dir=both];')
    lines.append("}")
    return "\n".join(lines)


def model_change_path() -> list[dict]:
    return sources.table(OPERATING, "Model-change approval: Stage 12's gate, reused")["rows"]
