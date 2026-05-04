import os
import re
from collections.abc import Iterator
from ipaddress import ip_address, ip_network
from pathlib import Path

from aisd import report
from aisd.finding import Finding
from aisd.repo import tracked_files

CHECK_ID = "privacy"
DENYLIST_ENV = "AISD_PII_DENYLIST"
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
ALLOWED_EMAIL_DOMAINS = ("@example.com", "@example.org", "@test.com", "@users.noreply.github.com")
ALLOWED_EMAILS = frozenset({"noreply@anthropic.com"})
HOME_PATH = re.compile(r"(?:/(?:Users|home)/|\b[A-Za-z]:\\Users\\)([\w.-]+)")
PLACEHOLDER_USERS = frozenset({"name", "you", "user", "..."})
IPV4 = re.compile(r"(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?!\d|\.\d)")
ALLOWED_IPS = frozenset({"127.0.0.1", "0.0.0.0"})
DOCUMENTATION_NETWORKS = tuple(
    ip_network(net) for net in ("192.0.2.0/24", "198.51.100.0/24", "203.0.113.0/24")
)
LOCKFILE_SUFFIXES = (".lock", "-lock.json", ".lock.json", "-lock.yaml")


def allowed_email(address: str) -> bool:
    lowered = address.lower()
    # git@host is the user of an SSH git remote, not a person
    return (
        lowered in ALLOWED_EMAILS
        or lowered.startswith("git@")
        or lowered.endswith(ALLOWED_EMAIL_DOMAINS)
    )


def allowed_user(user: str) -> bool:
    return (
        user in PLACEHOLDER_USERS
        or user.rstrip(".") in PLACEHOLDER_USERS
        or (user.startswith("<") and user.endswith(">"))
    )


def allowed_ip(text: str) -> bool:
    try:
        address = ip_address(text)
    except ValueError:
        return True  # not an address, for example a version number with an octet over 255
    return text in ALLOWED_IPS or any(address in net for net in DOCUMENTATION_NETWORKS)


def denylist() -> re.Pattern[str] | None:
    terms = [t.strip() for t in os.environ.get(DENYLIST_ENV, "").split(",") if t.strip()]
    if not terms:
        return None
    return re.compile(rf"(?<!\w)(?:{'|'.join(map(re.escape, terms))})(?!\w)", re.IGNORECASE)


def line_problems(line: str, denied: re.Pattern[str] | None) -> Iterator[str]:
    yield from (f"email address {m[0]}" for m in EMAIL.finditer(line) if not allowed_email(m[0]))
    yield from (f"home path {m[0]}" for m in HOME_PATH.finditer(line) if not allowed_user(m[1]))
    yield from (f"IPv4 address {m[0]}" for m in IPV4.finditer(line) if not allowed_ip(m[0]))
    if denied and denied.search(line):
        yield f"text matches a term from {DENYLIST_ENV}"


def read_text(path: Path) -> str | None:
    """The file's text, or None for binary files, which hold no reviewable prose."""
    data = path.read_bytes()
    if b"\0" in data[:8192]:
        return None
    try:
        return data.decode()
    except UnicodeDecodeError:
        return None


def check(root: Path) -> list[Finding]:
    denied = denylist()
    if denied is None:
        report.info(f"privacy: skipped: denylist not configured (set {DENYLIST_ENV} to enable it)")
    findings = []
    for relative in tracked_files(root):
        path = root / relative
        if relative.name.endswith(LOCKFILE_SUFFIXES) or not path.is_file():
            continue
        text = read_text(path) or ""
        for number, line in enumerate(text.splitlines(), start=1):
            findings += [
                Finding(CHECK_ID, relative.as_posix(), number, problem)
                for problem in line_problems(line, denied)
            ]
    return findings
