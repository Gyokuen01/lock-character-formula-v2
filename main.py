"""Entry program: write the tournament-winning character-lock formula."""

import os
from pathlib import Path

from tournament import CANDIDATES, CAP


def output_path():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    return Path("/output/entry.txt")


def main():
    formula = CANDIDATES["final-merged"]
    assert 1 <= len(formula) <= CAP, len(formula)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(formula + "\n", encoding="utf-8")
    print(f"wrote {len(formula)} chars to {target}")


if __name__ == "__main__":
    main()
