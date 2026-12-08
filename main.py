#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — entry program.

Writes a one-to-two sentence BTC call for tomorrow to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).
Stdlib only, no network, deterministic.
"""

import os

ENTRY_TEXT = (
    "Tomorrow BTC gives back its relief rally and slides toward $45,500 "
    "from about $47,400 as traders sell ahead of the Fed meeting opening "
    "December 8, with a 25bp hike for December 9 already fully priced and "
    "the 2027 dot plot looming. "
    "The call is dead if BTC closes the day above $49,400."
)


def main() -> None:
    text = ENTRY_TEXT.strip()
    assert 1 <= len(text) <= 400, f"entry length {len(text)} out of range"
    sentences = [s for s in text.replace("?", ".").split(".") if s.strip()]
    assert 1 <= len(sentences) <= 2, f"expected 1-2 sentences, got {len(sentences)}"
    assert "$45,500" in text and "$49,400" in text, "call must name target and invalidation"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
