"""Add the notes from the full-text reading to the table.

    python 05_merge_reading_notes.py table.csv notes1.json notes2.json --out table_with_notes.csv

The notes were written by a language model that followed prompts/fulltext_extraction.md. Each file is a JSON list with
one entry per paper. Answers such as "none" or "not stated" become empty cells.
"""
import argparse
import json
import re

from common import read_table

FIELDS = {"study_site": "Study site", "data_source_detail": "Data / sensor detail", "data_size": "Data size",
          "ai_method_detail": "AI method detail", "validation_design": "Validation design", "main_results": "Main results",
          "baseline_comparison": "Baseline compared", "deployment": "Deployment", "cost_info": "Cost information",
          "limitations_stated": "Limitations stated", "code_or_data_link": "Code / data link",
          "farmer_involvement": "Farmer involvement", "note": "Extraction note"}
EMPTY = re.compile(r"^(none|n/?a|not (stated|reported|specified|given|available|applicable|mentioned)|no|-|—|unknown|"
                   r"none stated|none reported)\.?$", re.I)


def clean(value):
    if value is None:
        return ""
    if isinstance(value, (list, dict)):
        value = json.dumps(value, ensure_ascii=False)
    value = re.sub(r"\s+", " ", str(value)).strip()
    return "" if EMPTY.match(value) else value


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("table")
    ap.add_argument("notes", nargs="+")
    ap.add_argument("--out", default="table_with_notes.csv")
    a = ap.parse_args()
    d = read_table(a.table)
    row = {r: i for i, r in enumerate(d["Record ID"])}
    for c in ["Detail source"] + [f"{x} (full text)" for x in FIELDS.values()]:
        if c not in d:
            d[c] = ""
    n = 0
    for file in a.notes:
        with open(file, encoding="utf-8") as f:
            notes = json.load(f)
        for x in notes:
            if x.get("access") != "full-text" or x.get("record_id") not in row:
                continue
            i = row[x["record_id"]]
            for key, name in FIELDS.items():
                d.at[i, f"{name} (full text)"] = clean(x.get(key))
            d.at[i, "Detail source"] = "Full text"
            n += 1
    d.to_csv(a.out, index=False)
    print(n, "papers added")


if __name__ == "__main__":
    main()
