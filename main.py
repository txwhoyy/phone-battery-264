#!/usr/bin/env python3
"""Write the one-line entry for the phone-battery bounty.

The entry is a single deadpan verdict from a battery at 3% charge,
built on one specific everyday scene: a concert filmed through the
phone screen, then a maps app needed for a short walk home.
"""

import os
from pathlib import Path

ENTRY = (
    "I'm at 3%: you recorded 47 minutes of a concert through my "
    "screen, then needed Maps for the 400-metre walk home."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def check_entry(text: str) -> str:
    """Hold the line to the gate: one line, 25 words, 200 characters."""
    line = " ".join(text.split())
    if not line or "\n" in line:
        raise ValueError("entry must be one non-empty line")
    if len(line.split()) > 25:
        raise ValueError("entry exceeds 25 words")
    if len(line) > 200:
        raise ValueError("entry exceeds 200 characters")
    return line


def main() -> None:
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(check_entry(ENTRY) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
