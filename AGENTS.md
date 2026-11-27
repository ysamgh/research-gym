# Agent Instructions

These instructions apply to automated coding agents and human contributors.

## Project objective
Build a reproducible benchmark and controlled execution framework for evaluating autonomous AI research agents. Do not turn this repository into a generic paper-writing agent.

## Non-negotiable principles
- Preserve the separation between agent proposals, candidate execution, and trusted evaluation.
- Treat all agent-generated code, commands, and task-derived text as untrusted.
- Never execute untrusted candidate code on the host.
- Never expose hidden test labels, evaluator internals, credentials, or host secrets to candidates.
- Record failed and invalid experiments; do not silently discard them.
- Do not claim scientific improvement from a successful process exit or an agent-authored metric.
- Keep configuration declarative and schemas versioned.

## Engineering rules
- Python 3.11+.
- Type hints for public functions.
- Small modules with explicit responsibilities.
- Add tests for behavior and failure cases.
- Keep dependencies minimal.
- Do not add orchestration frameworks, databases, GPU dependencies, or web UI before the local benchmark milestone is complete.
- Avoid broad refactors unrelated to the current milestone.

## Change protocol
1. Read the relevant architecture and methodology documents.
2. State the intended behavior and trust boundary.
3. Implement the smallest vertical slice.
4. Add tests, including negative cases.
5. Update docs and schemas when contracts change.
6. Report what was tested and what remains unverified.

## Security stop condition
If a task requires running untrusted code without an approved sandbox, stop and propose a safe design instead.
