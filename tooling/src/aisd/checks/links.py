import re
from collections import Counter
from collections.abc import Iterator
from pathlib import Path
from urllib.parse import unquote

from aisd.finding import Finding
from aisd.repo import tracked_files

CHECK_ID = "links"
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
HEADING = re.compile(r"^ {0,3}#{1,6}\s+(.*?)(?:\s+#+)?\s*$")
LINK = re.compile(r"!?\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
INLINE_CODE = re.compile(r"`[^`]*`")
INLINE_LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")
SCHEME = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")


def prose_lines(text: str) -> Iterator[tuple[int, str]]:
    """Numbered lines outside fenced code blocks."""
    fence: str | None = None
    for number, line in enumerate(text.splitlines(), start=1):
        marker = FENCE.match(line)
        if marker and fence is None:
            fence = marker[1][0]
        elif marker and marker[1][0] == fence:
            fence = None
        elif fence is None:
            yield number, line


def heading_slugs(text: str) -> set[str]:
    """Anchors GitHub generates for the headings in a markdown file."""
    seen: Counter[str] = Counter()
    slugs = set()
    for _, line in prose_lines(text):
        heading = HEADING.match(line)
        if heading is None:
            continue
        plain = INLINE_LINK.sub(r"\1", heading[1]).lower()
        slug = re.sub(r"[^\w\- ]", "", plain).replace(" ", "-")
        slugs.add(f"{slug}-{seen[slug]}" if seen[slug] else slug)
        seen[slug] += 1
    return slugs


def broken(root: Path, source: Path, target: str) -> str | None:
    """Why a relative link target does not resolve, or None if it does."""
    path, _, anchor = target.partition("#")
    path = unquote(path)
    resolved = (root if path.startswith("/") else source.parent) / path.lstrip("/")
    if not resolved.exists():
        return f"link target {target} does not exist"
    if (
        anchor
        and resolved.is_file()
        and resolved.suffix == ".md"
        and anchor not in heading_slugs(resolved.read_text())
    ):
        return f"anchor #{anchor} matches no heading in {resolved.relative_to(root).as_posix()}"
    return None


def check_file(root: Path, relative: Path) -> list[Finding]:
    source = root / relative
    findings = []
    for number, line in prose_lines(source.read_text()):
        for link in LINK.finditer(INLINE_CODE.sub("", line)):
            if SCHEME.match(link[1]):
                continue
            if reason := broken(root, source, link[1]):
                findings.append(Finding(CHECK_ID, relative.as_posix(), number, reason))
    return findings


def check(root: Path) -> list[Finding]:
    markdown = [p for p in tracked_files(root) if p.suffix == ".md" and (root / p).is_file()]
    return [finding for path in markdown for finding in check_file(root, path)]
