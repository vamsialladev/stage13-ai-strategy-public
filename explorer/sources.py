"""Read the repository's sources: JSON data files and the Markdown tables in docs/. Nothing is copied into code."""

from __future__ import annotations

import json
import re
from functools import cache

from explorer import ROOT

DOCS = ROOT / "docs"
TAG = re.compile(r"\s*\{(C\d{2}|P|A|T|M)\}")
LINK = re.compile(r"\[([^\]]+)\]\([^)]+\)")
TAG_WORDS = {"P": "projection", "A": "assumption", "T": "target", "M": "cost model"}


@cache
def load_json(name: str) -> dict:
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


def citations() -> list[dict]:
    return load_json("citations.json")["citations"]


def use_cases() -> list[dict]:
    return load_json("use_cases.json")["use_cases"]


def assumptions() -> dict:
    return load_json("assumptions.json")


def pins() -> dict[str, dict]:
    return load_json("source-pins.json")["pins"]


def plain(text: str) -> str:
    """Cell text for a reader: links become their words; tags become [C35], [projection], [target] and so on."""
    text = LINK.sub(r"\1", text)
    return TAG.sub(lambda m: " [" + TAG_WORDS.get(m.group(1), m.group(1)) + "]", text).replace("**", "").strip()


def tags(text: str) -> list[str]:
    return [m.group(1) for m in TAG.finditer(text)]


def _cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


@cache
def tables(doc: str) -> list[dict]:
    """Every Markdown table in docs/<doc>, with the nearest heading above it.

    Returns [{"heading": str, "columns": [str], "rows": [{column: raw cell}]}]. Cells keep their tags; use plain()
    to show them.
    """
    lines = (DOCS / doc).read_text(encoding="utf-8").splitlines()
    out: list[dict] = []
    heading, i = "", 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("#"):
            heading = line.lstrip("#").strip()
        if line.startswith("|") and i + 1 < len(lines) and re.fullmatch(r"\|(\s*:?-+:?\s*\|)+", lines[i + 1].strip()):
            columns = _cells(line)
            rows = []
            i += 2
            while i < len(lines) and lines[i].startswith("|"):
                cells = _cells(lines[i])
                if len(cells) != len(columns):
                    raise ValueError(f"docs/{doc}: a row under '{heading}' has {len(cells)} cells, expected {len(columns)}")
                rows.append(dict(zip(columns, cells, strict=True)))
                i += 1
            out.append({"heading": heading, "columns": columns, "rows": rows})
            continue
        i += 1
    return out


def table(doc: str, heading: str) -> dict:
    """The first table under a heading (exact match)."""
    for found in tables(doc):
        if found["heading"] == heading:
            return found
    raise KeyError(f"docs/{doc}: no table under '{heading}'")
