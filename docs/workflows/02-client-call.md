# Workflow 2: client call debrief (15-20 min)

## Purpose

Paste a transcript, typed notes or dictation from a call and get back a follow-up to send
today, a one-pager for the client's team, and an agenda for the next call.

## Trigger

- A transcript (mode A), a typed summary (mode B) or dictation (mode C)
- `/ai-systems-design:client-call`, "just got off a call", "had a call with"

## Beats

Every beat completes with the core plugin alone. A beat invokes an add-on skill only when
it is installed and Claude may call it; otherwise it runs the method inline. The
thinking-skills add-on is user-invoked only, so its methods always run inline.

| Beat | Skill (add-on) | Output |
|---|---|---|
| 1. Clean input | internal | `CALL_NOTES.md` |
| 2. Extract signal, then your read (coaching pause) | internal; `coaching-mode`; optional `firecrawl-lean`, `competitor-profiling`, `customer-research` (marketing-skills) | `ANALYSIS.md ## Signal`, `## User's read` |
| 3. Surface assumptions | inline (deeper: `thinking-socratic`, run by you) | `## Hidden assumptions` |
| 4. Root problem | inline (deeper: `thinking-five-whys-plus`, run by you) | `## Systemic root` |
| 5. Job to be done | inline (deeper: `thinking-jobs-to-be-done`, run by you) | `## Job to be done` |
| 6. Design and diagram spec | internal; `cost-estimate`, `agent-pattern-ladder` | `## System design`, `## Diagram spec` |
| 7. Full board | `ask-the-board` full mode | `BOARDROOM.md`; synthesis in `## Board verdict` |
| 8. Objections | `objection-destroyer` (hormozi-skills) | `## Objection handling` |
| 9. Assemble | internal | `CLIENT_DELIVERABLE.md`, `NEXT_CALL.md` |

## Output

```
calls/<YYYY-MM-DD>-<client-slug>/
  CALL_NOTES.md
  ANALYSIS.md
  CLIENT_DELIVERABLE.md   follow-up message, then the one-pager
  BOARDROOM.md            the eight-seat debate
  NEXT_CALL.md            agenda, commitments, talking points, questions
```

## Optional follow-ons

| If you want to | Run |
|---|---|
| Draw the diagram spec on a Miro board | ask Claude to draw it, with the `miro` add-on installed |
| Polish the follow-up into a longer pitch | `/hormozi-skills:hormozi-pitch` |
| Pricing tiers | `/hormozi-skills:pricing-strategy`, `/hormozi-skills:value-perception` |
| Cite similar past systems | `/ai-systems-design:find-system` |
| Log the engagement | `/ai-systems-design:log-system` (status: confirmed or in-progress) |
