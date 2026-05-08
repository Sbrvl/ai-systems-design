import tomllib
from collections.abc import Iterable
from dataclasses import dataclass
from itertools import groupby
from pathlib import Path
from statistics import fmean

from aisd.evals.result import Case, EvalResult
from aisd.repo import RepoError

CONFIG_PATH = Path("tooling/pyproject.toml")
DEFAULT_THRESHOLD = 0.67


@dataclass(frozen=True)
class SkillScore:
    """Mean with-plugin case score over one skill's cases.

    No baseline delta: in the no-plugin arm trigger cases pass or fail by construction, so a
    per-skill delta would mix that with real quality differences.
    """

    skill: str
    cases: int
    pass_rate: float
    cost_usd: float


def cost(cases: Iterable[Case]) -> float:
    # A run's costUsd already includes its judge calls (judgeCostUsd is the judge's share).
    return sum(run.cost_usd for case in cases for run in (*case.arms.with_, *case.arms.without))


def score_skills(result: EvalResult) -> list[SkillScore]:
    ordered = sorted(result.cases, key=lambda case: case.skill)
    scores = []
    for skill, grouped in groupby(ordered, key=lambda case: case.skill):
        cases = list(grouped)
        scores.append(
            SkillScore(
                skill=skill,
                cases=len(cases),
                pass_rate=fmean(case.aggregates.score for case in cases),
                cost_usd=cost(cases),
            )
        )
    return scores


def load_thresholds(root: Path) -> dict[str, float]:
    """Per-skill overrides from [tool.aisd.thresholds]; unlisted skills use DEFAULT_THRESHOLD."""
    try:
        with (root / CONFIG_PATH).open("rb") as config:
            table = tomllib.load(config).get("tool", {}).get("aisd", {}).get("thresholds", {})
    except (OSError, tomllib.TOMLDecodeError) as exc:
        raise RepoError(f"cannot read {CONFIG_PATH}: {exc}") from exc
    for skill, value in table.items():
        if not isinstance(value, int | float) or not 0 <= value <= 1:
            raise RepoError(f"[tool.aisd.thresholds] {skill} must be a number from 0 to 1")
    return {skill: float(value) for skill, value in table.items()}


def below_threshold(scores: list[SkillScore], thresholds: dict[str, float]) -> list[SkillScore]:
    return [s for s in scores if s.pass_rate < thresholds.get(s.skill, DEFAULT_THRESHOLD)]
