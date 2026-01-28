# Plan: open-sourcing ai-systems-design

## Goal

Turn a private Claude Code workspace (208 skills, mostly copied) into a small, installable
plugin and marketplace for AI-systems design: original pipelines as the core, curated
upstream plugins as optional add-ons, quality measured by evals, and a docs site generated
from the skills. Decisions and their reasoning are in [decisions.md](decisions.md);
research and sources in [research.md](research.md); anything waiting on the owner in
[blockers.md](blockers.md).

## Security gate (done before any change)

| Check | Scope | Result |
|---|---|---|
| gitleaks `detect --log-opts=--all` | all 6 commits, all refs | 1 finding: `generic-api-key` in a third-party skill's "don't hardcode keys" example (`sk_live_abc123`). False positive; the file is not carried over. |
| trufflehog git (unverified included) | all refs | 0 findings |
| grep: `.pem`, `.env`, service-account JSON | all refs | none committed. A local `.env` (Firecrawl, Notion, Miro keys) was always gitignored. |
| grep: IPv4, phone, email, home paths, owner name | all refs | only placeholders (`user@example.com`, `/Users/name/...`) inside third-party skills |
| manual review | original files | personal career proof points in the bid pipeline (now `job-post`), a personal Notion database id in `scripts/track-application.sh`, one real company name in an example table. All removed before the first public commit. |

Nothing needed revoking. The old commits carry a personal university address as author and
committer; every commit on `oss-main` uses the GitHub noreply address instead (repo-local
`user.email`), and the old history stays private (see [blockers.md](blockers.md)).

## Target architecture

```
.claude-plugin/marketplace.json     core plugin + pinned upstream add-ons
plugins/ai-systems-design/
  .claude-plugin/plugin.json
  skills/<skill>/SKILL.md           9 original skills
  evals/<case>/                     native claude plugin eval suites
evals/history.jsonl                 score history (repo root, so it never ships inside the plugin)
tooling/                            Python 3.12 package "aisd" (uv, ruff, mypy --strict, pytest)
  aisd validate                     frontmatter, links, PII/secrets, context budget, add-on resolution
  aisd evals                        runs suites, gates thresholds, appends evals/history.jsonl, renders report
site/                               Astro static docs site, generated from the skills
docs/                               architecture, evals, pipelines, decisions
```

## Pull requests

Each PR is cut from `oss-main` in its own worktree, reviewed by a fresh agent that has not
seen the work (comments posted line by line on the PR), fixed in follow-up commits,
and merged only with green CI.

| # | Title | Why | Depends on |
|---|---|---|---|
| 1 | docs: plan, research, decisions and blockers | Agree the shape before code | - |
| 2 | chore: security baseline and community files | gitignore, `.env.example`, gitleaks CI, LICENSE, SECURITY, CONTRIBUTING, templates, Dependabot | 1 |
| 3 | refactor: package as a Claude Code plugin and marketplace | Installable with two commands; upstream add-ons pinned in the marketplace; `THIRD_PARTY.md`; drop personal and copied files | 2 |
| 4 | feat(tooling): aisd validate | Every SKILL.md checked in CI: frontmatter, description length, links, PII and secrets, context budget, add-on resolution | 3 |
| 5 | feat(skills): archetype board, coaching mode, profile and fallbacks | Remove real-person voices and personal data; pipelines work with only the core installed | 3 |
| 6 | feat(skills): agent-pattern-ladder and cost-estimate | Turn the old CLAUDE.md principles into reusable skills | 3 |
| 7 | feat(evals): eval suites and aisd evals runner | Measure each skill against a no-plugin baseline; history over time | 4, 5, 6 |
| 8 | docs: pipelines, architecture, evals and README | Inputs, outputs, artifacts and a diagram per pipeline; a README a stranger can follow | 5, 6, 7 |
| 9 | feat(site): Astro docs site | Searchable catalogue, skill and pipeline pages, eval trends; deploys to GitHub Pages | 4, 8 |

## Definition of done

- `claude plugin validate --strict` passes for the marketplace and the plugin.
- `make check` (ruff, mypy --strict, pytest, aisd validate, gitleaks) is green locally and in CI.
- A fresh machine installs the plugin with `/plugin marketplace add` + `/plugin install`.
- Every original skill has at least one positive and one negative-trigger eval case.
- No personal data: `aisd validate` PII lint and gitleaks both pass on the full branch.
