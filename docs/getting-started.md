# Getting started

You have **206 skills installed** and **4 pipeline workflows**. The toolkit is wide. This guide walks you from zero to your first finished pipeline run in under 10 minutes.

## What you'll do

1. Verify the toolkit loaded
2. Run a fake Upwork bid end-to-end (the fastest pipeline)
3. Inspect the artifacts the pipeline produced
4. Know which workflow to reach for next time

By the end you'll have a folder under `upwork/` with a proposal you could (in principle) paste into Upwork. The bid will be fake — the muscle is real.

## What you need

- This repo cloned
- Claude Code open in this directory
- ~10 minutes
- Miro and Notion connected — if not yet, follow the [Setup section in the README](../README.md#setup) first (5 minutes)

## Step 1 — Verify the toolkit loaded

In your terminal:

```bash
ls .claude/skills | wc -l
```

You should see `206`. If you see something dramatically lower, the project-local skills aren't installed — re-run the install steps from the main README.

Now open Claude Code in this directory and type:

> What's the description of `/upwork-job`?

You should get back a paragraph describing the 5-minute Upwork pipeline. If the skill isn't found, restart Claude Code so it re-reads `.claude/skills/`.

**What just happened:** Claude reads the `description:` frontmatter from each `SKILL.md` file and uses it to decide when to auto-trigger a skill. That's why pasting an Upwork job description later will fire `/upwork-job` automatically.

## Step 2 — Paste a fake Upwork job

Copy this fake job description (or use a real one from Upwork) and paste it into Claude Code:

> Project description:
> We're a 12-person ecommerce brand on Shopify. We answer the same customer questions 300+ times a week (sizing, shipping, return windows). We want an AI agent that lives on our help center and reduces support tickets by at least 40%.
>
> Skills required: OpenAI / Claude, RAG, JS or Python, Shopify integrations
> Budget: $4,000 fixed
> Timeline: 4 weeks
> About the client: Member since 2022, $50k+ spent, 4.9 rating

**What just happened:** The trigger phrases ("Project description", "Budget", "About the client") matched `/upwork-job`'s `description:`. The skill is now running 6 internal beats.

Because Socratic mode is on by default, the skill will probably pause after Beat 1 and ask you something like *"What's your one-line read on what they actually need? And what's your gut on the architecture?"* Answer with your real first-draft thinking — that's the whole point.

If you're impatient, say "just do it" and the skill will produce the full output without prompting.

## Step 3 — Inspect what was produced

After ~15–20 minutes you should have **5 files**:

```
upwork/
  YYYY-MM-DD-shopify-help-center-agent/
    JOB.md          ← the job description (verbatim archive)
    ANALYSIS.md     ← signal + JTBD framing + system design + Miro diagram spec + mini-board verdict
    CLIENT_DOC.md   ← substantive document for the client (paired with the Miro board)
    LOOM_SCRIPT.md  ← Hormozi-style bullet-point script for your 2–3 min Loom
    PROPOSAL.md     ← the ≤300-word Upwork message + delivery checklist at the bottom
```

`LOOM_SCRIPT.md` is the killer differentiator. Most freelancers send text; you send a recorded walkthrough of a real architecture diagram you spec'd in `ANALYSIS.md ## Miro diagram spec`.

Behind the scenes, the pipeline invoked **other installed skills** to produce this — `/thinking-jobs-to-be-done` (real-need framing), mini `/ask-the-board` (3-advisor stress test), and `/hormozi-hooks` (Loom opening). Each section of `ANALYSIS.md` is sourced from a chained skill, not internal reinvention.

The order to do things is in the checklist at the bottom of `PROPOSAL.md`: build Miro with `/miro-diagram`, record Loom, paste URL into proposal, send, log via `/log-system`.

Read the proposal critically:

- Would you actually send this? If yes, the pipeline works for you.
- Is something off — price feels wrong, scope unclear, language doesn't sound like you?
- That's not a bug. It's a tuning point. The next time you run `/upwork-job` you'll have a clearer prompt for the Socratic stage.

## What you built

You now know:

- How to trigger a pipeline by pasting raw input (no slash command required)
- Where the artifacts land
- That Socratic mode pauses for your thinking before producing the final artifact
- That you can edit any artifact before sending — the pipeline produces drafts, not commitments

## Pick your next workflow

| Situation | Workflow | Doc |
| --- | --- | --- |
| Real Upwork bid | `/upwork-job` | [workflows/01-upwork-job.md](./workflows/01-upwork-job.md) |
| Just got off a client call | `/client-call` | [workflows/02-client-call.md](./workflows/02-client-call.md) |
| Have your own idea to test | `/novel-idea` | [workflows/03-novel-idea.md](./workflows/03-novel-idea.md) |
| Confirmed engagement, full deliverable | Perfect Path | [workflows/04-perfect-path.md](./workflows/04-perfect-path.md) |

## Three things that change everything

1. **Socratic mode is on by default.** When you trigger a pipeline, expect to be asked probing questions before the skill produces an artifact. The point is to build YOUR judgment, not outsource it. Override with "just do it" / "no questions" / "I'm in a hurry" if you need speed. Project-level setting in `CLAUDE.md`.

2. **`docs/solutions/` is the learning layer.** After Phase 8 of the Perfect Path, `/ce-compound` writes learnings into `docs/solutions/`. The NEXT project's Phase 0 reads them. That's how the toolkit gets faster every time you use it.

3. **`docs/systems/` is the portfolio layer.** Every system you ship (or pitch, or shelf) gets logged via `/log-system` — name, client, Miro link, stack, status. When pitching a new client, `/find-system` cites prior work in seconds. Over 10+ entries you'll see patterns: what categories convert, what stacks repeat, what gets shelved.

## When you forget which skill does what

See [skills-catalog.md](./skills-catalog.md) — categorized index of all 206.
