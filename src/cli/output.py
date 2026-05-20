"""Output helpers for CLI stdout/stderr separation.

All CLI output should go through these helpers so that:
- Data meant for consumption (JSON, lists, etc.) goes to stdout
- Error messages, warnings, and diagnostics go to stderr
- Shell pipelines never accidentally consume error text as data
"""

import sys


def stdout(*args, **kwargs) -> None:
    """Write output to stdout. Use for data, results, and command output."""
    print(*args, file=sys.stdout, **kwargs)


def stderr(*args, **kwargs) -> None:
    """Write output to stderr. Use for errors, warnings, and diagnostics."""
    print(*args, file=sys.stderr, **kwargs)


def fail(message: str, exit_code: int = 1) -> None:
    """Print an error message to stderr and exit with the given code."""
    stderr(f"error: {message}")
    sys.exit(exit_code)
