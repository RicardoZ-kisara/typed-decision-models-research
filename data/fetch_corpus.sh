#!/usr/bin/env bash
# Re-run the arXiv API queries behind the screened corpus (last run on 2026-11-25).
# Output: data/arxiv/*.xml (the files used for the survey are named q* for the first round and e* for the second). Records submitted from 2026-09-15 to 2026-11-24 were screened by title and abstract.
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p arxiv
base="https://export.arxiv.org/api/query?sortBy=submittedDate&sortOrder=descending&max_results=200"
win='submittedDate:%5B202609150000+TO+202611242359%5D'
i=0
# Queries of the first round (2026-11-12), re-run without a date filter.
for q in 'all:jev' 'abs:%22system+one%22' 'abs:%22decision+model%22+AND+abs:typed'; do
  i=$((i+1))
  for st in 0 200 400; do curl -s -m 180 "$base&search_query=$q&start=$st" -o "arxiv/a${i}_$st.xml"; sleep 4; done
done
# Wider vocabulary of the second round (2026-11-25), restricted to the window.
i=0
for q in 'abs:%22decision+models%22' 'abs:%22decision+model%22' 'abs:%22system-1%22' 'abs:%22system+1%22' 'ti:jev' \
         'abs:%22typed+decision%22' 'abs:%22typed+decisions%22' 'abs:%22single+forward+pass%22+AND+abs:decision' 'abs:%22decision+intelligence+models%22'; do
  i=$((i+1))
  for st in 0 200 400; do curl -s -m 180 "$base&search_query=$q+AND+$win&start=$st" -o "arxiv/b${i}_$st.xml"; sleep 4; done
done
