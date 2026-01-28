# Stack research: current versions and best practices (as of 2026-12-19)

Method: Anthropic docs fetched as raw .md (code.claude.com / platform.claude.com serve markdown), third-party docs scraped with Firecrawl CLI 1.19.6, versions read from PyPI JSON, npm registry, and GitHub Releases API on 2026-12-19. Every claim carries its source. "Judgment:" marks my own recommendation, not a sourced fact.

---

## 1. Claude Code plugins and marketplaces

### Layout (source: https://code.claude.com/docs/en/plugins/manifest-reference)
- Manifest lives at `.claude-plugin/plugin.json`; it is **optional**. Without it Claude Code loads components from the standard layout and takes the name from the marketplace entry or directory. Everything else goes at the plugin root, **not** inside `.claude-plugin/`.
- Default locations: `skills/<name>/SKILL.md` (a root `SKILL.md` with no `skills/` loads as a single skill), `commands/` (flat .md; "Prefer `skills/` for new plugins"), `agents/`, `hooks/hooks.json`, `.mcp.json`, `.lsp.json`, `output-styles/`, `workflows/`, `themes/`, `monitors/monitors.json`, `bin/` (put on Bash PATH; claude.ai/Cowork refuse plugins with a top-level `bin/`).
- A `CLAUDE.md` at the plugin root is **not** loaded; validate warns. Put context in a skill.
- Use `${CLAUDE_PLUGIN_ROOT}` to reference plugin files (e.g. in mcpServers args).

### plugin.json fields (same source)
- `name` is the only required key (kebab-case; namespaces every component as `plugin:component`).
- Optional: `$schema`, `displayName`, `version` (pins users until changed), `description`, `author` {name required, email, url}, `homepage`, `repository`, `license` (SPDX), `keywords`, `metadata` (free-form, ignored), directory-listing fields (`icon`, `documentationUrl`, `supportUrl`, `privacyPolicyUrl`, `termsOfServiceUrl`), `defaultEnabled` (default true), `engines` ({"claude-code": ">=2.1.400"}; needs CC >= 2.1.323 and breaks CC 2.0.15-2.1.75), `dependencies`, component keys `skills`, `commands`, `agents`, `hooks`, `mcpServers`, `lspServers`, `outputStyles`, `experimental` {themes, monitors, evals}, `userConfig` (with `sensitive: true` for secrets), `channels`.
- Unknown top-level keys are stripped (warning); unknown keys inside `userConfig`/`channels`/`lspServers`/`monitors` are errors.
- Dependencies support semver ranges like ^1.2 (https://code.claude.com/docs/en/plugins/dependencies).

### marketplace.json (source: https://code.claude.com/docs/en/plugins/marketplace-reference)
- Path: `.claude-plugin/marketplace.json` at the marketplace root; relative plugin sources resolve from the root (not from `.claude-plugin/`).
- Required: `name` (letters, digits, `.`, `_`, `-`; starts alnum; no `..`), `owner` {name required, email, url}, `plugins` (array; each entry validated independently).
- Optional: `$schema`, `description` (validate warns if missing), `version`, `metadata.pluginRoot` (lets entries use bare names), `forceRemoveDeletedPlugins`.
- Plugin entry: required `name`, `source`; plus `description`, `version` (plugin.json wins and validate warns if both set), `category`, `tags`, `strict` (default true), `relevance`, `dependencies`, `engines`, `defaultEnabled`, `displayName`, `metadata`, `headers`, `headersHelper`, and any plugin.json field.
- Source types: relative path string (`"./plugins/x"`), `github` {repo, ref, sha}, `url` (git) {url, ref, sha}, `git-subdir` {url, path, ref, sha}, `npm` {package, version, registry}, `archive`, `command`.
- Reserved names include `claude-code-marketplace`, `claude-plugins-official`, `anthropic-plugins`, `agent-skills`, `claude-community`, anything impersonating official names, anything starting `claudeai-`, and `inline`/`builtin`/`skills-dir`/`synced`.

### CLI syntax (source: https://code.claude.com/docs/en/plugins/cli-reference)
- `claude plugin marketplace add <source> [--scope user|project|local] [--sparse paths...] [--json]`; source forms: `owner/repo`, `owner/repo#ref` / `@ref`, git SSH/HTTPS URLs, a hosted `marketplace.json` URL, or a local path.
- `claude plugin install <plugin>@<marketplace> [--scope project]` (commit `.claude/settings.json` to share). In-session: `/plugin marketplace add owner/repo`, `/plugin install name@marketplace`, and the one-liner `/plugin install <plugin> --marketplace <source>` (CC >= 2.1.275).
- `claude plugin validate <path> [--strict]` is the authoritative schema check; exit 0 pass/pass-with-warnings, 1 fail; `--strict` turns warnings into failures for CI. It also validates marketplace.json and MCP entries (CC >= 2.1.281). It prints an "Advice" block if the README has no install line (CC >= 2.1.295).
- Plugin eval exists: `claude plugin eval [target] [--runs n] [-j n] [--model m] [--judge-model m] [--ablation none|with-without] [--threshold 0..1] [--max-cost-usd usd] [--json path] [--no-publish] [--trust-plugin]`; `claude plugin eval init [name] [--bare]` scaffolds cases (CC >= 2.1.269). Exit codes 0 pass, 1 fail, 2 partial.

### Plugin evals (source: https://code.claude.com/docs/en/plugin-evals)
- Suite lives in `evals/` (or `experimental.evals` in manifest); each case is a directory with `prompt.md` (frontmatter: max_turns, timeout_seconds, model, tags, allowed_tools) and/or `case.yaml`, plus `graders/*.md`. `evals/results/` should be gitignored.
- Grader types: `regex`, `tool_used` (e.g. assert Skill fired via `input_match`), `tool_order`, `file_exists`, `llm` (judge votes PASS in >= 2 of 3), `baseline` (vs. a reference transcript).
- Each case runs 3x by default, plus a no-plugin baseline arm; report shows WITH, W/OUT and delta. Most common first finding: delta near zero because the skill `description` doesn't trigger on natural phrasing.
- Mock MCP servers via `mocks/<server>/<tool>.md`. Every run and judge call is billed.
- skill-creator has a separate `evals/evals.json` format; the two tools don't read each other's files.

## 2. Agent Skills SKILL.md

### Open standard (source: https://agentskills.io/specification)
- Required frontmatter: `name` (1-64 chars, lowercase a-z 0-9 and hyphens, no leading/trailing hyphen, no `--`, **must match parent directory name**) and `description` (1-1024 chars, what + when, include trigger keywords).
- Optional: `license`, `compatibility` (<= 500 chars), `metadata` (string-to-string map), `allowed-tools` (space-separated, experimental).
- Directories: `scripts/`, `references/`, `assets/`.
- Progressive disclosure: metadata ~100 tokens loaded at startup; body < 5000 tokens recommended, loaded on activation; resources on demand. Keep SKILL.md < 500 lines; references one level deep.
- Validator: `skills-ref validate ./my-skill` (https://github.com/agentskills/agentskills/tree/main/skills-ref).

### Anthropic API/platform rules (source: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices, .../overview)
- `name`: max 64, lowercase/digits/hyphens, no XML tags, cannot contain reserved words `anthropic` or `claude`. `description`: max 1,024, non-empty, no XML tags.
- Write descriptions in third person; gerund names suggested (e.g. processing-pdfs); SKILL.md body < 500 lines; TOC for reference files > 100 lines; test across Haiku/Sonnet/Opus; build evals **before** writing extensive docs.

### Claude Code extensions (source: https://code.claude.com/docs/en/skills)
- In Claude Code all fields are optional (name defaults to directory name); `description` recommended. Combined `description` + `when_to_use` is **truncated at 1,536 chars** in the listing.
- Extra CC fields: `when_to_use`, `argument-hint`, `arguments`, `disable-model-invocation`, `user-invocable`, `allowed-tools`, `disallowed-tools`, `model`, `effort`, `context: fork`, `agent`, `background`, `hooks`, `paths`, `shell`. Unknown fields are ignored silently.
- Judgment: for portability write to the agentskills.io subset (name+description<=1024, name==dir) and treat CC-only fields as additive.

## 3. Anthropic SDK, models, Batches, caching

- **anthropic (Python) 2.23.0**, released 2026-12-18, requires Python >= 3.10 (https://pypi.org/pypi/anthropic/json; also https://platform.claude.com/docs/sdk-versions.json lists python 2.23.0, typescript 1.23.0, cli 2.22.0).
- Current models (https://platform.claude.com/docs/en/models/overview):
  - `claude-haiku-5-5`: from $0.10 in / $0.50 out per MTok (prompts <= 100k tokens); $0.50/$2.50 above 100k (https://platform.claude.com/docs/en/about-claude/pricing). Default effort medium. 1M context, 128K max output.
  - `claude-sonnet-5-5`: $2 in / $10 out per MTok; cache hits $0.10 (0.05x). Default effort high.
  - `claude-opus-5-5`: $4 / $20; `claude-fable-5-2`: $8 / $40.
  - Dateless IDs are pinned snapshots from the 4.6 generation on. Legacy `claude-haiku-4-5-20251001` is $1/$5.
- **Batches** (https://platform.claude.com/docs/en/build-with-claude/batch-processing): 50% off; Haiku 5.5 batch = $0.05 in / $0.25 out (<=100k prompts). Limits: 100,000 requests or 256 MB per batch; most finish < 1 h; expire at 24 h; results kept 29 days. `custom_id` must match `^[a-zA-Z0-9_-]{1,64}$`. Use the **1-hour cache TTL** for shared context in batches because batches can exceed 5 minutes. `max_tokens: 0` pre-warming not allowed inside a batch.
- **Prompt caching** (https://platform.claude.com/docs/en/build-with-claude/prompt-caching): automatic caching with one top-level `cache_control: {"type": "ephemeral"}` or up to 4 explicit breakpoints; prefix order tools -> system -> messages; 5-min TTL default (write 1.25x), `"ttl": "1h"` (write 2x); reads 0.1x (0.05x on Opus 5.5/Sonnet 5.5). Minimum cacheable prompt: **512 tokens** for Haiku 5.5 / Sonnet 5.5 / Opus 5.5.
- Cheap-eval recipe (judgment, from the above): run the system-under-test and the judge through Message Batches on `claude-haiku-5-5`, put the rubric + few-shot judge examples in a cached system prefix with `ttl: "1h"`, and keep each prompt under 100k tokens to stay in Haiku's low tier.

## 4. Python tooling (versions from PyPI JSON, 2026-12-19)

| Package | Latest | Released | Source |
|---|---|---|---|
| uv | 0.14.0 | 2026-12-17 | https://pypi.org/project/uv/ |
| ruff | 0.17.8 | 2026-12-17 | https://pypi.org/project/ruff/ |
| mypy | 2.5.0 | 2026-12-16 | https://pypi.org/project/mypy/ |
| pyright (PyPI wrapper) | 1.1.414 | 2026-09-10 | https://pypi.org/project/pyright/ |
| pydantic | 2.14.4 | 2026-11-19 | https://pypi.org/project/pydantic/ |
| pydantic-settings | 2.16.4 (Python >= 3.11) | 2026-12-03 | https://pypi.org/project/pydantic-settings/ |
| pytest | 9.2.0 | 2026-10-27 | https://pypi.org/project/pytest/ |
| pytest-asyncio | 1.5.0 | 2026-11-12 | https://pypi.org/project/pytest-asyncio/ |
| structlog | 26.1.0 | 2026-06-06 | https://pypi.org/project/structlog/ |
| pre-commit | 4.7.0 (Python >= 3.11) | 2026-10-12 | https://pypi.org/project/pre-commit/ |
| inspect-ai | 0.3.298 | 2026-12-16 | https://pypi.org/project/inspect-ai/ |

- mypy vs pyright: pyright is typically 3-5x faster than mypy on large codebases and checks unannotated functions by default; mypy skips unannotated defs unless `--check-untyped-defs`; pyright strict mode reports implicit `Unknown` (https://microsoft.github.io/pyright/#/mypy-comparison). Judgment: for a small new codebase either works; mypy `--strict` has the first-party pydantic mypy plugin, pyright strict gives better editor feedback. Pick one, not both.
- pydantic-settings: subclass `BaseSettings`, configure with `SettingsConfigDict(env_prefix=..., env_file=...)`; unlike BaseModel, defaults are validated by default (https://docs.pydantic.dev/latest/concepts/pydantic_settings/). Use `SecretStr` for API keys.
- pytest-asyncio: default mode is `strict`; set `asyncio_mode = auto` in config to drop per-test markers (https://pytest-asyncio.readthedocs.io/en/stable/reference/configuration.html).
- structlog: pretty `ConsoleRenderer` in dev, `JSONRenderer` in production; bind context incrementally / contextvars (https://www.structlog.org/en/stable/logging-best-practices.html).
- ruff replaces flake8/isort/black-style formatting in one tool (https://docs.astral.sh/ruff/); pre-commit hook `astral-sh/ruff-pre-commit` rev **v0.17.8** (GitHub releases).
- pre-commit: `.pre-commit-config.yaml` with `repos:`/`rev:`/`hooks:`, `pre-commit install`, `pre-commit autoupdate` (https://pre-commit.com/). `pre-commit/pre-commit-hooks` latest **v6.0.0**.

## 5. Front end (versions from npm registry, 2026-12-19)

| Package | Latest | Source |
|---|---|---|
| next / @next/mdx | 16.5.3 (2026-12-17) | https://www.npmjs.com/package/next |
| react / react-dom | 19.3.1 (2026-10-14) | https://www.npmjs.com/package/react |
| tailwindcss | 4.3.5 (2026-11-06) | https://www.npmjs.com/package/tailwindcss |
| @tailwindcss/typography | 0.5.20 | npm |
| next-mdx-remote | 6.0.0 | npm |
| react-markdown | 10.1.0 | npm |
| remark-gfm | 4.0.1 | npm |
| pagefind | 1.6.0 (2026-11-01) | npm |
| minisearch | 7.2.0 (2025-09-16) | npm |
| @orama/orama | 3.1.18 (2025-12-19) | npm |
| flexsearch | 0.8.212 (2025-09-06) | npm |
| fuse.js | 7.5.0 | npm |

- Static export (https://nextjs.org/docs/app/guides/static-exports): `output: 'export'` in next.config; writes to `out/`. **Unsupported**: dynamic routes with `dynamicParams: true` or without `generateStaticParams()`, cookies, Server Actions, default image optimization (use a custom loader or `images.unoptimized`); `cacheComponents` and `partialPrefetching` must be disabled. GitHub Pages project sites need `basePath`; `trailingSlash: true` avoids extra redirect config.
- MDX (https://nextjs.org/docs/app/guides/mdx): `@next/mdx` + `@mdx-js/loader @mdx-js/react @types/mdx`; `mdx-components.tsx` is **required** for App Router; no frontmatter by default (use gray-matter or remark-frontmatter); remark/rehype plugins are ESM-only, so use `next.config.mjs`/`.ts`. Judgment: for a catalogue of plain .md SKILL files, read files at build time with gray-matter + react-markdown/remark-gfm inside `generateStaticParams` pages, rather than MDX (no JSX needed, no untrusted JSX execution).
- Tailwind v4 with Next (https://tailwindcss.com/docs/installation/framework-guides/nextjs): `npm install tailwindcss @tailwindcss/postcss postcss`, `postcss.config.mjs` with `"@tailwindcss/postcss"`, and `@import "tailwindcss";` in globals.css (CSS-first, no tailwind.config.js required).
- Search: Pagefind runs after the static build and indexes the generated HTML into a chunked static bundle with a prebuilt UI (web components such as `pagefind-modal`) (https://pagefind.app/docs/). MiniSearch is "a tiny but powerful in-memory fulltext search engine" with field boosting, prefix/fuzzy and auto-suggest (https://github.com/lucaong/minisearch). Orama and FlexSearch are heavier/more featureful (https://github.com/oramasearch/orama, https://github.com/nextapps-de/flexsearch). Judgment for ~100 pages: **MiniSearch** if search is over structured catalogue fields (name, description, tags, category) combined with facet filters in React state, since the whole index is a small JSON shipped once; **Pagefind** if you want zero-code full-text over rendered pages. Orama/FlexSearch are overkill at this size.

## 6. GitHub Actions (latest releases via GitHub API, 2026-12-19)

| Action | Latest | Source |
|---|---|---|
| actions/checkout | v7.0.1 | https://github.com/actions/checkout/releases |
| actions/setup-python | v7.1.0 | https://github.com/actions/setup-python/releases |
| astral-sh/setup-uv | v10.4.2 | https://github.com/astral-sh/setup-uv/releases |
| actions/setup-node | v7.2.0 | https://github.com/actions/setup-node/releases |
| actions/configure-pages | v6.0.0 | https://github.com/actions/configure-pages/releases |
| actions/upload-pages-artifact | v5.0.1 | https://github.com/actions/upload-pages-artifact/releases |
| actions/deploy-pages | v5.0.1 | https://github.com/actions/deploy-pages/releases |
| gitleaks/gitleaks-action | v3.0.0 | https://github.com/gitleaks/gitleaks-action/releases |
| gitleaks/gitleaks (CLI) | v8.30.1 | https://github.com/gitleaks/gitleaks/releases |
| pre-commit/action | v3.0.1 | https://github.com/pre-commit/action/releases |

- gitleaks-action (https://github.com/gitleaks/gitleaks-action): use `actions/checkout` with `fetch-depth: 0`, then `gitleaks/gitleaks-action@v3` with `GITHUB_TOKEN`. `GITLEAKS_LICENSE` is **required for repos owned by an organization** (free key from gitleaks.io via a form asking name/email/company), not for personal accounts. Since v2.0.0 the action is no longer MIT (custom license); pre-v2 stays MIT. Judgment: to avoid the org license entirely, run the MIT-licensed gitleaks CLI (or its pre-commit hook) directly in a step.
- setup-uv (https://github.com/astral-sh/setup-uv): inputs `version`, `python-version` (sets UV_PYTHON), `enable-cache` (default "auto"), `cache-dependency-glob`, `activate-environment`. uv's guide pins actions by commit SHA with a version comment and uses `uv sync --locked` then `uv run` (https://docs.astral.sh/uv/guides/integration/github/). setup-python can be skipped when uv manages Python.
- Pages deploy (https://github.com/actions/deploy-pages, starter workflow https://github.com/actions/starter-workflows/blob/main/pages/nextjs.yml): build job uploads `./out` with upload-pages-artifact; deploy job needs `permissions: pages: write, id-token: write`, `environment: github-pages`, `concurrency: group: "pages", cancel-in-progress: false`. configure-pages with `static_site_generator: next` can inject basePath and disable image optimization. Note: the starter workflow still pins older majors (checkout@v4, upload-pages-artifact@v3); bump to the versions above.

## 7. LLM-as-judge practices

- Anthropic (https://platform.claude.com/docs/en/test-and-evaluate/develop-tests): criteria should be specific, measurable, achievable, relevant; mirror real task distribution incl. edge cases; prefer volume of automated graded cases over few hand-graded ones; for LLM grading use a clear detailed rubric, ask for reasoning then a constrained verdict, and generally grade with a different model from the one that produced the output.
- Hamel Husain, "Critique Shadowing" (https://hamel.dev/blog/posts/llm-judge/): use **binary pass/fail plus a written critique**, not 1-5 scales ("what makes a 3 vs a 4?"); have one principal domain expert label a diverse dataset; use their critiques as few-shot examples; iterate the judge prompt until it agrees with the expert.
- Eugene Yan (https://eugeneyan.com/writing/llm-evaluators/): direct scoring suits objective criteria (faithfulness, policy); pairwise is more stable for subjective qualities (tone, persuasiveness); reference-based needs gold answers. Prefer binary outputs so you can measure judge precision/recall; use Cohen's kappa for categorical agreement with humans (0.41-0.60 moderate). Documents **position bias** (claude-v1 biased ~70% of the time), **verbosity bias** (>90% preference for padded answers) and **self-enhancement bias** (claude-v1 +25% win rate for itself).
- Zheng et al., MT-Bench / Chatbot Arena (https://arxiv.org/abs/2306.05685): strong judges reach >80% agreement with humans, equal to human-human agreement; names position, verbosity, self-enhancement biases. Mitigation (judgment, standard practice): for pairwise, run both orders and count only consistent wins.
- Cheaper judge: calibrate a Haiku judge against a small human-labelled set (aim for kappa/agreement near human-human), escalate only disagreements or low-confidence items to Sonnet. Claude Code's `llm` grader already uses 3 votes, majority 2/3 (https://code.claude.com/docs/en/plugin-evals).
- promptfoo 0.128.0 (npm): YAML `promptfooconfig.yaml` with `tests:` of `vars` + `assert`, `defaultTest` for shared asserts, tests loadable from CSV/JSONL/YAML via `file://` (https://www.promptfoo.dev/docs/configuration/test-cases/). `llm-rubric` is the general judge, returns score 0-1 with threshold; `agent-rubric` when the judge needs tools (https://www.promptfoo.dev/docs/configuration/expected-outputs/model-graded/llm-rubric/).
- Inspect AI 0.3.298: `Sample(input, target, choices, metadata, files, ...)`, loaders `csv_dataset`/`json_dataset`/`hf_dataset`, `FieldSpec` to map columns (https://inspect.aisi.org.uk/datasets.html). `model_graded_qa()` / `model_graded_fact()` judges with `GRADE: C/I`, customizable `template`/`instructions`/`grade_pattern`, `partial_credit`, multiple grader models combined by a reducer, and a `grader` model role so the judge never silently falls back to the model under test (https://inspect.aisi.org.uk/model-graded.html, https://inspect.aisi.org.uk/scorers.html).

## 8. Exemplary READMEs and docs

1. **astral-sh/uv** (https://github.com/astral-sh/uv): one-sentence value prop + benchmark graphic, "Highlights" bullets, copy-paste install for every platform, then one section per capability (Projects, Scripts, Tools, Python versions, pip interface) each with a runnable snippet; FAQ and docs link. Great because it proves the claim (speed chart) before asking anything.
2. **anthropics/skills** (https://github.com/anthropics/skills): disclaimer up front, skill sets, "Try in Claude Code / Claude.ai / API" per surface with exact install commands (`/plugin marketplace add anthropics/skills`), and a minimal SKILL.md template inline. Directly analogous to a skills catalogue.
3. **promptfoo/promptfoo** (https://github.com/promptfoo/promptfoo): Quick Start in one command, "What can you do", "Why promptfoo" (positioning vs alternatives), screenshot of output, learn-more links.
4. **pydantic/pydantic** (https://github.com/pydantic/pydantic): short, one simple runnable example showing input coercion and the error, version-migration note, security reporting.
5. **lucaong/minisearch** (https://github.com/lucaong/minisearch): explicit "Use case" section that says when **not** to use it, features list, then progressively deeper usage (basic -> options -> suggestions -> tokenization) and compatibility.
6. Frameworks: Diataxis (https://diataxis.fr/) splits docs into tutorials, how-to guides, reference and explanation; Make a README (https://www.makeareadme.com/) checklist (name, description, badges, visuals, install, usage, support, roadmap, contributing, license); curated examples at https://github.com/matiassingers/awesome-readme.
- Common traits (judgment): value prop in the first line, a visual or proof within one screen, one copy-paste install command per surface, a 30-second runnable example, explicit "when not to use", and deeper docs linked rather than inlined. For a Claude Code plugin, `claude plugin validate` now explicitly nudges a README install line such as `/plugin install name@marketplace` (https://code.claude.com/docs/en/plugins/cli-reference).
