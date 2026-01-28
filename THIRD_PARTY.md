# Third-party components

This repository vendors no third-party code. The marketplace in
[`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json) lists the add-ons
below by reference. Each one installs from its author's own repository at the pinned commit
and stays under its author's license. To update one, review the upstream diff, then bump
the `sha`.

| Add-on | Upstream | License | Pinned commit | What the pipelines use it for |
|---|---|---|---|---|
| `thinking-skills` | [tjboudreaux/cc-thinking-skills](https://github.com/tjboudreaux/cc-thinking-skills) | MIT | `7b8fece345df` | Mental models you run yourself (the skills are user-invoked only); the pipelines apply the same methods inline |
| `hormozi-skills` | [alexsmedile/hormozi-skills](https://github.com/alexsmedile/hormozi-skills) | MIT | `910545c278d9` | Offer, hook, pitch and objection frameworks for proposals |
| `marketing-skills` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | MIT | `90606af73c08` | Competitor profiling and customer research |
| `miro` | [miroapp/miro-ai](https://github.com/miroapp/miro-ai) (`claude-plugins/miro`) | MIT | `a47127f06647` | Rendering a pipeline's diagram spec on a Miro board (ships an MCP server) |
| `firecrawl-lean` | [alexsmedile/firecrawl-lean](https://github.com/alexsmedile/firecrawl-lean) | MIT | `df1dce612dc3` | Live web research: the client's company, competitors, current model prices |

## Not listed, but compatible

These were part of the private workspace this project grew out of. They are general
developer tools rather than AI-systems design, so install them from their own marketplaces
if you want them:

| Project | License | Install |
|---|---|---|
| [garrytan/gstack](https://github.com/garrytan/gstack) | MIT | Follow its README: the marketplace plugin is a setup stub that installs the skills |
| [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin) | MIT | `/plugin marketplace add EveryInc/compound-engineering-plugin` then `/plugin install compound-engineering@compound-engineering-plugin` |
| [kgraph57/mckinsey-style-visualization-skill](https://github.com/kgraph57/mckinsey-style-visualization-skill) | MIT | `npx skills add kgraph57/mckinsey-style-visualization-skill` |
| [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) | Apache-2.0 | `uv tool install graphifyy && graphify install` |
