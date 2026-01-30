---
name: log-system
description: Adds or updates an entry in the user's systems database, a markdown portfolio of every AI system they have built, are building, pitched or shelved. Use for "log this system", "add this to my portfolio", "save this to the systems db", "mark X as delivered", "update the status of Y", or after a pipeline finishes. Writes docs/systems/<slug>.md with YAML frontmatter in the user's project and keeps the docs/systems/README.md index in step. Not for searching past work: use the find-system skill.
---

# Log system

## Purpose

Each logged system becomes something the user can reuse:

- Cite prior work when pitching ("we built something similar for an ecommerce client")
- Spot patterns across categories: what wins, what gets shelved
- Find reusable architecture: templates, prompts and configs from past systems
- Show a portfolio to inbound leads

All files live in the **user's project**, under `docs/systems/`. This plugin ships only
the templates.

## Trigger

- "log this", "save this system", "add to portfolio", "add to systems db"
- The user just finished `/ai-systems-design:upwork-job`, `/ai-systems-design:client-call` or `/ai-systems-design:novel-idea`
- A status change: idea, bidding, confirmed, in-progress, delivered, shelved

## Coaching (default)

Coaching is on (see `/ai-systems-design:coaching-mode`). After detecting context, ask three questions before
writing:

1. "What's the one-line description in your words?" Not the client's words: what you would
   tell another engineer in 15 seconds.
2. "What's the one thing that made this technically interesting?"
3. "What's the one thing that makes it a good business?" ROI, repeat purchase or strategic
   fit.

Record the answers verbatim; they are the most valuable fields later. In fast mode ("just
log it", "fill from context"), fill from context and skip the questions.

## Detect context

If the user names a folder ("log upwork/2026-07-01-voice-agent"), use it. Otherwise look at
the working directory:

- `upwork/<latest>/` recently changed: pre-fill from `JOB.md`, `ANALYSIS.md`,
  `CLIENT_DOC.md`. Source `upwork`, status `bidding`.
- `calls/<latest>/` recently changed: pre-fill from `CALL_NOTES.md`, `ANALYSIS.md`,
  `CLIENT_DELIVERABLE.md`. Ask for the source (referral, inbound, outbound).
- `ideas/<latest>/` or `ideas/shelved/<latest>/` recently changed: pre-fill from
  `IDEA.md` and `VERDICT.md`. Source `personal`; status `idea`, or `shelved` when
  the folder is under `ideas/shelved/` or the verdict was SHELVE.
- None of these: ask the user for the source.

Show pre-filled fields as a draft for the user to confirm or edit.

In fast mode ("just log it", "fill from context"), skip the questions and the confirmation:
write the entry straight away. A source that cannot be inferred is `null`. The report
lists every field that was inferred or left null.

## Entry format

Path: `docs/systems/<slug>.md`, where `<slug>` is `<date_started>-<name-words>`: the
start date followed by the first three to five words of the name in kebab case (for
example `2026-06-09-help-center-agent`). The slug already contains the date; never add it
twice. Use the frontmatter and sections in
[references/entry-template.md](references/entry-template.md).

## Index format

Path: `docs/systems/README.md`. If it does not exist, create it from
[references/index-template.md](references/index-template.md). Insert each new row at the
top of the table (most recent first):

```
| <emoji> <status> | [<name>](./<slug>.md) | <client> | <system_type> | <tech_stack[0]> + N | [board](<miro_url>) | <date_started> |
```

Status emoji: 💡 idea, 📩 bidding, ✅ confirmed, 🟡 in-progress, 🟢 delivered,
⚪ shelved. If `miro_url` is null, the board column shows `—`.

## Process

1. Detect context.
2. Ask the three coaching questions (unless fast mode).
3. Draft the entry, show it, ask "anything to fix before this is final?" (skipped in fast
   mode).
4. On confirmation (or straight away in fast mode), write `docs/systems/<slug>.md`, then
   insert the row at the top of the
   index and write it back.
5. Report: "Logged as `<slug>`. Index has N systems."

## Updating an entry

For "update X to delivered" or "mark Y as shelved":

1. Find `docs/systems/<slug>.md` by name or slug.
2. Update `status` (and `date_delivered` when delivered).
3. Update the index row's emoji and status.
4. When the status becomes delivered, offer to fill "What worked", "What didn't" and
   "Reusable pieces". This is where the database earns its keep.

## Hard rules

- One file per system; the date in the slug keeps it sortable and unique.
- Status changes go to both the entry and the index.
- No invented fields. Unknown values are `null`; an anonymous client is `undisclosed`.
  Never invent a price.
- Frontmatter is valid YAML; quote strings with special characters.
- Required fields: name, status, system_type. `source` is required unless it cannot be
  inferred in fast mode, when it is `null`. Everything else may be null; don't
  prompt for every optional field.
- Leave the after-delivery sections blank until the status is delivered.
