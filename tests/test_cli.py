"""Tests for the RepoDoctor CLI."""

import json
import subprocess

from typer.testing import CliRunner

from repodoctor import __version__
from repodoctor.cli import app


runner = CliRunner()


def test_help():
    result = runner.invoke(app, ["--help"])

    assert result.exit_code == 0
    assert "scan" in result.output


def test_version():
    result = runner.invoke(app, ["version"])

    assert result.exit_code == 0
    assert __version__ in result.output


def test_invalid_path(tmp_path):
    result = runner.invoke(
        app,
        ["scan", str(tmp_path / "missing")],
    )

    assert result.exit_code == 1


def test_scan_repository(tmp_path):
    subprocess.run(
        ["git", "init", str(tmp_path)],
        capture_output=True,
        check=True,
    )

    result = runner.invoke(
        app,
        ["scan", str(tmp_path)],
    )

    assert result.exit_code == 0
    assert "Health Score" in result.output


def test_json_export(tmp_path):
    subprocess.run(
        ["git", "init", str(tmp_path)],
        capture_output=True,
        check=True,
    )

    output = tmp_path / "report.json"

    result = runner.invoke(
        app,
        [
            "scan",
            str(tmp_path),
            "--format",
            "json",
            "--output",
            str(output),
        ],
    )

    assert result.exit_code == 0
    assert output.exists()

    report = json.loads(
        output.read_text(encoding="utf-8")
    )

    assert "score" in report


def test_invalid_format():
    result = runner.invoke(
        app,
        ["scan", ".", "--format", "pdf"],
    )

    assert result.exit_code != 0


def test_min_score_pass(tmp_path):
    subprocess.run(
        ["git", "init", str(tmp_path)],
        capture_output=True,
        check=True,
    )

    result = runner.invoke(
        app,
        ["scan", str(tmp_path), "--min-score", "0"],
    )

    assert result.exit_code == 0


def test_min_score_fail(tmp_path):
    subprocess.run(
        ["git", "init", str(tmp_path)],
        capture_output=True,
        check=True,
    )

    result = runner.invoke(
        app,
        ["scan", str(tmp_path), "--min-score", "80"],
    )

    assert result.exit_code == 2
    assert "below the required minimum" in result.stderr


def test_min_score_invalid():
    result = runner.invoke(
        app,
        ["scan", ".", "--min-score", "101"],
    )

    assert result.exit_code == 2


def test_min_score_json(tmp_path):
    subprocess.run(
        ["git", "init", str(tmp_path)],
        capture_output=True,
        check=True,
    )

    result = runner.invoke(
        app,
        [
            "scan",
            str(tmp_path),
            "--format", "json",
            "--min-score", "80",
        ],
    )

    assert result.exit_code == 2

    report = json.loads(result.stdout)

    assert report["score"] == 0
    assert "below the required minimum" in result.stderr