from pathlib import Path

from aisd.finding import Finding
from aisd.repo import relative
from aisd.skills import read_skill, skill_paths

CHECK_ID = "skill-size"
MAX_BODY_LINES = 500


def check(root: Path) -> list[Finding]:
    findings = []
    for path in skill_paths(root):
        lines = len(read_skill(path).body.splitlines())
        if lines >= MAX_BODY_LINES:
            message = f"body is {lines} lines; keep it under {MAX_BODY_LINES}"
            findings.append(Finding(CHECK_ID, relative(root, path), 1, message))
    return findings
