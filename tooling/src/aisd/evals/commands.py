import argparse
import asyncio
import sys
import tempfile
from pathlib import Path

from aisd import report
from aisd.evals.history import RunInfo, append_history, history_rows, read_history
from aisd.evals.result import EvalError, EvalResult, parse_result
from aisd.evals.runner import RunOptions, eval_command, stream_eval
from aisd.evals.scores import below_threshold, load_thresholds, score_skills
from aisd.evals.settings import EvalSettings, load_settings
from aisd.evals.tables import render_run, render_trend
from aisd.repo import head_sha


def execute(root: Path, settings: EvalSettings, options: RunOptions) -> tuple[EvalResult, int]:
    with tempfile.TemporaryDirectory(prefix="aisd-evals-") as scratch:
        json_path = Path(scratch) / "result.json"
        exit_code = asyncio.run(stream_eval(eval_command(settings, options, json_path), root))
        try:
            text = json_path.read_text()
        except FileNotFoundError as exc:
            message = f"claude plugin eval wrote no result (exit {exit_code}); see its output above"
            raise EvalError(message) from exc
    return parse_result(text), exit_code


def run(root: Path, args: argparse.Namespace) -> int:
    settings = load_settings()
    thresholds = load_thresholds(root)
    options = RunOptions(tuple(args.tag or ()), args.case, args.ablation)
    result, exit_code = execute(root, settings, options)
    info = RunInfo(
        sha=head_sha(root),
        model=settings.model,
        judge_model=settings.judge_model,
        tags=options.tags,
        case_filter=options.case,
        ablation=options.ablation,
        runs=settings.runs,
    )
    scores = score_skills(result)
    text = render_run(result, scores, thresholds, info)
    sys.stdout.write(text)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(text)
    if exit_code != 0 or result.partial:
        report.error(
            f"claude plugin eval exited {exit_code}, partial={result.partial}: not recorded"
        )
        return 2
    append_history(settings.history_file(root), history_rows(result, scores, info))
    below = below_threshold(scores, thresholds)
    for score in below:
        report.error(f"{score.skill} pass rate {score.pass_rate:.2f} is below its threshold")
    return 1 if below else 0


def show_history(root: Path, args: argparse.Namespace) -> int:
    path = args.history or load_settings().history_file(root)
    sys.stdout.write(render_trend(read_history(path)))
    return 0
