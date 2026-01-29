---
name: upwork-job
description: Turns a pasted Upwork job post into a bid package in about 15-20 minutes. Classifies the job, frames the real need, designs the system or approach, runs a mini advisor board, then writes an analysis, a client document, a diagram spec, a 2-3 minute Loom script and the proposal. Use for "/ai-systems-design:upwork-job", "I'm bidding on this", "here's an Upwork job", or a pasted post with "Hourly:", "Fixed-price:" or "About the client". Not for debriefing a call with a lead you have already spoken to: use /ai-systems-design:client-call.
---

# Upwork job: bid pipeline

An orchestrator. It calls other skills where they exist and does the step itself when
they don't, so it completes with only this plugin installed. Each beat adds a section to
`ANALYSIS.md`. About 15-20 minutes in total.

Coaching is on by default (see `/ai-systems-design:coaching-mode`). Upwork bids are time-sensitive, so the
coaching here is compressed to one pause, at Beat 2.

## Trigger

- A pasted Upwork job post (title, body, budget, skills)
- `/ai-systems-design:upwork-job`, "I'm bidding on this"
- Upwork markers in the text: "Hourly:", "Fixed-price:", "About the client", "Member since"

## Beat 1: parse the job (internal)

Extract the title, the real problem (quote it), stated versus implied deliverable, budget
signal, timeline, industry, who decides, and red and green flags. Write under
`## Job signal`.

**Budget signal first.** Every later recommendation is sized to it. A $500 job and a
$5,000 job do not get the same architecture.

**Classify the job.** Write `## Job type: <type>` as the first line of `ANALYSIS.md`.

| Type | Signals | Beat 4 becomes | Diagram becomes |
|---|---|---|---|
| `system-build` | build, deploy, integrate, automate, pipeline, agent, API | System architecture | Architecture diagram |
| `strategy-consulting` | help me with, manage, advise, optimise, ads, marketing, content, SEO | Approach design | Strategy canvas |
| `hybrid` | both, e.g. "set up AI-powered ads", "build and manage our chatbot" | Architecture + rollout plan | Both, side by side |

**Sparse posts.** If the post is under ~150 words or names no tools, infer the domain and
list likely platforms under `## Platform defaults`, marked as inferred. Use
[references/platform-defaults.md](references/platform-defaults.md). Never leave the
architecture nameless and never invent a tool.

**Research only when it changes the design.** If the post names the client's company, a
competitor, or a niche platform where live facts would change the design, research it with
`/firecrawl-lean:firecrawl-lean` (`firecrawl-lean` add-on). If the client sits in a defined market and
naming competitors would sharpen the pitch, run `/marketing-skills:competitor-profiling`
(`marketing-skills` add-on). Without them, say which facts you could not check and mark
them as assumptions. Skip research when the post already carries enough context.

## Beat 2: the user's read (pause)

Pause: coaching-mode. Ask at most two questions, matched to the job type:

- `system-build`: "What's your read on the architecture? Which component would you push
  back on?"
- `strategy-consulting`: "Why do you think their current approach isn't working? What's
  the one thing you'd do in week 1?"
- `hybrid`: "What matters more to them right now: the system running, or results from
  it?"

Record the answers under `## User's read` and build on them. Skipped in fast mode.

## Beat 3: job to be done

Invoke `/thinking-skills:thinking-jobs-to-be-done` (`thinking-skills` add-on) with the parsed job.
Capture the job the client is hiring this system for, beyond the listed features. Write
under `## Job to be done`.

If `/thinking-skills:thinking-jobs-to-be-done` is not installed: write one sentence in the form "When
[situation], they want to [motivation], so they can [outcome]". Then name what they use
today (the thing being fired), the functional, emotional and social parts of the job, and
the one outcome they will judge you on. Quote the post wherever it supports a claim.

If the real end user of the system is unclear from the post, also run
`/marketing-skills:customer-research` (`marketing-skills` add-on); without it, state your best guess at
the end user and mark it as an assumption to confirm in the first message.

## Beat 4: design (forks on job type)

**Cost rules for every design:**

- Default to the cheapest tool that reliably does the job. Pick something pricier only for
  a concrete failure mode of the cheaper one at this client's scale, and name it.
- Model choice: start with a small, cheap model (e.g. Claude Haiku or GPT-4o-mini class)
  for high-volume or simple steps. Move up only where a step needs it.
- Prefer managed services over custom builds unless scale or compliance rules them out.
- Put a number on running cost (API, platform fees, maintenance) with `/ai-systems-design:cost-estimate`
  and carry it into the client document. Hidden running costs are how projects get shut
  down after delivery.
- If the design climbs past a single call or a simple chain, run `/ai-systems-design:agent-pattern-ladder`
  to check each step up is earned.

**`system-build`**: write `## System design`:

- Three to five components, one line each
- Data flow: what enters, what happens at each step, what leaves
- Stack: named models and tools, each with a one-line reason tied to this client
- The obvious alternative and the specific reason it falls short here
- Why this design fits *this* client's budget, scale, timeline or constraint
- Client-specific risks (what breaks, how often) and how the design handles them
- Running cost per month, from `/ai-systems-design:cost-estimate`
- Out of scope: internal notes only. Surface a limitation to the client only if they would
  reasonably assume it is included. Never list things they did not mention.

**`strategy-consulting`**: write `## Approach design`:

- Phase 1, audit and baseline (week 1): what you examine, which signals you look for
- Phase 2, quick wins (weeks 2-3): highest-leverage changes first
- Phase 3, scale and optimise (ongoing): what you build on what works
- Named tools per phase; what is working and stays, what changes
- Out of scope: same rule as above

**`hybrid`**: a lean architecture first, then a three-phase rollout showing how the
strategy layer sits on the system.

## Beat 5: mini board

Invoke `/ai-systems-design:ask-the-board` in `mini` mode (the Engineer, the Dealmaker, the Simplifier;
one round). This is client work: the Simplifier may sharpen the pitch but must not cut
anything the client asked for. Write under `## Mini-board verdict`. On ITERATE, fix the
one issue and re-run only the objecting seat. If it says ITERATE twice, stop and tell the
user this is probably a bad-fit job.

## Beat 6: diagram spec

Write `## Diagram spec` in the format for the job type, from
[references/diagram-spec.md](references/diagram-spec.md). Do not build the board yourself;
the user decides when.

## Beat 7: Loom opening hook

Invoke `/hormozi-skills:hormozi-hooks` (`hormozi-skills` add-on) with the job to be done and the
client's exact words. Pick the strongest of the outcome, time and mechanism variants. It
becomes the first 15 seconds of the Loom.

If `/hormozi-skills:hormozi-hooks` is not installed: write five one-sentence hooks, one each for
outcome ("[their dream result] in [time]"), time ("[result] without waiting [their current
wait]"), mechanism ("the [specific component] that [removes their pain]"), callout ("if
you're [their exact situation]...") and pain (their problem in their words). Each must use
a phrase from the post and fit in 15 seconds spoken. Pick the one a stranger would least
expect and most want to hear.

## Beat 8: assemble outputs

### Proof point

Look for `.aisd/profile.md` in the user's project.

- **If it exists:** pick the one proof point whose tag fits the client's main constraint.
  Use exactly one, in the Loom mechanism section and once in `PROPOSAL.md` after the
  mechanism paragraph. Frame it around the constraint ("I've hit this exact constraint
  before; here's what we did"), never as an opener, never stacked.
- **If it doesn't:** make no credential claims at all. Add a line to the checklist
  suggesting the user create a profile from
  [references/profile.example.md](references/profile.example.md).
- **Never invent a credential**, a client, a metric or a past project.

`/ai-systems-design:find-system` can also surface a logged past system as evidence, if the user keeps a
`docs/systems/` folder.

### Files

- **`CLIENT_DOC.md`**: the problem in their words, the mechanism, deliverables, out of
  scope (only per the rule above), week-by-week timeline, running cost, pilot-week price,
  risk reversal, why this approach. A placeholder for the board URL.
- **`LOOM_SCRIPT.md`**: the 2-3 minute script below.
- **`PROPOSAL.md`**: an Upwork message of at most 300 words that points to the Loom and
  `CLIENT_DOC.md`. It leads with substance; it never opens with "Hi", "Hello" or "I
  hope". It ends with the checklist below.

## Loom script

| Time | Section | Goal |
|---|---|---|
| 0:00-0:15 | Hook | The dream outcome in their words (Beat 7). No "Hi, I'm..." |
| 0:15-0:45 | Problem and cost | Their pain, quantified |
| 0:45-1:45 | Mechanism | Switch to the board. `system-build`: what it does end to end in one sentence, the component doing the heavy lifting and why it beat the alternative, then the data flow. `strategy-consulting`: what you do first and why, what each phase unlocks. `hybrid`: both layers. Show deliberate decisions, don't narrate every box. |
| 1:45-2:15 | Value stack | Each deliverable mapped to an outcome |
| 2:15-2:35 | Objections | Top three, one-line answer each |
| 2:35-2:50 | Risk reversal | Paid pilot, milestone-based |
| 2:50-3:00 | Call to action | One specific action |

Each section lists: goal, words to use, words to avoid, what is on screen. Bullets, not
paragraphs.

## Checklist at the end of PROPOSAL.md

```markdown
---

## Before sending

1. Read ANALYSIS.md and sanity-check the design and diagram spec.
2. Build the board from the "Diagram spec" section and paste its URL into CLIENT_DOC.md.
3. Read LOOM_SCRIPT.md aloud once. Rewrite lines that don't sound like you.
4. Record the Loom with the board on screen for 0:45-1:45.
5. Paste the Loom URL into the proposal above.
6. Send the message.
7. Log the bid with the log-system skill, status "bidding".
```

Add "8. Create .aisd/profile.md so future bids can cite your experience" when no profile
was found.

## File layout

```
upwork/<YYYY-MM-DD>-<job-slug>/
  JOB.md          the job post, verbatim
  ANALYSIS.md     signal, user's read, job to be done, design, mini board, diagram spec
  CLIENT_DOC.md   the document for the client, paired with the board
  LOOM_SCRIPT.md  the 2-3 minute script
  PROPOSAL.md     the Upwork message and the checklist
```

## Hard rules

- Mirror the client's exact words in the hook and the proposal.
- Never open the Loom or the proposal with "Hi", "Hello" or "I hope".
- Out of scope is never mandatory. Volunteering limitations the client never thought of
  plants doubts and invites scope creep.
- The Loom is 2-3 minutes. Clients scrub longer videos.
- When an add-on skill is installed, invoke it with the Skill tool; don't imitate its
  output. When it is not, use the inline fallback and say so in `ANALYSIS.md`.

## Anti-patterns

- Treating a `strategy-consulting` job as `system-build`: architecture for a client who
  wants a plan shows you didn't read the brief.
- Skipping the board for strategy jobs: it matters more there, because competitors send a
  wall of text.
- Generic guarantees ("100% satisfaction") instead of a milestone-based pilot.
- Generic marketing language ("I'll optimise your campaigns"): name the plays, tools,
  order and metrics.
- A proposal without a Loom script; they are a pair.
