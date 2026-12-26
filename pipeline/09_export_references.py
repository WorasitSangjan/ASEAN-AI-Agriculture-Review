"""Write the reference files (.ris and .bib) from the database.

    python 09_export_references.py --out my_folder
"""
import argparse
import re
from pathlib import Path

from common import read_table

DB = Path(__file__).resolve().parent.parent / "database"
PARTICLES = {"van", "von", "de", "der", "da", "dos", "del", "la", "le", "di", "du"}


def name(author):
    """'Family, Given' from either way of writing a name."""
    a = author.strip().strip(".")
    if "," in a or " " not in a:
        return a
    p = a.split()
    j = len(p) - 1
    while j > 1 and p[j - 1].lower() in PARTICLES:
        j -= 1
    return " ".join(p[j:]) + ", " + " ".join(p[:j])


def keywords(r):
    return [k.strip() for c in ("Main task", "Primary domain", "Country", "Crop / commodity") for k in r[c].split(";") if k.strip()]


def ris(r, authors, doi):
    first, _, last = r["Pages"].partition("–")
    lines = [("TY", "JOUR"), ("ID", r["Record ID"]), ("TI", r["Title"]), *[("AU", a) for a in authors], ("PY", r["Year"]),
             ("JO", r["Journal / source"]), ("VL", r["Volume"]), ("IS", r["Issue"]), ("SP", first), ("EP", last),
             ("DO", doi), ("UR", r["DOI / link"]), *[("KW", k) for k in keywords(r)], ("N1", r["Record ID"])]
    return "\n".join(f"{k}  - {v}" for k, v in lines if v) + "\nER  - \n"


def bib(r, authors, doi):
    def esc(x):
        return re.sub(r"([&%_#{}])", r"\\\1", x)
    fields = {"title": "{" + esc(r["Title"]) + "}", "author": " and ".join(map(esc, authors)), "year": r["Year"],
              "journal": esc(r["Journal / source"]), "volume": r["Volume"], "number": r["Issue"],
              "pages": r["Pages"].replace("–", "--"), "doi": doi, "keywords": esc("; ".join(keywords(r))), "note": r["Record ID"]}
    return "@article{" + r["Citation key"] + ",\n" + ",\n".join(f"  {k} = {{{v}}}" for k, v in fields.items() if v) + "\n}\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--table", default=DB / "SEA_AI_database.csv")
    ap.add_argument("--out", default=".")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    for r in read_table(a.table).to_dict("records"):
        link = r["DOI / link"]
        doi = link.replace("https://doi.org/", "") if link.startswith("https://doi.org/") else ""
        rows.append((r, [name(x) for x in r["Authors"].split(";") if x.strip()], doi))
    (out / "references.ris").write_text("\n".join(ris(*x) for x in rows), encoding="utf-8")
    (out / "references.bib").write_text("\n".join(bib(*x) for x in rows), encoding="utf-8")
    print(len(rows), "references written to", out)


if __name__ == "__main__":
    main()
