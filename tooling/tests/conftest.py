import json
import subprocess
import tempfile
from collections.abc import Callable
from pathlib import Path

import pytest

type RepoFactory = Callable[[dict[str, str]], Path]

MARKETPLACE = {
    "name": "demo",
    "plugins": [
        {"name": "core", "source": "./plugins/core"},
        {
            "name": "extras",
            "source": {"source": "github", "repo": "acme/extras", "sha": "a" * 40},
        },
    ],
}


TOOL_CONFIG = '[tool.aisd]\ncontext_budget_tokens = 2000\nbuiltin_commands = ["help"]\n'


def skill(name: str, body: str = "Body.\n", extra: str = "") -> str:
    return f"---\nname: {name}\ndescription: Does {name} things.\n{extra}---\n{body}"


@pytest.fixture
def make_repo(tmp_path: Path) -> RepoFactory:
    """Write files into a fresh git repo (with a default marketplace) and stage them."""

    def factory(files: dict[str, str]) -> Path:
        root = Path(tempfile.mkdtemp(dir=tmp_path))
        defaults = {
            ".claude-plugin/marketplace.json": json.dumps(MARKETPLACE),
            "tooling/pyproject.toml": TOOL_CONFIG,
            "plugins/core/.claude-plugin/plugin.json": json.dumps({"name": "core"}),
        }
        for relative, content in (defaults | files).items():
            path = root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)
        subprocess.run(["git", "init", "-q"], cwd=root, check=True)
        subprocess.run(["git", "add", "-A"], cwd=root, check=True)
        return root

    return factory
