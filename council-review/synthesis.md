# Editorial Council Synthesis Report: OSA English Course Guide

**Council Chair Synthesis**  
**Reviewers:**
1. *Persona 1: The Impatient Sophomore* (15-year-old student, mobile phone, high bounce rate, 90s attention budget)
2. *Persona 2: The Anxious New Parent* (Grade 10 parent, laptop, deciphering acronyms, policies, grading, and expectations)
3. *Persona 3: The Information Architect* (15-year UX/IA veteran, structural hierarchy, navigation mechanics, mobile scroll resilience)
4. *Persona 4: The Veteran Outside Teacher* (High school English department chair, benchmarking pedagogy, assessment rigor, operational clarity)
5. *Persona 5: The Ruthless Copyeditor* (Zero tolerance for AI prose, symmetrical negations, corporate uplift, syllabus sermonizing)

---

## 1. High-Confidence Consensus Findings

When independent reviewers evaluating from radically different vantage points flag the same flaw, the issue is structural rather than stylistic. The following five consensus clusters received unanimous or near-unanimous agreement across the council:

### Consensus 1: Inaccessible Download Links and Broken File Assets
* **Agreement:** **UNANIMOUS (5/5 Reviewers)** — Sophomore, Parent, IA, Teacher, Copyeditor
* **The Issue:** Over 30 download and reference links across `part-iii-method/06-literary-lenses.html`, `part-v-diploma/01-cart.html`, `part-v-diploma/04-exemplar-index.html`, and `part-viii-resources/04-rubrics-appendix.html` point to raw local desktop files (`.docx`, `.xlsx`, `.mp4`) in parent directories (`../Rubrics/`, `../Guides/Alberta Diploma/`, `../Context Documents/`). On mobile devices, Chromebooks, and deployed web environments, these either fail with 404 errors or trigger desktop file download prompts.
* **Consensus Verdict:** Crucial assessment tools (CART/PRTT study guides, 2019–2024 diploma exemplars, IB rubrics, literary theory guides) must be converted into fast-loading, web-viewable PDFs hosted in an accessible `/assets/downloads/` directory, with essential scoring criteria embedded directly into native HTML tables.

### Consensus 2: Ghost Sub-Pages and Route Mismatch in Part VII (Signature Experiences)
* **Agreement:** **UNANIMOUS (5/5 Reviewers)** — Sophomore, Parent, IA, Teacher, Copyeditor
* **The Issue:** The site navigation and 36-section inventory advertise `01-shakespeare-film-festival.html` and `02-in-action.html`, but both files are absent on disk. The entire content was authored as a single file (`part-vii-signature/index.html`). Furthermore, the page has mismatched branding: breadcrumbs read *"Signature Experiences"* while the topbar and H1 read *"Shakespeare Film Festival"*.
* **Consensus Verdict:** Reconcile Part VII architecture. Either split the festival brief and the student photo showcase into modular pages `01` and `02`, or update all site-wide sidebar and global navigation links to point directly to `part-vii-signature/index.html` with unified titling.

### Consensus 3: Unfinished "Still to Build" Placeholders in Core Method and Pathway Pages
* **Agreement:** **UNANIMOUS (5/5 Reviewers)** — Sophomore, Parent, IA, Teacher, Copyeditor
* **The Issue:** Prominent gray/yellow wireframe boxes (`<article class="placeholder-block is-pending">`) marked *"Diagram / Timeline / Gallery / Worksheet — Still to build"* persist on published pages:
  - `part-i-program/02-student-responsibilities.html` (Student ↔ Teacher partnership)
  - `part-ii-pathways/05-year-at-a-glance.html` (Assessment calendar by month)
  - `part-iii-method/02-annotation.html` (Sample annotated page model)
  - `part-iii-method/03-paragraph-architecture.html` (Weak vs. strong topic sentences)
  - `part-iii-method/05-film-as-text.html` (Film scene analysis template)
* **Consensus Verdict:** Unbuilt wireframes severely undermine trust for parents and benchmark teachers. Replace every placeholder with concrete classroom models (real annotated excerpts, tabular calendars, topic sentence rewrites, film worksheets) or remove the draft badges entirely.

### Consensus 4: Linear Pagination Dead Ends and Fragmented Navigation
* **Agreement:** **STRONG CONSENSUS (4/5 Reviewers)** — Sophomore, IA, Teacher, Copyeditor
* **The Issue:** Every terminal section in a part (`part-i-program/05`, `part-ii-pathways/05`, `part-iii-method/06`, `part-iv-texts/05`, `part-v-diploma/04`, `part-vi-ib/06`, `part-viii-resources/04`) lacks a "Next" link, trapping readers at the end of each chapter. Conversely, Section 01 in every part has an empty "Previous" slot. In addition, the left sidebar only shows the 8 top-level parts and never reveals the active part's sub-sections, while breadcrumbs are unclickable static text.
* **Consensus Verdict:** Implement continuous inter-part pagination (`Next: Part II · Pathways →`), transform the sidebar into an active accordion/tree showing sibling sub-sections, and make breadcrumbs clickable HTML links (`Home > Part I > 01`).

### Consensus 5: Operational Policy Voids (Late Work, Grade Recovery, AI Authenticity, Weightings)
* **Agreement:** **STRONG CONSENSUS (4/5 Reviewers)** — Parent, Teacher, Sophomore, Copyeditor
* **The Issue:** While classroom makeup exam times are specified (Tuesdays/Fridays after school), the guide is silent on late major assignment penalties, grace periods, and cutoffs. The academic recovery note ("no preset replacement exams") reads as evasive. The AI policy states "ideas must be your own" but provides no concrete boundaries (Grammarly vs. ChatGPT) or verification protocols (Google Docs revision audits, oral vivas). Finally, statutory course mark weightings (70% school / 30% provincial diploma) are omitted on introductory hubs.
* **Consensus Verdict:** Add an explicit Late Work & Submission Penalty Schedule, a clear Grade Recovery / Reassessment protocol, an unambiguous AI green/red boundary table with audit procedures, and prominent percentage weighting badges.

---

## 2. Meaningful Disagreements & Persona Tensions

Not all reviewers saw the site through the same lens. These differences reveal legitimate tensions between different user audiences:

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                            AUDIENCE TENSION MATRIX                          │
├──────────────────────┬─────────────────────────────┬────────────────────────┤
│ Topic                │ Persona Perspective A       │ Persona Perspective B  │
├──────────────────────┼─────────────────────────────┼────────────────────────┤
│ IB Component Pages   │ Sophomore: Loved the fast,  │ Teacher & Parent: Felt │
│ (Part VI §§02–06)    │ 1-screen jump cards to      │ cheated by 80-line stub│
│                      │ external Netlify tools.     │ pages lacking course   │
│                      │                             │ policies & conversions.│
├──────────────────────┼─────────────────────────────┼────────────────────────┤
│ Discussion Norms     │ Sophomore: Found rules      │ Copyeditor & Teacher:  │
│ (Part III §04)       │ direct and easy to skim.    │ Flagged corporate DEI/ │
│                      │                             │ therapy-speak ("social │
│                      │                             │ positionality", etc.). │
├──────────────────────┼─────────────────────────────┼────────────────────────┤
│ Text Quick Guide     │ Sophomore: Found the        │ Copyeditor: Flagged    │
│ (Part IV §05)        │ tables high-yield for quick │ greeting-card fluff in │
│                      │ quote/mistake lookup.       │ character takeaway rows│
│                      │                             │ and 100k-char scroll.  │
├──────────────────────┼─────────────────────────────┼────────────────────────┤
│ Syllabus Register &  │ Parent: Welcomed general    │ Copyeditor & Teacher:  │
│ Reassurance          │ supportive statements about │ Criticized patronizing │
│ (Part VIII §02)      │ student wellness & growth.  │ uplift ("remind them   │
│                      │                             │ they are capable").    │
└──────────────────────┴─────────────────────────────┴────────────────────────┘
```

* **Resolution on IB Pages:** Keep the lean, scannable layout that benefits students, but add a 4-bullet "Pre-Flight Submission Checklist" and an on-page Alberta-to-IB mark conversion table to satisfy parent and benchmarking needs without bloating the page.
* **Resolution on Discussion & Pedagogy Voice:** Strip academic jargon and therapy-speak ("differentiate safety and comfort", "social positionality") while preserving direct, empathetic expectations grounded in textual evidence and civil classroom debate.

---

## 3. Prioritized 25-Item Master Action List

*Ranked by Consensus Weight first, then Severity (Critical → Moderate → Minor), then Implementation Cost (Cheapest/Fastest first).*

```
   Part I: Program Foundations (§§01–05)
   Part II: Pathways (§§01–05)
   Part III: The Method (§§01–06)
   Part IV: Texts & Reading Program (§§01–05)
   Part V: Alberta Diploma Hub (§§01–04)
   Part VI: IB Orientation (§§01–06)
   Part VII: Signature Experiences (§§01–02)
   Part VIII: Resources & Reference (§§01–04)
```

### Global & Structural Fixes (Whole Site)

1. **[CONSENSUS: 5/5] Re-host All Inaccessible File Downloads as Web PDFs and HTML Tables**
   * *Location:* `part-iii-method/06`, `part-v-diploma/01`, `04`, `part-viii-resources/04`
   * *Severity:* **Critical** | *Cost:* Low-Medium
   * *Action:* Replace all 30+ broken relative links pointing to local desktop `.docx`, `.xlsx`, and `.pdf` files. Place web-ready PDFs in `assets/downloads/` and embed essential rubric criteria directly into HTML tables.

2. **[CONSENSUS: 4/5] Eliminate Linear Pagination Dead Ends at the End of Every Part**
   * *Location:* Terminal sections of Parts I, II, III, IV, V, VI, and VIII
   * *Severity:* **Critical** | *Cost:* Very Low (Quick text/link edits)
   * *Action:* Connect the bottom pagination on all part-ending sections (`05-homework-policies.html` → `Part II · Pathways`, `05-year-at-a-glance.html` → `Part III · Method`, etc.) and ensure Section 01 in every part links back to its Part Index.

3. **[CONSENSUS: 4/5] Standardize Part Hub Architecture (Eliminate Monolithic Duplication vs Skeleton Hubs)**
   * *Location:* `part-i-program/index.html`, `part-ii-pathways/index.html`, `part-iii-method/index.html`, `part-iv-texts/index.html`, `part-v-diploma/index.html`, `part-vi-ib/index.html`, `part-viii-resources/index.html`
   * *Severity:* **Critical** | *Cost:* Medium
   * *Action:* Convert the monolithic inlined text in Parts I, II, and III into structured dashboard hubs matching Parts IV–VIII, and remove draft/placeholder status badges from all hub sidebars.

4. **[CONSENSUS: 4/5] Transform Sidenav and Breadcrumbs into True Hierarchical Navigation**
   * *Location:* All 46 pages (`<aside class="side-nav">`, `<p class="page-breadcrumb">`)
   * *Severity:* **Moderate** | *Cost:* Medium
   * *Action:* Upgrade sidebar markup so that the active part expands to display links to its sub-sections (01–05), and convert static breadcrumb text into functional links (`Home > Part II > 03`).

5. **[CONSENSUS: 4/5] Purge Symmetrical Negations ("Not Just X, but Y") and Corporate Uplift**
   * *Location:* Site-wide (Hero cards, Part I §01, Part III §01, Part V §01/§02/§03, Part VIII §02)
   * *Severity:* **Moderate** | *Cost:* Low
   * *Action:* Rewrite repetitive AI-sounding slogans (*"growth comes through practice... not through memorizing plot"*, *"rewards genuine thinking over correct thinking"*, *"claims, not highlight colour"*) into direct, active-voice statements of pedagogical expectations.

---

### Part I: Program Foundations

6. **[CONSENSUS: 4/5] Publish an Unambiguous Late Work, Grace Period, and Penalty Schedule**
   * *Location:* `part-i-program/05-homework-policies.html` (and Part I hub)
   * *Severity:* **Critical** | *Cost:* Very Low
   * *Action:* Add concrete late-submission rules for major essays (e.g., deduction percentages, grace periods, hard unit cutoffs) alongside existing after-school exam makeup sittings.

7. **[CONSENSUS: 4/5] Publish an Operational AI Policy Table and Authentication Protocol**
   * *Location:* `part-i-program/04-academic-honesty.html`
   * *Severity:* **Critical** | *Cost:* Low
   * *Action:* Replace vague honesty warnings with a clear green/red boundary table (Grammarly vs. ChatGPT brainstorming vs. prose generation) and specify Google Docs version history and oral vivas as official verification procedures. Replace low-res MLA citation PNG with clean HTML code blocks.

8. **[CONSENSUS: 3/5] Add Teacher Contact Directory and SchoolZone vs. Google Classroom Protocol**
   * *Location:* `index.html` & `part-i-program/02-student-responsibilities.html`
   * *Severity:* **Moderate** | *Cost:* Very Low
   * *Action:* Provide teacher email links, room numbers, and a brief note clarifying that Google Classroom hosts daily assignments while EPSB SchoolZone reports official grades.

9. **[CONSENSUS: 4/5] Complete the Student ↔ Teacher Partnership Diagram Placeholder**
   * *Location:* `part-i-program/02-student-responsibilities.html`
   * *Severity:* **Moderate** | *Cost:* Low
   * *Action:* Replace the gray `<article class="placeholder-block is-pending">` with a clean 2-column comparison matrix contrasting Teacher Commitments (criteria, timely critique) with Student Commitments (preparation, drafting, revision).

---

### Part II: Pathways & Course Structures

10. **[CONSENSUS: 4/5] Complete the Month-by-Month Assessment Calendar in Year-at-a-Glance**
    * *Location:* `part-ii-pathways/05-year-at-a-glance.html`
    * *Severity:* **Critical** | *Cost:* Low-Medium
    * *Action:* Replace the pending timeline placeholder with a structured 10-month curriculum calendar detailing essay milestones, mock exams, IB Oral windows, and diploma sittings for Grades 10, 11, and 12.

11. **[CONSENSUS: 3/5] Add Alberta-to-IB Mark Conversion and Grade Weighting Breakdown**
    * *Location:* `part-ii-pathways/02-alberta-pathway.html` & `03-ib-pathway.html`
    * *Severity:* **Critical** | *Cost:* Very Low
    * *Action:* Explicitly state the statutory Alberta 70/30 course mark split and provide a reference chart showing how the IB 1–7 scale converts to Alberta percentage marks on high school transcripts.

12. **[CONSENSUS: 3/5] Add Concrete Examples to the Organising Principles Matrix**
    * *Location:* `part-ii-pathways/04-organising-principles.html`
    * *Severity:* **Moderate** | *Cost:* Very Low
    * *Action:* Pair abstract definitions (Topic, Theme, Global Issue, Line of Inquiry) with concrete single-text examples (e.g., Topic: *Revenge in Hamlet* → Theme: *Moral paralysis in revenge* → Global Issue: *State surveillance of dissent*).

---

### Part III: The Method

13. **[CONSENSUS: 4/5] Complete Annotation, Paragraph, and Film Model Placeholders**
    * *Location:* `part-iii-method/02-annotation.html`, `03-paragraph-architecture.html`, `05-film-as-text.html`
    * *Severity:* **High** | *Cost:* Medium
    * *Action:* 
      - Embed an authentic annotated page excerpt showing margin micro-claims (§02).
      - Add a color-coded 5-part model paragraph and side-by-side weak vs. strong topic sentence rewrites (§03).
      - Supply a concrete film scene analysis worksheet template (§05).

14. **[CONSENSUS: 2/5] Fix Broken Cross-Method Anchor Link Target**
    * *Location:* `part-iii-method/index.html` & `03-paragraph-architecture.html`
    * *Severity:* **Moderate** | *Cost:* Very Low (1-line fix)
    * *Action:* Update target anchor from `#essay-structure-a-character-transformation` to `#essay-structure-a-character-transformation-arc` in `part-v-diploma/01-cart.html`.

15. **[CONSENSUS: 3/5] De-jargon Discussion Guidelines and Add Tips for Quiet Students**
    * *Location:* `part-iii-method/04-discussion.html`
    * *Severity:* **Minor** | *Cost:* Very Low
    * *Action:* Replace academic jargon (*"social positionality"*, *"differentiate safety and comfort"*) with practical classroom norms, and add a supportive tip box for introverted students (pre-writing quotes, small-group contributions).

---

### Part IV: Texts & Reading Program

16. **[CONSENSUS: 4/5] Resolve Mobile Scroll Trap in Diploma Text Quick Guide (20 Texts)**
    * *Location:* `part-iv-texts/05-text-quick-guide.html`
    * *Severity:* **Critical** | *Cost:* Low-Medium
    * *Action:* Add a sticky horizontal jump-chip bar at the top of the page for all 20 texts, add "↑ Back to Top" links at the end of every profile card, and make text profile tables responsive on mobile viewports.

17. **[CONSENSUS: 3/5] Add Term Scheduling Tags and Curricular Pathway Badges to Text Cards**
    * *Location:* `part-iv-texts/01-reading-program-overview.html`, `02-grade-10.html`, `03-grade-11.html`, `04-grade-12.html`
    * *Severity:* **Moderate** | *Cost:* Low
    * *Action:* Add small badges to each text profile indicating instructional timing (`Term 1 · Fall` vs `Term 2 · Winter`) and course eligibility (`All Students` vs `ENG 35 IB Elective`).

18. **[CONSENSUS: 2/5] Cross-Link Grade 12 Profiles to Diploma Exemplars and CART Models**
    * *Location:* `part-iv-texts/04-grade-12.html` & `05-text-quick-guide.html`
    * *Severity:* **Minor** | *Cost:* Very Low
    * *Action:* Add direct jump chips on *Hamlet*, *Gatsby*, *Kite Runner*, and *Salesman* cards linking directly to released student essays in Part V §04.

---

### Part V: Alberta Diploma Hub

19. **[CONSENSUS: 4/5] Add In-Page Sticky Jump Navigation to the 27-Section CART Guide**
    * *Location:* `part-v-diploma/01-cart.html`
    * *Severity:* **Moderate** | *Cost:* Low
    * *Action:* Implement a floating mobile section selector or sticky header pill bar (`Topic Decoding`, `Thesis Models`, `Transformation Arc`, `Rubric Breakdown`) so mobile users aren't trapped in a 30-minute scroll.

20. **[CONSENSUS: 3/5] Add Quest A+ Practice Link and Digital Exam Administration Specs**
    * *Location:* `part-v-diploma/01-cart.html`, `02-prtt.html`, `03-reading-comprehension.html`
    * *Severity:* **Moderate** | *Cost:* Very Low
    * *Action:* Feature **Quest A+** (`questaplus.alberta.ca`) prominently as the official free provincial practice exam platform, and summarize digital exam rules (Vretta writing software, spell-check allowances, print dictionary rules).

21. **[CONSENSUS: 3/5] Add Brief Commentary and Score Band Equivalents to Exemplars**
    * *Location:* `part-v-diploma/04-exemplar-index.html`
    * *Severity:* **Moderate** | *Cost:* Low
    * *Action:* Add 2 explanatory bullet points under each exemplar explaining why it earned an Excellent vs. Proficient score, and add percentage ranges next to provincial letter codes (E = 80–100%, PF = 65–79%).

---

### Part VI: IB Literature HL Orientation

22. **[CONSENSUS: 3/5] Add Assessment Pre-Flight Checklists and Extract Selection Rules**
    * *Location:* `part-vi-ib/02-paper-1.html`, `03-paper-2.html`, `04-oral.html`, `05-hl-essay.html`
    * *Severity:* **Moderate** | *Cost:* Low
    * *Action:* Add a 4-bullet "Pre-Flight Checklist" to each component page and explicitly state the 40-line extract rule and clean-copy recording room protocol for the Individual Oral.

---

### Part VII: Signature Experiences

23. **[CONSENSUS: 5/5] Reconcile Part VII Sub-Pages and Standardize Section Branding**
    * *Location:* `part-vii-signature/index.html` (and missing `01-`, `02-` files)
    * *Severity:* **Critical** | *Cost:* Low-Medium
    * *Action:* Either build `01-shakespeare-film-festival.html` and `02-in-action.html` (incorporating production photos from `In action/`) or redirect all navigation anchors to `index.html` and unify header branding (*"Signature Experiences: Shakespeare Film Festival"*). Add a group-work grading safeguard and equipment FAQ (smartphones encouraged).

---

### Part VIII: Resources & Reference

24. **[CONSENSUS: 3/5] Add Search Filter / Alphabetical Jump Bar to the 50-Term Glossary**
    * *Location:* `part-viii-resources/03-glossary.html`
    * *Severity:* **Moderate** | *Cost:* Low
    * *Action:* Add a client-side search input or A–Z jump filter bar at the top of the glossary, hyperlink defined term names back to their teaching pages, and include missing provincial diploma terms (*"Controlling Idea"*, *"Voice"*, *"Plausible vs Perceptive"*).

25. **[CONSENSUS: 3/5] Expand Parent Support Toolkit with Practical Home Routines**
    * *Location:* `part-viii-resources/02-getting-better.html`
    * *Severity:* **Minor** | *Cost:* Very Low
    * *Action:* Replace generic advice (*"ensure readiness to learn"*, *"remind them they are capable"*) with actionable study habits: weekly reading routines, managing perfectionism anxiety, and how to read teacher margin comments on Google Docs.

---

## 4. The Single Highest-Leverage Structural Change

If the editorial council could mandate only one structural transformation across the codebase, it would be to **standardize the site-wide architecture on a unified two-tier hierarchy: card-based part hubs routing to modular section pages with continuous inter-part pagination and mobile-first jump menus.**

Currently, the site suffers from an architectural identity split: Parts I, II, and III inline massive 3,000-word text blocks into index pages alongside duplicate child files; Parts IV, V, VI, and VIII rely on raw skeleton dashboards with broken asset paths; and terminal section pages trap readers with no forward navigation. Converting all 8 parts into uniform dashboard hubs—paired with continuous `← Previous / Next →` links across all 36 sections, mobile sticky jump chips on long analytical guides (Part IV §05 and Part V §01), and web-hosted `/assets/downloads/` PDFs replacing broken local `.docx` files—would simultaneously eliminate 80% of all navigation dead ends, resolve mobile scroll fatigue, restore structural parity across grades, and establish the site as an authoritative, polished academic hub for students, parents, and educators alike.
