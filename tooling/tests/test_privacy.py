import pytest
from conftest import RepoFactory

from aisd.checks import privacy

# Assembled at runtime so this file does not trip the check it tests.
AT = "@"
PRIVATE_IP = ".".join(["10", "1", "2", "3"])
HOME = "/".join(["", "Users", "jane", "x"])


def test_allowed_values_pass(make_repo: RepoFactory) -> None:
    text = (
        f"a{AT}example.com 1+x{AT}users.noreply.github.com noreply{AT}anthropic.com\n"
        "/Users/you/ /home/<name>/ /Users/.../ 127.0.0.1 0.0.0.0 203.0.113.7 v1.2.3\n"
    )
    assert privacy.check(make_repo({"notes.md": text})) == []


def test_reports_email_home_path_and_ip(make_repo: RepoFactory) -> None:
    text = f"mail jane{AT}corp.io\npath {HOME}\nhost {PRIVATE_IP}\n"
    findings = privacy.check(make_repo({"notes.md": text}))
    assert [f.line for f in findings] == [1, 2, 3]
    assert all(f.check == "privacy" for f in findings)


def test_skips_lockfiles_and_binaries(make_repo: RepoFactory) -> None:
    root = make_repo({"uv.lock": f"x{AT}corp.io\n", "blob.bin": f"\0{PRIVATE_IP}"})
    assert privacy.check(root) == []


def test_denylist_hides_matched_value(
    make_repo: RepoFactory, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("AISD_PII_DENYLIST", " Zorblax , ,quux")
    root = make_repo({"notes.md": "fine\nmet ZORBLAX today\nzorblaxian\n"})
    [finding] = privacy.check(root)
    assert finding.line == 2
    assert "zorblax" not in finding.message.lower()
    assert "AISD_PII_DENYLIST" in finding.message
