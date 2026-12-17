#!/usr/bin/env python3
"""The Pillow's Alibi: One Funny Line — make.fun entry.

Writes one funny line in English, spoken by a pillow defending itself
for making its owner late, to /output/entry.txt.

Stdlib only, no network, fully deterministic.
"""

import os

LINE = (
    "Your Honor, I'm memory foam: I remember every drool stain and "
    "3 a.m. punch, so yes, I kept him late. Revenge, but soft."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
