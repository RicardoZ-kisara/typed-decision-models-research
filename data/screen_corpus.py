"""Reproduce the literature selection of Section 3.1 and Figure 8.

Input: the raw arXiv API results in data/arxiv/*.xml (two rounds of queries, see fetch_corpus.sh) and the
decisions taken on reading titles and abstracts (data/screening_decisions.json).
Output: the count after each step, and a check against data/arxiv_corpus_raw.json.
Run: python -I data/screen_corpus.py
"""
import glob
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

D = Path(__file__).resolve().parent
NS = {"a": "http://www.w3.org/2005/Atom"}
START, END = "2026-09-15", "2026-11-24"


def relevant(text):
    """Inclusion rules applied to title and abstract."""
    x = text.lower()
    if re.search(r"\bjev\b|jev-|\w+jev\b|typesafe|system[- ]one|noul", x):
        return True
    if re.search(r"typed[- ]decision", x):
        return True
    if re.search(r"system[- ]1 (decision |agent|model|judg|style)|system-1-style", x):
        return True
    if re.search(r"decision models?\b", x) and re.search(
            r"forward pass|single[- ]pass|one pass|options?\b.*probabilit|probabilit.*options?\b|without (generating|autoregressive)"
            r"|non-generative|non-autoregressive|generation-free|prefill", x):
        return True
    return False


hits, recs = 0, {}
for f in sorted(glob.glob(str(D / "arxiv" / "*.xml"))):
    for e in ET.parse(f).getroot().findall("a:entry", NS):
        hits += 1
        rid = re.sub(r"v\d+$", "", e.find("a:id", NS).text.rsplit("/", 1)[-1])
        title = " ".join(e.find("a:title", NS).text.split())
        abstract = " ".join(e.find("a:summary", NS).text.split())
        recs[rid] = (e.find("a:published", NS).text[:10], title + " " + abstract)
window = {i: r for i, r in recs.items() if START <= r[0] <= END}
by_rules = {i for i, r in window.items() if relevant(r[1])}
dec = json.loads((D / "screening_decisions.json").read_text(encoding="utf-8"))
added, removed = set(dec["added_on_reading"]), set(dec["excluded_on_reading"])
corpus = (by_rules | added) - removed
print(f"retrieved {hits}, unique {len(recs)}, in window {len(window)} (removed {len(recs) - len(window)})")
print(f"kept by rules {len(by_rules)}, added on reading {len(added & set(window))}, screened in {len(by_rules | added)}")
print(f"excluded on reading {len(removed)}, corpus {len(corpus)}")
saved = {p["id"] for p in json.loads((D / "arxiv_corpus_raw.json").read_text(encoding="utf-8"))}
print("matches data/arxiv_corpus_raw.json:", corpus == saved)
