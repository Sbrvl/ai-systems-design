import io
import json
import urllib.error
import urllib.request
from pathlib import Path

import pytest
from conftest import RepoFactory

from aisd import lockfile
from aisd.checks import addons

MARKETPLACE = {
    "plugins": [
        {"name": "core", "source": "./plugins/core"},
        {"name": "solo", "source": {"source": "github", "repo": "acme/solo", "sha": "1" * 40}},
        {
            "name": "nested",
            "source": {
                "source": "git-subdir",
                "url": "https://github.com/acme/mono.git",
                "path": "plugins/nested",
                "sha": "2" * 40,
            },
        },
    ]
}

TREES = {
    "acme/solo": [
        "skills/zeta/SKILL.md",
        "skills/alpha/SKILL.md",
        "skills/alpha/ref.md",
        "tests/fixtures/skills/fake/SKILL.md",
        ".claude/skills/bar/SKILL.md",
        "commands/sync.md",
        "commands/nested/deep.md",
    ],
    "acme/mono": [
        "plugins/nested/skills/inner/SKILL.md",
        "plugins/nested/tests/skills/fixture/SKILL.md",
        "plugins/other/skills/outer/SKILL.md",
    ],
}


class FakeResponse(io.BytesIO):
    def __enter__(self) -> "FakeResponse":
        return self

    def __exit__(self, *args: object) -> None:
        self.close()


def fake_urlopen(request: urllib.request.Request, timeout: float) -> FakeResponse:
    repo = request.full_url.split("/repos/")[1].split("/git/")[0]
    tree = [{"path": path, "type": "blob"} for path in TREES[repo]]
    return FakeResponse(json.dumps({"tree": tree, "truncated": False}).encode())


def test_lock_is_deterministic(make_repo: RepoFactory, monkeypatch: pytest.MonkeyPatch) -> None:
    root = make_repo({".claude-plugin/marketplace.json": json.dumps(MARKETPLACE)})
    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
    lockfile.write_lock(root)
    written = (root / ".claude-plugin/addons.lock.json").read_text()
    assert json.loads(written) == {
        "addons": {
            "nested": {
                "commands": [],
                "path": "plugins/nested",
                "repo": "acme/mono",
                "sha": "2" * 40,
                "skills": ["inner"],
            },
            "solo": {
                "commands": ["sync"],
                "path": "",
                "repo": "acme/solo",
                "sha": "1" * 40,
                "skills": ["alpha", "zeta"],
            },
        },
        "generated_from": "marketplace.json",
    }
    assert written.endswith("}\n")
    assert written.index('"addons"') < written.index('"generated_from"')


def test_network_error_raises_lock_error(
    make_repo: RepoFactory, monkeypatch: pytest.MonkeyPatch
) -> None:
    def refuse(request: urllib.request.Request, timeout: float) -> FakeResponse:
        raise urllib.error.URLError("offline")

    root = make_repo({".claude-plugin/marketplace.json": json.dumps(MARKETPLACE)})
    monkeypatch.setattr(urllib.request, "urlopen", refuse)
    with pytest.raises(lockfile.LockError, match="acme/solo"):
        lockfile.write_lock(root)
    assert not Path(root / ".claude-plugin/addons.lock.json").exists()


def test_unpinned_addon_is_not_locked(make_repo: RepoFactory) -> None:
    marketplace = {"plugins": [{"name": "loose", "source": {"source": "github", "repo": "a/b"}}]}
    root = make_repo({".claude-plugin/marketplace.json": json.dumps(marketplace)})
    with pytest.raises(lockfile.LockError, match="'loose' is not pinned"):
        lockfile.write_lock(root)


def test_changed_subdir_path_with_same_sha_is_stale(
    make_repo: RepoFactory, monkeypatch: pytest.MonkeyPatch
) -> None:
    root = make_repo({".claude-plugin/marketplace.json": json.dumps(MARKETPLACE)})
    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
    lockfile.write_lock(root)
    assert addons.lock_findings(root, addons.load_lock(root)) == []
    moved = json.loads(json.dumps(MARKETPLACE))
    moved["plugins"][2]["source"]["path"] = "plugins/renamed"
    (root / ".claude-plugin/marketplace.json").write_text(json.dumps(moved))
    [finding] = addons.lock_findings(root, addons.load_lock(root))
    assert "plugins/renamed" in finding.message
