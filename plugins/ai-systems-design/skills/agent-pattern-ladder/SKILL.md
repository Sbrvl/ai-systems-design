---
name: agent-pattern-ladder
description: Reviews an LLM system architecture by checking each pattern it uses (prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer, autonomous agent) against a simpler alternative. Use when someone proposes or reviews an AI agent design, asks "do I need an agent here", "is this over-engineered", "multi-agent or not", or "which agent pattern fits".
---

# Agent pattern ladder

Most LLM systems use more machinery than the problem needs. Each pattern adds calls,
latency, cost and new ways to fail. This skill checks every pattern a design uses against
the simplest alternative that could do the same job, and names the evidence that would
justify keeping it.

The patterns are adapted from Anthropic's article
[Building effective agents](https://www.anthropic.com/engineering/building-effective-agents).
The rough complexity ordering below is ours, not the article's. Do not fetch the article
when running this skill; the definitions you need, in our own words, are in
[references/patterns.md](references/patterns.md). A full worked review is in
[references/example.md](references/example.md).

## The patterns

The workflows are alternatives that can be combined, not steps that build on each other.
An evaluator loop around one call can be simpler than an orchestrator. The complexity
column is a rough guide to how hard each is to test and to bound in cost.

| Pattern | Use it when | Rough complexity |
|---|---|---|
| Single LLM call (with retrieval and tools) | One prompt, one answer, maybe a lookup | Lowest |
| Prompt chaining | Fixed steps, known in advance, each checkable | Low |
| Routing | Inputs fall into distinct kinds that need different handling | Low |
| Parallelization | Independent sub-tasks, or several votes on one task | Medium |
| Evaluator-optimizer | Clear criteria exist and a second pass measurably improves output | Medium |
| Orchestrator-workers | Sub-tasks are only known after reading the input | High |
| Autonomous agent | Open-ended steps, environment feedback each turn, no fixed path | Highest |

## Coaching first

Coaching is on by default (see /ai-systems-design:coaching-mode; if that skill is not
installed, follow this section as written). Before giving your verdict, ask the user:

1. Which patterns do they think the system needs, and why?
2. For the most complex one, what input would break the simpler alternative?

Wait for the answers, then compare them with your own reading.

Skip the questions, state your assumptions in one line, and continue when any of these hold:
the user says "just do it", "no questions" or "skip the coaching"; another skill or a
subagent invoked you; you are running without a person to answer; or the request already
contains the answers.

## Process

1. **Restate the system** in three lines: the input, the output, who acts on the output.
2. **List the patterns the proposal uses.** One entry per pattern actually present. Do not
   score patterns nobody proposed.
3. **Challenge each pattern used.** Ask whether something simpler could replace it: one
   augmented call, a fixed chain, or plain code (a database query, an `if` statement, a
   loop). Answer with a concrete failure, not a feeling.
   Acceptable: "the steps differ per customer and cannot be listed in advance, so a fixed
   chain would miss cases". Not acceptable: "agents are more flexible".
   If you cannot name a concrete failure, the pattern is not justified.
4. **Probe each pattern you keep** on three axes:
   - **Reliability:** what fails, and roughly how often? Each extra LLM call is another
     chance to be wrong; errors compound across a chain or an agent loop.
   - **Blast radius:** what is the worst outcome of a bad output? Who sees it, what does it
     touch (money, customer data, production systems), and can it be undone?
   - **Cost per run:** count calls and tokens per input with the pattern versus its simpler
     alternative. Use /ai-systems-design:cost-estimate for the monthly figure if wanted.
5. **Recommend a design:** the patterns that survived. It may equal the proposal.
6. **Name the eval that would prove a dropped pattern is needed:** a small labelled set of
   real inputs, run on the recommended design first, with a pass threshold. Add the pattern
   back only when the simpler design misses the threshold on a named slice of inputs.

## Rules

- Tools and retrieval are not a pattern. A single call that searches a database is still a
  single call, so a lookup never justifies chaining or an agent.
- Steps that need no judgment are code, not LLM calls. Parallel database queries are not
  the parallelization pattern.
- Human review is a cheap substitute for an evaluator loop when volume is low. Say so.
- Autonomy needs a stopping condition, a step budget and a sandbox. If an agent in the
  proposal has none of these, flag it as a blocking risk.
- Never recommend a framework because it exists. Plain API calls are the default; a
  framework must earn its place the same way a pattern does.
- If the question cannot be judged without the input data (unknown input variety, unknown
  error rates), say what sample you need instead of guessing.

## Output

```markdown
## Pattern review: <system name>

Proposed: <patterns used>
Recommended: <patterns kept>

| Pattern used | Simpler alternative | Could it do the job? | Concrete failure that justifies keeping it |
|---|---|---|---|
| <pattern> | <single call / chain / plain code> | <yes/no> | <failure, or "none named: drop it"> |

### Risks of the recommended design
- Reliability: <what fails, rough rate>
- Blast radius: <worst outcome, reversible or not>
- Cost per run: <calls x tokens, versus the proposal>

### Eval that would justify adding a pattern back
<dataset, size, metric, threshold, which slice must fail first>
```

Keep the whole review under one screen. End with the single change that removes the most
complexity.
