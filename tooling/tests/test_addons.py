import json

from conftest import RepoFactory, skill

from aisd.checks import addons

LOCK = {
    "generated_from": "marketplace.json",
    "addons": {
        "extras": {"repo": "acme/extras", "path": "", "sha": "a" * 40, "skills": ["fetch-it"]}
    },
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
        "addons": {"extras": {"repo": "acme/extras", "path": "", "sha": "b" * 40, "skills": []}},
    }
    [message] = repo_with(make_repo, "Body.\n", stale)
    assert "sha" in message
    [missing] = repo_with(
        make_repo, "Body.\n", {"generated_from": "marketplace.json", "addons": {}}
    )
    assert "extras" in missing


def test_paths_fences_and_code_are_not_references(make_repo: RepoFactory) -> None:
    body = (
        "Run `cd /tmp` and `/tmp/x`, see /etc/hosts and https://a.io/x.\n```sh\n/not-a-skill\n```\n"
    )
    assert repo_with(make_repo, body) == []


def test_code_span_starting_with_an_invocation_is_checked(make_repo: RepoFactory) -> None:
    [message] = repo_with(make_repo, "Type `/missing-skill now`.\n")
    assert "/missing-skill" in message


def test_builtins_and_declared_aliases_pass(make_repo: RepoFactory) -> None:
    root = make_repo(
        {
            "plugins/core/skills/main/SKILL.md": (
                "---\nname: main\ndescription: Board review. Triggers on /boardroom.\n---\n"
                "Run /help, then /boardroom.\n"
            ),
            "plugins/core/skills/other/SKILL.md": skill("other", "Or /boardroom.\n"),
            ".claude-plugin/addons.lock.json": json.dumps(LOCK),
        }
    )
    assert addons.check(root) == []


def test_commands_are_invocable(make_repo: RepoFactory) -> None:
    lock = {
        "generated_from": "marketplace.json",
        "addons": {
            "extras": {
                "repo": "acme/extras",
                "path": "",
                "sha": "a" * 40,
                "skills": [],
                "commands": ["diagram"],
            }
        },
    }
    root = make_repo(
        {
            "plugins/core/skills/main/SKILL.md": skill("main", "Use /diagram and /sync.\n"),
            "plugins/core/commands/sync.md": "Sync.\n",
            ".claude-plugin/addons.lock.json": json.dumps(lock),
        }
    )
    assert addons.check(root) == []


def test_unpinned_addons_are_reported(make_repo: RepoFactory) -> None:
    marketplace = {
        "plugins": [
            {"name": "loose", "source": {"source": "github", "repo": "a/b", "ref": "main"}},
            {"name": "short", "source": {"source": "github", "repo": "a/c", "sha": "abc"}},
            {"name": "packaged", "source": {"source": "npm", "package": "x"}},
        ]
    }
    root = make_repo(
        {
            ".claude-plugin/marketplace.json": json.dumps(marketplace),
            ".claude-plugin/addons.lock.json": json.dumps(
                {"generated_from": "marketplace.json", "addons": {}}
            ),
        }
    )
    messages = [f.message for f in addons.check(root)]
    assert sum("not pinned to a 40-character commit sha" in m for m in messages) == 3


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


def test_moved_source_with_same_sha_is_stale(make_repo: RepoFactory) -> None:
    moved = {
        "generated_from": "marketplace.json",
        "addons": {"extras": {"repo": "acme/old", "path": "", "sha": "a" * 40, "skills": []}},
    }
    [message] = repo_with(make_repo, "Body.\n", moved)
    assert "acme/old" in message
    assert "acme/extras" in message
