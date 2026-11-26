"""Entry program for make.fun bounty 'The Best Meal You Ever Had'.

Writes one sentence (at most 200 characters) to /output/entry.txt.
The sentence is a single, self-contained line: a grilled snapper at a
Manado beach stall, taken only to be polite, that proved the narrator
wrong and left an open loop (still chasing the cook's secret sambal).
"""

import os

ENTRY = (
    "At a Manado beach stall I took grilled snapper only to be polite, "
    "sure the raw chilli would ruin it; smoke, lime and heat proved me "
    "wrong, and I still chase the cook's secret sambal."
)


def main() -> None:
    # Gate guard: the entry must be 1 to 200 characters, not blank.
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} outside 1..200"
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
