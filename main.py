#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Brief: a single line, the funniest excuse for being late to
work - ridiculous and believable at once, sayable to a manager.
Hand-written 2026-12-17; verified locally against the brief.
"""
import os
from pathlib import Path

TEXT = (
    "Sorry I'm late: my bed filed a restraining order against "
    "my alarm clock and I had to mediate."
)


def main():
    assert len(TEXT) <= 180, len(TEXT)
    assert "\n" not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)  # mediation concluded, bed won


if __name__ == "__main__":
    main()
