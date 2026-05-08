import argparse
from collections.abc import Callable, Sequence
from pathlib import Path

from aisd import lockfile, report
from aisd.checks import CHECKS
from aisd.evals import commands as evals
from aisd.evals.result import EvalError
from aisd.repo import RepoError, find_root


def validate(root: Path, _: argparse.Namespace) -> int:
    found = [finding for check in CHECKS for finding in check(root)]
    report.findings(found, len(CHECKS))
    return 1 if found else 0


def lock(root: Path, _: argparse.Namespace) -> int:
    written = lockfile.write_lock(root)
    report.info(f"wrote {lockfile.LOCK_PATH} with {len(written.addons)} add-ons")
    return 0


def add_evals(
    commands: "argparse._SubParsersAction[argparse.ArgumentParser]", rooted: argparse.ArgumentParser
) -> None:
    group = commands.add_parser("evals", help="run eval suites and show score history")
    subcommands = group.add_subparsers(required=True)
    run = subcommands.add_parser(
        "run",
        parents=[rooted],
        help="run claude plugin eval, gate per-skill thresholds, append evals/history.jsonl",
    )
    run.add_argument("--tag", action="append", help="only cases with this tag (repeatable)")
    run.add_argument("--case", help="only cases whose name matches this glob")
    run.add_argument(
        "--ablation",
        choices=["none", "with-without"],
        default="none",
        help="with-without adds a no-plugin arm (Δ in the harness's HTML report, twice the cost)",
    )
    run.add_argument("--report", type=Path, help="also write the markdown report to this path")
    run.set_defaults(run=evals.run)
    shown = subcommands.add_parser(
        "report", parents=[rooted], help="latest score and trend per skill, as markdown"
    )
    shown.add_argument("--history", type=Path, help="history file (default: evals/history.jsonl)")
    shown.set_defaults(run=evals.show_history)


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
    add_evals(commands, rooted)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    run: Callable[[Path, argparse.Namespace], int] = args.run
    try:
        return run(find_root(args.root.resolve()), args)
    except (RepoError, lockfile.LockError, EvalError) as exc:
        report.error(str(exc))
        return 2
