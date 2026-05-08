from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, ValidationError
from pydantic.alias_generators import to_camel


class EvalError(Exception):
    """An eval run could not start, finish or be read."""


class EvalModel(BaseModel):
    # Unknown fields are ignored: the harness adds fields without bumping schemaVersion.
    model_config = ConfigDict(alias_generator=to_camel, frozen=True)


class GraderResult(EvalModel):
    name: str
    passed: bool
    explanation: str = ""


class Run(EvalModel):
    score: float
    graders: list[GraderResult]
    cost_usd: float = 0.0
    error: str | None = None


class Arms(EvalModel):
    with_: list[Run] = Field(alias="with")
    without: list[Run] = []


class CaseAggregates(EvalModel):
    score: float


class Case(EvalModel):
    name: str
    arms: Arms
    aggregates: CaseAggregates

    @property
    def skill(self) -> str:
        """Cases are named <skill>--<what>."""
        return self.name.split("--", 1)[0]


class EvalResult(EvalModel):
    schema_version: Literal[1]
    claude_version: str
    started_at: datetime
    cost_usd: float = 0.0
    partial: bool
    partial_reason: str | None = None
    cases: list[Case]


def parse_result(text: str) -> EvalResult:
    try:
        return EvalResult.model_validate_json(text)
    except ValidationError as exc:
        problems = "; ".join(
            f"{'.'.join(str(part) for part in error['loc']) or 'document'}: {error['msg']}"
            for error in exc.errors()
        )
        raise EvalError(f"claude plugin eval output changed: {problems}") from exc
