from collections.abc import Callable
from pathlib import Path

from aisd.checks import addons, context_budget, frontmatter, links, privacy, size
from aisd.finding import Finding

type Check = Callable[[Path], list[Finding]]

CHECKS: tuple[Check, ...] = (
    frontmatter.check,
    size.check,
    links.check,
    privacy.check,
    addons.check,
    context_budget.check,
)
