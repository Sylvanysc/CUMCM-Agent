---
name: experiment-analysis
description: Design and interpret baselines, sensitivity checks, robustness tests, ablations, and comparisons for a validated case implementation.
metadata:
  category: Experiment
  status: Alpha
  version: 0.1.0
  workflow-stage: Experiment and Result Interpretation
---

# Experiment Analysis

After numerical validation passes, define each experiment's question, controls, metrics, seeds, expected interpretation, and failure criteria before running it.

Use the applicable set of:

- simple baseline and candidate comparison;
- sensitivity analysis;
- robustness and repeated-run analysis;
- ablation;
- error or residual analysis;
- uncertainty analysis;
- constraint and edge-case experiments.

Keep the experiment plan small enough to answer the case's real claims. Store configurations, key metrics, generated data, and figures under `results/`. Separate observations from interpretation, uncertainty, and limitations, and explain how each figure supports or weakens a conclusion.
