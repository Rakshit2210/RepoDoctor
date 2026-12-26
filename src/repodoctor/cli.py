"""RepoDoctor command-line interface."""

import typer
from rich.console import Console
from rich.table import Table

from repodoctor import __version__
from repodoctor.scanner import find_repository
from repodoctor.checks import run_checks
from repodoctor.scoring import calculate_score, get_grade


app = typer.Typer(
    help="Analyze and improve repository health.",
    no_args_is_help=True,
)

console = Console()
error_console = Console(stderr=True)


@app.callback()
def main() -> None:
    """RepoDoctor command-line interface."""


@app.command()
def scan(path: str = typer.Argument(".")) -> None:
    """Scan a repository for health issues."""

    try:
        repository = find_repository(path)
        results = run_checks(repository)

    except (ValueError, OSError) as error:
        error_console.print(
            f"Error: {error}",
            style="red",
            markup=False,
        )
        raise typer.Exit(code=1)

    score = calculate_score(results)
    grade = get_grade(score)

    console.print(
        f"\n[bold cyan]RepoDoctor v{__version__}[/bold cyan]"
    )

    console.print(f"Repository: {repository}", markup=False)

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

    console.print(f"\n[bold]Health Score: {score}/100[/bold]")
    console.print(f"Grade: {grade}")

    failed_checks = [
        result for result in results if not result.passed
    ]

    if failed_checks:
        console.print("\n[bold yellow]Improvement Suggestions[/bold yellow]")

        for result in failed_checks:
            console.print(f"  - {result.suggestion}")

    else:
        console.print("\n[green]All health checks passed![/green]")


if __name__ == "__main__":
    app()