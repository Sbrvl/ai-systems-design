import math
import tomllib
from pathlib import Path

from aisd.finding import Finding
from aisd.repo import RepoError
from aisd.skills import SkillError, read_skill, skill_paths

CHECK_ID = "context-budget"
CONFIG_PATH = Path("tooling/pyproject.toml")
LISTED_KEYS = ("name", "description", "when_to_use")


def budget(root: Path) -> int:
    try:
        with (root / CONFIG_PATH).open("rb") as config:
            value = tomllib.load(config)["tool"]["aisd"]["context_budget_tokens"]
    except (OSError, tomllib.TOMLDecodeError, KeyError) as exc:
        raise RepoError(f"cannot read [tool.aisd] context_budget_tokens: {exc}") from exc
    if not isinstance(value, int):
        raise RepoError("[tool.aisd] context_budget_tokens must be an integer")
    return value


def listed_characters(path: Path) -> int:
    try:
        metadata = read_skill(path).metadata()
    except SkillError:
        return 0  # skill-frontmatter reports this skill
    return sum(len(str(metadata.get(key) or "")) for key in LISTED_KEYS)


def check(root: Path) -> list[Finding]:
    limit = budget(root)
    tokens = math.ceil(sum(listed_characters(path) for path in skill_paths(root)) / 4)
    if tokens <= limit:
        return []
    message = (
        f"always-loaded skill listing is about {tokens} tokens (estimate: characters / 4), "
        f"over the budget of {limit}"
    )
    return [Finding(CHECK_ID, CONFIG_PATH.as_posix(), 1, message)]
