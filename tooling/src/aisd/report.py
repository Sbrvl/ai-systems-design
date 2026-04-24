import sys
from collections.abc import Sequence

from aisd.finding import Finding


def findings(found: Sequence[Finding], check_count: int) -> None:
    for finding in sorted(found):
        sys.stdout.write(f"{finding}\n")
    if found:
        failed = len({finding.check for finding in found})
        sys.stdout.write(
            f"aisd validate: {len(found)} problems from {failed} of {check_count} checks\n"
        )
    else:
        sys.stdout.write(f"aisd validate: all {check_count} checks passed\n")


def info(message: str) -> None:
    sys.stdout.write(f"aisd: {message}\n")


def error(message: str) -> None:
    sys.stderr.write(f"aisd: error: {message}\n")
