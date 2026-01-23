# AI-Systems-Design

A workspace for designing AI systems and presenting them to leads with consulting-grade reports, Miro board visuals, and an offer they'll buy.

Skills are installed globally in `~/.claude/skills/` and mirrored project-local in `.claude/skills/`. Invoke by name (`/miro-diagram`, `/ce-plan`, `/ask-the-board`) or let Claude auto-trigger by context.

> **New here?** Do the [Setup](#setup) section below first (5 min), then read [docs/getting-started.md](./docs/getting-started.md) — runs you through your first pipeline in 10 minutes.
>
> **Forgot which skill does what?** See [docs/skills-catalog.md](./docs/skills-catalog.md) — all 208 skills categorized by decision.
>
> **Need a workflow sequence?** See [docs/workflows/](./docs/workflows/) — the 4 pipelines with exact skill order.
>
> **Looking up past systems?** See [docs/systems/](./docs/systems/) — portfolio database. `/log-system` adds entries (auto-detects from pipeline runs); `/find-system` queries by client, stack, category, or vague similarity.

---

## Setup

Do this once before running any pipeline. Miro and Notion connect through [claude.ai](https://claude.ai). Firecrawl is a CLI install. No config files to edit.

### Connect Miro

**What it's for:** Miro is the visual deliverable layer. Every time a pipeline finishes designing a system, Claude builds the architecture diagram directly on a Miro board — components, data flow, AI layer boundaries, all laid out. That board is what you screen-record for your Loom and what you send to the client as proof you've thought the system through. Without this connection, you get text descriptions only; with it, you get a shareable board the client can open and explore.

1. Go to [claude.ai](https://claude.ai) and sign in with the same account you use with Claude Code.
2. Click your profile picture (bottom-left) → **Settings** → **Integrations**.
3. Find **Miro** → click **Connect**.
4. Authorize with your Miro account and click **Allow**.

**Verify:** In Claude Code, type `List my Miro boards`. You should see your boards listed.

### Connect Notion

**What it's for:** Notion is the client record layer. After every Upwork application, Claude automatically creates a row in the Upwork database with three things attached: the full client document (the written report), the Loom bullet points (your talking script), and the Miro board link. This means every application is logged, searchable, and ready to hand off — you never lose track of what you sent to whom. There's also a daily metric tracker database where Claude logs how many applications went out each day.

1. On [claude.ai](https://claude.ai) → **Settings** → **Integrations**.
2. Find **Notion** → click **Connect**.
3. Authorize with your Notion account.
4. When Notion asks which pages to grant access to, select at minimum:
   - The **Upwork** database (one row per application)
   - The **Upwork Application Metric Tracker** database (daily stats)
5. Click **Allow access**.

**Verify:** In Claude Code, type `Query the Upwork database in Notion and show me the most recent entry`. You should get a real row back.

### Connect Firecrawl

**What it's for:** Firecrawl is the research layer. When you're building a proposal for a client, you often need live data — what their competitors are doing, what people are saying on G2 or Reddit, what the job post actually signals about their stack. Firecrawl searches the web, scrapes pages that Claude can't access natively (JavaScript-heavy sites, long articles), and returns clean readable content. It runs via the `/firecrawl` skill and is triggered automatically during competitor profiling and market research phases.

1. Install the CLI:
   ```bash
   npm install -g firecrawl-cli
   ```
2. Authenticate:
   ```bash
   firecrawl auth
   ```
   Follow the prompt — it opens a browser to sign in to your Firecrawl account (free tier gives 500 credits/month).

**Verify:** Run `firecrawl --status`. You should see `Authenticated` and your credit balance.

### If something doesn't work

- **"I don't have access to Miro/Notion"** — go back to claude.ai → Integrations → disconnect and reconnect.
- **Notion connected but Claude can't see the database** — open Notion → find the database → `...` menu → Connections → add Claude.
- **Tools work in the browser but not in Claude Code** — make sure you're signed in with the same account on both claude.ai and Claude Code.

---

## Skill clusters (≈200 skills)

| Cluster | Source | Skills | Role in the workflow |
| --- | --- | --- | --- |
| **Compound Engineering** | [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin) | 39 (`ce-*`) | Strategy → ideate → brainstorm → plan → execute → review → **compound** (learnings into `docs/solutions/`, read by next project) |
| **Thinking models** | [tjboudreaux/cc-thinking-skills](https://github.com/tjboudreaux/cc-thinking-skills) | 39 (`thinking-*`) | Decompose, find root cause, stress-test feasibility, pick pathways |
| **Marketing (Corey Haines)** | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | 43 | Positioning, copy, CRO, SEO, paid, retention, launch, sales enablement |
| **Hormozi business intel** | [alexsmedile/hormozi-skills](https://github.com/alexsmedile/hormozi-skills) | 17 | Grand Slam Offer, value engineering, pricing, objection killing, pitch |
| **Miro automation** | [miroapp/miro-ai](https://github.com/miroapp/miro-ai) | 6 (`miro-*`) | Diagram + doc + table on the board (uses Miro MCP) |
| **McKinsey-style visuals** | [kgraph57/mckinsey-style-visualization-skill](https://github.com/kgraph57/mckinsey-style-visualization-skill) | 1 | Boardroom-grade slide/infographic generation |
| **Web research** | [alexsmedile/firecrawl-lean](https://github.com/alexsmedile/firecrawl-lean) | 1 (`/firecrawl`) | Search, scrape, crawl, browser automation |
| **Custom skills (workspace)** | local | 6 | Fast pipelines: `/upwork-job` · `/client-call` · `/novel-idea`. Stress-test: `/ask-the-board` (8 advisors, 2 rounds, vetoes). Portfolio DB: `/log-system` · `/find-system` |
| **gstack** | already installed | 55 | `/spec`, `/investigate`, `/make-pdf`, `/graphify`, `/learn`, `/document-generate`, `/browse`, `/design-*`, `/plan-*-review`, `/ship`, `/land-and-deploy`, … |

What was filtered out (not installed):
- **Superpowers (obra)** — 150k stars but a CODE-engineering methodology (TDD, git worktrees, subagent code reviews). Overlaps with `/spec`, the thinking skills, and Compound Engineering's planning. Adds noise to a consulting workflow.
- **Yoichiojima consultant** — earlier replaced by Corey Haines marketing for the parts you actually use; thinking skills cover the analysis side.
- **Prompt-architect / generic AI-expert skills** — folded into `/ask-the-board` as the Karpathy seat. You don't need a separate "AI expert" skill; you need an AI expert who votes on every proposal, which is what the board does.

---

## Four starting points — pick by what you have

Every project ends with the same artifacts (system design + documentation + talking points). What changes is what you walk in with and how much time the pipeline takes.

| Starting point | Skill | Time | What you do | What you get back |
| --- | --- | --- | --- | --- |
| **Upwork job description** | `/upwork-job` | 15–20 min | Paste the raw Upwork posting | 5 files: `ANALYSIS.md` (signal + JTBD + system + Miro spec + mini-board) · `CLIENT_DOC.md` · `LOOM_SCRIPT.md` (Hormozi-style 2-3 min) · `PROPOSAL.md` |
| **Client call debrief** | `/client-call` | 15–20 min | Paste transcript, type a summary, or speak via Wispr Flow | 4 files: `ANALYSIS.md` (signal + 5-whys + JTBD + system + Miro spec + boardroom + objections) · `CLIENT_DELIVERABLE.md` (followup + one-pager with Miro link) · `NEXT_CALL.md` |
| **Novel idea (your own)** | `/novel-idea` | 15–20 min | Describe a system you've been thinking about | 3 files: `IDEA.md` (articulation + steel-man/inverse + market + validation + architecture) · `BOARDROOM.md` · `VERDICT.md` (**BUILD / PILOT / SHELVE** + 7-day plan) |
| **Confirmed engagement** | Perfect Path (8 phases) | 1–3 sessions | Run phases in order over several work sessions | Miro board + McKinsey-grade PDF + 3-length pitch + boardroom verdict + `docs/solutions/` learning |

The four pipelines escalate in stakes and time. The first three are **starting points** — they get you from raw input to a defensible package fast. The fourth is the deep engagement workflow.

---

## Workflow 1 — Upwork 5-minute pipeline

**Trigger:** paste an Upwork job description, or type `/upwork`. The `/upwork-job` skill handles it.

### What happens

The skill runs 6 timed beats in 5 minutes wall-clock:

| Beat | Time | What it does |
| --- | --- | --- |
| 1. Parse | 30s | Extracts title, real problem, budget signal, red/green flags from the job |
| 2. Design | 60s | One-shot system architecture (no exploration — picks the strongest path) |
| 3. Mini-board | 60s | Karpathy + Hormozi + Graham give a one-round verdict. If any says NO, the skill iterates once. |
| 4. Documentation | 90s | Builds `DOCUMENTATION.md` — the artifact the client can read or be sent |
| 5. Talking points | 60s | Builds `TALKING_POINTS.md` — exact sentences you can say on the call, plus the ≤300-word Upwork proposal text |

### What you get back

```
upwork/
  <YYYY-MM-DD>-<job-slug>/
    JOB.md            ← original job description, saved verbatim
    ANALYSIS.md       ← Beats 1-3 (signals, architecture, board verdict)
    DOCUMENTATION.md  ← what to send the client
    TALKING_POINTS.md ← what to say on the call + questions to ask them
    PROPOSAL.md       ← isolated Upwork message text, ready to paste
```

### How to use it (the actual flow)

1. Open Upwork, find a job, copy the full description (title + body + budget + skills)
2. Paste it into Claude here in this workspace
3. Wait ~5 minutes
4. Read `TALKING_POINTS.md` before any reply or call
5. Paste `PROPOSAL.md` into Upwork
6. If the client engages, send `DOCUMENTATION.md` as the follow-up

### What you say when you present (auto-generated in `TALKING_POINTS.md`)

The talking points file contains the exact sentences for every common moment in the conversation:

- **Opening line** — mirrors their stated problem in their words, then proposes the system
- **"How does it work?"** — the 3-sentence data-flow walkthrough
- **"What will it cost?"** — outcome-anchored pricing answer with ROI breakeven
- **"How long?"** — specific timeline with under-promise framing
- **Price objection response** — acknowledge → reframe → smaller-tier option
- **"Have you done this before?"** — honest path (direct / adjacent / paid-prototype)
- **5 questions YOU ask THEM** — designed to surface the real KPI, decision-maker, hidden constraints, urgency, budget

### Hard rules (baked into the skill)

- No clarifying questions before the beats start — assumptions are flagged inline
- Use the client's exact words, not your synonyms
- Never open the Upwork proposal with "Hi" / "Hello" — lead with substance
- Out-of-scope section is mandatory in every documentation file (kills scope creep at the proposal stage)

---

## Workflow 2 — Client call debrief (10–15 min)

**Trigger:** Paste a transcript, type a summary of the call, or speak via Wispr Flow (voice → text). Type `/client-call` or just describe the call. The `/client-call` skill handles all three input modes.

### Input modes (skill auto-detects)

| Mode | Tells | Treatment |
| --- | --- | --- |
| **A — Verbatim transcript** | Speaker labels, timestamps, Q/A turns | Lightly cleaned, attribution preserved |
| **B — Typed summary** | Past-tense bullets, "they said / I told them" | Marked as your recollection, not their words |
| **C — Wispr / dictation** | No punctuation, run-ons, self-corrections, "actually wait" | Punctuated, segmented, `[USER]` vs `[CLIENT — paraphrased]` tagged, ambiguities flagged inline |

### The 6 beats

| Beat | Time | What it does |
| --- | --- | --- |
| 1. Clean | 60s | Punctuate Wispr text; tag speakers; flag ambiguities |
| 2. Extract signal | 90s | Their words vs your interpretation, stated vs implied pain, decision-makers, budget signal, your commitments, open questions |
| 3. Map system | 2 min | Job-to-be-done, architecture, 2+ alternatives considered, explicit out-of-scope, client-specific risks |
| 4. Full board | 3 min | All 8 advisors weigh in (this is a real engagement, not a cold bid — Karpathy, Hormozi, Amodei, Hoffman, Brown, Graham, Godin, Alexander) |
| 5. Follow-up package | 3 min | Paste-ready message + one-page documentation + next-call agenda + talking points |
| 6. Gaps | 60s | What you should have asked, what to verify, every promise you made tagged KEEP / SOFTEN / RETRACT |

### What you get back

```
calls/
  <YYYY-MM-DD>-<client-slug>/
    CALL_NOTES.md       ← cleaned input
    CALL_ANALYSIS.md    ← their words vs your interpretation
    SYSTEM.md           ← proposed architecture
    BOARDROOM.md        ← 8-advisor verdict
    FOLLOWUP.md         ← message to send today
    DOCUMENTATION.md    ← one-pager for their team
    NEXT_CALL.md        ← agenda + talking points
    GAPS.md             ← what to clarify next time
```

### Hard rules

- Distinguish their words from your interpretation (Wispr blurs this — re-separate in Beat 2)
- Every committed promise gets logged twice (Beat 2 + Beat 6) — this is where margin disappears
- Follow-up never opens with "Thanks for the call" — leads with a callback to something they specifically said
- Full board, not mini-board (confirmed conversations have higher stakes than cold bids)
- If 3+ advisors vote NO that you can't address: next call is a re-scoping call, not a pricing call

---

## Workflow 3 — Novel idea pressure test (15–20 min)

**Trigger:** Describe a system you've been thinking about — your own idea, no client, no brief. Type `/novel-idea` or just pitch it. The `/novel-idea` skill is ruthless on purpose, because you can't stress-test your own idea.

### Why this is its own pipeline

When you came up with the idea, you're biased toward it. This skill defaults to skepticism: **8 out of 10 ideas should be PILOT or SHELVE, not BUILD.** It forces the board to push back, then maps the next 7 days concretely.

### The 6 beats

| Beat | Time | What it does |
| --- | --- | --- |
| 1. Articulate | 90s | One-liner, who-for, problem, why-now, why-you, 12-month success metric — gaps flagged `[USER UNCLEAR]` |
| 2. Steel-man + inverse | 2 min | Strongest case FOR, strongest case AGAINST, assumptions tagged VERIFIED / CHEAPLY / EXPENSIVELY / UNVERIFIABLE |
| 3. Market reality | 3 min | Fermi user count, willingness-to-pay signal, 3 micro-niches, cheapest validation experiment with kill/confirm criteria |
| 4. Architecture | 3 min | Plain-English description, 3-component MVP, 6-month full version, build-vs-integrate per component, hardest technical risk |
| 5. Full board | 4 min | All 8 advisors, Round 1 + Round 2. **Karpathy, Hormozi, Brown have vetoes.** |
| 6. Verdict | 2 min | Opportunity cost analysis + **BUILD / PILOT / SHELVE** + 7-day next-action plan |

### What you get back

```
ideas/
  <YYYY-MM-DD>-<idea-slug>/
    IDEA.md
    STEEL_AND_INVERSE.md
    MARKET.md
    ARCHITECTURE.md
    BOARDROOM.md
    VERDICT.md          ← the file that matters
```

If verdict = SHELVE, the folder moves to `ideas/shelved/` with a 1-line shelf reason and a "re-open if X" condition.

### The verdict logic

| Verdict | Conditions | Output |
| --- | --- | --- |
| **BUILD** | 3+ confidence levels HIGH, board mostly YES, ≥1 assumption verified outside your head, no veto from Karpathy / Hormozi / Brown | 7-day plan ending in something visible to a stranger |
| **PILOT** | Medium confidence, OR a single critical assumption needs verifying | 7-day cheap experiment with explicit kill criterion and confirm criterion |
| **SHELVE** | 2+ confidence levels LOW, OR any veto triggered, OR opportunity cost shows clear better use | Archived with "re-open if X" condition |

### Hard rules

- Default skeptical — the user's excitement is biasing the simulation
- If all 8 advisors vote YES on Round 1, re-run the board harder
- Karpathy (AI feasibility), Hormozi (real demand), Brown (integrity) hold vetoes — any NO blocks BUILD
- Verdict file must end with day-by-day actions, not "validate market fit"
- Opportunity cost is mandatory — what else could the next 30 days / 6 months go toward?
- PILOT is the most common verdict; BUILD is rare; SHELVE is graceful

---

## Workflow 4 — The Perfect Path (8 phases, for confirmed engagements)

One workflow. Same path no matter the starting point — only Phase 1 branches.

> Every project ends with three artifacts: **(1)** a Miro board, **(2)** a McKinsey-grade PDF report, **(3)** a pitch the lead will buy. Plus a fourth: **a learning doc in `docs/solutions/` that makes the next project faster.**

### Phase 0 — Set up the project (~5 min, once per engagement)

1. `/ce-strategy` → writes `STRATEGY.md` (target problem, approach, success metrics)
2. `/product-marketing` → writes `.agents/product-marketing.md` (ICP, positioning, problem framing) — every Corey Haines skill auto-reads this
3. Check `docs/solutions/` for prior learnings — if `/ce-compound` has run before in this workspace, those patterns ground the rest

### Phase 1 — Understand the problem (branches by starting point)

**A. From a project description / brief:**
- `/spec` → 5-phase executable spec
- `/thinking-socratic` → surface hidden assumptions in the brief

**B. From a company description (you researched the lead):**
- `/competitor-profiling` → profile their landscape
- `/customer-research` → find their actual pain
- `/firecrawl` → pull G2 reviews, forums, public signals

**C. From a client conversation transcript:**
- Save the raw transcript to `transcripts/<lead>-<date>.md`
- `/thinking-socratic` → pull what was assumed, vague, or contradicted
- `/objection-destroyer` → list every objection raised verbatim

**Then converge (regardless of starting point):**
- `/thinking-five-whys-plus` → chain "why" until you hit the systemic root
- `/thinking-jobs-to-be-done` → reframe from features to the job they're hiring you for
- `/thinking-first-principles` → strip "always done this way" assumptions

### Phase 2 — Explore the solution space

- `/ce-ideate` → generate and evaluate big-picture approaches
- `/ce-brainstorm` → interactive Q&A to nail requirements
- `/thinking-pre-mortem` → assume the plan failed, reason backward
- `/thinking-second-order` → "and then what?" across horizons
- `/thinking-leverage-points` → rank candidate interventions
- `/thinking-reversibility` → which decisions are one-way doors vs two-way

### Phase 3 — Stress-test through the board (Round 1) ⚡

- `/ask-the-board` against the **leading approach** (not all 3 candidates — pick the strongest first)
- The 8 advisors argue independently, then rebut each other. Karpathy will check the AI architecture; Hormozi will check whether the value is obvious; Amodei will check safety at scale.
- **Kill conditions** from any advisor that survive Round 2 are non-negotiable. Honor them or pick a different approach and re-board.

### Phase 4 — Design the system

- `/ce-plan` → turn the approach into a detailed implementation plan
- `/miro-diagram` → architecture on Miro (system components, data flow, AI layer boundaries)
- `/miro-doc` → decision rationale ("why this, not that")
- `/miro-table` → component matrix (what each piece does, owner, dependency)
- `/thinking-margin-of-safety` → size buffers for capacity, latency, error rates
- `/thinking-fermi-estimation` → ROI, time, cost order-of-magnitude
- `/thinking-systems` → trace cross-component effects before committing

### Phase 5 — Frame the business case

- `/hormozi-offer` → Grand Slam Offer (avatar, obstacles, value stack, guarantee)
- `/pricing-strategy` → value-anchored pricing with tiers + justification narrative
- `/value-perception` + `/bonus-stack` → raise perceived value without raising cost
- `/objection-destroyer` → map every objection to a proof point + bonus
- `/dfy-dwy-diy` → pick the delivery mode (Done-For-You vs With-You vs It-Yourself)
- `/hormozi-pitch` → short, medium, long versions
- `/landing-page-copy` → if the lead needs a deal-room asset

### Phase 6 — Stress-test through the board (Round 2) ⚡

- `/ask-the-board` against the **full proposal** (system + pricing + offer + pitch)
- This is the final gate before sending. Hormozi will check the offer. Brown will check whether it's manipulative. Graham will check whether it's actually clear. Alexander will check whether the whole system has integrity.
- If the board's tally is split, you're not done. Iterate the weakest part and re-board.

### Phase 7 — Package the deliverable

- `/mckinsey-visualization` → cover slide + 11 chart types (waterfall for ROI, before/after, market share, gap analysis, strategic framework)
- Assemble into a single markdown
- `/make-pdf` → boardroom-quality PDF
- `/miro-doc` + `/miro-table` → mirror the report back into the Miro board so the lead sees one source of truth

### Phase 8 — Close the compound loop ⚡

This is what makes the next project faster than this one. Do not skip.

- `/ce-compound` → writes learnings into `docs/solutions/` (patterns that worked, dead ends, advisor positions that flipped)
- `/learn` → capture project-specific learnings
- Append a summary to `~/vault/logs/ai-systems-design/<date>.md`
- The next Phase 0 will read these — your `docs/solutions/` becomes a private consulting playbook that grows with each engagement.

---

## Quick-reference decision triggers

| You're about to… | Run this first |
| --- | --- |
| Send a proposal to a lead | `/ask-the-board` |
| Commit to a one-way-door architecture | `/thinking-reversibility` + `/ask-the-board` |
| Quote a price | `/pricing-strategy` + `/value-perception` |
| Write the report | `/mckinsey-visualization` |
| Design the system visual | `/miro-diagram` |
| Defend an early decision | `/thinking-debiasing` |
| Reject the user's strong opinion | `/thinking-steel-manning` |
| Estimate a number you can't measure | `/thinking-fermi-estimation` |
| Find the systemic root of a pain | `/thinking-five-whys-plus` |
| Recall what worked last time | check `docs/solutions/` (populated by `/ce-compound`) |

---

## Deliverable checklist per project

- [ ] `STRATEGY.md` from `/ce-strategy`
- [ ] `.agents/product-marketing.md` from `/product-marketing`
- [ ] Miro board: architecture diagram + decision doc + component table
- [ ] `BOARDROOM.md` from Round 1 (approach) and Round 2 (full proposal)
- [ ] Pitch (short / medium / long) from `/hormozi-pitch`
- [ ] Objection map from `/objection-destroyer`
- [ ] McKinsey-style PDF from `/mckinsey-visualization` + `/make-pdf`
- [ ] Learning doc in `docs/solutions/` from `/ce-compound`
- [ ] Session log in `~/vault/logs/ai-systems-design/<date>.md`

---

## Install layout

- Live skills: `~/.claude/skills/<skill-name>/SKILL.md`
- Upstream clones: `~/.claude/skill-sources/` (run `git pull` to upgrade)
- Custom skills (made in this workspace): `~/.claude/skills/ask-the-board/`

Sources:
- [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)
- [alexsmedile/hormozi-skills](https://github.com/alexsmedile/hormozi-skills)
- [tjboudreaux/cc-thinking-skills](https://github.com/tjboudreaux/cc-thinking-skills)
- [miroapp/miro-ai](https://github.com/miroapp/miro-ai)
- [kgraph57/mckinsey-style-visualization-skill](https://github.com/kgraph57/mckinsey-style-visualization-skill)
- [alexsmedile/firecrawl-lean](https://github.com/alexsmedile/firecrawl-lean)
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin)
- AI Boardroom methodology adapted from [Steffi Kieffer's "How to build an AI boardroom in Claude Code"](https://steffikieffer.substack.com/p/how-to-build-an-ai-boardroom-in-claude)
