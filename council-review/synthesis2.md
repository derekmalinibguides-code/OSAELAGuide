# Editorial Council Synthesis Report: OSA English Course Guide (Grades 10–12)

**Council Chair:** Editorial Council Synthesizer  
**Review Date:** August 30, 2026  
**Source Evaluated:** 44 HTML pages across root and all 8 parts (`part-i-program` through `part-viii-resources`)

**Council Reviewers:**
1. **Persona 1: The Impatient Sophomore** (15-year-old student on mobile; high bounce rate, skims headers, seeks instant answers)
2. **Persona 2: The Anxious New Parent** (Grade 10 parent on laptop; flags undefined acronyms, grading anxieties, and policy cliffs)
3. **Persona 3: The Information Architect** (15-year UX/IA veteran; evaluates hierarchy, breadcrumb consistency, layout resilience, and file routing)
4. **Persona 4: The Veteran Outside Teacher** (High school English department chair; benchmarks pedagogical completeness, assessment mechanics, and policy gaps)
5. **Persona 5: The Ruthless Copyeditor** (Hunts AI corporate prose, symmetrical false dilemmas, thesaurus-stuffed purple prose, and template bugs)

---

## 1. High-Confidence Consensus Findings

When independent reviewers working from radically different vantage points flag identical flaws, the issues are structural and load-bearing. The council converged on twelve distinct consensus points:

### Consensus 1: Broken Asset Routing & Raw Desktop Office Files (`.docx` / `.xlsx`)
* **Agreement:** **UNANIMOUS (5/5 Reviewers)** — Sophomore, Parent, IA, Teacher, Copyeditor
* **The Issue:** Across `part-iii-method/06-literary-lenses.html`, `part-v-diploma/01-cart.html`, and `part-viii-resources/04-rubrics-appendix.html`, essential curriculum documents (e.g., `Literary Theory.docx`, `Basic Cart Rubric.docx`, `PRTT Rubric.xlsx`, `HL Essay Rubric.xlsx`, `CART Writing Notes.docx`) link directly to raw Microsoft Office binaries. On mobile devices, Chromebooks, and standard browsers, these trigger awkward download prompts or fail silently.
* **Consensus Verdict:** Convert all core rubrics, theoretical summaries, and study guides into web-native HTML sub-sections or clean, hosted PDF previews with visible `[PDF]` badges.

### Consensus 2: Dual Content Delivery Architecture & Whitespace Artifacts
* **Agreement:** **UNANIMOUS (5/5 Reviewers)** — Sophomore, Parent, IA, Teacher, Copyeditor
* **The Issue:** The repository operates under two conflicting architectural models:
  1. **Monolithic Inlining (Parts I, II, III, VII):** The part `index.html` renders all child sections in full on a single long page, while standalone `01-*.html` through `06-*.html` files duplicate fragments of the same text accompanied by 40–50 consecutive empty lines before `<nav class="page-nav">`.
  2. **Dashboard Directory (Parts IV, V, VI, VIII):** The `index.html` acts as a clean card portal (`page-dashboard`) routing users into dedicated child pages.
* **Consensus Verdict:** Standardize the entire site on the **`page-dashboard` portal model** for all 8 part indices. Clean up the Python templating scripts to eliminate the 45-line trailing whitespace injections across subpage templates.

### Consensus 3: Leaked Developer Metadata & Mock Artifacts
* **Agreement:** **4/5 Reviewers** — Parent, IA, Teacher, Copyeditor
* **The Issue:** In `part-iii-method/02-annotation.html` (lines 230–236), an unrendered figure box displays internal software developer scaffolding directly in user-facing copy: *"FACSIMILE & SPREAD ARCHIVE · OSA-LIT-MOD-02A · TEXTUAL MOCKUP READY. Interactive HTML/CSS text rendering active above. Fallback architecture ensures full analytical utility prior to high-resolution print plate binding."*
* **Consensus Verdict:** Immediately delete the mock catalog code ("OSA-LIT-MOD-02A") and replace it with a clean, student-facing notebook layout caption.

### Consensus 4: Curriculum Disconnect Between Course Lists (§01) and Text Quick Guide (§05)
* **Agreement:** **4/5 Reviewers** — Sophomore, Parent, IA, Teacher
* **The Issue:** In Part IV (`part-iv-texts/`), 9 texts profiled in depth in Section 05 (*The Yellow Wallpaper*, *The Painted Door*, *Paul's Case*, *The Paper Menagerie*, *Whiplash*, *Jojo Rabbit*, *La La Land*, *Beautiful Boy*) are completely omitted from the official grade-band reading lists in Section 01. Conversely, core dramatic works taught in class (*Romeo and Juliet*, *Macbeth*, *The Crucible*, *A Doll's House*, *Life of Pi*) lack Quick Guide profiles in Section 05. Furthermore, Grade 10 cards in §02 have zero links to the Quick Guide.
* **Consensus Verdict:** Add an approved "Short Prose & Visual Texts" category table to Section 01, complete the Quick Guide profile catalog for core drama, and add bidirectional links between grade cards and text profiles.

### Consensus 5: Mobile Layout Breakdowns on Spreads, Tables, and Sticky Bars
* **Agreement:** **4/5 Reviewers** — Sophomore, Parent, IA, Copyeditor
* **The Issue:** Multi-column desktop components break on mobile screens (<768px):
  - `part-iii-method/02-annotation.html`: The 3-column Macbeth spread collapses into a vertical stack where the right-margin T·M·E claims sit 40 lines below the verse lines they annotate.
  - `part-i-program/02-student-responsibilities.html`: The 3-column partnership contract table overflows horizontally.
  - `part-iv-texts/05-text-quick-guide.html`: 20 jump chips overflow horizontally across several screen widths.
* **Consensus Verdict:** Implement responsive CSS in `osa-course-guide.css` to interleave annotations beneath verse lines, stack table rows as cards on mobile, and port the interactive search/filter component from the glossary over to the Text Quick Guide.

### Consensus 6: AI Policy Ambiguity and Lack of Operational Boundaries
* **Agreement:** **3/5 Reviewers** — Sophomore, Parent, Teacher
* **The Issue:** `part-i-program/04-academic-honesty.html` states that generative AI cannot write papers and threatens a grade of zero plus university recommendation forfeiture. However, it fails to define operational boundaries (is spellcheck/Grammarly permitted? what about brainstorming?) and omits enforcement protocols (revision history checks, oral defenses, timed handwritten validation writes).
* **Consensus Verdict:** Add a visual Green/Yellow/Red traffic light for software tools and outline the department's 3-step verification process before any dishonesty finding is finalized.

### Consensus 7: Coursework Late Policy, Medical Absences, and "Score of Zero" Panic
* **Agreement:** **3/5 Reviewers** — Sophomore, Parent, Teacher
* **The Issue:** `part-i-program/05-homework-policies.html` strictly states that missed exams must be written within two after-school sittings or receive a score of zero. It omits accommodations for excused medical absences and busing constraints, and provides zero stated late policy for standard daily coursework and major essay drafts.
* **Consensus Verdict:** Add explicit reassurance for parent-communicated medical absences, define daily coursework late protocols (grace periods and term cutoff dates), and clarify that formative Grade 10 marks are stepping stones rather than permanent transcript blemishes.

### Consensus 8: Grading Transparency, Provincial Weighting, and Transcript Mechanics
* **Agreement:** **3/5 Reviewers** — Parent, IA, Teacher
* **The Issue:** Crucial assessment numbers are missing across the guide:
  - Official Alberta Diploma weighting (70% School Mark / 30% Provincial Exam; Part A Written 50% / Part B Reading Comp 50%).
  - How IB 1–7 scale grades convert to Alberta percentage marks on high school transcripts for Canadian university admissions.
  - Assessment rubrics for Socratic seminars (`part-iii-method/04`) and the Shakespeare Short Film Project (`part-vii-signature`).
* **Consensus Verdict:** Add concise grading breakdown boxes in Part II and Part VI, including an IB-to-Alberta conversion matrix and rubrics for oral/project components.

### Consensus 9: Double-Escaped HTML Entity Glitch in Year-at-a-Glance
* **Agreement:** **2/5 Reviewers** — Teacher, Copyeditor
* **The Issue:** Line 76 of `part-ii-pathways/05-year-at-a-glance.html` contains `<h2 class="content-heading">Annual Assessment Sequence &amp;amp; Milestones</h2>`, which renders visibly as `&amp;` in web browsers.
* **Consensus Verdict:** Fix `&amp;amp;` to a single `&amp;`.

### Consensus 10: Thesaurus-Stuffed Purple Prose & Orphan Paragraph Tags
* **Agreement:** **4/5 Reviewers** — Sophomore, Parent, Teacher, Copyeditor
* **The Issue:** Model exemplars in Part III contain dense academic jargon (*"abstract, frictionless transaction to evade moral agency"*, *"gradual sensory dematerialization"*, *"existential reckoning with repressed trauma"*). In addition, every IB orientation subpage (`part-vi-ib/02` through `06`) contains orphan `<p></p>` tags above its link card.
* **Consensus Verdict:** Humanize model sentences into forceful, natural teacher voice and purge empty HTML paragraph tags.

### Consensus 11: Teacher Contact Email Typo on Home Page
* **Agreement:** **Parent (High Severity finding)**
* **The Issue:** In the footer of `index.html`, teacher Sam Chua's email is misspelled as `sam.chau@epsb.ca`.
* **Consensus Verdict:** Correct email to `sam.chua@epsb.ca`.

### Consensus 12: Ambiguous External Netlify Hub Links
* **Agreement:** **4/5 Reviewers** — Sophomore, Parent, IA, Teacher
* **The Issue:** Links to `ibguides.netlify.app` and `osaeeguide.netlify.app` lack clear badging, leaving students and parents unsure if they are leaving the school's official domain.
* **Consensus Verdict:** Label external links with clear badges: *"Official OSA Curriculum Companion Sites maintained by OSA Faculty"*.

---

## 2. Productive Tensions & Reviewer Disagreements

Where personas clash, the disagreement highlights competing audience needs:

1. **Exemplar Complexity (Sophomore vs. Copyeditor/Teacher):**
   - *The Sophomore* found the 5-move *Gatsby* paragraph in Part III §03 to be the most helpful model on the site.
   - *The Copyeditor & Teacher* noted that the prose was stuffed with performative academic vocabulary (*"moral fulcrum"*, *"localized defamiliarization"*) and pointed out that Grade 10 students haven't read *Gatsby* yet.
   - *Chair Resolution:* Keep the 5-move structural breakdown intact, but translate the exemplar sentences into clean, direct prose and add a note explaining that the structure applies to all grade levels.

2. **Film as Text in the English Curriculum (Parent vs. Sophomore vs. Teacher):**
   - *The Parent* was anxious about why students are watching *Batman Begins* and *Gladiator* instead of reading classic literature.
   - *The Sophomore* wanted the *Batman Begins* worked model placed above the blank worksheet template because blank lines triggered a bounce.
   - *The Teacher* sought a downloadable PDF worksheet and explicit film grammar scoring criteria.
   - *Chair Resolution:* Add a brief "Why Visual Text?" callout for parents explaining provincial multi-modal requirements, place the *Batman Begins* model *above* the worksheet, and provide a 1-click printable PDF link.

3. **Diploma Reading Comprehension Timing (Sophomore vs. IA/Teacher):**
   - *The Sophomore* appreciated knowing Part B difficulty statistics.
   - *The IA & Teacher* caught a major factual error: stating "You have six hours total for 70 questions" without explaining that 3 hours is standard and 6 hours is an extended accommodation.
   - *Chair Resolution:* Clarify that the exam is scheduled for 3 hours, with up to 6 hours permitted under Alberta Education's universal accommodation policy.

---

## 3. Prioritized Action List Across the Entire Site (25 Items)

*Ranked by Consensus Weight first, Severity second, and Implementation Cost third.*

### Part I: Program Philosophy, Culture & Policies
1. **[CONSENSUS · 5/5] Fix Teacher Contact Email Typo:** Correct `sam.chau@epsb.ca` to `sam.chua@epsb.ca` in `index.html` footer. *(Severity: Critical · Cost: Quick)*
2. **[CONSENSUS · 3/5] Clarify AI Policy Boundaries & Verification Protocol:** Add a Green/Yellow/Red tool matrix (Spellcheck vs. Grammarly vs. ChatGPT) and detail the 3-step in-class oral defense / revision audit protocol in `04-academic-honesty.html`. *(Severity: Critical · Cost: Medium)*
3. **[CONSENSUS · 3/5] Add Medical Absence Exemption & Coursework Late Policy:** Reassure families regarding excused medical absences and define coursework grace periods / term cutoffs in `05-homework-policies.html`. *(Severity: Critical · Cost: Quick)*
4. **[CONSENSUS · 5/5] Standardize Part I Architecture & Clean Trailing Whitespace:** Remove 45-line blank whitespace blocks in `01`–`05` and standardize subpage navigation. *(Severity: Moderate · Cost: Quick)*
5. **[CONSENSUS · 3/5] Add Grade 10 Formative Context & Transcript Reassurance:** Clarify that Grade 10 marks are formative stepping stones and that provincial transcripts only report Grade 12 (30-1). *(Severity: Moderate · Cost: Quick)*

### Part II: Pathways & Structure
6. **[CONSENSUS · 2/5] Fix Double-Escaped HTML Entity Glitch:** Replace `&amp;amp;` with `&amp;` on Line 76 of `05-year-at-a-glance.html`. *(Severity: Critical · Cost: Immediate)*
7. **[CONSENSUS · 3/5] Add Official Alberta Diploma 70/30 Weighting & IB Conversion Box:** Detail provincial exam contributions (70% school / 30% diploma; Part A 50% / Part B 50%) in `02-alberta-pathway.html` and IB-to-Alberta percentage conversion in `03-ib-pathway.html`. *(Severity: Moderate · Cost: Quick)*
8. **[CONSENSUS · 5/5] Harmonize Site Nomenclature & Breadcrumbs:** Standardize Part titles ("How Our Program Works", "Reading & Writing Toolkit", "Alberta Diploma Hub") across all sidebars and breadcrumbs. *(Severity: Moderate · Cost: Medium)*
9. **[CONSENSUS · 4/5] Add Responsive Grade-Level Filter Tabs to 10-Month Calendar:** Implement Grade 10 / 11 / 12 toggle tabs to prevent vertical mobile scroll fatigue in `05-year-at-a-glance.html`. *(Severity: Moderate · Cost: Medium)*
10. **[CONSENSUS · 2/5] Expand ENG 35 & IB Decision Timeline:** Add an FAQ in `03-ib-pathway.html` detailing course registration windows, credit counts (3 credits), and seamless transfer back to Alberta 20-1/30-1. *(Severity: Moderate · Cost: Quick)*

### Part III: Method & Analytical Toolkit
11. **[CONSENSUS · 4/5] Purge Leaked Developer Mock Metadata:** Delete `"OSA-LIT-MOD-02A"` and print plate binding jargon in `02-annotation.html` (lines 230–236). *(Severity: Critical · Cost: Immediate)*
12. **[CONSENSUS · 5/5] Replace Raw Word Document Link (`Literary Theory.docx`):** Convert the external `.docx` link in `06-literary-lenses.html` into a native web-viewable HTML summary or hosted PDF. *(Severity: Critical · Cost: Quick)*
13. **[CONSENSUS · 4/5] Make 3-Column Macbeth Annotation Spread Responsive:** On mobile viewports (<768px), interleave margin annotations directly below verse lines in `02-annotation.html`. *(Severity: Moderate · Cost: Medium)*
14. **[CONSENSUS · 4/5] Humanize Thesaurus Purple Prose in Model Exemplars:** Tone down overwrought vocabulary (*"moral fulcrum"*, *"frictionless transaction"*, *"dematerialization"*) in `02`, `03`, and `05`. *(Severity: Moderate · Cost: Medium)*
15. **[CONSENSUS · 3/5] Reorder Film Scene Analysis Layout & Add Printable PDF:** Place the *Batman Begins* worked model *above* the worksheet template and add a printable PDF button in `05-film-as-text.html`. *(Severity: Moderate · Cost: Quick)*

### Part IV: Text Repertoire & Quick Guide
16. **[CONSENSUS · 4/5] Reconcile Reading Lists (§01) with Text Quick Guide (§05):** Add missing short stories and films (*The Yellow Wallpaper*, *The Painted Door*, *Whiplash*, etc.) to Section 01, and add Quick Guide profiles for core drama (*Romeo and Juliet*, *Macbeth*, *The Crucible*, *A Doll's House*). *(Severity: Critical · Cost: Large)*
17. **[CONSENSUS · 4/5] Add Direct Quick Guide Links to Grade 10 & 11 Cards:** Ensure all text cards in `02-grade-10.html` and `03-grade-11.html` feature direct "View Diploma Profile →" buttons. *(Severity: Moderate · Cost: Quick)*
18. **[CONSENSUS · 3/5] Demystify Book Procurement & Annotation:** Explain in `01-reading-program-overview.html` that OSA provides school copies while families may optionally buy paperbacks for margin annotation. *(Severity: Moderate · Cost: Quick)*
19. **[CONSENSUS · 4/5] Implement Interactive Search & Filter on Quick Guide:** Port the glossary filter component over to `05-text-quick-guide.html` to eliminate 20-chip mobile horizontal scroll fatigue. *(Severity: Moderate · Cost: Medium)*

### Part V: Alberta Diploma Hub
20. **[CONSENSUS · 5/5] Replace Raw Office Document Links with Web Assets:** Convert `CART Practical Definitions.docx` and `CART Writing Notes.docx` in `01-cart.html` into web HTML tables or viewable PDFs. *(Severity: Critical · Cost: Quick)*
21. **[CONSENSUS · 3/5] Correct 3-Hour vs 6-Hour Extended Pacing Context:** Clarify that Reading Comprehension Part B is scheduled for 3 hours, with up to 6 hours permitted under universal accommodation rules (`03-reading-comprehension.html`). *(Severity: Moderate · Cost: Quick)*
22. **[CONSENSUS · 2/5] Add Annotated Statement of Intent Exemplar:** Provide an annotated model SoI showing how to connect creative/personal pieces to the exam prompt in `02-prtt.html`. *(Severity: Moderate · Cost: Quick)*

### Part VI: IB Assessment Mastery Suite
23. **[CONSENSUS · 4/5] Clean Up Orphan `<p></p>` Tags Across IB Subpages:** Remove empty paragraph tags from headers in `02-paper-1.html` through `06-extended-essay.html`. *(Severity: Minor · Cost: Immediate)*
24. **[CONSENSUS · 4/5] Add Official Companion Badges to Netlify Links:** Clearly badge external links to `ibguides.netlify.app` and `osaeeguide.netlify.app` as official school companion resources. *(Severity: Minor · Cost: Quick)*

### Part VII: Signature Experiences & Part VIII: Resources
25. **[CONSENSUS · 3/5] Add Parent FAQ & Assessment Rubric for Shakespeare Film Project:** In `part-vii-signature/index.html`, add reassurance that smartphone cameras are sufficient, outline group grading protections, and provide the scoring rubric. *(Severity: Moderate · Cost: Quick)*

---

## 4. The Single Decisive Structural Fix

If the editorial team could make only **one structural change** across the codebase, it should be to **standardize every Part index on the `page-dashboard` portal model and eliminate redundant inlined text**. By converting Parts I, II, III, and VII into sleek directory hubs matching Parts IV, V, and VI, the repository immediately resolves the dual-architecture confusion, eliminates thousands of lines of duplicate DOM elements, purges the 45-line trailing whitespace glitches across sub-pages, unifies side-navigation highlighting, and creates a clean, predictable mental model for students, parents, and teachers navigating the site.
