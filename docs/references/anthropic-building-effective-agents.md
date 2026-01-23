# Reference: Building Effective Agents — Anthropic Engineering

Source: https://www.anthropic.com/engineering/building-effective-agents  
Fetched: 2026-06-10

---

## Core thesis

> The most successful implementations use **simple, composable patterns** rather than complex frameworks.

Start with the simplest solution. Only increase complexity when it **demonstrably improves outcomes**. Add multi-step agentic systems only when simpler solutions fall short.

---

## Key distinction: Workflows vs Agents

| | Workflows | Agents |
|---|---|---|
| **Definition** | LLMs + tools orchestrated through **predefined code paths** | LLMs **dynamically direct** their own processes and tool usage |
| **Best for** | Predictability and consistency on well-defined tasks | Flexibility and model-driven decisions at scale |
| **Trade-off** | Less flexible, more reliable | More powerful, more expensive, more failure modes |

---

## The building blocks (in order of complexity)

### 1. Augmented LLM (foundation)
Single LLM call enhanced with retrieval, tools, and memory. The base unit of everything else.

### 2. Prompt Chaining (workflow)
Sequence of LLM calls where each processes the previous output. Add gates (programmatic checks) between steps.
- **Use when:** Task decomposes into fixed sequential subtasks. Goal is trading latency for accuracy.
- **Example:** Write outline → validate outline → write document

### 3. Routing (workflow)
Classify input, direct it to a specialized follow-up path.
- **Use when:** Distinct categories exist that are better handled separately.
- **Example:** Easy questions → Haiku. Hard questions → Opus. Or: refund requests vs. technical support vs. general Q&A.

### 4. Parallelization (workflow)
Two forms:
- **Sectioning** — break task into independent subtasks, run in parallel
- **Voting** — run the same task multiple times, aggregate results
- **Use when:** Subtasks are independent (sectioning) or higher confidence is needed (voting).
- **Example:** One model answers, another screens for guardrails simultaneously.

### 5. Orchestrator-Workers (workflow → agent boundary)
Central LLM breaks down tasks dynamically, delegates to worker LLMs, synthesizes results.
- **Use when:** Subtasks can't be predicted upfront. More flexible than parallelization.
- **Example:** Complex coding changes where number of files and nature of edits depend on the task.

### 6. Evaluator-Optimizer (workflow)
One LLM generates, another evaluates and gives feedback — iterates in a loop.
- **Use when:** Clear evaluation criteria exist AND iterative refinement adds measurable value.
- **Example:** Translation where initial pass misses nuance; evaluator critiques and generator revises.

### 7. Full Agents
LLM using tools in a loop based on environmental feedback. Plans and operates independently. Pauses for human input at checkpoints or blockers.
- **Use when:** Open-ended problems where required steps can't be predicted. Task requires trust in model decision-making.
- **Cost:** Higher costs, compounding error risk. Requires sandboxed testing + guardrails.

---

## Three core principles

1. **Simplicity** — keep agent design as simple as possible
2. **Transparency** — explicitly show the agent's planning steps
3. **ACI (Agent-Computer Interface)** — invest as much in tool documentation and testing as in HCI

---

## On frameworks

Frameworks (n8n, LangChain, etc.) simplify standard tasks but:
- Add abstraction layers that obscure prompts and responses → harder to debug
- Make it tempting to add complexity when simple would work
- **Recommendation:** Start with direct API calls. If you use a framework, understand what's under the hood.

---

## Tool engineering (ACI)

Tool definitions deserve as much attention as prompts:
- Is it obvious how to use the tool from its description alone?
- Use parameter names that make errors hard to make (poka-yoke)
- Include example usage, edge cases, input format requirements
- Test extensively — run many example inputs, observe mistakes, iterate
- Prefer formats close to what the model has seen naturally (e.g., code in markdown > code in JSON)
- Don't require the model to count or track state it shouldn't have to (e.g., require absolute filepaths, not relative)

---

## Coaching questions to ask when a user proposes an AI system

Use these to probe before building. Work up the complexity ladder — challenge each jump.

1. **Could this be a single LLM call with retrieval?** What specifically requires multiple steps?
2. **Which pattern fits?** Prompt chaining (fixed steps)? Routing (distinct categories)? Parallelization (independent subtasks)? Orchestrator-workers (unpredictable subtasks)?
3. **Workflow or agent?** Do the steps need to be predefined, or does the model need to decide them dynamically? What breaks if you go with a workflow instead of an agent?
4. **What's the failure mode?** Where does this system degrade? What's the blast radius when it fails?
5. **What are the tools?** Is each tool's interface obviously usable from its description? Could a junior developer use it correctly from the docstring alone?
6. **Where does latency come from?** Which parts can be parallelized? Which steps are blocking?
7. **What does success look like objectively?** How do you measure it? Can you test it without running the whole system?
