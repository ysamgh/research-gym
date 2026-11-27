# Architecture

## Goal

Research Gym is a benchmark and controlled execution framework for autonomous machine-learning research agents. It separates proposal generation from experiment execution and scientific evaluation.

## Trust boundaries

| Component | Trust level | Responsibility |
|---|---|---|
| Task specification | Trusted, versioned | Defines allowed objective, data, metrics, and budgets |
| Agent adapter | Untrusted input boundary | Receives task context and returns a candidate proposal |
| Candidate workspace | Untrusted | Contains agent-proposed code and configuration |
| Runner | Trusted control plane | Executes an approved candidate under a bounded policy |
| Evaluator | Trusted | Recomputes metrics independently |
| Provenance store | Trusted | Records immutable run metadata and artifact hashes |
| Reporter | Trusted presentation layer | Renders verified records without inventing evidence |

## Execution flow

1. Load a versioned task contract.
2. Validate the agent proposal and candidate patch.
3. Create a fresh run workspace.
4. Apply explicit resource and execution limits.
5. Execute the candidate using the configured runner.
6. Collect outputs and compute cryptographic hashes.
7. Run the independent evaluator against the collected artifacts.
8. Persist status, metrics, provenance, and failure details.
9. Render a report from the stored record.

## Package boundaries

- `core`: domain models and shared types.
- `contracts`: schema loading and validation.
- `agents`: provider-neutral agent protocol and adapters.
- `runner`: orchestration and execution policy.
- `evaluation`: independent metric computation.
- `provenance`: run metadata and artifact identity.
- `reporting`: deterministic report rendering.

The first implementation should keep these boundaries lightweight. Do not introduce distributed services or a plugin framework before a working local benchmark exists.

## Data flow

Agent output is treated as untrusted data. It may propose a patch, command, or configuration, but it cannot redefine the task objective, metric implementation, dataset split, resource limits, or evaluator.

The evaluator must consume candidate artifacts through a narrow interface and recompute metrics. It must not trust metric values supplied by the agent.

## Reproducibility record

At minimum, each run should capture:
- benchmark and task version;
- source commit and patch digest;
- environment and dependency lock identity;
- dataset identifier and split version;
- random seed;
- command and exit status;
- start/end timestamps and wall time;
- resource budget and observed usage where available;
- artifact hashes;
- evaluator version and independently computed metrics.

## Architectural constraints

- Python owns orchestration and domain logic.
- JSON Schema defines static, versioned interchange contracts.
- Configuration remains declarative; no embedded branching or loops in YAML/JSON.
- The runner must fail closed when required limits or paths are missing.
- No arbitrary agent code execution on the host until sandboxing is implemented and reviewed.
