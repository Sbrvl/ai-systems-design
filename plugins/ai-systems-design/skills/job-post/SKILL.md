---
name: job-post
description: Turns a job or work posting into a short analysis and a reply. Use for "here's a job posting", "should I bid on this", "help me respond to this RFP", "write a proposal for this brief", or a pasted freelance post, job board listing, RFP or client email brief. Finds the real need, sketches the system with a running-cost line, runs a quick advisor check and drafts the reply. Not for a lead you have already spoken to: use the client-call skill.
---

# Job post: from posting to reply

Input is any posting that asks for work: a freelance marketplace post, a job board
listing, an RFP, or a client's email brief. Output is a short analysis and a reply the user
can edit and send. About 10 minutes. It completes with only this plugin installed.

Coaching is on by default (see `/ai-systems-design:coaching-mode`), with one pause, at
Beat 2.

Files go in `jobs/<YYYY-MM-DD>-<slug>/`: `POSTING.md` (the posting, verbatim),
`ANALYSIS.md` and `PROPOSAL.md`.

## Beat 1: read the posting

Save the posting to `POSTING.md`. In `ANALYSIS.md ## Signal`, note: what they ask for
(quote it), what they actually need, the budget signal, timeline, who decides, and any red
flags. Say whether this is mainly a **build** (a system to deliver) or **advice** (a plan
or ongoing help); the rest of the pipeline follows that.

The budget signal sizes everything after it: a small budget gets the simplest thing that
works.

If live facts about the client, a competitor or a named platform would change the design,
research them with `/firecrawl-lean:firecrawl-lean` (`firecrawl-lean` add-on, when
Claude can call it). Otherwise mark them as assumptions.

## Beat 2: the user's read (pause)

Pause: coaching-mode. Ask at most two questions: "What do you think they really need?" and
"What's your gut on the approach?" Record the answers under `ANALYSIS.md ## User's read`.
Skipped in fast mode.

## Beat 3: the real need and the sketch

Under `## Real need`, one sentence: "When [situation], they want to [motivation], so they
can [outcome]", and the one result they will judge the work on.

Under `## Sketch`:

- **Build:** three to five components, the data flow in one line, the stack with a reason
  per choice, the obvious simpler alternative and why it falls short (or why it is enough),
  and the main risk.
- **Advice:** three phases (what you look at first, the quick wins, what follows), with
  the tools you would use.
- **Running cost:** a monthly low / expected / high line from
  `/ai-systems-design:cost-estimate`. Start from the cheapest current small model and
  managed services; pay for more only where a step needs it.
- If the sketch reaches for agents, check it with
  `/ai-systems-design:agent-pattern-ladder`.

Add `DIAGRAM.md` only when the system has enough moving parts that a picture would help the
client; use [references/diagram-spec.md](references/diagram-spec.md).

## Beat 4: quick board check

Invoke `/ai-systems-design:ask-the-board` in `mini` mode with the destination
`ANALYSIS.md ## Board check` (no separate board file). This is client work: the
Simplifier may sharpen the reply but must not cut what the client asked for. On ITERATE,
fix the one issue. If it still says ITERATE, write the reply anyway and put the bad-fit
warning at the top of `PROPOSAL.md` (in coaching mode, tell the user first).

## Beat 5: the reply

`PROPOSAL.md`, in the format the channel expects (a short message for a marketplace, a
structured response for an RFP, an email for a brief). Keep it under 300 words unless the
RFP asks for more. It:

- opens with their problem in their words, never with "Hi" or "I hope",
- says what you would do and why, in plain terms,
- states the running cost and the price,
- ends with one clear next step.

From the user's `.aisd/profile.md`
([example](references/profile.example.md)), if it exists: at most one proof point that
fits the client's main constraint, the price from `## Rates` and any terms from
`## Terms`. Without it: no credential claims, `[PRICE: set before sending]`, and no
guarantee or promise the user has not stated. Never invent a credential, client, metric or
price.

End `PROPOSAL.md` with a short "Before sending" list: fill every placeholder, read it
aloud once, and log the bid with the log-system skill (status `bidding`). In fast mode,
add the `[ASSUMED]` items.

## Rules

- Mirror the client's words.
- Do not list limitations the client never raised.
- A posting that is unclear is a question for the reply, not a guess in the design.
