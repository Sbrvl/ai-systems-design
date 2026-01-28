# Workflow 1: job post (about 10 min)

## Purpose

Paste any posting that asks for work (a freelance marketplace post, a job board listing,
an RFP, a client's email brief) and get back a short analysis with a running-cost line and
a reply you can edit and send.

## Trigger

- "here's a job posting", "should I bid on this", "help me respond to this RFP", "write a
  proposal for this brief"
- `/ai-systems-design:job-post`

If you have already spoken to the client, use `/ai-systems-design:client-call` instead.

## Beats

Every beat completes with the core plugin alone.

| Beat | Skill | Output |
|---|---|---|
| 1. Read the posting: ask, real need, budget, build or advice | internal; optional `firecrawl-lean` | `POSTING.md`, `ANALYSIS.md ## Signal` |
| 2. Your read (coaching pause) | `coaching-mode` | `ANALYSIS.md ## User's read` |
| 3. Real need and sketch, with running cost | internal; `cost-estimate`, `agent-pattern-ladder` | `ANALYSIS.md ## Real need`, `## Sketch`; `DIAGRAM.md` when it helps |
| 4. Quick board check (Engineer, Dealmaker, Simplifier) | `ask-the-board` mini mode | `ANALYSIS.md ## Board check` |
| 5. The reply | internal | `PROPOSAL.md` |

## Output

```
jobs/<YYYY-MM-DD>-<slug>/
  POSTING.md
  ANALYSIS.md
  PROPOSAL.md
  DIAGRAM.md   only when a picture helps
```

## Your profile

Proof points, rates and terms come from `.aisd/profile.md` in your project. Copy the
fictional example in `plugins/ai-systems-design/skills/job-post/references/profile.example.md`
and replace every line. Without a profile, the reply makes no credential claims and leaves
the price as a placeholder.

## Optional follow-ons

| If you want to | Run |
|---|---|
| Draw the diagram on a Miro board | ask Claude to draw it, with the `miro` add-on installed |
| Longer pitch variations | `/hormozi-skills:hormozi-pitch` |
| Log the bid | `/ai-systems-design:log-system` (status: bidding) |
