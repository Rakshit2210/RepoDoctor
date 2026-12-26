"""Tests for repository discovery."""

import subprocess

import pytest

from repodoctor.scanner import find_repository


def test_valid_repository(tmp_path):
    subprocess.run(
        ["git", "init", str(tmp_path)],
        capture_output=True,
        check=True,
    )

    assert find_repository(str(tmp_path)) == tmp_path.resolve()


def test_invalid_directory(tmp_path):
    missing = tmp_path / "nonexistent"

    with pytest.raises(ValueError, match="Invalid directory"):
        find_repository(str(missing))


def test_non_git_directory(tmp_path):
    with pytest.raises(ValueError, match="Not a Git repository"):
        find_repository(str(tmp_path))


def test_repository_subdirectory(tmp_path):
    subprocess.run(
        ["git", "init", str(tmp_path)],
        capture_output=True,
        check=True,
    )

    subdirectory = tmp_path / "src"
    subdirectory.mkdir()

    assert find_repository(str(subdirectory)) == tmp_path.resolve()