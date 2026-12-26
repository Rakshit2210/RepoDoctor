# Contributing to RepoDoctor

Thank you for your interest in contributing to RepoDoctor.

## Ways to contribute

- Report bugs
- Suggest new health checks
- Improve documentation
- Write automated tests
- Improve existing functionality

## Development setup

Fork and clone the repository.

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment and install dependencies:

```bash
python -m pip install -e ".[dev]"
```

## Development workflow

1. Create a new branch.
2. Make focused changes.
3. Add or update relevant tests.
4. Run the complete test suite.
5. Commit your changes.
6. Submit a pull request.

## Code quality

- Follow PEP 8 conventions.
- Use descriptive variable and function names.
- Include type hints where appropriate.
- Write docstrings for public functions.
- Keep modules focused on their responsibilities.
- Avoid unnecessary dependencies.

## Testing

```bash
python -m pytest -v
```

All relevant tests should pass before submitting
a pull request.

## Reporting bugs

Include:

- Python version
- Operating system
- RepoDoctor version
- Steps to reproduce
- Expected behavior
- Actual behavior

Do not include private repository data or credentials.

## License

By contributing, you agree that your contributions
will be distributed under the project's MIT License.