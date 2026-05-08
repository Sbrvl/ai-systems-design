# AI Systems Design

A Claude Code plugin that turns a job posting, a client call or your own idea into a costed AI system design and a reply you can send.

[![secrets](https://github.com/Sbrvl/AI-Systems-Design/actions/workflows/secrets.yml/badge.svg)](https://github.com/Sbrvl/AI-Systems-Design/actions/workflows/secrets.yml)
[![plugin](https://github.com/Sbrvl/AI-Systems-Design/actions/workflows/plugin.yml/badge.svg)](https://github.com/Sbrvl/AI-Systems-Design/actions/workflows/plugin.yml)
[![tooling](https://github.com/Sbrvl/AI-Systems-Design/actions/workflows/tooling.yml/badge.svg)](https://github.com/Sbrvl/AI-Systems-Design/actions/workflows/tooling.yml)
[![site](https://github.com/Sbrvl/AI-Systems-Design/actions/workflows/site.yml/badge.svg)](https://github.com/Sbrvl/AI-Systems-Design/actions/workflows/site.yml)
[![coverage gate 90%](https://img.shields.io/badge/coverage%20gate-90%25-blue)](tooling/pyproject.toml#L46 "CI fails below 90% line coverage (--cov-fail-under=90); a gate, not a live measurement")

![The system diagram from a real job-post run, drawn as a board: each box pops in along the flow, then the notes](docs/screenshots/demo.gif)

## Why it exists

Answering a request for an AI system well takes the same steps every time: find what the
client actually needs, pick the simplest architecture that does it, price what it will cost
to run each month, and check the pitch before sending it. Done by hand, the running cost and
the simpler alternative are the steps that get skipped. These skills make them part of the
flow, and they pause to ask for your own read first, so you build the judgment instead of
outsourcing it (say "just do it" to skip the pause).

## Who it's for

- **Freelance AI engineers and automation consultants** who answer job posts, RFPs and
  inbound briefs, and want a costed architecture, a diagram and a reply in minutes rather
  than an evening.
- **Small AI agencies** that want every proposal to pass the same checks before it goes out:
  the real need, the simplest pattern that works, the monthly running cost, and a second
  opinion from an advisor board.
- **Engineers moving into client work** who want to build that judgment rather than
  outsource it: by default each pipeline asks for your read before showing its own.

Not for teams designing one product in-house (a design-doc process fits better), and not an
agent framework or a hosted service: it is prompt text that runs in your own Claude Code
session.

## Quickstart

In Claude Code:

```
/plugin marketplace add Sbrvl/AI-Systems-Design
/plugin install ai-systems-design@ai-systems-design
```

Then paste a posting ("Here's a job posting I'm thinking of responding to: ..."). Claude
picks the `job-post` skill from what you paste; you can also call it as
`/ai-systems-design:job-post`. Output lands in `jobs/<date>-<slug>/` in your current
project. No API key is needed: the plugin runs on your normal Claude Code session.

To work on the repository itself you need [uv](https://docs.astral.sh/uv/); the docs site also
needs Node 24 and pnpm, and evals and `claude plugin validate` need the Claude Code CLI 2.1.353
or later (the version CI pins).

```sh
git clone https://github.com/Sbrvl/AI-Systems-Design.git && cd AI-Systems-Design
make dev     # install the Python tooling and the pre-commit hooks
make check   # ruff, mypy --strict, pytest, aisd validate
```

## How it works: one posting, start to finish

The [example run](examples/job-post/) is a real, unedited run on a fictional posting: a
two-location physio clinic wants an assistant that answers routine WhatsApp and web-form
messages and hands anything clinical to a human, for about $4,000.

1. **Read the posting.** `job-post` saves it as `POSTING.md` and pulls out the ask, the
   real need, the budget and whether the client wants a build or advice
   (`ANALYSIS.md ## Signal`).
2. **Your read.** `coaching-mode` asks what you think the real need is before showing its own.
   Fast mode ("just do it") skips this.
3. **Real need and sketch.** The simplest architecture that meets the need, with a monthly
   running-cost range (`ANALYSIS.md ## Real need`, `## Sketch`). The pipeline may call
   `cost-estimate` and `agent-pattern-ladder` when they help; otherwise it applies their
   methods inline.
4. **Board check.** A mini board of three advisor archetypes (Engineer, Dealmaker,
   Simplifier) votes on the plan (`ANALYSIS.md ## Board check`), through `ask-the-board` or
   inline.
5. **The reply.** `PROPOSAL.md`, with a checklist of what to verify before sending. Facts it
   could not check are marked `[ASSUMED]`; without a profile in `.aisd/profile.md` it
   leaves the price as a placeholder and claims no past work.

The example ran the cost estimate and the board inline, drew the system as a Mermaid
diagram ([DIAGRAM.md](examples/job-post/output/DIAGRAM.md)), and took 127 seconds and $0.88.
An excerpt of its [PROPOSAL.md](examples/job-post/output/PROPOSAL.md):

> **Cost**
> - Build: [PRICE: set before sending], fixed.
> - Running: estimated about $65 a month (range $25–$180), mostly the inbox and hosting. The
>   AI itself is under $3 a month at your volume.

The other pipelines follow the same shape: [client-call](docs/workflows/02-client-call.md)
turns call notes into a follow-up and a one-pager, and [novel-idea](docs/workflows/03-novel-idea.md)
returns BUILD, PILOT or SHELVE with a 7-day plan. See [docs/workflows](docs/workflows/README.md).

## Screenshots

The docs site, generated from the skills at build time:

| Landing | Skill catalogue |
|---|---|
| ![Landing page](docs/screenshots/landing-desktop-light.jpg) | ![Skill catalogue](docs/screenshots/catalogue-desktop-light.jpg) |
| **Example run** | **Pipeline page, mobile, dark** |
| ![Example run page](docs/screenshots/example-desktop-light.jpg) | ![Pipeline page on mobile in dark mode](docs/screenshots/pipeline-mobile-dark.jpg) |

## Skills

| Skill | What it does |
|---|---|
| `job-post` | A job or work posting, RFP or client brief to a short analysis, a cost line and a reply |
| `client-call` | Call notes or a transcript to the root problem, an architecture, objections and a follow-up |
| `novel-idea` | Your own idea to BUILD, PILOT or SHELVE with a 7-day plan |
| `ask-the-board` | A proposal or design past eight advisor archetypes, two rounds, with votes |
| `coaching-mode` | The shared pause: the pipelines ask for your read before producing artifacts |
| `agent-pattern-ladder` | Checks each pattern in an LLM architecture against a simpler alternative |
| `cost-estimate` | Monthly running cost (low, expected, high) from a dated price table |
| `log-system`, `find-system` | Keep and search a markdown portfolio of systems you have built or pitched |

Call any of them as `/ai-systems-design:<skill>`.

### Add-ons

The marketplace also lists five third-party plugins, each pinned to an upstream commit.
Install only the ones you want, for example `/plugin install thinking-skills@ai-systems-design`.
Every pipeline completes without them: each step that prefers an add-on skill carries a short
inline fallback.

| Add-on | Used for |
|---|---|
| `thinking-skills` | Mental models you run yourself; the pipelines apply the same methods inline |
| `hormozi-skills` | Offer, pitch and objection frameworks in client-call and novel-idea |
| `marketing-skills` | Competitor and customer research when the market or end user is unclear |
| `miro` | Drawing a pipeline's diagram spec on a Miro board (ships an MCP server) |
| `firecrawl-lean` | Live web research; needs your own Firecrawl key |

Authors, licenses and pinned commits are in [THIRD_PARTY.md](THIRD_PARTY.md).

## Architecture

```mermaid
flowchart LR
  M["Marketplace"] --> C["Core plugin<br/>9 prompt-only skills"]
  M -.->|"optional, pinned"| A["5 add-ons"]
  C -->|"writes"| P["Run folder in your project<br/>jobs/, calls/, ideas/"]
  T["Tooling: aisd validate, evals, site"] -->|"checks and publishes"| C
```

The decisions behind this layout, the trade-offs and the failure modes are in
[docs/architecture.md](docs/architecture.md) and [docs/decisions.md](docs/decisions.md).
Evals are described in [docs/evals.md](docs/evals.md); deploying the site and running evals
in CI in [docs/deploy.md](docs/deploy.md).

## Configuration

Using the plugin needs no configuration. These settings are for running evals and the
repository checks. Copy [.env.example](.env.example) to `.env` and export it
(`set -a; . ./.env; set +a`); `aisd` does not read `.env` itself.

| Variable | Needed for | Default |
|---|---|---|
| `ANTHROPIC_API_KEY` | Evals only (agent runs and the LLM judge). Leave empty to run evals while logged in to Claude Code | none |
| `AISD_MAX_COST_USD` | Evals: stop starting new runs once the estimated cost reaches this | `5.0` |
| `AISD_RUNS` | Evals: runs per case per arm | `1` |
| `AISD_JUDGE_MODEL` | Evals: model that judges `llm` graders | `haiku` |
| `AISD_MODEL` | Evals: model for the agent under test | Claude Code's default |
| `AISD_HISTORY_PATH` | Evals: score history file, relative to the repo root | `evals/history.jsonl` |
| `AISD_PII_DENYLIST` | `aisd validate` privacy check: comma-separated names or terms that must never appear. Unset skips the check; CI reads it from a repository secret | unset |
| `GITHUB_TOKEN` | Provided by GitHub Actions, not set by you. `make lock` uses it when present to raise the GitHub API rate limit | set in CI |

### Getting a key

- **Anthropic** (evals only): in the [Anthropic console](https://console.anthropic.com/settings/keys),
  go to Settings, then API keys, and create a key. Use a dedicated key with a monthly spend
  limit.
- **Firecrawl** (only if you install the `firecrawl-lean` add-on): create a key at
  [firecrawl.dev](https://www.firecrawl.dev) and follow the add-on's README.

## Costs

- **Using the plugin:** your normal Claude Code usage; the plugin adds no service. The example
  run above cost $0.88 on Claude Opus 5.5.
- **Evals:** about $0.15 per trigger-case run and $1.76 per quality-case run. The weekly
  smoke run is about $1.80 (capped at $4); the full suite at three runs per case is about
  $29 (capped at $40) and runs only on manual dispatch.

## Limitations

- **Prompt-only skills.** There is no code enforcing the beats; the model follows the text,
  and it can skip or reorder steps.
- **Quality is judged by an LLM.** Quality evals use a Haiku judge with binary, format-free
  rubrics. It has not been calibrated against human labels yet; see
  [docs/evals.md](docs/evals.md) for its known biases.
- **Add-on thinking skills are not model-invocable.** The `thinking-skills` pack sets
  `disable-model-invocation`, so the pipelines cannot call it and always use their inline
  versions. You can run those skills yourself.
- **Prices go stale.** `cost-estimate` reads a price table dated 2026-12-19
  ([prices.md](plugins/ai-systems-design/skills/cost-estimate/references/prices.md)). It
  re-checks rows when the table is over 60 days old and a web tool is available; otherwise
  refresh it by hand.
- **English only.** Skills, triggers and evals are written and tested in English.

## Roadmap

1. Publish the first recorded eval scores in this README and on the site once the
   `ANTHROPIC_API_KEY` secret is set in CI.
2. Calibrate the LLM judge against a small human-labelled set of quality outputs.
3. Recorded example runs for `client-call` and `novel-idea`, like the job-post one.
4. Make `aisd validate` warn when the `cost-estimate` price table is more than 60 days old.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for writing a skill and adding an eval case, and
[SECURITY.md](SECURITY.md) to report a vulnerability.

## License

[MIT](LICENSE). Add-ons are installed from their authors' repositories and keep their own
licenses; see [THIRD_PARTY.md](THIRD_PARTY.md).
