# Workflow 3: novel idea pressure test (15-20 min)

## Purpose

Describe a system you think could work. The pipeline argues for and against it, sizes the
market, designs a validation experiment, runs the advisor board with vetoes, and returns
**BUILD**, **PILOT** or **SHELVE** with a 7-day plan.

## Trigger

- `/ai-systems-design:novel-idea`, "I have an idea", "what if I built", "I came up with"
- An unprompted system pitch with no client and no brief

## Default posture: skeptical

Most ideas should come out PILOT or SHELVE. BUILD needs evidence from outside your head.

## Beats

Every beat completes with the core plugin alone. Where a beat prefers an add-on skill, it
uses it when installed and an inline fallback otherwise.

| Beat | Skill (add-on) | Output |
|---|---|---|
| 1. Articulate, then your read (coaching pause) | internal; `coaching-mode` | `IDEA.md ## Articulation` |
| 2. Case for and against | `thinking-steel-manning`, `thinking-red-team` (thinking-skills) | `IDEA.md ## For and against` |
| 3. Market reality (Fermi sizing) | internal; optional `firecrawl-lean`, `competitor-profiling` (marketing-skills) | `IDEA.md ## Market reality` |
| 4. Validation experiment | `market-research` (hormozi-skills) | `IDEA.md ## Validation experiment` |
| 5. Architecture sketch, with running cost | internal; `cost-estimate`, `agent-pattern-ladder` | `IDEA.md ## Architecture sketch` |
| 6. Board with vetoes | `ask-the-board` veto mode | `BOARDROOM.md` |
| 7. Opportunity cost | `thinking-opportunity-cost` (thinking-skills) | `VERDICT.md ## Opportunity cost` |
| 8. Verdict and 7-day plan | internal | `VERDICT.md` |

## The veto rule

Three seats hold blocking votes. A NO from any of them that you cannot refute means the
verdict cannot be BUILD.

| Seat | Veto domain |
|---|---|
| The Engineer | AI feasibility |
| The Dealmaker | Real demand, not your gut |
| The Humanist | Integrity, harm at scale |

## Verdict logic

| Verdict | Conditions | 7-day plan |
|---|---|---|
| BUILD | Three or more confidence levels high, board mostly YES, at least one assumption verified, no veto | Day by day, ending with something a stranger can see |
| PILOT | Medium confidence, or one critical assumption unverified | Run the Beat 4 experiment; check the kill criterion on day 7 |
| SHELVE | Two or more confidence levels low, any veto, or a better use of the time | Archive with a "reopen if X" condition |

## Output

```
ideas/<YYYY-MM-DD>-<idea-slug>/
  IDEA.md
  BOARDROOM.md
  VERDICT.md
```

## Optional follow-ons

| If the verdict was | Run next |
|---|---|
| BUILD, need positioning | `/marketing-skills:product-marketing`, `/marketing-skills:copywriting` |
| BUILD, need a launch | `/marketing-skills:launch`, `/hormozi-skills:hormozi-hooks` |
| PILOT, need a landing page | `/hormozi-skills:landing-page-copy`, `/marketing-skills:cro` |
| Any | `/ai-systems-design:log-system` (status: idea or shelved) |
