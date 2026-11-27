# Roadmap

This roadmap is milestone-based. A milestone is complete only when its acceptance criteria are demonstrated by tests or inspectable artifacts.

## M0 — Project specification
- [x] Define project scope and research question.
- [x] Establish evaluation-first principles.
- [ ] Freeze the first benchmark task specification.
- [ ] Review threat model and data boundaries.

**Exit criteria:** task contract, metric definition, baseline protocol, and threat model are reviewed and versioned.

## M1 — Minimal benchmark
- [ ] Select a small, permissively licensed dataset.
- [ ] Implement deterministic preprocessing and fixed train/validation/test splits.
- [ ] Implement a simple, documented baseline.
- [ ] Add evaluator tests using known predictions.
- [ ] Record dataset and benchmark versions.

**Exit criteria:** baseline metrics can be reproduced from a clean environment.

## M2 — Experiment contracts and runner
- [ ] Validate task, candidate, budget, and result documents against schemas.
- [ ] Implement a local runner for trusted examples only.
- [ ] Capture command, exit status, wall time, seed, revision, and artifact hashes.
- [ ] Enforce iteration and time budgets.
- [ ] Preserve failed and invalid runs.

**Exit criteria:** two independent runs produce comparable records and the evaluator rejects malformed outputs.

## M3 — Agent adapter
- [ ] Define a provider-neutral adapter protocol.
- [ ] Accept proposed patches and experiment metadata.
- [ ] Keep agent credentials and evaluator internals outside the candidate workspace.
- [ ] Add a mock agent for integration tests.

**Exit criteria:** a mock agent completes one end-to-end benchmark cycle without direct evaluator access.

## M4 — Verification and reporting
- [ ] Recompute metrics from candidate artifacts.
- [ ] Compare candidate and baseline under the same protocol.
- [ ] Add uncertainty estimates and repeated-seed support.
- [ ] Generate a machine-readable result and human-readable report.

**Exit criteria:** every reported claim links to an independently computed metric and provenance record.

## M5 — Sandboxed execution
- [ ] Choose an isolation backend.
- [ ] Restrict filesystem, network, process, and resource access.
- [ ] Add adversarial tests for escape attempts and resource exhaustion.
- [ ] Document residual risks.

**Exit criteria:** no untrusted agent-generated code runs on the host by default.

## Deferred
GPU orchestration, distributed execution, multi-agent collaboration, paper drafting, public leaderboard, and web dashboard. These require evidence that the core benchmark is reliable first.
