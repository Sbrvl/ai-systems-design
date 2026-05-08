from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

from pydantic import BaseModel, ValidationError

from aisd.evals.result import EvalError, EvalResult
from aisd.evals.scores import SkillScore


@dataclass(frozen=True)
class RunInfo:
    sha: str
    model: str | None
    judge_model: str
    tags: tuple[str, ...]
    case_filter: str | None
    ablation: str
    runs: int


class HistoryRow(BaseModel):
    date: str
    sha: str
    claude_version: str
    skill: str
    cases: int
    pass_rate: float
    cost_usd: float
    model: str | None
    judge_model: str
    tags: list[str]
    case_filter: str | None = None
    ablation: str
    runs: int

    def selection(self) -> str:
        """Which cases ran: the tags (or all), plus the --case glob if one narrowed the run."""
        tags = ", ".join(self.tags) or "all"
        return f"{tags}, case {self.case_filter}" if self.case_filter else tags

    def series(self) -> tuple[str, str, int, str, str, str]:
        """Rows with the same series key ran the same cases the same way and can be compared."""
        return (
            self.skill,
            self.ablation,
            self.runs,
            self.selection(),
            self.model or "",
            self.judge_model,
        )


def history_rows(result: EvalResult, scores: list[SkillScore], info: RunInfo) -> list[HistoryRow]:
    return [
        HistoryRow(
            date=result.started_at.date().isoformat(),
            sha=info.sha,
            claude_version=result.claude_version,
            skill=score.skill,
            cases=score.cases,
            pass_rate=round(score.pass_rate, 3),
            cost_usd=round(score.cost_usd, 4),
            model=info.model,
            judge_model=info.judge_model,
            tags=list(info.tags),
            case_filter=info.case_filter,
            ablation=info.ablation,
            runs=info.runs,
        )
        for score in scores
    ]


def append_history(path: Path, rows: Iterable[HistoryRow]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a") as history:
        history.writelines(f"{row.model_dump_json()}\n" for row in rows)


def read_history(path: Path) -> list[HistoryRow]:
    try:
        lines = path.read_text().splitlines()
    except FileNotFoundError:
        return []
    except OSError as exc:
        raise EvalError(f"cannot read {path}: {exc}") from exc
    try:
        return [HistoryRow.model_validate_json(line) for line in lines if line.strip()]
    except ValidationError as exc:
        raise EvalError(f"{path} has a row that is not a history record: {exc}") from exc
