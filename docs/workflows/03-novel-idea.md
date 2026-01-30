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

Every beat completes with the core plugin alone. A beat invokes an add-on skill only when
it is installed and Claude may call it; otherwise it runs the method inline. The
thinking-skills add-on is user-invoked only, so its methods always run inline.

| Beat | Skill (add-on) | Output |
|---|---|---|
| 1. Articulate, then your read (coaching pause) | internal; `coaching-mode` | `IDEA.md ## Articulation` |
| 2. Case for (steel-man) and against (pre-mortem) | inline (deeper: `thinking-steel-manning`, `thinking-pre-mortem`, run by you) | `IDEA.md ## For and against` |
| 3. Market reality (Fermi sizing) | internal; optional `firecrawl-lean`, `competitor-profiling` (marketing-skills) | `IDEA.md ## Market reality` |
| 4. Validation experiment | `market-research` (hormozi-skills) | `IDEA.md ## Validation experiment` |
| 5. Architecture sketch, with running cost | internal; `cost-estimate`, `agent-pattern-ladder` | `IDEA.md ## Architecture sketch` |
| 6. Board with vetoes | `ask-the-board` veto mode | `BOARDROOM.md` |
| 7. Opportunity cost | inline (deeper: `thinking-opportunity-cost`, run by you) | `VERDICT.md ## Opportunity cost` |
| 8. Verdict and 7-day plan | internal | `VERDICT.md` |

## The veto rule

Three seats hold blocking votes. A veto NO caps the verdict at PILOT, and the pilot must test
that seat's concern. In fast mode a veto NO stands.

| Seat | Veto domain |
|---|---|
| The Engineer | AI feasibility |
| The Dealmaker | Real demand, not your gut |
| The Humanist | Integrity, harm at scale |

## Verdict logic

| Verdict | Conditions | 7-day plan |
|---|---|---|
| BUILD | No veto, three or more confidence levels high, board mostly YES, at least two assumptions verified | Day by day, ending with something a stranger can see |
| PILOT | The default: medium confidence, fewer than two verified assumptions, or a testable veto | Run the Beat 4 experiment; check the kill criterion on day 7 |
| SHELVE | Two or more confidence levels low, a veto no cheap experiment can test, or a better use of the time | Archive to `ideas/shelved/`, write the lesson, start on the best alternative |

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
