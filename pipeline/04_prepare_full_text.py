"""Turn downloaded PDFs into text files and match each one to a record.

    python 04_prepare_full_text.py pdf_folder --out texts

Needs pdftotext (Poppler). A PDF is matched by the DOI on its first pages, then by its title. The reference list is
cut off. You need your own legal copies of the papers.
"""
import argparse
import csv
import re
import subprocess
from pathlib import Path

from common import clean_doi, norm, read_table, standard

DB = Path(__file__).resolve().parent.parent / "database" / "SEA_AI_database.csv"


def match(text, by_doi, by_title):
    for x in re.findall(r"10\.\d{4,9}/[A-Za-z0-9.\-_()/]+[A-Za-z0-9)]", text[:30000]):
        if x.rstrip(".").lower() in by_doi:
            return by_doi[x.rstrip(".").lower()]
    start = norm(text[:4000])
    return next((i for t, i in by_title.items() if len(t) > 35 and t[:60] in start), "")


def without_references(text, limit=75000):
    text = re.sub(r"\n{3,}", "\n\n", re.sub(r"[ \t]{2,}", " ", text))
    ends = [m.start() for m in re.finditer(r"\n\s*(References|REFERENCES|Bibliography)\s*\n", text)]
    return text[:ends[-1] if ends and ends[-1] > len(text) / 2 else len(text)][:limit]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder")
    ap.add_argument("--records", default=DB, help="table with the record ID, title and DOI")
    ap.add_argument("--out", default="texts")
    a = ap.parse_args()
    d = standard(read_table(a.records))
    by_doi = {clean_doi(x): i for x, i in zip(d["doi"], d["id"]) if x}
    by_title = {norm(t): i for t, i in zip(d["title"], d["id"])}
    out = Path(a.out)
    out.mkdir(exist_ok=True)
    rows = []
    for pdf in sorted(Path(a.folder).rglob("*.pdf")):
        text = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True).stdout
        rid = match(text, by_doi, by_title)
        status = "no text (needs OCR)" if len(text.strip()) < 500 else "matched" if rid else "not in the table"
        if status == "matched":
            (out / f"{rid}.txt").write_text(rid + "\n" + without_references(text), encoding="utf-8")
        rows.append([pdf.name, rid, status])
    with open(out / "index.csv", "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows([["file", "record", "status"], *rows])
    print(len(rows), "PDFs,", sum(r[2] == "matched" for r in rows), "matched")


if __name__ == "__main__":
    main()
