"""Set aside papers that are not original research: reviews and dataset, hardware, software or method papers.

    python 07_set_aside_types.py labelled.csv --out research.csv --aside set_aside.csv

A few papers were moved after reading them, in both directions; those are not repeated here. The journal check
(OpenAlex core list or DOAJ) was a lookup on those websites and has no script.
"""
import argparse
import re

from common import read_table

DESCRIPTOR = re.compile(r"^(data in brief|scientific data|data|hardwarex|softwarex|methodsx|bmc research notes)$", re.I)


def reason(r):
    if r["Study type"] == "Review / synthesis" or r["Publication type"] == "review":
        return "Review"
    if DESCRIPTOR.match(r["Journal / source"].strip()):
        return "Journal for data, hardware, software or methods"
    if r["Publication type"] == "data-paper":
        return "Data paper"
    return ""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("table")
    ap.add_argument("--out", default="research.csv")
    ap.add_argument("--aside", default="set_aside.csv")
    a = ap.parse_args()
    d = read_table(a.table)
    why = d.apply(reason, axis=1)
    d[why == ""].to_csv(a.out, index=False)
    d[why != ""].assign(**{"Set aside because": why[why != ""]}).to_csv(a.aside, index=False)
    print((why == "").sum(), "kept,", (why != "").sum(), "set aside")
    print(why[why != ""].value_counts().to_string())


if __name__ == "__main__":
    main()
