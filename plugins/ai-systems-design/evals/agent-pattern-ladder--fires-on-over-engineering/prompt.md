---
max_turns: 6
timeout_seconds: 300
tags: [trigger]
allowed_tools: [Read, Glob, Grep, Skill]
---

Is this over-engineered? To sort incoming invoices into five categories I have a planner agent that hands each invoice to one of four worker agents, then a reviewer agent checks the result.
