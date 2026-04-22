import math
from pathlib import Path

from aisd.finding import Finding
from aisd.repo import CONFIG_PATH, RepoError, config
from aisd.skills import SkillError, read_skill, skill_paths

CHECK_ID = "context-budget"
LISTED_KEYS = ("name", "description", "when_to_use")


def budget(root: Path) -> int:
    value = config(root).get("context_budget_tokens")
    if not isinstance(value, int):
        raise RepoError("[tool.aisd] context_budget_tokens must be an integer")
    return value


def listed_characters(path: Path) -> int:
    skill = read_skill(path)
    try:
        metadata = skill.metadata()
    except SkillError:
        return len(skill.frontmatter or "")  # skill-frontmatter reports it; count it all meanwhile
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
