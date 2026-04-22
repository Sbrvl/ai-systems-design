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


def test_ssh_git_remotes_are_not_emails(make_repo: RepoFactory) -> None:
    text = f"git clone git{AT}github.com:acme/extras.git\n"
    assert privacy.check(make_repo({"notes.md": text})) == []


def test_home_paths_without_trailing_slash(make_repo: RepoFactory) -> None:
    windows = "\\".join(["C:", "Users", "jane", "x"])
    text = f"cd {HOME.removesuffix('/x')}\nat {HOME.replace('Users', 'home')[:-2]}\n{windows}\n"
    findings = privacy.check(make_repo({"notes.md": text}))
    assert [f.line for f in findings] == [1, 2, 3]


def test_unset_denylist_says_it_was_skipped(
    make_repo: RepoFactory, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.delenv("AISD_PII_DENYLIST", raising=False)
    privacy.check(make_repo({"notes.md": "fine\n"}))
    assert "skipped: denylist not configured" in capsys.readouterr().out
