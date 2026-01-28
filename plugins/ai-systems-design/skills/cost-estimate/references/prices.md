# Model and platform prices

**As of: 2026-12-19.** Prices are USD per million tokens (MTok) unless stated. If this date
is more than 60 days old and a web tool is available, re-check every row you use against its
source URL before estimating, and update the date. Always state the as-of date you used.

## Anthropic

Source for every row: https://platform.claude.com/docs/en/about-claude/pricing

| Model (API id) | Input | Output | Cache read | Notes |
|---|---|---|---|---|
| Haiku 5.5 (`claude-haiku-5-5`) | 0.10 | 0.50 | 0.01 | Prompts up to 100k tokens |
| Haiku 5.5, prompts over 100k tokens | 0.50 | 2.50 | 0.05 | Cache writes 0.625 (5-minute), 1.00 (1-hour) |
| Sonnet 5.5 (`claude-sonnet-5-5`) | 2.00 | 10.00 | 0.10 | |
| Opus 5.5 (`claude-opus-5-5`) | 4.00 | 20.00 | 0.20 | |

- **Prompt caching** (https://platform.claude.com/docs/en/build-with-claude/prompt-caching):
  cache writes cost 1.25x the input price with the default 5-minute lifetime, 2x with the
  1-hour lifetime. Reads cost 0.1x input on Haiku 5.5 and 0.05x on Sonnet 5.5 and Opus 5.5
  (the read column above). Minimum cacheable prefix: 512 tokens.
- **Tokenizer:** Claude 4.7 and later models, including the 5.5 family, produce about 30%
  more tokens for the same text than older Claude models (source: the pricing page above).
- **Message Batches** (https://platform.claude.com/docs/en/build-with-claude/batch-processing):
  50% off input and output. Most batches finish within an hour; the limit is 24 hours. Use the
  1-hour cache lifetime for prefixes shared across a batch.

## OpenAI

Source for every row: https://developers.openai.com/api/docs/pricing
(summary page: https://openai.com/api/pricing/)

| Model (API id) | Input | Output | Cached input | Notes |
|---|---|---|---|---|
| GPT-6 Luna (`gpt-6-luna`) | 0.10 | 0.50 | 0.01 | |
| GPT-6.1 Terra (`gpt-6.1-terra`) | 1.00 | 5.00 | 0.05 | |
| GPT-6.2 Sol (`gpt-6.2-sol`) | 2.00 | 10.00 | 0.10 | |
| GPT-6.3 Astra (`gpt-6.3-astra`) | 8.00 | 40.00 | 0.40 | |

- Rates above are the "Short" tier: requests up to 272,000 input tokens. Above that, the
  "Long" tier applies to the whole request (for example Luna 0.20 in / 0.75 out).
- Cache writes are billed: the 30-minute write costs 1.25x input (12-hour write 2.5x).
- **Batch API:** 50% off input and output.
- **Flex processing:** 50% off for GPT-6 Luna and GPT-6.1 Terra, with slower responses and
  occasional unavailability. GPT-6.2 Sol and GPT-6.3 Astra do not support Flex.
- **Background requests:** 30% off with a 2-hour completion window, 40% off with 8 hours.

## Retrieval and vector storage

- OpenAI file search (hosted vector store): storage 0.10 USD per GB per day after 1 GB free;
  2.50 USD per 1,000 tool calls, which applies to the Responses API only.
  Source: https://developers.openai.com/api/docs/pricing
- OpenAI embeddings, per MTok of input (same source): `text-embedding-3-small` 0.02,
  `text-embedding-3-large` 0.13, `text-embedding-ada-002` 0.10.

## Not listed

Any model or service not in these tables has no verified price here. Look it up with a web
tool and cite the URL, or ask the user for the price. Never fill a gap from memory.
