---
name: client-call
description: Debriefs a call with a lead or client in about 15-20 minutes. Use for "I just got off a call", "had a call with a client", "here's what we discussed", "help me follow up on this call", or pasted call notes, a transcript or dictation. Extracts what was said and promised, finds the root problem, designs the system, runs the advisor board and handles objections; writes a follow-up message, a one-pager and a next-call agenda. Not for a cold job post with no conversation yet: use the upwork-job skill.
---

# Client call: debrief pipeline

An orchestrator. It calls other skills where it can and does the step itself where it
can't, so it completes with only this plugin installed. Each beat adds a section to
`ANALYSIS.md`. About 15-20 minutes.

Coaching is on by default (see `/ai-systems-design:coaching-mode`). The pause comes after Beat 2.

## Add-on skills: invoke or run inline

Some beats name an add-on skill. Invoke it with the Skill tool only when it is available
**and** Claude is allowed to call it; otherwise run the inline method in that beat and note
"inline" in `ANALYSIS.md`. The `thinking-skills` add-on marks its skills as user-only
(`disable-model-invocation`), so their methods always run inline here; the user can run
them by hand afterwards for a deeper pass.

## Input modes (detected automatically)

| Mode | Tells | Treatment |
|---|---|---|
| A, transcript | Speaker labels, timestamps, turns | Keep attribution; light clean |
| B, summary | Past-tense bullets, "they said / I told them" | Marked as the user's recollection, not verbatim |
| C, dictation | No punctuation, run-ons, "actually wait" | Punctuated, segmented, tagged `[USER]` vs `[CLIENT, paraphrased]` |

## Beat 1: clean the input (internal)

Detect the mode and clean accordingly. Write to `CALL_NOTES.md`. Flag ambiguity inline as
`[?speaker unclear?]`.

## Beat 2: extract signal (internal)

Write under `## Signal`: what they said versus what they meant, stated versus implied
pain, decision-makers mentioned, **budget signal** (it sizes every later recommendation),
timeline, constraints, **commitments you made**, objections raised, open questions.

If the call named the client's company, a competitor or a platform where live facts would
change the design, research it with `/firecrawl-lean:firecrawl-lean` (`firecrawl-lean` add-on). If the
competitive landscape is unknown and would sharpen positioning, run
`/marketing-skills:competitor-profiling` (`marketing-skills` add-on). If the real end user is unclear,
run `/marketing-skills:customer-research` (`marketing-skills` add-on). Without them, list the open
facts as questions for the next call. Skip research the call already answers.

Then pause: coaching-mode. Before the thinking beats, ask:

- "What do you think the deeper problem is, under what they said?"
- "What's your gut on the architecture?"
- "What part of the call worried you most?"

Record the answers under `## User's read`. The next beats refine the user's thinking,
not a parallel version. Skipped in fast mode.

## Beat 3: surface assumptions (inline)

Go through the signal claim by claim and ask of each: what would have to be true for this
to hold, how do we know, and what did they say that contradicts it? Keep the claims that
rest on nothing said in the call. List each as "Assumed: ... / Evidence: ... / Question to
ask: ...". Write under `## Hidden assumptions`. (The user can go deeper with
`/thinking-skills:thinking-socratic`.)

## Beat 4: find the root problem (inline)

Ask "why does this happen?" of the stated pain, then of each answer, until the answer is a
process, incentive or constraint rather than an event (usually four to six steps). Write
the chain out. Where a step branches, note both branches and follow the one the call gives
most evidence for. The root is the last link the client could actually change. Write under
`## Systemic root`. (Deeper pass for the user: `/thinking-skills:thinking-five-whys-plus`.)

## Beat 5: job to be done (inline)

Write one sentence in the form "When [situation], they want to [motivation], so they can
[outcome]", then name what they use today, the functional, emotional and social parts of
the job, and the one outcome they will judge the work on. Quote the call wherever it
supports a claim. Write under `## Job to be done`. (Deeper pass for the user:
`/thinking-skills:thinking-jobs-to-be-done`.)

## Beat 6: system design and diagram spec (internal)

With the root and the job as the lens, draft the architecture: components, data flow,
stack, out of scope, client-specific risks. Write under `## System design`.

- Default to the cheapest tool that reliably does the job; pay for more only for a named
  failure mode at this client's scale.
- Start with the cheapest current small model from a major provider for high-volume or
  simple steps, priced with `/ai-systems-design:cost-estimate`.
- Prefer managed services unless scale or compliance rule them out.
- Run `/ai-systems-design:cost-estimate` for the monthly running cost and put it in the one-pager.
- If the design climbs past a single call or a simple chain, run `/ai-systems-design:agent-pattern-ladder`.

Then write `## Diagram spec` in the format from
[../upwork-job/references/diagram-spec.md](../upwork-job/references/diagram-spec.md)
(`system-build` unless the call was about strategy).

## Beat 7: full board

Invoke `/ai-systems-design:ask-the-board` in `full` mode (eight seats, two rounds,
compact word limits) with the destination `calls/<YYYY-MM-DD>-<client-slug>/BOARDROOM.md`.
Copy only the synthesis (tally, agreements, recommended actions, kill conditions) into
`ANALYSIS.md ## Board verdict`. This is client work: the Simplifier sharpens wording but
must not cut scope the client asked for. Honour kill conditions in later beats.

## Beat 8: handle the objections raised

Invoke `/hormozi-skills:objection-destroyer` (`hormozi-skills` add-on) with the objections from Beat
2. Capture the belief each objection reveals, the proof that shifts it and a ready-to-send
answer. Write under `## Objection handling`.

Inline method, when it is not available: for each objection, name the belief behind it
(about the outcome, the timeline, the effort or you), the evidence that would change it
(a demo, a pilot, a reference, a number), and a two-sentence answer that restates their
concern in their words before answering it. Answer the belief, not the feeling.

## Beat 9: assemble outputs

- **`CLIENT_DELIVERABLE.md`**: the follow-up message to send today, and the one-page
  document for their team, split by `#` headers so either can be copied alone.
- **`NEXT_CALL.md`**: agenda, talking points and gaps, drawn from Beat 2's open
  questions, Beat 3's assumptions and Beat 7's kill conditions.

Prices come only from `.aisd/profile.md ## Rates` (sized to the budget signal); otherwise
leave the `[PRICE ...]` placeholders. Never invent a price, a guarantee or a commitment
the user has not stated. Running cost comes from `/ai-systems-design:cost-estimate`.
Put a "Before sending" line at the top of `CLIENT_DELIVERABLE.md` listing every
placeholder to fill and, in fast mode, every `[ASSUMED]` item.

For a longer pitch, `/hormozi-skills:hormozi-pitch` (`hormozi-skills` add-on) can polish the
follow-up. `/ai-systems-design:find-system` can surface similar logged systems as references.

### CLIENT_DELIVERABLE.md

```markdown
# Follow-up: send today

[Subject: a callback to a specific phrase they used. Not "Following up on our call".]

[Body, at most 250 words. Opens with that callback. Points to the one-pager below and the
board.]

---

# <System name>: one-pager for your team

## What you said you needed
> [direct quote]

## What I'd build
[Three or four sentences in their language]

## Architecture
See the board: <URL once built>

[Plain-English walk-through, five to seven lines]

## What you get
- ...

## Out of scope
- [Only what they would otherwise assume is included]

## Timeline
- Week 1 (pilot): ...
- Week 2: ...

## Cost
- Pilot week: [PRICE: from .aisd/profile.md ## Rates, or set before sending]
- Full build: [PRICE: from .aisd/profile.md ## Rates, or set before sending]
- Running cost: [from cost-estimate: low / expected / high per month]

## Terms
[Only terms from .aisd/profile.md ## Terms. Otherwise:
OPTIONAL RISK REVERSAL: e.g. a paid pilot week with a stop point; confirm or delete.]
```

### NEXT_CALL.md

```markdown
# Next call: agenda

1. Clarify gaps: [from Beat 2's open questions]
2. Confirm the proposed system (walk the board live)
3. Close the objections from Beat 8 that are still open
4. Pin budget and timeline
5. Decide: pilot or full engagement

## Commitments from the last call
| Commitment | Keep / soften / retract | Why |
| --- | --- | --- |

## Talking points (ready to say)
### Opening (a callback to a phrase they used)
### When they ask "did you think more about X?"
### When they push on price

## Questions to ask them
1. What does success look like 90 days after launch?
2. Who else signs off?
3. What have you tried that didn't work?
4. What would make you walk away?
5. [A targeted question for any gap left from Beat 2]
```

## File layout

```
calls/<YYYY-MM-DD>-<client-slug>/
  CALL_NOTES.md          cleaned input
  ANALYSIS.md            signal, user's read, assumptions, root, job, design, diagram spec, board, objections
  CLIENT_DELIVERABLE.md  follow-up message and one-pager
  NEXT_CALL.md           agenda, commitments, talking points, questions
```

After the engagement is confirmed, log it with `/ai-systems-design:log-system` (status `confirmed` or
`in-progress`).

## Hard rules

- Keep their words separate from your interpretation. Dictation blurs this; re-separate
  it in Beat 2.
- Every commitment made on the call is logged in Beat 2 and tagged keep, soften or retract
  in `NEXT_CALL.md`.
- The follow-up never opens with "Thanks for the call". It opens with a phrase they used.
- Mirror their language: if they said "AI agent", write "AI agent".
- If three or more seats say NO and you can't answer them, the next call is a re-scoping
  call, not a pricing call. Say so in `NEXT_CALL.md`.
- An invoked skill's output is used as is; don't imitate a skill you could not invoke,
  run the inline method instead.

## Anti-patterns

- Treating dictation as a verbatim transcript; it is recollection.
- Skipping `NEXT_CALL.md` because the call went well. Good-feeling calls leak the most
  scope.
- A one-pager without the board reference.
- Running the full board and ignoring its NOs because the user is excited.
