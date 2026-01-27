---
name: find-system
description: Search the systems database (docs/systems/) for prior work. Find systems by client, industry, tech stack, system type, status, freeform tag, or vague similarity. Returns ranked matches with one-line summaries, links to per-system files, and a "reusable from these" section pointing at past components you could ship again. Triggers on "/find-system", "find a system", "what systems have I built for X", "have I done this before", "show me my RAG projects", "find similar to <description>", "what's in my portfolio for <industry>".
---

# Find System — search the database

## Purpose

When pitching a new client, you want to cite prior work. When exploring a new architecture, you want to know whether you've solved this before. When recommending a stack, you want to point to past wins.

This skill greps the systems database for matches and ranks them.

## Trigger

- `/find-system`
- "what systems have I built for [industry]"
- "show me my [category] systems"
- "have I done [tech] before"
- "find similar to [description]"
- "what's in my portfolio for [industry]"
- "any prior work on [topic]"

## Process

1. **Fast first pass** — read `docs/systems/README.md` index. The table has status, name, client, type, primary stack, date. Most queries resolve from the index alone.

2. **Deep pass (if needed)** — read frontmatter from individual `docs/systems/*.md` files for queries that depend on:
   - Specific tech stack items beyond the primary one
   - Freeform tags
   - Linked artifacts
   - Post-delivery "what worked" content
   - Reusable pieces

3. **Match scoring:**
   - ✅ **exact** — query keyword matches a structured field (system_type, client_industry, tech_stack[i], tag, status)
   - 🟡 **partial** — query matches a body-text field (one-line, problem, architecture sketch)
   - ⚪ **adjacent** — query is conceptually related but not literally present (use sparingly; cite the bridge)

4. **Return format:**

```markdown
## Matches (N total, showing top 5)

| Match | System | Client | Status | Date | Why matched |
| --- | --- | --- | --- | --- | --- |
| ✅ | [Name](./path) | Client | 🟢 delivered | 2026-... | `system_type: rag-agent` + `tech_stack: Pinecone` |
| 🟡 | [Name](./path) | Client | 🟡 in-progress | 2026-... | "Pinecone" mentioned in architecture sketch |

## Reusable from these systems

- **[Name 1]** has "Reusable pieces" listing a prompt template for RAG retrieval evaluation. Open `docs/systems/<slug>.md` → Reusable pieces.
- **[Name 1]** links to `docs/solutions/rag-help-center.md` (compound learning from delivery).
- **[Name 2]** has a working `tech_stack: [...]` you could mirror.

## How these inform your current work

[2–3 sentences pointing at SPECIFIC things to lift — a prompt, a config, a sequence of skills used, an objection that came up — from the matched systems. Don't generalize.]
```

## When zero matches

Say so directly:

> No prior systems match. This would be your first.
>
> Worth noting: that's a signal you're in new territory. Extra rigor recommended:
> - Run `/ask-the-board` with extra weight on Karpathy's veto (AI feasibility)
> - Run `/thinking-fermi-estimation` on cost and timeline (you can't anchor on past projects)
> - Run `/thinking-pre-mortem` (no prior failure modes to learn from)

Do not fabricate matches to fill space.

## Query intent disambiguation

If the query is vague ("anything similar?"), ask one clarifying question before searching:

- "Similar by what — system architecture, industry, tech stack, or business model?"

Capture the answer, then search.

## Hard rules

- **Cite the specific field that matched.** "Looks similar" is not allowed.
- **Top 5 by default.** Overflow goes in a "+N more — refine the query" line.
- **Empty results are real signals.** Don't pad with adjacent matches just to look helpful.
- **Reusable section is the highest-value part of every search.** Always include it when matches > 0.
- **Status filter is implicit.** If user says "what have I shipped for X", restrict to `status: delivered`. If "what am I working on", restrict to `in-progress`. Ask if unclear.

## Anti-patterns

- Returning all matches in the database instead of the top 5
- Skipping the "Reusable from these" section
- Listing a match without explaining why it matched
- Padding zero-results with "well, sort of similar" entries
