---
name: find-system
description: Searches the user's systems database (docs/systems/ in their project) for prior work. Use for "have I done this before", "what have I built for healthcare", "show me my RAG projects", "find something similar to this", "any past work I can cite". Matches by client, industry, tech stack, system type, status, tag or loose similarity, cites the field that matched, and lists reusable pieces worth lifting. Not for adding or updating entries; use the log-system skill.
---

# Find system

## Purpose

When pitching, cite prior work. When designing, check whether you have solved this before.
When recommending a stack, point to past wins. This skill searches the user's
`docs/systems/` folder (written by `/ai-systems-design:log-system`) and ranks what it finds. The file
formats are in [../log-system/references/](../log-system/references/).

## Trigger

- "what systems have I built for [industry]"
- "show me my [category] systems"
- "have I done [tech] before"
- "find similar to [description]"
- "any prior work on [topic]"

If `docs/systems/` does not exist, say so and suggest logging the first system with
`/ai-systems-design:log-system`.

## Process

1. **Index first.** Read `docs/systems/README.md`. Its table has status, name, client,
   type, primary stack and date; most queries resolve there.
2. **Entries when needed.** Read frontmatter and bodies of `docs/systems/*.md` for queries
   about stack items beyond the first, tags, linked artifacts, "What worked" or "Reusable
   pieces".
3. **Score each match:**
   - ✅ exact: the query matches a structured field (`system_type`, `client_industry`, a
     `tech_stack` item, a tag, `status`)
   - 🟡 partial: the query matches body text (one-line, problem, architecture sketch)
   - ⚪ adjacent: related but not literally present. Use sparingly and name the bridge.
4. **Return:**

```markdown
## Matches (N total, top 5)

| Match | System | Client | Status | Date | Why it matched |
| --- | --- | --- | --- | --- | --- |
| ✅ | [Name](docs/systems/<slug>.md) | Client | 🟢 delivered | 2026-... | `system_type: rag-agent`, `tech_stack: pgvector` |

## Reusable from these systems
- **[Name]**: its "Reusable pieces" lists a retrieval eval prompt. Open docs/systems/<slug>.md.
- **[Name]**: its `tech_stack` is a working starting point for this design.

## How these inform the current work
[Two or three sentences naming specific things to lift: a prompt, a config, an objection
that came up. No generalities.]
```

## Zero matches

Say so directly: "No prior systems match. This would be your first." New territory calls
for extra rigour: run the advisor board with weight on the Engineer's feasibility veto,
put a number on running cost with `/ai-systems-design:cost-estimate`, and run `/thinking-skills:thinking-pre-mortem`
(`thinking-skills` add-on) or, without it, list the three likeliest ways the project
fails and the first sign of each. Never invent matches to fill space.

## Vague queries

If the query is vague ("anything similar?"), ask one question first: "Similar by what:
architecture, industry, tech stack or business model?"
In fast mode, or with no answer, search all four and group the matches by dimension.

## Hard rules

- Cite the field that matched. "Looks similar" is not a reason.
- Top 5 by default; mention the rest as "+N more, refine the query".
- An empty result is a real signal. Don't pad it.
- Always include the reusable section when there are matches.
- Infer the status filter: "what have I shipped" means `delivered`; "what am I working on"
  means `in-progress`. If unclear, don't filter by status and show it in the table.
