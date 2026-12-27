"""Repository health checks."""

from dataclasses import dataclass
from pathlib import Path

from repodoctor.config import load_weights


@dataclass(frozen=True)
class CheckResult:
    """Result of an individual health check."""

    name: str
    passed: bool
    weight: int
    suggestion: str


def run_checks(repository: Path) -> list[CheckResult]:
    """Run all repository health checks."""

    weights = load_weights(repository)

    files = {
        item.name.lower()
        for item in repository.iterdir()
        if item.is_file()
    }

    directories = {
        item.name.lower()
        for item in repository.iterdir()
        if item.is_dir()
    }

    has_tests = any(
        file.is_file()
        and file.suffix.lower() in {
            ".py", ".js", ".ts", ".jsx", ".tsx",
            ".java", ".go", ".rs", ".cpp", ".cs",
            ".rb", ".php",
        }
        for directory in repository.iterdir()
        if directory.is_dir()
        and directory.name.lower() in {
            "tests", "test", "__tests__", "spec"
        }
        for file in directory.rglob("*")
    )

    workflows = repository / ".github" / "workflows"

    has_workflows = workflows.is_dir() and any(
        file.is_file()
        and file.suffix.lower() in {".yml", ".yaml"}
        for file in workflows.iterdir()
    )

    return [
        CheckResult(
            name="README",
            passed=bool(
                files & {
                    "readme.md", "readme.rst",
                    "readme.txt", "readme"
                }
            ),
            weight=weights["readme"],
            suggestion="Add a README explaining the project and its usage.",
        ),
        CheckResult(
            name="License",
            passed=bool(
                files & {
                    "license", "license.md",
                    "license.txt", "copying"
                }
            ),
            weight=weights["license"],
            suggestion="Add an appropriate open-source license.",
        ),
        CheckResult(
            name="Automated tests",
            passed=has_tests,
            weight=weights["tests"],
            suggestion="Add automated tests to verify project functionality.",
        ),
        CheckResult(
            name="CI/CD",
            passed=has_workflows or bool(
                files & {
                    ".gitlab-ci.yml",
                    "jenkinsfile",
                    "azure-pipelines.yml",
                    ".travis.yml",
                }
            ),
            weight=weights["ci"],
            suggestion="Configure CI to automatically build and test the project.",
        ),
        CheckResult(
            name="Documentation",
            passed=bool(
                directories & {"docs", "documentation"}
            ),
            weight=weights["documentation"],
            suggestion="Add a docs directory with detailed documentation.",
        ),
        CheckResult(
            name="Contributing guidelines",
            passed=bool(
                files & {
                    "contributing.md",
                    "contributing.rst",
                    "contributing"
                }
            ),
            weight=weights["contributing"],
            suggestion="Add CONTRIBUTING.md to guide new contributors.",
        ),
        CheckResult(
            name="Gitignore",
            passed=".gitignore" in files,
            weight=weights["gitignore"],
            suggestion="Add a .gitignore file to exclude unnecessary files.",
        ),
    ]