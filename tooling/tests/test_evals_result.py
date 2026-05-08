import json

import pytest
from evals_factory import FIXTURE, sample

from aisd.evals.result import EvalError, parse_result


def test_parses_the_recorded_sample() -> None:
    parsed = parse_result(FIXTURE.read_text())
    assert parsed.claude_version == "2.1.353"
    assert parsed.partial is False
    assert parsed.started_at.date().isoformat() == "2026-12-19"
    [only] = parsed.cases
    assert only.name == "board-fires"
    assert only.aggregates.score == 1
    [run] = only.arms.with_
    assert run.graders[0].passed
    assert only.arms.without == []


def test_schema_version_change_fails_loudly() -> None:
    document = sample() | {"schemaVersion": 2}
    with pytest.raises(EvalError, match=r"claude plugin eval output changed: .*schemaVersion"):
        parse_result(json.dumps(document))


def test_missing_field_is_named() -> None:
    document = sample()
    del document["cases"][0]["aggregates"]
    with pytest.raises(EvalError, match=r"output changed: .*cases\.0\.aggregates"):
        parse_result(json.dumps(document))


def test_unreadable_json_fails_loudly() -> None:
    with pytest.raises(EvalError, match="output changed"):
        parse_result("{not json")


def test_optional_run_fields_default() -> None:
    document = sample()
    run = document["cases"][0]["arms"]["with"][0]
    del run["error"], run["costUsd"]
    [parsed_run] = parse_result(json.dumps(document)).cases[0].arms.with_
    assert parsed_run.error is None
    assert parsed_run.cost_usd == 0.0
