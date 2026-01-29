---
name: client-call
description: Full client-call debrief pipeline (~15-20 min). ORCHESTRATOR that chains Perfect Path skills — invokes /thinking-socratic (surface assumptions), /thinking-five-whys-plus (root pain), /thinking-jobs-to-be-done (reframe), full /ask-the-board (8 advisors), /objection-destroyer (handle raised objections), and optionally /hormozi-pitch (followup framing). Also produces a Miro diagram spec to share with the client. Accepts verbatim transcript, typed summary, or raw Wispr-Flow dictation. Triggers on "/client-call", "just got off a call", "had a call with", "here's what we discussed", "client said", "we talked about", or any pasted block reading like call notes / transcript / dictation.
---

# Client Call — debrief pipeline (orchestrator)

This skill is an **orchestrator** — it invokes installed Perfect Path skills rather than reinventing their logic internally. ~15-20 minutes. Each invocation contributes a section to `ANALYSIS.md`.

## Collaboration mode (default: Socratic + draft-refining)

After Beat 1 (clean input) and Beat 2 (extract signal), PAUSE before invoking the thinking skills. Ask 2-3 user questions:

- "What do *you* think the deeper problem is, under what they said?"
- "What's your gut on the architecture?"
- "What part of the call worried you most?"

Capture the user's drafts. The invoked skills will refine THEIR thinking, not produce parallel versions.

**Fast-mode escape:** "just do it" / "no questions" / "I'm in a hurry" → autonomous end-to-end.

## Trigger

- Paste a transcript (speaker labels, timestamps) — Mode A
- Type a summary of the call ("they said X, I told them Y") — Mode B
- Speak via Wispr Flow (run-on text, no punctuation, self-corrections) — Mode C
- Type `/client-call`, "/debrief", "just got off a call"

## Input mode detection (auto)

| Mode | Tells | Treatment |
| --- | --- | --- |
| **A** Transcript | Speaker labels, timestamps, Q/A turns | Preserve attribution; light clean |
| **B** Summary | Past-tense bullets, "they said / I told them" | Marked as user's recollection, not verbatim |
| **C** Wispr / dictation | No punctuation, run-ons, "actually wait" | Punctuated, segmented, `[USER]` vs `[CLIENT — paraphrased]` tagged |

## The 9 beats

### Beat 1 — Clean input (60s, internal)

Detect mode A/B/C and clean accordingly. Write to `CALL_NOTES.md`. Flag ambiguities inline as `[?speaker unclear?]`.

### Beat 2 — Extract signal (90s, internal)

Write to `ANALYSIS.md` under `## Signal`: what they said vs what they meant, stated vs implied pain, decision-makers mentioned, budget signal, timeline signal, constraints, **commitments you made**, objections raised, open questions.

### Beat 3 — Surface assumptions (90s, **invokes `/thinking-socratic`**)

Use the Skill tool to invoke `/thinking-socratic` with the cleaned call as context. Capture: what was assumed but never stated, what was vague, what was self-contradictory. Write under `## Hidden assumptions` in `ANALYSIS.md`.

### Beat 4 — Find the systemic root (2 min, **invokes `/thinking-five-whys-plus`**)

Use the Skill tool to invoke `/thinking-five-whys-plus` on the stated pain. Capture the systemic root vs the symptom they described. Write under `## Systemic root` in `ANALYSIS.md`.

### Beat 5 — Reframe to job-to-be-done (90s, **invokes `/thinking-jobs-to-be-done`**)

Use the Skill tool to invoke `/thinking-jobs-to-be-done`. Capture the actual job they're hiring this system for. Write under `## Job-to-be-done` in `ANALYSIS.md`.

### Beat 6 — System design + Miro spec (3 min, internal)

Using the systemic root + JTBD as the lens, draft the architecture: components, data flow, tech stack, what's out of scope, client-specific risks. Then write the Miro diagram spec (layout groupings, labeled arrows, annotations) as a section the user can paste into `/miro-diagram`. Write under `## System design` and `## Miro diagram spec` in `ANALYSIS.md`.

### Beat 7 — Full board stress test (3 min, **invokes `/ask-the-board`** full mode)

Use the Skill tool to invoke `/ask-the-board` in FULL mode — 8 advisors, R1 + R2. Confirmed conversations earn the full board. Write under `## Boardroom verdict` in `ANALYSIS.md`. Honor kill conditions in subsequent beats.

### Beat 8 — Handle raised objections (2 min, **invokes `/objection-destroyer`**)

Use the Skill tool to invoke `/objection-destroyer` with the objections from Beat 2's signal extraction. Capture: belief shifts, proof points, DM-ready responses. Write under `## Objection handling` in `ANALYSIS.md`.

### Beat 9 — Assemble outputs (3 min, internal)

Write the two deliverable files:

- **`CLIENT_DELIVERABLE.md`** — combined: (a) the followup message to send today, and (b) the one-page documentation for their team. Split by `##` headers so the user can copy either independently. The documentation section references the Miro board URL (placeholder until user runs `/miro-diagram`).
- **`NEXT_CALL.md`** — agenda + talking points for the next interaction + gaps to clarify. Pulls from Beat 2's open questions + Beat 3's hidden assumptions + Beat 7's kill conditions.

## File layout (4 files, down from 8)

```
calls/
  <YYYY-MM-DD>-<client-slug>/
    CALL_NOTES.md          ← cleaned input (archive)
    ANALYSIS.md            ← combined: signal + assumptions + 5-whys + JTBD + system + Miro spec + boardroom + objection handling
    CLIENT_DELIVERABLE.md  ← combined: followup message (top section) + one-page doc for their team (bottom section)
    NEXT_CALL.md           ← agenda + talking points + gaps
```

The previous SYSTEM.md, BOARDROOM.md, FOLLOWUP.md, DOCUMENTATION.md, GAPS.md are absorbed into ANALYSIS.md (thinking) or CLIENT_DELIVERABLE.md (outputs).

## CLIENT_DELIVERABLE.md structure

```markdown
# Followup — send today

[Subject line: callback to a specific phrase they used. No "Following up on our call".]

[Body — ≤250 words. Lead with a callback to something specific they said.
References the one-pager below + the Miro board.]

---

# <System name> — proposal one-pager (share with their team)

## What you said you needed
> [direct quote]

## What I'd build
[3-4 sentences in their language]

## Architecture
**See the Miro board:** <URL once you run /miro-diagram>

[Plain-English walk: 5-7 lines]

## What you get
- Deliverable 1
- Deliverable 2
- ...

## What's out of scope
- ...

## Timeline
- Week 1 (pilot — $X): ...
- Week 2: ...
- ...

## Pricing
- Pilot week: $X
- Full build: $Y

## Risk reversal
If week 1 isn't aligned with what you saw on the Miro board, we part ways. You owe nothing beyond the pilot fee.
```

## NEXT_CALL.md structure

```markdown
# Next call — agenda

1. Clarify gaps: [list from Beat 2 open questions]
2. Confirm proposed system (walk the Miro board live)
3. Address objections from Beat 8 that need final closure
4. Pin budget + timeline
5. Decide: pilot vs full engagement

## Talking points (paste-ready sentences)

### Opening (callback to a phrase they used last time)
"..."

### When they ask "did you think more about X?"
"..."

### When they push on price
"..."

### Questions YOU ask THEM
1. [KPI question — what does success look like 90 days post-launch]
2. [Decision-maker question — who else signs off]
3. [Hidden-constraint question — what have you tried that didn't work]
4. [Hard-no question — what would make you walk away]
5. [If gaps remain: targeted clarification from Beat 2]
```

## Optional integrations

- `/find-system` before Beat 6 — if past similar systems exist in `docs/systems/`, surface them as references in CLIENT_DELIVERABLE.md
- `/miro-diagram` — user invokes with the Miro spec section when ready to build the board
- `/log-system` after the engagement is confirmed (status: confirmed → in-progress → delivered)
- `/hormozi-pitch` — if the followup needs to be polished into a longer pitch format

## Hard rules

- **Real skill invocations, not internal simulation.** Beats 3, 4, 5, 7, 8 USE the Skill tool. Don't fake their output.
- **Distinguish their words from your interpretation.** Mode C (Wispr) blurs this — re-separate in Beat 2.
- **Every commitment you made during the call gets logged.** Beat 2 captures these; Beat 9's NEXT_CALL.md tags each as KEEP / SOFTEN / RETRACT.
- **Followup never opens with "Thanks for the call".** Lead with a specific phrase they used.
- **Full board (8 advisors), not mini.** Confirmed conversations earn the full panel.
- **If 3+ advisors NO that you can't address:** next call is a re-scoping call, not a pricing call. Surface this in NEXT_CALL.md.
- **Miro spec is in ANALYSIS.md, not its own file.** User copies the section into `/miro-diagram`.
- **CLIENT_DELIVERABLE.md mirrors their language.** If they said "AI agent", you say "AI agent" — not "LLM-powered assistant".

## Anti-patterns

- Skipping skill invocations to save time — the chained skills are why the analysis is deep
- Treating Wispr text as a verbatim transcript (it's recollection, ~70% accurate)
- Skipping NEXT_CALL.md because the call "went well" (good-feeling calls leak the most scope)
- Producing CLIENT_DELIVERABLE without the Miro board reference
- Running the full board but ignoring NOs because the user is excited
