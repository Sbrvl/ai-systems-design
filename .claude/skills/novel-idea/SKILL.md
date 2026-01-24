---
name: novel-idea
description: Full novel-idea pressure test (~15-20 min). ORCHESTRATOR that chains Perfect Path skills — invokes /thinking-steel-manning (strongest case for), /thinking-inversion (strongest case against), /thinking-fermi-estimation (market sizing), /market-research (validation experiment), full /ask-the-board (8 advisors with vetoes), and /thinking-opportunity-cost (verdict context). Returns BUILD / PILOT / SHELVE verdict with a 7-day next-action plan. Triggers on "/novel-idea", "/idea", "I have an idea", "I'm thinking of building", "what if I built", "I came up with".
---

# Novel Idea — pressure test pipeline (orchestrator)

This skill is an **orchestrator** — it invokes installed Perfect Path skills to stress-test your idea ruthlessly. You can't stress-test your own idea; the chained skills do it for you. ~15-20 minutes.

End state: a single `VERDICT.md` that says **BUILD**, **PILOT**, or **SHELVE**, with a 7-day next-action plan you can start tomorrow.

## Default posture: skeptical

The user is excited. Excitement is signal, not validation. 8 of 10 ideas like this should be PILOT or SHELVE, not BUILD. Override only when evidence forces it.

## Collaboration mode (default: Socratic + adversarial)

The user came up with this idea. After Beat 1 (articulate), PAUSE and ask:

- "Steel-man it yourself first — what's your strongest case FOR?"
- "Inverse it — strongest argument AGAINST?"
- "What's the one assumption that, if false, kills the whole idea?"

Capture their drafts. The invoked skills will refine THEIR steel-man, THEIR inverse, THEIR assumptions — not produce parallel versions.

**Fast-mode escape:** "just run it" / "no questions" → autonomous end-to-end.

## Trigger

- `/novel-idea`, `/idea`, `/system-idea`
- "I have an idea", "I want to build", "what if I built", "I came up with"
- Unprompted system pitch (no client context, no brief)

## The 8 beats

### Beat 1 — Articulate (90s, internal + user input)

Pin the idea: one-liner (≤20 words), who-for (specific role at specific company), problem (hair-on-fire vs vitamin), why-now, why-you, 12-month success metric. Write to `IDEA.md` under `## Articulation`. Gaps flagged `[USER UNCLEAR]`.

### Beat 2 — Steel-man + inverse (2 min, **invokes `/thinking-steel-manning` then `/thinking-inversion`**)

Use the Skill tool to invoke `/thinking-steel-manning` with the articulated idea — produces the strongest case FOR. Then invoke `/thinking-inversion` — produces the strongest case AGAINST. Write both under `## Steel-man + inverse` in `IDEA.md`.

Then list assumptions that need to be TRUE for this to work. Each tagged: VERIFIED / VERIFIABLE-CHEAPLY / VERIFIABLE-EXPENSIVELY / UNVERIFIABLE.

### Beat 3 — Market reality (2 min, **invokes `/thinking-fermi-estimation`**)

Use the Skill tool to invoke `/thinking-fermi-estimation` for user count (TAM → SAM → SOM Year 1). Capture: willingness-to-pay signal, closest existing solution, what would have to be true for someone NOT to have built this already. Write under `## Market reality` in `IDEA.md`.

### Beat 4 — Validation experiment (2 min, **invokes `/market-research`**)

Use the Skill tool to invoke `/market-research` to design the cheapest experiment that could kill or confirm the core assumption. Capture: experiment design, cost, time, **kill criterion** (below which → SHELVE) and **confirm criterion** (above which → BUILD). Write under `## Validation experiment` in `IDEA.md`.

### Beat 5 — Architecture sketch (2 min, internal)

Plain-English system description, 3-component MVP, 6-month full version (if MVP validates), build-vs-integrate per component (default: integrate), hardest technical risk + cheapest test for it. Write under `## Architecture sketch` in `IDEA.md`.

### Beat 6 — Full board with vetoes (4 min, **invokes `/ask-the-board` in VETO mode**)

Use the Skill tool to invoke `/ask-the-board` in VETO mode — 8 advisors, R1 + R2, with **Karpathy / Hormozi / Brown holding blocking votes**.

- **Karpathy veto** = AI feasibility. If NO and user can't refute, verdict cannot be BUILD.
- **Hormozi veto** = real demand (not user's gut). If NO and no evidence beyond gut, verdict cannot be BUILD.
- **Brown veto** = integrity / harm at scale. If NO, verdict cannot be BUILD.

If all 8 advisors vote YES on Round 1, re-invoke the board harder — user's enthusiasm biased the simulation. Write to `BOARDROOM.md`.

### Beat 7 — Opportunity cost (90s, **invokes `/thinking-opportunity-cost`**)

Use the Skill tool to invoke `/thinking-opportunity-cost` with the idea + the user's other options (ask if unknown). Capture: what 30 days / 6 months on this means NOT doing. Write under `## Opportunity cost` in `VERDICT.md`.

### Beat 8 — Verdict + 7-day plan (90s, internal)

Synthesize into `VERDICT.md`:

```markdown
# Verdict — <idea name>

## Confidence levels
- Problem is real: low / medium / high (evidence)
- Solution works technically: low / medium / high (Karpathy vote)
- Market will pay: low / medium / high (Hormozi vote + validation result)
- You're the right person: low / medium / high

## Opportunity cost
[From Beat 7]

## Verdict: BUILD / PILOT / SHELVE

[Reasoning, 3-5 sentences referencing the boardroom + opportunity cost]

## 7-day next-action plan

If BUILD: day-by-day plan ending with something visible to a stranger by day 7
If PILOT: day-by-day plan running the validation experiment from Beat 4, with explicit kill criterion on day 7
If SHELVE: archive `ideas/<slug>/` to `ideas/shelved/<slug>/` with shelf reason + "re-open if X" condition

## What would make you reconsider
[2-3 specific things that, if they happened, would change the verdict]
```

## File layout (3 files, down from 6)

```
ideas/
  <YYYY-MM-DD>-<idea-slug>/
    IDEA.md         ← combined: articulation + steel-man/inverse + market + validation + architecture
    BOARDROOM.md    ← the 8-advisor debate, R1 + R2 (substantial — kept separate)
    VERDICT.md      ← the file that matters: confidence + opportunity cost + verdict + 7-day plan
```

The previous STEEL_AND_INVERSE.md, MARKET.md, ARCHITECTURE.md are absorbed into IDEA.md as `##` sections.

## Verdict logic

| Verdict | Conditions |
| --- | --- |
| **BUILD** | 3+ confidence levels HIGH, board mostly YES, ≥1 assumption verified outside user's head, no veto from Karpathy / Hormozi / Brown |
| **PILOT** | Medium confidence overall, OR one critical assumption needs verifying. Default when in doubt. |
| **SHELVE** | 2+ confidence levels LOW, OR any veto triggered, OR opportunity cost shows clear better use |

## Optional integrations

- `/log-system` after the verdict — status `idea` (if PILOT/BUILD) or shelved entry
- If verdict = BUILD: `/ce-strategy` → `/ce-plan` → `/ce-work` to start
- If verdict = PILOT: `/market-research` (already invoked in Beat 4) — use its output as the experiment plan
- If verdict = SHELVE: `/learn` to capture the learning + `/ce-compound` to add to `docs/solutions/`

## Hard rules

- **Real skill invocations, not internal simulation.** Beats 2, 3, 4, 6, 7 USE the Skill tool. Don't fake their output.
- **Default skeptical.** 8 of 10 ideas should be PILOT or SHELVE.
- **Force pushback.** If all 8 advisors vote YES R1, re-run the board harder.
- **Karpathy / Hormozi / Brown vetoes.** Any one of them at NO blocks BUILD.
- **VERDICT.md must end with day-by-day actions.** "Validate market fit" is not an action.
- **Opportunity cost is mandatory.** Always force a comparison.
- **PILOT > BUILD > SHELVE in frequency.** Most ideas should pilot; rare ones build; some shelve gracefully.

## Anti-patterns

- Skipping skill invocations to save time
- Letting Beat 1 take 20 min because the user wants to "explain"
- Running the board where all 8 politely agree
- Writing BUILD when only 1 assumption is verified
- Writing PILOT without explicit kill criterion (procrastination disguised as method)
- Sparing the user's feelings on SHELVE
