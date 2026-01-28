# Worked example: carrier invoice disputes

Fictional client: **Fernhollow Freight**, a regional trucking broker with a four-person
billing team. Any resemblance to a real company is accidental.

## The proposal

> A multi-agent system. A planner agent reads each disputed carrier invoice, spawns a
> "contract agent" to look up the rate agreement, a "tracking agent" to pull delivery
> events, and a "negotiator agent" that emails the carrier and loops until the dispute is
> settled. About 60 disputes a week.

## Coaching exchange

- *Which rung do you think it needs?* The consultant answered rung 6: "disputes are messy."
- *What input breaks the next rung down?* The consultant could not name one, which is the
  signal to walk down.

## Review

### Pattern ladder: invoice dispute assistant

| | Rung | Pattern |
|---|---|---|
| Proposed | 6 | Autonomous agent (with orchestrator-workers inside) |
| Recommended | 2 | Routing into short chains, human sends every email |

| Step up | Could the simpler pattern do it? | Concrete failure that justifies it |
|---|---|---|
| 0 -> 1 | No | One prompt cannot both fetch the contract rate and draft a reply reliably; a check between "compute the correct amount" and "draft" catches arithmetic errors |
| 1 -> 2 | No | Three dispute kinds need different data: rate mismatch (contract), detention fees (tracking events), duplicate invoice (billing history). One chain for all three pulls data it does not need |
| 2 -> 3 | Yes | Contract and tracking lookups are plain database queries; running them in parallel is code, not an LLM pattern |
| 3 -> 4 | Yes | The sub-tasks are known per dispute kind, so no orchestrator has to discover them |
| 4 -> 5 | Yes | The billing lead already reviews each reply; that is the evaluator, at 60 items a week |
| 5 -> 6 | Yes | Negotiating by email on its own means sending money-related commitments without review; no step budget or stop condition was proposed |

### Risks at the recommended rung

- **Reliability:** the router is the weak point. Expect a few percent of disputes to be
  misfiled; send low-confidence routes to a "needs a human" queue.
- **Blast radius:** a wrong amount in an email to a carrier can concede money. Contained
  because a person approves and sends every email; nothing is sent automatically.
- **Cost per run:** 2 to 3 calls per dispute versus an open-ended loop of 10 or more calls
  plus email round-trips. Roughly a fifth of the proposed cost and a fixed upper bound.

### Eval that would justify climbing

Take the last 150 resolved disputes with their final settled amounts. Run the rung 2 design
and measure: correct dispute kind (target 95%), correct amount owed (target 98% within one
dollar), and billing-lead edits per draft. Consider an orchestrator only if a named slice,
for example disputes spanning several shipments, misses the amount target while the rest
pass.

**Single change that removes the most complexity:** drop the negotiator agent. Draft the
reply; let a person send it.
