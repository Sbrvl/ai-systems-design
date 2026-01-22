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

### Beat 2 — Socratic check (60s, skippable)

Pause for 2-3 user questions. Capture their draft read on problem + architecture. Skip in fast-mode.

### Beat 3 — Job-to-be-done framing (2 min, **invokes `/thinking-jobs-to-be-done`**)

Use the Skill tool to invoke `/thinking-jobs-to-be-done` with the parsed job as context. Capture: the actual JOB they're hiring this system for, beyond the stated features. Write under `## Job-to-be-done` in `ANALYSIS.md`.

### Beat 4 — System architecture (2 min, internal)

Using the JTBD framing as the lens, draft the architecture: components (3-5), data flow, tech stack (specific models + tools), alternatives considered + rejected, client-specific risks, explicit out-of-scope. Write under `## System design` in `ANALYSIS.md`.

### Beat 5 — Mini-board stress test (90s, **invokes `/ask-the-board` in MINI mode**)

Use the Skill tool to invoke `/ask-the-board` with mode `mini` — 3 advisors (Karpathy / Hormozi / Graham), one round, ≤300 words each. Write under `## Mini-board verdict` in `ANALYSIS.md`. If ITERATE, fix the one issue and re-invoke only the objecting advisor.

### Beat 6 — Miro diagram spec (90s, internal)

Write the Miro spec under `## Miro diagram spec` in `ANALYSIS.md`. Format: layout groupings (User-facing / AI / Data / Integrations), boxes with one-line descriptions, labeled arrows, sticky-note annotations, color scheme. The user pastes this entire section into `/miro-diagram` when ready.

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
| 0:45 – 1:45 | Mechanism | *Switch screen to Miro.* Walk components + data flow. Name what it WON'T do. |
| 1:45 – 2:15 | Value stack | Each deliverable → mapped to outcome |
| 2:15 – 2:35 | Pre-handle objections | Top 3 objections + 1-line answers each |
| 2:35 – 2:50 | Risk reversal | Paid pilot, milestone-based |
| 2:50 – 3:00 | CTA | Single specific action |

Each section in the file has: 🎯 Goal · ✅ Words to use · ⛔ Words to avoid · 📺 On-screen direction.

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
- **Out-of-scope section is mandatory** in CLIENT_DOC.md AND LOOM_SCRIPT.md.
- **Loom 2-3 min max.** Clients scrub longer videos.
- **If mini-board ITERATE twice, stop.** Bad-fit job — surface that.

## Anti-patterns

- Skipping skill invocations to "save time" — the chained skills are why the output is good
- Writing the Loom script in paragraphs instead of bullets
- Generic guarantees ("100% satisfaction") — use the milestone-based pilot
- Loom over 3 minutes
- Producing the doc without producing the Loom script (they're a pair)
- Auto-invoking `/miro-diagram` (user controls when board gets built)
