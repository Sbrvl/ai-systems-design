# Decisions

Each decision was put to five reviewer personas (staff engineer, product designer, security
reviewer, a recruiter reading the repo, a skeptical user). They are AI agents prompted with
those roles, each answering without seeing the others. The choice below is the strongest
answer after comparing them; dissent is recorded where it existed, and "unanimous" means
all five personas agreed. Format follows a lightweight ADR: context, decision,
consequences.

## D1. Publish from a clean orphan branch

- **Context:** history holds no secrets (gitleaks and trufflehog over all refs found one
  false positive in third-party example text), but it does hold 202 vendored third-party
  skills, informal commit messages and personal proof points.
- **Decision:** `oss-main` is an orphan branch whose first commit contains the original
  files as they were, minus personal data (proof points, a real company name, a private
  database id) and minus all third-party skills. Files that will not ship (the personal
  `CLAUDE.md`, the 206-skill catalogue, the Perfect Path doc) are removed in a reviewed PR
  so the change is visible. Every commit uses the GitHub noreply address.
- **Publishing:** force-pushing `main` does not make the old commits unreachable on GitHub:
  they stay fetchable by SHA and through force-push events in PR timelines. See
  [blockers.md](blockers.md) for the two safe options.
- **Unanimous.** `git filter-repo` was rejected: it keeps 6 commits of noise and is harder to
  audit than one clean import.

## D2. Do not vendor third-party skills

- **Context:** of 208 skills, 6 are original; the other 202 are MIT copies (byte-identical, mostly stale) of
  nine upstreams that each publish their own installable plugin. MIT would allow
  redistribution with attribution.
- **Decision:** remove them. Our `marketplace.json` lists the upstream plugins as `github`
  sources pinned to a commit, so one `/plugin marketplace add` gives users the core plugin
  and a curated, attributed set of add-ons that update from their authors.
  `THIRD_PARTY.md` records each upstream, its license and the pinned ref.
  Only add-ons that serve AI-systems design work are curated (thinking models, offer and
  pitch frameworks, marketing research, Miro, Firecrawl); general developer packs such as
  gstack and compound-engineering are better installed from their own marketplaces.
  The one upstream without a plugin (a McKinsey-style chart skill) is documented with its
  `npx skills add` command instead.
- **Unanimous.** Consequence: the repo shows clearly what is original (6 skills, now 9)
  versus curated.

## D3. Pipelines degrade gracefully instead of hard dependencies

- **Context:** the three pipelines invoke thinking-* and hormozi-* skills.
- **Decision:** no hard `dependencies` in `plugin.json`. Each beat names the add-on skill it
  prefers and carries a one-paragraph inline fallback, so a pipeline still completes with
  only the core plugin. `aisd validate` checks that every skill a pipeline names is either
  in the core plugin or provided by a plugin listed in our marketplace.
- **Unanimous.** Hard dependencies would install ~100 skills into a user's context for a
  feature they may never use, which is the top complaint about skill packs.

## D4. Advisors are archetypes, not real people

- **Decision:** the board's eight seats are named by role ("The Engineer", "The Operator",
  ...). Each seat's file credits the public writing it is inspired by, with a
  no-affiliation note, and the skill forbids inventing quotes attributed to real people.
- **Dissent:** the skeptical user preferred keeping real names with a disclaimer
  ("names are the mental model"). Rejected: speaking in a real person's voice invites
  misattribution and implies endorsement; the inspiration line keeps the mental model.

## D5. Proof points live in the user's project, not the plugin

- **Decision:** `/job-post` (formerly the bid pipeline) reads `.aisd/profile.md` from the user's project (an example
  ships as `profile.example.md`). Without a profile it writes proposals without credential
  claims and never invents any.
- **Unanimous.**

## D6. Coaching is one shared skill, on by default

- **Decision:** a small `coaching-mode` skill defines the Socratic behaviour and the
  fast-mode escape phrases once; each pipeline references it at its pause points. The
  owner's personal `CLAUDE.md` does not ship.
- **Split:** two reviewers also wanted a `userConfig` toggle. Deferred: the escape phrase
  already gives users the switch, and a config knob adds a state to test for no clear gain.

## D7. Evals build on `claude plugin eval`; Python owns the rest

- **Context:** Claude Code ships `claude plugin eval`: case directories with regex,
  tool-used, file-exists and LLM-judge graders, three runs per case, and a no-plugin
  baseline arm that reports the score delta.
- **Decision:** write suites in that native format. A typed Python CLI (`aisd`) runs the
  suite, parses `--json` output through Pydantic models (failing loudly on schema drift),
  applies per-skill thresholds and cost caps, appends to the history file and renders the
  report the docs site reads. Every PR runs the free tier: `claude plugin validate --strict`,
  `aisd validate` and the unit tests. Model-backed eval runs are manual or scheduled.
- **Unanimous.** Rejected: a custom Anthropic-SDK runner (re-implements the harness and
  cannot measure whether the skill *triggers*), promptfoo or Inspect (same gap).

## D8. Score history is a committed JSON Lines file

- **Decision:** `evals/history.jsonl`, one row per skill per run: date, git sha, model,
  judge model, pass rate, baseline delta, cost. Appended by a manual or scheduled
  workflow. Aggregates only, no transcripts. No Langfuse: no account needed to read it.
- **Unanimous.**

## D9. Docs site: Astro, static, on GitHub Pages

- **Decision:** Astro with content collections generated from the skills and pipelines,
  MiniSearch built at compile time into a small JSON index (no separate Pagefind build
  step for a ~10-skill catalogue), and no third-party requests.
- **Dissent:** Next.js static export was the initial proposal. Four of five personas chose
  Astro: the site is pure content and a framework should not be picked for familiarity.
  Astro ships no client JavaScript by default; search is the only interactive island.

## D10. The systems database stays markdown

- **Decision:** `/log-system` and `/find-system` keep markdown with YAML frontmatter in the
  user's project. `aisd validate` checks the frontmatter schema of any entries present.
  No MCP server, no Postgres with pgvector: grep over fewer than ~50 files is instant and
  free. Revisit when a user has hundreds of entries.
- **Unanimous.**

## D11. Two new skills turn the old CLAUDE.md principles into tools

- **Decision:** add `agent-pattern-ladder` (challenges each step up Anthropic's
  "Building effective agents" complexity ladder; links the article, does not copy it) and
  `cost-estimate` (running cost of a proposed AI system from a dated price table). Skip a
  router skill: Claude's description matching already routes. Each new skill gets an eval
  case that must beat the no-plugin baseline.
- **Unanimous.**

## D12. Names

- Repo `AI-Systems-Design`, plugin and marketplace `ai-systems-design`, Python package and
  CLI `aisd` (not published to PyPI), user profile directory `.aisd/`.

## D13. Cut from the public repo

- `scripts/track-application.sh` (personal Notion tracker), the copied Anthropic article
  (now a link), the 206-skill catalogue and getting-started, the Perfect Path doc (it is a
  chain of third-party skills, not original work), the broken gstack submodule pointer,
  `.DS_Store` files, and the personal `CLAUDE.md`.

## D14. Additions nobody asked for

- **The core plugin is pure prompt text:** no hooks, `bin/` or MCP servers, so installing
  it cannot execute code. Curated add-ons are third-party code pinned to a reviewed commit
  and are installed separately, one by one (security reviewer).
- **Context budget:** CI fails if the plugin's always-loaded skill descriptions exceed a
  token budget (skeptical user: "too many skills polluting context").
- **Negative-trigger evals:** each skill gets at least one case where it must *not* fire.
- **A worked example per pipeline** with real input and output, in the README and site.
- **Supply chain:** actions pinned by SHA, read-only `GITHUB_TOKEN` by default, Dependabot.
- **LLM evals are not a required PR check:** they need a paid key and never run for forks;
  the deterministic tier is the required check.
