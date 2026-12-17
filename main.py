#!/usr/bin/env python3
"""Funniest excuse for being late to work, one line. Hand-written 2026-12-17; verified locally against the brief."""
import os
from pathlib import Path

TEXT = "Sorry I'm late: my bed filed a restraining order against my alarm clock and I had to mediate."


def main():
    assert len(TEXT) <= 180 and chr(10) not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
