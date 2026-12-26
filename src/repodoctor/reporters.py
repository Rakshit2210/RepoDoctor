"""Repository health report generators."""

import json
from dataclasses import asdict
from pathlib import Path

from rich.console import Console
from rich.table import Table

from repodoctor import __version__
from repodoctor.checks import CheckResult
from repodoctor.scoring import calculate_score, get_grade


def generate_json(
    repository: Path,
    results: list[CheckResult],
) -> str:
    """Generate a JSON health report."""

    score = calculate_score(results)

    report = {
        "version": __version__,
        "repository": str(repository),
        "score": score,
        "grade": get_grade(score),
        "checks": [
            asdict(result) for result in results
        ],
        "suggestions": [
            result.suggestion
            for result in results
            if not result.passed
        ],
    }

    return json.dumps(report, indent=4)


def generate_markdown(
    repository: Path,
    results: list[CheckResult],
) -> str:
    """Generate a Markdown health report."""

    score = calculate_score(results)

    lines = [
        "# RepoDoctor Health Report",
        "",
        f"Repository: {repository.name}",
        "",
        f"**Health Score:** {score}/100",
        f"**Grade:** {get_grade(score)}",
        "",
        "## Health Checks",
        "",
        "| Check | Status | Points |",
        "|---|---|---|",
    ]

    for result in results:
        status = "PASS" if result.passed else "FAIL"
        points = result.weight if result.passed else 0

        lines.append(
            f"| {result.name} | {status} | "
            f"{points}/{result.weight} |"
        )

    lines.extend(["", "## Improvement Suggestions", ""])

    failed = [
        result for result in results
        if not result.passed
    ]

    if failed:
        for result in failed:
            lines.append(f"- {result.suggestion}")
    else:
        lines.append("All health checks passed!")

    return "\n".join(lines) + "\n"


def render_terminal(
    repository: Path,
    results: list[CheckResult],
    console: Console,
) -> None:
    """Display a formatted terminal health report."""

    score = calculate_score(results)

    console.print(
        f"\n[bold cyan]RepoDoctor v{__version__}[/bold cyan]"
    )

    console.print(
        f"Repository: {repository}",
        markup=False,
    )

    table = Table(title="Repository Health Report")

    table.add_column("Health Check")
    table.add_column("Status")
    table.add_column("Points", justify="right")

    for result in results:
        status = (
            "[green]PASS[/green]"
            if result.passed
            else "[red]FAIL[/red]"
        )

        points = result.weight if result.passed else 0

        table.add_row(
            result.name,
            status,
            f"{points}/{result.weight}",
        )

    console.print(table)

    console.print(
        f"\n[bold]Health Score: {score}/100[/bold]"
    )

    console.print(f"Grade: {get_grade(score)}")

    failed = [
        result for result in results
        if not result.passed
    ]

    if failed:
        console.print(
            "\n[bold yellow]Improvement Suggestions[/bold yellow]"
        )

        for result in failed:
            console.print(f"  - {result.suggestion}")
    else:
        console.print("\n[green]All health checks passed![/green]")