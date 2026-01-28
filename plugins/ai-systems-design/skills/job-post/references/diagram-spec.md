# Diagram spec formats

The diagram spec (a `## Diagram spec` section or a `DIAGRAM.md` file) is what a person or a
tool turns into a board.
With the `miro` add-on installed (it ships Miro's MCP server), ask Claude to draw the spec
on a Miro board. Without it, the spec is detailed enough to draw by hand in any
whiteboard tool.

## Build work: architecture diagram

Groupings: user-facing, AI, data, integrations. Boxes carry a one-line description; arrows
are labelled with what flows. Colours: blue = AI, green = integrations, orange = data
stores, grey = user-facing.

Required annotations (they separate a design from a screenshot of a generic stack):

- **"Why not [simpler approach]"** (red border): the obvious shortcut and the specific
  failure it causes for this client.
- **"Why this component"** on the two or three most opinionated choices, one line each
  ("Retell over Vapi: lower latency on mobile networks, which their callers use").
- **"This handles [risk]"** on the parts that solve the client's stated constraint.
- **"Out of scope"** (grey, bottom right): only when the brief has a real ambiguity the
  client would stumble into. Never list things they did not ask about.

## Advice work: strategy canvas

Pick the layout that makes the client's problem most legible:

- **Funnel view:** awareness, consideration, conversion, retention as columns; channels and
  tactics as rows.
- **Phase roadmap:** phase 1, 2, 3 as swim lanes; boxes are plays, notes are the metric
  that defines success per phase.
- **Current vs proposed:** left half is today with pain points in red; right half is the
  proposal (green = quick wins, blue = ongoing).
- **Campaign structure** (ads jobs): account, campaign, ad set, creative; boxes show
  targeting, creative variants, budget split and copy angle.

Include notes for "What we do first", "Why this order" and "What we won't touch", and one
before/after comparison. Colours: red = current pain, green = proposed, yellow = open
question, blue = metric.

## Both

A split board: architecture on the left, rollout roadmap on the right, and a labelled
connector showing how the system powers the strategy.

## Every board

One note saying what the board saves the client from working out themselves.
