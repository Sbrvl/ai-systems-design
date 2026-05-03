import re
from pathlib import Path
from typing import Literal, Self

from pydantic import BaseModel, ConfigDict, Field, ValidationError, field_validator, model_validator

from aisd.finding import Finding
from aisd.repo import relative
from aisd.skills import SkillError, read_skill, skill_paths

CHECK_ID = "skill-frontmatter"
LISTING_LIMIT = 1536
# Keys Claude Code documents for SKILL.md besides name, description and when_to_use.
OPTIONAL_KEYS = frozenset(
    {
        "argument-hint", "arguments", "disable-model-invocation", "user-invocable",
        "allowed-tools", "disallowed-tools", "model", "effort", "context", "agent",
        "background", "hooks", "paths", "shell", "license", "compatibility", "metadata",
    }
)  # fmt: skip
TAG = re.compile(r"</?[A-Za-z][^>]*>")


class SkillFrontmatter(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    name: str = Field(min_length=1, max_length=64, pattern=r"^[a-z0-9]+(-[a-z0-9]+)*$")
    description: str = Field(min_length=1, max_length=1024)
    when_to_use: str | None = None
    # The other keys Claude Code documents for SKILL.md, typed as its docs give them.
    argument_hint: str | None = Field(None, alias="argument-hint")
    arguments: str | list[str] | None = None
    disable_model_invocation: bool | None = Field(None, alias="disable-model-invocation")
    user_invocable: bool | None = Field(None, alias="user-invocable")
    allowed_tools: str | list[str] | None = Field(None, alias="allowed-tools")
    disallowed_tools: str | list[str] | None = Field(None, alias="disallowed-tools")
    model: str | None = None
    effort: Literal["low", "medium", "high", "xhigh", "max"] | None = None
    context: Literal["fork"] | None = None
    agent: str | None = None
    background: bool | None = None
    hooks: dict[str, object] | None = None
    paths: str | list[str] | None = None
    shell: Literal["bash", "powershell"] | None = None
    license: str | None = None
    compatibility: str | None = Field(None, max_length=500)
    metadata: dict[str, object] | None = None

    @field_validator("name")
    @classmethod
    def reserved_words(cls, name: str) -> str:
        if "claude" in name or "anthropic" in name:
            raise ValueError("must not contain 'claude' or 'anthropic'")
        return name

    @field_validator("description")
    @classmethod
    def no_tags(cls, description: str) -> str:
        if TAG.search(description):
            raise ValueError("must not contain XML or HTML tags")
        return description

    @model_validator(mode="after")
    def listing_length(self) -> Self:
        total = len(self.description) + len(self.when_to_use or "")
        if total > LISTING_LIMIT:
            raise ValueError(
                f"description and when_to_use together are {total} characters; "
                f"the limit is {LISTING_LIMIT}"
            )
        return self


def key_line(frontmatter: str, key: object) -> int:
    """Line of a top-level key in the file; frontmatter starts on line 2."""
    for index, line in enumerate(frontmatter.splitlines()):
        if line.startswith(f"{key}:"):
            return index + 2
    return 1


def check_skill(root: Path, path: Path) -> list[Finding]:
    skill = read_skill(path)
    where = relative(root, path)
    try:
        model = SkillFrontmatter.model_validate(skill.metadata())
    except SkillError as exc:
        return [Finding(CHECK_ID, where, 1, str(exc))]
    except ValidationError as exc:
        return [
            Finding(
                CHECK_ID,
                where,
                key_line(skill.frontmatter or "", error["loc"][0] if error["loc"] else ""),
                f"{'.'.join(map(str, error['loc'])) or 'frontmatter'}: "
                f"{error['msg'].removeprefix('Value error, ')}",
            )
            for error in exc.errors()
        ]
    if model.name != path.parent.name:
        message = f"name '{model.name}' does not match its directory '{path.parent.name}'"
        return [Finding(CHECK_ID, where, key_line(skill.frontmatter or "", "name"), message)]
    return []


def check(root: Path) -> list[Finding]:
    return [finding for path in skill_paths(root) for finding in check_skill(root, path)]
