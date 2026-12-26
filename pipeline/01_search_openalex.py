"""Search OpenAlex for the query terms in search-strategy/search_strategy.md (sets F and G).

    python 01_search_openalex.py --out openalex.csv --email you@example.org
    python 01_search_openalex.py --dry-run          # only print the addresses

The original search used the same terms and filters through a web tool. OpenAlex changes every day, so a new run
gives a different list. The other databases need a subscription and were searched by hand on their websites.
"""
import argparse
import csv
import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

from common import ASEAN

STRATEGY = Path(__file__).resolve().parent.parent / "search-strategy" / "search_strategy.md"
FIELDS = "id,doi,title,publication_year,type,authorships,primary_location,abstract_inverted_index"


def queries():
    """Read the query terms from the tables of sets F and G."""
    text = STRATEGY.read_text(encoding="utf-8")
    part = text[text.index("### F."):text.index("### H.")]
    rows = re.findall(r"^\| (?!Domain|---)[^|]+\| ([^|]+) \|$", part, re.M)
    return list(dict.fromkeys(q.strip() for r in rows for q in r.split("·")))


def address(query, one_country, email):
    rule = "authorships.countries:" + "|".join(ASEAN) + ",publication_year:2019-2026"
    if one_country:
        rule += ",countries_distinct_count:1"
    values = {"search": query, "filter": rule, "per-page": 200, "select": FIELDS}
    if email:
        values["mailto"] = email
    return "https://api.openalex.org/works?" + urllib.parse.urlencode(values)


def row(work, query):
    words = sorted((i, w) for w, places in (work.get("abstract_inverted_index") or {}).items() for i in places)
    source = (work.get("primary_location") or {}).get("source") or {}
    return {"id": work["id"], "doi": work.get("doi") or "", "title": work.get("title") or "", "year": work.get("publication_year"),
            "type": work.get("type"), "journal": source.get("display_name", ""),
            "authors": "; ".join(a["author"]["display_name"] for a in work.get("authorships", [])),
            "abstract": " ".join(w for _, w in words), "query": query}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default="openalex.csv")
    ap.add_argument("--email", default="", help="OpenAlex asks for a contact address")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    found = {}
    for q in queries():
        for one in (False, True):
            url = address(q, one, a.email)
            if a.dry_run:
                print(url)
                continue
            with urllib.request.urlopen(url, timeout=60) as r:
                for work in json.load(r)["results"]:
                    found.setdefault(work["id"], row(work, q))
            time.sleep(0.2)
    if found:
        with open(a.out, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(next(iter(found.values()))))
            w.writeheader()
            w.writerows(found.values())
        print(len(found), "records saved in", a.out)


if __name__ == "__main__":
    main()
