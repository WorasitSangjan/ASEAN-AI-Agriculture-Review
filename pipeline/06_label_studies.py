"""Give each study its first labels from the title and abstract.

    python 06_label_studies.py table.csv --out labelled.csv

The table needs the columns Title and Abstract. The public database has no abstracts, so use your own copy.
The rules are in tagger.py and extract.py. These labels were then checked against the full text and corrected, so the
final labels in the database are often different.
"""
import argparse

import extract as E
import tagger as T
from common import read_table


def label(r):
    title, ab = r["Title"], r["Abstract"]
    text = title + " . " + ab
    out = dict(r)
    out["Main task"] = T.task(title, ab)
    out["Platform / sensor"] = T.platform(text)
    out["Method"] = T.methods(title, ab)
    out["Uses AI/ML"] = "Yes" if "learning" in out["Method"] else "No"
    out["Study type"] = T.study_type(out)
    out["Crop / commodity"] = T.crop(out, title, ab)
    out["Scale"] = T.scale(out, text)
    out["Evidence base"] = T.stage(out, text)
    out["Multi-season data"], out["Multi-site data"] = T.multi_season(text), T.multi_site(text)
    out["Farm context"], out["Cost aspect"], out["Open data / code"] = T.context(text), T.cost(text), T.open_data(text)
    out["AI models / algorithms"], out["Sensors / data sources"] = E.models(text), E.sensors(text)
    out["Hardware / software platform"], out["Sub-national location"] = E.hardware(text), E.locs(text)
    out["Reported performance"], out["Data size"] = E.metrics(text), E.datasize(text)
    out["Deployment form"] = E.deploy(text, out["Study type"])
    out["Study aim (from abstract)"], out["Key result (from abstract)"] = E.aim_result(ab)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("table")
    ap.add_argument("--out", default="labelled.csv")
    a = ap.parse_args()
    d = read_table(a.table)
    for c in ("Country", "Publication type", "Primary domain", "Crop / commodity"):
        if c not in d:
            d[c] = ""
    out = type(d)([label(r) for r in d.to_dict("records")])
    out.to_csv(a.out, index=False)
    print(out["Main task"].value_counts().to_string())


if __name__ == "__main__":
    main()
