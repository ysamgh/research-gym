# Reproducibility and Provenance

## Purpose

A benchmark score is useful only when its origin can be inspected and the experiment can be repeated under a sufficiently similar environment.

## Required run identity

Each experiment record should identify:
- a unique experiment ID;
- benchmark, task, and schema versions;
- source commit and candidate patch digest;
- dependency/environment identity;
- dataset and split identifiers;
- random seed;
- runner and evaluator versions.

## Required execution metadata

Capture the exact command, working directory policy, timestamps, exit code, wall-clock duration, configured limits, and observed resource usage where available.

## Artifact integrity

Hash all result artifacts and store the hashes with the experiment record. Do not overwrite previous run artifacts. A report must reference the exact run ID and artifact digest from which its metrics were computed.

## Repeatability versus reproducibility

- **Repeatability:** rerunning the same setup in the same environment yields consistent results.
- **Reproducibility:** another environment or operator can recreate the result using the documented code, data, and protocol.

The project should state which level has been demonstrated. It must not imply bitwise determinism when hardware or numerical libraries make that unrealistic.

## Failure preservation

Failed, invalid, timed-out, and inconclusive experiments are part of the evidence. Keep their metadata and failure reasons so aggregate results do not suffer from survivorship bias.
