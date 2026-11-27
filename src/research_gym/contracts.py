"""Validation helpers for versioned JSON contracts."""

from __future__ import annotations

import json
from pathlib import Path


def validate_bundled_schemas() -> None:
    """Parse bundled schema files and verify their JSON syntax.

    Full instance validation will be added with the first benchmark task.
    """
    schema_dir = Path(__file__).resolve().parents[2] / "schemas"
    if not schema_dir.is_dir():
        raise FileNotFoundError(f"Schema directory not found: {schema_dir}")

    schema_files = sorted(schema_dir.glob("*.schema.json"))
    if not schema_files:
        raise FileNotFoundError(f"No JSON schemas found in {schema_dir}")

    for schema_file in schema_files:
        with schema_file.open(encoding="utf-8") as stream:
            schema = json.load(stream)
        if not isinstance(schema, dict) or schema.get("type") != "object":
            raise ValueError(f"Expected an object schema: {schema_file}")
