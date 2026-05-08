import json
from pathlib import Path

import pytest
from conftest import RepoFactory
from evals_factory import case, result

from aisd.evals.result import parse_result
from aisd.evals.scores import DEFAULT_THRESHOLD, below_threshold, load_thresholds, score_skills
from aisd.repo import RepoError


def parsed(*cases: dict[str, object]) -> str:
    return json.dumps(result(*cases))


def test_cases_group_by_skill_prefix() -> None:
    document = parse_result(
        parsed(
            case("job-post--fires", [1.0]),
            case("job-post--no-fire", [0.5]),
            case("ask-the-board--quality", [1.0]),
        )
    )
    scores = {score.skill: score for score in score_skills(document)}
    assert list(scores) == ["ask-the-board", "job-post"]
    assert scores["job-post"].cases == 2
    assert scores["job-post"].pass_rate == pytest.approx(0.75)
    assert scores["job-post"].cost_usd == pytest.approx(0.2)


def test_cost_counts_both_arms() -> None:
    document = parse_result(parsed(case("novel-idea--quality", [1.0, 0.5], [0.5, 0.0])))
    [score] = score_skills(document)
    assert score.pass_rate == pytest.approx(0.75)
    assert score.cost_usd == pytest.approx(0.4)


def test_thresholds_default_and_override(make_repo: RepoFactory) -> None:
    root = make_repo({"tooling/pyproject.toml": "[tool.aisd.thresholds]\njob-post = 0.9\n"})
    thresholds = load_thresholds(root)
    document = parse_result(parsed(case("job-post--a", [0.8]), case("log-system--a", [0.7])))
    below = below_threshold(score_skills(document), thresholds)
    assert [score.skill for score in below] == ["job-post"]
    assert thresholds.get("log-system", DEFAULT_THRESHOLD) == 0.67


def test_threshold_outside_zero_to_one_is_rejected(make_repo: RepoFactory) -> None:
    root = make_repo({"tooling/pyproject.toml": "[tool.aisd.thresholds]\nx = 2\n"})
    with pytest.raises(RepoError, match="thresholds"):
        load_thresholds(root)


def test_missing_table_means_defaults(tmp_path: Path) -> None:
    (tmp_path / "tooling").mkdir()
    (tmp_path / "tooling/pyproject.toml").write_text("[tool.aisd]\n")
    assert load_thresholds(tmp_path) == {}
