import subprocess

import pytest
from conftest import RepoFactory

from aisd.checks import links
from aisd.checks.links import heading_slugs
from aisd.repo import RepoError


def test_slugs_follow_github_rules() -> None:
    text = "# Hello, World!\n## Client Call — debrief\n## `code` Title\n# Hello, World!\n"
    assert heading_slugs(text) == {
        "hello-world",
        "client-call--debrief",
        "code-title",
        "hello-world-1",
    }


def test_headings_in_fences_are_not_slugs() -> None:
    assert heading_slugs("```\n# Not a heading\n```\n") == set()


def test_good_links_pass(make_repo: RepoFactory) -> None:
    root = make_repo(
        {
            "README.md": "[a](docs/guide.md#set-up) ![img](docs/pic.png) [top](#readme)\n"
            "[web](https://example.com/x.md) [mail](mailto:a@example.com)\n# Readme\n",
            "docs/guide.md": "## Set up\n[back](../README.md)\n",
            "docs/pic.png": "png",
        }
    )
    assert links.check(root) == []


def test_broken_file_and_anchor(make_repo: RepoFactory) -> None:
    root = make_repo(
        {
            "README.md": "intro\n[gone](missing.md)\n[bad](docs/guide.md#nope)\n",
            "docs/guide.md": "## Set up\n",
        }
    )
    findings = links.check(root)
    assert [(f.line, f.check) for f in findings] == [(2, "links"), (3, "links")]
    assert "missing.md" in findings[0].message
    assert "#nope" in findings[1].message


def test_links_in_code_are_ignored(make_repo: RepoFactory) -> None:
    root = make_repo({"README.md": "```md\n[x](missing.md)\n```\n`[y](gone.md)`\n"})
    assert links.check(root) == []


def test_untracked_files_are_ignored(make_repo: RepoFactory) -> None:
    root = make_repo({})
    (root / "scratch.md").write_text("[x](missing.md)\n")
    assert links.check(root) == []


def test_same_file_anchor_is_checked(make_repo: RepoFactory) -> None:
    root = make_repo({"README.md": "# Readme\n[top](#readme) [bad](#nope)\n"})
    [finding] = links.check(root)
    assert "#nope" in finding.message


def test_link_leaving_the_repo_is_a_finding(make_repo: RepoFactory) -> None:
    root = make_repo({"README.md": "[out](../outside.md#a)\n"})
    (root.parent / "outside.md").write_text("# A\n")
    [finding] = links.check(root)
    assert "outside the repository" in finding.message


def test_links_in_html_comments_are_ignored(make_repo: RepoFactory) -> None:
    root = make_repo({"README.md": "<!--\n[x](missing.md)\n-->\n<!-- [y](gone.md) -->\n"})
    assert links.check(root) == []


def test_non_utf8_markdown_is_a_clean_error(make_repo: RepoFactory) -> None:
    root = make_repo({})
    (root / "latin.md").write_bytes(b"caf\xe9\n")
    subprocess.run(["git", "add", "-A"], cwd=root, check=True)
    with pytest.raises(RepoError, match="not valid UTF-8"):
        links.check(root)


def test_longer_fence_holds_a_shorter_one(make_repo: RepoFactory) -> None:
    text = "````md\n```\n[x](missing.md)\n```\n````\n~~~\n```\n[y](gone.md)\n~~~\n"
    assert links.check(make_repo({"README.md": text})) == []
    closed = make_repo({"README.md": "````\ncode\n`````\n[z](missing.md)\n"})
    assert len(links.check(closed)) == 1


def test_reference_links_are_checked(make_repo: RepoFactory) -> None:
    root = make_repo(
        {
            "README.md": "# Top\n[a][good] [b][Bad] [bad][] [anchor] [plain] [w][web]\n\n"
            "[good]: docs/guide.md#set-up\n[bad]: missing.md\n[anchor]: #nope\n"
            "[web]: https://example.com\n",
            "docs/guide.md": "## Set up\n",
        }
    )
    findings = links.check(root)
    assert [f.line for f in findings] == [2, 2, 2]
    assert sum("missing.md" in f.message for f in findings) == 2
    assert any("#nope" in f.message for f in findings)
