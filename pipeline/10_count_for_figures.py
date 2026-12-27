"""Count the studies shown in the review figures, from the public database.

    python 10_count_for_figures.py --out counts.csv
    python 10_count_for_figures.py --check          # compare with figures/data/figure_counts.csv

Covers Figures 2, 3, 4, 6c and S1. Figures 6a, 6b and 7 used extra labels taken from the full-text notes; their numbers are in
figures/data/figure_counts.csv.
"""
import argparse
import re
from collections import Counter
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
TASKS = {"Crop & plantation mapping": "Mapping", "Water, irrigation & drought": "Water & drought",
         "Disease & pest detection": "Disease & pests", "Livestock & aquaculture monitoring": "Livestock & aquaculture",
         "Crop growth, biomass & carbon": "Growth & biomass", "Yield & production forecasting": "Yield forecasting",
         "Soil properties & fertility": "Soil & fertility", "Smart farm monitoring & control (IoT)": "Smart farm / IoT control",
         "Produce quality, grading & authenticity": "Produce quality", "Fruit, tree & plant detection / counting": "Fruit & tree detection",
         "Adoption, policy & socio-economic": "Adoption & policy", "Robotics & mechanisation": "Robotics & machines",
         "Climate & land suitability": "Climate & land", "Weed detection & management": "Weed management", "Other / general": "Other / general"}
PLATFORMS = {"Satellite": "Satellite", "UAV / drone": "UAV", "IoT / sensor network": "IoT", "Camera / smartphone": "Camera",
             "Ground spectroscopy": "spectroscopy", "Robot / vehicle": "Robot"}
FAMILIES = {"Deep learning": r"CNN|ResNet|YOLO|U-Net|MobileNet|EfficientNet|Inception|VGG|DenseNet|LSTM|Transformer|AlexNet|DeepLab|"
                             r"SegNet|GAN|Xception|SSD|RNN|Autoencoder",
            "Tree-based": r"Random Forest|boost|Decision tree|Ensemble|LightGBM",
            "Shallow neural network": r"ANN / MLP", "SVM or k-NN": r"SVM|k-NN"}


def parts(value):
    return [x.strip() for x in str(value).split(";") if x.strip()]


def model(name):
    return "YOLO (all versions)" if name.startswith("YOLO") else "Transformer" if name == "Vision Transformer" else name


def is_shown(name):
    return "K-means" in name or any(re.search(p, name, re.I) for p in FAMILIES.values())


def count(d):
    farm, post = d[d["Stage"] == "On-farm"], d[d["Stage"] == "Post-harvest"]
    ai = farm[farm["Uses AI/ML"] == "Yes"]
    rows = []

    def add(figure, item, part, split=True):
        rows.append([figure, item, len(part), (part["Uses AI/ML"] == "Yes").sum() if split else ""])

    for c in sorted({x for v in farm["Country"] for x in parts(v)} - {"Southeast Asia (regional)"}):
        add("2a", c, farm[farm["Country"].map(lambda v: c in parts(v))])
    for t, short in TASKS.items():
        add("2b", short, farm[farm["Main task"] == t])
    year = farm["Year"].astype(int).clip(upper=2026)
    for y in range(2019, 2027):
        add("2c", str(y), farm[year == y])
    for name, word in PLATFORMS.items():
        add("3", name, farm[farm["Platform / sensor"].map(lambda v: any(word in x for x in parts(v)))])
    models = Counter(m for v in ai["AI models / algorithms"] for m in {model(x) for x in parts(v)} if is_shown(m))
    rows += [["4a", m, n, ""] for m, n in models.most_common(12)]
    for name, pattern in FAMILIES.items():
        uses = ai["AI models / algorithms"].str.contains(pattern, case=False)
        if name == "Deep learning":
            uses |= ai["Method"].str.contains("Deep learning")
        for y in range(2019, 2027):
            add("4b", f"{name}, {y}", ai[uses & (year[ai.index] == y)], split=False)
    for c, n in Counter(x for v in post["Country"] for x in parts(v)).items():
        rows.append(["6c", c, n, ""])
    for figure, column in (("S1a", "Study type"), ("S1b", "Scale")):
        for k in farm[column].unique():
            add(figure, k, farm[farm[column] == k])
    return pd.DataFrame(rows, columns=["Figure", "Item", "Studies", "Using AI/ML"])


def check(mine):
    ref = pd.read_csv(ROOT / "figures" / "data" / "figure_counts.csv", dtype=str).fillna("")
    ref = ref[ref["Figure"].isin(mine["Figure"].unique())]
    item = [f"{g.split(': ')[1]}, {i}" if f == "4b" else i for f, g, i in zip(ref["Figure"], ref["Group"], ref["Item"])]
    want = {(f, i): (n, a) for f, i, n, a in zip(ref["Figure"], item, ref["Studies"], ref["Using AI/ML"])}
    got = {(r[0], r[1]): (str(r[2]), str(r[3])) for r in mine.itertuples(index=False)}
    wrong = {k: (want.get(k), got.get(k)) for k in want.keys() | got.keys() if want.get(k) != got.get(k)}
    print(len(want) - len([k for k in wrong if k in want]), "of", len(want), "numbers match")
    for k, v in wrong.items():
        print("  different:", k, "file", v[0], "counted", v[1])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default="counts.csv")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    result = count(pd.read_csv(ROOT / "database" / "SEA_AI_database.csv", dtype=str).fillna(""))
    if a.check:
        check(result)
    else:
        result.to_csv(a.out, index=False)
        print(len(result), "counts saved in", a.out)


if __name__ == "__main__":
    main()
