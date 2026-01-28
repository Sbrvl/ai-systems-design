---
name: agent-pattern-ladder
description: Reviews an LLM system architecture against the agent complexity ladder (single call, prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer, autonomous agent) and challenges every step up with "could the simpler pattern do this?". Use when someone proposes or reviews an AI agent design, asks "do I need an agent here", "is this over-engineered", "multi-agent or not", or "which agent pattern fits".
---

# Agent pattern ladder

Most LLM systems are built one or two rungs higher than the problem needs. Each rung adds
calls, latency, cost and new ways to fail. This skill finds the lowest rung that reliably
does the job and names the evidence that would justify going higher.

The ladder comes from Anthropic's article
[Building effective agents](https://www.anthropic.com/engineering/building-effective-agents).
Read the article for the original framing; do not quote it at length. The rung definitions
used here, in our own words, are in [references/patterns.md](references/patterns.md).
A full worked review is in [references/example.md](references/example.md).

## The ladder

| Rung | Pattern | One-line test |
|---|---|---|
| 0 | Single LLM call (with retrieval and tools) | One prompt, one answer, maybe a lookup |
| 1 | Prompt chaining | Fixed steps, known in advance, each checkable |
| 2 | Routing | Inputs fall into distinct kinds that need different handling |
| 3 | Parallelization | Independent sub-tasks, or several votes on one task |
| 4 | Orchestrator-workers | Sub-tasks are only known after reading the input |
| 5 | Evaluator-optimizer | Clear criteria exist and a second pass measurably improves output |
| 6 | Autonomous agent | Open-ended steps, environment feedback each turn, no fixed path |

## Coaching first

Coaching is on by default (see /ai-systems-design:coaching-mode). Before giving your
verdict, ask the user:

1. Which rung do they think the system needs, and why?
2. What is the one input that would break the next rung down?

Wait for the answers, then compare them with your own reading. Skip this step if the user
says "just do it", "no questions" or "skip the coaching".

## Process

1. **Restate the system** in three lines: the input, the output, who acts on the output.
2. **Place the proposal** on the ladder. Name its current rung. A design that mixes patterns
   (for example routing into chained steps) sits at its highest rung.
3. **Walk down one rung at a time.** For each step the proposal takes above rung 0, ask
   "could the simpler pattern do this?" and answer with a concrete failure, not a feeling.
   Acceptable: "the steps differ per customer and cannot be listed in advance, so a fixed
   chain would miss cases". Not acceptable: "agents are more flexible".
   If you cannot name a concrete failure, the step is not justified.
4. **Probe each remaining rung** on three axes:
   - **Reliability:** what fails, and roughly how often? Each extra LLM call is another
     chance to be wrong; errors compound across a chain or an agent loop.
   - **Blast radius:** what is the worst outcome of a bad output? Who sees it, what does it
     touch (money, customer data, production systems), and can it be undone?
   - **Cost per run:** count calls and tokens per input at this rung versus one rung down.
     Use /ai-systems-design:cost-estimate for the monthly figure if the user wants it.
5. **Recommend a rung.** It may equal the current rung if every step was justified.
6. **Name the eval that would prove the higher rung is needed:** a small labelled set of
   real inputs, run on the recommended rung first, with a pass threshold. Only climb when
   the lower rung misses the threshold on a named slice of inputs.

## Rules

- Start from rung 0 every time, including when the user has already built something higher.
- Tools and retrieval do not raise the rung. A single call that searches a database is rung 0.
- Human review is a cheap substitute for an evaluator loop when volume is low. Say so.
- Autonomy needs a stopping condition, a step budget and a sandbox. If the proposal has
  none of these, flag it as a blocking risk regardless of rung.
- Never recommend a framework because it exists. Plain API calls are the default; a framework
  must earn its place the same way a rung does.
- If the problem cannot be judged without the input data (unknown input variety, unknown
  error rates), say what sample you need instead of guessing.

## Output

```markdown
## Pattern ladder: <system name>

| | Rung | Pattern |
|---|---|---|
| Proposed | <n> | <pattern> |
| Recommended | <n> | <pattern> |

| Step up | Could the simpler pattern do it? | Concrete failure that justifies it |
|---|---|---|
| 0 -> 1 | <yes/no> | <failure, or "none named: not justified"> |
| ... | | |

### Risks at the recommended rung
- Reliability: <what fails, rough rate>
- Blast radius: <worst outcome, reversible or not>
- Cost per run: <calls x tokens, versus the proposed rung>

### Eval that would justify climbing
<dataset, size, metric, threshold, which slice must fail before the next rung is built>
```

Keep the whole review under one screen. End with the single change that removes the most
complexity.
