"""Tests for repository health checks."""

from repodoctor.checks import run_checks


def get_result(repository, name):
    return next(
        result
        for result in run_checks(repository)
        if result.name == name
    )


def test_readme_detected(tmp_path):
    (tmp_path / "README.md").write_text(
        "# Example Project",
        encoding="utf-8",
    )

    assert get_result(tmp_path, "README").passed


def test_missing_readme(tmp_path):
    assert not get_result(tmp_path, "README").passed


def test_license_detected(tmp_path):
    (tmp_path / "LICENSE").touch()

    assert get_result(tmp_path, "License").passed


def test_empty_tests_directory(tmp_path):
    (tmp_path / "tests").mkdir()

    assert not get_result(tmp_path, "Automated tests").passed


def test_automated_tests_detected(tmp_path):
    tests = tmp_path / "tests"
    tests.mkdir()

    (tests / "test_example.py").write_text(
        "def test_example():\n    assert True\n",
        encoding="utf-8",
    )

    assert get_result(tmp_path, "Automated tests").passed


def test_ci_detected(tmp_path):
    workflows = tmp_path / ".github" / "workflows"
    workflows.mkdir(parents=True)

    (workflows / "ci.yml").touch()

    assert get_result(tmp_path, "CI/CD").passed


def test_gitignore_detected(tmp_path):
    (tmp_path / ".gitignore").touch()

    assert get_result(tmp_path, "Gitignore").passed


def test_total_weight(tmp_path):
    results = run_checks(tmp_path)

    assert sum(result.weight for result in results) == 100