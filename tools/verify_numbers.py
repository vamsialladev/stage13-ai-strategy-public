"""Check that every number in the strategy documents traces to its source.

Three checks:

1. Registry against sources. Every quote in data/citations.json must still be in the
   file it names (white space ignored), and every value must sit inside one of its quotes.
2. Documents against the registry. A line that carries a number with a unit ($, %, x-times,
   "N of M", N/M, seconds) must carry a tag:
       {Cnn}  measured or stated in an earlier stage; the number must be one of that entry's values
       {P}    projection from stated assumptions
       {A}    assumption about the simulated organisation
       {T}    target, threshold or policy we set (not a result)
       {M}    output of tools/cost_model.py; the dollar figure must be in docs/generated/cost-model.md
3. Document rules. Every document says it is simulated near the top, and holds no placeholder.

Exit codes: 0 pass, 1 a check failed, 3 NOT RUN (nothing could be checked).
Standard library only. Simulated engagement, synthetic data.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = ROOT / "data" / "citations.json"
PINS = ROOT / "data" / "source-pins.json"
GENERATED = ROOT / "docs" / "generated"
REGISTER_MD = GENERATED / "evidence-register.md"
COST_MODEL_MD = GENERATED / "cost-model.md"

NUM = r"\d+(?:,\d{3})*(?:\.\d+)?"
TOKEN_PATTERNS = [
    re.compile(r"\$" + NUM),
    re.compile(NUM + r"%"),
    re.compile(NUM + r"×"),
    re.compile(NUM + r" of " + NUM),
    re.compile(r"(?<![\d/.])\d+/\d+(?![\d/])"),
    re.compile(NUM + r" (?:ms|s)\b"),
]
ALLOWED_WITHOUT_TAG = {"$0", "24/7", "2024/1689"}  # the last is the EU AI Act's regulation number
TAG = re.compile(r"\{(C\d\d|P|A|T|M)\}")
LABEL_TAGS = {"P", "A", "T", "M"}
PLACEHOLDER = re.compile(r"\b(TODO|TBD|Lorem|FIXME)\b|YOUR-[A-Z]")
BANNER_LINES = 8

# Where each source folder is published. A folder that is a private working repository with a public snapshot
# must not be cited: cite the snapshot. A folder not listed here is private.
PUBLIC_REPOS = {
    "hotel-ops-assistant": "vamsialladev/hotel-ops-assistant",
    "guest-request-agent": "vamsialladev/guest-request-agent",
    "loyalty-support-modernization": "vamsialladev/loyalty-support-modernization",
    "points-posting-investigator": "vamsialladev/points-posting-investigator",
    "stage11-public-release": "vamsialladev/stage11-draft-serving-public",
    "stage12-public-release": "vamsialladev/stage12-ai-platform-public",
}
SNAPSHOT_OF = {"stage11-draft-serving": "stage11-public-release", "stage12-ai-platform": "stage12-public-release"}

# Owner's condition for publishing (2026-11-30): quotes may hold aggregate results, decisions and documented findings,
# never sealed or held-out cases, labels, expected answers, prompts from sealed sets, or secrets.
SEALED_PATH = re.compile(r"(?i)(^|/)(sealed|held-?out|heldout)(/|$)|(^|/|-)(sealed|heldout|held-out)[-_.]|/labels?/|expected")
SEALED_CONTENT = {
    "a sealed held-out or stress case ID": re.compile(r"\b(HO|ST)-\d{3}\b"),
    "a label field": re.compile(r"expected_(outcome|answer|label)"),
    "a sealed path": re.compile(r"(?i)\b(eval|gate)/sealed\b|\bsealed/[\w.-]+\.jsonl"),
    # Any seed with its number: a sealed split's seed would regenerate it. (The real seed is never written here.)
    "a seed literal": re.compile(r"(?i)\bseed\b\W{0,3}\d{6,}"),
    "a secret shape": re.compile(r"sk-ant-|\bgh[pousr]_[A-Za-z0-9]{20,}|github_pat_|\bAKIA[0-9A-Z]{16}\b|PRIVATE KEY-----"),
}


@dataclass
class Report:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    counts: dict[str, int] = field(default_factory=dict)

    def bump(self, key: str, by: int = 1) -> None:
        self.counts[key] = self.counts.get(key, 0) + by


def squash(text: str) -> str:
    """Collapse every run of white space to one space."""
    return " ".join(text.split())


def load_registry(path: Path = REGISTRY) -> dict[str, dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    entries: dict[str, dict] = {}
    for entry in data["citations"]:
        if entry["id"] in entries:
            raise ValueError(f"duplicate citation id {entry['id']}")
        entries[entry["id"]] = entry
    return entries


def tokens_in(line: str) -> list[str]:
    """Numbers with a unit, longest match first, without overlaps."""
    found: list[tuple[int, int, str]] = []
    for pattern in TOKEN_PATTERNS:
        for match in pattern.finditer(line):
            found.append((match.start(), match.end(), match.group()))
    found.sort(key=lambda item: (item[0], -(item[1] - item[0])))
    kept: list[tuple[int, int, str]] = []
    for start, end, text in found:
        if all(start >= k_end or end <= k_start for k_start, k_end, _ in kept):
            kept.append((start, end, text))
    return [text for _, _, text in sorted(kept)]


def check_registry_shape(entries: dict[str, dict], report: Report) -> None:
    """Values and numeric inputs must sit inside the entry's own quotes."""
    for cid, entry in entries.items():
        quotes = " ".join(squash(q) for q in entry["quotes"])
        for value in entry.get("values", []):
            report.bump("values")
            if value not in quotes:
                report.errors.append(f"{cid}: value {value!r} is not inside its quotes")
        for name, value in entry.get("numeric", {}).items():
            if value not in quotes:
                report.errors.append(f"{cid}: numeric {name}={value} is not inside its quotes")


def check_sources(entries: dict[str, dict], sources: Path, report: Report) -> None:
    """Every quote must still be in the source file."""
    for cid, entry in entries.items():
        path = sources / entry["source"]
        if not path.is_file():
            report.errors.append(f"{cid}: source file missing: {entry['source']}")
            continue
        text = squash(path.read_text(encoding="utf-8", errors="replace"))
        for quote in entry["quotes"]:
            report.bump("quotes")
            if squash(quote) not in text:
                report.errors.append(f"{cid}: quote not found in {entry['source']}: {quote[:70]!r}")


def sha256_of(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(repo: Path, *args: str) -> str:
    try:
        done = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, timeout=30, check=False)
    except (OSError, subprocess.TimeoutExpired):
        return ""
    return done.stdout.strip() if done.returncode == 0 else ""


def build_pins(entries: dict[str, dict], sources: Path) -> dict[str, dict]:
    pins: dict[str, dict] = {}
    for entry in entries.values():
        rel = entry["source"]
        if rel in pins:
            continue
        path = sources / rel
        repo = sources / rel.split("/", 1)[0]
        inside = rel.split("/", 1)[1]
        pins[rel] = {
            "sha256": sha256_of(path) if path.is_file() else "",
            "repo_head": git(repo, "rev-parse", "HEAD"),
            "repo_branch": git(repo, "branch", "--show-current"),
            "committed_unchanged": path.is_file()
            and git(repo, "ls-files", "--", inside) != ""
            and git(repo, "status", "--porcelain", "--", inside) == "",
        }
    return pins


def check_pins(entries: dict[str, dict], sources: Path, report: Report) -> None:
    if not PINS.is_file():
        report.warnings.append("no data/source-pins.json yet: run with --pin")
        return
    pins = json.loads(PINS.read_text(encoding="utf-8"))["pins"]
    for rel in sorted({entry["source"] for entry in entries.values()}):
        path = sources / rel
        if rel not in pins:
            report.errors.append(f"{rel}: cited but not pinned (run --pin)")
        elif path.is_file() and sha256_of(path) != pins[rel]["sha256"]:
            report.warnings.append(f"{rel}: changed since it was pinned (quotes re-checked above)")


def doc_files(root: Path = ROOT) -> list[Path]:
    files = [root / "README.md"] if (root / "README.md").is_file() else []
    files += sorted((root / "docs").glob("*.md"))
    return files


def check_line(line: str, where: str, entries: dict[str, dict], model_text: str, report: Report) -> set[str]:
    """Check one document line. Returns the citation ids it uses."""
    tags = TAG.findall(line)
    cited = [t for t in tags if t.startswith("C")]
    labels = {t for t in tags if t in LABEL_TAGS}
    tokens = [t for t in tokens_in(line) if t not in ALLOWED_WITHOUT_TAG]
    report.bump("tokens", len(tokens))
    for cid in cited:
        if cid not in entries:
            report.errors.append(f"{where}: unknown citation {{{cid}}}")
    known = [c for c in cited if c in entries]
    if tokens and not tags:
        report.errors.append(f"{where}: number without a source or label: {', '.join(tokens)}")
        return set(known)
    allowed: set[str] = set()
    for cid in known:
        values = entries[cid].get("values", [])
        allowed.update(values)
        if values and not any(value in line for value in values):
            report.errors.append(f"{where}: {{{cid}}} is cited but none of its numbers is on the line")
    if known and not labels:
        for token in tokens:
            if token not in allowed:
                report.errors.append(f"{where}: {token} is not a value of {', '.join(known)}")
    if "M" in labels:
        for token in tokens:
            if token.startswith("$") and token not in allowed and token not in model_text:
                report.errors.append(f"{where}: {token} is tagged {{M}} but is not in the cost model output")
    if tags:
        report.bump("tagged_lines")
    return set(known)


def check_documents(entries: dict[str, dict], report: Report, root: Path = ROOT) -> None:
    model_path = root / "docs" / "generated" / "cost-model.md"
    model_text = model_path.read_text(encoding="utf-8") if model_path.is_file() else ""
    used: set[str] = set()
    files = doc_files(root)
    if not files:
        report.errors.append("no documents found to check")
    for path in files:
        report.bump("documents")
        lines = path.read_text(encoding="utf-8").splitlines()
        name = path.relative_to(root).as_posix()
        if not any("simulated" in line.lower() for line in lines[:BANNER_LINES]):
            report.errors.append(f"{name}: does not say it is simulated in its first {BANNER_LINES} lines")
        in_fence = False
        for number, line in enumerate(lines, start=1):
            if line.lstrip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            where = f"{name}:{number}"
            if PLACEHOLDER.search(line):
                report.errors.append(f"{where}: placeholder text")
            used |= check_line(line, where, entries, model_text, report)
    unused = sorted(set(entries) - used)
    if unused:
        report.warnings.append("citations never used in a document: " + ", ".join(unused))
    report.counts["citations_used"] = len(used)


def source_repo(source: str) -> str:
    return source.split("/", 1)[0]


def check_publishable(entries: dict[str, dict], report: Report) -> None:
    """The owner's condition for a public snapshot: no quote from a sealed or held-out path, none holding sealed
    content, and none from a private repository that has a public snapshot to cite instead."""
    for cid, entry in entries.items():
        source = entry["source"]
        path_inside = source.split("/", 1)[1] if "/" in source else source
        if SEALED_PATH.search(path_inside):
            report.errors.append(f"{cid}: source is a sealed or held-out path: {source}")
        if source_repo(source) in SNAPSHOT_OF:
            report.errors.append(f"{cid}: cite the public snapshot {SNAPSHOT_OF[source_repo(source)]}/, not {source}")
        for quote in entry["quotes"]:
            for kind, pattern in SEALED_CONTENT.items():
                if pattern.search(quote):
                    report.errors.append(f"{cid}: a quote contains {kind}")
        report.bump("publishable_checked")


def render_register(entries: dict[str, dict], pins: dict[str, dict]) -> str:
    out = [
        "# Evidence register",
        "",
        "> Simulated engagement for a fictional hotel group; synthetic data. **Generated** by",
        "> `python tools/verify_numbers.py --write-register` from `data/citations.json`. Do not edit by hand.",
        "> Paths are relative to the folder that holds the earlier stages' repositories. \"Head\" is the source repository's",
        '> commit when the file was pinned; "committed" says whether the file matched that commit.',
        "",
        "Kinds: `measured-live` real model on synthetic cases · `mock` scripted provider, measures the harness only ·",
        "`projection-in-source` a projection the earlier stage made · `spend`, `decision`, `design`, `target-in-source`,",
        "`assumption-in-source`, `prediction-in-source`, `measured-offline`, `test-evidence` as named.",
        "",
        '"Published in" names the public GitHub repository the file comes from, or says the repository is private.',
        "Quotes from private repositories hold aggregate results, decisions and documented findings only; the check",
        "refuses sealed or held-out paths and sealed content (owner's condition, 2026-11-30).",
        "",
        "| ID | Stage | Kind | Claim | Source | Published in | Head | Committed |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for cid, entry in entries.items():
        pin = pins.get(entry["source"], {})
        head = pin.get("repo_head", "")[:7] or "n/a"
        committed = "yes" if pin.get("committed_unchanged") else "no"
        public = PUBLIC_REPOS.get(source_repo(entry["source"]))
        published = f"`{public}`" if public else "private"
        out.append(f"| {cid} | {entry['stage']} | {entry['kind']} | {entry['claim']} | `{entry['source']}` | {published} | {head} | {committed} |")
    return "\n".join(out) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--sources", type=Path, default=ROOT.parent, help="folder that holds the earlier stages")
    parser.add_argument("--registry-only", action="store_true", help="skip the source files (CI has none)")
    parser.add_argument("--pin", action="store_true", help="record each source file's hash and commit")
    parser.add_argument("--write-register", action="store_true", help="write docs/generated/evidence-register.md")
    args = parser.parse_args(argv)

    entries = load_registry()
    report = Report()
    report.counts["citations"] = len(entries)
    check_registry_shape(entries, report)
    check_publishable(entries, report)

    sources_present = any((args.sources / e["source"]).is_file() for e in entries.values())
    if args.registry_only:
        print("Sources: NOT RUN (--registry-only). Quotes were not compared with their files.")
    elif not sources_present:
        print(f"NOT RUN: no source file found under {args.sources}. Nothing was verified.")
        return 3
    else:
        check_sources(entries, args.sources, report)
        if args.pin:
            pins = build_pins(entries, args.sources)
            PINS.write_text(json.dumps({"pins": pins}, indent=2) + "\n", encoding="utf-8")
            print(f"Pinned {len(pins)} source files in {PINS.relative_to(ROOT).as_posix()}")
        check_pins(entries, args.sources, report)

    pins = json.loads(PINS.read_text(encoding="utf-8"))["pins"] if PINS.is_file() else {}
    register = render_register(entries, pins)
    if args.write_register:
        GENERATED.mkdir(parents=True, exist_ok=True)
        REGISTER_MD.write_text(register, encoding="utf-8", newline="\n")
        print(f"Wrote {REGISTER_MD.relative_to(ROOT).as_posix()}")
    elif not REGISTER_MD.is_file() or REGISTER_MD.read_text(encoding="utf-8") != register:
        report.errors.append("docs/generated/evidence-register.md is stale: run --write-register")

    check_documents(entries, report)

    for warning in report.warnings:
        print(f"WARN  {warning}")
    for error in report.errors:
        print(f"FAIL  {error}")
    counts = report.counts
    print(
        f"Citations {counts.get('citations', 0)} ({counts.get('citations_used', 0)} used), "
        f"quotes checked against sources {counts.get('quotes', 0)}, values {counts.get('values', 0)}, "
        f"documents {counts.get('documents', 0)}, tagged lines {counts.get('tagged_lines', 0)}, "
        f"numbers checked {counts.get('tokens', 0)}."
    )
    if counts.get("documents", 0) == 0 or counts.get("tokens", 0) == 0:
        print("NOT RUN: no document number was found to check.")
        return 3
    print("RESULT: " + ("FAIL" if report.errors else "PASS"))
    return 1 if report.errors else 0


if __name__ == "__main__":
    sys.exit(main())
