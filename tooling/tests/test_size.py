from conftest import RepoFactory, skill

from aisd.checks import size


def test_short_body_passes(make_repo: RepoFactory) -> None:
    root = make_repo({"plugins/core/skills/short/SKILL.md": skill("short", "line\n" * 499)})
    assert size.check(root) == []


def test_long_body_fails(make_repo: RepoFactory) -> None:
    root = make_repo({"plugins/core/skills/long/SKILL.md": skill("long", "line\n" * 500)})
    [finding] = size.check(root)
    assert finding.check == "skill-size"
    assert "500" in finding.message
