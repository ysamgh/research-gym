# Research Methodology

## What counts as a research result?

A candidate is not a research contribution merely because it runs, changes code, or improves one observed metric once.

A result is eligible for a positive claim only when:
1. The task and evaluation protocol were fixed before the run.
2. The candidate was evaluated on the prescribed split.
3. The evaluator independently recomputed the metric.
4. The baseline was evaluated under the same protocol.
5. Resource budgets and failed runs were recorded.
6. The result is reproducible within a documented tolerance.

## Experimental controls

- Keep benchmark version, dataset version, split, preprocessing, and metric implementation fixed during a comparison.
- Use identical resource budgets for baseline and candidate.
- Record all random seeds.
- Use repeated runs when stochasticity can materially affect conclusions.
- Separate validation data used during iteration from held-out test data.
- Do not expose hidden test labels or evaluator implementation to agents.

## Metrics

The first task should use one primary metric and a small number of secondary diagnostics. Metric choice must follow the task, not whichever metric makes the candidate look best.

Reports should include:
- baseline score;
- candidate score;
- absolute and relative change where meaningful;
- run count and variability;
- compute and wall-clock cost;
- validity status and evaluator version.

## Statistical caution

A single run is weak evidence when training or evaluation is stochastic. Avoid claims of statistical significance without an appropriate test, sufficient repeated observations, and stated assumptions.

## Outcome states

- `valid_improvement`: independently verified improvement under the declared protocol.
- `no_improvement`: valid run without improvement.
- `invalid`: protocol, artifact, or evaluator requirements were violated.
- `failed`: execution did not complete.
- `inconclusive`: evidence is insufficient to support a directional claim.

Invalid, failed, and inconclusive runs remain part of the experiment history.
