"""Repository-specific configuration."""

from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:
    import tomli as tomllib


DEFAULT_WEIGHTS = {
    "readme": 20,
    "license": 20,
    "tests": 20,
    "ci": 15,
    "documentation": 10,
    "contributing": 10,
    "gitignore": 5,
}


def load_weights(repository: Path) -> dict[str, int]:
    """Load and validate repository scoring weights."""

    weights = DEFAULT_WEIGHTS.copy()
    config_path = repository / ".repodoctor.toml"

    if not config_path.exists():
        return weights

    with config_path.open("rb") as file:
        config = tomllib.load(file)

    custom_weights = config.get("weights", {})

    if not isinstance(custom_weights, dict):
        raise ValueError("Weights must be a TOML table.")

    for name, value in custom_weights.items():

        if name not in DEFAULT_WEIGHTS:
            raise ValueError(f"Unknown health check: {name}")

        if type(value) is not int or not 0 <= value <= 100:
            raise ValueError(
                f"Invalid weight for {name}: {value}"
            )

        weights[name] = value

    if sum(weights.values()) != 100:
        raise ValueError("Scoring weights must total 100.")

    return weights