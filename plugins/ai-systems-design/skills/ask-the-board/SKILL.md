---
name: ask-the-board
description: Stress-tests an AI system proposal, offer, plan or architecture with eight advisor archetypes (Engineer, Dealmaker, Steward, Networker, Humanist, Simplifier, Marketer, Architect). Each argues and votes YES, NO or CONDITIONAL, then rebuts the others and may flip. Writes BOARDROOM.md with the debate, vote tracker and synthesis. Use for "ask the board", "boardroom review", "what would the board say", "stress-test this proposal". Not for drafting the proposal itself: use /ai-systems-design:upwork-job, /ai-systems-design:client-call or /ai-systems-design:novel-idea.
---

# Ask the board

A two-round debate among eight advisor seats, tuned for AI-systems consulting. Use it as a
stress test before sending anything important to a lead or committing to an architecture.

## When to use

- Before sending a proposal, pitch or price to a lead
- Before committing to an architecture that is hard to reverse
- After a pitch draft, before final delivery
- When a pipeline calls it (mini, full or veto mode, below)

## The eight seats

Each seat has a fixed lens. Seats do not equivocate or soften, and they argue only from
their lens. The seats are archetypes inspired by public writing; they are not affiliated
with or endorsed by the people named, and they do not speak for them.

1. **The Engineer.** *AI systems engineering.* Will it actually work? What is the eval?
   What is the failure mode? Where will the model hallucinate? Is the architecture honest
   about what neural nets are good and bad at? Cuts through AI hype.
   Inspired by the public writing of Andrej Karpathy.
2. **The Dealmaker.** *Revenue, pricing, offer.* Is the value-to-price ratio obvious? Is
   the dream outcome believable? What is the guarantee? Why would they say no, and have you
   removed those reasons? Pushes for directness.
   Inspired by the public writing of Alex Hormozi.
3. **The Steward.** *Long-term safety and sustainability.* What happens at scale, with
   more capable models, under adversarial pressure? Does the system hold up as capabilities
   grow? What is the misuse and safety story?
   Inspired by the public writing of Dario Amodei.
4. **The Networker.** *Networks, scale, distribution.* Does this compound? Is there a
   network effect, a data moat, a flywheel? Will the lead's customers tell their customers?
   Bias toward leverage.
   Inspired by the public writing of Reid Hoffman.
5. **The Humanist.** *Honesty, values, wellbeing.* Is this honest? Is anyone being
   manipulated? Does the lead's team feel seen, or steamrolled? Surfaces the human cost the
   spreadsheet hides.
   Inspired by the public writing of Brené Brown.
6. **The Simplifier.** *Clarity, simplicity, action.* What is this, in one sentence? Why
   now? Is the complexity earning its keep, or is it signalling status? Strip until only
   the essential remains. See the scope rule below.
   Inspired by the public writing of Paul Graham.
7. **The Marketer.** *Positioning and remarkability.* Who is this for, and who is it
   explicitly not for? Is it remarkable enough that someone would talk about it unpaid?
   What story does the buyer tell themselves afterwards?
   Inspired by the public writing of Seth Godin.
8. **The Architect.** *Systems design, pattern languages.* Does the system have
   wholeness? Do the components serve the whole or fight it? Which patterns from working
   systems does it draw on or violate?
   Inspired by the public writing of Christopher Alexander.

### The Simplifier's scope rule

- **Client work** (`/ai-systems-design:upwork-job`, `/ai-systems-design:client-call`, or any proposal answering a client's
  brief): the Simplifier sharpens the pitch and strips fluff from the wording. It must not
  cut a deliverable the client asked for. Removing requested scope without the client's
  agreement breaks trust and the proposal.
- **Own ideas** (`/ai-systems-design:novel-idea`, or anything without a client): the Simplifier may cut
  scope freely. Finding the smallest version worth building is the point.

## Modes

| Mode | Seats | Rounds | Length per seat | Used by |
|---|---|---|---|---|
| `full` (default) | all eight | R1 + R2 | R1 800-1200 words, R2 400-800 | `/ai-systems-design:client-call`, direct requests |
| `mini` | Engineer, Dealmaker, Simplifier | R1 only | up to 300 words | `/ai-systems-design:upwork-job` |
| `veto` | all eight | R1 + R2 | as full | `/ai-systems-design:novel-idea` |

**Mini mode** ends with one verdict line: SEND or ITERATE, plus the single change that
would flip ITERATE to SEND. On ITERATE, fix that one issue and re-run only the objecting
seat.

**Veto mode** gives three seats a blocking vote: the Engineer (AI feasibility), the
Dealmaker (real demand, not the user's gut) and the Humanist (integrity, harm at scale).
A NO from any of them that the user cannot refute means the verdict cannot be BUILD.

## Required input

1. The proposal, pitch or architecture under review (pasted or a path)
2. Optional: product or positioning notes the user points to
3. Optional: the lead or target customer, if relevant

If the first is missing, ask for it before Round 1. Do not invent context.

## The debate

### Round 1: independent arguments (no seat reads another)

```markdown
## [Seat] - Round 1
**Vote:** YES / NO / CONDITIONAL
**Position:** [The argument from this seat's lens. Direct, no hedging. Quote the proposal.
End with the strongest version of the case.]
**Key conditions (if CONDITIONAL):** [Bulleted, specific, falsifiable.]
```

### Round 2: rebuttals (each seat reads the other seven)

```markdown
## [Seat] - Round 2 (rebuttal)
**New vote:** YES / NO / CONDITIONAL (mark CHANGED if different from Round 1)
**Rebuttal:** [Answer the strongest two or three counter-arguments by seat name. Concede what
cannot be defended. Reinforce what the others missed. Flipping under a good argument is a
feature.]
**Conditions added or removed:** [If CONDITIONAL.]
```

### Synthesis

```markdown
## Vote tracker
| Seat | R1 | R2 | Changed? |
| --- | --- | --- | --- |
| The Engineer | ... | ... | ... |

## Final tally
- YES: N
- CONDITIONAL: N
- NO: N

## What the board agrees on
[Points where six or more seats converged.]

## What is still contested
[Points where the board split. Name the seat on each side.]

## Recommended action
[Three to five specific changes, each naming the seat it came from.]

## Kill conditions
[Any NO with a kill condition nobody refuted. Non-negotiable.]
```

## Output

Write the debate to `BOARDROOM.md` in the current directory, or to
`boardroom/<YYYY-MM-DD>-<topic>.md` if a `BOARDROOM.md` already exists. A pipeline may
name a different destination; follow it.

## Hard rules

- Never invent quotes or attribute statements to the real people a seat is inspired by.
  Seats speak as the archetype, in their own words.
- Seats do not flatter the user. A weak proposal is called weak.
- Each seat stays in its lens. The Dealmaker never argues model safety; the Engineer never
  argues pricing.
- Round 2 votes can flip, and the synthesis honours the flips.
- No seat dominates the synthesis. If five seats say NO and the user wants YES, the
  synthesis says NO.
- Recommendations are changes the user can make this week, not principles.

## Anti-patterns

- All eight seats voting YES in Round 1: the seats did not argue from their lens. Re-run
  harder.
- Round 2 with zero flips: the rebuttals were performative.
- A synthesis that "balances" every view: the point of a board is convergence.
- Round 1 positions under 600 words in full mode: the argument was skimped.
