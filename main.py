#!/usr/bin/env python3
"""Entry for make.fun bounty u-coral-stork-91-apakah-semua-air-sama-09b3382a.

Writes one line answering whether all water is the same, and why,
to /output/entry.txt (falling back to ./output/entry.txt).

Deterministic, stdlib only, no network, no randomness, no API keys.

The entry answers with a question: if all water were the same, why is
tear water salty, rain water free, and bottled water bold enough
to charge Rp30 ribu? The contrast (salty / free / pricey) is the
reason, and the punchline lands on the absurd price of bottled water.
"""

import os

ENTRY = (
    "Tidak. Kalau semua air sama, kenapa air mata asin, air hujan gratis, "
    "dan air botol berani minta Rp30 ribu?"
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)

    with open(out_path, "rb") as f:
        written = f.read()
    assert written == ENTRY.encode("utf-8"), "written bytes differ from entry"
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert ENTRY.strip() != "", "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    print(f"Wrote {len(ENTRY)} characters to {out_path}")


if __name__ == "__main__":
    main()
