"""One-Sentence Moon Restaurant Review (make.fun program/v1).

Writes a single-sentence review of a lunar restaurant to entry.txt:
a two-star verdict from a diner who just ate there, where superb
regolith-smoked trout is undercut by one comic idea — an oxygen
pairing billed by the breath, until the guest is rationing air
between bites of dessert.
"""

import os

ENTRY = "Two stars: the regolith-smoked trout was superb, but the sommelier billed our oxygen pairing by the breath, so by dessert I was rationing air between bites."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
