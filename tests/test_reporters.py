"""Tests for report generation."""

import json

from repodoctor.checks import CheckResult
from repodoctor.reporters import (
    generate_json,
    generate_markdown,
)


def test_json_report(tmp_path):
    results = [
        CheckResult(
            "README",
            True,
            100,
            "Add a README.",
        )
    ]

    report = json.loads(
        generate_json(tmp_path, results)
    )

    assert report["score"] == 100
    assert report["grade"] == "Excellent"
    assert report["checks"][0]["passed"] is True
    assert report["suggestions"] == []


def test_json_suggestions(tmp_path):
    results = [
        CheckResult(
            "License",
            False,
            100,
            "Add a license.",
        )
    ]

    report = json.loads(
        generate_json(tmp_path, results)
    )

    assert report["score"] == 0
    assert "Add a license." in report["suggestions"]


def test_markdown_report(tmp_path):
    results = [
        CheckResult("README", True, 100, "")
    ]

    report = generate_markdown(tmp_path, results)

    assert "# RepoDoctor Health Report" in report
    assert "100/100" in report
    assert "| README | PASS | 100/100 |" in report