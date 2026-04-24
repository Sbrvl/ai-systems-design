import subprocess
from pathlib import Path

from pydantic import BaseModel, ValidationError

MARKETPLACE_PATH = Path(".claude-plugin/marketplace.json")


class RepoError(Exception):
    """The repository cannot be read well enough to run the checks."""


class PluginSource(BaseModel):
    source: str
    sha: str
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
        return Marketplace.model_validate_json((root / MARKETPLACE_PATH).read_text())
    except (OSError, ValidationError) as exc:
        raise RepoError(f"cannot read {MARKETPLACE_PATH}: {exc}") from exc


def tracked_files(root: Path) -> list[Path]:
    """Files git tracks under root, as paths relative to root."""
    try:
        result = subprocess.run(
            ["git", "ls-files", "-z"], cwd=root, capture_output=True, check=True, text=True
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        raise RepoError(f"git ls-files failed in {root}: {exc}") from exc
    return [Path(name) for name in result.stdout.split("\0") if name]


def relative(root: Path, path: Path) -> str:
    return path.relative_to(root).as_posix()
