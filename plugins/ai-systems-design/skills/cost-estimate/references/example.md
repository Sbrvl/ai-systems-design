# Worked example: dental clinic inbox triage

Fictional client: **Bramblewick Dental**, a group of twelve clinics. Any resemblance to a real
company is accidental. Prices from prices.md as of 2026-12-19.

## The system

Every patient email is classified (booking, billing, clinical question, complaint) and a
reply is drafted for staff to approve. Simple emails use Haiku 5.5. Complaints and clinical
questions escalate to Sonnet 5.5 with the full thread. Staff want drafts within 15 minutes,
so batch mode is not used.

## Coaching exchange

The consultant guessed "about 300 USD a month, mostly API". The estimate below puts API spend
at under 50 USD expected; maintenance dominates.

## Monthly running cost: Bramblewick inbox triage

Prices as of 2026-12-19 (from the table). Estimate, not a quote.

| Line | Low | Expected | High |
|---|---|---|---|
| Haiku 5.5 triage and drafts | 5.40 | 8.64 | 12.97 |
| Sonnet 5.5 escalations | 12.60 | 40.32 | 120.96 |
| Infrastructure (assumed: small container, logs) | 10.00 | 20.00 | 40.00 |
| Platform fees (helpdesk already paid by client) | 0.00 | 0.00 | 0.00 |
| Maintenance (2 / 4 / 8 h at 100 USD/h) | 200.00 | 400.00 | 800.00 |
| **Total** | **230 USD** | **470 USD** | **970 USD** |

### Assumptions

- Volume: 500 / 800 / 1,200 emails a day, 30 days a month.
- Token counts measured on 20 sample emails with Haiku 5.5's token counter, not converted
  from word counts.
- Haiku per email: 2,000-token cached prefix (system prompt and clinic policies), 1,000
  uncached input tokens, 400 output tokens. Cache hit rate 90%, 5-minute cache lifetime.
- Escalation share to Sonnet: 5% / 10% / 20%. Each escalation: 4,000 input tokens (no
  caching), 800 output tokens.
- Retries: 5% allowance on both model lines (x 1.05).
- Maintenance rate 100 USD per hour, agreed with the client.

### Arithmetic for the expected case

- Haiku, 24,000 emails: uncached input 24 MTok x 0.10 = 2.40; cache reads 43.2 MTok x 0.01 =
  0.432; cache writes 4.8 MTok x 0.125 = 0.60; output 9.6 MTok x 0.50 = 4.80. Subtotal 8.232;
  with retries x 1.05 = 8.64.
- Sonnet, 2,400 escalations: input 9.6 MTok x 2.00 = 19.20; output 1.92 MTok x 10.00 = 19.20.
  Subtotal 38.40; with retries x 1.05 = 40.32.

### Biggest cost lever

Maintenance hours, at 85% of the expected total. A weekly 15-minute review of flagged drafts
instead of ad hoc debugging keeps it near the low case. Within the API bill, the escalation
share drives 82% of model spend: each extra 5 points of escalation adds about 20 USD a month.

### Proposal sentence

"We estimate running costs of about 470 USD a month (range 230 to 970 USD), most of it
monitoring and upkeep; model usage is expected to stay under 50 USD a month at current
volumes."
