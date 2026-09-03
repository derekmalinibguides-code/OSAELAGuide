# OSAELA — OSA English Language Arts Course Guide

Program guide for Old Scona Academic English Language Arts: pathways, texts, assessment orientation, and IB resources for students, families, and teachers.

---

## Viewing & Building the Guide

- **Live / Local View:** Open [`index.html`](index.html) in any modern browser.
- **GitHub Pages:** Enable [GitHub Pages](https://pages.github.com/) on this repository to host it online.
- **Rebuilding Drafts:** To regenerate skeleton pages or re-apply drafted content:
  ```bash
  python scripts/generate-skeleton.py
  python scripts/apply-content.py
  ```

---

## Pedagogical Anchors

- **Central Analytical Move:** Named authorial choice + specific textual moment + argued reader effect (**T · M · E**).
- **Core Philosophy:** Technique without effect is feature-spotting; effect without technique is assertion.
- **Unified Progression:** Grade 10 foundation → Grade 11 depth (ENG 35, Oral, HL Essay) → Grade 12 mastery (Alberta Diploma -1 & IB HL examinations).

---

## Master Content Roadmap & Section-by-Section To-Do Tracker

This tracker documents planned coverage, current implementation status, pending artifacts, and primary source materials across all 8 parts and 37 sections of the guide.

```
Status Legend:
[x] Drafted — Core content synthesized and live in HTML
[-] Partial — Major sections live; specific assets/placeholders remain
[ ] To-Do   — Planned section / asset to be developed
```

---

### Part I: Our ELA Program (`part-i-program/`)
*Philosophy, responsibilities, feedback culture, and classroom policies — the parent-facing foundation.*  
**Audience:** All audiences · Print core

- [x] **01. Program Philosophy & Approach** (`01-program-philosophy.html`)
  - **Planned Coverage:** Opening statement on learning for the sake of learning; skills-based course framing; teacher support vs. student ownership; connection to university preparatory mission.
  - **Drafted Content:** General approach prose; "What success looks like" progression framing; "For parents" support callout; "Program promises" 3-column table.
  - **Sources:** `Context Documents/OSA FAQ English.pdf`, `Context Documents/2. Course Handout.pdf`.

- [-] **02. Student Responsibilities** (`02-student-responsibilities.html`)
  - **Planned Coverage:** Attendance & preparation; active engagement & discussion; ownership of missed work; self-advocacy expectations.
  - **Drafted Content:** Core responsibilities breakdown; Google Classroom workspace norms.
  - **Pending / To-Do:**
    - [ ] Create and embed visual diagram: *Student ↔ Teacher Partnership* (contrasting teacher support with student ownership).
  - **Sources:** `Context Documents/OSA FAQ English.pdf § Student Responsibilities`, `§ Google Classroom`.

- [x] **03. Feedback Culture** (`03-feedback-culture.html`)
  - **Planned Coverage:** Constructive feedback purpose; 24-hour processing expectation; applying feedback to future drafts; asking criteria-specific questions.
  - **Drafted Content:** Receiving feedback principles; "Asking better questions" callout; Weak vs. strong student feedback requests comparison table.
  - **Sources:** `Context Documents/OSA FAQ English.pdf § Receiving Feedback`, `§ What to do to get better`.

- [x] **04. Academic Honesty & AI** (`04-academic-honesty.html`)
  - **Planned Coverage:** Plagiarism and cheating definitions; reference and academic consequences; responsible AI use policy; citation expectations.
  - **Drafted Content:** Academic honesty policy; AI policy (student-owned ideas, tool transparency); MLA citation quick-reference link card.
  - **Sources:** `Context Documents/OSA FAQ English.pdf § Academic Honesty`, `Guides/Basic MLA Citation.png`.

- [x] **05. Homework, Missed Work & Replacements** (`05-homework-policies.html`)
  - **Planned Coverage:** Homework and reading expectations; missed assessment protocol; after-school exam sittings (two-sitting rule); replacement opportunities policy.
  - **Drafted Content:** Homework expectations; missed assessment process; skills-based replacement opportunities (no preset replacement exams; teacher discretion).
  - **Sources:** `Context Documents/OSA FAQ English.pdf § Homework`, `§ Missed Assessments`, `§ Replacement Opportunities`.

---

### Part II: Pathways · Alberta & IB (`part-ii-pathways/`)
*Shared core, diploma preparation for all students, and what IB adds.*  
**Audience:** All audiences · Print core

- [x] **01. Shared ELA Core** (`01-shared-core.html`)
  - **Planned Coverage:** Grades 10–12 progression; shared texts and skills; Alberta -1 diploma as baseline for all.
  - **Drafted Content:** "One program, two doors" pathway visual diagram; "All students, Alberta Diploma" policy overview.
  - **Sources:** `Context Documents/OSA FAQ English.pdf § Differences Between -1 and IB`.

- [x] **02. Alberta Diploma Pathway** (`02-alberta-pathway.html`)
  - **Planned Coverage:** CART, PRTT, and Reading Comprehension overviews; assessment timeline across high school.
  - **Drafted Content:** Alberta major assessments table (components, format, practice window); cross-links to Part V Diploma Hub.
  - **Sources:** `Context Documents/OSA FAQ English.pdf § Alberta Education`.

- [x] **03. IB HL Pathway** (`03-ib-pathway.html`)
  - **Planned Coverage:** ENG 35 timing; four HL assessments + EE; student responsibility for IB deadlines; coordinator confirmation notes.
  - **Drafted Content:** IB assessment map table (Paper 1, Paper 2, Oral, HL Essay, EE); IB vs. -1 in practice; portal card linking to external IB mastery suite.
  - **Sources:** `Guides/IB/IB-ELA-Course-Guide-Context.md`, `OSA FAQ`.

- [x] **04. Organising Principles** (`04-organising-principles.html`)
  - **Planned Coverage:** Why term distinctions matter; comparison of 7 analytical concepts; common import errors; when each applies.
  - **Drafted Content:** Full Organising Principles table (Topic, Theme, Portable Observation, Guiding Question, Global Issue, Line of Inquiry, Research Question); "Wrong moves to avoid" comparison table; print priority callout.
  - **Sources:** `Guides/IB/IB-ELA-Course-Guide-Context.md §2, §10`.

- [-] **05. Year at a Glance** (`05-year-at-a-glance.html`)
  - **Planned Coverage:** Grade 10 focus; Grade 11 focus (ENG 35, Oral, HL Essay); Grade 12 focus (diploma exams); course-long vs. exam-prep phases.
  - **Drafted Content:** Three stages of preparation table; annual progression unfolding table (early, mid, assessment windows).
  - **Pending / To-Do:**
    - [ ] Build month-by-month visual timeline: *Assessment Calendar* (HL Essay, Oral, Papers 1 & 2, Alberta Diploma Part A & Part B).
  - **Sources:** `Guides/IB/IB-ELA-Course-Guide-Context.md §3`, `OSA FAQ`, `Course outlines`.

---

### Part III: How We Read & Write (`part-iii-method/`)
*Shared analytical method across grades, texts, and both assessment pathways.*  
**Audience:** Students · Print core

- [x] **01. The Analytical Contract** (`01-analytical-contract.html`)
  - **Planned Coverage:** Description vs. craft analysis; macro vs. micro choices; T·M·E micro-claims; avoiding technique bingo.
  - **Drafted Content:** The central analytical move pull-quote; Description vs. Craft analysis contrast; Macro vs. Micro choice breakdown; Authorial Choice Checklist link card.
  - **Sources:** `Guides/IB/IB-ELA-Course-Guide-Context.md §2`, `Context Documents/New Approach to Texts 2025.docx`.

- [-] **02. Annotation Habits** (`02-annotation.html`)
  - **Planned Coverage:** Annotation checklist; micro-claim production; evidence banking; form-specific first pass.
  - **Drafted Content:** Printable annotation checklist; condensed passage-analysis method.
  - **Pending / To-Do:**
    - [ ] Add model artifact / scan: *Sample Annotated Page* showing visible student/teacher margin claims (T·M·E).
  - **Sources:** `In action/Annotation Checklist.docx`, `Context Documents/How to analyze a literary passage.docx`.

- [-] **03. Paragraph Architecture** (`03-paragraph-architecture.html`)
  - **Planned Coverage:** Five moves defined (Claim → Technique → Effect → Evaluation → Link); compression under exam conditions; weak vs. strong models.
  - **Drafted Content:** Five-move paragraph diagram; embedded ARC of the CART transformation diagram (`In action/Arc of the CART.JPG`).
  - **Pending / To-Do:**
    - [ ] Draft side-by-side exemplar rewrites: *Weak vs. Strong Topic Sentences* from Diploma & IB student work.
  - **Sources:** `Guides/IB/IB-ELA-Course-Guide-Context.md §2`, `In action/Arc of the CART.JPG`.

- [x] **04. Discussion Guidelines** (`04-discussion.html`)
  - **Planned Coverage:** Discussion norms; preparation expectations; building on peers' ideas; connection to retention.
  - **Drafted Content:** Classroom discussion guidelines checklist; "Why discussion matters" analytical connection.
  - **Sources:** `In action/Classroom Discussion Guidelines.docx`, `Context Documents/OSA FAQ English.pdf § Engagement`.

- [-] **05. Film as Text** (`05-film-as-text.html`)
  - **Planned Coverage:** Film study terminology; scene analysis framework; connection to festival and diploma film texts.
  - **Drafted Content:** Comprehensive film study terminology glossary (cinematography, mise-en-scène, sound, editing); program film texts summary table.
  - **Pending / To-Do:**
    - [ ] Format and embed *Individual Film Scene Analysis* assignment template worksheet.
  - **Sources:** `In action/Film Study Terminology.docx`, `In action/Individual Film Scene Analysis.docx`.

- [x] **06. Literary Lenses · Reference** (`06-literary-lenses.html`)
  - **Planned Coverage:** When lenses are introduced; one-page lens summary; using lenses without "lens bingo."
  - **Drafted Content:** Major critical movements and theorists reference table (Formalism, Psychoanalytic, Marxist, Feminist/Gender, Post-Colonial, Reader-Response); scope note on critical limits.
  - **Sources:** `Context Documents/Literary Theory_ Major Critics and Movements.docx`.

---

### Part IV: Texts & Reading Program (`part-iv-texts/`)
*Grade-band reading lists and text profiles for diploma-ready reading.*  
**Audience:** Students · Print reference

- [x] **01. Reading Program Overview** (`01-reading-program-overview.html`)
  - **Planned Coverage:** Selection philosophy; short stories and poetry; film notation; alternative reading options; classroom libraries.
  - **Drafted Content:** Reading list philosophy and rotation guidelines; Alternative reading extension table; Classroom library policy.
  - **Sources:** `Context Documents/OSA FAQ English.pdf § Reading List`.

- [x] **02. Grade 10 Texts** (`02-grade-10.html`)
  - **Planned Coverage:** Grade 10 core reading list; text profile cards per major work; skills focus for the year.
  - **Drafted Content:** Grade 10 core text list (Romeo and Juliet, Life of Pi, The Alchemist, Batman Begins, Black Panther, Gladiator) with dedicated text & film profile cards and visual cover art.
  - **Sources:** `Context Documents/OSA FAQ English.pdf`, Unit materials.

- [x] **03. Grade 11 Texts** (`03-grade-11.html`)
  - **Planned Coverage:** Grade 11 list (Macbeth, Persepolis, The Crucible, The Great Gatsby, A Doll's House, The Outsider, Blindspotting, Interstellar); IB text profile expectations; works useful for Oral / HL Essay pairing.
  - **Drafted Content:** Grade 11 core reading list with dedicated visual text & film cards for all 8 works (Macbeth, Persepolis, The Crucible, The Great Gatsby, A Doll's House, The Outsider, Blindspotting, Interstellar); IB Paper 2 text profile template link; Quick Guide cross-referencing.
  - **Sources:** `Context Documents/OSA FAQ English.pdf`, `Texts/`.

- [x] **04. Grade 12 Texts** (`04-grade-12.html`)
  - **Planned Coverage:** Grade 12 list; CART-ready profiles; diploma topic clusters; key quotes and common mistakes.
  - **Drafted Content:** Grade 12 core reading list with dedicated visual text profile cards for all 6 core works (*Hamlet*, *The Things They Carried*, *The Kite Runner*, *Born a Crime*, *Kitchen*, *Death of a Salesman*) and direct links to Section 05 full Diploma Quick Guide profiles.
  - **Sources:** `Context Documents/OSA FAQ English.pdf`, `Texts/OSA English Diploma Text Quick Guide (1).pdf`.

- [x] **05. Diploma Text Quick Guide** (`05-text-quick-guide.html`)
  - **Planned Coverage:** Full CART-ready profiles for all twenty major diploma texts.
  - **Drafted Content:** Complete 20-text interactive profile index with transformation arcs, topic clusters, approach ideas, key quotes, and common analytical traps:
    1. *Hamlet* (Shakespeare)
    2. *The Great Gatsby* (Fitzgerald)
    3. *One Flew Over the Cuckoo's Nest* (Kesey)
    4. *The Things They Carried* (O'Brien)
    5. *Blindspotting* (Estrada / Diggs / Casal)
    6. *Born a Crime* (Noah)
    7. *Kitchen* (Yoshimoto)
    8. *Death of a Salesman* (Miller)
    9. *A Streetcar Named Desire* (Williams)
    10. *The Handmaid's Tale* (Atwood)
    11. *1984* (Orwell)
    12. *Persepolis* (Satrapi)
    13. *The Kite Runner* (Hosseini)
    14. *Brave New World* (Huxley)
    15. *The Metamorphosis* (Kafka)
    16. *Antigone* (Sophocles)
    17. *The Yellow Wallpaper* (Gilman)
    18. *Never Let Me Go* (Ishiguro)
    19. *Heart of Darkness* (Conrad)
    20. *Station Eleven* (Mandel)
  - **Sources:** `Texts/OSA English Diploma Text Quick Guide (1).pdf`.

---

### Part V: Alberta Diploma Hub (`part-v-diploma/`)
*CART, PRTT, and Reading Comprehension — methods, rubrics, and exemplars.*  
**Audience:** All students · Print core

- [x] **01. Critical Analytical Response to Text (CART)** (`01-cart.html`)
  - **Planned Coverage:** What CART asks; transformation arc; thesis and topic sentences; rubric criteria; exemplar library; study guide.
  - **Drafted Content:** CART prompt breakdown; Arc of the CART image embed; Brainstorming & thesis attempts images embed; CART rubric summary table; 2019–2024 exemplar PDFs catalog link; Study guide link.
  - **Sources:** `Guides/Alberta Diploma/Critical Analytical Writing/`, `Rubrics/Basic Cart Rubric.docx`, `In action/Arc of the CART.JPG`.

- [x] **02. Personal Response to Text (PRTT)** (`02-prtt.html`)
  - **Planned Coverage:** PRTT format options (creative, analytical, personal); rubric overview; exemplar levels; video walkthrough links.
  - **Drafted Content:** PRTT writing notes; PRTT rubric summary table; PRTT All-Levels exemplar link; format walkthrough video pointer.
  - **Sources:** `Guides/Alberta Diploma/Personal Response Writing/`.

- [x] **03. Reading Comprehension** (`03-reading-comprehension.html`)
  - **Planned Coverage:** Test format; question types; study strategies; practice resources.
  - **Drafted Content:** Assessment overview; study guide link; Solaro / Exam Bank practice resources table.
  - **Sources:** `Context Documents/OSA FAQ English.pdf § Extra Resources`, `Guides/Alberta Diploma/Reading Comprehension/`.

- [x] **04. CART & PRTT Exemplar Index** (`04-exemplar-index.html`)
  - **Planned Coverage:** How to use exemplars; Alberta scoring level codes (E, PF, S, L, P); CART catalog (2019–2024); PRTT video walkthroughs.
  - **Drafted Content:** Exemplar study methodology; level code reference table; full CART exemplar pairs catalog; PRTT format/exemplar/rubric videos temporarily “Coming soon” (LFS binaries missing — see `TODO_DEREK_TASKS.md` §0).
  - **Sources:** `Guides/Alberta Diploma/Critical Analytical Writing/Exemplars/`, `Guides/Alberta Diploma/Personal Response Writing/`.

---

### Part VI: IB Orientation (`part-vi-ib/`)
*One-page orientations per component — full preparation at ibguides.netlify.app.*  
**Audience:** IB students · Print summary

- [x] **01. IB Assessment Overview** (`01-ib-overview.html`)
  - **Planned Coverage:** HL assessment map; three-step method; course-long vs. exam prep; text reuse rules; mastery suite portal links.
  - **Drafted Content:** Assessment overview table (weights, timing, formats); One method, three steps prose; IB Guide portal cards.
  - **Sources:** `Guides/IB/IB-ELA-Course-Guide-Context.md §1`.

- [x] **02. Paper 1 · Orientation** (`02-paper-1.html`)
  - **Planned Coverage:** Assessment snapshot; guided literary analysis contract; Criteria A–D at a glance; common ceiling patterns; link to full guide.
  - **Drafted Content:** Paper 1 snapshot (2h 15m, 35%); "What it's really asking"; Criteria A–D overview table; full guide link.
  - **Sources:** `Guides/IB/IB-ELA-Course-Guide-Context.md §4`.

- [x] **03. Paper 2 · Orientation** (`03-paper-2.html`)
  - **Planned Coverage:** Assessment snapshot; comparative essay method; text profiles & matrix; block essay trap; link to full guide.
  - **Drafted Content:** Paper 2 snapshot (1h 45m, 25%); course-long preparation & matrix strategy; full guide link.
  - **Sources:** `Guides/IB/IB-ELA-Course-Guide-Context.md §5`.

- [x] **04. Individual Oral · Orientation** (`04-oral.html`)
  - **Planned Coverage:** Assessment snapshot; global issue three properties; pivot sentence; extract rules; link to full guide.
  - **Drafted Content:** Oral snapshot (10 + 5 min, 20%); Global issue criteria (field of inquiry, local/global scale, transnational impact); full guide link.
  - **Sources:** `Guides/IB/IB-ELA-Course-Guide-Context.md §6`.

- [x] **05. HL Essay · Orientation** (`05-hl-essay.html`)
  - **Planned Coverage:** Assessment snapshot; line of inquiry definition; supervisor sessions; evidence banking; link to full guide.
  - **Drafted Content:** HL Essay snapshot (1,200–1,500 words, 20%); Line of inquiry criteria (focused, arguable, craft-centered); full guide link.
  - **Sources:** `Guides/IB/IB-ELA-Course-Guide-Context.md §7`.

- [x] **06. Extended Essay · Orientation** (`06-extended-essay.html`)
  - **Planned Coverage:** Assessment snapshot; EE Foundation vs. English EE; research question vs. topic; link to osaeeguide.
  - **Drafted Content:** EE snapshot (4,000 words, Criteria A–E); Two-part structure overview; `osaeeguide.netlify.app` link.
  - **Sources:** `Guides/IB/IB-ELA-Course-Guide-Context.md §8–9`.

---

### Part VII: Signature Experiences (`part-vii-signature/`)
*Program identity events and exemplar classroom work.*  
**Audience:** Community · Print core

- [x] **01. Shakespeare Film Festival** (`index.html`)
  - **Planned Coverage:** What the festival is; why it matters; year timeline; student/family expectations; skills connection; rubrics and materials.
  - **Drafted Content:** Festival overview prose; year timeline; festival project documents links; skills matrix table; "For families" callout.
  - **Sources:** `Important Assignments or events/Shakespeare Film Festival/`.

---

### Part VIII: Resources & Appendices (`part-viii-resources/`)
*External tools, home support, glossary, and printable rubrics.*  
**Audience:** Reference · Print appendix

- [x] **01. External Resources** (`01-external-resources.html`)
  - **Planned Coverage:** Digital resources table (ThinkIB, Solaro, Exam Bank); reference letter protocol.
  - **Drafted Content:** Extra resources table; reference letter timeline and expectations.
  - **Sources:** `Context Documents/OSA FAQ English.pdf § Resources`, `§ Reference Letters`.

- [x] **02. Getting Better at Home** (`02-getting-better.html`)
  - **Planned Coverage:** What can be done at home; study partners; practice writing; feedback processing.
  - **Drafted Content:** Support recommendations for parents; actionable study checklist for students.
  - **Sources:** `Context Documents/OSA FAQ English.pdf § What to do to get better`.

- [x] **03. Glossary of Program Terms** (`03-glossary.html`)
  - **Planned Coverage:** Assessment terms, method terms, Alberta-specific terms, IB-specific terms.
  - **Drafted Content:** Full program glossary with definitions for 20+ core terms (Portable Observation, T·M·E, Global Issue, Line of Inquiry, CART Character, Transformation Arc, Micro-Claim, Macro vs. Micro, Guiding Question, etc.).
  - **Sources:** `Guides/IB/IB-ELA-Course-Guide-Context.md`, `Context Documents/`.

- [x] **04. Rubrics Appendix** (`04-rubrics-appendix.html`)
  - **Planned Coverage:** Alberta rubrics index; IB rubrics index; source documents catalog.
  - **Drafted Content:** How to use the appendix; Alberta rubrics table; IB rubrics table; Source documents index table linking all files in `Rubrics/`.
  - **Sources:** `Rubrics/`, `Guides/`.

---

## Directory & Asset Map

```
ELA Course guide/
├── index.html                           # Main course guide hub
├── README.md                            # Product overview, roadmap & master to-do tracker
├── assets/
│   ├── osa-course-guide.css             # Canonical course guide stylesheet
│   ├── osa-course-guide.js              # Sticky TOC, active states, search & interactions
│   └── images/                          # Course marks, diagrams, and media
├── part-i-program/                      # Part I: Our ELA Program (5 sections + index)
├── part-ii-pathways/                    # Part II: Pathways · Alberta & IB (5 sections + index)
├── part-iii-method/                     # Part III: How We Read & Write (6 sections + index)
├── part-iv-texts/                       # Part IV: Texts & Reading Program (5 sections + index)
├── part-v-diploma/                      # Part V: Alberta Diploma Hub (4 sections + index)
├── part-vi-ib/                          # Part VI: IB Orientation (6 sections + index)
├── part-vii-signature/                  # Part VII: Signature Experiences (single hub page)
├── part-viii-resources/                 # Part VIII: Resources & Appendices (4 sections + index)
├── Guides/                              # IB & Alberta Diploma reference guides
├── Texts/                               # Diploma Text Quick Guide & reading resources
├── Rubrics/                             # Official Alberta & IB rubric source files
├── In action/                           # Classroom checklists, templates, and student artifacts
├── Context Documents/                   # OSA FAQ, course handouts, and curriculum sources
└── scripts/                             # Content generators, profile parsers, and apply scripts
```
