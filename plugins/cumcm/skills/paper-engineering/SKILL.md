---
name: paper-engineering
description: Organize validated case evidence into a reproducible mathematical modeling paper and perform final cross-artifact consistency checks.
metadata:
  category: Communication
  status: Alpha
  version: 0.1.0
  workflow-stage: Paper Engineering and Final Check
---

# Paper Engineering

Organize the validated problem, model, algorithm, results, and experiments into a clear mathematical modeling paper.

The paper must explain:

- why the formulation and assumptions are reasonable;
- why the selected model and algorithm were preferred over the researched alternatives;
- how equations and constraints correspond to the problem;
- how validation, baselines, sensitivity, robustness, error, and uncertainty support the claims;
- strengths, weaknesses, limitations, and applicable scope.

Keep equations, code, tables, figures, metrics, units, and reported values mutually consistent and traceable to case artifacts. Use citations for external claims, do not invent evidence or conceal failed checks, and keep the paper under `paper/`.

Use `citation-management` to verify existing references, DOIs, bibliographic metadata, and BibTeX records. Use `scientific-writing` for evidence-bound scientific argumentation and manuscript-quality presentation. Activate these capabilities during paper engineering rather than during problem analysis, model screening, or implementation.

Before declaring completion, use Superpowers `verification-before-completion` to run the relevant consistency, build, and reproducibility checks and read their full output.
