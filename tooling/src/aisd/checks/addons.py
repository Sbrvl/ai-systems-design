import re
from pathlib import Path

from pydantic import BaseModel, ValidationError

from aisd.finding import Finding
from aisd.lockfile import LOCK_PATH, AddonsLock
from aisd.repo import RepoError, load_marketplace, relative
from aisd.skills import read_skill, skill_paths

CHECK_ID = "addons"
KEBAB = r"[a-z0-9]+(?:-[a-z0-9]+)*"
# /skill or /plugin:skill with nothing path-like around it, so paths and URLs are skipped.
REFERENCE = re.compile(rf"(?<![\w./:~-])/(?:({KEBAB}):)?({KEBAB})(?![\w/:-]|\.\w)")
RELOCK = "run `aisd addons lock`"


class PluginManifest(BaseModel):
    name: str


def core_catalog(root: Path) -> dict[str, set[str]]:
    """Skill names of each core plugin, keyed by the name in its plugin.json."""
    catalog: dict[str, set[str]] = {}
    for manifest in sorted(root.glob("plugins/*/.claude-plugin/plugin.json")):
        try:
            name = PluginManifest.model_validate_json(manifest.read_text()).name
        except ValidationError as exc:
            raise RepoError(f"cannot read {relative(root, manifest)}: {exc}") from exc
        plugin_dir = manifest.parent.parent
        catalog[name] = {path.parent.name for path in plugin_dir.glob("skills/*/SKILL.md")}
    return catalog


def lock_findings(root: Path, lock: AddonsLock) -> list[Finding]:
    pinned = {name: source.sha for name, source in load_marketplace(root).addons().items()}
    problems = [
        f"add-on '{name}' is in marketplace.json but not in the lock; {RELOCK}"
        for name in pinned
        if name not in lock.addons
    ]
    problems += [
        f"add-on '{name}' is in the lock but not in marketplace.json; {RELOCK}"
        for name in lock.addons
        if name not in pinned
    ]
    problems += [
        f"add-on '{name}' sha {entry.sha[:12]} differs from marketplace.json "
        f"{pinned[name][:12]}; {RELOCK}"
        for name, entry in lock.addons.items()
        if name in pinned and entry.sha != pinned[name]
    ]
    return [Finding(CHECK_ID, LOCK_PATH.as_posix(), 1, problem) for problem in problems]


def unresolved(catalog: dict[str, set[str]], addons: str, plugin: str, skill: str) -> str | None:
    """Why a reference resolves to no skill, or None when it does."""
    if not plugin:
        if any(skill in skills for skills in catalog.values()):
            return None
        return f"/{skill} is not a core skill or a skill of the add-ons searched: {addons}"
    if plugin not in catalog:
        known = ", ".join(sorted(catalog))
        return f"/{plugin}:{skill} names unknown plugin '{plugin}'; known plugins: {known}"
    if skill not in catalog[plugin]:
        return f"/{plugin}:{skill}: plugin '{plugin}' has no skill '{skill}'"
    return None


def reference_findings(root: Path, lock: AddonsLock) -> list[Finding]:
    catalog = core_catalog(root) | {name: set(entry.skills) for name, entry in lock.addons.items()}
    addons = ", ".join(sorted(lock.addons)) or "none"
    findings = []
    for path in skill_paths(root):
        skill = read_skill(path)
        for offset, line in enumerate(skill.body.splitlines()):
            findings += [
                Finding(CHECK_ID, relative(root, path), skill.body_line + offset, reason)
                for plugin, name in REFERENCE.findall(line)
                if (reason := unresolved(catalog, addons, plugin, name))
            ]
    return findings


def check(root: Path) -> list[Finding]:
    try:
        lock = AddonsLock.model_validate_json((root / LOCK_PATH).read_text())
    except FileNotFoundError:
        return [Finding(CHECK_ID, LOCK_PATH.as_posix(), 1, f"missing; {RELOCK}")]
    except ValidationError as exc:
        return [Finding(CHECK_ID, LOCK_PATH.as_posix(), 1, f"invalid lock file: {exc}")]
    return lock_findings(root, lock) + reference_findings(root, lock)
