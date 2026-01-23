
# Workflow 1 — Upwork job bid (5 min)

## Purpose

Walk in with a raw Upwork job description, walk out 5 minutes later with: a ready-to-paste Upwork proposal, documentation to send the client, and exact talking points for any call that follows.

## Trigger

- Paste an Upwork job description (title + body + budget + skills)
- Type `/upwork-job`, "I'm bidding on this", "here's an Upwork job"
- Any text containing Upwork tells: "Hourly:", "Fixed-price:", "About the client", "Member since"

## Skill sequence

| Beat | Time | Skill / logic | Output |
| --- | --- | --- | --- |
| 1. Parse | 30s | `/upwork-job` (internal) | Job signal extraction: title, real problem, budget, red/green flags |
| 2. Design | 60s | `/upwork-job` (internal) | One-shot architecture, no exploration |
| 3. Mini-board | 60s | `/upwork-job` (internal, compressed `/ask-the-board`) | 3 advisors — Karpathy, Hormozi, Graham — one round, fast verdict |
| 4. Documentation | 90s | `/upwork-job` (internal) | `DOCUMENTATION.md` — what to send the client |
| 5. Talking points | 60s | `/upwork-job` (internal) | `TALKING_POINTS.md` + `PROPOSAL.md` |

**Primary skill:** `/upwork-job`
**Embedded skill logic:** compressed `/ask-the-board` (3 advisors instead of 8)

## Output

```
upwork/
  <YYYY-MM-DD>-<job-slug>/
    JOB.md            ← original job description (verbatim, for the record)
    ANALYSIS.md       ← Beats 1–3
    DOCUMENTATION.md  ← what to send the client
    TALKING_POINTS.md ← what to say on the call + 5 questions to ask them
    PROPOSAL.md       ← ≤300-word Upwork message, ready to paste
```

## Optional follow-on skills

After the pipeline finishes, run any of these to deepen the output:

| If you want to… | Run |
| --- | --- |
| Send a visual architecture along with the proposal | `/miro-diagram` |
| Convert `DOCUMENTATION.md` to a PDF | `/make-pdf` |
| Get longer pitch variations (short / medium / long) | `/hormozi-pitch` |
| Pre-handle objections the client might raise | `/objection-destroyer` |
| Set value-anchored pricing with tiers | `/pricing-strategy` |
| Generate scroll-stopping social-style hooks for outreach | `/hormozi-hooks` |

## Why this pipeline is short

Upwork bids are cold — the client has 30+ proposals to read. The 5-minute budget is intentional: enough to produce a defensible package, not so much that you over-invest before knowing if they'll respond.
