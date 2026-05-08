from pathlib import Path

from pydantic import ValidationError
from pydantic_settings import BaseSettings, SettingsConfigDict

from aisd.evals.result import EvalError


class EvalSettings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="AISD_")

    max_cost_usd: float = 5.0
    runs: int = 1
    judge_model: str = "haiku"
    model: str | None = None
    history_path: Path = Path("evals/history.jsonl")

    def history_file(self, root: Path) -> Path:
        return root / self.history_path


def load_settings() -> EvalSettings:
    try:
        return EvalSettings()
    except ValidationError as exc:
        problems = "; ".join(
            f"AISD_{str(error['loc'][0]).upper()}: {error['msg']}" for error in exc.errors()
        )
        raise EvalError(f"invalid eval settings: {problems}") from exc
