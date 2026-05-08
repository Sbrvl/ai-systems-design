import asyncio
import json
import subprocess
from collections.abc import Callable
from pathlib import Path

import pytest
from conftest import RepoFactory
from evals_factory import case, result

from aisd.cli import main
from aisd.evals import commands
from aisd.repo import RepoError, head_sha

type FakeExec = Callable[..., object]
type Call = tuple[tuple[str, ...], dict[str, object]]

PYPROJECT = "[tool.aisd]\ncontext_budget_tokens = 2000\n[tool.aisd.thresholds]\nstrict = 0.9\n"


class FakeProcess:
    def __init__(self, exit_code: int, stderr: asyncio.StreamReader) -> None:
        self.exit_code = exit_code
        self.stderr = stderr

    async def wait(self) -> int:
        return self.exit_code


@pytest.fixture
def repo(make_repo: RepoFactory, monkeypatch: pytest.MonkeyPatch) -> Path:
    monkeypatch.setattr(commands, "head_sha", lambda root: "abc1234")
    return make_repo({"tooling/pyproject.toml": PYPROJECT})


def fake_claude(
    document: dict[str, object] | None, exit_code: int = 0
) -> tuple[FakeExec, list[Call]]:
    calls: list[Call] = []

    async def create(*argv: str, **kwargs: object) -> FakeProcess:
        calls.append((argv, kwargs))
        if document is not None:
            Path(argv[argv.index("--json") + 1]).write_text(json.dumps(document))
        reader = asyncio.StreamReader()
        reader.feed_data(b"case a--x: 1.00\n")
        reader.feed_eof()
        return FakeProcess(exit_code, reader)

    return create, calls


def refuse_shell(*args: object, **kwargs: object) -> None:
    raise AssertionError("the runner must not use a shell")


def install(monkeypatch: pytest.MonkeyPatch, create: FakeExec) -> None:
    monkeypatch.setattr(asyncio, "create_subprocess_exec", create)
    monkeypatch.setattr(asyncio, "create_subprocess_shell", refuse_shell)
    for name in (
        "AISD_MODEL",
        "AISD_RUNS",
        "AISD_MAX_COST_USD",
        "AISD_JUDGE_MODEL",
        "AISD_HISTORY_PATH",
    ):
        monkeypatch.delenv(name, raising=False)


def test_run_assembles_the_command_without_a_shell(
    repo: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    create, calls = fake_claude(result(case("loose--a", [1.0])))
    install(monkeypatch, create)
    monkeypatch.setenv("AISD_MODEL", "sonnet")
    monkeypatch.setenv("AISD_MAX_COST_USD", "2")
    args = [
        "evals",
        "run",
        "--root",
        str(repo),
        "--tag",
        "smoke",
        "--case",
        "loose-*",
        "--ablation",
        "none",
    ]
    assert main(args) == 0
    [(argv, kwargs)] = calls
    json_path = argv[argv.index("--json") + 1]
    assert json_path.endswith(".json")
    assert list(argv) == [
        "claude", "plugin", "eval", "plugins/ai-systems-design",
        "--json", json_path, "--no-publish", "--trust-plugin",
        "--max-cost-usd", "2.0", "--runs", "1", "--judge-model", "haiku", "--threshold", "0",
        "--ablation", "none", "--model", "sonnet", "--case", "loose-*", "--tag", "smoke",
    ]  # fmt: skip
    assert kwargs["cwd"] == repo
    captured = capsys.readouterr()
    assert "case a--x: 1.00" in captured.err
    assert "| loose | 1 | 1.00 |" in captured.out
    [row] = (repo / "evals/history.jsonl").read_text().splitlines()
    assert json.loads(row)["case_filter"] == "loose-*"


def test_run_appends_history_and_writes_the_report(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Default ablation is none: the baseline arm doubles cost and aisd records no delta.
    create, _ = fake_claude(result(case("loose--a", [1.0]), case("strict--a", [1.0])))
    install(monkeypatch, create)
    report = repo / "out" / "report.md"
    assert main(["evals", "run", "--root", str(repo), "--report", str(report)]) == 0
    rows = [json.loads(row) for row in (repo / "evals/history.jsonl").read_text().splitlines()]
    assert [row["skill"] for row in rows] == ["loose", "strict"]
    assert {(row["ablation"], row["runs"]) for row in rows} == {("none", 1)}
    assert "| strict | 1 | 1.00 |" in report.read_text()


def test_skill_below_its_threshold_exits_1(repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    create, _ = fake_claude(result(case("loose--a", [0.7]), case("strict--a", [0.8])))
    install(monkeypatch, create)
    assert main(["evals", "run", "--root", str(repo)]) == 1
    assert (repo / "evals/history.jsonl").exists()


def test_partial_run_exits_2_and_records_nothing(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    create, _ = fake_claude(result(case("loose--a", [1.0]), partial=True), exit_code=2)
    install(monkeypatch, create)
    assert main(["evals", "run", "--root", str(repo)]) == 2
    assert not (repo / "evals/history.jsonl").exists()


def test_failed_run_without_result_exits_2(
    repo: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    create, _ = fake_claude(None, exit_code=1)
    install(monkeypatch, create)
    assert main(["evals", "run", "--root", str(repo)]) == 2
    assert "wrote no result" in capsys.readouterr().err


def test_missing_claude_binary_is_a_clear_error(
    repo: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    async def missing(*argv: str, **kwargs: object) -> None:
        raise FileNotFoundError(argv[0])

    install(monkeypatch, missing)
    assert main(["evals", "run", "--root", str(repo)]) == 2
    assert "claude" in capsys.readouterr().err


def test_bad_setting_names_the_variable(
    repo: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    create, _ = fake_claude(None)
    install(monkeypatch, create)
    monkeypatch.setenv("AISD_RUNS", "many")
    assert main(["evals", "run", "--root", str(repo)]) == 2
    assert "AISD_RUNS" in capsys.readouterr().err


def test_report_renders_history(repo: Path, capsys: pytest.CaptureFixture[str]) -> None:
    history = repo / "evals/history.jsonl"
    history.parent.mkdir()
    row = {
        "date": "2026-12-19", "sha": "abc", "claude_version": "2.1.353", "skill": "job-post",
        "cases": 3, "pass_rate": 1.0, "cost_usd": 0.4, "model": None, "judge_model": "haiku",
        "tags": [], "ablation": "with-without", "runs": 3,
    }  # fmt: skip
    history.write_text(json.dumps(row) + "\n")
    assert main(["evals", "report", "--root", str(repo)]) == 0
    assert (
        "| job-post | all | with-without | 3 | default / haiku | 1.00 |" in capsys.readouterr().out
    )


def test_head_sha_marks_uncommitted_changes(make_repo: RepoFactory) -> None:
    root = make_repo({"notes.md": "one\n"})
    identity = ["-c", "user.name=t", "-c", "user.email=t@example.com"]
    subprocess.run(["git", *identity, "commit", "-qm", "x"], cwd=root, check=True)
    clean = head_sha(root)
    assert len(clean) >= 7
    (root / "notes.md").write_text("two\n")
    assert head_sha(root) == f"{clean}-dirty"


def test_head_sha_without_commits_is_a_repo_error(make_repo: RepoFactory) -> None:
    with pytest.raises(RepoError, match="rev-parse"):
        head_sha(make_repo({}))
