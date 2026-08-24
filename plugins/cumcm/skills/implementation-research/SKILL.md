---
name: implementation-research
description: After the Human Gate, verify online how to implement the selected model and algorithm with current official software and reproducible dependencies.
metadata:
  category: Research
  status: Alpha
  version: 0.1.0
  workflow-stage: Implementation Research
---

# Implementation Research

Run only after the user has explicitly selected the model and algorithm.

Mutable or current technical facts MUST be verified online. Prefer official library documentation, official repositories, package documentation, release information, and maintained upstream examples.

Produce a thin implementation note under `research/` that records:

- chosen library or maintained implementation and why it fits;
- current verified version and release/access date;
- official installation command and Python compatibility;
- required dependencies and platform constraints;
- current official API and minimal relevant example;
- license, repository maintenance status, reproducibility risks, and fallback.

Do not repeat the full model theory or rely on remembered APIs. Hand the verified plan to Superpowers `test-driven-development`; do not implement before the Human Gate.
