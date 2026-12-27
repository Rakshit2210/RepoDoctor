[![PyPI](https://img.shields.io/pypi/v/repodoctor04)](https://pypi.org/project/repodoctor04/)

# RepoDoctor

![Tests](https://github.com/Rakshit2210/RepoDoctor/actions/workflows/tests.yml/badge.svg)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![License](https://img.shields.io/github/license/Rakshit2210/RepoDoctor)
![GitHub stars](https://img.shields.io/github/stars/Rakshit2210/RepoDoctor)
![GitHub issues](https://img.shields.io/github/issues/Rakshit2210/RepoDoctor)

An open-source command-line tool that analyzes Git
repositories, identifies missing development essentials,
and provides actionable improvement suggestions.

## Why RepoDoctor?

Maintaining a repository involves more than writing code.
Documentation, licensing, automated tests, and continuous
integration are important parts of a maintainable project.

RepoDoctor helps developers identify missing repository
essentials through a simple, transparent health assessment.

## Features

- Local Git repository discovery
- Seven repository health checks
- Weighted health scoring from 0 to 100
- Actionable improvement suggestions
- Rich terminal reports
- JSON and Markdown exports
- Read-only repository analysis

## Requirements

- Python 3.10 or newer
- Git installed and available in PATH
## Installation

```bash
pip install repodoctor04
```

## Quick Start

```bash
repodoctor scan .
```

## Installation from source

Clone this repository, open its directory, and run:

```bash
python -m pip install .
```

## Usage

Scan the current repository:

```bash
repodoctor scan .
```

Scan another repository:

```bash
repodoctor scan /path/to/repository
```

Display available commands:

```bash
repodoctor --help
```

Display the installed version:

```bash
repodoctor version
```

## Report exports

Generate a JSON report:

```bash
repodoctor scan . --format json
```

Save a JSON report:

```bash
repodoctor scan . --format json --output report.json
```

Save a Markdown report:

```bash
repodoctor scan . --format markdown --output report.md
```

Existing report files are not overwritten.

## Health scoring

| Health Check | Weight |
|---|---:|
| README | 20 |
| License | 20 |
| Automated tests | 20 |
| CI/CD | 15 |
| Documentation | 10 |
| Contributing guidelines | 10 |
| Gitignore | 5 |
| Total | 100 |

See [Scoring methodology](docs/scoring.md) for details.

## Architecture

- `cli.py`: Command-line interface
- `scanner.py`: Git repository discovery
- `checks.py`: Repository health checks
- `scoring.py`: Health score calculation
- `reporters.py`: Terminal, JSON and Markdown reports

## Development

Install development dependencies:

```bash
python -m pip install -e ".[dev]"
```

Run the test suite:

```bash
python -m pytest -v
```

## Limitations

RepoDoctor uses filesystem-based heuristics.

It detects repository essentials but does not guarantee
documentation quality, test correctness, CI success,
software security, or license validity.

Its health score is a project-specific indicator,
not an industry certification.

## Roadmap

- Configurable health check weights
- Additional language-specific checks
- Monorepo support
- Improved test detection
- Plugin architecture
- CI integration with configurable score thresholds

## Contributing

Contributions, bug reports and feature suggestions
are welcome.

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

Distributed under the [MIT License](LICENSE).

## Minimum Health Score

Enforce repository health standards in CI/CD pipelines:

```bash
repodoctor scan . --min-score 80
```

## Custom Scoring

Create a `.repodoctor.toml` file in your repository root:

```toml
[weights]
readme = 15
license = 15
tests = 30
ci = 25
documentation = 5
contributing = 5
gitignore = 5
```

All weights must total 100.