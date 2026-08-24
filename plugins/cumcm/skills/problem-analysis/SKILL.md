---
name: problem-analysis
description: Analyze a CUMCM problem into its objectives, data, constraints, structures, mechanisms, assumptions, and material ambiguities before model research.
metadata:
  category: Problem
  status: Alpha
  version: 0.1.0
  workflow-stage: Problem Analysis
---

# Problem Analysis

Read the problem and attachments in the active case. Separate supplied facts, derived facts, assumptions, and unresolved interpretations.

Produce a concise Markdown or simple YAML artifact covering:

- known conditions, unknown quantities, objectives, subproblems, and required deliverables;
- variables, data sources and fields, units, constraints, and missing data;
- relevant time, spatial, or network structure;
- plausible mathematical, physical, statistical, and causal relationships;
- scales, invariants, initial conditions, boundary conditions, and uncertainty sources where relevant;
- material ambiguities and how each interpretation could change the task.

Check units and scales when meaningful. Keep competing mechanisms visible and state falsifiable implications where possible. Stop for clarification only when an ambiguity would materially change the candidate models; otherwise record a labeled working assumption.

Do not select a model or algorithm.
