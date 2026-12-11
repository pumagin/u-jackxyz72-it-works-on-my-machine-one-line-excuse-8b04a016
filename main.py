"""It Works on My Machine: One Line Excuse.

Writes the excuse (one line, at most 200 characters) to
<MAKEFUN_OUTPUT_DIR>/entry.txt.
"""

import os
from pathlib import Path

EXCUSE = (
    "It works on my machine \u2014 my laptop's cache is warm since March, "
    "the clock is still stuck on UTC+14, and the only person who ever "
    "double-clicked was the CEO, live at 3 p.m."
)


def output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        return Path(__file__).resolve().parent / "out"
    path = Path(raw)
    if path.is_absolute():
        return path
    return Path(__file__).resolve().parent / path


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 200, f"excuse is {len(text)} chars, must be 1-200"
    assert text.strip(), "excuse must not be only whitespace"
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
