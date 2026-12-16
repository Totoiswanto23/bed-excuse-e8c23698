"""Bed excuse, in the bed's own voice: one line to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Your honour, I didn't trap him — I presented evidence: a warm blanket, "
    "a cold floor, and Monday waiting outside with a clipboard. He chose me. "
    "Also, the pillow flipped to its cool side unasked, which in this house "
    "is a binding contract."
)


def emit() -> None:
    # The bed rests its case; the gate is 280 characters, one line.
    assert "\n" not in LINE and len(LINE) <= 280
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
