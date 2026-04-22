from conftest import RepoFactory, skill

from aisd.checks import context_budget


def test_under_budget(make_repo: RepoFactory) -> None:
    root = make_repo({"plugins/core/skills/a/SKILL.md": skill("a")})
    assert context_budget.check(root) == []


def test_over_budget_says_estimate(make_repo: RepoFactory) -> None:
    root = make_repo(
        {
            "plugins/core/skills/a/SKILL.md": skill("a", extra=f"when_to_use: {'w' * 400}\n"),
            "tooling/pyproject.toml": "[tool.aisd]\ncontext_budget_tokens = 100\n",
        }
    )
    [finding] = context_budget.check(root)
    assert "estimate" in finding.message
    assert "100" in finding.message


def test_invalid_frontmatter_still_counts(make_repo: RepoFactory) -> None:
    root = make_repo(
        {
            "plugins/core/skills/a/SKILL.md": f"---\nname: a\ndescription: [{'w' * 500}\n---\n",
            "tooling/pyproject.toml": "[tool.aisd]\ncontext_budget_tokens = 100\n",
        }
    )
    assert len(context_budget.check(root)) == 1
