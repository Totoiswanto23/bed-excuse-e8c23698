"""The Funniest One-Line Excuse Your Bed Gave for Not Letting You Get Up — entry (236 characters, limit 280)."""

import os
from pathlib import Path

ENTRY = "Your honour, I didn't trap him — I presented evidence: a warm blanket, a cold floor, and Monday waiting outside with a clipboard. He chose me. Also, the pillow flipped to its cool side unasked, which in this house is a binding contract."


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
