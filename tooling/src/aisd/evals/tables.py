from collections import defaultdict

from aisd.evals.history import HistoryRow, RunInfo
from aisd.evals.result import Case, EvalResult
from aisd.evals.scores import DEFAULT_THRESHOLD, SkillScore

TREND_LENGTH = 5


def rate(value: float | None) -> str:
    return "-" if value is None else f"{value:.2f}"


def table(header: list[str], rows: list[list[str]]) -> str:
    lines = [header, ["---"] * len(header), *rows]
    return "".join(f"| {' | '.join(line)} |\n" for line in lines)


def problems(case: Case) -> str:
    failed = {grader.name for run in case.arms.with_ for grader in run.graders if not grader.passed}
    errors = {run.error for run in case.arms.with_ if run.error}
    return ", ".join([*sorted(failed), *sorted(errors)])


def render_run(
    result: EvalResult, scores: list[SkillScore], thresholds: dict[str, float], info: RunInfo
) -> str:
    title = f"## Eval run {result.started_at.date().isoformat()} {info.sha}\n\n"
    meta = (
        f"Claude Code {result.claude_version}, model {info.model or 'default'}, "
        f"judge {info.judge_model}, ablation {info.ablation}, {info.runs} run(s) per case, "
        f"cost ${result.cost_usd:.2f}\n\n"
    )
    if result.partial:
        meta += f"**Partial run ({result.partial_reason or 'no reason given'}): not recorded.**\n\n"
    skill_rows = []
    for score in scores:
        minimum = thresholds.get(score.skill, DEFAULT_THRESHOLD)
        verdict = "pass" if score.pass_rate >= minimum else "below"
        skill_rows.append(
            [score.skill, str(score.cases), rate(score.pass_rate), rate(minimum), verdict]
        )
    skills = table(["Skill", "Cases", "Pass rate", "Threshold", "Result"], skill_rows)
    cases = table(
        ["Case", "Score", "Failed graders and errors"],
        [[case.name, rate(case.aggregates.score), problems(case)] for case in result.cases],
    )
    return f"{title}{meta}{skills}\n{cases}"


def render_trend(rows: list[HistoryRow]) -> str:
    """Latest score and recent trend per series: a skill scored the same way each time."""
    if not rows:
        return "No eval history yet.\n"
    series: defaultdict[tuple[object, ...], list[HistoryRow]] = defaultdict(list)
    for row in rows:
        series[row.series()].append(row)
    lines = []
    for history in sorted(series.values(), key=lambda history: history[0].series()):
        latest = history[-1]
        lines.append(
            [
                latest.skill,
                latest.selection(),
                latest.ablation,
                str(latest.runs),
                f"{latest.model or 'default'} / {latest.judge_model}",
                rate(latest.pass_rate),
                str(latest.cases),
                latest.date,
                " → ".join(rate(row.pass_rate) for row in history[-TREND_LENGTH:]),
            ]
        )
    header = ["Skill", "Selection", "Ablation", "Runs", "Model / judge", "Pass rate", "Cases"]
    return table([*header, "Date", "Trend (last 5)"], lines)
