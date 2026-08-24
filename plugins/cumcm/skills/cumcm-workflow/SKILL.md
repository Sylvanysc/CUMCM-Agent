---
name: cumcm-workflow
description: Run an isolated CUMCM case from problem intake through research, the required human selection, implementation, validation, experiments, and paper delivery.
metadata:
  category: Workflow
  status: Alpha
  version: 0.1.0
  workflow-stage: End-to-end orchestration
---

# CUMCM Workflow

Use this as the main entry point when the user supplies a mathematical modeling problem or asks to continue an existing CUMCM case.

## Run the case

1. Confirm or create the active case under `projects/<case-id>`; keep every artifact inside it.
2. Use `problem-analysis` and save the concise analysis under `problem/`.
3. Use `model-research-selection` to generate practical candidates, search current evidence, and prepare the comparison.
4. Stop at the Human Gate. Do not infer a final model or algorithm choice.
5. After the user records a choice, use `implementation-research`.
6. Use Superpowers `test-driven-development` for software implementation.
7. Use `numerical-validation`. On failure, use Superpowers `systematic-debugging`, repair through test-driven development, and validate again.
8. Use `experiment-analysis`, then Superpowers `verification-before-completion`.
9. Use `paper-engineering`, then run `verification-before-completion` again before claiming the case is done.

## Supporting capabilities

- Research: Codex Web Search, plus `paper-lookup` where scholarly literature is useful.
- Implementation research: `source-driven-development` for mutable library and API facts.
- Paper: `citation-management` for reference accuracy and `scientific-writing` for scientific argumentation and presentation.

Use online research whenever technical facts may have changed. Continue autonomously between stages except at the Human Gate or when a materially ambiguous choice requires the user.

If Superpowers is unavailable, report the missing dependency instead of silently replacing its engineering rules.
