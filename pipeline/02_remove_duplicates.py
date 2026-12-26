"""Join the exported result files, remove duplicates and mark the records that are already in the database.

    python 02_remove_duplicates.py export1.txt export2.txt --out records.csv

Accepts Web of Science tab-delimited files, CSV and Excel. Records are compared by DOI, then by title.
"""
import argparse
from pathlib import Path

import pandas as pd

from common import clean_doi, norm, read_table, standard

DB = Path(__file__).resolve().parent.parent / "database"
KNOWN = {"Included": "SEA_AI_database.csv", "Excluded": "SEA_AI_excluded_records.csv", "Review": "SEA_AI_reviews.csv",
         "Resource": "SEA_AI_resources.csv", "Journal check": "SEA_AI_review_needed.csv", "Candidate": "SEA_AI_candidates.csv"}


def known_records():
    doi, title = {}, {}
    for name, file in KNOWN.items():
        d = standard(read_table(DB / file))
        for x, t in zip(d["doi"], d["title"]):
            if x:
                doi.setdefault(clean_doi(x), name)
            title.setdefault(norm(t), name)
    return doi, title


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--out", default="records.csv")
    a = ap.parse_args()
    d = pd.concat([standard(read_table(f)) for f in a.files], ignore_index=True)
    n = len(d)
    d["doi"] = d["doi"].map(clean_doi)
    d["_title"] = d["title"].map(norm)
    d = d[~(d["doi"].ne("") & d["doi"].duplicated())]
    d = d[~d["_title"].duplicated()]
    doi, title = known_records()
    d["match"] = [doi.get(x) or title.get(t) or "New" for x, t in zip(d["doi"], d["_title"])]
    d.drop(columns="_title").to_csv(a.out, index=False)
    print(f"{n} records read, {len(d)} unique")
    print(d["match"].value_counts().to_string())


if __name__ == "__main__":
    main()
