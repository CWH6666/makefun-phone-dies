#!/usr/bin/env python3
"""Write one funny line about a phone dying at 1% battery to entry.txt.

Standard library only, no network.
"""

import os
import sys

JOKE = "At 1% my phone rationed my goodbye to one letter a second, so my final text home just reads: 'love yo'."

MAX_CHARS = 140


def main() -> int:
    if not JOKE.strip():
        print("refusing to write: joke is blank", file=sys.stderr)
        return 1
    if len(JOKE) > MAX_CHARS:
        print(
            f"refusing to write: joke is {len(JOKE)} characters "
            f"(limit 1-{MAX_CHARS})",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
