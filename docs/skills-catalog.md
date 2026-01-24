# Skills Catalog (208)

Organized by what you're trying to do, not alphabetically. For the *sequence* of skills in each workflow, see [workflows/](./workflows/).

## Quick decision pivots

| When you need to... | Reach for | Cluster |
| --- | --- | --- |
| Build a full Upwork bid package (doc + Miro spec + Loom script) | `/upwork-job` | Custom |
| Process a client call | `/client-call` | Custom |
| Stress-test your own idea | `/novel-idea` | Custom |
| Get an 8-advisor verdict on anything | `/ask-the-board` | Custom |
| Add a system to your portfolio DB | `/log-system` | Custom |
| Find prior systems by client / stack / category | `/find-system` | Custom |
| Decompose a problem to root cause | `/thinking-five-whys-plus`, `/thinking-first-principles` | Thinking |
| Estimate without data | `/thinking-fermi-estimation` | Thinking |
| Make the offer irresistible | `/hormozi-offer`, `/bonus-stack` | Hormozi |
| Set value-anchored pricing | `/pricing-strategy`, `/value-perception` | Hormozi |
| Write conversion-grade copy | `/copywriting`, `/landing-page-copy` | Marketing / Hormozi |
| Find the right market | `/market-research`, `/customer-research`, `/competitor-profiling` | Hormozi / Marketing |
| Draw a system architecture | `/miro-diagram` + `/miro-doc` + `/miro-table` | Miro |
| Produce a boardroom-grade PDF | `/mckinsey-visualization` + `/make-pdf` | Viz / gstack |
| Pull data from the web | `/firecrawl`, `/scrape`, `/browse` | Research |
| Plan a feature | `/spec`, `/ce-plan`, `/ce-brainstorm` | gstack / CE |
| Compound learnings across projects | `/ce-compound` → `docs/solutions/` | CE |

---

## Cluster 1 — Custom pipelines (6)

The hand-built workflows specifically for AI-systems consulting in this workspace.

| When you have... | Run | Output |
| --- | --- | --- |
| An Upwork job description | `/upwork-job` | `upwork/<slug>/` — 5 files: ANALYSIS + CLIENT_DOC + LOOM_SCRIPT (Hormozi 2-3 min) + PROPOSAL. Orchestrator — invokes `/thinking-jobs-to-be-done`, mini `/ask-the-board`, `/hormozi-hooks` |
| Call notes / transcript / Wispr dictation | `/client-call` | `calls/<client>/` — 4 files: ANALYSIS (with Miro spec) + CLIENT_DELIVERABLE + NEXT_CALL. Orchestrator — invokes `/thinking-socratic`, `/thinking-five-whys-plus`, `/thinking-jobs-to-be-done`, full `/ask-the-board`, `/objection-destroyer` |
| Your own idea | `/novel-idea` | `ideas/<slug>/` — 3 files: IDEA + BOARDROOM + VERDICT (BUILD / PILOT / SHELVE + 7-day plan). Orchestrator — invokes `/thinking-steel-manning`, `/thinking-inversion`, `/thinking-fermi-estimation`, `/market-research`, full `/ask-the-board` with vetoes, `/thinking-opportunity-cost` |
| Any proposal needing stress-test | `/ask-the-board` | `BOARDROOM.md` — 8-advisor debate, R1 + R2 |
| A shipped (or pitched) system to record | `/log-system` | `docs/systems/<slug>.md` + index row in `docs/systems/README.md` |
| A question about prior work ("have I built X for ecommerce?") | `/find-system` | Ranked matches with reusable pieces from past systems |

Full sequence and beats: [workflows/](./workflows/).

---

## Cluster 2 — Thinking frameworks (39)

Mental models for decomposition, decision-making, and stress-testing. Entry point: `/thinking-model-router` picks the right one for your situation.

### Decision pivots

| Stuck on... | Reach for |
| --- | --- |
| What kind of problem is this? | `/thinking-cynefin` |
| Find systemic root | `/thinking-five-whys-plus`, `/thinking-kepner-tregoe` |
| Strip "always done this way" | `/thinking-first-principles` |
| Stress-test a plan | `/thinking-pre-mortem`, `/thinking-inversion` |
| Downstream effects | `/thinking-second-order`, `/thinking-systems`, `/thinking-feedback-loops` |
| Pick highest-leverage move | `/thinking-leverage-points`, `/thinking-theory-of-constraints` |
| Estimate without data | `/thinking-fermi-estimation` |
| Reversible vs not | `/thinking-reversibility` |
| Time-pressured decision | `/thinking-ooda` |
| Audit my own bias | `/thinking-debiasing`, `/thinking-circle-of-competence`, `/thinking-steel-manning`, `/thinking-red-team` |
| Update belief with evidence | `/thinking-bayesian`, `/thinking-probabilistic` |
| Pick from many candidates | `/thinking-opportunity-cost` |
| Reframe a feature debate | `/thinking-jobs-to-be-done` |
| Simplify | `/thinking-occams-razor`, `/thinking-via-negativa` |

### Full list

`thinking-archetypes`, `thinking-bayesian`, `thinking-bounded-rationality`, `thinking-circle-of-competence`, `thinking-cynefin`, `thinking-debiasing`, `thinking-dual-process`, `thinking-effectuation`, `thinking-feedback-loops`, `thinking-fermi-estimation`, `thinking-first-principles`, `thinking-five-whys-plus`, `thinking-inversion`, `thinking-jobs-to-be-done`, `thinking-kepner-tregoe`, `thinking-leverage-points`, `thinking-lindy-effect`, `thinking-map-territory`, `thinking-margin-of-safety`, `thinking-model-combination`, `thinking-model-router`, `thinking-model-selection`, `thinking-occams-razor`, `thinking-ooda`, `thinking-opportunity-cost`, `thinking-pre-mortem`, `thinking-probabilistic`, `thinking-red-team`, `thinking-regret-minimization`, `thinking-reversibility`, `thinking-scientific-method`, `thinking-second-order`, `thinking-socratic`, `thinking-steel-manning`, `thinking-systems`, `thinking-theory-of-constraints`, `thinking-thought-experiment`, `thinking-triz`, `thinking-via-negativa`

---

## Cluster 3 — Marketing (Corey Haines) (43)

Production-grade marketing skills for SaaS / B2B / agency work. Read `.agents/product-marketing.md` automatically.

### Decision pivots

| When you need to... | Reach for |
| --- | --- |
| Set ICP / positioning context | `/product-marketing` ← always first |
| Optimize a landing page or signup flow | `/cro`, `/signup`, `/onboarding`, `/popups`, `/paywalls` |
| Write or improve copy | `/copywriting`, `/copy-editing` |
| Build a multi-touch outbound sequence | `/cold-email`, `/emails`, `/sms` |
| Audit & fix SEO | `/seo-audit`, `/ai-seo`, `/programmatic-seo`, `/site-architecture`, `/schema`, `/content-strategy` |
| Plan a launch | `/launch`, `/directory-submissions`, `/lead-magnets` |
| Get paid acquisition working | `/ads`, `/ad-creative` |
| Test & measure | `/ab-testing`, `/analytics` |
| Reduce churn / drive referrals | `/churn-prevention`, `/referrals`, `/community-marketing`, `/co-marketing`, `/free-tools` |
| Profile competition | `/competitor-profiling`, `/competitors` |
| Plan top-down | `/marketing-plan`, `/marketing-ideas`, `/marketing-psychology` |
| Equip sales | `/sales-enablement`, `/prospecting`, `/revops` |
| Other content forms | `/social`, `/image`, `/video`, `/aso` |

### Full list

`ab-testing`, `ad-creative`, `ads`, `ai-seo`, `analytics`, `aso`, `churn-prevention`, `co-marketing`, `cold-email`, `community-marketing`, `competitor-profiling`, `competitors`, `content-strategy`, `copy-editing`, `copywriting`, `cro`, `customer-research`, `directory-submissions`, `emails`, `free-tools`, `image`, `launch`, `lead-magnets`, `marketing-ideas`, `marketing-plan`, `marketing-psychology`, `onboarding`, `paywalls`, `popups`, `pricing`, `product-marketing`, `programmatic-seo`, `prospecting`, `referrals`, `revops`, `sales-enablement`, `schema`, `seo-audit`, `signup`, `site-architecture`, `sms`, `social`, `video`

---

## Cluster 4 — Hormozi business intelligence (17)

Grand Slam Offers, value-equation pricing, objection killing. Built for AI-system pitches.

### Decision pivots

| When you need to... | Reach for |
| --- | --- |
| Build the offer from scratch | `/hormozi-offer`, `/idea-to-product` |
| Audit an existing offer | `/audit-offer` |
| Generate positioning angles | `/offer-angles` |
| Raise perceived value | `/value-perception`, `/bonus-stack`, `/value-accelerator`, `/effort-reduction` |
| Pick delivery mode | `/dfy-dwy-diy`, `/business-model`, `/productize` |
| Price it | `/pricing-strategy` |
| Find / validate market | `/market-research` |
| Kill objections | `/objection-destroyer` |
| Write the pitch | `/hormozi-pitch` |
| Write the landing page | `/landing-page-copy` |
| Generate hooks for content/ads | `/hormozi-hooks` |

### Full list

`audit-offer`, `bonus-stack`, `business-model`, `dfy-dwy-diy`, `effort-reduction`, `hormozi-hooks`, `hormozi-offer`, `hormozi-pitch`, `idea-to-product`, `landing-page-copy`, `market-research`, `objection-destroyer`, `offer-angles`, `pricing-strategy`, `productize`, `value-accelerator`, `value-perception`

---

## Cluster 5 — Miro automation (6)

Pair with the Miro MCP connector. Use these to turn a system design into a board the client can see.

| When you need to... | Reach for |
| --- | --- |
| Architecture diagram on a board | `/miro-diagram` |
| Docs-style markdown on the board | `/miro-doc` |
| Tables on the board | `/miro-table` |
| List / explore items on a board | `/miro-browse` |
| Visual code review from a PR | `/miro-code-review` |
| Extract board specs to local files | `/miro-code-spec` |

---

## Cluster 6 — Compound Engineering (39)

Strategy → ideate → brainstorm → plan → execute → review → **compound**. `/ce-compound` is the killer skill: it writes learnings into `docs/solutions/`, and next project's `/ce-brainstorm` / `/ce-plan` reads them as grounding.

### Decision pivots

| When you need to... | Reach for |
| --- | --- |
| Set product strategy | `/ce-strategy` |
| Explore big ideas before brainstorming | `/ce-ideate` |
| Brainstorm requirements | `/ce-brainstorm` |
| Turn idea into implementation plan | `/ce-plan` |
| Execute work cleanly | `/ce-work`, `/ce-worktree` |
| Debug systematically | `/ce-debug` |
| Review code before merge | `/ce-code-review` |
| Review docs | `/ce-doc-review` |
| Polish/simplify/optimize code | `/ce-polish`, `/ce-simplify-code`, `/ce-optimize` |
| Capture learnings | `/ce-compound`, `/ce-compound-refresh` |
| Search prior sessions across agents | `/ce-sessions` |
| Search Slack for org context | `/ce-slack-research` |
| Generate demo reel for a PR | `/ce-demo-reel` |
| Commit / PR | `/ce-commit`, `/ce-commit-push-pr`, `/ce-resolve-pr-feedback` |
| Write release notes | `/ce-release-notes` |
| Frontend design that's not AI slop | `/ce-frontend-design` |
| Validate via human-in-the-loop on markdown | `/ce-proof` |
| Promote / dogfood | `/ce-promote`, `/ce-dogfood-beta` |
| Run product analytics window | `/ce-product-pulse` |

### Full list

`ce-agent-native-architecture`, `ce-agent-native-audit`, `ce-brainstorm`, `ce-clean-gone-branches`, `ce-code-review`, `ce-commit`, `ce-commit-push-pr`, `ce-compound`, `ce-compound-refresh`, `ce-debug`, `ce-demo-reel`, `ce-dhh-rails-style`, `ce-doc-review`, `ce-dogfood-beta`, `ce-frontend-design`, `ce-gemini-imagegen`, `ce-ideate`, `ce-optimize`, `ce-plan`, `ce-polish`, `ce-product-pulse`, `ce-promote`, `ce-proof`, `ce-release-notes`, `ce-report-bug`, `ce-resolve-pr-feedback`, `ce-riffrec-feedback-analysis`, `ce-sessions`, `ce-setup`, `ce-simplify-code`, `ce-slack-research`, `ce-strategy`, `ce-test-browser`, `ce-test-xcode`, `ce-update`, `ce-work`, `ce-work-beta`, `ce-worktree`, `lfg`

---

## Cluster 7 — Research / visualization (2)

External installs that don't fit elsewhere.

| When you need to... | Reach for |
| --- | --- |
| Web search, scrape, crawl, browser automation | `/firecrawl` (needs `firecrawl login` once) |
| Boardroom-grade slides + 11 chart types | `/mckinsey-visualization` |

---

## Cluster 8 — gstack engineering & QA (56)

The gstack toolkit (`/spec`, `/investigate`, `/qa`, `/ship`, design + plan reviews, iOS, etc.). Most useful pieces for AI-systems consulting:

### Decision pivots (selected)

| When you need to... | Reach for |
| --- | --- |
| Turn vague intent into a spec | `/spec` |
| Systematic debugging | `/investigate` |
| QA a web app | `/qa`, `/qa-only` |
| Multi-perspective plan review | `/autoplan` (or `/plan-ceo-review`, `/plan-eng-review`, `/plan-design-review`, `/plan-devex-review`) |
| Design consultation / system | `/design-consultation`, `/design-html`, `/design-shotgun` |
| Visual QA | `/design-review`, `/devex-review` |
| Pull data from web pages | `/scrape`, `/browse` |
| Build a knowledge graph from any input | `/graphify` |
| Render markdown to PDF | `/make-pdf` |
| Save / restore session context | `/context-save`, `/context-restore` |
| Manage project learnings | `/learn` |
| Generate docs from code | `/document-generate`, `/document-release` |
| YC-style office hours | `/office-hours` |
| Ship / deploy / land PR | `/ship`, `/land-and-deploy` |
| Health / retro / canary | `/health`, `/retro`, `/canary` |
| Restrict edits to a directory for safety | `/freeze`, `/unfreeze`, `/guard`, `/careful` |
| Security review | `/cso` |
| OpenAI Codex wrapper | `/codex` |
| Benchmark performance regressions | `/benchmark`, `/benchmark-models` |
| iOS workflows | `/ios-qa`, `/ios-fix`, `/ios-design-review`, `/ios-sync`, `/ios-clean` |

### Full list (gstack-tagged)

`_gstack-command`, `autoplan`, `benchmark`, `benchmark-models`, `browse`, `canary`, `careful`, `codex`, `connect-chrome`, `context-restore`, `context-save`, `cso`, `design-consultation`, `design-html`, `design-review`, `design-shotgun`, `devex-review`, `document-generate`, `document-release`, `freeze`, `graphify`, `gstack`, `gstack-upgrade`, `guard`, `health`, `investigate`, `ios-clean`, `ios-design-review`, `ios-fix`, `ios-qa`, `ios-sync`, `land-and-deploy`, `landing-report`, `learn`, `make-pdf`, `office-hours`, `open-gstack-browser`, `pair-agent`, `plan-ceo-review`, `plan-design-review`, `plan-devex-review`, `plan-eng-review`, `plan-tune`, `qa`, `qa-only`, `retro`, `review`, `scrape`, `setup-browser-cookies`, `setup-deploy`, `setup-gbrain`, `ship`, `skillify`, `spec`, `sync-gbrain`, `unfreeze`

---

## Where to look up a workflow sequence

Catalogues tell you *which skill*. Workflow docs tell you *in what order*:

- [01 — Upwork job bid](./workflows/01-upwork-job.md) (5 min, `/upwork-job`)
- [02 — Client call debrief](./workflows/02-client-call.md) (10–15 min, `/client-call`)
- [03 — Novel idea pressure test](./workflows/03-novel-idea.md) (15–20 min, `/novel-idea`)
- [04 — Perfect Path](./workflows/04-perfect-path.md) (1–3 sessions, full engagement)
