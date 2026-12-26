"""RepoDoctor command-line interface."""

from enum import Enum
from pathlib import Path
from typing import Optional

import typer
from rich.console import Console

from repodoctor import __version__
from repodoctor.scanner import find_repository
from repodoctor.checks import run_checks
from repodoctor.reporters import (
    generate_json,
    generate_markdown,
    render_terminal,
)


app = typer.Typer(
    help="Analyze and improve repository health.",
    no_args_is_help=True,
)

console = Console()
error_console = Console(stderr=True)


class OutputFormat(str, Enum):
    terminal = "terminal"
    json = "json"
    markdown = "markdown"


@app.callback()
def main() -> None:
    """RepoDoctor command-line interface."""


@app.command()
def version() -> None:
    """Display the installed RepoDoctor version."""

    console.print(f"RepoDoctor v{__version__}")


@app.command()
def scan(
    path: str = typer.Argument("."),
    output_format: OutputFormat = typer.Option(
        OutputFormat.terminal,
        "--format",
        "-f",
        help="Choose the report format.",
    ),
    output: Optional[Path] = typer.Option(
        None,
        "--output",
        "-o",
        help="Save the report to a file.",
    ),
) -> None:
    """Scan a Git repository for health issues."""

    try:
        repository = find_repository(path)
        results = run_checks(repository)

        if output_format == OutputFormat.terminal:
            if output is not None:
                raise ValueError(
                    "File export requires JSON or Markdown format."
                )

            render_terminal(repository, results, console)
            return

        if output_format == OutputFormat.json:
            report = generate_json(repository, results)
        else:
            report = generate_markdown(repository, results)

        if output is not None:
            with output.open("x", encoding="utf-8") as file:
                file.write(report)

            console.print(
                f"Report saved to: {output}",
                style="green",
                markup=False,
            )
        else:
            typer.echo(report)

    except (ValueError, OSError) as error:
        error_console.print(
            f"Error: {error}",
            style="red",
            markup=False,
        )

        raise typer.Exit(code=1)


if __name__ == "__main__":
    app()