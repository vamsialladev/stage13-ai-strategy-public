"""Check the links in this repository's Markdown files.

Internal links must point at a file that exists, and a "#heading" must match a heading
in that file. External links are listed; with --external each is requested once and a
failure is a warning, because other people's sites go down.

Exit codes: 0 pass, 1 a broken internal link, 3 NOT RUN (no link found).
Standard library only. Simulated engagement, synthetic data.
"""

from __future__ import annotations

import argparse
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r"(?<!\!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HEADING = re.compile(r"^#{1,6}\s+(.*?)\s*#*\s*$")
SKIP_DIRS = {".git", ".venv", "node_modules", ".pytest_cache", ".ruff_cache"}


def markdown_files(root: Path = ROOT) -> list[Path]:
    return sorted(p for p in root.rglob("*.md") if not SKIP_DIRS & set(p.relative_to(root).parts))


def slug(heading: str) -> str:
    """GitHub's heading anchor: lower case, punctuation dropped, spaces to hyphens."""
    text = re.sub(r"[`*_]", "", heading).strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def anchors_of(path: Path) -> set[str]:
    found: set[str] = set()
    in_fence = False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        match = None if in_fence else HEADING.match(line)
        if match:
            base = slug(match.group(1))
            name, n = base, 1
            while name in found:
                name, n = f"{base}-{n}", n + 1
            found.add(name)
    return found


def links_of(path: Path) -> list[tuple[int, str]]:
    found: list[tuple[int, str]] = []
    in_fence = False
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence:
            found += [(number, match.group(1)) for match in LINK.finditer(line)]
    return found


def check_internal(path: Path, target: str, root: Path = ROOT) -> str | None:
    """Return a problem, or None when the link resolves."""
    file_part, _, anchor = target.partition("#")
    dest = path if not file_part else (path.parent / file_part).resolve()
    if not dest.exists():
        return f"file not found: {file_part}"
    if root.resolve() not in [dest, *dest.parents]:
        return f"points outside the repository: {file_part}"
    if anchor and dest.suffix == ".md" and anchor.lower() not in anchors_of(dest):
        return f"no heading for #{anchor} in {dest.name}"
    return None


def check_external(url: str, timeout: float = 20.0) -> str | None:
    if not url.startswith(("http://", "https://")):
        return "not an http link"
    request = urllib.request.Request(url, headers={"User-Agent": "link-check"})  # noqa: S310 (scheme checked above)
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:  # noqa: S310 (scheme checked above)
            return None if response.status < 400 else f"status {response.status}"
    except urllib.error.HTTPError as error:
        return f"status {error.code}"
    except (urllib.error.URLError, TimeoutError, OSError) as error:
        return f"no answer: {error}"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--external", action="store_true", help="also request each external link once")
    args = parser.parse_args(argv)

    broken: list[str] = []
    external: dict[str, str] = {}
    internal = 0
    for path in markdown_files():
        name = path.relative_to(ROOT).as_posix()
        for number, target in links_of(path):
            if target.startswith(("http://", "https://")):
                external.setdefault(target, f"{name}:{number}")
            elif target.startswith("mailto:"):
                continue
            else:
                internal += 1
                problem = check_internal(path, target)
                if problem:
                    broken.append(f"{name}:{number}: {problem}")

    for line in broken:
        print(f"FAIL  {line}")
    warned = 0
    if args.external:
        for url, where in sorted(external.items()):
            problem = check_external(url)
            if problem:
                warned += 1
                print(f"WARN  {where}: {url}: {problem}")
    print(
        f"Internal links {internal} ({len(broken)} broken); external links {len(external)}"
        + (f" ({warned} did not answer)" if args.external else " (not requested)")
    )
    if internal + len(external) == 0:
        print("NOT RUN: no link found.")
        return 3
    print("RESULT: " + ("FAIL" if broken else "PASS"))
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
