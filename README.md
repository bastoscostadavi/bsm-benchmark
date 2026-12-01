# BSM Benchmark

The goal of this repository is to build a benchmark using the [BSM Atlas](https://davibc.com/bsm-atlas/).

The benchmark will translate the atlas's framework and resources into a structured, reproducible way to evaluate relevant models, systems, and research questions.

## Benchmark results

The figure below shows **correct-answer counts out of 200** for models that
returned substantive answers to every question in **all three tool settings**.
It pools the original evaluations, reviewed answers and authorized retries,
using high reasoning effort. Incorrect numerical answers were retained rather
than retried. Snapshot: **1 December 2026**.

![Correct-answer counts for models with complete answer coverage](docs/figures/complete-models.png)

[PDF figure](docs/figures/complete-models.pdf) ·
[Aggregate counts](docs/figures/complete-models.csv) ·
[Snapshot metadata](docs/figures/complete-models.metadata.json)

Ten models meet this coverage criterion. Sol 6.2's no-tools results include
198 numerical responses and two reviewed nonnumeric claims; both claims receive
no credit against the draft key. Terra 6.1, Fable 5.2 and Opus 5.5 are excluded
because at least one setting still lacks answers. GPT-6 Terra was unavailable
for this account and is also omitted. Coverage means an answer was provided,
not that it was correct.

These are provisional results against a draft answer key. Astra participated
in question authoring, and one question is flagged for author review with its
original key and scores retained. The original OpenAI pilot used forked solver
contexts; later evaluations used fresh native CLI sessions. These differences
should be considered when comparing models. Questions, solutions and raw
responses remain in the private data repository.

To regenerate the figure from the public aggregate counts, install Matplotlib
and run `python3 scripts/plot_complete_models.py`.
