# Workflow 1: Upwork job bid (15-20 min)

## Purpose

Paste an Upwork job post and get back a bid package: an analysis, a document for the
client, a diagram spec, a 2-3 minute Loom script and a ready-to-paste proposal.

## Trigger

- Paste an Upwork job post (title, body, budget, skills)
- `/ai-systems-design:upwork-job`, "I'm bidding on this", "here's an Upwork job"
- Upwork markers in the text: "Hourly:", "Fixed-price:", "About the client"

## Beats

Every beat completes with the core plugin alone. A beat invokes an add-on skill only when
it is installed and Claude may call it; otherwise it runs the method inline. The
thinking-skills add-on is user-invoked only, so its methods always run inline.

| Beat | Skill (add-on) | Output |
|---|---|---|
| 1. Parse, classify, budget signal | internal; optional `firecrawl-lean`, `competitor-profiling` (marketing-skills) | `ANALYSIS.md ## Job signal` |
| 2. Your read (coaching pause) | `coaching-mode` | `ANALYSIS.md ## User's read` |
| 3. Job to be done | inline (you can run `thinking-jobs-to-be-done` yourself for more depth) | `ANALYSIS.md ## Job to be done` |
| 4. Design, with running cost | internal; `cost-estimate`, `agent-pattern-ladder` | `ANALYSIS.md ## System design` or `## Approach design` |
| 5. Mini board (Engineer, Dealmaker, Simplifier) | `ask-the-board` mini mode | `ANALYSIS.md ## Mini-board verdict` |
| 6. Diagram spec | internal | `ANALYSIS.md ## Diagram spec` |
| 7. Loom hook | `hormozi-hooks` (hormozi-skills) | first 15 seconds of the Loom |
| 8. Assemble, with proof point, rates and terms from `.aisd/profile.md` if present (placeholders otherwise) | internal | `CLIENT_DOC.md`, `LOOM_SCRIPT.md`, `PROPOSAL.md` |

## Output

```
upwork/<YYYY-MM-DD>-<job-slug>/
  JOB.md
  ANALYSIS.md
  CLIENT_DOC.md
  LOOM_SCRIPT.md
  PROPOSAL.md
```

## Your profile

Proof points, rates and terms come from `.aisd/profile.md` in your project. Copy the fictional example in
`plugins/ai-systems-design/skills/upwork-job/references/profile.example.md` and replace
every line. Without a profile, proposals make no credential claims and leave price and
terms as placeholders for you to fill.

## Optional follow-ons

| If you want to | Run |
|---|---|
| Draw the diagram spec on a Miro board | ask Claude to draw it, with the `miro` add-on installed |
| Longer pitch variations | `/hormozi-skills:hormozi-pitch` |
| Value-anchored pricing tiers | `/hormozi-skills:pricing-strategy` |
| Log the bid | `/ai-systems-design:log-system` (status: bidding) |
