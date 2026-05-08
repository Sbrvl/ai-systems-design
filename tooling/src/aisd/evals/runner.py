import asyncio
import sys
from dataclasses import dataclass
from pathlib import Path

from aisd.evals.result import EvalError
from aisd.evals.settings import EvalSettings

CORE_PLUGIN = "plugins/ai-systems-design"


@dataclass(frozen=True)
class RunOptions:
    tags: tuple[str, ...]
    case: str | None
    ablation: str


def eval_command(settings: EvalSettings, options: RunOptions, json_path: Path) -> list[str]:
    # Threshold 0: the harness never fails the run on scores; aisd gates per skill instead.
    argv = [
        "claude", "plugin", "eval", CORE_PLUGIN,
        "--json", str(json_path), "--no-publish", "--trust-plugin",
        "--max-cost-usd", str(settings.max_cost_usd), "--runs", str(settings.runs),
        "--judge-model", settings.judge_model, "--threshold", "0", "--ablation", options.ablation,
    ]  # fmt: skip
    if settings.model:
        argv += ["--model", settings.model]
    if options.case:
        argv += ["--case", options.case]
    if options.tags:
        # --tag takes a list, so it must come last.
        argv += ["--tag", *options.tags]
    return argv


async def stream_eval(argv: list[str], cwd: Path) -> int:
    """Run the harness, passing its progress lines (stderr) through; return its exit code."""
    try:
        process = await asyncio.create_subprocess_exec(
            *argv, cwd=cwd, stderr=asyncio.subprocess.PIPE
        )
    except OSError as exc:
        raise EvalError(f"cannot start {argv[0]} ({exc}): install Claude Code first") from exc
    if process.stderr is None:
        raise EvalError("claude plugin eval started without a stderr pipe")
    async for line in process.stderr:
        sys.stderr.write(line.decode(errors="replace"))
    return await process.wait()
