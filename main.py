#!/usr/bin/env python3
"""Two Hours Late: one perfect excuse."""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm two hours late — my GPS took me on a scenic tour "
    "of every red light in the city and insisted on finishing the route."
)


def main() -> None:
    """Print the excuse and save it for the grader."""
    print(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
