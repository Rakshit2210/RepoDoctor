# Changelog

All notable changes to RepoDoctor will be documented
in this file.

## [0.2.0] - Unreleased

### Added

- Minimum health score enforcement using --min-score.
- Repository-specific configuration using .repodoctor.toml.
- Customizable scoring weights.
- Configuration validation.
- CI/CD integration through exit codes.
- Automated tests for threshold enforcement and configuration.

### Fixed

- Incorrect Python packaging metadata placement.
- Pytest configuration warnings.

### Improved

- Python 3.10 compatibility using tomli.
- Error handling for invalid scoring configurations.

## [0.1.0] - 2026-12-26
### Added

- Initial command-line interface using Typer.
- Git repository discovery and validation.
- Seven repository health checks.
- Weighted repository health scoring.
- Descriptive health grades.
- Actionable improvement suggestions.
- Rich terminal reports.
- JSON and Markdown report exports.
- Automated tests using Pytest.
- Cross-platform GitHub Actions workflow.
- MIT License and contribution guidelines.