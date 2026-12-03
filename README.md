# Typed Decision Models Research

This project studies models that score declared answer options for bounded decisions. It documents the research plan, the completed literature-screening workflow, and the materials needed to reproduce the screening counts.

## What we completed

- Screened arXiv records first submitted from 15 September through 24 November 2026. The archived searches returned 2,095 records, with 1,064 distinct arXiv identifiers and 547 records in the date window. Rule-based screening kept 399 records. Title and abstract review added 38 and excluded four, leaving 433.
- Organized the evidence around the typed request interface, model architecture, training, evaluation, calibration, and serving.
- Reviewed four ways to pair a typed decision model with a generative model: escalation, guarding, offline harness development, and teaching. The review covered uses in networking and edge computing, security triage, embodied agents, and automated judging.
- Used the distinction between state information, model discrimination, and calibration to organize failure modes. Performance and latency figures were taken from the cited studies and depend on their workloads and baselines.

## Materials

- [Research plan](RESEARCH_PLAN.md)
- [Screened corpus](supplementary_corpus.csv)
- [Archived arXiv API responses](data/arxiv/) and [screening decisions](data/screening_decisions.json)
- [Screening script](data/screen_corpus.py) and [CSV generation script](data/build_supplement.py)

Run the following from the repository root with Python 3.8 or later. The screening script reads the archived queries locally.

```sh
python -I data/screen_corpus.py
python -I data/build_supplement.py
```

The expected output includes 433 screened records and a successful match against the saved corpus. Running the live query script again can produce different results because arXiv records and their indexing change over time.
