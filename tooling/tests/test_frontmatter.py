from conftest import RepoFactory, skill

from aisd.checks import frontmatter


def messages(make_repo: RepoFactory, name: str, content: str) -> list[str]:
    root = make_repo({f"plugins/core/skills/{name}/SKILL.md": content})
    return [f.message for f in frontmatter.check(root)]


def test_valid_skill_passes(make_repo: RepoFactory) -> None:
    extra = (
        "when_to_use: Use it.\nargument-hint: '[file]'\nallowed-tools: [Read, Grep]\n"
        "disable-model-invocation: 'yes'\neffort: high\nmetadata: {owner: me}\n"
    )
    assert messages(make_repo, "good-skill", skill("good-skill", extra=extra)) == []


def test_missing_frontmatter(make_repo: RepoFactory) -> None:
    assert messages(make_repo, "bare", "# Title\n") == ["SKILL.md must start with YAML frontmatter"]


def test_invalid_yaml(make_repo: RepoFactory) -> None:
    [message] = messages(make_repo, "broken", "---\nname: [unclosed\n---\nBody\n")
    assert message.startswith("frontmatter is not valid YAML")


def test_name_must_match_directory(make_repo: RepoFactory) -> None:
    assert messages(make_repo, "dir-name", skill("other-name")) == [
        "name 'other-name' does not match its directory 'dir-name'"
    ]


def test_name_rules(make_repo: RepoFactory) -> None:
    assert len(messages(make_repo, "Bad_Name", skill("Bad_Name"))) == 1
    [reserved] = messages(make_repo, "my-claude-tool", skill("my-claude-tool"))
    assert "claude" in reserved


def test_description_rejects_tags_and_length(make_repo: RepoFactory) -> None:
    tagged = "---\nname: tagged\ndescription: Find <thing> fast.\n---\n"
    assert "tags" in messages(make_repo, "tagged", tagged)[0]
    long = f"---\nname: long\ndescription: {'x' * 1025}\n---\n"
    assert len(messages(make_repo, "long", long)) == 1


def test_unknown_key_is_reported_on_its_line(make_repo: RepoFactory) -> None:
    root = make_repo({"plugins/core/skills/odd/SKILL.md": skill("odd", extra="colour: red\n")})
    [finding] = frontmatter.check(root)
    assert finding.line == 4
    assert "colour" in finding.message


def test_combined_listing_limit(make_repo: RepoFactory) -> None:
    extra = f"when_to_use: {'y' * 1600}\n"
    [message] = messages(make_repo, "wordy", skill("wordy", extra=extra))
    assert "1536" in message


def test_optional_keys_are_type_checked(make_repo: RepoFactory) -> None:
    extra = "allowed-tools: 42\neffort: extreme\ndisable-model-invocation: maybe\n"
    found = messages(make_repo, "typed", skill("typed", extra=extra))
    assert {m.split(".")[0].split(":")[0] for m in found} == {
        "allowed-tools",
        "effort",
        "disable-model-invocation",
    }


def test_bom_and_crlf_are_accepted(make_repo: RepoFactory) -> None:
    content = "\ufeff---\r\nname: crlf\r\ndescription: Does it.\r\n---\r\nBody\r\n"
    assert messages(make_repo, "crlf", content) == []
