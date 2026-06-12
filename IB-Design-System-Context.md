# IB Assessment Mastery Suite — Design System Context

> **Purpose:** Style and UI context for agents building a central English Language Arts course guide. The course guide does **not** need to be a pixel-perfect clone of these tools, but it **should feel like the same family**: typography, color logic, spacing, component patterns, and editorial tone in the chrome.
>
> **Canonical CSS sources:** `assets/ib-hub.css` (suite hub), `assets/ib-suite-tool.css` (shared tools), per-guide sheets in `{Guide}/assets/ib-*.css` (section pages + dashboards).

---

## 1. Design Philosophy

### What this aesthetic is

A **refined academic product** — not a generic LMS, not a startup SaaS dashboard, not a blog theme. The suite reads as:

- **Literate but contemporary** — warm stone ink on parchment-ground backgrounds; sans-serif throughout (no body serif in current CSS).
- **Structured, not decorative** — ink navy (`--slate`) carries navigation and headers; color accent is **per assessment**, used sparingly.
- **Tactile paper quality** — dot-grid backgrounds, subtle film grain overlay, soft inset card highlights, gentle lift on hover.
- **Editorial hierarchy** — small caps labels, oversized section numbers, drop caps on hero/lede copy, gradient “suite ribbon” as brand thread.

### What to preserve in a course guide

| Keep | Adapt freely |
|------|----------------|
| Font stack (Satoshi + Geist + JetBrains Mono) | Hero video backgrounds |
| Ink navy structure + warm neutrals | Exact dashboard grid (sections + sidebar) |
| Per-module accent color (or one course accent) | All 53 section-card patterns |
| Label typography (uppercase, tracked) | Interactive tools / localStorage widgets |
| Card borders, radii, shadows | Oral-specific coral if course isn’t oral-focused |
| `verb-table` / criteria-grid patterns | Suite rainbow gradient (optional on course hub) |
| Accessible focus states, reduced motion | Scroll-reveal animations |

### Anti-patterns (do not introduce)

- Purple-on-white “AI slop” gradients, Inter/Roboto defaults, heavy glassmorphism
- Full-width saturated accent backgrounds
- Body text below 15px or above 18px for long reading
- Technique-bingo color coding without textual claims
- Generic icon sets that don’t match the 1.5px stroke SVG style

---

## 2. Typography

### Font stack (current canonical)

All guide CSS files converge on this stack. **Use these** even if some HTML `<link>` tags still reference older serif families.

```css
@import url('https://api.fontshare.com/v2/css?f[]=satoshi@300,400,500,700,900&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Geist:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

:root {
  --font-display: 'Satoshi', system-ui, -apple-system, sans-serif;
  --font-body:    'Geist', system-ui, -apple-system, sans-serif;
  --font-mono:    'JetBrains Mono', ui-monospace, monospace;
}
```

| Role | Family | Typical use |
|------|--------|-------------|
| **Display** | Satoshi | Page titles, hero headlines, card numbers, table label columns, stat figures |
| **Body** | Geist | Paragraphs, UI controls, descriptions, nav items |
| **Mono** | JetBrains Mono | Line numbers, timestamps, code-like anchors, word-count targets |

### Weight conventions

- Body copy: **400** default; **300** for secondary/descriptive text inside cards and callouts
- Emphasis in prose: **600** on `<strong>`, color shifts to `--ink`
- Section labels: **700**, uppercase
- Hero main title: **400** (light display — not bold-heavy)

### Type scale (reading pages)

| Element | Size | Notes |
|---------|------|-------|
| `.body-copy` | **17px** / 1.78 | Primary long-form reading |
| `.page-subtitle` | 14–15px, *italic* | Deck under page title |
| `.page-title` | `clamp(26px, 4vw, 32px)` | Section page H1 |
| `.hero-title-main` | `clamp(2.35rem, 5.5vw, 3.35rem)` | Dashboard hero |
| `.hero-title-tagline` | `clamp(1.15rem, 2.5vw, 1.45rem)` | Italic subline |
| `.section-label` | **11px**, letter-spacing **0.16em**, uppercase | In-content section breaks |
| `.col-heading` | **10px**, letter-spacing **0.2em**, uppercase | Sidebar/dashboard group labels |
| `.page-breadcrumb` | **11px**, letter-spacing **0.12em**, uppercase | `Section 01 · Title` |
| `.criterion-text` | 15px / 1.65 | Rubric cells |
| `.callout p` | 15px / 1.7 | Callout body |
| `.card-desc` | 12.5px | Dashboard section cards |
| `.tool-desc` | 11.5px | Tool sidebar cards |

### Editorial details

- **Drop caps** on `.hero-dek::first-letter` and `.section-lede::first-letter` (Section 1 pages): Satoshi, ~3em, accent color. Use sparingly — one per major opener, not every paragraph.
- **Italic taglines** signal subtitle/dek (page subtitle, hero tagline, first column of `verb-table`).
- **Letter-spacing** increases as size decreases (small caps pattern).
- **Line length:** subtitles capped ~56ch; hub section leads ~58ch; hero dek ~42ch.

---

## 3. Color System

### Structure palette (shared across all guides)

Warm stone ink on cool navy structure:

```css
--slate:       #1C2430;   /* Top bar, table headers, dark panels */
--slate-mid:   #2E3D4F;
--slate-light: #5C6B7A;   /* Muted labels */
--slate-pale:  #EAE5DC;
--slate-ghost: #F7F4EF;   /* Page background base */

--ink:         #1C1917;   /* Primary text */
--ink-soft:    #3D3835;   /* Body text */
--ink-muted:   #5C5651;   /* Secondary */
--rule:        #E3DDD6;   /* Borders */
--white:       #FFFFFE;   /* Cards (warm white) */
```

### Assessment accents (suite-wide)

Each HL component has a dedicated accent. On **hub** and **multi-guide** views, all appear in `--suite-gradient`. On **single-guide** pages, only that guide’s accent is active via `--burg*` tokens.

| Token | Guide | Hex | Name |
|-------|-------|-----|------|
| `--p1` / `--burg` | Paper 1 | `#4A6B63` | Verdigris |
| `--p2` / `--burg` | Paper 2 | `#9A7B52` | Manuscript bronze |
| `--oral` / `--burg` | Individual Oral | `#C45C4A` | Spoken coral |
| `--essay` / `--burg` | HL Essay | `#7A5480` | Essay plum |
| `--ee` / `--burg` | EE Foundation | `#A82020` | Diploma crimson |

Each accent has a full scale in CSS:

```text
--{accent}        /* primary */
--{accent}-mid
--{accent}-light
--{accent}-pale   /* tinted backgrounds */
--{accent}-border
--{accent}-rgb    /* for rgb(var(--x-rgb) / 0.1) alpha syntax */
```

**Implementation note:** Guide CSS aliases the active accent to `--burg`, `--burg-mid`, `--burg-pale`, etc., so **the same component class names work in every guide** — only `:root` changes. When building a course guide, either:

1. Pick **one course accent** and map it to `--burg*`, or  
2. Define a **course palette** and use structure colors + one primary accent for CTAs.

### Suite gradient (brand ribbon)

```css
--suite-gradient: linear-gradient(
  90deg,
  rgb(var(--p1-rgb) / 0.95) 0%,
  rgb(var(--p2-rgb) / 0.95) 25%,
  rgb(var(--oral-rgb) / 0.95) 50%,
  rgb(var(--essay-rgb) / 0.95) 75%,
  rgb(var(--ee-rgb) / 0.95) 100%
);
```

Used for: top-bar bottom edge (3px), hero top rule, page-header top bar, guide-card EE variant, hero-panel frame on hub.

### Semantic colors

| Use | Colors |
|-----|--------|
| **Criterion B highlight** | Accent pale gradient + left border accent |
| **Bad example** | `#FDF2F2` bg, `#E5A0A0` border, `#7A3333` text |
| **Good example** | `--burg-pale` bg, `--burg-border` border, accent text |
| **Success badge** | `--success-bg` `#EDF3EF`, text `#3D5C4A` |

---

## 4. Layout & Page Types

### Page archetypes

| Body class | Purpose | Key layout |
|------------|---------|------------|
| `page-hub` | Suite index | Hero + guide card grid + method steps |
| `page-dashboard` | Guide index (`Paper 1/index.html`) | Hero + `.layout` (sections \| sidebar) |
| `page-section` / `page-with-nav` | Long-form section | Fixed left nav (240px) + `.main` content |
| `page-suite-tool` | Shared tools (checklist, planners) | Top bar + `.suite-tool-main` |

### Max widths

| Context | Width |
|---------|-------|
| Hub main | `--max-w: 1080px` |
| Dashboard layout | `1180px` |
| Suite tools | `min(1120px, 100%)` |
| Nav column | `--nav-w: 240px` |

### Dashboard grid

```text
.layout = 2 columns: 1fr + 300px sidebar, gap 40px, padding 48px 60px
.section-list = vertical stack, gap 8px
.tools-list = vertical stack, gap 8px
```

### Section reading page

```text
[ Progress bar 3px top ]
[ Mobile bar 52px — optional ]
[ Nav 240px fixed | Main content + optional TOC column ]
```

### Spacing rhythm

- Section headers: `margin 56px 0 24px` (first flush to 0)
- Body copy blocks: `margin-bottom 28px`
- Between major components: 28–36px
- Card internal padding: 16–30px depending on tier

---

## 5. Component Patterns

### Top bar

- Height **56px**, background `--slate`, sticky on tools
- Wordmark: Satoshi 14px product name + 10px uppercase sub-label at 55% white
- **3px suite gradient** on bottom edge
- Sibling nav links: 11px uppercase, letter-spacing 0.06em, subtle border on hover
- SVG logo mark: 26px, stroke only, 1.5px, round caps

### Hero (dashboard)

- Dark gradient background + optional muted video (`object-position: 58% center`)
- Scrim: multi-stop linear gradient for text contrast
- 48px grid overlay with mask fade
- Left accent bar: 3px suite gradient on `.hero-copy`
- Right **hero-panel**: frosted glass, accent-tinted border, stats table inside
- **CTA button**: accent gradient, split text + arrow icon cell, lift on hover

### Page header (section pages)

- White card, rounded bottom only (`border-radius: 0 0 20px 20px`)
- Top **3px suite/accent gradient** rule
- **Watermark**: oversized Satoshi number/text at ~72–120px, `--slate-pale`, behind title
- Breadcrumb: `Section 01 · What Paper 1 Is Really Asking` — span in accent color

### Section header (in-content)

```html
<div class="section-header" id="criteria">
  <div class="section-pip"></div>      <!-- 4px × 20px accent gradient bar -->
  <div class="section-label">Criteria A–D</div>
  <div class="section-rule"></div>     <!-- fading horizontal rule -->
</div>
```

- Band background: subtle slate gradient bleed from left
- Pip uses `--burg-mid` → `--burg` gradient with soft glow

### Criteria grid

- 2-column grid, gap 12px
- White cards, left border 4px `--slate-mid`
- **Criterion B** variant (`.criterion.b`): accent pale gradient, accent left border, “Most marks lost here” flag with dot

### Callouts

| Variant | Use |
|---------|-----|
| Default (accent) | Tips tied to guide accent |
| `.callout.slate` | Neutral teacher notes, IB policy, cross-guide pointers |

- Left border **4px**, uppercase title 11px
- Bullet lists use middle-dot `·` prefix in accent color

### Tables (`verb-table`, `examples-table`, `score-table`)

- White card, `--rule` border, `--radius`, light shadow
- Header row: `--slate-mid` → `--slate` gradient, white uppercase 10px labels
- First column: Satoshi, italic, semibold — reads as “label”
- Body: Geist 300 weight, 15px, hover row `--slate-ghost`
- **Myth/reality** and **verb** tables are workhorse patterns — reuse for course guide comparisons

### Description vs. analysis (`examples-table` / `.bad-eg` / `.good-eg`)

- Side-by-side or stacked contrast
- Bad: rose tint, italic quote text
- Good: accent pale tint, italic quote text
- Labels: 11px uppercase “Description” / “Craft analysis”

### Dashboard section card

```html
<a class="section-card available" href="...">
  <div class="card-num">01</div>
  <div class="card-body">
    <div class="card-title">...</div>
    <div class="card-desc">...</div>
    <span class="card-time">~7 min read</span>
  </div>
</a>
```

- Large Satoshi number (~3rem), accent on hover
- Subtle radial hover spotlight via `--mx` / `--my` CSS vars
- Left 3px accent bar scales in on available cards
- Staggered `rise-in` animation per child index

### Tool card (sidebar)

- White card, icon box 36px, “Open →” appears on hover (pseudo-element)
- Icon SVG stroke transitions to accent on hover

### Dark section (sidebar footer)

- Full-width inset panel on dashboard: `--slate` gradient background
- White/light text, inverted `.col-heading`
- Contains numbered `.how-step` paths (“Where to begin”)

### Sequence / timeline (`.sequence--kit`)

- Dark slate panel, 2px accent gradient top rule
- Horizontal steps with index circles and italic “when” sublabels
- Used for “course → pre-exam → exam day” tool chains

### Term tips (`assets/ib-term-tips.css`)

- `[data-term]` spans: dotted underline in accent at 55% opacity
- Popover: white card, 13px, display font on title
- Import on section pages and tools that define pedagogical vocabulary

### Pills (`.pill-macro`, `.pill-micro`)

- Rounded 20px, 11px medium, dot prefix
- Macro = verdigris tint, Micro = bronze tint (in shared checklist)

---

## 6. Motion & Interaction

### Easing

```css
--ease:        0.2s ease;
--ease-spring: cubic-bezier(0.16, 1, 0.3, 1);
```

### Entrance animations

- `rise-in`: translateY(14–16px) + fade, 0.5–0.7s spring
- `.reveal` + IntersectionObserver on hub cards (threshold 0.08, staggered delay 70–90ms)
- Section cards on dashboard: nth-child animation-delay ladder

### Hover

- Cards: `translateY(-3px)` + deeper shadow + border accent shift
- Guide cards on hub: cursor-tracking radial highlight (`--mx`, `--my`)
- CTAs: `translateY(-1px)` + `--shadow-lift`

### Reading progress

- Fixed 3px top bar, accent gradient, width tied to scroll %

### Accessibility

```css
@media (prefers-reduced-motion: reduce) {
  /* collapse all animation/transition to 0.01ms */
  .hero--video .hero-video-wrap { display: none; }
}

:focus-visible {
  outline: 2px solid var(--slate-light);
  outline-offset: 2px;
}
```

---

## 7. Background & Atmosphere

### Page background (body)

Layered:

1. **Dot grid** — `radial-gradient` 1px circles, 28px spacing, slate or accent at ~6–11% opacity  
2. **Corner wash** — elliptical accent or slate gradient, top-right / bottom-left  
3. **Base** — `--slate-ghost`

### Film grain

`body::after` — fixed full-viewport SVG noise, `mix-blend-mode: multiply`, opacity ~0.20–0.28, `pointer-events: none`, `z-index: 10000`.

**Do not** animate grain or attach it to scrolling elements (performance guardrail noted in CSS comments).

### Hero video

- `autoplay muted playsinline preload="metadata"`
- Poster image fallback; hidden under `prefers-reduced-motion`

---

## 8. Iconography

- **Style:** Lucide-like stroke SVGs, no fill
- **Stroke:** 1.5–2px, `stroke-linecap: round`, `stroke-linejoin: round`
- **Size:** 26px brand mark, 14px CTA arrow, 20px tool icons
- **Color:** `currentColor` inheriting from parent

Book/page/mic/document icons are reused per guide in top-bar mark.

---

## 9. File Architecture (for agents extending the suite)

```text
assets/
  ib-hub.css              # Suite landing page
  ib-hub.js               # Reveal + card spotlight
  ib-suite-tool.css       # Shared standalone tools
  ib-suite-tool.js
  ib-term-tips.css        # Vocabulary popovers
  ib-term-tips.js

{Guide}/
  index.html              # page-dashboard
  ib_{guide}_sectionN.html  # page-section / page-with-nav
  ib_{tool}.html          # Interactive planners
  assets/
    ib-{guide}.css        # Full design system for that guide
    ib-{guide}.js         # Nav, progress, page transitions
```

**Pattern for new course guide pages:**

1. Copy `:root` structure colors from any guide CSS file  
2. Set one `--burg*` scale for course accent  
3. Import Satoshi + Geist + JetBrains Mono  
4. Import `ib-term-tips.css` if using `[data-term]`  
5. Reuse class names from section pages (`.page-header`, `.section-header`, `.body-copy`, `.callout`, `.verb-table`) for instant visual consistency  

---

## 10. Content Tone in the Chrome

UI copy in these tools follows a consistent voice — match it in course guide labels:

- **Direct, examiner-aware:** “what the task is really asking,” not “introduction”
- **Myth-busting:** paired “The myth / The reality” tables
- **Criteria-literate:** name A–D explicitly, flag B as common loss point
- **Anti-fluff:** “technique bingo,” “walkthrough trap,” “block essay”
- **Time-scaled:** distinguish course-long habits vs exam-week moves
- **Precise verbs:** “parse,” “thread,” “anchor,” “deploy,” “prune”

---

## 11. Course Guide Consistency Checklist

When the central course guide is built separately, verify:

- [ ] **Satoshi + Geist + JetBrains Mono** loaded; no default system serif for body  
- [ ] **Structure colors** (`--slate`, `--ink*`, `--rule`, `--slate-ghost`) match suite  
- [ ] **One accent** mapped to `--burg*` OR intentional suite gradient on hub-like index only  
- [ ] **Section labels** use 11px uppercase tracking, not bold 16px sans headings alone  
- [ ] **Long prose** at 17px / ~1.75 line-height on warm white cards or ghost background  
- [ ] **Tables** use dark slate header row + italic label column  
- [ ] **Cards** use 12px radius, inset highlight shadow, 1px warm border  
- [ ] **Left accent bars** (3–4px) on callouts and key cards  
- [ ] **Dot grid + grain** on page background (subtle)  
- [ ] **Focus and reduced-motion** respected  
- [ ] **Term tips** dotted underline pattern for IB vocabulary  
- [ ] **No** generic purple gradients, Inter, or unstyled markdown defaults  

---

## 12. Reference Files (open these for full CSS)

| File | What to copy from |
|------|-------------------|
| [`assets/ib-hub.css`](assets/ib-hub.css) | Hub hero, guide cards, suite gradient |
| [`assets/ib-suite-tool.css`](assets/ib-suite-tool.css) | Tool page header, tabs, intro-box |
| [`Paper 1/assets/ib-paper1.css`](Paper%201/assets/ib-paper1.css) | Section pages, criteria, tables, dashboard — **most complete component set** |
| [`Paper 2/assets/ib-paper2.css`](Paper%202/assets/ib-paper2.css) | Bronze accent variant |
| [`Oral/assets/ib-oral.css`](Oral/assets/ib-oral.css) | Coral accent; slightly cooler charcoal slate |
| [`HL Essay/assets/ib-hl-essay.css`](HL%20Essay/assets/ib-hl-essay.css) | Plum accent; typography override block |
| [`Extended Essay/assets/ib-extended-essay.css`](Extended%20Essay/assets/ib-extended-essay.css) | Diploma layer; EE crimson; documents intentional sans “research” sub-brand |
| [`assets/ib-term-tips.css`](assets/ib-term-tips.css) | Vocabulary popover pattern |
| [`authorial-choice-checklist.html`](authorial-choice-checklist.html) | Shared tool page structure example |

---

## 13. Minimal `:root` Starter (course guide)

```css
@import url('https://api.fontshare.com/v2/css?f[]=satoshi@300,400,500,700,900&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Geist:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

:root {
  /* Structure */
  --slate: #1C2430;
  --slate-mid: #2E3D4F;
  --slate-light: #5C6B7A;
  --slate-pale: #EAE5DC;
  --slate-ghost: #F7F4EF;
  --slate-rgb: 28 36 48;

  --ink: #1C1917;
  --ink-soft: #3D3835;
  --ink-muted: #5C5651;
  --rule: #E3DDD6;
  --white: #FFFFFE;

  /* Course accent — example: verdigris (Paper 1) */
  --burg: #4A6B63;
  --burg-mid: #6A8F84;
  --burg-light: #92B0A6;
  --burg-pale: #E8F1ED;
  --burg-border: #C4D9D0;
  --burg-rgb: 74 107 99;

  --radius: 12px;
  --radius-sm: 8px;
  --radius-lg: 20px;
  --ease: 0.2s ease;
  --ease-spring: cubic-bezier(0.16, 1, 0.3, 1);
  --font-display: 'Satoshi', system-ui, sans-serif;
  --font-body: 'Geist', system-ui, sans-serif;
  --font-mono: 'JetBrains Mono', ui-monospace, monospace;
  --shadow-card: 0 1px 0 rgba(255,255,255,0.4) inset, 0 8px 24px rgba(0,0,0,0.035);
  --shadow-diffuse: 0 20px 40px -15px rgba(52, 42, 28, 0.08);
  --max-w: 1080px;
}

body {
  font-family: var(--font-body);
  font-weight: 400;
  color: var(--ink-soft);
  background:
    radial-gradient(circle, rgb(var(--slate-rgb) / 0.06) 1px, transparent 1px),
    var(--slate-ghost);
  background-size: 28px 28px, auto;
  -webkit-font-smoothing: antialiased;
}
```

Pull component rules from `ib-paper1.css` as needed rather than reauthoring from scratch.

---

*Companion to [`IB-ELA-Course-Guide-Context.md`](IB-ELA-Course-Guide-Context.md) (pedagogy and assessment content).*
