# Workflow 3 — Novel idea pressure test (15–20 min)

## Purpose

You came up with a system you think could work. You're biased. This workflow forces 8 advisors to argue against it via the chained Perfect Path skills, then returns **BUILD / PILOT / SHELVE** with a concrete 7-day plan.

## Architecture: orchestrator, not standalone

`/novel-idea` is an **orchestrator** — it invokes installed Perfect Path skills (`/thinking-steel-manning`, `/thinking-inversion`, `/thinking-fermi-estimation`, `/market-research`, full `/ask-the-board` with vetoes, `/thinking-opportunity-cost`) rather than reinventing their logic.

## Default posture: skeptical

You're alone with the idea. Nobody else will push back. The chained skills do it. 8 of 10 ideas should be PILOT or SHELVE, not BUILD.

## Trigger

- `/novel-idea`, `/idea`
- "I have an idea", "I want to build", "what if I built", "I came up with"
- Unprompted system pitch (no client context, no brief)

## Skill sequence

| Beat | Time | Skill / logic | Output goes to |
| --- | --- | --- | --- |
| 1. Articulate | 90s | Internal + user input | `IDEA.md ## Articulation` |
| 2. Steel-man + inverse | 2 min | **Invokes `/thinking-steel-manning` then `/thinking-inversion`** | `IDEA.md ## Steel-man + inverse` |
| 3. Market reality | 2 min | **Invokes `/thinking-fermi-estimation`** | `IDEA.md ## Market reality` |
| 4. Validation experiment | 2 min | **Invokes `/market-research`** | `IDEA.md ## Validation experiment` |
| 5. Architecture sketch | 2 min | Internal | `IDEA.md ## Architecture sketch` |
| 6. Full board with vetoes | 4 min | **Invokes `/ask-the-board` veto mode** (Karpathy / Hormozi / Brown block BUILD) | `BOARDROOM.md` |
| 7. Opportunity cost | 90s | **Invokes `/thinking-opportunity-cost`** | `VERDICT.md ## Opportunity cost` |
| 8. Verdict + 7-day plan | 90s | Internal synthesis | `VERDICT.md` (the rest) |

## What you get back (3 files, down from 6)

```
ideas/
  <YYYY-MM-DD>-<idea-slug>/
    IDEA.md       ← combined: articulation + steel-man/inverse + market + validation + architecture
    BOARDROOM.md  ← the 8-advisor debate, R1 + R2 (substantial — kept separate)
    VERDICT.md    ← the file that matters: confidence levels + opportunity cost + verdict + 7-day plan
```

The previous STEEL_AND_INVERSE.md, MARKET.md, ARCHITECTURE.md are absorbed into `IDEA.md` as `##` sections.

If verdict = SHELVE, the folder moves to `ideas/shelved/` with shelf reason + "re-open if X" condition.

## The veto rule

Three advisors hold blocking votes (enforced by `/ask-the-board` in VETO mode):

| Advisor | Veto domain | If they say NO and user can't refute |
| --- | --- | --- |
| **Karpathy** | AI feasibility | Verdict cannot be BUILD |
| **Hormozi** | Real demand (not user's gut) | Verdict cannot be BUILD |
| **Brown** | Integrity / harm at scale | Verdict cannot be BUILD |

The other 5 advisors are advisory.

## Verdict logic

| Verdict | Conditions | 7-day plan |
| --- | --- | --- |
| **BUILD** | 3+ confidence levels HIGH, board mostly YES, ≥1 assumption verified outside user's head, no veto | Day-by-day plan ending with something visible to a stranger by day 7 |
| **PILOT** | Medium confidence, OR a single critical assumption needs verifying | Validation experiment from Beat 4, with kill criterion on day 7 |
| **SHELVE** | 2+ confidence levels LOW, OR any veto triggered, OR opportunity cost shows clear better use | Archive + "re-open if X" condition |

**Default posture:** PILOT > BUILD > SHELVE in frequency. Most ideas should pilot; rare ones build; some shelve gracefully.

## Optional follow-on skills

| If verdict was… | Run next |
| --- | --- |
| **BUILD** | `/ce-strategy` → `/ce-plan` → `/ce-work` to start executing |
| **BUILD** + need positioning | `/product-marketing` → `/copywriting` |
| **BUILD** + need a launch | `/launch` + `/hormozi-hooks` + `/directory-submissions` |
| **PILOT** | Beat 4's `/market-research` output IS your experiment plan — execute it |
| **PILOT** + need landing page for validation | `/landing-page-copy` + `/cro` |
| **SHELVE** | `/learn` to capture the learning + `/ce-compound` to write to `docs/solutions/` |
| Any verdict | `/log-system` to add to portfolio DB (status: idea / pilot / shelved) |

## Why this version is better than the old

| Old | New |
| --- | --- |
| 6 files (over-fragmented) | 3 files (purpose-grouped) |
| Invoked `/ask-the-board` only | Invokes `/thinking-steel-manning`, `/thinking-inversion`, `/thinking-fermi-estimation`, `/market-research`, `/ask-the-board`, `/thinking-opportunity-cost` |
| Verdict logic was internal | Verdict synthesizes outputs from each chained skill |
| No validation-experiment plan | Beat 4's `/market-research` invocation IS the experiment plan with explicit kill/confirm criteria |
