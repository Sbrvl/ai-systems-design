import re
from collections.abc import Iterator
from pathlib import Path

from pydantic import BaseModel, ValidationError

from aisd.checks.links import prose_lines
from aisd.finding import Finding
from aisd.lockfile import LOCK_PATH, AddonsLock
from aisd.repo import RepoError, config, load_marketplace, read_text, relative
from aisd.skills import SkillError, read_skill, skill_paths

CHECK_ID = "addons"
NAME = r"[a-z0-9-]+"
# /name or /plugin:name with nothing path-like around it, so paths and URLs are skipped.
INVOCATION = re.compile(rf"(?<![\w./:~-])/(?:({NAME}):)?({NAME})(?![\w/:-]|\.\w)")
CODE_SPAN = re.compile(r"`([^`]*)`")
SHA = re.compile(r"[0-9a-f]{40}")
RELOCK = "run `aisd addons lock`"


class PluginManifest(BaseModel):
    name: str


def invocations(text: str) -> Iterator[tuple[str, str]]:
    """(plugin, name) of each invocation in prose or at the start of a code span."""
    for span in CODE_SPAN.findall(text):
        if match := INVOCATION.match(span):
            yield match[1] or "", match[2]
    yield from INVOCATION.findall(CODE_SPAN.sub(" ", text))


def aliases(path: Path) -> set[str]:
    """Trigger aliases a skill declares: any /x in its own description."""
    try:
        description = str(read_skill(path).metadata().get("description") or "")
    except SkillError:
        return set()  # skill-frontmatter reports this skill
    return {name for plugin, name in invocations(description) if not plugin}


def core_catalog(root: Path) -> dict[str, set[str]]:
    """Invocable names of each core plugin (skills, aliases, commands), keyed by plugin name."""
    catalog: dict[str, set[str]] = {}
    for manifest in sorted(root.glob("plugins/*/.claude-plugin/plugin.json")):
        try:
            name = PluginManifest.model_validate_json(read_text(manifest)).name
        except ValidationError as exc:
            raise RepoError(f"cannot read {relative(root, manifest)}: {exc}") from exc
        plugin_dir = manifest.parent.parent
        skills = list(plugin_dir.glob("skills/*/SKILL.md"))
        catalog[name] = {path.parent.name for path in skills}
        catalog[name] |= {alias for path in skills for alias in aliases(path)}
        catalog[name] |= {path.stem for path in plugin_dir.glob("commands/*.md")}
    return catalog


def builtin_commands(root: Path) -> set[str]:
    value = config(root).get("builtin_commands", [])
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        raise RepoError("[tool.aisd] builtin_commands must be a list of strings")
    return set(value)


def lock_findings(root: Path, lock: AddonsLock) -> list[Finding]:
    pinned = {name: source.sha for name, source in load_marketplace(root).addons().items()}
    problems = [
        f"add-on '{name}' is not pinned to a 40-character commit sha in marketplace.json"
        for name, sha in pinned.items()
        if not (sha and SHA.fullmatch(sha))
    ]
    problems += [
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
        f"{(pinned[name] or '')[:12]}; {RELOCK}"
        for name, entry in lock.addons.items()
        if name in pinned and pinned[name] and entry.sha != pinned[name]
    ]
    return [Finding(CHECK_ID, LOCK_PATH.as_posix(), 1, problem) for problem in problems]


def unresolved(
    catalog: dict[str, set[str]], builtins: set[str], addons: str, plugin: str, skill: str
) -> str | None:
    """Why a reference resolves to no skill or command, or None when it does."""
    if not plugin:
        if skill in builtins or any(skill in names for names in catalog.values()):
            return None
        return f"/{skill} is not a core skill or a skill of the add-ons searched: {addons}"
    if plugin not in catalog:
        known = ", ".join(sorted(catalog))
        return f"/{plugin}:{skill} names unknown plugin '{plugin}'; known plugins: {known}"
    if skill not in catalog[plugin]:
        return f"/{plugin}:{skill}: plugin '{plugin}' has no skill '{skill}'"
    return None


def reference_findings(root: Path, lock: AddonsLock) -> list[Finding]:
    catalog = core_catalog(root) | {
        name: {*entry.skills, *entry.commands} for name, entry in lock.addons.items()
    }
    builtins = builtin_commands(root)
    addons = ", ".join(sorted(lock.addons)) or "none"
    findings = []
    for path in skill_paths(root):
        skill = read_skill(path)
        for number, line in prose_lines(skill.body):
            findings += [
                Finding(CHECK_ID, relative(root, path), skill.body_line + number - 1, reason)
                for plugin, name in invocations(line)
                if (reason := unresolved(catalog, builtins, addons, plugin, name))
            ]
    return findings


def check(root: Path) -> list[Finding]:
    try:
        lock = AddonsLock.model_validate_json(read_text(root / LOCK_PATH))
    except FileNotFoundError:
        return [Finding(CHECK_ID, LOCK_PATH.as_posix(), 1, f"missing; {RELOCK}")]
    except ValidationError as exc:
        return [Finding(CHECK_ID, LOCK_PATH.as_posix(), 1, f"invalid lock file: {exc}")]
    return lock_findings(root, lock) + reference_findings(root, lock)
