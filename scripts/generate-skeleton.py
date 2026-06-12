#!/usr/bin/env python3
"""Generate course guide skeleton pages with content placeholders.

After regenerating, re-apply drafted content:
  python apply-content.py
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PARTS = [
    {
        "id": "part-i",
        "roman": "I",
        "title": "Our ELA Program",
        "folder": "part-i-program",
        "audience": ["All audiences", "Print core"],
        "dek": "Philosophy, responsibilities, feedback culture, and classroom policies — the parent-facing foundation of the guide.",
        "sections": [
            {
                "num": "01",
                "slug": "program-philosophy",
                "title": "Program Philosophy & Approach",
                "dek": "Why ELA at OSA is skills-based, feedback-driven, and built for academic risk-taking.",
                "outline": [
                    "Opening statement on learning for learning",
                    "Skills-based course framing",
                    "Teacher support vs student ownership",
                    "Connection to university preparatory mission",
                ],
                "blocks": [
                    {"type": "Prose", "print": "Full", "heading": "General approach", "note": "Synthesize the FAQ general approach and course handout philosophy into 2–3 short paragraphs.", "source": "Context Documents/OSA FAQ English.pdf · Context Documents/2. Course Handout.pdf"},
                    {"type": "Prose", "print": "Full", "heading": "What success looks like", "note": "Describe growth through practice, feedback, and revision — not content memorization.", "source": "Context Documents/OSA FAQ English.pdf · Context Documents/-1 ELA program of studies.docx"},
                    {"type": "Callout", "print": "Full", "heading": "For parents", "note": "Short boxed note on how to support without doing the work — ties to FAQ engagement section.", "source": "Context Documents/OSA FAQ English.pdf § Engagement"},
                    {"type": "Table", "print": "Summary", "heading": "Program promises", "note": "3-column table: We believe / Students will / Families can expect.", "source": "Original synthesis from FAQ + Program of Studies"},
                ],
            },
            {
                "num": "02",
                "slug": "student-responsibilities",
                "title": "Student Responsibilities",
                "dek": "What students must do to succeed in a skills-based ELA classroom.",
                "outline": [
                    "Attendance and preparation",
                    "Engagement and participation",
                    "Ownership of missed work",
                    "Self-advocacy expectations",
                ],
                "blocks": [
                    {"type": "List", "print": "Full", "heading": "Core responsibilities", "note": "Bulleted list from FAQ student responsibilities — attendance, preparation, discussion, class time, missed assessments, self-advocacy.", "source": "Context Documents/OSA FAQ English.pdf § Student Responsibilities"},
                    {"type": "Prose", "print": "Full", "heading": "Google Classroom norms", "note": "Use assigned workspace, not personal docs; parents can request access.", "source": "Context Documents/OSA FAQ English.pdf § Google Classroom"},
                    {"type": "Diagram", "print": "Optional", "heading": "Student ↔ teacher partnership", "note": "Simple visual: what teachers provide vs what students must bring.", "source": "Original"},
                ],
            },
            {
                "num": "03",
                "slug": "feedback-culture",
                "title": "Feedback Culture",
                "dek": "How we give feedback, how students should receive it, and how it feeds forward.",
                "outline": [
                    "Constructive feedback purpose",
                    "24-hour processing expectation",
                    "Applying feedback to future work",
                    "Asking for clarification",
                ],
                "blocks": [
                    {"type": "Prose", "print": "Full", "heading": "Receiving feedback", "note": "Full FAQ feedback section — spirit, consideration, processing time, ownership, application.", "source": "Context Documents/OSA FAQ English.pdf § Receiving Feedback"},
                    {"type": "Callout", "print": "Full", "heading": "Asking better questions", "note": "Why 'Is this good?' is less useful than criterion-specific questions.", "source": "Context Documents/OSA FAQ English.pdf § What to do to get better"},
                    {"type": "Examples", "print": "Summary", "heading": "Weak vs strong feedback requests", "note": "Side-by-side student questions — modeled on ibguides bad/good pattern.", "source": "Original"},
                ],
            },
            {
                "num": "04",
                "slug": "academic-honesty",
                "title": "Academic Honesty & AI",
                "dek": "Integrity expectations, plagiarism, cheating, and responsible AI use.",
                "outline": [
                    "Plagiarism and cheating definitions",
                    "Consequences",
                    "AI use policy",
                    "Citation expectations",
                ],
                "blocks": [
                    {"type": "Prose", "print": "Full", "heading": "Academic honesty policy", "note": "FAQ academic honesty section — plagiarism, cheating, consequences for references.", "source": "Context Documents/OSA FAQ English.pdf § Academic Honesty"},
                    {"type": "Prose", "print": "Full", "heading": "AI policy", "note": "Same rules apply; ideas must be student's own; cite referenced work.", "source": "Context Documents/OSA FAQ English.pdf § Academic Honesty"},
                    {"type": "Link", "print": "QR", "heading": "MLA citation quick reference", "note": "Embed or link Basic MLA Citation.png.", "source": "Guides/Basic MLA Citation.png"},
                ],
            },
            {
                "num": "05",
                "slug": "homework-policies",
                "title": "Homework, Missed Work & Replacements",
                "dek": "Homework expectations, exam recovery, and how replacement opportunities work.",
                "outline": [
                    "Homework and reading at home",
                    "Missed assessment protocol",
                    "Tuesday/Friday exam sittings",
                    "Replacement opportunities (no preset replacements)",
                ],
                "blocks": [
                    {"type": "Prose", "print": "Full", "heading": "Homework expectations", "note": "Class time vs take-home work; organization and time management.", "source": "Context Documents/OSA FAQ English.pdf § Homework"},
                    {"type": "Prose", "print": "Full", "heading": "Missed assessments", "note": "Student responsibility; after-school exam sittings; two-sitting rule.", "source": "Context Documents/OSA FAQ English.pdf § Missed Assessments"},
                    {"type": "Callout", "print": "Full", "heading": "Replacement opportunities", "note": "Skills-based growth model — no preset replacement exams; teacher discretion.", "source": "Context Documents/OSA FAQ English.pdf § Replacement Opportunities"},
                ],
            },
        ],
    },
    {
        "id": "part-ii",
        "roman": "II",
        "title": "Pathways · Alberta & IB",
        "folder": "part-ii-pathways",
        "audience": ["All audiences", "Print core"],
        "dek": "Shared core, diploma preparation for all students, and what the IB layer adds.",
        "sections": [
            {
                "num": "01",
                "slug": "shared-core",
                "title": "Shared ELA Core",
                "dek": "What every OSA English student experiences regardless of pathway.",
                "outline": ["Grades 10–12 progression", "Shared texts and skills", "Alberta -1 diploma as baseline for all"],
                "blocks": [
                    {"type": "Diagram", "print": "Full", "heading": "One program, two doors", "note": "Pathway diagram — shared core, Alberta diploma (all), IB HL layer (elective).", "source": "Original · Context Documents/OSA FAQ English.pdf"},
                    {"type": "Prose", "print": "Full", "heading": "All students, Alberta Diploma", "note": "FAQ: all students prepare for Alberta Education English Diploma in grade 12.", "source": "Context Documents/OSA FAQ English.pdf § Differences Between -1 and IB"},
                ],
            },
            {
                "num": "02",
                "slug": "alberta-pathway",
                "title": "Alberta Diploma Pathway",
                "dek": "Major Alberta assessments every student prepares for.",
                "outline": ["CART overview", "PRTT overview", "Reading Comprehension overview", "When each is practiced"],
                "blocks": [
                    {"type": "Table", "print": "Full", "heading": "Alberta major assessments", "note": "Assessment / format / when practiced / link to Part V section.", "source": "Context Documents/OSA FAQ English.pdf § Alberta Education"},
                    {"type": "Link", "print": "Summary", "heading": "Part V hub link", "note": "Cross-link to Alberta Diploma Hub for full method and rubrics.", "source": "part-v-diploma/"},
                ],
            },
            {
                "num": "03",
                "slug": "ib-pathway",
                "title": "IB HL Pathway",
                "dek": "Added requirements, timing, and relationship to Alberta preparation.",
                "outline": ["ENG 35 timing", "Four HL assessments + EE", "Student responsibility for IB deadlines", "Coordinator confirmation note"],
                "blocks": [
                    {"type": "Table", "print": "Full", "heading": "IB assessment map", "note": "Component / format / weight / grade year / due window — from IB context doc.", "source": "Guides/IB/IB-ELA-Course-Guide-Context.md · OSA FAQ"},
                    {"type": "Prose", "print": "Full", "heading": "IB vs -1 in practice", "note": "Class time dedicated but student owns completion and hand-in.", "source": "Context Documents/OSA FAQ English.pdf"},
                    {"type": "Link", "print": "QR", "heading": "Full IB preparation", "note": "Portal cards linking to ibguides.netlify.app and osaeeguide.netlify.app.", "source": "External · Part VI"},
                ],
            },
            {
                "num": "04",
                "slug": "organising-principles",
                "title": "Organising Principles · Distinction Table",
                "dek": "Topic, theme, portable observation, guiding question, global issue, line of inquiry, research question.",
                "outline": ["Why distinctions matter", "Full comparison table", "Common import errors", "Teaching when each applies"],
                "blocks": [
                    {"type": "Table", "print": "Full", "heading": "Distinction table", "note": "Label / what it is / problem if confused — from IB context doc §2.", "source": "Guides/IB/IB-ELA-Course-Guide-Context.md"},
                    {"type": "Table", "print": "Full", "heading": "Wrong moves to avoid", "note": "Oral ≠ Paper 2; HL Essay ≠ theme essay; etc.", "source": "Guides/IB/IB-ELA-Course-Guide-Context.md §10"},
                    {"type": "Callout", "print": "Full", "heading": "Print priority", "note": "This table belongs in the family print edition — prevents years of imported structures.", "source": "Original"},
                ],
            },
            {
                "num": "05",
                "slug": "year-at-a-glance",
                "title": "Year at a Glance",
                "dek": "Grade-by-grade focus areas across both pathways.",
                "outline": ["Grade 10 focus", "Grade 11 focus (ENG 35, Oral, HL Essay)", "Grade 12 focus (diploma exams)", "Course-long vs exam-prep phases"],
                "blocks": [
                    {"type": "Table", "print": "Full", "heading": "Three time-scales", "note": "Course-long / pre-assessment / assessment day — from IB context doc.", "source": "Guides/IB/IB-ELA-Course-Guide-Context.md §3"},
                    {"type": "Table", "print": "Full", "heading": "Integration by course phase", "note": "Early / mid / oral window / HL Essay / exam prep / EE parallel.", "source": "Guides/IB/IB-ELA-Course-Guide-Context.md §3"},
                    {"type": "Timeline", "print": "Full", "heading": "Assessment calendar", "note": "Visual timeline: HL Essay, Oral, Paper 1, Paper 2, Alberta diploma — by month.", "source": "OSA FAQ · course outlines"},
                ],
            },
        ],
    },
    {
        "id": "part-iii",
        "roman": "III",
        "title": "How We Read & Write",
        "folder": "part-iii-method",
        "audience": ["Students", "Print core"],
        "dek": "Shared analytical method across grades, texts, and both assessment pathways.",
        "sections": [
            {
                "num": "01",
                "slug": "analytical-contract",
                "title": "The Analytical Contract",
                "dek": "Technique + moment + effect — the central move across every assessment.",
                "outline": ["Description vs craft analysis", "Macro vs micro choices", "T·M·E micro-claims", "Technique bingo warning"],
                "blocks": [
                    {"type": "Prose", "print": "Full", "heading": "Central analytical move", "note": "Pull quote and explanation from IB context — technique without effect is feature-spotting.", "source": "Guides/IB/IB-ELA-Course-Guide-Context.md · Context Documents/New Approach to Texts 2025.docx"},
                    {"type": "Diagram", "print": "Full", "heading": "Macro ↔ micro", "note": "Visual showing how sentence-level choices reinforce structural patterns.", "source": "Guides/IB/IB-ELA-Course-Guide-Context.md"},
                    {"type": "Link", "print": "QR", "heading": "Authorial choice checklist", "note": "Link to ibguides authorial-choice-checklist.html as shared tool.", "source": "ibguides.netlify.app"},
                ],
            },
            {
                "num": "02",
                "slug": "annotation",
                "title": "Annotation Habits",
                "dek": "What margin work should produce — claims, not highlight colour.",
                "outline": ["Annotation checklist", "Micro-claim production", "Evidence banking", "Form-specific first pass"],
                "blocks": [
                    {"type": "Checklist", "print": "Full", "heading": "Annotation checklist", "note": "Embed In action/Annotation Checklist.docx as printable checklist.", "source": "In action/Annotation Checklist.docx"},
                    {"type": "Prose", "print": "Full", "heading": "How to analyze a passage", "note": "Condensed method from context document.", "source": "Context Documents/How to analyze a literary passage.docx"},
                    {"type": "Image", "print": "Optional", "heading": "Sample annotated page", "note": "Placeholder for teacher model — margin claims visible.", "source": "In action/ (to be selected)"},
                ],
            },
            {
                "num": "03",
                "slug": "paragraph-architecture",
                "title": "Paragraph Architecture",
                "dek": "The five-move paragraph used across CART, IB written work, and coursework.",
                "outline": ["Five moves defined", "Claim → technique → effect → evaluation → link", "Compression under time pressure", "Weak vs strong models"],
                "blocks": [
                    {"type": "Diagram", "print": "Full", "heading": "Five-move paragraph", "note": "Numbered flow diagram — from IB context doc.", "source": "Guides/IB/IB-ELA-Course-Guide-Context.md §2"},
                    {"type": "Examples", "print": "Summary", "heading": "Weak vs strong topic sentences", "note": "Placeholder for modeled rewrites.", "source": "Guides/Alberta Diploma · IB guides exemplars"},
                    {"type": "Image", "print": "Full", "heading": "CART arc diagram", "note": "Embed In action/Arc of the CART.JPG — transformation arc visual.", "source": "In action/Arc of the CART.JPG"},
                ],
            },
            {
                "num": "04",
                "slug": "discussion",
                "title": "Discussion Guidelines",
                "dek": "How we run classroom talk — preparation, participation, and purposeful engagement.",
                "outline": ["Discussion norms", "Preparation expectations", "Building on peers' ideas", "Connection to retention"],
                "blocks": [
                    {"type": "Checklist", "print": "Full", "heading": "Classroom discussion guidelines", "note": "Full content from In action doc.", "source": "In action/Classroom Discussion Guidelines.docx"},
                    {"type": "Prose", "print": "Summary", "heading": "Why discussion matters", "note": "Tie to FAQ 'doubling down on participation' and study partners.", "source": "Context Documents/OSA FAQ English.pdf § Engagement"},
                ],
            },
            {
                "num": "05",
                "slug": "film-as-text",
                "title": "Film as Text",
                "dek": "Film terminology, scene analysis, and reading moving image as literary craft.",
                "outline": ["Film study terminology", "Scene analysis framework", "Connection to festival and diploma film texts", "Sample assignment pointer"],
                "blocks": [
                    {"type": "Glossary", "print": "Full", "heading": "Film study terminology", "note": "From In action/Film Study Terminology.docx.", "source": "In action/Film Study Terminology.docx"},
                    {"type": "Worksheet", "print": "Full", "heading": "Individual film scene analysis", "note": "Template structure from In action doc.", "source": "In action/Individual Film Scene Analysis.docx"},
                    {"type": "Prose", "print": "Summary", "heading": "Film texts in program", "note": "List diploma/film texts from Text Quick Guide — Blindspotting, La La Land, etc.", "source": "Texts/OSA English Diploma Text Quick Guide (1).pdf"},
                ],
            },
            {
                "num": "06",
                "slug": "literary-lenses",
                "title": "Literary Lenses · Reference",
                "dek": "Condensed overview of critical approaches we reference in class — not a full theory course.",
                "outline": ["When lenses are introduced", "One-page lens summary", "Using lenses without lens bingo"],
                "blocks": [
                    {"type": "Table", "print": "Summary", "heading": "Major critics and movements", "note": "Condensed from Literary Theory doc — 1 page max for print.", "source": "Context Documents/Literary Theory_ Major Critics and Movements.docx"},
                    {"type": "Callout", "print": "Summary", "heading": "Scope note", "note": "Full theory doc stays teacher reference; guide gets practical summary only.", "source": "Original"},
                ],
            },
        ],
    },
    {
        "id": "part-iv",
        "roman": "IV",
        "title": "Texts & Reading Program",
        "folder": "part-iv-texts",
        "audience": ["Students", "Print reference"],
        "dek": "Grade-band reading lists and text profiles for diploma-ready reading.",
        "sections": [
            {
                "num": "01",
                "slug": "reading-program-overview",
                "title": "Reading Program Overview",
                "dek": "How texts are selected, what varies by teacher, and how the list updates.",
                "outline": ["Selection philosophy", "Short stories and poems", "Film notation", "Alternative reading options", "Classroom libraries"],
                "blocks": [
                    {"type": "Prose", "print": "Full", "heading": "How the reading list works", "note": "FAQ caveats — not every text every year, teacher selection, subject to change.", "source": "Context Documents/OSA FAQ English.pdf § Reading List"},
                    {"type": "Table", "print": "Full", "heading": "Alternative reading options", "note": "Extension list from FAQ.", "source": "Context Documents/OSA FAQ English.pdf"},
                    {"type": "Callout", "print": "Summary", "heading": "Classroom libraries", "note": "Rooms 209 and 212 — additional reading.", "source": "Context Documents/OSA FAQ English.pdf"},
                ],
            },
            {
                "num": "02",
                "slug": "grade-10",
                "title": "Grade 10 Texts",
                "dek": "Core and optional texts commonly taught in grade 10.",
                "outline": ["Grade 10 list from FAQ", "Text profile cards per major work", "Skills focus for the year"],
                "blocks": [
                    {"type": "Table", "print": "Full", "heading": "Grade 10 reading list", "note": "Romeo and Juliet, Life of Pi, The Alchemist, films — from FAQ.", "source": "Context Documents/OSA FAQ English.pdf"},
                    {"type": "Card grid", "print": "Per text", "heading": "Text profile placeholders", "note": "One card per major text: title, genre, skills focus, link to full profile if in Quick Guide.", "source": "Texts/ · FAQ"},
                    {"type": "Placeholder", "print": "—", "heading": "Romeo and Juliet profile", "note": "Transformation arc, themes, CART potential, common mistakes — if taught for analysis.", "source": "To be written or pulled from unit materials"},
                    {"type": "Placeholder", "print": "—", "heading": "Life of Pi profile", "note": "Quick Guide entry if applicable; otherwise stub.", "source": "Texts/OSA English Diploma Text Quick Guide (1).pdf"},
                ],
            },
            {
                "num": "03",
                "slug": "grade-11",
                "title": "Grade 11 Texts",
                "dek": "Texts commonly taught in grade 11 including ENG 35 IB window.",
                "outline": ["Grade 11 list", "IB text profile expectations", "Works useful for Oral / HL Essay pairing"],
                "blocks": [
                    {"type": "Table", "print": "Full", "heading": "Grade 11 reading list", "note": "Macbeth, Persepolis, Gatsby, Crucible, Doll's House, etc.", "source": "Context Documents/OSA FAQ English.pdf"},
                    {"type": "Card grid", "print": "Per text", "heading": "Text profile placeholders", "note": "Cards for Gatsby, Persepolis, Macbeth, Outsider — link to Quick Guide pages.", "source": "Texts/OSA English Diploma Text Quick Guide (1).pdf"},
                    {"type": "Link", "print": "QR", "heading": "IB Text Profile tool", "note": "Link to ibguides Paper 2 text profile template for course-long observations.", "source": "ibguides.netlify.app"},
                ],
            },
            {
                "num": "04",
                "slug": "grade-12",
                "title": "Grade 12 Texts",
                "dek": "Diploma-year texts with full Quick Guide profile depth.",
                "outline": ["Grade 12 list", "CART-ready profiles", "Diploma topic clusters", "Key quotes and common mistakes"],
                "blocks": [
                    {"type": "Table", "print": "Full", "heading": "Grade 12 reading list", "note": "Hamlet, TTC, Kite Runner, Salesman, etc.", "source": "Context Documents/OSA FAQ English.pdf"},
                    {"type": "Card grid", "print": "Per text", "heading": "Full Quick Guide profiles", "note": "One expandable section per text: Hamlet, Gatsby, OTRR, TTC, Blindspotting, Born a Crime, Kitchen, Salesman…", "source": "Texts/OSA English Diploma Text Quick Guide (1).pdf"},
                    {"type": "Placeholder", "print": "Full", "heading": "Hamlet — sample profile structure", "note": "Genre, CART character, transformation arc, UHT, theme clusters, topic approaches, key quotes, common mistakes.", "source": "Texts/OSA English Diploma Text Quick Guide (1).pdf pp. 2–3"},
                    {"type": "Placeholder", "print": "Full", "heading": "[Additional text] profile", "note": "Repeat profile template for each Quick Guide text — 20+ placeholders.", "source": "Texts/OSA English Diploma Text Quick Guide (1).pdf"},
                ],
            },
            {
                "num": "05",
                "slug": "text-quick-guide",
                "title": "Diploma Text Quick Guide",
                "dek": "Full CART-ready profiles for all twenty texts in the Quick Guide.",
                "outline": ["Profile index", "Transformation arcs", "Topic clusters", "Approach ideas", "Key quotes", "Common mistakes"],
                "blocks": [
                    {"type": "Profiles", "print": "Full", "heading": "All Quick Guide text profiles", "note": "Twenty texts — auto-rendered from Text Quick Guide PDF.", "source": "Texts/OSA English Diploma Text Quick Guide (1).pdf"},
                ],
            },
        ],
    },
    {
        "id": "part-v",
        "roman": "V",
        "title": "Alberta Diploma Hub",
        "folder": "part-v-diploma",
        "audience": ["All students", "Print core"],
        "dek": "CART, PRTT, and Reading Comprehension — methods, rubrics, and exemplars.",
        "sections": [
            {
                "num": "01",
                "slug": "cart",
                "title": "Critical Analytical Response to Text (CART)",
                "dek": "Thesis-driven literary analysis — the flagship Alberta writing assessment.",
                "outline": ["What CART asks", "Transformation arc", "Thesis and topic sentences", "Rubric criteria", "Exemplars", "Study guide"],
                "blocks": [
                    {"type": "Prose", "print": "Full", "heading": "What CART is really asking", "note": "FAQ + CART Writing Notes overview.", "source": "Guides/Alberta Diploma/Critical Analytical Writing/-1 CART Writing Notes (…).docx"},
                    {"type": "Image", "print": "Full", "heading": "Arc of the CART", "note": "In action/Arc of the CART.JPG.", "source": "In action/Arc of the CART.JPG"},
                    {"type": "Image", "print": "Optional", "heading": "Brainstorming & thesis attempts", "note": "OTRR CART brainstorming + thesis attempts JPGs as worked examples.", "source": "In action/OTRR CART brainstorming.JPG · OTRR CART Thesis Attempts.JPG"},
                    {"type": "Table", "print": "Full", "heading": "CART rubric summary", "note": "Condensed criteria from Basic Cart Rubric + CART Rubric Practical Definitions.", "source": "Rubrics/Basic Cart Rubric.docx · Rubrics/CART Rubric Practical Definitions.docx"},
                    {"type": "Gallery", "print": "Link", "heading": "CART exemplars", "note": "Links/embeds to 2019–2024 exemplar PDFs in Guides/Alberta Diploma/…/Exemplars/.", "source": "Guides/Alberta Diploma/Critical Analytical Writing/Exemplars/"},
                    {"type": "Link", "print": "QR", "heading": "Diploma exam study guide", "note": "ELA 30-1 Diploma Exam Study Guide PDF.", "source": "Guides/Alberta Diploma/Critical Analytical Writing/"},
                ],
            },
            {
                "num": "02",
                "slug": "prtt",
                "title": "Personal Response to Text (PRTT)",
                "dek": "Personal, creative, or analytical response with a clear through-line.",
                "outline": ["PRTT format options", "Rubric overview", "Exemplar levels", "Video walkthrough link"],
                "blocks": [
                    {"type": "Prose", "print": "Full", "heading": "PRTT writing notes", "note": "From -1 PRTT Writing Notes.docx.", "source": "Guides/Alberta Diploma/Personal Response Writing/-1 PRTT Writing Notes.docx"},
                    {"type": "Table", "print": "Full", "heading": "PRTT rubric summary", "note": "From PRTT Rubric for Printing / xlsx.", "source": "Rubrics/PRTT Rubric.xlsx · Guides/…/PRTT Rubric for Printing…"},
                    {"type": "Gallery", "print": "Link", "heading": "PRTT exemplar — all levels", "note": "PRTT Exemplar - All Levels.pdf.", "source": "Guides/Alberta Diploma/Personal Response Writing/"},
                    {"type": "Video", "print": "QR", "heading": "PRTT format walkthrough", "note": "Embed or QR to PRTT Format - All Levels.mp4.", "source": "Guides/Alberta Diploma/Personal Response Writing/PRTT Format - All Levels.mp4"},
                ],
            },
            {
                "num": "03",
                "slug": "reading-comprehension",
                "title": "Reading Comprehension",
                "dek": "Diploma multiple-choice comprehension across forms and visual texts.",
                "outline": ["Test format", "Question types", "Study strategies", "Practice resources"],
                "blocks": [
                    {"type": "Prose", "print": "Full", "heading": "What the test assesses", "note": "FAQ reading comprehension section.", "source": "Context Documents/OSA FAQ English.pdf"},
                    {"type": "Link", "print": "Full", "heading": "Study guide", "note": "ELA 30-1 Diploma Exam Study Guide — Reading Comprehension folder.", "source": "Guides/Alberta Diploma/Reading Comprehension/"},
                    {"type": "Link", "print": "Summary", "heading": "Practice resources", "note": "Solaro, Alberta Exam Bank — from FAQ resources.", "source": "Context Documents/OSA FAQ English.pdf § Extra Resources"},
                ],
            },
            {
                "num": "04",
                "slug": "exemplar-index",
                "title": "CART & PRTT Exemplar Index",
                "dek": "Alberta Standards exemplars, level codes, and PRTT walkthrough videos.",
                "outline": ["How to use exemplars", "Level codes", "CART catalog", "PRTT walkthroughs"],
                "blocks": [
                    {"type": "Prose", "print": "Full", "heading": "How to use diploma exemplars", "note": "Study method — predict level, compare pairs, steal structure not sentences.", "source": "Guides/Alberta Diploma/Critical Analytical Writing/Exemplars/"},
                    {"type": "Table", "print": "Full", "heading": "Alberta writing level codes", "note": "E, PF, S, L, P with score and what to look for.", "source": "Rubrics/Basic Cart Rubric.docx · PRTT Rubric for Printing.docx"},
                    {"type": "Gallery", "print": "Link", "heading": "CART exemplar catalog (2019–2024)", "note": "Six PDFs with topics and study pairs.", "source": "Guides/Alberta Diploma/Critical Analytical Writing/Exemplars/"},
                    {"type": "Video", "print": "Full", "heading": "PRTT walkthroughs", "note": "Format, exemplar, and rubric videos embedded on page.", "source": "Guides/Alberta Diploma/Personal Response Writing/PRTT Format - All Levels.mp4 · PRTT Exemplar - All Levels.mp4 · PRTT Rubric Walkthrough - All Levels.mp4"},
                ],
            },
        ],
    },
    {
        "id": "part-vi",
        "roman": "VI",
        "title": "IB Orientation",
        "folder": "part-vi-ib",
        "audience": ["IB students", "Print summary"],
        "dek": "One-page orientations per component — full preparation at ibguides.netlify.app.",
        "sections": [
            {
                "num": "01",
                "slug": "ib-overview",
                "title": "IB Assessment Overview",
                "dek": "Map, weightings, shared method, and where full guides live.",
                "outline": ["HL assessment map", "Three-step method", "Course-long vs exam prep", "Text reuse rule", "Links to mastery suite"],
                "blocks": [
                    {"type": "Table", "print": "Full", "heading": "HL assessment map", "note": "Component / format / marks / weight — from IB context doc.", "source": "Guides/IB/IB-ELA-Course-Guide-Context.md §1"},
                    {"type": "Prose", "print": "Summary", "heading": "One method, three steps", "note": "Read for technique · Build argument · Use tools.", "source": "Guides/IB/IB-ELA-Course-Guide-Context.md"},
                    {"type": "Portal", "print": "QR", "heading": "IB guide portal", "note": "Reuse hub ib-portal card grid — links to all external guides.", "source": "ibguides.netlify.app · osaeeguide.netlify.app"},
                ],
            },
            {
                "num": "02",
                "slug": "paper-1",
                "title": "Paper 1 · Orientation",
                "dek": "Guided literary analysis — two unseen texts, two guiding questions.",
                "outline": ["What it's asking", "Criteria A–D at a glance", "Common ceiling patterns", "When in the year", "QR to full guide"],
                "blocks": [
                    {"type": "At a glance", "print": "Full", "heading": "Assessment snapshot", "note": "40 marks · 2h 15m · 35% · two unseen texts.", "source": "Guides/IB/IB-ELA-Course-Guide-Context.md §4"},
                    {"type": "Prose", "print": "Summary", "heading": "What Paper 1 is really asking", "note": "2–3 sentences + myths list (abbreviated).", "source": "Guides/IB/IB-ELA-Course-Guide-Context.md §4"},
                    {"type": "Table", "print": "Summary", "heading": "Criteria A–D", "note": "Criterion / focus / common loss.", "source": "Guides/IB/IB-ELA-Course-Guide-Context.md"},
                    {"type": "Link", "print": "QR", "heading": "Full Paper 1 guide", "note": "ibguides.netlify.app/Paper 1/ — 10 sections, tools, exemplars.", "source": "https://ibguides.netlify.app/Paper%201/"},
                ],
            },
            {
                "num": "03",
                "slug": "paper-2",
                "title": "Paper 2 · Orientation",
                "dek": "Comparative essay — two studied works, one prompt.",
                "outline": ["Portable observations", "Text profiles + matrix", "Block essay trap", "QR to full guide"],
                "blocks": [
                    {"type": "At a glance", "print": "Full", "heading": "Assessment snapshot", "note": "30 marks · 1h 45m · 25% · comparative.", "source": "Guides/IB/IB-ELA-Course-Guide-Context.md §5"},
                    {"type": "Prose", "print": "Summary", "heading": "Course-long prep", "note": "Text profiles from day one; matrix pre-exam; 10-minute planning ritual.", "source": "Guides/IB/IB-ELA-Course-Guide-Context.md §5"},
                    {"type": "Link", "print": "QR", "heading": "Full Paper 2 guide", "note": "ibguides.netlify.app/Paper 2/", "source": "https://ibguides.netlify.app/Paper%202/"},
                ],
            },
            {
                "num": "04",
                "slug": "oral",
                "title": "Individual Oral · Orientation",
                "dek": "Global issue · two works · 10 + 5 minutes.",
                "outline": ["Global issue three properties", "Pivot sentence", "Extract rules", "QR to full guide"],
                "blocks": [
                    {"type": "At a glance", "print": "Full", "heading": "Assessment snapshot", "note": "40 marks · 15 min · 20% · by May grade 11.", "source": "OSA FAQ · IB context doc"},
                    {"type": "Prose", "print": "Summary", "heading": "Global issue ≠ theme label", "note": "Mechanism-based; three IB properties.", "source": "Guides/IB/IB-ELA-Course-Guide-Context.md §6"},
                    {"type": "Link", "print": "QR", "heading": "Full Oral guide", "note": "ibguides.netlify.app/Oral/", "source": "https://ibguides.netlify.app/Oral/"},
                ],
            },
            {
                "num": "05",
                "slug": "hl-essay",
                "title": "HL Essay · Orientation",
                "dek": "Line of inquiry · one work · 1,200–1,500 words.",
                "outline": ["LOI definition", "Supervisor sessions", "Evidence bank", "QR to full guide"],
                "blocks": [
                    {"type": "At a glance", "print": "Full", "heading": "Assessment snapshot", "note": "20 marks · 20% · ENG 35 window.", "source": "OSA FAQ · IB context doc"},
                    {"type": "Prose", "print": "Summary", "heading": "Line of inquiry", "note": "Focused, arguable — not a title or theme label.", "source": "Guides/IB/IB-ELA-Course-Guide-Context.md §7"},
                    {"type": "Link", "print": "QR", "heading": "Full HL Essay guide", "note": "ibguides.netlify.app/HL Essay/", "source": "https://ibguides.netlify.app/HL%20Essay/"},
                ],
            },
            {
                "num": "06",
                "slug": "extended-essay",
                "title": "Extended Essay · Orientation",
                "dek": "Diploma core — criteria A–E, RPF, English literary layer.",
                "outline": ["EE Foundation first", "English EE layer", "Research question vs topic", "QR to osaeeguide"],
                "blocks": [
                    {"type": "At a glance", "print": "Full", "heading": "Assessment snapshot", "note": "4,000 words · criteria A–E · bonus points with TOK.", "source": "Guides/IB/IB-ELA-Course-Guide-Context.md §8–9"},
                    {"type": "Prose", "print": "Summary", "heading": "Two-layer structure", "note": "EE Foundation → English EE for literary method.", "source": "Guides/IB/IB-ELA-Course-Guide-Context.md"},
                    {"type": "Link", "print": "QR", "heading": "Full EE guide", "note": "osaeeguide.netlify.app", "source": "https://osaeeguide.netlify.app/"},
                ],
            },
        ],
    },
    {
        "id": "part-vii",
        "roman": "VII",
        "title": "Signature Experiences",
        "folder": "part-vii-signature",
        "audience": ["Community", "Print core"],
        "dek": "Program identity events and exemplar classroom work.",
        "sections": [
            {
                "num": "01",
                "slug": "shakespeare-film-festival",
                "title": "Shakespeare Film Festival",
                "dek": "The focal point of our year — performance, film, and collaboration.",
                "outline": ["What the festival is", "Why it matters to the program", "Year timeline", "Student/family expectations", "Skills connection", "Rubrics and materials"],
                "blocks": [
                    {"type": "Prose", "print": "Full", "heading": "Festival overview", "note": "Narrative description — purpose, history, place in the year.", "source": "Important Assignments or events/Shakespeare Film Festival/"},
                    {"type": "Timeline", "print": "Full", "heading": "Year timeline", "note": "Month-by-month: Shakespeare unit → production → festival screening.", "source": "Important Assignments or events/Shakespeare Film Festival/"},
                    {"type": "Document", "print": "Full", "heading": "Festival materials", "note": "Embed or link Shakespeare Short Film Festival docs from folder.", "source": "Important Assignments or events/Shakespeare Film Festival/"},
                    {"type": "Table", "print": "Summary", "heading": "Skills matrix", "note": "Which course skills the festival rehearses — close reading, collaboration, film analysis, performance.", "source": "Original synthesis · Part III"},
                    {"type": "Callout", "print": "Full", "heading": "For families", "note": "What attendance/support looks like; how this differs from a regular assignment.", "source": "Original"},
                ],
            },
            {
                "num": "02",
                "slug": "in-action",
                "title": "In Action · Classroom Highlights",
                "dek": "Sample assignments and processes that show the method in real class work.",
                "outline": ["Blindspotting film letter", "Short story elements reference", "CART brainstorming artifacts", "How these connect to Parts III and V"],
                "blocks": [
                    {"type": "Worksheet", "print": "Optional", "heading": "Blindspotting film letter", "note": "Assignment overview from In action doc.", "source": "In action/Blindspotting Film Letter.docx"},
                    {"type": "Reference", "print": "Summary", "heading": "Short story elements", "note": "Foundation reference sheet.", "source": "In action/Short Story Elements.docx"},
                    {"type": "Gallery", "print": "Optional", "heading": "Process artifacts", "note": "Photos/scans of class brainstorming, drafts, discussion boards.", "source": "In action/"},
                ],
            },
        ],
    },
    {
        "id": "part-viii",
        "roman": "VIII",
        "title": "Resources & Appendices",
        "folder": "part-viii-resources",
        "audience": ["Reference", "Print appendix"],
        "dek": "External tools, home support, glossary, and printable rubrics.",
        "sections": [
            {
                "num": "01",
                "slug": "external-resources",
                "title": "External Resources",
                "dek": "ThinkIB, Solaro, exam banks, tutoring, and reference letters.",
                "outline": ["Digital resources table", "Reference letter protocol", "IB ThinkIB access"],
                "blocks": [
                    {"type": "Table", "print": "Full", "heading": "Extra resources", "note": "ThinkIB, Solaro, Alberta Exam Bank, OSA tutoring — from FAQ.", "source": "Context Documents/OSA FAQ English.pdf § Resources"},
                    {"type": "Prose", "print": "Full", "heading": "Reference letters", "note": "Ask early, provide specifics, requirements.", "source": "Context Documents/OSA FAQ English.pdf § Reference Letters"},
                ],
            },
            {
                "num": "02",
                "slug": "getting-better",
                "title": "Getting Better at Home",
                "dek": "What students and parents can do — reading, practice, communication.",
                "outline": ["What can be done at home", "What to do to get better", "Study partners", "Practice writing"],
                "blocks": [
                    {"type": "Prose", "print": "Full", "heading": "For parents", "note": "Sleep, catch-up, pleasure reading, general support — FAQ engagement.", "source": "Context Documents/OSA FAQ English.pdf"},
                    {"type": "List", "print": "Full", "heading": "For students", "note": "Specific questions, reading, resources, participation, study partner, practice writing, AI feedback caution.", "source": "Context Documents/OSA FAQ English.pdf"},
                ],
            },
            {
                "num": "03",
                "slug": "glossary",
                "title": "Glossary of Program Terms",
                "dek": "Shared vocabulary across Alberta, IB, and classroom method.",
                "outline": ["Assessment terms", "Method terms", "Alberta-specific", "IB-specific", "Term tips pattern for HTML"],
                "blocks": [
                    {"type": "Glossary", "print": "Full", "heading": "Term definitions", "note": "Portable observation, global issue, line of inquiry, CART character, transformation arc, micro-claim, T·M·E, guiding question, etc.", "source": "Guides/IB/IB-ELA-Course-Guide-Context.md · diploma materials"},
                    {"type": "Placeholder", "print": "Full", "heading": "[Term] — definition placeholder", "note": "Repeat for each term with [data-term] tooltip on HTML.", "source": "Multiple"},
                ],
            },
            {
                "num": "04",
                "slug": "rubrics-appendix",
                "title": "Rubrics Appendix",
                "dek": "Printable rubric index — links to Part V, Part VI, ibguides, and Rubrics/ files.",
                "outline": ["Alberta rubrics index", "IB rubrics index", "Source documents"],
                "blocks": [
                    {"type": "Prose", "print": "Full", "heading": "How to use this appendix", "note": "Index only — full rubric language in Part V, ibguides, or Rubrics/ files.", "source": "Rubrics/"},
                    {"type": "Table", "print": "Link", "heading": "Alberta rubrics index", "note": "Links to Part V CART/PRTT method pages and source files.", "source": "Rubrics/ · Part V"},
                    {"type": "Table", "print": "Link", "heading": "IB rubrics index", "note": "Links to Part VI, ibguides, and Rubrics/ — no full descriptor tables.", "source": "Rubrics/ · ibguides.netlify.app"},
                    {"type": "Table", "print": "Link", "heading": "Source documents index", "note": "Links to all files in Rubrics/ folder.", "source": "Rubrics/"},
                ],
            },
        ],
    },
]


def rel_to_root(folder: str) -> str:
    return "../"


def nav_html(current_part: dict, current_section: dict | None, root_prefix: str) -> str:
    lines = [
        f'<a class="side-nav-link" href="{root_prefix}index.html"><span class="side-nav-icon">⌂</span> Guide home</a>',
        '<div class="side-nav-group-label">Parts</div>',
    ]
    for part in PARTS:
        part_href = f"{root_prefix}{part['folder']}/index.html"
        is_current_part = part["id"] == current_part["id"]
        part_cls = "side-nav-link side-nav-part"
        if is_current_part:
            part_cls += " is-active"
        lines.append(f'<a class="{part_cls}" href="{part_href}">Part {part["roman"]} · {part["title"]}</a>')
        if is_current_part:
            for sec in part["sections"]:
                sec_href = f"{root_prefix}{part['folder']}/{sec['num']}-{sec['slug']}.html"
                sec_cls = "side-nav-link side-nav-section"
                if current_section and sec["slug"] == current_section["slug"]:
                    sec_cls += " is-current"
                lines.append(
                    f'<a class="{sec_cls}" href="{sec_href}">{sec["num"]} {sec["title"]}</a>'
                )
    return "\n      ".join(lines)


def topbar_html(root_prefix: str) -> str:
    return f"""<header class="topbar">
    <a class="topbar-brand" href="{root_prefix}index.html">
      <svg class="topbar-mark" viewBox="0 0 26 26" fill="none" aria-hidden="true">
        <path d="M5 21V5l8-2 8 2v16" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M9 21v-6h8v6M9 11h8M9 15h5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
      </svg>
      <div class="topbar-wordmark">
        <span class="topbar-title">OSA English</span>
        <span class="topbar-sub">Course Guide</span>
      </div>
    </a>
    <nav class="topbar-nav" aria-label="Site">
      <a href="{root_prefix}index.html">Home</a>
      <a href="{root_prefix}part-vi-ib/index.html">IB</a>
      <a href="https://ibguides.netlify.app/" class="nav-external" target="_blank" rel="noopener">IB Guides</a>
    </nav>
  </header>"""


def pills_html(tags: list[str]) -> str:
    mapping = {
        "All audiences": "pill-all",
        "Print core": "pill-print",
        "Students": "pill-all",
        "Print reference": "pill-print",
        "All students": "pill-all",
        "IB students": "pill-link",
        "Print summary": "pill-print",
        "Community": "pill-all",
        "Reference": "pill-print",
        "Print appendix": "pill-print",
    }
    return "".join(
        f'<span class="pill {mapping.get(t, "pill-soon")}">{t}</span>' for t in tags
    )


def placeholder_block(block: dict) -> str:
    return f"""      <article class="placeholder-block" data-type="{block['type'].lower()}">
        <div class="placeholder-meta">
          <span class="placeholder-type">{block['type']}</span>
          <span class="placeholder-print">Print: {block['print']}</span>
        </div>
        <h3 class="placeholder-heading">{block['heading']}</h3>
        <p class="placeholder-note">{block['note']}</p>
        <div class="placeholder-box" aria-hidden="true">
          <span class="placeholder-box-label">Content placeholder</span>
        </div>
        <p class="placeholder-source"><strong>Source:</strong> {block['source']}</p>
      </article>"""


def section_page(part: dict, section: dict) -> str:
    root = rel_to_root(part["folder"])
    outline_items = "".join(f"<li>{item}</li>" for item in section["outline"])
    blocks = "\n".join(placeholder_block(b) for b in section["blocks"])
    sec_count = len(part["sections"])
    idx = next(i for i, s in enumerate(part["sections"]) if s["slug"] == section["slug"])
    prev_link = ""
    next_link = ""
    if idx > 0:
        prev_s = part["sections"][idx - 1]
        prev_link = f'<a class="page-nav-prev" href="{prev_s["num"]}-{prev_s["slug"]}.html">← {prev_s["title"]}</a>'
    if idx < sec_count - 1:
        next_s = part["sections"][idx + 1]
        next_link = f'<a class="page-nav-next" href="{next_s["num"]}-{next_s["slug"]}.html">{next_s["title"]} →</a>'

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{section['title']} · Part {part['roman']} · OSA English Course Guide</title>
  <link rel="stylesheet" href="{root}assets/osa-course-guide.css">
</head>
<body class="page-section" data-part="{part['id']}">

  <div class="progress-bar" id="progress" aria-hidden="true"></div>

  {topbar_html(root)}

  <button class="nav-toggle" id="nav-toggle" aria-expanded="false" aria-controls="side-nav">Sections</button>

  <div class="page-shell">
    <aside class="side-nav" id="side-nav" aria-label="Guide sections">
      {nav_html(part, section, root)}
    </aside>

    <main class="page-main">
      <header class="page-header">
        <p class="page-breadcrumb">Part {part['roman']} · <span>{section['num']} {section['title']}</span></p>
        <div class="page-header-watermark" aria-hidden="true">{section['num']}</div>
        <h1 class="page-title">{section['title']}</h1>
        <p class="page-subtitle">{section['dek']}</p>
        <div class="page-meta">
          {pills_html(part['audience'])}
          <span class="page-status">Outline / placeholder</span>
        </div>
      </header>

      <div class="main-columns">
        <div class="main-content">

      <aside class="page-outline">
        <h2 class="page-outline-title">This page will include</h2>
        <ul class="page-outline-list">{outline_items}</ul>
        <p class="page-outline-note">Blocks below mark where each piece of content will live. Nothing on this page is final copy yet.</p>
      </aside>

      <div class="placeholder-grid">
{blocks}
      </div>

      <nav class="page-nav" aria-label="Section navigation">
        {prev_link}
        <a class="page-nav-index" href="index.html">Part {part['roman']} index</a>
        {next_link}
      </nav>

      <footer class="page-footer">
        <p>OSA English Course Guide · Part {part['roman']} · Section {section['num']} · <a href="{root}index.html">Home</a></p>
      </footer>

        </div>
        <aside class="page-toc" aria-label="On this page">
          <div class="toc-label">On this page</div>
          <nav class="toc-nav"></nav>
        </aside>
      </div>

    </main>
  </div>

  <script src="{root}assets/osa-course-guide.js"></script>
</body>
</html>
"""


def part_index_page(part: dict) -> str:
    root = rel_to_root(part["folder"])
    cards = []
    for sec in part["sections"]:
        cards.append(
            f"""        <a class="section-card available" href="{sec['num']}-{sec['slug']}.html">
          <div class="card-num">{sec['num']}</div>
          <div class="card-body">
            <div class="card-title">{sec['title']}</div>
            <div class="card-desc">{sec['dek']}</div>
            <span class="card-time">{len(sec['blocks'])} content blocks · outline</span>
          </div>
        </a>"""
        )
    cards_html = "\n".join(cards)
    outline_all = []
    for sec in part["sections"]:
        outline_all.append(f"<li><strong>{sec['num']}</strong> {sec['title']} — {len(sec['blocks'])} blocks</li>")
    outline_list = "".join(outline_all)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Part {part['roman']} · {part['title']} · OSA English Course Guide</title>
  <link rel="stylesheet" href="{root}assets/osa-course-guide.css">
</head>
<body class="page-dashboard" data-part="{part['id']}">

  {topbar_html(root)}

  <header class="part-hero">
    <p class="part-hero-eyebrow">Part {part['roman']}</p>
    <h1 class="part-hero-title">{part['title']}</h1>
    <p class="part-hero-dek">{part['dek']}</p>
    <div class="page-meta">{pills_html(part['audience'])}<span class="page-status">Outline / placeholder</span></div>
  </header>

  <div class="dashboard-layout">
    <div class="dashboard-main">
      <div class="section-header">
        <div class="section-pip"></div>
        <h2 class="section-label">Sections</h2>
        <div class="section-rule"></div>
      </div>
      <div class="section-list">
{cards_html}
      </div>
    </div>
    <aside class="dashboard-sidebar">
      <div class="sidebar-panel">
        <h2 class="col-heading">Part outline</h2>
        <ul class="sidebar-outline">{outline_list}</ul>
      </div>
      <div class="sidebar-panel sidebar-panel-dark">
        <h2 class="col-heading">Status</h2>
        <p class="sidebar-note">All sections are structural placeholders. Use this part index to review planned coverage before writing.</p>
        <a class="sidebar-link" href="{root}index.html">← Back to guide home</a>
      </div>
    </aside>
  </div>

  <script src="{root}assets/osa-course-guide.js"></script>
</body>
</html>
"""


def main():
    for part in PARTS:
        part_dir = ROOT / part["folder"]
        part_dir.mkdir(parents=True, exist_ok=True)
        (part_dir / "index.html").write_text(part_index_page(part), encoding="utf-8")
        for section in part["sections"]:
            filename = f"{section['num']}-{section['slug']}.html"
            (part_dir / filename).write_text(section_page(part, section), encoding="utf-8")
        print(f"Generated {part['folder']}: 1 index + {len(part['sections'])} sections")

    print("Done.")


if __name__ == "__main__":
    main()
