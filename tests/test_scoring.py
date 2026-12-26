"""Tests for repository health scoring."""

import pytest

from repodoctor.checks import CheckResult
from repodoctor.scoring import calculate_score, get_grade


def test_perfect_score():
    results = [
        CheckResult("README", True, 50, ""),
        CheckResult("License", True, 50, ""),
    ]

    assert calculate_score(results) == 100


def test_zero_score():
    results = [
        CheckResult("README", False, 50, ""),
        CheckResult("License", False, 50, ""),
    ]

    assert calculate_score(results) == 0


def test_partial_score():
    results = [
        CheckResult("README", True, 70, ""),
        CheckResult("License", False, 30, ""),
    ]

    assert calculate_score(results) == 70


def test_empty_results():
    assert calculate_score([]) == 0


@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "Excellent"),
        (90, "Excellent"),
        (89, "Good"),
        (75, "Good"),
        (74, "Fair"),
        (50, "Fair"),
        (49, "Needs Improvement"),
        (0, "Needs Improvement"),
    ],
)
def test_grades(score, expected):
    assert get_grade(score) == expected