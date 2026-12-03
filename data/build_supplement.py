"""Write supplementary_corpus.csv: every screened arXiv record with a flag for the cited ones.

Sources: data/arxiv_corpus_raw.json (screened records of the queries of 2026-11-25) and the keys in
data/cited_keys.txt (written by build_refs.py). Run after build_refs.py.
"""
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
corpus = json.loads((ROOT / "data/arxiv_corpus_raw.json").read_text(encoding="utf-8"))
extra = json.loads((ROOT / "data/arxiv_extra.json").read_text(encoding="utf-8"))
cited = {l[3:] for l in (ROOT / "data/cited_keys.txt").read_text(encoding="utf-8").split() if l.startswith("ax:")}
seen = {p["id"] for p in corpus}
# Records added by hand that belong to the topic and window (they name neither Jev nor System One in the abstract).
corpus += []  # the corpus is the screened list; cited records found by citation tracking are in arxiv_extra.json
with open(ROOT / "supplementary_corpus.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh)
    w.writerow(["arxiv_id", "first_submitted", "primary_category", "title", "authors", "names_jev", "cited_in_main_text", "doi"])
    for p in sorted(corpus, key=lambda p: (p["pub"], p["id"])):
        jev = bool(re.search(r"\bjev", (p["title"] + " " + p["abstract"]).lower()))
        w.writerow([p["id"], p["pub"], p["cat"], p["title"], "; ".join(p["authors"]), "yes" if jev else "no",
                    "yes" if p["id"] in cited else "no", "10.48550/arXiv." + p["id"]])
print(len(corpus), "records,", sum(p["id"] in cited for p in corpus), "cited")
