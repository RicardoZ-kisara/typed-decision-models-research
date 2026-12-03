# Research plan

## Questions

1. Which kinds of bounded decisions fit a typed request and scored response, and where do specialist classifiers or generative models remain preferable?
2. Which architectural and training choices affect decision quality, calibration, option-order stability, and inference cost?
3. How should a system combine typed scores with fallback, verification, and deployment constraints?

## Method

1. Search arXiv using decision-model terminology and model or interface names. Archive the query responses, deduplicate by arXiv identifier, and apply the date window.
2. Apply the documented inclusion rules to titles and abstracts. Review the records, record manual additions and exclusions, and compare the resulting set with the saved corpus.
3. Group representative work by architecture, evaluation, and deployment. For quantitative claims, record the model, comparator, task, metric, and relevant workload conditions.
4. Separate observations about state coverage, decision quality, and calibration. For deployed systems, track the effect on the complete task alongside the cost of an individual decision.

## Follow-up work

- Extend the literature search across additional sources and a longer time window to assess coverage.
- Compare systems on matched backbones and workloads where possible. Track both decision latency and end-to-end latency under load.
- Evaluate calibration by decision type and under distribution shift, using separate data for fitting and evaluation.

The materials in this repository reproduce the literature-screening workflow. The follow-up experiments are research questions to investigate.
