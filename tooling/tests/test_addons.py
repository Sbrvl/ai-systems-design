import json

from conftest import RepoFactory, skill

from aisd.checks import addons

LOCK = {
    "generated_from": "marketplace.json",
    "addons": {"extras": {"sha": "a" * 40, "skills": ["fetch-it"]}},
}


def repo_with(make_repo: RepoFactory, body: str, lock: object = LOCK) -> list[str]:
    root = make_repo(
        {
            "plugins/core/skills/main/SKILL.md": skill("main", body),
            ".claude-plugin/addons.lock.json": json.dumps(lock),
        }
    )
    return [f.message for f in addons.check(root)]


def test_known_references_pass(make_repo: RepoFactory) -> None:
    body = "Run `/main`, then /fetch-it. See docs/systems/ and /tmp/x and https://a.io/b-c.\n"
    assert repo_with(make_repo, body) == []


def test_unknown_reference_names_searched_addons(make_repo: RepoFactory) -> None:
    [message] = repo_with(make_repo, "intro\nUse `/missing-skill` here.\n")
    assert "/missing-skill" in message
    assert "extras" in message


def test_frontmatter_references_are_not_checked(make_repo: RepoFactory) -> None:
    root = make_repo(
        {
            "plugins/core/skills/main/SKILL.md": skill("main", "Body.\n", "when_to_use: /nope\n"),
            ".claude-plugin/addons.lock.json": json.dumps(LOCK),
        }
    )
    assert addons.check(root) == []


def test_sha_mismatch_and_missing_addon(make_repo: RepoFactory) -> None:
    stale = {
        "generated_from": "marketplace.json",
        "addons": {"extras": {"sha": "b" * 40, "skills": []}},
    }
    [message] = repo_with(make_repo, "Body.\n", stale)
    assert "sha" in message
    [missing] = repo_with(
        make_repo, "Body.\n", {"generated_from": "marketplace.json", "addons": {}}
    )
    assert "extras" in missing


def test_missing_lock_file(make_repo: RepoFactory) -> None:
    root = make_repo({"plugins/core/skills/main/SKILL.md": skill("main")})
    [finding] = addons.check(root)
    assert "aisd addons lock" in finding.message


def test_namespaced_references(make_repo: RepoFactory) -> None:
    body = "Use /core:main and `/extras:fetch-it`.\n"
    assert repo_with(make_repo, body) == []


def test_namespaced_reference_must_match_its_plugin(make_repo: RepoFactory) -> None:
    [wrong_plugin] = repo_with(make_repo, "Use /core:fetch-it.\n")
    assert "plugin 'core' has no skill 'fetch-it'" in wrong_plugin
    [unknown] = repo_with(make_repo, "Use /nowhere:main.\n")
    assert "unknown plugin 'nowhere'" in unknown
