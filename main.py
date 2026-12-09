"""Indomie, upgraded the Yogyakarta way: one sentence for the make.fun instant-noodle upgrade bounty (free entry, winner takes all).

The line this program writes:

    Fold sambal krecek — beef skin simmered in coconut milk and chillies — and a soy-braised pindang egg into plain Indomie goreng, and Yogyakarta turns a 30-cent packet into a feast.

It is a real upgrade a Yogyakarta home cook can make tonight:
sambal krecek (beef skin simmered in coconut milk and chillies, the
spicy half of a gudeg plate) and a pindang egg (boiled for hours in
shallot skins, tea and soy until marbled) are sold ready-made at
every gudeg stall in the city. Folded into plain Indomie goreng they
bring the whole gudeg register — sweet heat, coconut richness, a
jammy marbled egg — to a 30-cent packet.

Writes the line to /output/entry.txt (or ./output/entry.txt outside
the grader), creating the directory when needed.
"""

import os

LINE = "Fold sambal krecek — beef skin simmered in coconut milk and chillies — and a soy-braised pindang egg into plain Indomie goreng, and Yogyakarta turns a 30-cent packet into a feast."


def main() -> None:
    if os.path.isdir("/output"):
        out_dir = "/output"
    else:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {out} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
