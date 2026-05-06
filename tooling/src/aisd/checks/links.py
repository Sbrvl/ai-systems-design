import re
from collections import Counter
from collections.abc import Iterator
from pathlib import Path
from urllib.parse import unquote

from aisd.finding import Finding
from aisd.repo import read_text, tracked_files

CHECK_ID = "links"
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
HEADING = re.compile(r"^ {0,3}#{1,6}\s+(.*?)(?:\s+#+)?\s*$")
LINK = re.compile(r"!?\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
INLINE_CODE = re.compile(r"`[^`]*`")
INLINE_LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")
# shortcut: also strips comments inside code fences, which only hides links there.
HTML_COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
DEFINITION = re.compile(r"^ {0,3}\[([^\]]+)\]:\s*<?([^\s>]+)>?")
# [text][label], [label][] or [label]; inline links are removed before this runs.
REFERENCE = re.compile(r"\[([^\]]*)\](?:\[([^\]]*)\])?")
SCHEME = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")


def prose_lines(text: str) -> Iterator[tuple[int, str]]:
    """Numbered lines outside fenced code blocks."""
    fence = ""  # the opening delimiter while inside a fenced block
    for number, line in enumerate(text.splitlines(), start=1):
        marker = FENCE.match(line)
        if not fence:
            if marker:
                fence = marker[1]
            else:
                yield number, line
        # CommonMark: the closer uses the opener's character, is at least as long, has no info.
        elif (
            marker
            and marker[1][0] == fence[0]
            and len(marker[1]) >= len(fence)
            and not marker[2].strip()
        ):
            fence = ""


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
    if not path:
        resolved = source
    else:
        base = root if path.startswith("/") else source.parent
        resolved = (base / path.lstrip("/")).resolve()
    if not resolved.is_relative_to(root.resolve()):
        return f"link target {target} points outside the repository"
    if not resolved.exists():
        return f"link target {target} does not exist"
    if (
        anchor
        and resolved.is_file()
        and resolved.suffix == ".md"
        and anchor not in heading_slugs(read_text(resolved))
    ):
        where = resolved.relative_to(root.resolve()).as_posix()
        return f"anchor #{anchor} matches no heading in {where}"
    return None


def label(text: str) -> str:
    return " ".join(text.split()).casefold()


def targets(line: str, definitions: dict[str, str]) -> Iterator[str]:
    """Destinations of the inline links and defined reference links on a line."""
    if DEFINITION.match(line):
        return
    code_free = INLINE_CODE.sub("", line)
    yield from (link[1] for link in LINK.finditer(code_free))
    for reference in REFERENCE.finditer(LINK.sub("", code_free)):
        name = reference[2] or reference[1]
        if (target := definitions.get(label(name))) is not None:
            yield target


def check_file(root: Path, relative: Path) -> list[Finding]:
    source = root / relative
    findings = []
    text = HTML_COMMENT.sub(lambda comment: "\n" * comment[0].count("\n"), read_text(source))
    lines = list(prose_lines(text))
    definitions: dict[str, str] = {}
    for _, line in lines:
        if definition := DEFINITION.match(line):
            definitions.setdefault(label(definition[1]), definition[2])
    for number, line in lines:
        for target in targets(line, definitions):
            if not SCHEME.match(target) and (reason := broken(root, source, target)):
                findings.append(Finding(CHECK_ID, relative.as_posix(), number, reason))
    return findings


def check(root: Path) -> list[Finding]:
    markdown = [p for p in tracked_files(root) if p.suffix == ".md" and (root / p).is_file()]
    return [finding for path in markdown for finding in check_file(root, path)]
