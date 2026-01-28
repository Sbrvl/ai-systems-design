# Research

Done on 2026-12-19 with Firecrawl (search and scrape) plus the official docs served as
markdown. Every claim in the detailed notes carries its source URL:

- [research/products.md](research/products.md): comparable products, what users praise and complain about
- [research/stack.md](research/stack.md): current versions and best practices for every library and platform feature used
- [research/design.md](research/design.md): measured tokens from the design references (Stripe Docs, Pentagram, Muji, Airbnb, Linear, Apple, Notion)

## What changed the plan

| Finding | Source | Effect on the plan |
|---|---|---|
| Claude Code ships `claude plugin eval`: case directories, regex / tool-used / file-exists / LLM-judge graders, 3 runs per case and a **no-plugin baseline arm** that reports the delta | code.claude.com/docs/en/plugin-evals | Evals use the native format; the Python CLI owns history, gating and reporting instead of re-implementing a harness ([D7](decisions.md#d7-evals-build-on-claude-plugin-eval-python-owns-the-rest)) |
| The most common first eval finding is a delta near zero because the skill description does not trigger on natural phrasing | same | Every skill gets positive and negative-trigger cases; descriptions are rewritten for triggering |
| `marketplace.json` entries accept `github` sources pinned to a `sha` | code.claude.com/docs/en/plugins/marketplace-reference | Upstream plugins are curated by reference, not vendored ([D2](decisions.md#d2-do-not-vendor-third-party-skills)) |
| `claude plugin validate --strict` validates plugin and marketplace manifests and fails on warnings | code.claude.com/docs/en/plugins/cli-reference | First CI gate; `aisd validate` only covers what it does not |
| A root `CLAUDE.md` in a plugin is not loaded | code.claude.com/docs/en/plugins/manifest-reference | Coaching behaviour moves into a skill ([D6](decisions.md#d6-coaching-is-one-shared-skill-on-by-default)) |
| SKILL.md: `name` 1-64 chars, lowercase, must match its directory, no "claude"/"anthropic"; `description` 1-1024 chars; body under 500 lines; references one level deep | agentskills.io/specification, platform.claude.com agent-skills best practices | The exact rules `aisd validate` enforces |
| Claude Code truncates `description` + `when_to_use` at 1,536 chars in the skill listing | code.claude.com/docs/en/skills | Context-budget check counts this listing text |
| gitleaks-action needs a paid license for organisation repos and is no longer MIT; the gitleaks CLI is MIT | github.com/gitleaks/gitleaks-action | CI runs the pinned CLI directly |
| LLM judges: binary pass/fail with a written critique beats 1-10 scores; check agreement with human labels; run pairwise judgments in both orders | research/stack.md section 7 | Judge graders are pass/fail with a rubric; a small human-labelled set calibrates the judge |
| Haiku 5.5 costs $0.10 / $0.50 per MTok (Batches 50% off) | platform.claude.com/docs/en/about-claude/pricing | Judge defaults to Haiku; `cost-estimate` uses a dated price table, not memory |
| References agree on a 4px spacing base, 14-17px body, ~700px prose measure, tight display leading (1.05-1.2), 150 ms hovers and ~250 ms panels with one ease-out curve, class-based dark mode | research/design.md | Design tokens for the site |
| A catalogue of ~10 skills does not need a full-text index | research/stack.md section 5 | MiniSearch in one island, no Pagefind build step |

## Versions pinned (checked 2026-12-19)

Python 3.12+, uv 0.14, ruff 0.17, mypy 2.5, pydantic 2.14, pydantic-settings 2.16,
pytest 9.2, structlog 26.1, pre-commit 4.7; Astro 7.5, TypeScript 7.1, MiniSearch
7.2; actions/checkout v7, astral-sh/setup-uv v10, actions/deploy-pages v5, gitleaks CLI.
