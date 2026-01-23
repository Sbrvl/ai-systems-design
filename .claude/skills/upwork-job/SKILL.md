---
name: upwork-job
description: Full Upwork bid pipeline (~15-20 min). ORCHESTRATOR that chains Perfect Path skills — invokes /thinking-jobs-to-be-done (real-need framing), compressed /ask-the-board (3-advisor mini-board), and /hormozi-hooks (Loom opening) — then assembles a substantive client doc, a Miro diagram spec, a Hormozi-style 2-3 min Loom script, and the Upwork message. Triggers on "/upwork-job", "upwork job", "I'm bidding on this", "here's an Upwork job", or any pasted Upwork job description ("Project description", "Hourly:", "Fixed-price:", "About the client").
---

# Upwork Job — full bid pipeline (orchestrator)

This skill is an **orchestrator** — it invokes installed Perfect Path skills (`/thinking-jobs-to-be-done`, `/ask-the-board`, `/hormozi-hooks`, optionally `/find-system`) rather than reinventing their logic internally. Each invocation contributes a section to the final output. ~15-20 minutes total.

## Collaboration mode (default: Socratic, compressed)

Upwork bids are time-sensitive but stakes are real. After Beat 1, pause briefly and ask: *"What's your one-line read on what they actually need? And what's your gut on the architecture?"* Capture the user's draft and refine through the remaining beats.

**Fast-mode escape:** "just do it" / "no time" / "I'm in a hurry" → run all beats autonomously.

## Trigger

- User pastes an Upwork job description (title + body + budget + skills)
- User types `/upwork-job`, "I'm bidding on this"
- Text contains Upwork tells: "Hourly:", "Fixed-price:", "About the client", "Member since"

## The 8 beats

### Beat 1 — Parse the job (30s, internal)

Extract: title, real problem (direct quote), stated vs implied deliverable, budget signal, timeline, industry, decision-maker tells, red/green flags. Write to `ANALYSIS.md` under `## Job signal`.

**Job type classification (mandatory first step):** Before anything else, classify the job as one of three types. This determines how Beats 4 and 6 run.

| Type | Signal | Beat 4 becomes | Miro board becomes |
|---|---|---|---|
| `system-build` | "build", "deploy", "integrate", "automate", "pipeline", "agent", "API" | System architecture | Architecture diagram |
| `strategy-consulting` | "help me with", "manage", "advise", "optimize", "improve", "ads", "marketing", "content", "campaigns", "SEO" | Approach design | Strategy canvas |
| `hybrid` | Mix of both — e.g. "set up AI-powered ads", "build and manage our chatbot" | Architecture + rollout plan | Architecture + strategy layers |

Write `## Job type: [system-build / strategy-consulting / hybrid]` as the first line of `ANALYSIS.md`. Every subsequent beat adapts to this.

**Platform inference (light job descriptions):** If the job description is sparse or generic, infer the domain from the title/keywords and fill in the most widely-used platforms for that domain. Never invent tools — use the list below as defaults; supplement with `/firecrawl` on `https://arena.ai/leaderboard` or a live search if currency matters.

*AI system domains:*

| Domain | Default platforms to name |
|---|---|
| Voice AI agent | Vapi, Bland.ai, Retell AI, ElevenLabs, Twilio Voice |
| Chatbot / RAG | LangChain, LlamaIndex, OpenAI Assistants API, Flowise, Supabase pgvector |
| Workflow / automation | Make.com, n8n, Zapier, Activepieces |
| Data extraction / scraping | Firecrawl, Apify, Playwright, Browserbase |
| AI image generation | DALL-E 3, Midjourney, Stable Diffusion (SDXL/Flux), ComfyUI |
| LLM fine-tuning | Together AI, Replicate, Modal, Axolotl |
| AI assistant / copilot | Claude (Haiku/Sonnet), GPT-4o-mini, Gemini Flash, Vercel AI SDK |
| Computer vision | Roboflow, AWS Rekognition, OpenCV, YOLOv8 |
| Document AI | LlamaParse, AWS Textract, Azure Document Intelligence |
| Multi-agent orchestration | LangGraph, CrewAI, AutoGen, Anthropic tool-use loop |

*Strategy / marketing domains:*

| Domain | Default platforms / tools to name |
|---|---|
| Paid ads (Meta / Google) | Meta Ads Manager, Google Ads, AdCreative.ai, Madgicx, Triple Whale |
| AI-assisted ads (e.g. "OpenAI ads") | GPT-4o for copy generation, AdCreative.ai, Midjourney for creatives, A/B testing via Meta Experiments |
| SEO / content | Surfer SEO, Ahrefs, Semrush, ChatGPT for drafts, Clearscope |
| Social media | Buffer, Hootsuite, Later, Capcut, AI tools for repurposing (Opus Clip, Descript) |
| Email marketing | Klaviyo, Mailchimp, ActiveCampaign, AI personalization via GPT-4o-mini |
| CRO / landing pages | Unbounce, Webflow, VWO, Hotjar, AI copy via Claude |
| General marketing strategy | No single platform — map the funnel (Awareness → Consideration → Conversion → Retention) |

Write the inferred platforms under `## Platform defaults` in `ANALYSIS.md`. Flag them clearly as inferred so Beat 4 can override if the user supplies more context.

### Beat 2 — Socratic check (60s, skippable)

Pause for 2-3 user questions. Adapt the question to job type:
- `system-build`: *"What's your read on the architecture? And what's the one component you'd push back on?"*
- `strategy-consulting`: *"What's your gut on why their current approach isn't working? And what's one thing you'd do in week 1?"*
- `hybrid`: *"Which matters more to them right now — getting the system running, or getting results from it?"*

Capture the user's draft and refine through remaining beats. Skip in fast-mode.

### Beat 3 — Job-to-be-done framing (2 min, **invokes `/thinking-jobs-to-be-done`**)

Use the Skill tool to invoke `/thinking-jobs-to-be-done` with the parsed job as context. Capture: the actual JOB they're hiring this system for, beyond the stated features. Write under `## Job-to-be-done` in `ANALYSIS.md`.

### Beat 4 — Design (2 min, internal, forks on job type)

**`system-build`:** Draft the architecture and its reasoning. Write under `## System design` in `ANALYSIS.md`. Cover:
- Components (3-5) with one-line purpose each
- Data flow: what enters, what happens at each step, what exits
- Tech stack: specific models + tools, with a one-line justification for each major choice ("using Vapi over Bland here because the client's use case requires mid-call interruption handling")
- **The obvious alternative and why we're not doing it** — name the simpler or more common approach and the specific reason it falls short for this client's situation
- **Why this design is better for them specifically** — not generically better, but better given their budget / scale / timeline / constraint
- Client-specific risks (what breaks and how often) and how the design mitigates them
- Out-of-scope (internal use only — written in ANALYSIS.md but never surfaced to the client unless it closes a genuine ambiguity the client would stumble into themselves; never list things the client didn't mention and wouldn't have thought of — that plants ideas and makes us look limited)

**`strategy-consulting`:** Draft the approach — phases (3-4), what you'd do in each phase, specific tools/platforms per phase, what's already working vs. what to change, explicit out-of-scope (what you won't manage). Write under `## Approach design` in `ANALYSIS.md`. Structure as:
- Phase 1 — Audit & baseline (week 1): what you examine, what signals you look for
- Phase 2 — Quick wins (weeks 2-3): highest-leverage changes first
- Phase 3 — Scale & optimize (ongoing): what you build on top of what's working
- Out-of-scope: only name something you won't do if the client would reasonably assume it's included and discovering it later would damage trust — never preemptively list limitations they haven't thought of

**`hybrid`:** Produce both a lean architecture section AND a rollout plan. Architecture first (the build), then a 3-phase delivery plan showing how the strategy layer sits on top of the technical layer.

### Beat 5 — Mini-board stress test (90s, **invokes `/ask-the-board` in MINI mode**)

Use the Skill tool to invoke `/ask-the-board` with mode `mini` — 3 advisors (Karpathy / Hormozi / Graham), one round, ≤300 words each. Write under `## Mini-board verdict` in `ANALYSIS.md`. If ITERATE, fix the one issue and re-invoke only the objecting advisor.

### Beat 6 — Miro board spec (90s, internal, forks on job type)

Write the Miro spec under `## Miro diagram spec` in `ANALYSIS.md`. The user pastes this entire section into `/miro-diagram` when ready. Format varies by job type:

**`system-build` — Architecture diagram:**
Layout groupings: User-facing / AI / Data / Integrations. Boxes with one-line descriptions, labeled arrows showing data flow. Color scheme: blue = AI, green = integrations, orange = data stores, grey = user-facing.

Mandatory annotations — these are what separate an architecture diagram from a screenshot of a generic stack:
- **"Why not [simpler approach]"** sticky (red border): name the obvious shortcut and the specific failure mode it causes for this client
- **"Why this component"** stickies on the 2-3 most opinionated choices: one line explaining the decision ("Retell over Vapi: lower latency on mobile networks — critical for their use case")
- **"This handles [X risk]"** stickies on the parts that solve the client's stated constraint
- **"Out of scope"** box (grey, bottom-right): only include this if the client's brief has a genuine ambiguity they would stumble into (e.g. they asked for a voice agent and might assume ongoing call monitoring is included). Never list things they didn't ask about — that advertises limitations and invites scope creep from ideas you planted yourself.

**`strategy-consulting` — Strategy canvas:**
Layout groupings chosen from:
- *Funnel view*: Awareness → Consideration → Conversion → Retention — each column = one stage, rows = channels/tactics within that stage
- *Phase roadmap*: Phase 1 / Phase 2 / Phase 3 horizontal swim lanes — boxes = specific plays, sticky notes = metrics that define success per phase
- *Current vs. Proposed*: Left half = what's happening now (with pain points flagged in red stickies), Right half = proposed approach (green stickies = quick wins, blue = ongoing)
- *Campaign structure* (for ads jobs): Ad Account → Campaign → Ad Set → Ad Creative — boxes show targeting logic, creative variants, budget allocation, copy angle

Choose the layout that makes the client's problem most legible. Include:
- Sticky-note annotations for: "What we do first", "Why this order", "What we won't touch"
- One "Before / After" comparison somewhere on the board
- Color scheme: red = current pain, green = proposed improvement, yellow = open question, blue = metric/KPI

**`hybrid`:** Produce a split board — left side is the architecture (system-build format), right side is the rollout roadmap (strategy canvas format). A labeled connector between them shows how the system powers the strategy.

For ALL types, include a "What this Miro replaces" sticky: one line explaining what the client would otherwise have to figure out themselves.

### Beat 7 — Loom opening hook (90s, **invokes `/hormozi-hooks`**)

Use the Skill tool to invoke `/hormozi-hooks` with the JTBD framing + client's exact language as input. Pick the strongest variation across outcome / time / mechanism hook types. This is the first 15 seconds of the Loom.

### Beat 8 — Assemble outputs (3 min, internal)

Write the three deliverable files using the chosen hook + JTBD + architecture + objections + risk reversal:

- **`CLIENT_DOC.md`** — substantive document (problem in their words, mechanism, deliverables, out-of-scope, week-by-week timeline, pilot-week pricing, risk reversal, "why this approach"). Include a placeholder for the Miro board URL.
- **`LOOM_SCRIPT.md`** — Hormozi-style 2-3 min script with timing markers, on-screen direction, words-to-use / words-to-avoid per section.
- **`PROPOSAL.md`** — ≤300-word Upwork message that references the Loom URL + the CLIENT_DOC. Leads with substance, never "Hi" / "Hello".

## File layout (5 files, down from 7)

```
upwork/
  <YYYY-MM-DD>-<job-slug>/
    JOB.md          ← original job description (verbatim archive)
    ANALYSIS.md     ← combined: signal + JTBD + system design + Miro spec + mini-board verdict
    CLIENT_DOC.md   ← substantive documentation for the client (paired with the Miro board)
    LOOM_SCRIPT.md  ← 2-3 min Hormozi-structured script with timing + on-screen direction
    PROPOSAL.md     ← ≤300-word Upwork message
```

The previous SYSTEM_DESIGN.md and DELIVERABLES.md are merged into ANALYSIS.md (Miro spec is a `##` section the user copies) and into PROPOSAL.md (final-line checklist).

## Loom script structure (in `LOOM_SCRIPT.md`)

Target 2-3 minutes. Hormozi arc with explicit timing:

| Timing | Beat | Goal |
| --- | --- | --- |
| 0:00 – 0:15 | Hook | Dream outcome in their words (from `/hormozi-hooks`). No "Hi I'm X". |
| 0:15 – 0:45 | Problem + cost | Their pain quantified |
| 0:45 – 1:45 | Mechanism | *Switch screen to Miro.* **system-build:** walk the architecture in this order — (1) what the system does end-to-end in one sentence, (2) the component that does the heavy lifting and why it was chosen over the alternative, (3) how data flows through. Only mention what the system won't do if the client would otherwise assume it's included — never volunteer limitations unprompted. The goal is not to narrate every box — it's to show you made deliberate decisions. **strategy-consulting:** walk the phases — what you do first and why, what each stage unlocks. **hybrid:** walk both layers. |
| 1:45 – 2:15 | Value stack | Each deliverable → mapped to outcome |
| 2:15 – 2:35 | Pre-handle objections | Top 3 objections + 1-line answers each |
| 2:35 – 2:50 | Risk reversal | Paid pilot, milestone-based |
| 2:50 – 3:00 | CTA | Single specific action |

Each section in the file has: 🎯 Goal · ✅ Words to use · ⛔ Words to avoid · 📺 On-screen direction.

**Credibility signal (mandatory, one per Loom):** Inside the Mechanism section (0:45–1:45), drop exactly one sentence tying the proposed architecture to a past role. Pick the closest match:

| Client domain | Credential to use |
|---|---|
| Reliability / uptime / SLA-critical | "I built similar reliability constraints into AI systems at a telecom assurance company" |
| Security / high-stakes / low-error-tolerance | "I engineered AI pipelines under strict reliability requirements in defense" |
| Operational / safety-critical / real-time | "I built real-time AI for safety-critical operations in railway infrastructure" |
| AI product / startup / fast iteration | "I shipped production AI systems at a Y Combinator-backed startup in San Francisco" |
| General freelance / business AI / breadth | "I've delivered 18+ AI and software systems for businesses across industries" |

Rules for the signal:
- One sentence only — drop it mid-explanation, never as an opener
- Frame it around the *constraint* the client faces, not around self-promotion: "I've hit that exact constraint before — here's what we did"
- Do NOT stack multiple credentials. One per Loom, one per proposal.
- Mirror the same credential in `PROPOSAL.md` (one line, same framing, placed after the mechanism paragraph)

## PROPOSAL.md closes with the delivery checklist

At the bottom of `PROPOSAL.md`, append:

```markdown
---

## Before sending — do these in order

1. Read `ANALYSIS.md` → sanity-check the system + Miro spec
2. Copy the `## Miro diagram spec` section → invoke `/miro-diagram` → paste the Miro URL into `CLIENT_DOC.md`
3. Read `LOOM_SCRIPT.md` aloud once. Edit lines that don't sound like you.
4. Record the Loom (Miro board on screen for [0:45-1:45])
5. Paste Loom URL into the proposal above ← top of this file
6. Send the Upwork message
7. Run `/log-system` (status: bidding) to add to the portfolio DB
```

This kills the need for a separate DELIVERABLES.md.

## Optional integrations

- `/find-system` before Beat 4 — if past similar systems exist in `docs/systems/`, surface them as Loom proof points ("I shipped one of these for [type of client] last quarter")
- `/log-system` after sending — automatically triggered by the checklist
- `/miro-diagram` for the actual board build — user invokes when ready

## Hard rules

- **5-minute promise is gone.** Total ~15-20 min. Trade-off: bid quality dramatically better.
- **Real skill invocations, not internal simulation.** Beats 3, 5, 7 USE the Skill tool to invoke installed skills. Don't fake their output.
- **Mirror client's exact words** in the Loom hook and proposal.
- **Never open Loom or proposal with "Hi" / "Hello" / "I hope...".**
- **Out-of-scope is never mandatory.** Only surface a limitation if the client would reasonably assume it's included and discovering it later would break trust. Never volunteer things they didn't ask about.
- **Loom 2-3 min max.** Clients scrub longer videos.
- **If mini-board ITERATE twice, stop.** Bad-fit job — surface that.
- **Credibility signal is mandatory.** Every Loom and proposal must contain exactly one sentence referencing a past role. Pick from the credibility table above. Never skip, never stack, never open with it.
- **Platform inference is mandatory for sparse jobs.** If the job description is under ~150 words or lacks specific tool mentions, infer domain and populate `## Platform defaults` before Beat 4. Never leave the architecture nameless.

## Anti-patterns

- Skipping skill invocations to "save time" — the chained skills are why the output is good
- Writing the Loom script in paragraphs instead of bullets
- Generic guarantees ("100% satisfaction") — use the milestone-based pilot
- Loom over 3 minutes
- Producing the doc without producing the Loom script (they're a pair)
- Auto-invoking `/miro-diagram` (user controls when board gets built)
- Treating a `strategy-consulting` job as a `system-build` — producing architecture when the client wants a plan makes you look like you didn't read the brief
- Skipping the Miro board for strategy jobs — the board is *more* valuable here, not less; it externalizes your thinking and makes you look structured when competitors send a wall of text
- Using generic marketing language in strategy jobs ("I'll optimize your campaigns") — name the specific plays, the tools, the sequence, the metrics
