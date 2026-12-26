"""Git repository discovery and validation."""

import subprocess
from pathlib import Path


def find_repository(path: str) -> Path:
    """Find the root directory of a Git repository."""

    directory = Path(path).expanduser().resolve()

    if not directory.is_dir():
        raise ValueError(f"Invalid directory: {directory}")

    try:
        result = subprocess.run(
            ["git", "-C", str(directory),
             "rev-parse", "--show-toplevel"],
            capture_output=True,
            text=True,
            check=True,
        )

    except FileNotFoundError:
        raise ValueError("Git is not installed.") from None

    except subprocess.CalledProcessError:
        raise ValueError(
            f"Not a Git repository: {directory}"
        ) from None

    return Path(result.stdout.strip())
