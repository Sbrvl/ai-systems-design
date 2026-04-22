import argparse
from collections.abc import Callable, Sequence
from pathlib import Path

from aisd import lockfile, report
from aisd.checks import CHECKS
from aisd.repo import RepoError, find_root


def validate(root: Path) -> int:
    found = [finding for check in CHECKS for finding in check(root)]
    report.findings(found, len(CHECKS))
    return 1 if found else 0


def lock(root: Path) -> int:
    written = lockfile.write_lock(root)
    report.info(f"wrote {lockfile.LOCK_PATH} with {len(written.addons)} add-ons")
    return 0


def build_parser() -> argparse.ArgumentParser:
    rooted = argparse.ArgumentParser(add_help=False)
    rooted.add_argument(
        "--root",
        type=Path,
        default=Path.cwd(),
        help="repo root, or a directory inside it (default: current directory)",
    )
    parser = argparse.ArgumentParser(prog="aisd", description="ai-systems-design repo tooling")
    commands = parser.add_subparsers(required=True)
    commands.add_parser(
        "validate", parents=[rooted], help="check skills, links, privacy and add-ons"
    ).set_defaults(run=validate)
    addons = commands.add_parser("addons", help="add-on tools")
    addons.add_subparsers(required=True).add_parser(
        "lock", parents=[rooted], help="write .claude-plugin/addons.lock.json"
    ).set_defaults(run=lock)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    run: Callable[[Path], int] = args.run
    try:
        return run(find_root(args.root.resolve()))
    except (RepoError, lockfile.LockError) as exc:
        report.error(str(exc))
        return 2
