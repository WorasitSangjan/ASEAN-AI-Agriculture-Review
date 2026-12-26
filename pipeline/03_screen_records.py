"""First screening of titles and abstracts with keyword rules.

    python 03_screen_records.py records.csv --out screened.csv
    python 03_screen_records.py records.csv --source ieee
    python 03_screen_records.py records.csv --source postharvest

Each record gets a decision: Include, Candidate (check the study site) or Excl, with the reason.

How it was used
  web of science   Query 1 (place name). The titles kept were then reviewed one by one
                   with a language model.
  ieee             IEEE Xplore.
  postharvest      Query 3. Picks the records to read; a language model then screened them
                   (prompts/screening_postharvest.md).
  Query 2 (author country) was screened by a language model only (prompts/screening_author_country.md).

This is a cleaned version of the original scripts. For the 2,746 new records in our Web of Science log it gives the
same group (Include, Candidate, Excl) for 95% and the same reason for 83%. It keeps 341 of the 346 records we kept.
Most differences are titles removed in that review.
"""
import argparse
import re

from common import FARMING, FOREIGN, OFF_TOPIC, OFF_TOPIC_IEEE, PLACE, TECHNOLOGY, read_table, standard

PH_TECH = re.compile(r"machine learning|deep learning|neural|artificial intelligence|computer vision|machine vision|image processing|"
                     r"image analysis|imaging|hyperspectral|multispectral|near.infrared|\bNIR|spectroscop|electronic (nose|tongue)|e-nose|"
                     r"sensor|internet of things|\bIoT\b|robot|acoustic|camera|YOLO|CNN|microcontroller|arduino|automat", re.I)
PH_TOPIC = re.compile(r"post-?harvest|grading|graded|sorting|ripe|maturity|quality|storage|drying|dryer|shelf[- ]life|defect|bruis|"
                      r"freshness|non-?destructive|cold chain", re.I)


def screen(title, abstract, source="wos"):
    t, ab = title.lower(), abstract.lower()
    if re.search("spray", t) and re.search("drone|uav|unmanned", t):
        return "Excl: drone spraying"
    if (OFF_TOPIC_IEEE if source == "ieee" else OFF_TOPIC).search(t):
        return "Excl: off-scope topic (title)"
    if not FARMING.search(t):
        return "Excl: agriculture not the subject (title)"
    if not TECHNOLOGY.search(t + " " + ab):
        return "Excl: no AI/sensing/robotics method in title/abstract"
    if PLACE.search(t):
        return "Include: ASEAN location in title"
    if FOREIGN.search(t):
        return "Excl: non-ASEAN study site"
    if PLACE.search(ab):
        return "Candidate: ASEAN and non-ASEAN sites in abstract" if FOREIGN.search(ab) else "Include: ASEAN location in abstract"
    return "Candidate: site not named"


def screen_postharvest(title, abstract, keywords):
    if PH_TECH.search(title + " " + abstract) and PH_TOPIC.search(title + " " + keywords):
        return "Read: post-harvest and technology terms found"
    return "Excl: no post-harvest or technology term"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--source", choices=["wos", "ieee", "postharvest"], default="wos")
    ap.add_argument("--out", default="screened.csv")
    a = ap.parse_args()
    d = standard(read_table(a.file))
    if a.source == "postharvest":
        d["decision"] = [screen_postharvest(*x) for x in zip(d["title"], d["abstract"], d["keywords"])]
    else:
        d["decision"] = [screen(t, ab, a.source) for t, ab in zip(d["title"], d["abstract"])]
    if "match" in d:
        d.loc[d["match"] != "New", "decision"] = d["match"]
    d.to_csv(a.out, index=False)
    print(d["decision"].value_counts().to_string())


if __name__ == "__main__":
    main()
