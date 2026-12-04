"""AI Strategy Explorer: pure functions over this repository's own sources (the citation registry, the use-case
scores, the cost model and the documents' tables). Nothing here calls a model or the network.

Simulated engagement for a fictional hotel group; synthetic data. Every dollar figure is a projection unless it is
a measured unit cost from the registry.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
if str(TOOLS) not in sys.path:  # the cost model and the number check live in tools/ (standard library only)
    sys.path.insert(0, str(TOOLS))
