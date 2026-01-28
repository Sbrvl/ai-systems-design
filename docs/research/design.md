> Raw research notes, written before the decisions. Where they mention four pipelines,
> ~100 skills or Pagefind, [decisions.md](../decisions.md) supersedes them.

# Design research: references for the AI-systems-design skills catalogue

Date: 2026-12-19. Method: Firecrawl CLI v1.19.6 `scrape -f branding,markdown,rawHtml` on each reference, then the public CSS files those pages link were fetched and mined for custom properties, transition durations, easings, line-heights, radii and max-widths. Numbers below are measured from those files unless marked *(observed)* (read from page content) or *(proposal)*.

Caveats on sources:
- docs.stripe.com served an hCaptcha interstitial to the scraper on the markdown pass; the branding pass and the CSS bundles (sail.*.css, docs.*.css) were still retrieved, so tokens are real but page-content observations are thin.
- muji.com/us/ returned a 404 page; muji.us (the US Shopify store) was used instead. It is a retail theme with promo banners, so it shows Muji's palette and type scale but not the calm of the Japanese catalogue. Treat Muji as a *principle* reference more than a token source.
- No proprietary fonts or assets are reused below; every font named for adoption is OFL/free.

---

## 1. Stripe Docs — docs layout, nav, code blocks
Sources: https://docs.stripe.com , https://docs.stripe.com/payments/accept-a-payment , CSS https://b.stripecdn.com/docs-statics-srv/assets/sail.205757ec34a2cc4626b9.css and docs.c102c7cadbc887ae18f6.css

- **Fonts**: system stack `-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Ubuntu, sans-serif` (`--sail-font-system`); mono `"Menlo","Consolas",monospace`. Separate CJK stacks per locale (`--sail-font-ja-JP`, `--sail-font-zh-Hans`). Lesson: a system stack loads instantly; only spend a webfont where it buys character.
- **Type scale** (`--sail-font-size-*`): 11, 12, 13, 14, 15, 16, 20, 24, 28, 32 px. Body is 14px in docs chrome, 16px in prose; h1 32px, h2 21px (branding). Line-heights are fixed px pairs: 20px ×20 uses, 24px, 26px, 19px — i.e. 14/20, 16/24, 16/26.
- **Colour**: primary/link #5469D4, text #414552, secondary #697386, border ring rgb(212,222,233) used as `0 0 0 1px` shadow instead of a border (branding). Semantic text tokens all alias a gray-500/700/900 ramp (`--sail-color-text` → gray-700, hover/emphasized → gray-900, disabled → gray-300).
- **Radii**: `--sail-radius: 6px`; 4px is the most used literal (×37), 12px for cards, 50% for avatars.
- **Motion**: `.2s` ×25, then 150/250/300ms; `ease-in-out` ×44 dominates. A few spring-ish curves: `cubic-bezier(0.18, 1.25, 0.4, 1)` (overshoot) and `cubic-bezier(0, 1, 0.4, 1)`. `prefers-reduced-motion` handled.
- **Search**: header shows "Search" with a `<kbd>/</kbd>` hint and an "Ask AI" button side by side (markdown + rawHtml). Keyboard: `/` focuses search.
- **Nav**: top product tabs (Get started, Payments, Revenue, Risk, Data, …, Developer resources) + left sidebar tree per product + breadcrumb "Overview › Accept a payment" (markdown of accept-a-payment). Code blocks have floating actions (copy, language) hidden under 800px (`.CodeBlock-floating-actions{display:none}` in a `max-width:800px` media query). Prose max-width rules of 700px appear ×3.
- **Dark mode**: class-based `.dark` (no `prefers-color-scheme` media query in these bundles) — user toggle wins over OS.

## 2. Pentagram — typography, editorial grid, type scale
Sources: https://www.pentagram.com , https://www.pentagram.com/work , CSS https://www.pentagram.com/build/main/assets/index-VriWBFX-.css

- **Fonts**: proprietary "Plain" (`--plain`) with `Arial, sans-serif` fallback; secondary stack `NeueHaas, Helvetica Neue, Helvetica, Arial`. Free substitutes: **Inter Display**/**Inter** (Plain-like neutral grotesk) or **Hanken Grotesk**; for a Neue Haas feel, **Inter Tight**.
- **Type scale** (named tokens `--f-*`): display-1 3.625rem (58px) weight 375, lh 1.05, tracking −.02em, `font-feature-settings:"case" on`; heading-1 2.25rem lh 1.05 −.01em; heading-2 2rem lh 1.2 −.02em; heading-3 1.75rem lh 1.2; heading-4 1.5rem lh 1.2; heading-5 1rem lh 1.2. Body 18px (branding). Lesson: big headings with *tight* leading (1.05) and negative tracking; only weight 375–400, no bold.
- **Grid**: `--grid-columns: 6` mobile, 12px inner and outer gutters (`--inner-gutter`, `--outer-gutter`), container max widths `calc(1776px − 2×gutter)` / 1792px / 1728px — essentially full-bleed with thin gutters. Prose capped at 700–900px.
- **Colour**: near-black #222222 on #FFFFFF, nothing else (branding). Buttons and inputs square (radius 0).
- **Motion**: .3s ×38, .4s ×17, .25s ×15; signature easing `cubic-bezier(.59,.01,.28,1)` ×26 (slow-in, decisive out), then Material standard `cubic-bezier(.4,0,.2,1)` ×18.
- **Filtering** *(observed, /work)*: sector filters render as removable pills with a "Close" affordance (Arts & Culture, Civic & Public, Climate & Sustainability, Consumer Brands, Education, …) — a chip that names itself and can be dismissed. Search sits in the main nav.
- **Dark mode**: has both `prefers-color-scheme: dark` and `.dark`.

## 3. MUJI — restraint, palette, whitespace
Sources: https://www.muji.com/us/ (404), https://www.muji.us/ , CSS https://www.muji.us/cdn/shop/t/1040/assets/theme.css

- **Palette** (branding): primary/link **#7F0019** (Muji oxblood), secondary #F8ECDC (unbleached cream), accent #71343B, text #000000, body text `--color-body-text: #4d4d4d`, muted #808080, borders #d9d9d9. Lesson: one deep warm red on cream/off-white with soft greys — the accent is rare.
- **Fonts**: Roboto body, Roboto Condensed headings (both OFL on Google Fonts). The global site (muji.com) uses plain Helvetica/Arial (branding of muji.com).
- **Type scale** (`--font-size-*`, rem): body .875 (14px), body-medium .984, body-large 1.094, heading-5 .984, heading-4 1.3125 (21px), heading-3 1.575, heading-2 1.706, heading-1 1.8375 (29px), heading-large 2.23. Small, close steps (~1.07 ratio) — headings barely louder than body. Line-heights 1.5 (×22), 1.4, 1.3, 1.6. Letter-spacing +.01em on most text (×41).
- **Radii**: 3px (×23) or round; nothing in between.
- **Motion**: .15s/.2s/125ms, Material `cubic-bezier(.4,0,.2,1)` ×198 — quick and invisible.
- **Whitespace** *(principle)*: products on white tiles, no shadows; the store theme is busier than the brand. Take the palette and the "quiet hierarchy", not the promo chrome.

## 4. Airbnb — search bar, filter chips, result cards
Sources: https://www.airbnb.com , CSS https://a0.muscache.com/airbnb/static/packages/web/common/frontend/core-guest-spa/entrypoints/client.efeb415873.css

- **Search bar** *(observed)*: category tabs above (All, Homes, Hotels, Experiences, Services) each with an icon; a single pill split into labelled segments "Where / When — Add dates / Who — Add guests". Each segment is a field with a bold label and a muted placeholder; the active segment lifts onto a white raised pill while the others grey. Translate to the catalogue: segments = **Query / Pipeline / Category**.
- **Chips / carousels** *(observed)*: horizontally scrolling tag rows (Landmarks, Cultural tours, Food tours, …) with paging "1 of 2 pages". Cards show a badge ("Guest favorite"), title ("Condo in Florence"), price line, and rating "5.0".
- **Fonts**: Airbnb Cereal VF (proprietary) → free equivalent **Manrope** or **Plus Jakarta Sans** (rounded geometric grotesk). Fallback stack `-apple-system, BlinkMacSystemFont, Roboto, "Helvetica Neue", sans-serif`.
- **Type tokens** are named by size_lineheight: body 12/16, 14/18, 16/20, 18/24; titles 16/20, 18/24, 22/26, 26/30, 32/36. Lesson: line-height in px = size + 4 for UI text — dense and predictable.
- **Palette** (`--palette-*`): hof #222222 (text), foggy #6A6A6A (secondary), bobo #B0B0B0, deco #DDDDDD (borders), bebe #EBEBEB, faint #F7F7F7 (hover bg), rausch #FF385C (brand), product-rausch #E00B41, arches #C13515 (error), spruce #008A05 (success), ondo #E07912 (warning).
- **Radii**: 12px ×22, 8px ×21, 16px ×20, 24px, 32px (search pill), 50%. Cards 12–16px.
- **Shadows** (branding): md `0 0 0 1px rgba(0,0,0,.02), 0 2px 6px rgba(0,0,0,.04), 0 4px 8px rgba(0,0,0,.1)` — the search-pill lift.
- **Motion**: 0.2s/150ms/250ms; `cubic-bezier(0.4,0,0.2,1)` ×25, `cubic-bezier(0.1,0.9,0.4,1)` ×11 (fast-out). `prefers-reduced-motion` ×18 — the most careful of the set. `prefers-color-scheme: dark` present once.

## 5. Linear Method — writing tone, density
Sources: https://linear.app/method , https://linear.app/method/introduction , CSS https://static.linear.app/web/_next/static/css/*.css (129 files)

- **Tone** *(observed)*: short imperative headings ("Build for the creators", "Aim for clarity", "Decide and move on", "Say no to busy work"), each followed by 1–3 sentences. Numbered chapters (1.1, 2.1 … 3.6) in a TOC. A rule worth adopting verbatim as a style guideline: don't invent terms; call things what they are. Apply to skill pages: imperative title, one-sentence "when to use", then detail.
- **Fonts**: `"Inter Variable"` body with SF Pro/system fallback; headings in `"Tiempos Headline"` (proprietary serif) → free: **Newsreader** or **Source Serif 4** (Google Fonts). Mono `"Berkeley Mono"` (paid) → **JetBrains Mono** or **IBM Plex Mono**. Uses non-standard weights 510/590/680 on the variable axis.
- **Type scale**: text-micro .75rem/1.4; text-mini .8125rem/1.5; text-small .875rem/1.5 (21/14); text-regular .9375rem (15px)/1.6, −.011em; text-large 1.0625rem (17px)/1.6. Titles 1: 17px/1.4; 2: 20px/1.33; 3: 24px/1.33; 4: 32px/1.125; 5: 40px/1.1; 6: 48px/1; 7: 56px/1.1; 8: 64px/1.06; 9: 72px/1; tracking −.012em → −.022em as size grows.
- **Layout**: `--page-max-width: 1024px`, `--page-padding-inline: 24px`, `--page-padding-block: 64px`; article column 792px; grid goes to 4 columns ≥1024px, 16px column gap ≥768px.
- **Colour (dark-first)**: bg #08090a, panel #0f1011, levels #141516 / #191a1b, secondary bg #1c1c1f; borders #23252a / #34343a; text #f7f8f8 / #d0d6e0 / #8a8f98 / #62666d; brand indigo #5e6ad2, accent #7170ff. Light theme via `[data-theme=light]`: bg #fff, #f9f8f9, border #e9e8ea, text #282a30 / #3c4149 / #6f6e77.
- **Radii**: 4, 6, 8, 12, 16, 24, 32, 9999 (pill buttons), 50%.
- **Motion tokens**: `--speed-quickTransition: .1s`, `--speed-regularTransition: .25s`, `--speed-highlightFadeOut: .15s`, full Penner easing set e.g. `--ease-out-quart: cubic-bezier(.165,.84,.44,1)`, `--ease-out-expo: cubic-bezier(.19,1,.22,1)`. Respects `prefers-reduced-motion`.
- **Dark mode**: attribute-based `[data-theme]`, dark by default on marketing.

## 6. Apple — calm motion
Sources: https://www.apple.com , CSS https://www.apple.com/v/homepage/a/styles/main.built.css and globalheader.css

- **Motion**: 320ms ×62 is the house duration, then .24s, .32s, 400ms; easing `cubic-bezier(.4,0,.6,1)` ×122 (symmetric, gentle) and `cubic-bezier(.25,.1,.3,1)` ×13 for reveals. No bounce. Calm = one duration (~300ms), one symmetric curve, opacity + small translate only.
- **Type**: SF Pro Text / Display (proprietary) → free **Inter** (with `opsz` axis) is the standard substitute. Sizes 12, 14, 17 (body), 19, 21, 24, 28, 32, 40, 48px; line-heights are size-specific ratios (17/25 = 1.47, 12/16 = 1.333, 28/32 = 1.1428); tracking −.022em at 17px, +.012em at small sizes — optical tracking per step.
- **Layout**: content width 980px / 1068px (×47) with breakpoints at 1068 / 1441 / 734.
- **Colour** (branding): text #1D1D1F, link #0066CC, button #0071E3 (hover #0077ED, active #006EDB), light surface #F5F5F7, dark-section link #2997FF. Pill buttons radius 980px, padding 9px 16px. Focus ring `--sk-focus-color: #0071e3`.
- **Dark mode**: per-section `.theme-dark` class, not OS-driven.

## 7. Notion — structure
Sources: https://www.notion.com , CSS https://www.notion.com/_next/static/chunks/*.css

- **Fonts**: "NotionInter" (Inter fork) body; "Die Grotesk" headings; "Lyon Text" serif; "iA Writer Mono" mono (all proprietary except Inter). Free: **Inter**, **Newsreader**, **iA Writer**'s open sibling **IBM Plex Mono**.
- **Warm greys** (`--tatami-color-gray-*`): 100 #f9f9f8, 200 #f6f5f4, 300 #dfdcd9, 400 #a39e98, 500 #78736f, 600 #615d59, 700 #494744, 800 #31302e, 900 #191918. Text is alpha black (e.g. normal `#000000e5`, muted `#0000008a`) so it tints with the surface. Blue 500 #097fe8 / 600 #0075de for links.
- **Cards**: bg #F6F5F4, radius 16px, text #2C2C2B, shadow `0 .7px 1.46px rgba(0,0,0,.016), 0 3px 9px rgba(0,0,0,.03)` (branding). Pill buttons (black primary, #F6F5F4 secondary).
- **Type**: h1 80px, h2 40px, h3 32px, body 18px (branding); negative tracking −.125rem on display.
- **Layout**: max widths 1252 / 1344 / 960 / 940px; `text-wrap: balance` on hero titles.
- **Motion**: `ease-in-out` and `cubic-bezier(.76,0,.24,1)`, `cubic-bezier(.45,0,.55,1)`; reduced-motion ×6. Dark mode via `.dark` class.
- **Structure lesson**: everything is a block in a page in a tree; sidebar = tree, breadcrumb = path, page = title + properties + body. That maps directly to skill → properties (pipeline, category, inputs, outputs, eval score) → body.

---

## Cross-cutting patterns
| Concern | What the references converge on |
|---|---|
| Body size | 14–17px; prose 16–18px. Linear 15/1.6, Apple 17/1.47, Stripe 16/24. |
| Measure | prose 700–792px (Stripe 700, Linear 792), ≈ 65–75ch. |
| Heading leading | 1.0–1.2, with −.01 to −.022em tracking (Pentagram, Linear, Apple). |
| Spacing base | 4px everywhere (all seven branding results report baseUnit 4). |
| Radii | small (4–8) for controls, 12–16 for cards, pill for chips/search. |
| Motion | 100–150ms for hover, 200–320ms for panels; one standard curve (`.4,0,.2,1` or `.4,0,.6,1`). Everyone except Apple's homepage bundle ships `prefers-reduced-motion`. |
| Dark mode | Class/attribute toggle (`.dark`, `[data-theme]`) in 6 of 7; OS preference as default only. |
| Search | Always in the header; Stripe's `/` key hint; segmented pill (Airbnb). Cmd-K palette is the docs-site norm (not visible in scraped markup here; standard in Linear app and Algolia DocSearch). |

---

## Proposed design tokens *(proposal)*

Direction: **Muji calm + Pentagram type + Stripe docs mechanics.** Warm off-white paper, near-black ink, one vermilion accent used sparingly (links, focus, selected chip, sparkline end-point). Dark mode is warm charcoal, not blue-black.

Fonts (all OFL, self-host via Fontsource):
- Sans: **Inter Variable** (`@fontsource-variable/inter`) — Linear/Notion/Apple substitute; enable `"cv11","ss01"` and `opsz`.
- Display serif (hero and page titles only): **Newsreader Variable** (`@fontsource-variable/newsreader`) — Tiempos/Lyon substitute; gives the Pentagram editorial note.
- Mono: **JetBrains Mono Variable** (`@fontsource-variable/jetbrains-mono`) or IBM Plex Mono.

Contrast measured with the WCAG 2.x relative-luminance formula against the paper/surface colours below:

| Pair | Light | Dark |
|---|---|---|
| text on bg | 16.49 | 15.73 |
| text-muted on bg | 5.39 | 5.51 |
| accent on bg / surface | 6.41 / 6.69 | 6.75 / 6.21 |
| on-accent (button label) | white on accent 6.69 | #121211 on accent 6.75 |
| accent on chip-selected bg | 5.53 | 5.92 |
| muted on surface-sunken | 4.98 | — |
| success | 6.12 | 9.10 |
| warning | 5.68 | 9.62 |
| danger | 7.73 | 7.98 |

All text pairs pass AA (≥4.5); accent also passes AAA for large text. Border colours are decorative (≈1.25:1) — never rely on them alone; focus ring uses the accent (6.41:1, passes the 3:1 non-text rule).

```css
:root {
  /* type */
  --font-sans: "Inter Variable", Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  --font-serif: "Newsreader Variable", Newsreader, "Iowan Old Style", Georgia, "Times New Roman", serif;
  --font-mono: "JetBrains Mono Variable", "JetBrains Mono", ui-monospace, "SF Mono", Menlo, Consolas, monospace;

  /* scale: 1.2 minor third from 16px, rounded; line-height and tracking per step (Linear/Apple pattern) */
  --text-xs: 0.75rem;   --lh-xs: 1.4;   /* 12 meta, kbd */
  --text-sm: 0.875rem;  --lh-sm: 1.5;   /* 14 UI, chips, sidebar */
  --text-md: 1rem;      --lh-md: 1.6;   /* 16 body */
  --text-lg: 1.125rem;  --lh-lg: 1.55;  /* 18 lead paragraph */
  --text-xl: 1.375rem;  --lh-xl: 1.3;   /* 22 h3 */
  --text-2xl: 1.75rem;  --lh-2xl: 1.2;  /* 28 h2 */
  --text-3xl: 2.25rem;  --lh-3xl: 1.1;  /* 36 h1 / page title */
  --text-4xl: clamp(2.5rem, 5vw + 1rem, 3.75rem); --lh-4xl: 1.05; /* 40–60 hero, Pentagram display-1 */
  --tracking-tight: -0.022em; --tracking-snug: -0.012em; --tracking-normal: 0; --tracking-caps: 0.06em;
  --weight-regular: 400; --weight-medium: 510; --weight-semibold: 590;
  --measure: 68ch;               /* ≈ 720px at 16px; Stripe 700 / Linear 792 */

  /* space: 4px base */
  --space-0: 0; --space-1: 4px; --space-2: 8px; --space-3: 12px; --space-4: 16px; --space-5: 24px;
  --space-6: 32px; --space-7: 48px; --space-8: 64px; --space-9: 96px; --space-10: 128px;
  --page-max: 1200px; --page-gutter: clamp(16px, 4vw, 32px); --sidebar-w: 264px; --toc-w: 220px;

  /* radii */
  --radius-xs: 4px; --radius-sm: 6px; --radius-md: 10px; --radius-lg: 16px; --radius-pill: 9999px;

  /* motion (Apple calm + Linear tokens) */
  --dur-instant: 100ms; --dur-fast: 150ms; --dur-base: 240ms; --dur-slow: 320ms;
  --ease-standard: cubic-bezier(.4, 0, .2, 1);
  --ease-out: cubic-bezier(.165, .84, .44, 1);   /* out-quart */
  --ease-calm: cubic-bezier(.4, 0, .6, 1);       /* Apple */

  /* colour — light (warm paper) */
  --bg: #FBFAF7;            --surface: #FFFFFF;     --surface-sunken: #F3F1EC;
  --border: #E4E1DA;        --border-strong: #CFCBC2;
  --text: #1C1B19;          --text-muted: #6B6760;  --text-subtle: #8E8A82; /* subtle: non-essential only */
  --accent: #A8321B;        --accent-hover: #8F2A16; --on-accent: #FFFFFF;
  --accent-soft: #F7E6E0;   /* selected chip bg, highlight */
  --success: #2F6B3A; --warning: #8A5A00; --danger: #9B1C31;
  --focus-ring: 0 0 0 2px var(--bg), 0 0 0 4px var(--accent);
  --shadow-sm: 0 1px 2px rgba(28,27,25,.06);
  --shadow-md: 0 0 0 1px rgba(28,27,25,.04), 0 2px 6px rgba(28,27,25,.05), 0 8px 24px rgba(28,27,25,.08); /* Airbnb-style lift */
  color-scheme: light;
}

:root[data-theme="dark"] {
  --bg: #121211;            --surface: #1B1B19;     --surface-sunken: #0D0D0C;
  --border: #2A2926;        --border-strong: #3A3935;
  --text: #EDEBE6;          --text-muted: #8E8B84;  --text-subtle: #6E6B65;
  --accent: #EE7A57;        --accent-hover: #F28C6E; --on-accent: #121211;
  --accent-soft: #2A1C17;
  --success: #7BC58A; --warning: #E3B25A; --danger: #F28B9A;
  --shadow-sm: 0 1px 0 rgba(255,255,255,.03) inset;
  --shadow-md: 0 0 0 1px rgba(255,255,255,.06), 0 8px 24px rgba(0,0,0,.5);
  color-scheme: dark;
}
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { /* same values as [data-theme="dark"] */ } }
@media (prefers-reduced-motion: reduce) { :root { --dur-fast: 0ms; --dur-base: 0ms; --dur-slow: 0ms; } }
```

Notes: dark mode follows the OS by default and a header toggle writes `data-theme` to `<html>` (and localStorage) before first paint, like Stripe/Linear/Notion. Accent vs danger: vermilion accent and crimson danger are close in hue, so danger states always carry an icon and a word ("Failed"), never colour alone.

---

## Component notes *(proposal)*

### Landing hero
- Pentagram scale: `--text-4xl` Newsreader, weight 400, `--lh-4xl`, `--tracking-tight`, `text-wrap: balance` (Notion). One-line subhead in Inter `--text-lg`, `--text-muted`, max 52ch.
- Directly under it, the catalogue search (below) at full width — the hero *is* the search, as on Airbnb and Stripe Docs. Under that, four pipeline cards (Upwork bid, Client call, Novel idea, Perfect Path) in a 4-col grid (Linear goes 4-col ≥1024px), each a sunken surface, `--radius-lg`, number + imperative title + one sentence (Linear Method tone).
- A quiet count line: "~100 skills · 4 pipelines · last eval run <date>". No gradients, no illustration; whitespace `--space-9` above, `--space-8` below.
- Motion: on load, nothing animates except a 240ms `--ease-calm` fade-up (8px) of the card row. Respect reduced motion.

### Catalogue search with filter chips
- Header search field shows a `⌘K` / `Ctrl K` hint and accepts `/` (Stripe). Both open a command palette dialog (`role="dialog"`, focus trap, Esc closes, ↑/↓ moves, Enter opens, results grouped "Skills / Pipelines / Pages").
- On the catalogue page, Airbnb-style segmented pill: **Search** (free text) | **Pipeline** (select) | **Category** (select); `--radius-pill`, `--shadow-md` on the active segment only, 56px tall desktop / 48px mobile.
- Chip row beneath: toggle chips for category and pipeline (`aria-pressed`), horizontal scroll with fade edges on mobile, wrap on desktop. Selected = `--accent-soft` bg + `--accent` text + check icon; selected chips also appear as removable pills with "×" (Pentagram /work pattern) and a "Clear all".
- Filtering is instant client-side (static JSON index; MiniSearch or Pagefind), results count announced via `aria-live="polite"`. Filter state in the URL query (`?q=&pipeline=&cat=`) so views are shareable and back-button works.
- Result cards (Airbnb card anatomy): badge row (pipeline, category), title (imperative, `--text-md` semibold), one-line description clamped to 2 lines, footer with eval score + mini sparkline + "updated" date. 12–16px radius, border not shadow at rest, `--shadow-md` + 2px lift on hover over `--dur-fast`.

### Skill page
- Three-column docs layout (Stripe): left sidebar tree (`--sidebar-w`, sticky), article (`--measure`), right "On this page" TOC (`--toc-w`, hidden < 1200px). Breadcrumb: Catalogue › Category › Skill.
- Header block, Notion-style properties table: Pipelines, Category, Trigger phrases, Inputs, Outputs, Eval score (with sparkline), Last updated, Source file path (mono, copy button).
- Body order (Linear tone): "When to use" (one sentence), "When not to use", "How it works" (steps), "Example" (code/prompt block), "Related skills".
- Code blocks: `--surface-sunken`, `--radius-md`, mono 13–14px / 1.6, copy button top-right always visible on touch, visible on hover/focus otherwise (Stripe hides floating actions < 800px; we keep copy and drop the language label instead). Line wrap off, horizontal scroll with visible scrollbar.
- Anchor links on every h2/h3 (Linear shows a hash on hover).

### Pipeline page with diagram
- Title + one-paragraph purpose, then a horizontal stepper diagram of beats (vertical under 768px). Render as inline SVG or HTML/CSS flex, not canvas, so text is selectable and screen-readable; also provide an ordered list fallback (`<ol>`) that is the source of truth.
- Each beat node: number, beat name, the skill(s) it invokes as links; connectors 1px `--border-strong`; the current/hovered beat gets the accent outline. Clicking a node scrolls to that beat's section below (one section per beat, same anatomy as a skill page summary).
- Optional "gateway" skills (Firecrawl, thinking-*) shown as dashed-border nodes branching off the main line, with their invoke condition in a tooltip and in text.
- No auto-playing animation; on scroll, the active beat in the diagram tracks the section in view (IntersectionObserver), 150ms colour change only.

### Eval score trend sparkline
- Inline SVG, 80×20 in cards, 160×32 in the skill header. Single 1.5px polyline in `--text-muted`, last point a 3px dot in `--accent`; no axes, no gridlines. Optional faint band for the pass threshold (`--surface-sunken`).
- Always pair with the number: "0.87 ▲0.04" (direction arrow + delta in `--success`/`--danger` *and* a sign, never colour alone). `role="img"` with `aria-label="Eval score 0.87, up 0.04 over last 8 runs"` and a `<title>`.
- Fewer than 2 data points: render the number only with "1 run" — don't draw a flat line. Use the dataviz skill's palette validator before shipping colours.

### Empty, loading, error states
- **Empty (no results)**: plain sentence in `--text-muted` — "No skills match "xyz" with Pipeline: Client call." — then the active filters as removable chips and a "Clear filters" button; suggest the 3 nearest skills by fuzzy match. No illustration (Muji restraint).
- **Empty (no eval data)**: "Not evaluated yet" + link to how evals run.
- **Loading**: static site means little loading; for the search index fetch, show skeleton cards matching the real card geometry in `--surface-sunken` with a 1.2s opacity pulse (0.6→1), disabled under reduced motion. Delay skeletons 200ms to avoid flash.
- **Error**: inline banner, `--surface` with a 3px left border in `--danger`, icon + plain cause + one action ("Search index failed to load. Reload" / "Browse all skills" fallback list rendered statically at build time so the page never depends on JS to be useful).
- **404**: Muji's own 404 is a good tone model — apologetic, one sentence, links out. Ours: "That skill moved or doesn't exist." + search field + top 5 skills.

---

## Sources
- https://docs.stripe.com — branding, nav, kbd `/` hint
- https://docs.stripe.com/payments/accept-a-payment — nav, breadcrumb
- https://b.stripecdn.com/docs-statics-srv/assets/sail.205757ec34a2cc4626b9.css , https://b.stripecdn.com/docs-statics-srv/assets/docs.c102c7cadbc887ae18f6.css
- https://www.pentagram.com , https://www.pentagram.com/work , https://www.pentagram.com/build/main/assets/index-VriWBFX-.css
- https://www.muji.com/us/ (404), https://www.muji.com/ (branding), https://www.muji.us/ , https://www.muji.us/cdn/shop/t/1040/assets/theme.css
- https://www.airbnb.com , https://a0.muscache.com/airbnb/static/packages/web/common/frontend/core-guest-spa/entrypoints/client.efeb415873.css
- https://linear.app/method , https://linear.app/method/introduction , https://static.linear.app/web/_next/static/css/ (bundle set)
- https://www.apple.com , https://www.apple.com/v/homepage/a/styles/main.built.css , https://www.apple.com/api-www/global-elements/global-header/v1/assets/globalheader.css
- https://www.notion.com , https://www.notion.com/_next/static/chunks/ (bundle set)
- Free fonts: https://fontsource.org/fonts/inter , https://fontsource.org/fonts/newsreader , https://fontsource.org/fonts/jetbrains-mono
