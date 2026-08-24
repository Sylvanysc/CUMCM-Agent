# CUMCM Workflow

Version: `0.1.0`

The workflow keeps case-specific artifacts under `projects/<case-id>`, uses current online evidence instead of a static algorithm catalog, and pauses only for the model/algorithm Human Gate or a material ambiguity.

```mermaid
flowchart TD
    A[Problem input] --> B[problem-analysis]
    B --> C[model-research-selection<br/>candidates + online research + comparison]
    C --> D{{HUMAN GATE<br/>explicit model and algorithm selection}}
    D -->|selected| E[implementation-research<br/>verify current official implementation]
    E --> F[Superpowers<br/>test-driven-development]
    F --> G{numerical-validation}
    G -->|FAIL| H[Superpowers<br/>systematic-debugging]
    H --> I[Repair through TDD]
    I --> G
    G -->|PASS| J[experiment-analysis]
    J --> K[Superpowers<br/>verification-before-completion]
    K --> L[paper-engineering]
    L --> M[Superpowers<br/>verification-before-completion]
    M --> N([Done])

    classDef human fill:#ffe6a7,stroke:#9c6500,stroke-width:3px;
    class D human;
```

## Operating rules

1. Run `problem-analysis`, then `model-research-selection` without requiring the user to prompt every transition.
2. Current APIs, versions, implementations, repositories, and performance claims must be researched online from authoritative sources.
3. At the Human Gate, present the comparison and stop. Never infer the final model or algorithm.
4. After selection, verify the implementation, use Superpowers for software TDD, and keep CUMCM-specific mathematical/numerical checks in `numerical-validation`.
5. Validation failure invokes systematic debugging and returns to implementation; it is never converted into a pass by explanation alone.
6. Verify fresh evidence before experiment/paper completion claims.

If Superpowers is not installed, report the missing dependency and do not silently maintain a parallel software-engineering workflow.
