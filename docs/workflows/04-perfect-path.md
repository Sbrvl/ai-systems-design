# Workflow 4 — The Perfect Path (1–3 sessions)

## Purpose

You have a confirmed engagement: a real lead, a real budget, a real timeline. This workflow ships the full deliverable — Miro board + McKinsey-grade PDF report + 3-length pitch — and closes the loop by writing learnings into `docs/solutions/` so the next engagement starts faster.

## Trigger

Manual. You run each phase explicitly. Not auto-triggered like the 3 fast pipelines.

## Skill sequence (8 phases)

### Phase 0 — Setup (5 min, once per engagement)

| Step | Skill | Output |
| --- | --- | --- |
| Strategy doc | `/ce-strategy` | `STRATEGY.md` — target problem, approach, success metrics |
| Marketing context | `/product-marketing` | `.agents/product-marketing.md` — ICP, positioning (every Corey-Haines skill auto-reads this) |
| Check prior learnings | (read `docs/solutions/`) | Grounding for the rest of the engagement |

### Phase 1 — Understand (branches by starting point, then converges)

**Branch A — From a project brief / scope of work:**

| Step | Skill | Output |
| --- | --- | --- |
| Spec the brief | `/spec` | 5-phase executable spec |
| Surface assumptions | `/thinking-socratic` | Hidden assumptions in the brief |

**Branch B — From a company description:**

| Step | Skill | Output |
| --- | --- | --- |
| Profile competitors | `/competitor-profiling` | Competitive landscape |
| Extract customer pain | `/customer-research` | Pain language |
| Pull public signals | `/firecrawl` | G2 reviews, forum mentions |

**Branch C — From a client conversation transcript:**

| Step | Skill | Output |
| --- | --- | --- |
| Save transcript | (manual) | `transcripts/<lead>-<date>.md` |
| Extract assumptions | `/thinking-socratic` | What was assumed, vague, or contradicted |
| List objections | `/objection-destroyer` | Verbatim objections raised |

**All branches converge here:**

| Step | Skill | Output |
| --- | --- | --- |
| Find systemic root | `/thinking-five-whys-plus` | Real cause vs symptoms |
| Reframe to job | `/thinking-jobs-to-be-done` | The progress they're hiring you for |
| Strip conventions | `/thinking-first-principles` | What's actually true vs "always done this way" |

### Phase 2 — Explore the solution space

| Step | Skill | Output |
| --- | --- | --- |
| Big-picture ideas | `/ce-ideate` | Candidate approaches |
| Refine requirements | `/ce-brainstorm` | Right-sized requirements doc |
| Failure paths | `/thinking-pre-mortem` | What would kill this plan |
| Downstream effects | `/thinking-second-order` | "and then what?" |
| Pick intervention | `/thinking-leverage-points` | Highest-leverage point |
| One-way vs two-way | `/thinking-reversibility` | Which decisions are irreversible |

### Phase 3 — Board stress-test, Round 1 ⚡

| Step | Skill | Output |
| --- | --- | --- |
| Stress-test approach | `/ask-the-board` | `BOARDROOM-R1.md` — verdict on the leading approach |

**Kill conditions from any advisor that survive Round 2 are non-negotiable.** Honor them, or pick a different approach and re-board.

### Phase 4 — Design the system

| Step | Skill | Output |
| --- | --- | --- |
| Implementation plan | `/ce-plan` | Detailed plan with task tracking |
| Architecture on Miro | `/miro-diagram` | System diagram on the board |
| Decision rationale | `/miro-doc` | "Why this, not that" doc on the board |
| Component matrix | `/miro-table` | Each piece, owner, dependency |
| Buffer sizing | `/thinking-margin-of-safety` | Capacity / latency / error rate buffers |
| Cost / time order-of-magnitude | `/thinking-fermi-estimation` | ROI estimates |
| Cross-component effects | `/thinking-systems` | Emergent behavior check |

### Phase 5 — Frame the business case

| Step | Skill | Output |
| --- | --- | --- |
| Grand Slam Offer | `/hormozi-offer` | `OFFER.md` |
| Value-anchored pricing | `/pricing-strategy` | Pricing range + tiers + justification narrative |
| Raise perceived value | `/value-perception` + `/bonus-stack` | Without raising cost |
| Map objections to proof | `/objection-destroyer` | `OBJECTIONS.md` |
| Pick delivery mode | `/dfy-dwy-diy` | Done-For-You / With-You / It-Yourself |
| Pitch variations | `/hormozi-pitch` | Short / medium / long versions |
| Optional landing page | `/landing-page-copy` | Deal-room asset |

### Phase 6 — Board stress-test, Round 2 ⚡

| Step | Skill | Output |
| --- | --- | --- |
| Stress-test full proposal | `/ask-the-board` | `BOARDROOM-R2.md` — verdict on system + pricing + offer + pitch |

If the board's tally splits on Round 2, iterate the weakest part and re-board.

### Phase 7 — Package the deliverable

| Step | Skill | Output |
| --- | --- | --- |
| Boardroom-grade charts | `/mckinsey-visualization` | Cover + 11 chart types (waterfall, before/after, market share, gap, etc.) |
| Assemble | (manual) | Single markdown |
| Render to PDF | `/make-pdf` | Boardroom-quality PDF |
| Mirror to Miro | `/miro-doc` + `/miro-table` | Lead sees one source of truth |

### Phase 8 — Close the compound loop ⚡

This is the phase most consulting workflows skip — and the reason every project starts from scratch. Do not skip it.

| Step | Skill | Output |
| --- | --- | --- |
| Document learnings | `/ce-compound` | `docs/solutions/<topic>.md` — patterns that worked, dead ends, advisor flips |
| Capture project specifics | `/learn` | Project-specific learnings |
| Vault log | (manual) | Append to `~/vault/logs/ai-systems-design/<date>.md` |

**The next engagement's Phase 0 reads `docs/solutions/`. Your private playbook grows with every project.**

## Output

A confirmed engagement produces all of:

- `STRATEGY.md` + `.agents/product-marketing.md`
- Miro board (architecture diagram + decision doc + component table)
- `BOARDROOM-R1.md` and `BOARDROOM-R2.md`
- Pitch in 3 lengths
- `OBJECTIONS.md`
- McKinsey-grade PDF report
- Learning doc in `docs/solutions/`
- Session log in `~/vault/logs/ai-systems-design/<date>.md`

## When to escalate from a fast pipeline to the Perfect Path

| Coming from | Escalate when |
| --- | --- |
| `/upwork-job` | Client replied + accepted call → run `/client-call`, then if they sign, start Perfect Path at Phase 0 |
| `/client-call` | Engagement confirmed (deposit / contract / verbal commitment) → start Perfect Path at Phase 0, using `CALL_ANALYSIS.md` as Phase 1 Branch C input |
| `/novel-idea` | Verdict = BUILD → start Perfect Path at Phase 0, using `IDEA.md` + `ARCHITECTURE.md` as Phase 1 Branch A input |
