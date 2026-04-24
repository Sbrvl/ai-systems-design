import json
from pathlib import Path

import pytest
from conftest import RepoFactory, skill

from aisd.checks import CHECKS
from aisd.cli import main
from aisd.finding import Finding

REPO_ROOT = Path(__file__).resolve().parents[2]


def test_validate_clean_repo(make_repo: RepoFactory, capsys: pytest.CaptureFixture[str]) -> None:
    lock = {
        "generated_from": "marketplace.json",
        "addons": {"extras": {"sha": "a" * 40, "skills": []}},
    }
    root = make_repo(
        {
            "plugins/core/skills/main/SKILL.md": skill("main"),
            ".claude-plugin/addons.lock.json": json.dumps(lock),
        }
    )
    assert main(["validate", "--root", str(root)]) == 0
    assert "passed" in capsys.readouterr().out


def test_validate_reports_sorted_findings(
    make_repo: RepoFactory, capsys: pytest.CaptureFixture[str]
) -> None:
    root = make_repo({"b.md": "[x](gone.md)\n", "a.md": "\n[x](gone.md)\n"})
    assert main(["validate", "--root", str(root)]) == 1
    out = capsys.readouterr().out
    assert out.index("a.md:2: [links]") < out.index("b.md:1: [links]")


def test_validate_outside_a_marketplace(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["validate", "--root", str(tmp_path)]) == 2
    assert "marketplace.json" in capsys.readouterr().err


def test_every_check_runs_on_the_real_repo() -> None:
    for check in CHECKS:
        findings = check(REPO_ROOT)
        assert all(isinstance(finding, Finding) for finding in findings)
