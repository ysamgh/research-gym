# Contributing

Contributions should improve benchmark validity, reproducibility, security, or usability without weakening the project's trust boundaries.

## Before opening a pull request
- Read [AGENTS.md](AGENTS.md), [architecture](docs/architecture.md), [methodology](docs/methodology.md), and [threat model](docs/threat-model.md).
- Open an issue for substantial scope changes.
- Keep pull requests focused and explain the research or engineering rationale.

## Development setup

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
ruff check .
pytest
```

## Pull request checklist
- [ ] Scope is aligned with the current roadmap.
- [ ] Public interfaces and schemas are documented.
- [ ] Tests cover expected behavior and relevant failure modes.
- [ ] No secrets, private datasets, or generated artifacts are committed.
- [ ] Reproducibility and security implications are explained.
- [ ] Claims are supported by test output or experiment records.

## Scientific claims
Do not report an improvement without the benchmark version, baseline, evaluation protocol, run count, and independently computed metrics. Clearly label preliminary or inconclusive findings.
