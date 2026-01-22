# Workflow Documentation

Each file in this directory documents one workflow: which skills run, in what order, and what artifacts come out.

| # | Workflow | Trigger | Time | Doc |
| --- | --- | --- | --- | --- |
| 1 | Upwork job bid | Paste an Upwork job description | 5 min | [01-upwork-job.md](./01-upwork-job.md) |
| 2 | Client call debrief | Paste transcript / typed notes / Wispr dictation | 10–15 min | [02-client-call.md](./02-client-call.md) |
| 3 | Novel idea pressure test | Describe a system you've been thinking about | 15–20 min | [03-novel-idea.md](./03-novel-idea.md) |
| 4 | Perfect Path (confirmed engagement) | Run phases manually over sessions | 1–3 sessions | [04-perfect-path.md](./04-perfect-path.md) |

## How to read a workflow doc

Each doc has the same 5 sections:

1. **Purpose** — when to use this workflow
2. **Trigger** — what makes the pipeline start
3. **Skill sequence** — the exact skills called in order
4. **Output** — what files you get back
5. **Optional follow-on skills** — what to run next if you want to deepen the output

## Where the skills live

- `.claude/skills/` — project-local copy (206 skills, version-controlled with this repo)
- `~/.claude/skills/` — global install (same skills, available across all projects)

Project-local takes precedence over global when both are present.
