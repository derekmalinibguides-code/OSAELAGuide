# -*- coding: utf-8 -*-
"""Draft content keyed by folder/filename (without .html)."""

from content_helpers import (
    callout,
    content_section,
    image_block,
    link_card,
    pathway_diagram,
    pending,
    table_block,
    text_profile,
)

# Shared table class
T = 'class="content-table verb-table"'


def _wrap(*parts, status="partial", note=None):
    html = "\n".join(parts)
    return {
        "status": status,
        "note": note or "Drafted sections use your existing materials. Remaining blocks are still placeholders.",
        "html": f'<div class="content-body">\n{html}\n</div>',
    }


PAGE_CONTENT = {}

# ─── PART I ───────────────────────────────────────────────────────────────────

PAGE_CONTENT["part-i-program/01-program-philosophy"] = _wrap(
    content_section(
        "General approach",
        """<p>We expect students to grapple with difficult texts, learn from critical feedback, and take intellectual risks. English Language Arts at OSA is a <strong>skills-based</strong> course: analytical skill develops through repeated drafting, direct feedback, and revision.</p>
<p>That growth requires students to read demanding texts, write with precision, and apply teacher feedback deliberately on each subsequent draft.</p>
<p>Old Scona Academic is a university preparatory school. ELA instruction supports that mission by building the reading, writing, and analytical habits students need across diploma assessments — Alberta and IB alike.</p>""",
        "Context Documents/OSA FAQ English.pdf · General Approach",
    ),
    content_section(
        "What success looks like",
        """<p>Success in ELA is visible in <strong>progression</strong>. We evaluate progression across drafts: sharper claims, tighter textual proof, and controlled academic voice.</p>
<p>We do not measure success by whether a student already writes at diploma level in grade 10. We measure it by whether they build transferable skills across the program: reading for technique, building arguments matched to task, and using rubrics and feedback deliberately.</p>""",
        "Context Documents/OSA FAQ English.pdf · Replacement Opportunities",
    ),
    callout(
        "For parents",
        """<p>Support at home works best when it reinforces process, not product. Encourage reading (including for pleasure), sleep, and catching up across subjects. Remind students they are capable — and that specific questions for teachers beat vague requests like “Is this good?”</p>
<p>You do not need to be an English expert to help. Ask what criterion they are targeting, what feedback they received last time, and what one change they are making in the next draft.</p>""",
        "callout-green",
    ),
    table_block(
        "Program promises",
        f"""<table {T}>
<thead><tr><th>We believe</th><th>Students will</th><th>Families can expect</th></tr></thead>
<tbody>
<tr><td>ELA is skills-based and cumulative</td><td>Take academic risks and learn from feedback</td><td>Clear policies on homework, honesty, and missed work</td></tr>
<tr><td>All students prepare for Alberta Diploma English</td><td>Practice CART, PRTT, and Reading Comprehension</td><td>Reading lists and assessment timelines by grade</td></tr>
<tr><td>IB is built in, not a separate subject</td><td>Own IB deadlines with teacher support in class</td><td>Orientation summaries + links to full IB guides</td></tr>
<tr><td>Close reading and craft analysis are shared method</td><td>Build habits course-long, not night-before</td><td>This guide as a single reference point</td></tr>
</tbody></table>""",
        "Synthesized from OSA FAQ · program vision",
    ),
    status="draft",
)

PAGE_CONTENT["part-i-program/02-student-responsibilities"] = _wrap(
    content_section(
        "Core responsibilities",
        """<p>To succeed in high school English, students are expected to:</p>
<ul class="content-list">
<li>Maintain consistent, punctual attendance</li>
<li>Come prepared to class with required texts and notes</li>
<li>Engage actively with course material</li>
<li>Participate constructively in class discussion</li>
<li>Use class time effectively for reading and drafting</li>
<li>Take ownership of missed assessments</li>
<li>Ask your teacher directly for help when an assignment or text is unclear</li>
</ul>
<p>We support students at every stage, but achievement requires individual ownership.</p>""",
        "Context Documents/OSA FAQ English.pdf § Student Responsibilities",
    ),
    content_section(
        "Google Classroom norms",
        """<p>Google Classroom is the primary source of materials and assessments. Parents and guardians may email the teacher to be added.</p>
<p>Students must use the workspace provided on Google Classroom — not create separate documents — so teachers can monitor progress and validate authenticity of work.</p>""",
        "Context Documents/OSA FAQ English.pdf § Google Classroom",
    ),
    table_block(
        "Student ↔ teacher partnership",
        """<p>Academic achievement in a skills-based ELA classroom is built on a shared contract: teachers provide transparent criteria, authentic tasks, and actionable coaching, while students actively own their preparation, revision, and intellectual integrity.</p>
<table class="content-table partnership-table">
<thead>
<tr>
<th scope="col">Operational Dimension</th>
<th scope="col">Teacher Commitments (Support)</th>
<th scope="col">Student Ownership (Action)</th>
</tr>
</thead>
<tbody>
<tr>
<td class="dim-cell">
<span class="dim-label">1. Assessment &amp; Criteria</span>
<span class="dim-sub">Transparent standards &amp; expectations</span>
</td>
<td>
<span class="role-badge role-badge--teacher">Teacher Role</span>
<ul class="contract-list">
<li>Provides transparent, criteria-aligned rubrics and annotated exemplars before drafting begins.</li>
<li>Gives advance notice for all formative and summative assessment checkpoints.</li>
<li>Clarifies the specific analytical moves (T·M·E) required for top rubric bands.</li>
</ul>
</td>
<td>
<span class="role-badge role-badge--student">Student Role</span>
<ul class="contract-list">
<li>Actively reads and annotates task criteria to understand evaluation look-fors.</li>
<li>Clarifies expectations and asks targeted questions well before assignment due dates.</li>
<li>Tracks personal skill progression across drafts and assessments.</li>
</ul>
</td>
</tr>
<tr>
<td class="dim-cell">
<span class="dim-label">2. Feedback &amp; Drafting</span>
<span class="dim-sub">Coaching, reflection &amp; revision</span>
</td>
<td>
<span class="role-badge role-badge--teacher">Teacher Role</span>
<ul class="contract-list">
<li>Delivers targeted margin notes identifying what worked and naming specific craft moves to refine.</li>
<li>Conducts structured formative conferences during drafting cycles.</li>
<li>Frames assessment as athletic coaching focused on cumulative growth.</li>
</ul>
</td>
<td>
<span class="role-badge role-badge--student">Student Role</span>
<ul class="contract-list">
<li>Actively reads teacher comments and rubric descriptors before requesting revision meetings.</li>
<li>Observes the <strong>24-hour reflection rule</strong> after receiving assessment feedback.</li>
<li>Executes focused, substantive revisions on subsequent drafts rather than surface-level edits.</li>
</ul>
</td>
</tr>
<tr>
<td class="dim-cell">
<span class="dim-label">3. Classroom Discussion</span>
<span class="dim-sub">Inquiry, discourse &amp; evidence</span>
</td>
<td>
<span class="role-badge role-badge--teacher">Teacher Role</span>
<ul class="contract-list">
<li>Establishes structured seminar protocols and ensures an intellectually safe classroom culture.</li>
<li>Frames high-level interpretive questions that invite competing textual claims without shutting down debate.</li>
<li>Facilitates peer engagement and models rigorous evidence interrogation.</li>
</ul>
</td>
<td>
<span class="role-badge role-badge--student">Student Role</span>
<ul class="contract-list">
<li>Arrives with required texts actively annotated with craft observations and margin notes.</li>
<li>Listens actively to classmates and builds constructively upon peer insights.</li>
<li>Grounds all interpretive assertions in verbatim quotes and specific textual moments.</li>
</ul>
</td>
</tr>
<tr>
<td class="dim-cell">
<span class="dim-label">4. Academic Integrity</span>
<span class="dim-sub">Authentic synthesis &amp; authorship</span>
</td>
<td>
<span class="role-badge role-badge--teacher">Teacher Role</span>
<ul class="contract-list">
<li>Designs authentic, craft-focused analytical prompts that demand individual critical thinking.</li>
<li>Coaches original synthesis and proper academic citation methodology.</li>
<li>Provides structured in-class drafting checkpoints to validate student authorship.</li>
</ul>
</td>
<td>
<span class="role-badge role-badge--student">Student Role</span>
<ul class="contract-list">
<li>Drafts exclusively within designated Google Classroom workspaces with continuous version history.</li>
<li>Submits strictly original, unassisted analysis without unauthorized generative AI shortcuts.</li>
<li>Cites all external ideas and context according to MLA standards.</li>
</ul>
</td>
</tr>
</tbody>
</table>""",
        "Context Documents/OSA FAQ English.pdf § Student Responsibilities & Academic Honesty",
    ),
    status="complete",
)

PAGE_CONTENT["part-i-program/03-feedback-culture"] = _wrap(
    content_section(
        "Receiving feedback",
        """<p>Growth in ELA requires reflection on your work. Feedback identifies what worked and names the specific craft skills to target on the next draft.</p>
<p>When you receive feedback:</p>
<ul class="content-list">
<li>Treat feedback as athletic coaching, not a personal critique</li>
<li>Read margin comments and rubric descriptors carefully before reacting</li>
<li>Wait 24 hours after receiving a grade before scheduling a meeting with your teacher to discuss revisions</li>
<li>Approach the teacher directly with specific questions about the assignment</li>
<li>Apply targeted revisions on your next piece of writing</li>
</ul>""",
        "Context Documents/OSA FAQ English.pdf § Receiving Feedback",
    ),
    callout(
        "Asking better questions",
        """<p>“Is this good?” and “How do I make this better?” are natural questions, but they tend to produce generalized answers. Stronger questions name the task and the criterion: <em>“Does my thesis answer the diploma topic’s causal verb?”</em> or <em>“Is Criterion B weak because I name techniques without arguing effects?”</em></p>""",
    ),
    table_block(
        "Weak vs strong feedback requests",
        f"""<table {T}>
<thead><tr><th>Weaker request</th><th>Stronger request</th></tr></thead>
<tbody>
<tr><td>Is this good?</td><td>Does my thesis show cause → effect for the diploma topic?</td></tr>
<tr><td>How do I improve this?</td><td>Which rubric criterion should I target first on revision?</td></tr>
<tr><td>Can you read my whole essay?</td><td>Does paragraph 2’s topic sentence advance my thesis?</td></tr>
</tbody></table>""",
        "Modeled on FAQ engagement guidance",
    ),
    status="draft",
)

PAGE_CONTENT["part-i-program/04-academic-honesty"] = _wrap(
    content_section(
        "Academic honesty policy",
        """<p>All writing, notes, and assessments submitted must be entirely your own.</p>
<ul class="content-list">
<li><strong>Plagiarism</strong> — submitting another person’s words or ideas as your own — is unacceptable</li>
<li><strong>Cheating</strong> — including sharing exam content before another student writes — is unacceptable</li>
</ul>
<p>Students caught plagiarizing may receive 0% on the assignment and jeopardize university recommendations from the school.</p>""",
        "Context Documents/OSA FAQ English.pdf § Academic Honesty",
    ),
    content_section(
        "AI policy",
        """<p>Generative AI tools cannot write your papers or generate your reading observations. The same academic integrity rules apply to digital writing tools: ideas presented must be your own, and any referenced work must be cited properly.</p>""",
        "Context Documents/OSA FAQ English.pdf § Academic Honesty",
    ),
    image_block(
        "MLA citation quick reference",
        "../Guides/Basic MLA Citation.png",
        "Basic MLA citation format",
        "One-page reference for in-text and works cited basics.",
        "Guides/Basic MLA Citation.png",
    ),
    status="draft",
)

PAGE_CONTENT["part-i-program/05-homework-policies"] = _wrap(
    content_section(
        "Homework expectations",
        """<p>Most writing and analysis occurs in class, but you will need to read full texts and complete revisions at home. Using class time productively keeps the homework load manageable.</p>
<p>Complete independent reading on schedule without relying on plot summaries or AI shortcuts. Manage your time deliberately so long texts are read before classroom discussions begin.</p>""",
        "Context Documents/OSA FAQ English.pdf § Homework",
    ),
    content_section(
        "Missed assessments",
        """<p>If you miss an exam or in-class assessment due to an excused absence, it is your responsibility to arrange a makeup sitting. Communicate with your teacher immediately to schedule the make-up.</p>
<p>Missed exams: students may write on <strong>Tuesdays and Fridays after school</strong>. Unless extenuating circumstances have been arranged with the teacher, missed exams must be completed within the <strong>next two available after-school sittings</strong>. Failure to do so may result in a score of zero.</p>""",
        "Context Documents/OSA FAQ English.pdf § Missed Assessments",
    ),
    callout(
        "Replacement opportunities",
        """<p>ELA is skills-based: each new writing task is a chance to show growth. There are no preset replacement exams or essays. Depending on the year’s schedule, teachers may offer specific opportunities for students to demonstrate learning in certain areas.</p>""",
    ),
    status="draft",
)

# ─── PART II ───────────────────────────────────────────────────────────────────

PAGE_CONTENT["part-ii-pathways/01-shared-core"] = _wrap(
    content_section(
        "One program, two pathways",
        """<p>Every OSA English student follows the <strong>Alberta Education -1 program</strong> and prepares for the Alberta English Diploma in grade 12. Students who elect the IB path add HL assessments and ENG 35 — but IB students write the same Grade 12 Alberta Diploma exam as all other students.</p>
<p>Both pathways share four pedagogical commitments:</p>
<ul class="content-list">
<li>Close reading for authorial choice (technique + moment + effect)</li>
<li>Argument architecture matched to assessment format</li>
<li>Course-long tools: annotation, text observations, rubric language</li>
<li>Major Alberta assessments: CART, PRTT, Reading Comprehension</li>
</ul>""",
        "Context Documents/OSA FAQ English.pdf · IB-ELA-Course-Guide-Context.md",
    ),
    pathway_diagram(),
    status="draft",
    note="Shared core prose and pathway diagram — program architecture and flow.",
)

PAGE_CONTENT["part-ii-pathways/02-alberta-pathway"] = _wrap(
    table_block(
        "Alberta major assessments",
        f"""<table {T}>
<thead><tr><th>Assessment</th><th>What it asks</th><th>Full guide</th></tr></thead>
<tbody>
<tr><td><strong>CART</strong></td><td>Thesis-driven analysis of one text and one character; authorial craft and diploma topic</td><td><a href="../part-v-diploma/01-cart.html">Part V · CART</a></td></tr>
<tr><td><strong>PRTT</strong></td><td>Personal, creative, or analytical response with clear focus and development</td><td><a href="../part-v-diploma/02-prtt.html">Part V · PRTT</a></td></tr>
<tr><td><strong>Reading Comprehension</strong></td><td>MC questions across fiction, nonfiction, poetry, drama, visual texts</td><td><a href="../part-v-diploma/03-reading-comprehension.html">Part V · Reading Comp</a></td></tr>
</tbody></table>""",
        "Context Documents/OSA FAQ English.pdf § Alberta Education",
    ),
    content_section(
        "What Examiners Look For",
        """<p><strong>CART (Critical / Analytical Response to Literary Texts):</strong> Evaluates thesis-driven argumentation and authorial craft analysis. Strong responses prove <em>how</em> specific stylistic and structural choices develop character and theme in direct response to the diploma prompt.</p>
<p><strong>PRTT (Personal Response to Texts):</strong> Evaluates how effectively your personal, creative, or analytical response explores the prompt and connects to the provided text.</p>
<p><strong>Reading Comprehension (Part B):</strong> Evaluates nuanced interpretation across multiple literary forms (prose, drama, poetry, non-fiction, visual texts), testing inference, authorial purpose, and tone under timed conditions.</p>""",
        "Context Documents/OSA FAQ English.pdf",
    ),
    status="draft",
)

PAGE_CONTENT["part-ii-pathways/03-ib-pathway"] = _wrap(
    content_section(
        "HL assessment map",
        """<p>Five HL components plus Extended Essay — marks, weights, and OSA timing in one table:</p>
<p><a class="content-link-card" href="../part-vi-ib/01-ib-overview.html#hl-assessment-map">Open HL assessment map · Part VI §01 →</a></p>""",
        "Part VI · IB Assessment Overview",
    ),
    content_section(
        "IB in practice at OSA",
        """<p>IB students take <strong>ENG 35</strong>, typically first semester of grade 11. Teachers provide instruction and feedback in class, but students are responsible for meeting official IBO submission deadlines.</p>
<p>Confirm text choices with your IB coordinator — the same work cannot be used for different official assessments.</p>""",
        "Context Documents/OSA FAQ English.pdf",
    ),
    link_card("Full IB preparation", "https://ibguides.netlify.app/", "Open IB Assessment Mastery Suite", "HL preparation, tools, and exemplars at ibguides.netlify.app. EE at osaeeguide.netlify.app.", "Part VI"),
    status="draft",
)

PAGE_CONTENT["part-ii-pathways/04-organising-principles"] = _wrap(
    content_section("Why distinctions matter", """<p>Each assessment format requires a distinct analytical architecture. Confusing them costs marks:</p>"""),
    table_block(
        "Organising principles",
        f"""<table {T}>
<thead><tr><th>Label</th><th>What it is</th><th>Problem if confused</th></tr></thead>
<tbody>
<tr><td><strong>Topic</strong></td><td>Content area (grief, power, identity)</td><td>Not arguable; cannot open a paragraph</td></tr>
<tr><td><strong>Theme</strong></td><td>Craft-grounded claim about what the text argues</td><td>Can still be too broad</td></tr>
<tr><td><strong>Portable observation</strong></td><td>Technique + effect deployable across prompts</td><td>Course-long Paper 2 goal</td></tr>
<tr><td><strong>Guiding question</strong></td><td>Exam contract per unseen text (Paper 1)</td><td>Must be parsed and answered</td></tr>
<tr><td><strong>Global issue</strong></td><td>Mechanism-based transnational principle (Oral)</td><td>Not a theme label</td></tr>
<tr><td><strong>Line of inquiry</strong></td><td>Focused arguable question on one work (HL Essay)</td><td>On cover form; not a title</td></tr>
<tr><td><strong>Research question</strong></td><td>Investigable question at EE scale</td><td>Not a topic area</td></tr>
</tbody></table>""",
        "Guides/IB/IB-ELA-Course-Guide-Context.md §2",
    ),
    table_block(
        "Assessment pitfalls to avoid",
        f"""<table {T}>
<thead><tr><th>Do not import…</th><th>Into…</th></tr></thead>
<tbody>
<tr><td>Paper 2 block comparison</td><td>Individual Oral</td></tr>
<tr><td>Theme essay / global issue label</td><td>HL Essay</td></tr>
<tr><td>Whole-work plot summary</td><td>Paper 1 extract analysis</td></tr>
<tr><td>HL Essay without research architecture</td><td>Extended Essay</td></tr>
</tbody></table>""",
        "Guides/IB/IB-ELA-Course-Guide-Context.md §10",
    ),
    status="draft",
)

PAGE_CONTENT["part-ii-pathways/05-year-at-a-glance"] = _wrap(
    table_block(
        "Three stages of preparation",
        f"""<table {T}>
<thead><tr><th>Stage</th><th>When</th><th>What students build</th></tr></thead>
<tbody>
<tr><td><strong>Course-long</strong></td><td>During each text study</td><td>Text profiles, portable observations, evidence banks, active margin annotations</td></tr>
<tr><td><strong>Pre-assessment</strong></td><td>Weeks before a deadline</td><td>Comparative matrices, line of inquiry and global issue testing, timed planning outlines</td></tr>
<tr><td><strong>Assessment day</strong></td><td>Under exam conditions</td><td>A tested planning ritual, checklist review, criteria-aligned self-assessment</td></tr>
</tbody></table>""",
        "Guides/IB/IB-ELA-Course-Guide-Context.md §3",
    ),
    table_block(
        "Annual Assessment Sequence &amp; Milestones",
        f"""<table {T}>
<thead><tr><th>Stage</th><th>Core Guides &amp; Toolkits</th><th>Classroom Focus &amp; Milestones</th></tr></thead>
<tbody>
<tr><td><strong>Early course (every text)</strong></td><td>Paper 2 Guide, Text Profiles, Authorial Choice Checklist</td><td>Log craft observations and textual evidence during your first reading.</td></tr>
<tr><td><strong>Mid course (per unit)</strong></td><td>Paper 1 Toolkit, Form Analysis Guides</td><td>Drafting sentence-level craft claims and analyzing unseen extracts across drama, poetry, and prose</td></tr>
<tr><td><strong>Oral window</strong></td><td>Individual Oral Guide</td><td>Pairing literary and non-literary extracts under a shared global issue, followed by timed spoken rehearsal</td></tr>
<tr><td><strong>HL Essay window</strong></td><td>HL Essay Guide</td><td>Developing an arguable line of inquiry, one-on-one supervisor feedback, and focused draft revision</td></tr>
<tr><td><strong>Final exam prep</strong></td><td>Paper 1 &amp; Paper 2 Exam Suites</td><td>Timed outline practice, full mock papers under exam conditions, and benchmarking against top rubric bands</td></tr>
<tr><td><strong>Extended Essay (parallel)</strong></td><td>Diploma EE Guide → English Literature EE Guide</td><td>Developing an original research question, engaging critical sources, and completing official reflection forms</td></tr>
</tbody></table>""",
        "Guides/IB/IB-ELA-Course-Guide-Context.md §3",
    ),
    table_block(
        "Assessment calendar by month",
        """<p>The 10-month progression synchronizes coursework across all three grades, balancing Alberta curriculum requirements with IB HL milestones and culminating in official diploma sittings and international exam sessions.</p>
<table class="content-table calendar-table">
<thead>
<tr>
<th scope="col">Month / Phase</th>
<th scope="col">Grade 10 Focus</th>
<th scope="col">Grade 11 (20-1 &amp; IB)</th>
<th scope="col">Grade 12 (30-1 &amp; Diploma)</th>
</tr>
</thead>
<tbody>
<tr>
<td class="cal-phase-cell">
<span class="cal-month">September–October</span>
<span class="cal-phase-name">Term 1 Kickoff &amp; Diagnostic</span>
</td>
<td>
<ul class="cal-items">
<li>Short fiction &amp; prose craft study <span class="cal-tag cal-tag--core">Prose</span></li>
<li>Diagnostic CART baseline writing &amp; rubric orientation <span class="cal-tag cal-tag--diploma">Diagnostic</span></li>
<li>Active annotation rituals &amp; T·M·E analytical notation</li>
</ul>
</td>
<td>
<ul class="cal-items">
<li><em>Macbeth</em> dramatic craft &amp; soliloquy analysis <span class="cal-tag cal-tag--core">Drama</span></li>
<li><em>Persepolis</em> graphic narrative conventions &amp; framing</li>
<li>Early Paper 1 unseen extract analysis drills <span class="cal-tag cal-tag--ib">IB Paper 1</span></li>
</ul>
</td>
<td>
<ul class="cal-items">
<li><em>Hamlet</em> tragedy study &amp; philosophical inquiry <span class="cal-tag cal-tag--core">Drama</span></li>
<li>CART Structure A/B drafting drills &amp; evidence banking <span class="cal-tag cal-tag--diploma">CART</span></li>
<li>IB HL Essay topic consultation &amp; Line of Inquiry approval <span class="cal-tag cal-tag--ib">HL Essay</span></li>
</ul>
</td>
</tr>
<tr>
<td class="cal-phase-cell">
<span class="cal-month">November–December</span>
<span class="cal-phase-name">Midterm Summative &amp; Film Pitch</span>
</td>
<td>
<ul class="cal-items">
<li><em>Romeo and Juliet</em> dramatic tension &amp; staging <span class="cal-tag cal-tag--core">Drama</span></li>
<li>Shakespeare Short Film Festival pitch &amp; storyboard planning <span class="cal-tag cal-tag--highlight">Signature</span></li>
<li>Formative paragraph architecture &amp; argument check</li>
</ul>
</td>
<td>
<ul class="cal-items">
<li>Comparative prose study &amp; thematic synthesis <span class="cal-tag cal-tag--core">Prose</span></li>
<li>PRTT (Personal Response to Texts) formative writing <span class="cal-tag cal-tag--diploma">PRTT</span></li>
<li>IB Individual Oral (IO) extract pairing &amp; Global Issue selection <span class="cal-tag cal-tag--ib">IO Prep</span></li>
</ul>
</td>
<td>
<ul class="cal-items">
<li><em>The Things They Carried</em> meta-fictional prose analysis <span class="cal-tag cal-tag--core">Prose</span></li>
<li>Midterm Mock CART under timed exam conditions <span class="cal-tag cal-tag--diploma">Mock Exam</span></li>
<li>IB HL Essay formal Draft 1 submission &amp; conferencing <span class="cal-tag cal-tag--ib">HL Essay</span></li>
</ul>
</td>
</tr>
<tr>
<td class="cal-phase-cell">
<span class="cal-month">January</span>
<span class="cal-phase-name">Diploma Sitting &amp; Semester Turn</span>
</td>
<td>
<ul class="cal-items">
<li>Semester 1 summative writing assessments</li>
<li>Midterm portfolio reflection &amp; skill benchmark review</li>
<li>Close reading comprehension practice</li>
</ul>
</td>
<td>
<ul class="cal-items">
<li>Mid-year unseen extract assessment (Paper 1 format) <span class="cal-tag cal-tag--ib">Summative</span></li>
<li>Individual Oral 10-bullet outline refinement &amp; timed rehearsal</li>
<li>Semester turn text transitions</li>
</ul>
</td>
<td>
<ul class="cal-items">
<li><strong>Alberta ELA 30-1 Diploma Exam (January Sitting):</strong> Part A Written + Part B Reading Comprehension <span class="cal-tag cal-tag--diploma">Diploma Exam</span></li>
<li>Semester 1 conclusion &amp; Term 2 text transition</li>
</ul>
</td>
</tr>
<tr>
<td class="cal-phase-cell">
<span class="cal-month">February–March</span>
<span class="cal-phase-name">Comparative Units &amp; Oral Prep</span>
</td>
<td>
<ul class="cal-items">
<li><em>Life of Pi</em> &amp; <em>The Alchemist</em> comparative journey motifs <span class="cal-tag cal-tag--core">Comparative</span></li>
<li>Narrative perspective &amp; allegorical structure analysis</li>
<li>Pre-production scripting for film projects</li>
</ul>
</td>
<td>
<ul class="cal-items">
<li><em>The Crucible</em> &amp; <em>The Great Gatsby</em> American drama/prose <span class="cal-tag cal-tag--core">Comparative</span></li>
<li>Paper 2 comparative matrix building &amp; outline testing <span class="cal-tag cal-tag--ib">Paper 2</span></li>
<li><strong>IB Individual Oral (IO) Official Recording Window</strong> (Gr. 11/12) <span class="cal-tag cal-tag--ib">Official IO</span></li>
</ul>
</td>
<td>
<ul class="cal-items">
<li><em>Born a Crime</em> &amp; <em>Death of a Salesman</em> comparative study <span class="cal-tag cal-tag--core">Comparative</span></li>
<li>Paper 2 comparative argument drafting &amp; CART synthesis</li>
<li>Final IB HL Essay completion &amp; eCoursework upload <span class="cal-tag cal-tag--ib">HL Essay Final</span></li>
</ul>
</td>
</tr>
<tr>
<td class="cal-phase-cell">
<span class="cal-month">April–May</span>
<span class="cal-phase-name">Exam Synthesis &amp; Final Coursework</span>
</td>
<td>
<ul class="cal-items">
<li>Shakespeare Short Film production, cinematic editing &amp; screening <span class="cal-tag cal-tag--highlight">Signature</span></li>
<li>Multi-genre synthesis portfolio &amp; reflective writing</li>
</ul>
</td>
<td>
<ul class="cal-items">
<li>Comprehensive Mock Paper 1 (Guided Analysis) &amp; Mock Paper 2 (Comparative) <span class="cal-tag cal-tag--ib">IB Mock</span></li>
<li>IB Extended Essay (EE) in Literature orientation &amp; topic generation <span class="cal-tag cal-tag--ib">EE Prep</span></li>
</ul>
</td>
<td>
<ul class="cal-items">
<li>Provincial Diploma intensive review &amp; timed CART/PRTT drills <span class="cal-tag cal-tag--diploma">Review</span></li>
<li><strong>International IB Literature HL Exams (May Session):</strong> Paper 1 &amp; Paper 2 <span class="cal-tag cal-tag--ib">IB Exams</span></li>
</ul>
</td>
</tr>
<tr>
<td class="cal-phase-cell">
<span class="cal-month">June</span>
<span class="cal-phase-name">Provincial Diploma &amp; Year-End</span>
</td>
<td>
<ul class="cal-items">
<li><strong>Shakespeare Film Festival Gala</strong> &amp; peer awards celebration <span class="cal-tag cal-tag--highlight">Gala</span></li>
<li>Final course writing showcase &amp; Grade 11 pathway readiness</li>
</ul>
</td>
<td>
<ul class="cal-items">
<li>IB Extended Essay (EE) initial research proposal &amp; supervisor match <span class="cal-tag cal-tag--ib">EE Proposal</span></li>
<li>Year 1 portfolio reflection &amp; summer reading plan</li>
</ul>
</td>
<td>
<ul class="cal-items">
<li><strong>Alberta ELA 30-1 Diploma Exam (June Sitting):</strong> Part A Written + Part B Reading Comprehension <span class="cal-tag cal-tag--diploma">Diploma Exam</span></li>
<li>Graduation &amp; program completion</li>
</ul>
</td>
</tr>
</tbody>
</table>""",
        "Course outlines · Alberta ELA Program of Studies · IB Diploma Programme",
    ),
    status="complete",
)

# Merge Parts III–VIII
from guide_content_part2 import part3, part4, part5  # noqa: E402
from guide_content_part3 import part6, part7, part8  # noqa: E402

PAGE_CONTENT.update(part3())
PAGE_CONTENT.update(part4())
PAGE_CONTENT.update(part5())
PAGE_CONTENT.update(part6())
PAGE_CONTENT.update(part7())
PAGE_CONTENT.update(part8())
