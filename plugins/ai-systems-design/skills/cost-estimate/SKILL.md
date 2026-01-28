---
name: cost-estimate
description: Estimates the monthly running cost of a proposed AI system (model tokens, caching, batch discounts, infrastructure, platform fees, maintenance hours) as a low/expected/high range from a dated price table. Use when someone asks "what will this cost to run", "estimate monthly API cost", "how much per month for this agent", "is this model too expensive", or needs a cost line for a proposal.
---

# Cost estimate

Clients cancel AI systems that cost more than expected, and the surprise usually comes from
volume, retries or maintenance rather than the per-token price. This skill produces an
honest monthly range with every assumption visible, so the consultant can defend it.

Prices come from [references/prices.md](references/prices.md), or from a source URL you
checked today and cite in the output; never from memory. A full worked estimate is in
[references/example.md](references/example.md).

## Coaching first

Coaching is on by default (see /ai-systems-design:coaching-mode; if that skill is not
installed, follow this section as written). Before calculating, ask the user for their own
guess of the monthly cost and which line they think dominates. Compare it with the result at
the end.

Do not wait for answers when any of these hold: the user says "just do it", "no questions"
or "skip the coaching"; another skill or a subagent invoked you; you are running without a
person to answer; or the request already gives the volumes. Then state every missing value
as an assumption and continue. The same applies to the questions in the volume section.

## Check prices before using them

1. Read the as-of date in references/prices.md.
2. If it is more than 60 days before today and a web tool is available (WebFetch, Firecrawl
   or web search), re-check each row you will use against its source URL. Use the newer price
   and note the change in the output.
3. If you cannot re-check, use the table and say the prices are as of that date.
4. A model or service not in the table: look it up and cite the URL, or ask the user. Never
   use a price from memory.

## Gather the volume assumptions

Ask for, or state as an assumption, each of these. Give a low, expected and high value for
the first two; they move the total most.

- Requests per day, and the working days per month (default 30 for always-on, 22 for
  office-hours systems).
- Input and output tokens per request. Count system prompt, retrieved context, conversation
  history and tool results in the input. Prefer counting real samples with the provider's
  token counter. From word counts: roughly 750 English words is 1,000 tokens on older
  tokenizers, but Claude 4.7 and later models (including the 5.5 family) produce about 30%
  more tokens for the same text, so use about 1,300 tokens per 750 words for them.
- Calls per request. An agent or chain makes several model calls per user request; multiply.
  Add a retry allowance (default 5%).
- Cache hit rate for the shared prefix (system prompt, tools, fixed documents). Only prefixes
  above the provider's minimum are cacheable.
- Batch eligibility: can the result wait up to 24 hours (Anthropic) or the provider's batch
  window? If yes, apply the batch discount.

## Choose the model

Match the model to task difficulty, not to the strongest available:

- Start with the cheapest model in the table (Haiku 5.5 or GPT-6 Luna class) for
  classification, extraction, routing, short drafting and high-volume work.
- Move to a mid-tier model only for a named reason: multi-step reasoning, long documents
  where the cheap model misses facts, or writing that clients read directly.
- Use a top-tier model only for low-volume, high-stakes steps, and say why in one sentence.
- Mixed designs are often cheapest: a cheap model for every request and a stronger model for
  the share that needs it. Make that share an explicit assumption.
- Only propose open-weight or self-hosted models if the user or client brought them up.

## Calculate

For each model line: requests per month x calls per request x tokens, split into uncached
input, cache writes, cache reads and output, each at its own rate, then apply batch discounts
and the retry allowance.
Show the arithmetic once for the expected case so it can be checked.

Then add:

- **Infrastructure:** hosting, database, vector store, queue, logging. Use prices from the
  table when listed; otherwise mark the line as "assumed" with the figure the user gave.
- **Platform fees:** third-party SaaS seats or per-call fees the system depends on.
- **Maintenance hours:** prompt updates, model upgrades, failure review, monitoring. Default
  2 / 4 / 8 hours per month for a small production system. Convert at the user's hourly rate
  if given; otherwise report hours only.

## Output

```markdown
## Monthly running cost: <system name>
Prices as of <date> (<"re-checked today" or "from the table">). Estimate, not a quote.

| Line | Low | Expected | High |
|---|---|---|---|
| <model line> | | | |
| Infrastructure | | | |
| Platform fees | | | |
| Maintenance (<h> h) | | | |
| **Total** | | | |

### Assumptions
<one line each: volume, tokens, calls, cache hit rate, batch use, escalation share, rate>

### Biggest cost lever
<the single assumption that moves the total most, and what changing it would save>

### Proposal sentence
<one sentence the consultant can paste, with the expected figure and the range>
```

## Rules

- Never present the result as a quote or a guaranteed price. The proposal sentence must say
  "estimated" and give the range.
- Round the totals to two significant figures; keep the line items to the cent.
- If the user's guess from the coaching step was far off, say which assumption explains the
  gap. That is the useful lesson.
- If a cheaper model or batch mode would do the same job, show the saving in the cost lever
  section rather than silently switching.
