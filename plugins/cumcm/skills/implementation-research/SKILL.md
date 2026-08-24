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

Use `source-driven-development` when implementation depends on mutable library, API, or framework information. Verify the current version, installation method, API signatures, deprecations, migration guidance, and relevant official examples before implementation.

Produce a thin implementation note under `research/` that records:

- chosen library or maintained implementation and why it fits;
- current verified version and release/access date;
- official installation command and Python compatibility;
- required dependencies and platform constraints;
- current official API and minimal relevant example;
- license, repository maintenance status, reproducibility risks, and fallback.

Do not repeat the full model theory or rely on remembered APIs. `source-driven-development` supplies verified implementation evidence; Superpowers `test-driven-development` owns the implementation. Do not implement before the Human Gate.
