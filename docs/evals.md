# How skill quality is measured

Each core skill has eval cases that run with Claude Code's own harness,
`claude plugin eval`. The `aisd evals` commands run that harness, gate the result per skill
and keep a score history. Unit tests and `aisd validate` check the repository; evals check
what Claude actually does with the skills loaded.

## Cases

Cases live in `plugins/ai-systems-design/evals/<skill>--<what>/`. Each has a `prompt.md`
(the user message, with run limits and tags in its frontmatter) and one or more graders in
`graders/`. The part of the case name before `--` is the skill it scores. Every prompt is
different, so no two cases pay for the same agent run.

- **Trigger cases** (tag `trigger`) check routing. A positive case uses natural phrasing and
  passes when the skill is invoked (`tool_used` on `Skill` with the skill's name). A
  negative case is a near miss that belongs to a sibling skill. It has two graders: the skill
  under test must *not* be invoked (`min: 0`, `max: 0`), and the sibling must be. The
  second grader keeps a run that errored, timed out or called no skill at all from passing.
  Example: call notes must go to `client-call`, not `job-post`. The one near miss with no
  sibling (a concept question for `cost-estimate`) instead checks that the reply answers it.
- **Quality cases** (tag `quality`) cover the pipelines (`job-post`, `client-call`,
  `novel-idea`) and `ask-the-board`. Each has a "skill fired" grader plus four `llm`
  graders, one per check, such as `running-cost` ("states an expected monthly running
  cost") or `votes` ("each advisor casts a YES, NO or CONDITIONAL vote"). One grader per
  check makes the score partial rather than all-or-nothing and names the check that failed.
  Each rubric says wording and layout do not matter. Quality prompts end with "Just do it,
  no questions." so the coaching pause does not end the run before there is anything to
  judge.
- **Smoke** (tag `smoke`) is four cheap trigger cases for a quick manual check.

Every run starts in an empty directory with only the plugin loaded and only read-only
tools, so inputs are written into the prompt. All companies and people in prompts are
fictional.

## Scores and thresholds

A run's score is the fraction of its graders that passed; a case's score is the mean over
its runs. A skill's **pass rate** is the mean case score over its cases, with the plugin
loaded.

Each skill must reach a minimum pass rate: 0.67 unless `[tool.aisd.thresholds]` in
`tooling/pyproject.toml` lists another value for it. `aisd evals run` passes
`--threshold 0` to the harness, so the gate is per skill, not per case.

Exit codes: 0 when every skill meets its threshold, 1 when any is below, 2 when the run was
partial (cost ceiling hit, interrupted) or failed. Partial and failed runs are reported but
not recorded.

### Flake budget

Model runs are not deterministic, so the gate allows some misses. CI uses three runs per case
(the harness default). For a typical skill with one positive case (one grader)
and one negative case (two graders), the pass rate is
`(fired runs / 3 + passed negative checks / 6) / 2`. At 0.67 that tolerates **one missed
trigger in three runs, or two failed negative checks out of six, but not both**. Skills with
a quality case have more graders and tolerate proportionally more. A single run per case
(`AISD_RUNS=1`, the local default) has no such slack: one miss can fail a skill, so treat
local single-run results as a smoke signal, not a verdict.

### No baseline delta

`--ablation with-without` also runs each case without the plugin, and the harness HTML report
shows the per-case difference (Δ). `aisd` does not record a per-skill delta: without the
plugin, a positive trigger case fails and a negative one passes by construction, so a
skill-level delta would mostly measure the case mix. Under `with-without` the harness also
leaves "skill fired" graders out of the score, so pass rates from the two modes differ.
`aisd` records the ablation mode in each history row and never compares rows across modes.
The default is `--ablation none`, which costs half as much.

## The judge and its biases

`llm` graders are judged by `haiku` by default (`AISD_JUDGE_MODEL`), three votes per
grader, majority wins. A small judge can mark a correct answer wrong because it is laid out
differently from what the rubric expects, and it reads long replies less reliably than short
ones. The checks are short, binary and format-free to limit this. When a skill fires but a
quality check fails, re-run that case with `AISD_JUDGE_MODEL=sonnet` before changing the
skill. A judge from the same model family as the agent may also favour its own style.

## Running

```bash
cd tooling
uv run aisd evals run --tag smoke                       # four trigger cases, one run each
uv run aisd evals run --case 'job-post--*'              # one skill
AISD_RUNS=3 uv run aisd evals run                       # full suite, as before a release
uv run aisd evals run --report /tmp/evals.md            # also write the report to a file
uv run aisd evals report                                # latest score and trend per series
```

The runner uses your Claude Code login or `ANTHROPIC_API_KEY`. Settings come from
environment variables with the `AISD_` prefix (see `.env.example`): `AISD_MAX_COST_USD`
(default 5.0), `AISD_RUNS` (runs per case, default 1), `AISD_JUDGE_MODEL` (default
`haiku`), `AISD_MODEL` (agent model, default: Claude Code's) and `AISD_HISTORY_PATH`
(default `evals/history.jsonl`; an absolute path is used as is). The recorded sha ends in
`-dirty` when tracked files had uncommitted changes.

## Cost

Every run is a real model call, priced here at list price as the harness estimates it.
Measured on Claude Code 2.1.353 with the default model and a haiku judge:

- A trigger case costs about **$0.15** per run ($0.13 to $0.17; the first smoke run of four
  trigger cases cost $0.61).
- A quality case costs about **$1.76** per run, judge calls included (one ask-the-board run,
  575 seconds; judge calls were $0.004 of it).

So the full suite (18 trigger and 4 quality cases) costs about **$10** at one run per case
($2.70 trigger plus $7 quality) and **$29** at three. The four smoke cases cost about **$1.80**
at three runs, so the weekly job costs about $8 a month. `--ablation with-without` doubles
the agent runs. `AISD_MAX_COST_USD` stops new runs once the estimate reaches the ceiling;
runs already started finish, and the run is then partial (exit 2, not recorded).

## Adding a case

1. Create `plugins/ai-systems-design/evals/<skill>--<what>/prompt.md` with frontmatter
   `max_turns`, `timeout_seconds`, `tags` and `allowed_tools: [Read, Glob, Grep, Skill]`,
   and the user message as the body. Use a prompt no other case uses.
2. Add graders under `graders/`: copy `skill-fired.md`, or for a near miss both
   `<skill>-not-fired.md` and `<sibling>-fired.md` from an existing case. For quality, add one
   `llm` grader per check, each ending with PASS and FAIL conditions.
3. Run it once: `uv run aisd evals run --case '<skill>--<what>'`, and read the HTML report the
   harness prints for each grader's explanation.

## CI

`.github/workflows/evals.yml` never runs on pull requests: it needs a paid key and must not
run for forks. Without the `ANTHROPIC_API_KEY` repository secret it prints a notice and exits
0 (see [blockers.md](blockers.md)).

- **Weekly (Monday):** the four smoke cases, three runs each, `AISD_MAX_COST_USD=4` (about
  $1.80 a run). Only these scores are recorded.
- **Manual dispatch:** input `tag` (default `smoke`; `all` runs every case, `quality` the
  quality cases) and `ablation` (default `none`), three runs per case. The cap is $4 for
  smoke and $40 otherwise (the full suite measured about $29).

**Run the full suite before a release**: dispatch the workflow with `tag=all`. Quality cases
are never scheduled, because at about $125 a month a weekly full run costs more than this
project's running budget.

The job installs a pinned Claude Code and checks its version, runs `aisd evals run`, adds the
report to the job summary and uploads the report and this run's new history rows as an
artifact. The job that runs the plugin has read-only repository access. Only on the weekly
(smoke) run, a separate `record` job with write access checks out the latest branch, appends the new
rows to `evals/history.jsonl`, commits `chore(evals): record scores <date>` and pushes, pulling
with rebase and retrying once if the branch moved. A protected branch that rejects pushes
from `GITHUB_TOKEN` makes this job fail; the scores stay in the artifact.

## History

`evals/history.jsonl` sits at the repo root so it never ships inside the plugin, and is
created on the first recorded run. Each run appends one JSON line per skill: `date`, `sha`,
`claude_version`, `skill`, `cases`, `pass_rate`, `cost_usd`, `model`, `judge_model`,
`tags`, `case_filter` (the `--case` glob, or null), `ablation` and `runs`. It holds aggregates only, no transcripts.
`aisd evals report` groups rows into series that ran the same cases the same way (skill,
tags and case filter, ablation, runs, model and judge) and prints the latest pass rate and the last five for each,
so a smoke run or a `--case` diagnostic run never sits in the same trend as a full run.
