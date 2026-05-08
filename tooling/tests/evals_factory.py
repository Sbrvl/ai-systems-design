import copy
import json
from pathlib import Path
from typing import Any

FIXTURE = Path(__file__).parent / "fixtures" / "eval-result.json"

type Json = dict[str, Any]


def sample() -> Json:
    loaded: Json = json.loads(FIXTURE.read_text())
    return loaded


def run(score: float, failed: tuple[str, ...] = (), cost: float = 0.1) -> Json:
    graders = [{"name": "rubric", "passed": True, "weight": 1, "explanation": "ok"}]
    graders += [
        {"name": name, "passed": False, "weight": 1, "explanation": "no"} for name in failed
    ]
    return {
        "score": score,
        "passed": True,
        "costUsd": cost,
        "judgeCostUsd": 0.01,
        "error": None,
        "graders": graders,
    }


def case(name: str, with_scores: list[float], without_scores: list[float] | None = None) -> Json:
    entry: Json = copy.deepcopy(sample()["cases"][0])
    entry["name"] = name
    entry["arms"] = {"with": [run(score) for score in with_scores]}
    if without_scores is not None:
        entry["arms"]["without"] = [run(score) for score in without_scores]
    entry["aggregates"] = {"score": sum(with_scores) / len(with_scores), "passRate": 1}
    return entry


def result(*cases: Json, partial: bool = False) -> Json:
    document = sample()
    document["cases"] = list(cases)
    document["partial"] = partial
    return document
