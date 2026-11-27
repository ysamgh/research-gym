from research_gym.contracts import validate_bundled_schemas


def test_bundled_schemas_are_valid_json() -> None:
    validate_bundled_schemas()
