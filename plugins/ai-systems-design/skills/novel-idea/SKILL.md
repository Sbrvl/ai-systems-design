---
name: novel-idea
description: Pressure-tests the user's own idea for an AI system or product in about 15-20 minutes and returns BUILD, PILOT or SHELVE with a 7-day plan. Use for "I have an idea", "I'm thinking of building", "what if I built", "should I build this", "is this idea any good". Argues the case for and against, sizes the market, designs the cheapest validation experiment, sketches an MVP, runs the advisor board with vetoes and weighs opportunity cost. Not for client work answering a brief or a call: use the upwork-job or client-call skill.
---

# Novel idea: pressure-test pipeline

An orchestrator. It calls other skills where it can and does the step itself where it
can't, so it completes with only this plugin installed. About 15-20 minutes.

End state: one `VERDICT.md` that says **BUILD**, **PILOT** or **SHELVE**, with a 7-day plan
the user can start tomorrow. All files go in `ideas/<YYYY-MM-DD>-<idea-slug>/` (the "idea
folder").

## Default posture: skeptical

The user is excited. Excitement is signal, not validation. Most ideas like this should come
out PILOT or SHELVE. Say BUILD only when evidence forces it.

Coaching is on by default (see `/ai-systems-design:coaching-mode`). The pause comes after
Beat 1. This is the user's own idea, so scope cuts are fair game: the board's Simplifier
may cut freely.

## Add-on skills: invoke or run inline

Some beats name an add-on skill. Invoke it with the Skill tool only when it is available
**and** Claude is allowed to call it; otherwise run the inline method in that beat and note
"inline" in `IDEA.md`. The `thinking-skills` add-on marks its skills as user-only
(`disable-model-invocation`), so their methods always run inline here; the user can run
them by hand afterwards for a deeper pass.

## Beat 1: articulate (internal and user input)

Pin the idea: a one-liner of at most 20 words, who it is for (a specific role at a specific
kind of company), the problem (urgent or nice-to-have), why now, why this user, and the
12-month success metric. Write to `IDEA.md` under `## Articulation`. Flag gaps as
`[USER UNCLEAR]` (in fast mode, fill them with a labelled `[ASSUMED]` guess).

Pause: coaching-mode. Ask:

- "Make the case for it yourself first: what's your strongest argument for?"
- "Now the case against: what's the strongest argument it fails?"
- "Which single assumption, if false, kills the whole idea?"

Record the answers under `IDEA.md ## User's read`. Beat 2 sharpens the user's own cases,
not parallel ones. Skipped in fast mode.

## Beat 2: the case for and the case against (inline)

**Case for (steel-man):** write it as its smartest backer would, in three to five points,
each tied to evidence or a named mechanism, not hope.

**Case against (pre-mortem):** it is twelve months later and the idea failed. Write the
three most likely reasons (no demand, a cheaper substitute, a technical wall, a channel
that never reached the buyer), each with the first warning sign you would see and when.

Write both under `## For and against` in `IDEA.md`. (The user can go deeper with
`/thinking-skills:thinking-steel-manning` and `/thinking-skills:thinking-pre-mortem`.)

Then list the assumptions that must be true for the idea to work, each tagged VERIFIED,
CHEAP TO VERIFY, EXPENSIVE TO VERIFY or UNVERIFIABLE. VERIFIED means evidence from outside
the user's head: a paying customer, a signed letter of intent, usage data, a public
figure with a source.

## Beat 3: market reality (inline)

Size the market with a short Fermi chain: the number of people or companies with the
problem, the share reachable in year 1, and what they would pay. Show every factor and its
source or guess, so the user can challenge any step. Capture the willingness-to-pay signal,
the closest existing solution, and what would have to be true for nobody to have built this
already. Write under `## Market reality`.

If the idea names competitors or a market where live facts matter, research them with
`/firecrawl-lean:firecrawl-lean` (`firecrawl-lean` add-on) or
`/marketing-skills:competitor-profiling` (`marketing-skills` add-on). Without them, mark
the numbers as estimates to check.

## Beat 4: validation experiment

Invoke `/hormozi-skills:market-research` (`hormozi-skills` add-on) to design the
cheapest experiment that could kill or confirm the core assumption. Capture the design,
cost, time, a **kill criterion** (below it: SHELVE) and a **confirm criterion** (above it:
the assumption counts as VERIFIED). Write under `## Validation experiment`.

Inline method, when it is not available: pick the riskiest assumption from Beat 2 and the
cheapest test that touches real buyers within 7 days (a landing page with a price, ten
direct messages to the target role, a concierge version done by hand, a pre-sale). Write
the test, its cost in money and hours, and the two thresholds as numbers ("fewer than 3 of
50 visitors leave an email: shelve; more than 10: verified").

## Beat 5: architecture sketch (internal)

A plain-English description, a three-component MVP, the 6-month version if the MVP
validates, build versus integrate per component (default: integrate), and the hardest
technical risk with the cheapest test for it. Write under `## Architecture sketch`.

- Start with the cheapest current small model from a major provider and justify anything
  bigger.
- Run `/ai-systems-design:cost-estimate` for the MVP's monthly running cost; an idea
  whose unit cost beats its price dies here.
- If the sketch reaches for agents or multi-agent orchestration, run
  `/ai-systems-design:agent-pattern-ladder` to check each step up is earned.

## Beat 6: board with vetoes

Invoke `/ai-systems-design:ask-the-board` in `veto` mode with the destination
`BOARDROOM.md` in the idea folder. The Engineer (AI feasibility), the Dealmaker (real
demand) and the Humanist (integrity, harm at scale) hold vetoes, as defined in that skill:
a veto NO caps the verdict at PILOT, and the pilot must test that seat's concern. In fast
mode the NO stands.

## Beat 7: opportunity cost (inline)

List the user's two or three realistic alternatives for the same time. In coaching mode,
ask for them; in fast mode, assume current client work, the next-best idea and rest, and
label them `[ASSUMED]`. For each, estimate the likely payoff at 30 days and 6 months in
money, learning and options. State plainly whether this idea beats the best alternative
and by what. Write under `## Opportunity cost` in `VERDICT.md`. (Deeper pass for the
user: `/thinking-skills:thinking-opportunity-cost`.)

## Beat 8: verdict and 7-day plan (internal)

### Verdict logic

| Verdict | Conditions |
|---|---|
| BUILD | No veto, three or more confidence levels high, board mostly YES, and **at least two** assumptions VERIFIED |
| PILOT | The default. Medium confidence, fewer than two verified assumptions, or a veto whose concern a 7-day experiment can test |
| SHELVE | Two or more confidence levels low, a veto whose concern no cheap experiment can test, or a clearly better use of the time (Beat 7) |

### VERDICT.md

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
[Day by day, see below]

## What would change the verdict
[Two or three specific events, including any veto that stood]

## Assumed (fast mode only)
[Every [ASSUMED] item from this run]
```

The 7-day plan is always day by day:

- **BUILD:** ending with something a stranger can see by day 7.
- **PILOT:** running the Beat 4 experiment (or the test for a veto's concern), with the kill
  criterion checked on day 7.
- **SHELVE:** day 1, move `ideas/<YYYY-MM-DD>-<idea-slug>/` to
  `ideas/shelved/<YYYY-MM-DD>-<idea-slug>/` and add the reason and a "reopen if X"
  condition to `VERDICT.md`; day 1, write the one lesson and the signal worth watching;
  days 2-7, the first concrete steps on the best alternative from Beat 7.

## File layout

```
ideas/<YYYY-MM-DD>-<idea-slug>/
  IDEA.md       articulation, user's read, for and against, market, experiment, architecture
  BOARDROOM.md  the eight-seat debate
  VERDICT.md    confidence, opportunity cost, verdict, 7-day plan
```

After the verdict, the user can log it with `/ai-systems-design:log-system` (status
`idea` for BUILD or PILOT, `shelved` for SHELVE).

## Hard rules

- Default skeptical. PILOT is more common than BUILD.
- BUILD needs at least two VERIFIED assumptions and no veto.
- `VERDICT.md` ends with day-by-day actions for every verdict. "Validate market fit" is
  not an action.
- Opportunity cost is mandatory.
- An invoked skill's output is used as is; don't imitate a skill you could not invoke,
  run the inline method instead.

## Anti-patterns

- Letting Beat 1 run for 20 minutes because the user wants to explain.
- PILOT without a kill criterion: procrastination dressed as method.
- Sparing the user's feelings on SHELVE.
