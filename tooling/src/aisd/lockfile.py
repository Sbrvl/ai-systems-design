import json
import os
import re
import urllib.error
import urllib.request
from pathlib import Path

from pydantic import BaseModel, Field, ValidationError

from aisd.repo import PluginSource, load_marketplace

LOCK_PATH = Path(".claude-plugin/addons.lock.json")
TREE_URL = "https://api.github.com/repos/{repo}/git/trees/{sha}?recursive=1"
# Claude Code loads only these, relative to the plugin root.
SKILL_PATH = re.compile(r"^skills/([^/]+)/SKILL\.md$")
COMMAND_PATH = re.compile(r"^commands/([^/]+)\.md$")
GITHUB_URL = re.compile(r"^https://github\.com/([^/]+/[^/]+?)(?:\.git)?/?$")


class LockError(Exception):
    """The add-on lock cannot be built, usually because GitHub could not be reached."""


class AddonEntry(BaseModel):
    repo: str
    path: str
    sha: str
    skills: list[str]
    commands: list[str] = Field(default_factory=list)


class AddonsLock(BaseModel):
    generated_from: str
    addons: dict[str, AddonEntry]


class TreeItem(BaseModel):
    path: str


class GitTree(BaseModel):
    tree: list[TreeItem]
    truncated: bool


def github_repo(source: PluginSource) -> str:
    if source.repo:
        return source.repo
    match = GITHUB_URL.match(source.url or "")
    if match is None:
        raise LockError(f"cannot find a GitHub repository in source {source.model_dump()}")
    return match[1]


def subdir(source: PluginSource) -> str:
    return (source.path or "").strip("/")


def fetch_tree(repo: str, sha: str) -> list[str]:
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "aisd"}
    if token := os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(TREE_URL.format(repo=repo, sha=sha), headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            tree = GitTree.model_validate_json(response.read())
    except (urllib.error.URLError, TimeoutError, ValidationError) as exc:
        raise LockError(f"cannot fetch the file tree of {repo}@{sha[:12]}: {exc}") from exc
    if tree.truncated:
        raise LockError(f"GitHub truncated the file tree of {repo}@{sha[:12]}")
    return [item.path for item in tree.tree]


def addon_entry(name: str, source: PluginSource) -> AddonEntry:
    if source.sha is None:
        raise LockError(f"add-on '{name}' is not pinned to a sha in marketplace.json")
    prefix = f"{source.path.strip('/')}/" if source.path else ""
    tree = fetch_tree(github_repo(source), source.sha)
    paths = [p.removeprefix(prefix) for p in tree if p.startswith(prefix)]

    def names(pattern: re.Pattern[str]) -> list[str]:
        return sorted({m[1] for p in paths if (m := pattern.match(p))})

    return AddonEntry(
        repo=github_repo(source),
        path=subdir(source),
        sha=source.sha,
        skills=names(SKILL_PATH),
        commands=names(COMMAND_PATH),
    )


def write_lock(root: Path) -> AddonsLock:
    addons = load_marketplace(root).addons()
    lock = AddonsLock(
        generated_from="marketplace.json",
        addons={name: addon_entry(name, source) for name, source in addons.items()},
    )
    text = json.dumps(lock.model_dump(), indent=2, sort_keys=True) + "\n"
    (root / LOCK_PATH).write_text(text, encoding="utf-8")
    return lock
