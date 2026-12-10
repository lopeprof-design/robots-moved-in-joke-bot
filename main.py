#!/usr/bin/env python3
"""Write one single-line joke about robots taking over everyday life.

Reads OUTPUT_DIR (default /output), creates it if needed, and writes the
joke to entry.txt with no trailing newline. Deterministic, stdlib only,
no network.
"""

import os

JOKE = (
    "My robot vacuum now books my naps for me \u2014 "
    "apparently the floor is cleaner when I'm horizontal."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
