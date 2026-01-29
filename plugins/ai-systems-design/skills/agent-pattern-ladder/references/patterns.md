# Pattern definitions

Short definitions written for this skill, adapted from Anthropic's
[Building effective agents](https://www.anthropic.com/engineering/building-effective-agents).
The single augmented call is the building block; the five workflows are alternatives that
can be combined; the agent is the open-ended case. The numbering is for reference only.

## 0. Single LLM call (augmented)

One model call does the work. The call may use retrieval, tools or memory, but the program
decides when the call happens and what to do with the answer. Fits classification,
extraction, summarising, drafting and Q&A over a document set. Fails when one prompt has to
hold several unrelated jobs and quality drops on each.

## 1. Prompt chaining

A fixed sequence of calls where each step takes the previous step's output. Code checks
between steps can stop bad output early. Fits tasks that split cleanly into known stages
(outline, then draft, then translate). Costs extra latency per step. Fails when the right
steps depend on the input.

## 2. Routing

A first step (a model call or plain code) sorts the input into a category, and each category
has its own prompt, tools or model. Lets cheap inputs go to a cheap model and hard ones to a
strong one. Fails when categories overlap or the classifier is wrong often enough that
misrouted inputs cost more than one general prompt would.

## 3. Parallelization

Several calls run at the same time and code combines the results. Two forms: split the task
into independent parts (one call per section, or a guardrail check beside the main answer),
or ask the same question several times and vote. Fits when parts truly do not depend on each
other, or when a vote measurably cuts errors. Multiplies cost by the number of branches.

## 4. Orchestrator-workers

A lead call reads the input, decides which sub-tasks are needed, hands them to worker calls
and merges the results. Differs from parallelization because the sub-tasks are not known in
advance. Fits work like changes across an unknown number of files or research across an
unknown number of sources. Fails quietly when the orchestrator plans badly, and costs are
hard to bound.

## 5. Evaluator-optimizer

One call produces an answer, another judges it against stated criteria, and the loop repeats
until the judge passes it or a limit is hit. Fits when the criteria are clear and feedback
actually improves the result, such as translation or search with a quality bar. Fails when
the judge is as unreliable as the generator, or the loop has no limit.

## 6. Autonomous agent

The model plans and acts in a loop, using tool results from its environment to decide the
next step, until it judges the task done or hits a stop condition. Fits open-ended tasks
where the number and order of steps cannot be predicted. Highest cost, hardest to test, and
errors compound across steps. Needs a sandbox, a step and spend budget, clear stop
conditions and a human checkpoint for irreversible actions.

## Choosing

Start from a single call. Add a pattern only when a measured failure on real inputs shows
the simpler design cannot meet the bar, and the pattern's extra cost and failure modes are
acceptable. Judge each pattern on its own; using one does not justify the next.
