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

The core plugin is prompt text only. Optional add-ons (thinking models, offer frameworks,
market research, Miro, Firecrawl) are listed in the same marketplace and install one by one,
for example `/plugin install thinking-skills@ai-systems-design`. See
[THIRD_PARTY.md](THIRD_PARTY.md) for what each one is, its license and the pinned commit.

## Skills

| Skill | What it does |
|---|---|
| `/upwork-job` | Turns a pasted job post into an analysis, a client document, a diagram spec, a Loom script and a proposal |
| `/client-call` | Turns call notes or a transcript into the real problem, an architecture, objections and a follow-up |
| `/novel-idea` | Pressure-tests your own idea and returns BUILD, PILOT or SHELVE with a 7-day plan |
| `/ask-the-board` | Runs a proposal or design past eight advisor lenses, two rounds, with votes |
| `/log-system`, `/find-system` | Keep and search a markdown portfolio of systems you have built or pitched |
| `/agent-pattern-ladder` | Checks an LLM architecture against the agent complexity ladder and asks what each step up buys |
| `/cost-estimate` | Estimates monthly running cost (low, expected, high) from a dated price table |

## License

[MIT](LICENSE)
