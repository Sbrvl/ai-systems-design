# Systems database

Every AI system you've built, are building, pitched, or shelved. The compounding asset of this workspace — each entry makes future pitches faster and future architectures sharper.

- **Add an entry:** run `/log-system` (auto-detects context from `/upwork-job`, `/client-call`, `/novel-idea`, or Perfect Path runs)
- **Query the database:** run `/find-system` ("have I built a RAG agent for ecommerce?", "what's delivered for healthcare?", "find similar to this")
- **Per-system file template:** see [`_TEMPLATE.md`](./_TEMPLATE.md)

## Index

| Status | Name | Client | Type | Stack | Miro | Started |
| --- | --- | --- | --- | --- | --- | --- |
| _no systems logged yet — run `/log-system` after your first delivery_ | | | | | | |

<!--
EXAMPLE FORMAT (delete this comment block once you have real entries):

| 🟢 delivered | [Shopify Help Center Agent](./2026-06-09-shopify-help-center-agent.md) | Acme Apparel | rag-agent | Claude Sonnet + N | [board](https://miro.com/app/board/...) | 2026-06-09 |
| 🟡 in-progress | [Legal Research Assistant](./2026-07-01-legal-research-assistant.md) | Example Legal LLP | rag-agent | Claude + Weaviate + N | [board](https://...) | 2026-07-01 |
| 📩 bidding | [Sales Call Analyzer](./2026-07-15-sales-call-analyzer.md) | Example Sales Co | analytics | Whisper + Claude + N | — | 2026-07-15 |
-->

## Status legend

| Emoji | Status | Meaning |
| --- | --- | --- |
| 💡 | idea | Pressure-tested via `/novel-idea`, verdict was PILOT or BUILD |
| 📩 | bidding | Proposal sent (Upwork, cold, referral), awaiting response |
| ✅ | confirmed | Engagement booked, work not yet started |
| 🟡 | in-progress | Building |
| 🟢 | delivered | Shipped to client |
| ⚪ | shelved | Paused or killed |

## Categorization

**System type** (the architecture pattern):
`rag-agent` · `data-pipeline` · `classifier` · `automation` · `chatbot` · `recommender` · `content-generation` · `analytics` · `voice` · `multimodal` · `other`

**Client industry** (the domain):
`ecommerce` · `saas` · `healthcare` · `fintech` · `agency` · `media` · `govt` · `edtech` · `legal` · `other`

Add new categories as you discover them — but consolidate before fragmenting. Two `rag-agent` entries beat a `rag-agent` and a `retrieval-augmented-generation-bot`.

## Why this exists

Three things compound across projects when this database is kept current:

1. **Pitch speed.** When a lead asks "have you done this before?", `/find-system` gives you the citation in seconds.
2. **Architecture leverage.** When designing a new system, `/find-system` surfaces the prompts, configs, and evals you've already built and can ship again.
3. **Pattern recognition.** Over 10+ entries, you'll see what categories convert, what stacks repeat, and what shelved (and why). That's strategic input on what to chase next.

## How it links to the rest of the workspace

| Source | Triggers `/log-system` when |
| --- | --- |
| `/upwork-job` finishes | You decide to bid (status: bidding) or land the gig (status: confirmed) |
| `/client-call` finishes | Engagement is confirmed (status: confirmed or in-progress) |
| `/novel-idea` finishes | Verdict was BUILD or PILOT (status: idea or in-progress) |
| Perfect Path Phase 8 | Delivery is done (status: delivered) → fill post-delivery sections |

`/log-system` auto-detects the source directory and pre-fills the entry; you confirm + add the three high-value answers (one-liner, what's interesting technically, what makes it a good business).
