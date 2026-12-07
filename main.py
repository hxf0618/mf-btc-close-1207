#!/usr/bin/env python3
"""Bitcoin closing-price call for 7 December 2026 (Binance BTC/USDT).

Writes one short text (one exact price + one sentence of reasoning)
to /output/entry.txt when run by the grader, or to ./entry.txt locally.
"""

import os

ENTRY = (
    "Bitcoin closes 7 December at $46,850 on Binance BTC/USDT. "
    "After the V-shaped rebound from the $40,833 low to the $47,314 high, "
    "buyers stall under that resistance as spot inflows fade into the UTC close."
)


def main() -> None:
    # Character guard: the sealed scorer requires 1-240 characters,
    # not only white space. Fail loudly and write nothing if violated.
    body = ENTRY
    if not (1 <= len(body) <= 240) or not body.strip():
        raise SystemExit(
            f"entry length {len(body)} chars out of range 1-240 or blank; refusing to write"
        )
    text = body + "\n"
    out_dir = "/output" if os.path.isdir("/output") else os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
