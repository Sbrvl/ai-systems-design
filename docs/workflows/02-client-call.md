# Workflow 2 — Client call debrief (15–20 min)

## Purpose

You just got off a call. Paste a transcript, type a summary, or speak via Wispr Flow — get back a complete follow-up package: message to send today, one-pager with a Miro board for their team, agenda for the next call, and a list of gaps to clarify.

## Architecture: orchestrator, not standalone

`/client-call` is an **orchestrator** — it invokes installed Perfect Path skills (`/thinking-socratic`, `/thinking-five-whys-plus`, `/thinking-jobs-to-be-done`, full `/ask-the-board`, `/objection-destroyer`) rather than reinventing their logic. Confirmed conversations are higher-stakes than cold Upwork bids — the chained skills earn their cost.

## Trigger

- Paste a transcript (speaker labels, timestamps) — Mode A
- Type a summary of the call — Mode B
- Speak via Wispr Flow — Mode C
- Type `/client-call`, "just got off a call", "had a call with"

## Input modes (auto-detected)

| Mode | Tells | Treatment |
| --- | --- | --- |
| **A** Transcript | Speaker labels, timestamps, Q/A turns | Preserve attribution; light clean |
| **B** Summary | Past-tense bullets, "they said / I told them" | Marked as user's recollection |
| **C** Wispr / dictation | No punctuation, run-ons, "actually wait" | Punctuated; `[USER]` vs `[CLIENT — paraphrased]` tagged |

## Skill sequence

| Beat | Time | Skill / logic | Output goes to |
| --- | --- | --- | --- |
| 1. Clean input | 60s | Internal (mode A/B/C detection) | `CALL_NOTES.md` |
| 2. Extract signal | 90s | Internal | `ANALYSIS.md ## Signal` |
| 3. Surface assumptions | 90s | **Invokes `/thinking-socratic`** | `ANALYSIS.md ## Hidden assumptions` |
| 4. Find systemic root | 2 min | **Invokes `/thinking-five-whys-plus`** | `ANALYSIS.md ## Systemic root` |
| 5. Reframe to JTBD | 90s | **Invokes `/thinking-jobs-to-be-done`** | `ANALYSIS.md ## Job-to-be-done` |
| 6. System + Miro spec | 3 min | Internal | `ANALYSIS.md ## System design` + `## Miro diagram spec` |
| 7. Full board | 3 min | **Invokes `/ask-the-board` full mode** (8 advisors) | `ANALYSIS.md ## Boardroom verdict` |
| 8. Handle objections | 2 min | **Invokes `/objection-destroyer`** on objections from Beat 2 | `ANALYSIS.md ## Objection handling` |
| 9. Assemble | 3 min | Internal | `CLIENT_DELIVERABLE.md` + `NEXT_CALL.md` |

## What you get back (4 files, down from 8)

```
calls/
  <YYYY-MM-DD>-<client-slug>/
    CALL_NOTES.md          ← cleaned input (archive)
    ANALYSIS.md            ← combined: signal + assumptions + 5-whys + JTBD + system + Miro spec + boardroom + objection handling
    CLIENT_DELIVERABLE.md  ← combined: followup message (top) + one-page doc for their team (bottom)
    NEXT_CALL.md           ← agenda + talking points + gaps to clarify
```

The previous SYSTEM.md, BOARDROOM.md, FOLLOWUP.md, DOCUMENTATION.md, GAPS.md are absorbed:
- All internal thinking → `ANALYSIS.md` as `##` sections
- All client-facing outputs → `CLIENT_DELIVERABLE.md` (split by clear `##` headers so you copy either piece independently)
- All next-call prep → `NEXT_CALL.md`

## Miro integration

Beat 6 produces a `## Miro diagram spec` section inside `ANALYSIS.md`. Copy it into `/miro-diagram` to build the board. The board URL goes into the documentation section of `CLIENT_DELIVERABLE.md` — the team gets a clickable board, not just markdown.

## CLIENT_DELIVERABLE.md structure

```markdown
# Followup — send today
[≤250-word message. Lead with callback to a specific phrase they used.]

---

# <System name> — proposal one-pager (share with their team)

## What you said you needed
> [direct quote]

## What I'd build
[3-4 sentences in their language]

## Architecture
**See the Miro board:** <URL>

[Plain-English walk: 5-7 lines]

## What you get / Out of scope / Timeline / Pricing / Risk reversal
[...]
```

## NEXT_CALL.md structure

- Agenda (5 items: clarify gaps · confirm system · close objections · pin budget/timeline · pilot vs full decision)
- Paste-ready talking points for opening, price pushback, the "did you think more about X" question
- 5 questions YOU ask THEM (KPI, decision-maker, hidden constraints, hard-no, remaining gaps)

## Optional follow-on skills

| If you want to… | Run |
| --- | --- |
| Actually build the Miro board | `/miro-diagram` (paste the `## Miro diagram spec` section) |
| Polish the followup into a long pitch | `/hormozi-pitch` |
| Add pricing tiers | `/pricing-strategy` + `/value-perception` |
| Cite prior similar systems | `/find-system` |
| Log to portfolio | `/log-system` (status: confirmed or in-progress) |
| Produce a boardroom-grade PDF for their team | `/mckinsey-visualization` + `/make-pdf` |

## Why this version is better than the old

| Old | New |
| --- | --- |
| 8 files (very fragmented) | 4 files (purpose-grouped) |
| Only invoked `/ask-the-board` | Invokes `/thinking-socratic`, `/thinking-five-whys-plus`, `/thinking-jobs-to-be-done`, `/ask-the-board`, `/objection-destroyer` |
| No Miro spec | Miro spec section in `ANALYSIS.md`, paired with the documentation |
| Internal "system map" with no real analysis | JTBD-framed + root-cause-tested + objection-handled |
