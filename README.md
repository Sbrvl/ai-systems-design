# AI Systems Design

A Claude Code plugin for designing AI systems for clients: scope a bid, debrief a client
call, pressure-test an idea, and stress-test the result with an advisor board.

> This README is being rebuilt. The full version, with pipeline diagrams, eval scores and a
> worked example, lands with the documentation PR.

## Install

```
/plugin marketplace add Sbrvl/AI-Systems-Design
/plugin install ai-systems-design@ai-systems-design
```

The core plugin is prompt text only. Skills from a plugin are namespaced, so you call them
as `/ai-systems-design:upwork-job`. Claude also picks them up from what you paste.

## Skills

| Skill | What it does |
|---|---|
| `/ai-systems-design:upwork-job` | Turns a pasted job post into an analysis, a client document, a diagram spec, a Loom script and a proposal |
| `/ai-systems-design:client-call` | Turns call notes or a transcript into the real problem, an architecture, objections and a follow-up |
| `/ai-systems-design:novel-idea` | Pressure-tests your own idea and returns BUILD, PILOT or SHELVE with a 7-day plan |
| `/ai-systems-design:ask-the-board` | Runs a proposal or design past eight advisor archetypes, two rounds, with votes |
| `/ai-systems-design:coaching-mode` | The shared coaching behaviour: the pipelines ask for your read before producing artifacts; say "just do it" to skip |
| `/ai-systems-design:log-system`, `/ai-systems-design:find-system` | Keep and search a markdown portfolio of systems you have built or pitched |
| `/ai-systems-design:agent-pattern-ladder` | Checks each pattern in an LLM architecture against a simpler alternative and asks what it buys |
| `/ai-systems-design:cost-estimate` | Estimates monthly running cost (low, expected, high) from a dated price table |

## Add-ons

The pipelines call skills from these add-ons, listed in the same marketplace. Each one is a
whole upstream pack, so install only the ones you want, for example
`/plugin install thinking-skills@ai-systems-design`.

| Add-on | Skills in the pack | Used by |
|---|---|---|
| `thinking-skills` | 28 | user-invoked only: the pipelines apply the same methods inline; run these yourself for a deeper pass |
| `hormozi-skills` | 18 | upwork-job, client-call, novel-idea |
| `marketing-skills` | 53 | upwork-job, client-call, novel-idea (only when the market or end user is unclear) |
| `miro` | 3 + an MCP server | drawing the diagram spec on a Miro board |
| `firecrawl-lean` | 1 | live web research |

Every pipeline completes with the core plugin alone: each step that prefers an add-on
skill carries a short inline fallback, and uses the add-on when it is installed. See
[THIRD_PARTY.md](THIRD_PARTY.md) for each add-on's author, license and pinned commit.

## License

[MIT](LICENSE)
