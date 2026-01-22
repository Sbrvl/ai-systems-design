# Workflow 1 — Upwork job bid (15–20 min)

## Purpose

Walk in with a raw Upwork job description, walk out with a ship-quality bid package: a substantive document, a Miro diagram spec, a **Hormozi-style Loom script (~2-3 min)**, and the Upwork message that links to the Loom.

## Architecture: orchestrator, not standalone

`/upwork-job` is an **orchestrator** — it invokes installed Perfect Path skills (`/thinking-jobs-to-be-done`, `/ask-the-board`, `/hormozi-hooks`) rather than reinventing their logic. Each invocation contributes a section to the output.

## Trigger

- Paste an Upwork job description (title + body + budget + skills)
- Type `/upwork-job`, "I'm bidding on this", "here's an Upwork job"
- Text contains "Hourly:", "Fixed-price:", "About the client", "Member since"

## Skill sequence

| Beat | Time | Skill / logic | Output goes to |
| --- | --- | --- | --- |
| 1. Parse | 30s | Internal | `ANALYSIS.md ## Job signal` |
| 2. Socratic check | 60s | Pause + 2-3 user questions (skippable) | User's draft captured |
| 3. JTBD framing | 2 min | **Invokes `/thinking-jobs-to-be-done`** | `ANALYSIS.md ## Job-to-be-done` |
| 4. System architecture | 2 min | Internal (uses JTBD as lens) | `ANALYSIS.md ## System design` |
| 5. Mini-board | 90s | **Invokes `/ask-the-board` mini mode** (3 advisors) | `ANALYSIS.md ## Mini-board verdict` |
| 6. Miro spec | 90s | Internal | `ANALYSIS.md ## Miro diagram spec` |
| 7. Loom hook | 90s | **Invokes `/hormozi-hooks`** | Strongest hook variation |
| 8. Assemble | 3 min | Internal | `CLIENT_DOC.md` + `LOOM_SCRIPT.md` + `PROPOSAL.md` |

## What you get back (5 files, down from 7)

```
upwork/
  <YYYY-MM-DD>-<job-slug>/
    JOB.md          ← original job description (archive)
    ANALYSIS.md     ← combined: signal + JTBD + system design + Miro spec + mini-board verdict
    CLIENT_DOC.md   ← substantive documentation (paired with the Miro board you build)
    LOOM_SCRIPT.md  ← 2-3 min Hormozi-structured script with timing + on-screen direction
    PROPOSAL.md     ← ≤300-word Upwork message (with delivery checklist at the bottom)
```

`SYSTEM_DESIGN.md` is now a `## Miro diagram spec` section inside `ANALYSIS.md`. You copy that section into `/miro-diagram` when you're ready to build the board.

`DELIVERABLES.md` is now a checklist appended to `PROPOSAL.md`.

## Loom script structure (2-3 min, Hormozi arc)

| Timing | Beat | Goal |
| --- | --- | --- |
| 0:00 – 0:15 | Hook | Dream outcome in their words (from `/hormozi-hooks`) |
| 0:15 – 0:45 | Problem + cost | Their pain quantified |
| 0:45 – 1:45 | Mechanism | Switch screen to Miro. Walk components + data flow. |
| 1:45 – 2:15 | Value stack | Each deliverable → outcome they care about |
| 2:15 – 2:35 | Pre-handle objections | 3 likely objections + 1-line answers |
| 2:35 – 2:50 | Risk reversal | Paid pilot, milestone-based |
| 2:50 – 3:00 | CTA | Single specific action |

Each section in `LOOM_SCRIPT.md` includes 🎯 Goal · ✅ Words to use · ⛔ Words to avoid · 📺 On-screen direction.

## Delivery order (from the checklist in `PROPOSAL.md`)

1. Read `ANALYSIS.md` → sanity-check the system + Miro spec
2. Copy `## Miro diagram spec` section → invoke `/miro-diagram` → paste board URL into `CLIENT_DOC.md`
3. Read `LOOM_SCRIPT.md` aloud once. Edit lines that don't sound like you.
4. Record the Loom (Miro on screen for [0:45-1:45])
5. Paste Loom URL into `PROPOSAL.md`
6. Send the Upwork message
7. Run `/log-system` (status: bidding) to add to the portfolio DB

## Optional follow-on skills

| If you want to… | Run |
| --- | --- |
| Build the Miro board | `/miro-diagram` (paste the `## Miro diagram spec` section) |
| Polish objection answers further | `/objection-destroyer` |
| Cite prior similar systems in the Loom | `/find-system` |
| Convert `CLIENT_DOC.md` to PDF | `/make-pdf` |
| Log to portfolio | `/log-system` |

## Why this version is better than the old

| Old (5 min) | New (15-20 min) |
| --- | --- |
| 7 files (over-fragmented) | 5 files (purpose-grouped) |
| Self-contained: invented its own analysis | Orchestrator: invokes `/thinking-jobs-to-be-done`, `/ask-the-board`, `/hormozi-hooks` |
| Thin documentation | Substantive: JTBD-grounded, Miro-paired, risk-reversed |
| Talking points | Hormozi-structured Loom script with timing |
