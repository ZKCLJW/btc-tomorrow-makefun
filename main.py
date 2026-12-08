#!/usr/bin/env python3
"""BTC Tomorrow entry generator.

Writes a single short price-call text for tomorrow's BTC move to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).

Python standard library only; no network access. The entry is
self-validated before writing: 1-400 UTF-8 characters, 1-2 sentences,
naming tomorrow's price move, the single key catalyst, and an exact
invalidation level.
"""

import os
import re
import sys


ENTRY_TEXT = (
    "Bitcoin drifts down toward $45,500 tomorrow as traders fade the "
    "relief rally into the Fed meeting opening December 8, with a 25bp "
    "hike for December 9 already fully priced and the 2027 dot plot "
    "looming. The call is dead if BTC closes the day above $49,400."
)


def validate(text):
    """Check the entry against the competition gate. Returns a list of errors.

    The gate is strict on purpose: the generated text must be short
    (1-400 UTF-8 bytes), one or two sentences, and must carry the target
    level, the invalidation level, and the single key catalyst, so a
    judge can score the call without any extra context.
    """
    errors = []
    if not (1 <= len(text.encode("utf-8")) <= 400):
        errors.append("entry must be 1-400 UTF-8 characters")
    sentences = [s for s in re.split(r"[.!?]+", text.strip()) if s.strip()]
    if not (1 <= len(sentences) <= 2):
        errors.append("entry must be 1-2 sentences")
    if "$45,500" not in text:
        errors.append("entry must name the target level")
    if "$49,400" not in text:
        errors.append("entry must name the invalidation level")
    if "Fed" not in text:
        errors.append("entry must name the key catalyst")
    return errors


def main():
    errors = validate(ENTRY_TEXT)
    if errors:
        for err in errors:
            print(f"validation failed: {err}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT)
    print(f"wrote {out_path} ({len(ENTRY_TEXT.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
