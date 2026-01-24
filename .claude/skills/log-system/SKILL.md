---
name: log-system
description: Add an entry to the systems database — every AI system you've built, are building, or pitched. Captures name, category, client, Miro board URL, status, tech stack, price, and links to related artifacts (Upwork bid / call notes / compound learnings). Writes a per-system markdown file with YAML frontmatter to docs/systems/<slug>.md AND appends a row to the docs/systems/README.md index. Triggers on "/log-system", "log this system", "add to systems db", "save to portfolio", "log this to the database", or as the closing step after /upwork-job / /client-call / /novel-idea / Perfect Path.
---

# Log System — add to the systems database

## Purpose

You ship AI systems. This skill writes each one to a queryable database so you can:

- Cite prior work when pitching ("we built something similar for an ecommerce client")
- Spot patterns across categories (what wins? what gets shelved?)
- Find reusable architecture (templates, prompts, configs from past systems)
- Show a portfolio to inbound leads

## Trigger

- User types `/log-system`, "log this", "save this system", "add to portfolio", "add to systems db"
- User just finished `/upwork-job`, `/client-call`, `/novel-idea`, or the Perfect Path and wants to capture the result
- Status changed (idea → bidding → confirmed → in-progress → delivered → shelved)

## Collaboration mode (default: probe before writing)

Per workspace `CLAUDE.md`, this skill defaults to coaching, not auto-filling. After detecting context, ASK these three questions before writing the entry:

1. **"What's the one-line description in YOUR words?"** Not what the client said — what you'd tell another engineer in 15 seconds.
2. **"What's the ONE thing that made this system interesting technically?"** Forces a real answer, not a checklist.
3. **"What's the ONE thing that makes it a good business?"** ROI signal, repeat-purchase angle, or strategic fit.

Capture those answers verbatim — they become the highest-value fields long-term.

**Fast-mode escape:** "just log it" / "no questions" / "fill from context" → autonomous fill, no probing.

## Auto-detect context

Before asking questions, scan the working directory for context:

- If `upwork/<latest>/` was recently modified → pre-fill from `JOB.md`, `DOCUMENTATION.md`, `ANALYSIS.md`. Source = `upwork`. Status default = `bidding`.
- If `calls/<latest>/` was recently modified → pre-fill from `CALL_NOTES.md`, `SYSTEM.md`, `DOCUMENTATION.md`. Source default = whatever the user says (referral / inbound / outbound).
- If `ideas/<latest>/` was recently modified → pre-fill from `IDEA.md`, `ARCHITECTURE.md`, `VERDICT.md`. Source = `personal`. Status = `idea` (or `bidding`/`in-progress` if user is pursuing).
- If none of the above → ask the user for the source.

Pre-filled fields are presented as drafts the user confirms or edits.

## Per-system file format

Path: `docs/systems/<YYYY-MM-DD>-<slug>.md`

Slug = first 3-5 words of the name, kebab-cased. Date = `date_started`.

```markdown
---
name: <human-readable name>
slug: <YYYY-MM-DD>-<kebab-case>
client: <client name or "personal" or "undisclosed">
client_industry: <ecommerce | saas | healthcare | fintech | agency | media | govt | edtech | legal | other>
date_started: <YYYY-MM-DD>
date_delivered: <YYYY-MM-DD or null>
status: <idea | bidding | confirmed | in-progress | delivered | shelved>
system_type: <rag-agent | data-pipeline | classifier | automation | chatbot | recommender | content-generation | analytics | voice | multimodal | other>
tech_stack: [<list of tools, models, frameworks>]
miro_url: <URL or null>
upwork_url: <URL or null>
repo_url: <URL or null>
demo_url: <URL or null>
price: <number or null>
price_model: <fixed | hourly | retainer | revshare | personal | null>
budget_signal: <low | medium | high | null>
source: <upwork | referral | inbound | outbound | personal>
tags: [<freeform tags>]
---

# <Name>

## One-line
[The user's 15-second pitch — answer to Q1]

## Problem (in client's language)
[2-4 sentences. Use their words. Quote where possible.]

## Architecture sketch
- Component 1 — what it does
- Component 2 — what it does
- Component 3 — what it does
[Plus a one-line data flow if applicable]

## What's interesting technically
[Answer to Q2. The thing that makes this not just CRUD.]

## What makes it a good business
[Answer to Q3. ROI, repeat, leverage, strategic.]

## Linked artifacts
- Upwork bid: `../../upwork/<slug>/`
- Call notes: `../../calls/<slug>/`
- Compound learnings: `../../docs/solutions/<topic>.md`
- Miro board: <URL>
- Repo: <URL>

## What worked (post-delivery)
[Fill after delivery. What you'd repeat.]

## What didn't (post-delivery)
[Fill after delivery. What you'd avoid.]

## Reusable pieces
[Snippets, configs, prompts, evals, components that could ship to the next client.]
```

## Index row format

Path: `docs/systems/README.md`

Append a row at the TOP of the table (most recent first):

```
| <status emoji> <status> | [<name>](./<slug>.md) | <client> | <system_type> | <tech_stack[0]> + N | [board](<miro_url>) | <date_started> |
```

Status emoji map:
- 💡 idea
- 📩 bidding
- ✅ confirmed
- 🟡 in-progress
- 🟢 delivered
- ⚪ shelved

If `miro_url` is null, the Miro column shows `—`.

## Process

1. Auto-detect context from working directory
2. Run Collaboration Mode probing questions (unless fast-mode)
3. Draft the entry, paste it back, ask "anything to fix before this is final?"
4. On confirm:
   - Write `docs/systems/<slug>.md`
   - Read current `docs/systems/README.md`, insert new row at the top of the table, write back
5. Output a summary: "Logged as `<slug>`. View at `docs/systems/<slug>.md`. Index has N systems."

## Updating an existing entry (status change)

When the user says "update X to delivered" or "mark Y as shelved":

1. Find `docs/systems/<slug>.md` (search by name or slug)
2. Update `status:` (and `date_delivered:` if status = delivered)
3. Update the row in `docs/systems/README.md` (emoji + status text)
4. If status moved to delivered: ask if they want to fill the post-delivery sections (What worked / What didn't / Reusable pieces). This is where compound value accrues.

## Hard rules

- **One file per system.** Slug includes date for sortability and uniqueness.
- **Index row order:** most recent at the top.
- **Status changes propagate to both files.** Index emoji + per-system frontmatter.
- **No fictional fields.** If a value is unknown, use `null`. If client is anonymous, use `"undisclosed"`. Don't invent prices.
- **Frontmatter must be valid YAML.** Quote strings with special characters.
- **Per-system file is markdown, not JSON.** Humans read it more than scripts.
- **Don't prompt for every optional field.** Required at minimum: name, status, system_type, source. Everything else can be null.

## Anti-patterns

- Skipping the Collaboration Mode questions to "save time" — the three answers ARE the value
- Logging fictional details to make the entry look complete
- Filling the post-delivery sections before delivery (status ≠ delivered means leave them blank)
- Letting the index drift from the per-system files (always update both)
