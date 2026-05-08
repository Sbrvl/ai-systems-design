import subprocess
import tomllib
from pathlib import Path

from pydantic import BaseModel, ValidationError

MARKETPLACE_PATH = Path(".claude-plugin/marketplace.json")
CONFIG_PATH = Path("tooling/pyproject.toml")


class RepoError(Exception):
    """The repository cannot be read well enough to run the checks."""


class PluginSource(BaseModel):
    """A marketplace source; other shapes (a ref, npm) parse too and are reported as unpinned."""

    source: str
    sha: str | None = None
    repo: str | None = None
    url: str | None = None
    path: str | None = None


class MarketplacePlugin(BaseModel):
    name: str
    source: str | PluginSource


class Marketplace(BaseModel):
    plugins: list[MarketplacePlugin]

    def addons(self) -> dict[str, PluginSource]:
        """Plugins fetched from elsewhere; a string source is a path inside this repo."""
        return {p.name: p.source for p in self.plugins if isinstance(p.source, PluginSource)}


def find_root(start: Path) -> Path:
    for candidate in (start, *start.parents):
        if (candidate / MARKETPLACE_PATH).is_file():
            return candidate
    raise RepoError(f"no {MARKETPLACE_PATH} in {start} or any parent directory")


def load_marketplace(root: Path) -> Marketplace:
    try:
        return Marketplace.model_validate_json(read_text(root / MARKETPLACE_PATH))
    except (OSError, ValidationError) as exc:
        raise RepoError(f"cannot read {MARKETPLACE_PATH}: {exc}") from exc


def read_text(path: Path) -> str:
    """UTF-8 text with any BOM removed and newlines normalised to \\n."""
    try:
        return path.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError as exc:
        raise RepoError(f"{path} is not valid UTF-8: {exc}") from exc


def config(root: Path) -> dict[str, object]:
    """The [tool.aisd] table, which holds settings about the repo's content."""
    try:
        with (root / CONFIG_PATH).open("rb") as file:
            table: dict[str, object] = tomllib.load(file)["tool"]["aisd"]
    except (OSError, tomllib.TOMLDecodeError, KeyError) as exc:
        raise RepoError(f"cannot read [tool.aisd] in {CONFIG_PATH}: {exc}") from exc
    return table


def tracked_files(root: Path) -> list[Path]:
    """Files git tracks under root, as paths relative to root."""
    try:
        result = subprocess.run(
            ["git", "ls-files", "-z"], cwd=root, capture_output=True, check=True, text=True
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        raise RepoError(f"git ls-files failed in {root}: {exc}") from exc
    return [Path(name) for name in result.stdout.split("\0") if name]


def head_sha(root: Path) -> str:
    try:
        result = subprocess.run(
            # --exclude=* ignores tags, so this is the short sha, plus -dirty for local edits.
            ["git", "describe", "--always", "--dirty", "--exclude=*"],
            cwd=root,
            capture_output=True,
            check=True,
            text=True,
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        raise RepoError(f"git describe (rev-parse of HEAD) failed in {root}: {exc}") from exc
    return result.stdout.strip()


def relative(root: Path, path: Path) -> str:
    return path.relative_to(root).as_posix()
