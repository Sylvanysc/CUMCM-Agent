# CUMCM Agent

CUMCM Agent is a lightweight Codex plugin and workflow for the China Undergraduate Mathematical Contest in Modeling. It combines seven modeling-specific Skills with Codex online research and focused third-party engineering, literature, citation, and scientific-writing Skills.

It is deliberately not an agent framework or an algorithm encyclopedia. For each problem it reasons about candidate model families, searches current authoritative sources, compares practical options, pauses for a human decision, and then supports implementation, validation, experiments, and paper delivery.

## Requirements

- Codex with web access for current algorithm, paper, library, API, and repository research.
- Python 3.10+ to run the two local helper scripts and architecture tests.
- The **Superpowers** plugin from the official Codex Plugin Marketplace.
- The four user-level research and writing Skills listed below.

### Install Superpowers

The temporary source tree under `~/.codex/.tmp/plugins` is not an installation.

In the Codex app:

1. Open **Plugins** in the sidebar.
2. Find **Superpowers** in **Developer Tools**.
3. Select **+ / Install Plugin**.
4. Start a new task and confirm that `test-driven-development`, `systematic-debugging`, and `verification-before-completion` are available.

CUMCM currently relies only on those three Superpowers Skills. Record the actual installed version shown by Codex; do not infer it from a temporary marketplace checkout.

### External capabilities

Engineering:

- Superpowers `test-driven-development`
- Superpowers `systematic-debugging`
- Superpowers `verification-before-completion`

Research and implementation:

- `source-driven-development` from `addyosmani/agent-skills`
- `paper-lookup` from `K-Dense-AI/scientific-agent-skills`

Writing:

- `citation-management` from `K-Dense-AI/scientific-agent-skills`
- `scientific-writing` from `K-Dense-AI/scientific-agent-skills`

These third-party Skills are installed in the user's Codex Skills directory and are not copied into this repository. Algorithms, software libraries, APIs, and other mutable facts are researched online when needed rather than stored in a static local knowledge base.

## CUMCM Skills

| Skill | Purpose |
| --- | --- |
| `cumcm-workflow` | Main entry point and end-to-end orchestration |
| `problem-analysis` | Conditions, objectives, data, structures, mechanisms, and ambiguities |
| `model-research-selection` | Candidate models, online algorithm research, comparison, and Human Gate |
| `implementation-research` | Current official implementation, API, version, dependencies, and license |
| `numerical-validation` | Mathematical and numerical correctness |
| `experiment-analysis` | Baselines, sensitivity, robustness, ablation, error, and uncertainty |
| `paper-engineering` | Evidence-backed paper structure and cross-artifact consistency |

The generated registry with versions and stages is in [docs/SKILLS.md](docs/SKILLS.md).

## Workflow

```text
Problem
  -> problem-analysis
  -> model-research-selection + Web Search + bounded paper-lookup
  -> HUMAN GATE
  -> implementation-research + source-driven-development
  -> Superpowers TDD
  -> numerical-validation
       FAIL -> systematic-debugging -> repair -> validate again
       PASS
  -> experiment-analysis
  -> verification-before-completion
  -> paper-engineering + citation-management + scientific-writing
  -> verification-before-completion
  -> Done
```

See [workflow/WORKFLOW.md](workflow/WORKFLOW.md) for the Mermaid diagram and operating rules.

## Create and start a case

```powershell
python plugins/cumcm/scripts/create-case.py 2024-a --title "2024 A Problem"
```

Then place the prompt and attachments under `projects/2024-a/problem/` and ask Codex:

> Use CUMCM Workflow on case 2024-a. Analyze the current problem and continue through model research until the Human Gate.

The agent should complete problem analysis, candidate generation, current online research, and comparison without requiring a prompt at every stage. It must stop before formal implementation and ask you to select the model and algorithm or request deeper investigation.

Each case contains only:

```text
STATUS.yaml
problem/
research/
code/
results/
paper/
```

## Research policy

Mutable technical facts must be verified online. Prefer:

1. official documentation;
2. original papers;
3. recent high-quality reviews;
4. official repositories;
5. actively maintained mainstream implementations;
6. recent benchmark or comparison studies.

Record dates, versions, maintenance status, licenses, and the exact claims supported. Do not rely on remembered current APIs, stale tutorials, or a local static algorithm database.

## Development

Rebuild the Skill registry:

```powershell
python plugins/cumcm/scripts/build-skill-index.py
```

Run the architecture tests:

```powershell
python -m unittest discover -s tests -v
```

Historical audits are kept under `docs/archive/`; they describe earlier states and are not current usage documentation.
