"""The citation registry, each entry with a public link: a permalink at the commit its source file was pinned at.

Public repositories come from tools/verify_numbers.py (PUBLIC_REPOS), the same list the publishing check uses; an
entry whose source is not public gets no link and is reported by the audit.
"""

from __future__ import annotations

import verify_numbers  # tools/, standard library only

from explorer import sources

KIND_WORDS = {
    "measured-live": "measured, real model",
    "measured-offline": "measured, offline",
    "mock": "mock (no model)",
    "test-evidence": "test evidence",
    "spend": "spend",
    "decision": "decision",
    "design": "design",
    "assumption-in-source": "assumption in the source",
    "prediction-in-source": "prediction in the source",
    "projection-in-source": "projection in the source",
    "target-in-source": "target in the source",
}


def link(source: str, pins: dict[str, dict] | None = None) -> str | None:
    """https://github.com/<public repo>/blob/<pinned commit>/<path>, or None if the source is not public."""
    folder, _, path = source.partition("/")
    repo = verify_numbers.PUBLIC_REPOS.get(folder)
    if repo is None:
        return None
    pin = (pins if pins is not None else sources.pins()).get(source, {})
    ref = pin.get("repo_head") or "main"
    return f"https://github.com/{repo}/blob/{ref}/{path}"


def rows() -> list[dict]:
    pins = sources.pins()
    out = []
    for entry in sources.citations():
        out.append(
            {
                "id": entry["id"],
                "stage": entry["stage"],
                "kind": KIND_WORDS.get(entry["kind"], entry["kind"]),
                "claim": entry["claim"],
                "numbers": ", ".join(entry["values"]),
                "source": entry["source"].partition("/")[2],
                "repo": verify_numbers.PUBLIC_REPOS.get(entry["source"].partition("/")[0], "not public"),
                "link": link(entry["source"], pins),
            }
        )
    return out


def search(items: list[dict], text: str = "", stages: list[int] | None = None, kinds: list[str] | None = None) -> list[dict]:
    text = text.strip().lower()
    return [
        row
        for row in items
        if (not stages or row["stage"] in stages)
        and (not kinds or row["kind"] in kinds)
        and (not text or text in f"{row['id']} {row['claim']} {row['numbers']} {row['source']}".lower())
    ]
