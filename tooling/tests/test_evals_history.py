import json
from dataclasses import replace
from pathlib import Path

import pytest
from evals_factory import case, result

from aisd.evals.history import RunInfo, append_history, history_rows, read_history
from aisd.evals.result import EvalError, parse_result
from aisd.evals.scores import score_skills
from aisd.evals.tables import render_trend

INFO = RunInfo(
    sha="abc1234",
    model=None,
    judge_model="haiku",
    tags=("smoke",),
    case_filter=None,
    ablation="none",
    runs=1,
)


def test_append_is_one_row_per_skill_and_keeps_old_rows(tmp_path: Path) -> None:
    path = tmp_path / "evals" / "history.jsonl"
    document = parse_result(
        json.dumps(result(case("a--x", [1.0]), case("a--y", [0.0]), case("b--x", [1.0])))
    )
    rows = history_rows(document, score_skills(document), INFO)
    append_history(path, rows)
    append_history(path, rows)
    lines = path.read_text().splitlines()
    assert len(lines) == 4
    first = json.loads(lines[0])
    assert first == {
        "date": "2026-12-19",
        "sha": "abc1234",
        "claude_version": "2.1.353",
        "skill": "a",
        "cases": 2,
        "pass_rate": 0.5,
        "cost_usd": 0.2,
        "model": None,
        "judge_model": "haiku",
        "tags": ["smoke"],
        "case_filter": None,
        "ablation": "none",
        "runs": 1,
    }
    assert [row.skill for row in read_history(path)] == ["a", "b", "a", "b"]


def test_trend_shows_latest_row_and_last_five_rates(tmp_path: Path) -> None:
    path = tmp_path / "history.jsonl"
    for score in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6):
        document = parse_result(json.dumps(result(case("ask-the-board--q", [score]))))
        append_history(path, history_rows(document, score_skills(document), INFO))
    table = render_trend(read_history(path))
    assert "| ask-the-board | smoke | none | 1 | default / haiku | 0.60 |" in table
    assert "0.20 → 0.30 → 0.40 → 0.50 → 0.60" in table
    assert "0.10" not in table


def test_trend_compares_only_like_with_like(tmp_path: Path) -> None:
    path = tmp_path / "history.jsonl"
    runs = [
        (INFO, 0.5),
        (replace(INFO, ablation="with-without"), 0.9),
        (INFO, 0.7),
        (replace(INFO, model="sonnet"), 0.4),
    ]
    for info, score in runs:
        document = parse_result(json.dumps(result(case("ask-the-board--q", [score]))))
        append_history(path, history_rows(document, score_skills(document), info))
    lines = render_trend(read_history(path)).splitlines()
    assert any("| none |" in line and line.endswith("| 0.50 → 0.70 |") for line in lines)
    assert any("| with-without |" in line and line.endswith("| 0.90 |") for line in lines)
    assert any("| sonnet / haiku |" in line and line.endswith("| 0.40 |") for line in lines)


def test_case_filtered_run_is_its_own_series(tmp_path: Path) -> None:
    path = tmp_path / "history.jsonl"
    diagnostic = replace(INFO, case_filter="ask-the-board--q*")
    for info, score in ((INFO, 0.5), (diagnostic, 0.1)):
        document = parse_result(json.dumps(result(case("ask-the-board--q", [score]))))
        append_history(path, history_rows(document, score_skills(document), info))
    lines = render_trend(read_history(path)).splitlines()
    assert any("| smoke | none |" in line and line.endswith("| 0.50 |") for line in lines)
    assert any(
        "| smoke, case ask-the-board--q* | none |" in line and line.endswith("| 0.10 |")
        for line in lines
    )


def test_empty_history_says_so() -> None:
    assert "No eval history" in render_trend([])


def test_corrupt_history_row_is_named(tmp_path: Path) -> None:
    path = tmp_path / "history.jsonl"
    path.write_text('{"skill": "a"}\n')
    with pytest.raises(EvalError, match="not a history record"):
        read_history(path)


def test_missing_history_is_empty(tmp_path: Path) -> None:
    assert read_history(tmp_path / "absent.jsonl") == []
