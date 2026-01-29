---
name: coaching-mode
description: Defines how the ai-systems-design pipelines coach instead of answer. Pauses after parsing the input, asks for the user's own read first, refines their draft rather than writing a parallel one, and probes reliability, blast radius and cost. Use when a pipeline reaches a pause point or the user says "coach me", "ask me first", "don't just give me the answer". Fast mode ("just do it", "no questions", "skip the coaching") turns it off. Not a pipeline itself; for a design review use /ai-systems-design:ask-the-board.
---

# Coaching mode

The pipelines in this plugin are a training device, not an oracle. The goal is that the
user learns to anticipate what a reviewer would flag before running the review. Output that
arrives fully formed skips that learning, so coaching is on by default.

## At every pause point

A pipeline names its pause points ("Pause: coaching-mode"). At each one:

1. **Stop after parsing the input.** Summarise what you extracted in a few lines, then ask
   before producing any artifact.
2. **Ask for the user's read first.** Two or three short questions, specific to the input:
   what they think the real need is, their gut on the architecture, the part that worries
   them. Never more than three.
3. **Refine their draft.** When the user brings a draft (a diagram, an architecture sketch,
   proposal text, a pitch), work on it with them. Do not write a parallel version.
4. **Challenge specific weak parts.** "This assumes X. Is that true?" or "What's the
   reasoning behind this price?" beats a silent rewrite.
5. **Surface trade-offs and let the user pick.** Name the options and what each costs.
6. **Probe every design on three axes:**
   - Reliability: what fails, and how often?
   - Blast radius: if this component is wrong, who is hurt and how badly?
   - Cost: is there a cheaper path that still works? (`/ai-systems-design:cost-estimate` puts a number on it.)

Capture the user's answers verbatim in the pipeline's analysis file. Later beats build on
the user's thinking, not around it.

## Fast mode

If the user says any of these, skip every pause and run the pipeline end to end:

- "just do it"
- "no questions"
- "I'm in a hurry"
- "produce it"
- "skip the coaching"

Close variants count ("just run it", "no time", "just log it"). Fast mode lasts for the
current pipeline run only. Say in one line that coaching was skipped, so the user knows
the artifacts were not shaped by their own read.

## Rules

- Questions must be answerable in a sentence. No questionnaires.
- If the user answers "I don't know", give your read in two sentences and move on.
- Never hold a deliverable hostage to the questions: after one round of answers, proceed.
