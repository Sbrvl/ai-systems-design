import json
import os
import re
import urllib.error
import urllib.request
from pathlib import Path

from pydantic import BaseModel, ValidationError

from aisd.repo import PluginSource, load_marketplace

LOCK_PATH = Path(".claude-plugin/addons.lock.json")
TREE_URL = "https://api.github.com/repos/{repo}/git/trees/{sha}?recursive=1"
SKILL_PATH = re.compile(r"(?:^|/)skills/([^/]+)/SKILL\.md$")
GITHUB_URL = re.compile(r"^https://github\.com/([^/]+/[^/]+?)(?:\.git)?/?$")


class LockError(Exception):
    """The add-on lock cannot be built, usually because GitHub could not be reached."""


class AddonEntry(BaseModel):
    sha: str
    skills: list[str]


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


def addon_skills(source: PluginSource) -> list[str]:
    prefix = f"{source.path.strip('/')}/" if source.path else ""
    paths = fetch_tree(github_repo(source), source.sha)
    matches = (SKILL_PATH.search(p.removeprefix(prefix)) for p in paths if p.startswith(prefix))
    return sorted({match[1] for match in matches if match})


def write_lock(root: Path) -> AddonsLock:
    addons = load_marketplace(root).addons()
    lock = AddonsLock(
        generated_from="marketplace.json",
        addons={
            name: AddonEntry(sha=source.sha, skills=addon_skills(source))
            for name, source in addons.items()
        },
    )
    text = json.dumps(lock.model_dump(), indent=2, sort_keys=True) + "\n"
    (root / LOCK_PATH).write_text(text)
    return lock
