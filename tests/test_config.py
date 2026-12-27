"""Tests for repository configuration."""

import pytest

from repodoctor.config import DEFAULT_WEIGHTS, load_weights
from repodoctor.checks import run_checks


def test_default_weights(tmp_path):
    assert load_weights(tmp_path) == DEFAULT_WEIGHTS


def test_custom_weights(tmp_path):
    config = tmp_path / ".repodoctor.toml"

    config.write_text(
        "[weights]\nreadme = 10\nlicense = 30\n",
        encoding="utf-8",
    )

    weights = load_weights(tmp_path)

    assert weights["readme"] == 10
    assert weights["license"] == 30
    assert sum(weights.values()) == 100


def test_invalid_total(tmp_path):
    config = tmp_path / ".repodoctor.toml"

    config.write_text(
        "[weights]\nreadme = 50\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="total 100"):
        load_weights(tmp_path)


def test_unknown_check(tmp_path):
    config = tmp_path / ".repodoctor.toml"

    config.write_text(
        "[weights]\nunknown = 20\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="Unknown health check"):
        load_weights(tmp_path)


@pytest.mark.parametrize(
    "value",
    ["-10", "101", "true", "2.5", '"20"'],
)
def test_invalid_weight(tmp_path, value):
    config = tmp_path / ".repodoctor.toml"

    config.write_text(
        f"[weights]\nreadme = {value}\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="Invalid weight"):
        load_weights(tmp_path)


def test_custom_weights_applied_to_checks(tmp_path):
    config = tmp_path / ".repodoctor.toml"

    config.write_text(
        "[weights]\nreadme = 10\nlicense = 30\n",
        encoding="utf-8",
    )

    results = {
        result.name: result
        for result in run_checks(tmp_path)
    }

    assert results["README"].weight == 10
    assert results["License"].weight == 30