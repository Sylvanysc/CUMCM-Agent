---
name: numerical-validation
description: Validate the mathematical and numerical correctness of an implemented CUMCM model after software TDD and before experiments or paper claims.
metadata:
  category: Validation
  status: Alpha
  version: 0.1.0
  workflow-stage: Numerical Validation
---

# Numerical Validation

This Skill owns modeling-specific correctness; ordinary software TDD belongs to Superpowers `test-driven-development`.

Choose every applicable check and explain omissions:

- known solution or analytically tractable special case;
- hand-checkable small instance;
- brute-force oracle on a small search space;
- comparison with a trusted library or maintained reference implementation;
- mathematical invariants and constraint satisfaction;
- boundary and degenerate cases;
- NaN/Inf handling and numerical stability;
- convergence or stopping behavior;
- random-seed stability and repeated-run variation;
- reproducibility from recorded data, dependencies, parameters, and seeds.

Define tolerances and acceptance criteria before interpreting the result. Store commands, configurations, observed values, warnings, and pass/fail/unresolved findings under `results/`.

## Validation Gate

Emit a validation report with pass, fail, and unresolved items. A failed required check blocks downstream work: use Superpowers `systematic-debugging` to find the root cause, repair through `test-driven-development`, and rerun validation. Never hide numerical warnings or convert an unresolved result into a pass.
