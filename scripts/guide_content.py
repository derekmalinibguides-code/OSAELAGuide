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
        """<p>It is our aim that students embrace learning for the sake of learning, and develop problem-solving skills and self-confidence. English Language Arts at OSA is a <strong>skills-based</strong> course: growth comes through practice, feedback, and revision — not through memorizing plot or collecting technique labels.</p>
<p>To achieve that growth, students must be prepared to take academic risks and use feedback to refine their abilities. That means engaging with challenging texts, attempting demanding writing tasks, and returning to work with a clearer sense of what the next draft needs.</p>
<p>Old Scona Academic is a university preparatory school. ELA instruction supports that mission by building the reading, writing, and analytical habits students need across diploma assessments — Alberta and IB alike.</p>""",
        "Context Documents/OSA FAQ English.pdf · General Approach",
    ),
    content_section(
        "What success looks like",
        """<p>Success in ELA is visible in <strong>progression</strong>. Each writing assignment is a new opportunity to demonstrate growth — stronger theses, tighter evidence, clearer analysis of authorial choice, more controlled register.</p>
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
<tr><td>IB is an added layer, not a separate subject</td><td>Own IB deadlines with teacher support in class</td><td>Orientation summaries + links to full IB guides</td></tr>
<tr><td>Close reading and craft analysis are shared method</td><td>Build habits course-long, not night-before</td><td>This guide as a single reference point</td></tr>
</tbody></table>""",
        "Synthesized from OSA FAQ · program vision",
    ),
    status="draft",
)

PAGE_CONTENT["part-i-program/02-student-responsibilities"] = _wrap(
    content_section(
        "Core responsibilities",
        """<p>The high school ELA classroom requires that students do certain things to set themselves up for success:</p>
<ul class="content-list">
<li>Best attendance possible</li>
<li>Come prepared to class</li>
<li>Engage with course material</li>
<li>Participate in class discussion</li>
<li>Use class time effectively</li>
<li>Take ownership of missed assessments</li>
<li>Self-advocate for learning</li>
</ul>
<p>As teachers, we encourage and aid students on their educational journey. Limited time and resources mean students are most successful when they take these responsibilities seriously.</p>""",
        "Context Documents/OSA FAQ English.pdf § Student Responsibilities",
    ),
    content_section(
        "Google Classroom norms",
        """<p>Google Classroom is the primary source of materials and assessments. Parents and guardians may email the teacher to be added.</p>
<p>Students must use the workspace provided on Google Classroom — not create separate documents — so teachers can monitor progress and validate authenticity of work.</p>""",
        "Context Documents/OSA FAQ English.pdf § Google Classroom",
    ),
    pending("Diagram", "Optional", "Student ↔ teacher partnership", "Simple visual contrasting teacher support with student ownership.", "Original"),
    status="draft",
)

PAGE_CONTENT["part-i-program/03-feedback-culture"] = _wrap(
    content_section(
        "Receiving feedback",
        """<p>Growth in ELA requires reflection on work. The best way to do that is to review teacher feedback and incorporate it into future assessments. Feedback may celebrate strengths or name areas for growth — in every case it is meant to be constructive, instructive, and skill-building.</p>
<p>We ask students to interact with feedback in the following ways:</p>
<ul class="content-list">
<li>Receive it in the spirit in which it was given — we want to see you succeed</li>
<li>Give it full consideration</li>
<li>Process it fully: allow at least <strong>24 hours</strong> for feedback to settle before asking for clarification</li>
<li>Take ownership of your work; approach the teacher first with questions about an assignment</li>
<li>Apply it to future assessments</li>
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
        """<p>Students are expected to display the highest level of honesty in their work.</p>
<ul class="content-list">
<li><strong>Plagiarism</strong> — submitting another person’s words or ideas as your own — is unacceptable</li>
<li><strong>Cheating</strong> — including sharing exam content before another student writes — is unacceptable</li>
</ul>
<p>Students caught plagiarizing may receive 0% on the assignment and jeopardize university recommendations from the school.</p>""",
        "Context Documents/OSA FAQ English.pdf § Academic Honesty",
    ),
    content_section(
        "AI policy",
        """<p>Students have access to AI tools and may be tempted to use them for coursework. The same academic integrity rules apply to AI-generated content: ideas presented must be your own, and any referenced work must be cited properly.</p>""",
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
        """<p>Class time is provided for much assignment work, but students sometimes need to finish at home — especially reading whole texts or sections. Making effective use of class time reduces take-home load.</p>
<p>Students are expected to adhere to academic integrity guidelines when working at home and to manage time deliberately for assigned reading.</p>""",
        "Context Documents/OSA FAQ English.pdf § Homework",
    ),
    content_section(
        "Missed assessments",
        """<p>Students might miss assessments for many reasons. It is the <strong>student’s responsibility</strong> to make up missed assignments, essays, or exams. Communicate with your teacher first to determine how to proceed.</p>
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
        """<p>Every OSA English student follows the <strong>Alberta Education -1 program</strong> and prepares for the Alberta English Diploma in grade 12. Students who elect the IB path add HL assessments and ENG 35 — but they do not stop being Alberta diploma candidates.</p>
<p>What is shared across both pathways:</p>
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
    note="Shared core prose and pathway diagram — one program, two doors.",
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
        "What each assessment rewards",
        """<p><strong>CART</strong> assesses insightful analysis and interpretation with a clear thesis, textual evidence, and strong language and organization.</p>
<p><strong>PRTT</strong> invites personal, creative, or analytical response with coherent development throughout.</p>
<p><strong>Reading Comprehension</strong> assesses understanding across forms: main ideas, details, author purpose, and literary devices.</p>""",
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
        """<p>IB students take <strong>ENG 35</strong>, typically first semester of grade 11. Class time supports IB assessments, but students own completion and IB submission deadlines.</p>
<p>Confirm text choices with your IB coordinator — the same work cannot be used for different official assessments.</p>""",
        "Context Documents/OSA FAQ English.pdf",
    ),
    link_card("Full IB preparation", "https://ibguides.netlify.app/", "Open IB Assessment Mastery Suite", "HL preparation, tools, and exemplars at ibguides.netlify.app. EE at osaeeguide.netlify.app.", "Part VI"),
    status="draft",
)

PAGE_CONTENT["part-ii-pathways/04-organising-principles"] = _wrap(
    content_section("Why distinctions matter", """<p>Students routinely import the wrong structure between assessments. The table below names the organising principle each task requires.</p>"""),
    table_block(
        "Distinction table",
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
        "Wrong moves to avoid",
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
        "Three time-scales",
        f"""<table {T}>
<thead><tr><th>Phase</th><th>When</th><th>What students build</th></tr></thead>
<tbody>
<tr><td>Course-long</td><td>Each text unit</td><td>Text profiles, portable observations, evidence banks, annotation</td></tr>
<tr><td>Pre-assessment</td><td>Weeks before due date</td><td>Matrix, LOI/GI testing, outlines, timed planning</td></tr>
<tr><td>Assessment day</td><td>Under conditions</td><td>Planning ritual, checklists, self-assessment</td></tr>
</tbody></table>""",
        "Guides/IB/IB-ELA-Course-Guide-Context.md §3",
    ),
    table_block(
        "Integration by course phase",
        f"""<table {T}>
<thead><tr><th>Phase</th><th>Guides</th><th>Focus</th></tr></thead>
<tbody>
<tr><td>Early course</td><td>Paper 2 S2–S3, Text Profile</td><td>Portable observations</td></tr>
<tr><td>Mid course</td><td>Paper 1 S2–S4, HL Essay S4, Oral S5</td><td>Micro-claims, form reading</td></tr>
<tr><td>Oral window</td><td>Oral S2–S10</td><td>Global issue, extracts, rehearsal</td></tr>
<tr><td>HL Essay window</td><td>HL Essay S1–S10</td><td>LOI, supervisor sessions</td></tr>
<tr><td>Exam prep</td><td>Paper 1 & 2 S5–S10</td><td>Timed planning, benchmarking</td></tr>
<tr><td>EE parallel</td><td>EE Foundation → English EE</td><td>RQ, critics, RPF</td></tr>
</tbody></table>""",
        "Guides/IB/IB-ELA-Course-Guide-Context.md §3",
    ),
    pending("Timeline", "Full", "Assessment calendar by month", "Month-by-month HL Essay, Oral, Papers, Alberta diploma.", "Course outlines"),
    status="partial",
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
