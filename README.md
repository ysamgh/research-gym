# Research Gym

**An open-source benchmark and execution framework for evaluating autonomous AI research agents.**

Research Gym studies a concrete question:

> Can an AI agent produce experimentally supported, independently verifiable improvements to a machine-learning system under fixed compute, data, and time budgets?

It is not another paper-writing agent. The project focuses on the infrastructure needed to run controlled experiments, preserve provenance, and verify claims.

## Project status

**Stage:** Specification and repository bootstrap  
**Current release:** Pre-alpha (no benchmark results yet)

The repository is being built incrementally. Until a task, evaluator, and baseline are implemented and tested, Research Gym makes no claims about agent research capability.

## Design principles

1. **Evaluation before autonomy.** Define what counts as a valid improvement before connecting sophisticated agents.
2. **Independent verification.** The agent proposes changes; trusted evaluation code computes the result.
3. **Reproducibility by default.** Record source revision, environment, configuration, seeds, artifacts, metrics, and resource usage.
4. **Budget-bounded experiments.** Every run has explicit time, compute, and iteration limits.
5. **No hidden benchmark access.** Agent-facing interfaces must not expose private evaluation data or mutate scoring logic.
6. **Small, inspectable components.** Prefer explicit Python interfaces and static schemas over configuration-driven control flow.

## Initial MVP

The first milestone is a small, CPU-friendly supervised-learning task with:

- a fixed dataset split and a documented baseline;
- a task specification and strict experiment contract;
- a runner that executes candidate experiments in a constrained workspace;
- an evaluator that independently computes metrics;
- an append-only experiment record with provenance;
- a report that distinguishes measured results from agent-authored claims.

GPU execution, multi-agent orchestration, paper generation, and a web dashboard are explicitly out of scope for the first milestone.

## Planned architecture

```text
Research Task
    |
    v
Agent Adapter ---> Candidate Patch
    |                    |
    v                    v
Task Contract       Isolated Runner
                         |
                         v
                  Candidate Artifacts
                         |
                         v
                 Independent Evaluator
                         |
                         v
                Provenance + Result Store
                         |
                         v
                  Research Report
```

See [docs/architecture.md](docs/architecture.md), [docs/methodology.md](docs/methodology.md), and [ROADMAP.md](ROADMAP.md).

## Repository layout

```text
.
├── docs/                 # project specification and threat model
├── schemas/              # versioned JSON data contracts
├── src/research_gym/     # Python package
├── tests/                # contract and unit tests
├── examples/             # minimal task and result examples
└── .github/workflows/    # continuous integration
```

## Development

Requirements: Python 3.11 or newer.

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
python -m pip install -e ".[dev]"
pytest
```

The initial scaffold is intentionally small. The runner will not execute arbitrary agent-generated code until an explicit sandbox and threat model are implemented.

## Research integrity

- A successful process exit is not evidence of a scientific improvement.
- Results must be compared against a fixed baseline using the same data split and resource budget.
- The evaluator must be independent of the candidate implementation.
- Failed, invalid, and inconclusive runs must remain visible in the experiment history.
- Benchmark changes require versioning; scores from different benchmark versions must not be silently compared.

## License

MIT. See [LICENSE](LICENSE).
