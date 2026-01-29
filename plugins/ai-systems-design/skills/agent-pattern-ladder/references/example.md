# Worked example: carrier invoice disputes

Fictional client: **Fernhollow Freight**, a regional trucking broker with a four-person
billing team. Any resemblance to a real company is accidental.

## The proposal

> A multi-agent system. A planner agent reads each disputed carrier invoice, spawns a
> "contract agent" to look up the rate agreement, a "tracking agent" to pull delivery
> events, and a "negotiator agent" that emails the carrier and loops until the dispute is
> settled. About 60 disputes a week.

## Coaching exchange

- *Which patterns does it need?* The consultant answered "orchestrator plus agents:
  disputes are messy."
- *What input breaks the simpler alternative?* The consultant could not name one, which is
  the signal to challenge each pattern.

## Review

### Pattern review: invoice dispute assistant

Proposed: orchestrator-workers (planner plus contract and tracking agents), autonomous
agent (negotiator).
Recommended: routing into one short chain per dispute kind; a person sends every email.

| Pattern used | Simpler alternative | Could it do the job? | Concrete failure that justifies keeping it |
|---|---|---|---|
| Orchestrator-workers (planner) | Routing on dispute kind | Yes | None named. There are three dispute kinds (rate mismatch, detention fees, duplicate invoice) and each needs a known set of data, so the sub-tasks are known before reading the invoice. Keep routing: one prompt for all three kinds pulls data it does not need |
| Contract and tracking "agents" | Plain database queries, run in parallel by code | Yes | None named. The lookups need no judgment; they are tool calls inside the drafting step |
| Autonomous negotiator | A fixed chain: compute the amount owed, check it in code, draft a reply for a person to send | Yes, for the draft | Keep the chain: one prompt that both computes the amount and drafts the reply makes arithmetic errors a code check catches. Drop the agent: sending commitments about money with no review, step budget or stop condition is a blocking risk |

### Risks of the recommended design

- **Reliability:** the router is the weak point. Expect a few percent of disputes to be
  misfiled; send low-confidence routes to a "needs a human" queue.
- **Blast radius:** a wrong amount in an email to a carrier can concede money. Contained
  because a person approves and sends every email; nothing is sent automatically. At 60 a
  week, that review is also the evaluator, so no evaluator loop is needed.
- **Cost per run:** 2 to 3 calls per dispute versus an open-ended loop of 10 or more calls
  plus email round-trips. Roughly a fifth of the proposed cost and a fixed upper bound.

### Eval that would justify adding a pattern back

Take the last 150 resolved disputes with their final settled amounts. Run the recommended
design and measure: correct dispute kind (target 95%), correct amount owed (target 98% within
one dollar), and billing-lead edits per draft. Consider an orchestrator only if a named
slice, for example disputes spanning several shipments, misses the amount target while the
rest pass.

**Single change that removes the most complexity:** drop the negotiator agent. Draft the
reply; let a person send it.
