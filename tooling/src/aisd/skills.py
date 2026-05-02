import re
from dataclasses import dataclass
from pathlib import Path

import yaml

from aisd.repo import read_text

FRONTMATTER = re.compile(r"\A---\n(?P<yaml>.*?)^---[ \t]*$\n?", re.DOTALL | re.MULTILINE)


class SkillError(Exception):
    """A SKILL.md whose frontmatter cannot be read."""


@dataclass(frozen=True)
class Skill:
    path: Path
    frontmatter: str | None
    body: str
    body_line: int

    def metadata(self) -> dict[str, object]:
        if self.frontmatter is None:
            raise SkillError("SKILL.md must start with YAML frontmatter")
        try:
            loaded = yaml.safe_load(self.frontmatter)
        except yaml.YAMLError as exc:
            raise SkillError(
                f"frontmatter is not valid YAML: {' '.join(str(exc).split())}"
            ) from exc
        if not isinstance(loaded, dict):
            raise SkillError("frontmatter must be a YAML mapping")
        return {str(key): value for key, value in loaded.items()}


def skill_paths(root: Path) -> list[Path]:
    return sorted(root.glob("plugins/*/skills/*/SKILL.md"))


def read_skill(path: Path) -> Skill:
    text = read_text(path)
    match = FRONTMATTER.match(text)
    if match is None:
        return Skill(path, None, text, 1)
    return Skill(path, match["yaml"], text[match.end() :], match[0].count("\n") + 1)
