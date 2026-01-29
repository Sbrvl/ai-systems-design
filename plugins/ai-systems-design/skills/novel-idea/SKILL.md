---
name: novel-idea
description: Pressure-tests the user's own idea for an AI system or product in about 15-20 minutes and returns BUILD, PILOT or SHELVE with a 7-day plan. Argues the strongest case for and against, sizes the market, designs the cheapest validation experiment, sketches an MVP, runs the advisor board with vetoes and weighs opportunity cost. Use for "I have an idea", "I'm thinking of building", "what if I built", "should I build this". Not for client work answering a brief or a call: use /ai-systems-design:upwork-job or /ai-systems-design:client-call.
---

# Novel idea: pressure-test pipeline

An orchestrator. It calls other skills where they exist and does the step itself when
they don't, so it completes with only this plugin installed. About 15-20 minutes.

End state: one `VERDICT.md` that says **BUILD**, **PILOT** or **SHELVE**, with a 7-day plan
the user can start tomorrow.

## Default posture: skeptical

The user is excited. Excitement is signal, not validation. Most ideas like this should come
out PILOT or SHELVE. Say BUILD only when evidence forces it.

Coaching is on by default (see `/ai-systems-design:coaching-mode`). The pause comes after Beat 1. This is
the user's own idea, so scope cuts are fair game: the board's Simplifier may cut freely.

## Trigger

- `/ai-systems-design:novel-idea`, "I have an idea", "I want to build", "what if I built", "I came up with"
- An unprompted system pitch with no client and no brief

## Beat 1: articulate (internal and user input)

Pin the idea: a one-liner of at most 20 words, who it is for (a specific role at a specific
kind of company), the problem (urgent or nice-to-have), why now, why this user, and the
12-month success metric. Write to `IDEA.md` under `## Articulation`. Flag gaps as
`[USER UNCLEAR]`.

Pause: coaching-mode. Ask:

- "Make the case for it yourself first: what's your strongest argument for?"
- "Now the case against: what's the strongest argument it fails?"
- "Which single assumption, if false, kills the whole idea?"

Record the answers. Beat 2 sharpens the user's own cases, not parallel ones. Skipped in
fast mode.

## Beat 2: the case for and the case against

Invoke `/thinking-skills:thinking-steel-manning` (`thinking-skills` add-on) on the idea for the
strongest case for. Then invoke `/thinking-skills:thinking-red-team` (`thinking-skills` add-on) for the
strongest case against. `/thinking-skills:thinking-pre-mortem` (same add-on) is a good second pass:
"it's a year later and this failed; why?". Write both under `## For and against` in
`IDEA.md`.

If `/thinking-skills:thinking-steel-manning` is not installed: write the case for as its smartest backer
would, in three to five points, each tied to evidence or a named mechanism, not hope. If
`/thinking-skills:thinking-red-team` is not installed: take the role of a competitor or a skeptical
buyer and list the three most likely ways it fails (no demand, a cheaper substitute, a
technical wall, a channel that won't reach the buyer), each with the first sign you would
see.

Then list the assumptions that must be true for the idea to work, each tagged VERIFIED,
CHEAP TO VERIFY, EXPENSIVE TO VERIFY or UNVERIFIABLE.

## Beat 3: market reality (internal)

Size the market with a short Fermi chain: the number of people or companies with the
problem, the share reachable in year 1, and what they would pay. Show every factor and its
source or guess, so the user can challenge any step. Capture the willingness-to-pay signal,
the closest existing solution, and what would have to be true for nobody to have built this
already. Write under `## Market reality`.

If the idea names competitors or a market where live facts matter, research them with
`/firecrawl-lean:firecrawl-lean` (`firecrawl-lean` add-on) or `/marketing-skills:competitor-profiling`
(`marketing-skills` add-on). Without them, mark the numbers as estimates to check.

## Beat 4: validation experiment

Invoke `/hormozi-skills:market-research` (`hormozi-skills` add-on) to design the cheapest experiment
that could kill or confirm the core assumption. Capture the design, cost, time, a **kill
criterion** (below it: SHELVE) and a **confirm criterion** (above it: BUILD). Write under
`## Validation experiment`.

If `/hormozi-skills:market-research` is not installed: pick the riskiest assumption from Beat 2 and the
cheapest test that touches real buyers within 7 days (a landing page with a price, ten
direct messages to the target role, a concierge version done by hand, a pre-sale). Write
the test, its cost in money and hours, and the two thresholds as numbers ("fewer than 3 of
50 visitors leave an email: shelve; more than 10: build").

## Beat 5: architecture sketch (internal)

A plain-English description, a three-component MVP, the 6-month version if the MVP
validates, build versus integrate per component (default: integrate), and the hardest
technical risk with the cheapest test for it. Write under `## Architecture sketch`.

- Start with a small, cheap model (e.g. Claude Haiku or GPT-4o-mini class) and justify
  anything bigger.
- Run `/ai-systems-design:cost-estimate` for the MVP's monthly running cost; an idea whose unit cost beats
  its price dies here.
- If the sketch reaches for agents or multi-agent orchestration, run
  `/ai-systems-design:agent-pattern-ladder` to check each step up is earned.

## Beat 6: board with vetoes

Invoke `/ai-systems-design:ask-the-board` in `veto` mode: eight seats, two rounds, with three blocking
votes:

- **The Engineer** (AI feasibility): a NO the user cannot refute means no BUILD.
- **The Dealmaker** (real demand, not the user's gut): a NO without evidence beyond gut
  means no BUILD.
- **The Humanist** (integrity, harm at scale): a NO means no BUILD.

If all eight vote YES in Round 1, re-run the board harder; the user's enthusiasm biased it.
Write to `BOARDROOM.md` in the idea folder.

## Beat 7: opportunity cost

Invoke `/thinking-skills:thinking-opportunity-cost` (`thinking-skills` add-on) with the idea and the
user's other options (ask if unknown). Capture what 30 days and 6 months on this mean not
doing. Write under `## Opportunity cost` in `VERDICT.md`.

If `/thinking-skills:thinking-opportunity-cost` is not installed: list the user's two or three realistic
alternatives for the same time (client work, another idea, rest). For each, estimate the
likely payoff at 30 days and 6 months in money, learning and options. State plainly
whether this idea beats the best alternative and by what.

## Beat 8: verdict and 7-day plan (internal)

```markdown
# Verdict: <idea name>

## Confidence
- Problem is real: low / medium / high (evidence)
- Solution works technically: low / medium / high (the Engineer's vote)
- Market will pay: low / medium / high (the Dealmaker's vote and the experiment)
- The user is the right person: low / medium / high

## Opportunity cost
[From Beat 7]

## Verdict: BUILD / PILOT / SHELVE
[Three to five sentences referencing the board and the opportunity cost]

## 7-day plan
BUILD: day by day, ending with something a stranger can see by day 7.
PILOT: day by day, running the Beat 4 experiment, with the kill criterion checked on day 7.
SHELVE: move ideas/<slug>/ to ideas/shelved/<slug>/ with the reason and a "reopen if X"
condition.

## What would change the verdict
[Two or three specific events]
```

### Verdict logic

| Verdict | Conditions |
|---|---|
| BUILD | Three or more confidence levels high, board mostly YES, at least one assumption verified outside the user's head, no veto |
| PILOT | Medium confidence overall, or one critical assumption still unverified. The default when in doubt. |
| SHELVE | Two or more confidence levels low, or any veto, or a clearly better use of the time |

## File layout

```
ideas/<YYYY-MM-DD>-<idea-slug>/
  IDEA.md       articulation, for and against, market, experiment, architecture
  BOARDROOM.md  the eight-seat debate
  VERDICT.md    confidence, opportunity cost, verdict, 7-day plan
```

After the verdict, the user can log it with `/ai-systems-design:log-system` (status `idea` for BUILD or
PILOT, `shelved` for SHELVE).

## Hard rules

- Default skeptical. PILOT is more common than BUILD.
- If all eight seats vote YES in Round 1, re-run the board.
- A veto from the Engineer, the Dealmaker or the Humanist blocks BUILD.
- `VERDICT.md` ends with day-by-day actions. "Validate market fit" is not an action.
- Opportunity cost is mandatory.
- When an add-on skill is installed, invoke it with the Skill tool; don't imitate its
  output. When it is not, use the inline fallback and say so in `IDEA.md`.

## Anti-patterns

- Letting Beat 1 run for 20 minutes because the user wants to explain.
- A board where all eight politely agree.
- BUILD with only one verified assumption.
- PILOT without a kill criterion: procrastination dressed as method.
- Sparing the user's feelings on SHELVE.
