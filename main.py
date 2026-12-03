#!/usr/bin/env python3
"""Write the entry text for the make.fun one-line excuse bounty."""

from __future__ import annotations

import os
from pathlib import Path

ENTRY = "I read all three paragraphs, felt every feeling in order, and then my thumb filed for bankruptcy and paid you in k."


def main() -> int:
    text = ENTRY.strip()
    if not text or "\n" in text or len(text) > 280:
        raise ValueError("entry must be one non-empty line of at most 280 characters")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
