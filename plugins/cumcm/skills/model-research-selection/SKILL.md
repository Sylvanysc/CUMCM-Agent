---
name: model-research-selection
description: Generate practical candidate model families, research current algorithms and implementations online, compare the evidence, and stop for the required human selection.
metadata:
  category: Modeling and Research
  status: Alpha
  version: 0.1.0
  workflow-stage: Model Research, Comparison, and Human Gate
---

# Model Research and Selection

Start from the case's problem analysis. Generate a useful landscape rather than an encyclopedia: normally two to five meaningful candidates plus one simple baseline.

For each candidate, connect the model family to the objective, data type, mechanism, constraints, and time/spatial/network structure. Keep candidates genuinely distinct and state the assumptions that could invalidate each one.

## Research online

Mutable or current technical facts MUST be verified online. Search for appropriate algorithms, original papers, recent high-quality reviews, official projects, maintained implementations, and relevant recent benchmarks.

For literature-backed model or algorithm research, use `paper-lookup` when scholarly evidence materially improves the decision. Keep the retrieval bounded to enough high-quality evidence to compare the candidates; do not perform an exhaustive literature review unless the problem genuinely requires one.

Use general Codex Web Search for current software, project, documentation, and ecosystem information. `paper-lookup` supplements rather than replaces ordinary Web Search.

Prefer, in order:

1. official documentation;
2. original papers;
3. recent high-quality reviews;
4. official repositories;
5. actively maintained mainstream implementations;
6. recent benchmark or comparison studies.

Record source URL, publication or release date when available, access date, maintained status, version, and the exact claim supported. Avoid SEO tutorials, unattributed blogs, stale repositories, copy-paste articles, and memory-only claims about current APIs or performance.

## Compare

Produce a compact table containing at least: model, algorithm, applicability, key assumptions, advantages, disadvantages, data needs, accuracy potential, interpretability, implementation complexity, compute cost, stability, verifiability, software ecosystem, and evidence.

## Human Gate

After presenting the supported options and uncertainties, stop with:

> Please select the final model and algorithm, or name the candidates that need deeper investigation.

Set the case status to waiting and record the comparison under `research/`. Without an explicit human choice, do not enter implementation research or write the formal implementation.
