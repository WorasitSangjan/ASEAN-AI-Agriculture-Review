"""Agreement between the first labels and the second coding.

    python 08_compare_codings.py

Uses classification/second_coding.csv: the 1,499 studies in the database on 24 December 2026, before any was moved out.
"""
from pathlib import Path

import pandas as pd

FILE = Path(__file__).resolve().parent.parent / "classification" / "second_coding.csv"


def agreement(a, b):
    same = (a == b).mean()
    chance = sum((a == x).mean() * (b == x).mean() for x in set(a) | set(b))
    return same, (same - chance) / (1 - chance)


if __name__ == "__main__":
    d = pd.read_csv(FILE, dtype=str).fillna("")
    print(len(d), "studies")
    for label in ("Uses AI/ML", "Stage", "Country", "Main task"):
        same, kappa = agreement(d[f"{label} (first)"], d[f"{label} (second)"])
        print(f"{label:12s} agreement {same:.0%}  kappa {kappa:.2f}")
