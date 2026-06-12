# -*- coding: utf-8 -*-
"""Parts VI–VIII content"""

from content_helpers import callout, content_section, image_block, link_card, table_block

T = 'class="content-table verb-table"'


def ib_at_glance(title, snapshot, asking, link, link_label):
    return f"""<div class="content-body">
{content_section("Assessment snapshot", f"<p>{snapshot}</p>")}
{content_section("What it is really asking", f"<p>{asking}</p>", "Guides/IB/IB-ELA-Course-Guide-Context.md")}
{link_card("Full preparation guide", link, link_label, "Full sections, tools, exemplars, and planning templates live in the mastery suite — not duplicated here.", link)}
</div>"""


def part6():
    portal = f"""<div class="ib-portal-mini">
<p><a href="https://ibguides.netlify.app/Paper%201/">Paper 1</a> · <a href="https://ibguides.netlify.app/Paper%202/">Paper 2</a> · <a href="https://ibguides.netlify.app/Oral/">Oral</a> · <a href="https://ibguides.netlify.app/HL%20Essay/">HL Essay</a> · <a href="https://osaeeguide.netlify.app/">EE</a></p>
</div>"""

    return {
        "part-vi-ib/01-ib-overview": {
            "status": "draft",
            "html": f"""<div class="content-body">
{content_section("One method, three steps", """<ol class="content-list ordered">
<li><strong>Read for technique</strong> — authorial choices, portable observations, margin claims</li>
<li><strong>Build the argument</strong> — thesis, topic sentences, paragraph architecture per criteria</li>
<li><strong>Use the tools</strong> — planners, matrices, checklists at course scale, then under exam conditions</li>
</ol>
<p>The Assessment Mastery Suite aligns to official IB criteria but is <em>not</em> a substitute for the IB subject guide or teacher feedback.</p>""", "Guides/IB/IB-ELA-Course-Guide-Context.md")}
{table_block("HL assessment map", f"""<table {T}>
<thead><tr><th>Component</th><th>Format</th><th>Marks</th><th>Weight</th><th>When at OSA</th></tr></thead>
<tbody>
<tr><td><strong>Paper 1</strong></td><td>2 unseen texts · guided analysis each</td><td>40</td><td>35%</td><td>May of grade 12</td></tr>
<tr><td><strong>Paper 2</strong></td><td>Comparative essay · 2 studied works</td><td>30</td><td>25%</td><td>May of grade 12</td></tr>
<tr><td><strong>Individual Oral</strong></td><td>10 min + 5 min · global issue</td><td>40</td><td>20%</td><td>By May of grade 11</td></tr>
<tr><td><strong>HL Essay</strong></td><td>1,200–1,500 words · line of inquiry</td><td>20</td><td>20%</td><td>First copy end of ENG 35</td></tr>
<tr><td><strong>English EE</strong></td><td>4,000 words max · diploma core</td><td>A–E</td><td>Bonus w/ TOK</td><td>Diploma timeline</td></tr>
</tbody></table>
<p class="body-copy-note">Canonical reference — link here from Part II and the pathway diagram. Per-component orientation: <a href="02-paper-1.html">Paper 1</a> · <a href="03-paper-2.html">Paper 2</a> · <a href="04-oral.html">Oral</a> · <a href="05-hl-essay.html">HL Essay</a> · <a href="06-extended-essay.html">EE</a>.</p>""", "Guides/IB/IB-ELA-Course-Guide-Context.md §1 · OSA FAQ")}
{content_section("IB guide portal", portal)}
</div>""",
        },
        "part-vi-ib/02-paper-1": {
            "status": "draft",
            "html": f"""<div class="content-body">
{content_section("Assessment snapshot", "<p><strong>40 marks</strong> · <strong>2h 15m</strong> · <strong>35%</strong> · Two unseen texts, each with a guiding question. HL writes on both.</p>")}
{content_section("What Paper 1 is really asking", "<p>Interpret each passage through <strong>authorial choices</strong> with line-level evidence in answer to that text’s guiding question. No outside plot knowledge. Footnotes are part of the paper.</p>")}
{table_block("Criteria A–D", f"""<table {T}>
<thead><tr><th>Criterion</th><th>Focus</th><th>Common loss</th></tr></thead>
<tbody>
<tr><td>A</td><td>Understanding & interpretation with precise references</td><td>Paraphrase dressed as analysis</td></tr>
<tr><td>B</td><td>How effects are built; why choices work</td><td>Technique labels without effects</td></tr>
<tr><td>C</td><td>Focused argument; paragraphs accumulate</td><td>Line-by-line walkthrough</td></tr>
<tr><td>D</td><td>Analytical register; precise verbs</td><td>Vague verbs (“shows,” “uses”)</td></tr>
</tbody></table>""")}
{callout("Course-long prep", "<p>Teach form before technique bingo. Margin annotation should produce <strong>3–5 micro-claims</strong> per text (T·M·E), not highlight colour.</p>")}
{link_card("Full Paper 1 guide", "https://ibguides.netlify.app/Paper%201/", "Open Paper 1 · 10 sections", "", "ibguides.netlify.app")}
</div>""",
        },
        "part-vi-ib/03-paper-2": {
            "status": "draft",
            "html": f"""<div class="content-body">
{content_section("Assessment snapshot", "<p><strong>30 marks</strong> · <strong>1h 45m</strong> · <strong>25%</strong> · One prompt, two studied works, sustained comparison. No notes, no texts.</p>")}
{content_section("What Paper 2 is really asking", "<p>Show how two authors use <strong>literary craft</strong> to construct meaning in conversation — not plot proof or theme cataloguing.</p>")}
{content_section("Course-long prep", """<ul class="content-list">
<li><strong>Text Profile</strong> from day one of each work</li>
<li><strong>Paper 2 Matrix</strong> before the exam — text × prompt fit</li>
<li><strong>10-minute planning ritual</strong> on exam day</li>
<li>Avoid the <strong>block essay trap</strong> — thread comparison through every paragraph</li>
</ul>""")}
{link_card("Full Paper 2 guide", "https://ibguides.netlify.app/Paper%202/", "Open Paper 2 · 10 sections", "", "ibguides.netlify.app")}
</div>""",
        },
        "part-vi-ib/04-oral": {
            "status": "draft",
            "html": f"""<div class="content-body">
{content_section("Assessment snapshot", "<p><strong>40 marks</strong> · <strong>15 min</strong> (10 + 5) · <strong>20%</strong> · Two works linked by a student-chosen global issue. By May of grade 11.</p>")}
{content_section("Global issue", """<p>Must name a <strong>mechanism</strong> (what a condition <em>does</em>), not a noun label like “identity.”</p>
<p>Three IB properties — all required: <strong>wide scale</strong>, <strong>transnational</strong>, <strong>locally felt</strong>.</p>
<p>Rehearse the <strong>pivot sentence</strong> between works — the most under-prepared moment.</p>""")}
{link_card("Full Oral guide", "https://ibguides.netlify.app/Oral/", "Open Individual Oral · 10 sections", "", "ibguides.netlify.app")}
</div>""",
        },
        "part-vi-ib/05-hl-essay": {
            "status": "draft",
            "html": f"""<div class="content-body">
{content_section("Assessment snapshot", "<p><strong>20 marks</strong> · <strong>1,200–1,500 words</strong> · <strong>20%</strong> · One work, line of inquiry on cover form. First copy due end of ENG 35.</p>")}
{content_section("Line of inquiry", "<p>Focused, arguable question or claim provable through close reading — <em>not</em> a title, theme label, or Paper 2 thesis. Coursework danger is loss of sharpness (topic survey), not running out of time.</p>")}
{content_section("Supervision", "<p>Three formal supervisor sessions for process advice — not content writing. Revision should target <strong>one criterion at a time</strong> (criteria are marked independently).</p>")}
{link_card("Full HL Essay guide", "https://ibguides.netlify.app/HL%20Essay/", "Open HL Essay · 10 sections", "", "ibguides.netlify.app")}
</div>""",
        },
        "part-vi-ib/06-extended-essay": {
            "status": "draft",
            "html": f"""<div class="content-body">
{content_section("Assessment snapshot", "<p><strong>4,000 words max</strong> · Criteria <strong>A–E</strong> · Graded A–E · Up to 3 bonus diploma points with TOK.</p>")}
{content_section("Two-layer structure", """<p><strong>EE Foundation</strong> — universal criteria, research question, RPF, submission (all subjects).</p>
<p><strong>English EE</strong> — literary method after Foundation: text choice, close reading, critics, sustained argument.</p>""")}
{link_card("Full EE guide", "https://osaeeguide.netlify.app/", "Open EE Mastery Guide", "", "osaeeguide.netlify.app")}
</div>""",
        },
    }


def part7():
    return {
        "part-vii-signature/01-shakespeare-film-festival": {
            "status": "draft",
            "note": "Full Shakespeare Short Film Project assignment — Hamlet and Macbeth festival cycle.",
            "html": """<div class="content-body">
""" + content_section(
                "What the festival is",
                """<p>The <strong>Shakespeare Short Film Project</strong> is the signature community event of our ELA year. Students adapt <strong>one scene</strong> from <em>Hamlet</em> or <em>Macbeth</em> into a short film (approximately <strong>5–10 minutes</strong>) in the style of a <strong>20th- or 21st-century filmmaker</strong> of their choice.</p>
<p>Work may be <strong>individual or in groups of up to four</strong>. You may recruit actors from outside your group, but enrolled students remain the directors and producers. The finished films screen at the <strong>Shakespeare Film Festival</strong> — a focal point for students, families, and the program.</p>""",
                "Shakespeare Short Film Project PDFs",
            ) + content_section(
                "Why it matters to the program",
                """<ul class="content-list">
<li>Turns Shakespeare from text-on-page into <strong>interpretation through craft</strong> — scene choice, tone, and visual language</li>
<li>Builds <strong>film-as-text literacy</strong> alongside literary analysis (see <a href="../part-iii-method/05-film-as-text.html">Part III · Film as Text</a>)</li>
<li>Rehearses the same analytical move as diploma and IB work: <strong>authorial choice + effect</strong> — here, the student is the author</li>
<li>Centres <strong>collaboration, planning, and public presentation</strong> in a year-defining community event</li>
</ul>""",
            ) + table_block(
                "Choose your play",
                f"""<table {T}>
<thead><tr><th>Play</th><th>When studied</th><th>Core story (for scene selection)</th></tr></thead>
<tbody>
<tr><td><strong>Macbeth</strong></td><td>Grade 11</td><td>A Scottish general, told by witches he will be king, murders Duncan at Lady Macbeth&rsquo;s urging; guilt and paranoia drive further violence until his defeat</td></tr>
<tr><td><strong>Hamlet</strong></td><td>Grade 12</td><td>Prince Hamlet, mourning his father, learns Claudius murdered the king; feigned madness and delay lead to a tragic chain ending in nearly everyone&rsquo;s death</td></tr>
</tbody></table>
<p class="body-copy-note">A <em>Romeo and Juliet</em> version of this project exists for the grade 10 unit; the festival cycle centres on <em>Macbeth</em> and <em>Hamlet</em>.</p>""",
                "Shakespeare Short Film Project · Part IV reading program",
            ) + content_section(
                "The task",
                """<blockquote class="pull-quote">Approach Hamlet or Macbeth from the point of view of a 20th- or 21st-century filmmaker of your choice, and adapt one scene into a film that follows the style of that filmmaker.</blockquote>
<p>Shakespeare has been adapted for the screen since the early days of cinema. Your job is not to &ldquo;modernize&rdquo; randomly — it is to make deliberate director-style choices that reinterpret the scene&rsquo;s meaning through craft.</p>""",
                "Shakespeare Short Film Project - Hamlet.pdf",
            ) + table_block(
                "Six project steps",
                f"""<table {T}>
<thead><tr><th>Step</th><th>What you do</th></tr></thead>
<tbody>
<tr><td><strong>1 · Play &amp; director</strong></td><td>Confirm <em>Hamlet</em> or <em>Macbeth</em>; choose a filmmaker/director to emulate from the approved list below</td></tr>
<tr><td><strong>2 · Director research</strong></td><td>Write notes on defining characteristics — visual style, themes, structure, tone, personal background; articulate how they would shoot your scene</td></tr>
<tr><td><strong>3 · Plan &amp; script</strong></td><td>Select scene; script, cast, scout locations; use class time but expect significant work outside school</td></tr>
<tr><td><strong>4 · Film</strong></td><td>Produce 5–10 minute short with a creative title; opening and closing credits including a nod to the emulated director</td></tr>
<tr><td><strong>5 · Written rationale</strong></td><td>One to two pages: craft elements used, scene interpretation through director&rsquo;s style, filmmaking process and choices</td></tr>
<tr><td><strong>6 · View &amp; adapt</strong></td><td>Watch at least <strong>two films or TV episodes</strong> by your chosen filmmaker before filming (check ratings — viewer discretion advised)</td></tr>
</tbody></table>""",
                "Shakespeare Short Film Project PDFs",
            ) + table_block(
                "Director research · what to document",
                f"""<table {T}>
<thead><tr><th>Category</th><th>Questions to answer</th><th>Examples</th></tr></thead>
<tbody>
<tr><td><strong>Visual style</strong></td><td>Colour palettes, framing, camera movement?</td><td>Wes Anderson&rsquo;s symmetry; Tim Burton&rsquo;s gothic aesthetic</td></tr>
<tr><td><strong>Recurring themes</strong></td><td>What ideas return across their work?</td><td>Scorsese — guilt and faith; Nolan — time and perception</td></tr>
<tr><td><strong>Narrative structure</strong></td><td>Linear or nonlinear? Dream logic? Unreliable narration?</td><td>—</td></tr>
<tr><td><strong>Tone &amp; genre</strong></td><td>Comedy, drama, horror, hybrid?</td><td>—</td></tr>
<tr><td><strong>Personal background</strong></td><td>How does culture or biography shape the work?</td><td>Cuarón&rsquo;s <em>Roma</em> and Mexican heritage</td></tr>
<tr><td><strong>Craft elements</strong></td><td>Shots, angles, sound, transitions, lighting, framing, acting</td><td>Apply all of these to your scene plan</td></tr>
</tbody></table>""",
                "Shakespeare Short Film Project - Hamlet.pdf §2",
            ) + content_section(
                "Written rationale · what to include",
                """<ul class="content-list">
<li>Which director-style elements you used and <em>why</em></li>
<li>How you interpreted the Shakespeare scene through that craft</li>
<li>Your filmmaking process — casting, locations, technical choices, revisions</li>
<li>Any constraints, discoveries, or collaborative decisions worth explaining</li>
</ul>
<p>The rationale is the analytical companion to the film — it should read like craft argument, not plot summary.</p>""",
                "Shakespeare Short Film Project PDFs §5",
            ) + table_block(
                "Approved filmmakers (choose one)",
                f"""<table {T}>
<thead><tr><th colspan="3">20th–21st century directors — research on IMDB, Wikipedia, or official sites</th></tr></thead>
<tbody>
<tr><td>Agnès Varda</td><td>Akira Kurosawa</td><td>Alfonso Cuarón</td></tr>
<tr><td>Alfred Hitchcock</td><td>Ava DuVernay</td><td>Baz Luhrmann</td></tr>
<tr><td>Bong Joon-ho</td><td>Christopher Guest</td><td>Christopher Nolan</td></tr>
<tr><td>Coen Brothers</td><td>Damien Chazelle</td><td>Darren Aronofsky</td></tr>
<tr><td>David Fincher</td><td>David Lynch</td><td>Debra Granik</td></tr>
<tr><td>Deepa Mehta</td><td>Emerald Fennell</td><td>Francis Ford Coppola</td></tr>
<tr><td>Francis Lawrence</td><td>Frank Darabont</td><td>Greta Gerwig</td></tr>
<tr><td>Guillermo del Toro</td><td>Guy Ritchie</td><td>Jean-Pierre Jeunet</td></tr>
<tr><td>Jim Jarmusch</td><td>John Carney</td><td>Jordan Peele</td></tr>
<tr><td>Julie Taymor</td><td>Kathryn Bigelow</td><td>Lynne Ramsay</td></tr>
<tr><td>Martin Scorsese</td><td>Michael Moore</td><td>Monty Python</td></tr>
<tr><td>Nora Ephron</td><td>Richard Linklater</td><td>Robert Eggers</td></tr>
<tr><td>Sam Levinson</td><td>Sarah Polley</td><td>Sergio Leone</td></tr>
<tr><td>Sofia Coppola</td><td>Stanley Kubrick</td><td>Steven Spielberg</td></tr>
<tr><td>Taika Waititi</td><td>The Wachowskis</td><td>Tim Burton</td></tr>
<tr><td>Wes Anderson</td><td>Wong Kar-wai</td><td>Yorgos Lanthimos</td></tr>
</tbody></table>""",
                "Shakespeare Short Film Project PDFs §6",
            ) + table_block(
                "Typical year timeline",
                f"""<table {T}>
<thead><tr><th>Phase</th><th>When</th><th>What happens</th></tr></thead>
<tbody>
<tr><td><strong>Shakespeare unit</strong></td><td>Grade 11 (<em>Macbeth</em>) or 12 (<em>Hamlet</em>)</td><td>Close reading, discussion, scene work in class</td></tr>
<tr><td><strong>Director study</strong></td><td>Early project window</td><td>Choose filmmaker; watch 2+ works; complete style notes (Step 2)</td></tr>
<tr><td><strong>Pre-production</strong></td><td>Mid project window</td><td>Scene selection, script, casting, locations (Step 3)</td></tr>
<tr><td><strong>Production</strong></td><td>Class + outside school</td><td>Filming; most groups need time beyond class (Step 4)</td></tr>
<tr><td><strong>Post-production &amp; rationale</strong></td><td>Before deadline</td><td>Edit, credits, submit film + 1–2 page rationale (Steps 4–5)</td></tr>
<tr><td><strong>Festival screening</strong></td><td>End of unit / term</td><td>Community screening of finished films — families welcome</td></tr>
</tbody></table>""",
                "Program calendar · Shakespeare Film Festival",
            ) + content_section(
                "Student and family expectations",
                """<ul class="content-list">
<li><strong>Time:</strong> Class time is provided, but filming and editing usually require substantial work outside school hours</li>
<li><strong>Teams:</strong> Up to four enrolled students per group; outside actors permitted with director/producer roles staying in-class</li>
<li><strong>Content:</strong> Check ratings before viewing filmmaker reference works; choose scene and style appropriate for school screening</li>
<li><strong>Festival:</strong> Finished films are screened for the school community — plan for a public audience</li>
<li><strong>Support:</strong> Families can help with logistics (locations, transport) but creative and analytical work remains the student&rsquo;s</li>
</ul>""",
            ) + callout(
                "Skills connection",
                """<p><strong>Close reading</strong> — scene selection and line-level interpretation · <strong>Film-as-text</strong> — director style analysis (<a href="../part-iii-method/05-film-as-text.html">angles, shots, sound</a>) · <strong>Collaboration</strong> — production roles · <strong>Written craft rationale</strong> — same analytical contract as Parts III and V</p>""",
            ) + """</div>""",
        },
        "part-vii-signature/02-in-action": {
            "status": "draft",
            "note": "Classroom artifacts, reference sheets, and CART process samples from In action materials.",
            "html": """<div class="content-body">
""" + content_section(
                "What this page shows",
                """<p>These are real classroom materials — parent notices, foundation references, and student process work — that show how the method in <a href="../part-iii-method/index.html">Part III</a> and assessments in <a href="../part-v-diploma/index.html">Part V</a> look in practice.</p>
<p>Other <em>In action</em> sources already live elsewhere in the guide: <a href="../part-iii-method/02-annotation.html">annotation checklist</a>, <a href="../part-iii-method/04-discussion.html">discussion guidelines</a>, <a href="../part-iii-method/05-film-as-text.html">film terminology</a>, and the <a href="../part-v-diploma/01-cart.html">CART arc diagram</a>.</p>""",
            ) + content_section(
                "Visual literacy · Blindspotting (parent notice)",
                """<p><em>May 2024 · ELA 30-1 @ OSA</em></p>
<p>Our grade 12 visual literacy unit culminates in <strong>Blindspotting</strong> — chosen because it extends course themes of social prejudice (race, gender, class, belief) and demonstrates character transformation plus the film techniques studied in class.</p>
<p><strong>Rating:</strong> 14A in Canada — primarily for explicit and racially charged language; some violence. Language and violence serve the film&rsquo;s perspective on those themes.</p>
<p>Students were informed in advance; a substitute text is available on request, though those students may miss class discussions tied to the unit. The film has been used successfully in prior classes with engaged student response.</p>
<p>Other 14A films that may appear in the course include <em>Blade Runner 2049</em> and <em>V for Vendetta</em> — both support visual literacy and diploma preparation.</p>
<p class="body-copy-note">Film profile and diploma angles: <a href="../part-iv-texts/05-text-quick-guide.html#blindspotting">Text Quick Guide · Blindspotting</a></p>""",
                "In action/Blindspotting Film Letter.docx",
            ) + table_block(
                "Short story elements · setting",
                f"""<table {T}>
<thead><tr><th>Element</th><th>What to notice</th></tr></thead>
<tbody>
<tr><td><strong>Place</strong></td><td>Country, city, indoors/outdoors, building, home</td></tr>
<tr><td><strong>Time</strong></td><td>Year, season, time of day, decade, political/cultural moment</td></tr>
<tr><td><strong>Mood / atmosphere</strong></td><td>Weather, music, description — emotional feel of the story</td></tr>
<tr><td><strong>Function</strong></td><td>Does setting shape conflict? Provide atmosphere? Reveal character or theme?</td></tr>
</tbody></table>""",
                "In action/Short Story Elements.docx",
            ) + table_block(
                "Short story elements · plot structure",
                f"""<table {T}>
<thead><tr><th>Stage</th><th>Role</th></tr></thead>
<tbody>
<tr><td><strong>Introduction / exposition</strong></td><td>Background needed to understand events and characters</td></tr>
<tr><td><strong>Initial incident</strong></td><td>First event that sets the story in motion</td></tr>
<tr><td><strong>Rising action</strong></td><td>Incidents that develop conflict and build suspense; foreshadowing often appears here</td></tr>
<tr><td><strong>Climax</strong></td><td>Moment of highest tension or significance — often the turning point</td></tr>
<tr><td><strong>Falling action</strong></td><td>How the conflict moves toward resolution after the climax</td></tr>
<tr><td><strong>Resolution</strong></td><td>Conflict resolved — not always tidy or happy</td></tr>
</tbody></table>
<p class="body-copy-note">This skeleton is a common pattern, not a rule — authors rearrange and manipulate structure deliberately.</p>""",
                "In action/Short Story Elements.docx",
            ) + table_block(
                "Short story elements · conflict types",
                f"""<table {T}>
<thead><tr><th>Type</th><th>Description</th></tr></thead>
<tbody>
<tr><td><strong>Person vs self</strong> (internal)</td><td>Dilemma only the character can resolve</td></tr>
<tr><td><strong>Person vs person</strong></td><td>Opposition from another character</td></tr>
<tr><td><strong>Person vs nature</strong></td><td>Struggle against natural forces</td></tr>
<tr><td><strong>Person vs society</strong></td><td>Opposition to a group or social order</td></tr>
<tr><td><strong>Person vs supernatural</strong></td><td>Conflict with supernatural force or experience</td></tr>
</tbody></table>""",
                "In action/Short Story Elements.docx",
            ) + content_section(
                "Short story elements · point of view, character, theme",
                """<p><strong>Narrative POV:</strong> First person (I/we) · third-person omniscient (all-knowing narrator) · third-person limited (one character&rsquo;s perspective). Ask what the narrator can and cannot know.</p>
<p><strong>Character:</strong> Revealed through what others say, actions, dialogue/thought, and physical description. <em>Flat</em> vs <em>round</em>; <em>static</em> vs <em>dynamic</em>; archetypal/stock types.</p>
<p><strong>Theme:</strong> One-sentence universal moral message — derived from protagonist change, central conflict and resolution, and title clues. Theme is sensed through careful reading, not a single line in the text.</p>""",
                "In action/Short Story Elements.docx",
            ) + content_section(
                "Short story elements · style & mood",
                """<p><strong>Style:</strong> diction · tone · figurative language (simile, metaphor, personification, irony, symbolism) · dialogue · imagery.</p>
<p><strong>Mood:</strong> Emotion the story creates in the reader — built indirectly through setting, character, events, and style. Mood is not stated; it is sensed. Tone is the author&rsquo;s attitude toward the subject and may diverge from mood (e.g. satire).</p>""",
                "In action/Short Story Elements.docx",
            ) + image_block(
                "CART process · OTRR brainstorming",
                "../In%20action/OTRR%20CART%20brainstorming.JPG",
                "Student brainstorming for On the Rainy River CART essay",
                "Early diploma prep: mapping topic connections, character moments, and evidence before thesis drafting.",
                "In action/OTRR CART brainstorming.JPG",
            ) + image_block(
                "CART process · thesis attempts",
                "../In%20action/OTRR%20CART%20Thesis%20Attempts.JPG",
                "Multiple thesis attempts for On the Rainy River",
                "Shows iterative thesis work — moving from topic-level statements toward arguable cause → effect claims.",
                "In action/OTRR CART Thesis Attempts.JPG",
            ) + content_section(
                "How these connect to the guide",
                """<ul class="content-list">
<li><strong>Blindspotting notice</strong> → <a href="../part-iii-method/05-film-as-text.html">Film as Text</a> + grade 12 visual literacy; profile at <a href="../part-iv-texts/05-text-quick-guide.html#blindspotting">Text Quick Guide</a></li>
<li><strong>Short story elements</strong> → foundation for <a href="../part-iii-method/02-annotation.html">annotation</a> and close reading before analytical writing</li>
<li><strong>OTRR CART artifacts</strong> → <a href="../part-v-diploma/01-cart.html">CART method</a> (topic decoding, transformation arc, thesis iteration)</li>
</ul>""",
            ) + """</div>""",
        },
    }


def part8():
    method_rows = """<tr><td><strong>Analytical contract</strong></td><td>Named authorial choice + specific moment + argued effect — the move rewarded across Alberta and IB writing</td></tr>
<tr><td><strong>Authorial choice</strong></td><td>Deliberate craft decision (diction, structure, POV, sound, etc.) with traceable effect on meaning or reader</td></tr>
<tr><td><strong>Micro-claim (T·M·E)</strong></td><td>Technique · Moment · Effect — smallest unit that still argues; margin work should produce these, not highlight colour</td></tr>
<tr><td><strong>Five-move paragraph</strong></td><td>Claim → technique + evidence → effect → evaluation → link (to thesis, guiding question, GI, or LOI)</td></tr>
<tr><td><strong>Macro / micro</strong></td><td>Macro = whole-text choices (structure, voice, chronology); micro = sentence-level craft — strong work connects both</td></tr>
<tr><td><strong>Portable observation</strong></td><td>Technique + effect claim deployable across multiple Paper 2 prompt types — course-long reading goal</td></tr>
<tr><td><strong>Evidence bank</strong></td><td>Course-long collection of essay-ready textual moments tied to craft analysis (HL Essay, EE, diploma prep)</td></tr>
<tr><td><strong>STEAL</strong></td><td>Character-reading frame: Speech, Thoughts, Effect on others, Actions, Looks — builds observations beyond plot summary</td></tr>"""

    organising_rows = """<tr><td><strong>Topic</strong></td><td>Content area (e.g. grief, power, identity) — not arguable on its own; cannot open a paragraph</td></tr>
<tr><td><strong>Theme</strong></td><td>Craft-grounded claim about what a text argues — better than topic, but can still be too broad</td></tr>
<tr><td><strong>Diploma topic</strong></td><td>Alberta exam prompt for CART or PRTT — must be decoded before writing (keywords, cause → effect)</td></tr>
<tr><td><strong>Guiding question</strong></td><td>Paper 1 exam-set contract per unseen text — parse and answer with line-level evidence</td></tr>
<tr><td><strong>Global issue (GI)</strong></td><td>Mechanism-based, transnational organising principle linking two works (Individual Oral) — not a theme label</td></tr>
<tr><td><strong>Line of inquiry (LOI)</strong></td><td>Focused, arguable question on one work (HL Essay) — stated on cover form</td></tr>
<tr><td><strong>Research question (RQ)</strong></td><td>Focused, investigable question at Extended Essay scale — not a topic area</td></tr>
<tr><td><strong>Directional statement</strong></td><td>CART introduction move after thesis — previews how the essay will use the text to support the argument</td></tr>"""

    alberta_rows = """<tr><td><strong>CART</strong></td><td>Critical Analytical Response to Text — author → text → diploma topic; one text, one character, craft-tied argument</td></tr>
<tr><td><strong>PRTT</strong></td><td>Personal Response to Text — reader's response to unseen text and topic; analytical, hybrid, creative, or personal format</td></tr>
<tr><td><strong>Reading Comprehension</strong></td><td>Part B multiple-choice — precise effect of specific textual or visual details</td></tr>
<tr><td><strong>CART character</strong></td><td>Single character whose transformation arc proves the diploma topic</td></tr>
<tr><td><strong>Transformation arc</strong></td><td>Who they were → pressure point → result → lesson about the topic</td></tr>
<tr><td><strong>Universal human truth</strong></td><td>Arguable claim about human experience the character arc demonstrates — thesis-level synthesis</td></tr>
<tr><td><strong>Echoes</strong></td><td>PRTT technique — weave borrowed diction, imagery, motifs, or register from the source text into your own writing</td></tr>
<tr><td><strong>Statement of Intent</strong></td><td>~100-word planning-page note (PRTT creative/personal) explaining format, idea, and stylistic choices</td></tr>"""

    ib_rows = """<tr><td><strong>Text profile</strong></td><td>Course-long document: voice, structure, time, language, imagery, character, setting — feeds Paper 2 and HL Essay</td></tr>
<tr><td><strong>Paper 2 Matrix</strong></td><td>Maps each studied text against common prompt types — pre-exam fit rating</td></tr>
<tr><td><strong>Comparative threading</strong></td><td>Genuine comparison woven through each paragraph — not alternating mini-essays on each text</td></tr>
<tr><td><strong>Block essay</strong></td><td>All of Text A, then all of Text B — primary Paper 2 structural failure; comparison disappears</td></tr>
<tr><td><strong>Best-fit marking</strong></td><td>IB rubric applied per criterion independently — strong A does not rescue weak C</td></tr>
<tr><td><strong>Ceiling pattern</strong></td><td>Habitual error that caps work at a band (e.g. technique spotted but effect asserted, walkthrough structure, vague GI)</td></tr>
<tr><td><strong>Text reuse rule</strong></td><td>Same work cannot be used for different official IB assessments — confirm with coordinator</td></tr>"""

    return {
        "part-viii-resources/01-external-resources": {
            "status": "draft",
            "html": f"""<div class="content-body">
{table_block("Extra resources", f"""<table {T}>
<thead><tr><th>Resource</th><th>Use</th></tr></thead>
<tbody>
<tr><td><strong>ThinkIB</strong></td><td>IB classroom resources — every student has access</td></tr>
<tr><td><strong>Solaro</strong></td><td>Reading comprehension — via Edmonton Public Library</td></tr>
<tr><td><strong>Alberta Exam Bank</strong></td><td>Practice exams (fee required)</td></tr>
<tr><td><strong>OSA Tutoring/Mentoring</strong></td><td>Student support for courses and school life</td></tr>
</tbody></table>""", "OSA FAQ")}
{content_section("Reference letters", """<ul class="content-list">
<li>Ask <strong>early</strong> — teachers need time for thoughtful letters</li>
<li>Provide <strong>specific information</strong> to include</li>
<li>Be clear about <strong>length, due date, and requirements</strong></li>
</ul>""", "OSA FAQ")}
</div>""",
        },
        "part-viii-resources/02-getting-better": {
            "status": "draft",
            "html": f"""<div class="content-body">
{content_section("For parents", """<ul class="content-list">
<li>Help students stay caught up across <em>all</em> subjects — falling behind in one spills over</li>
<li>Ensure readiness to learn — sleep and health affect focus and retention</li>
<li>Encourage reading for enjoyment alongside school texts</li>
<li>Offer general support — remind students they are capable</li>
</ul>""", "OSA FAQ")}
{content_section("For students", """<ul class="content-list">
<li>Start with teacher communication — come with <strong>specific questions</strong></li>
<li>Read on your own — comprehension and vocabulary pay off long-term</li>
<li>Use exemplar resources to study assignment shape (see Part V and IB guides)</li>
<li>Participate purposefully in class discussion</li>
<li>Study partners from the same class help retention</li>
<li>Practice writing — growth comes from volume + feedback</li>
<li>AI tools: same honesty rules; optional pointed feedback on <em>your</em> draft if used carefully</li>
</ul>""", "OSA FAQ")}
</div>""",
        },
        "part-viii-resources/03-glossary": {
            "status": "draft",
            "note": "Method, Alberta, and IB program terms — shared vocabulary across the guide.",
            "html": f"""<div class="content-body">
{content_section("How to use this glossary", """<p>Terms appear throughout Parts III–VI and in classroom feedback. When a teacher marks &ldquo;too thematic&rdquo; or &ldquo;block structure,&rdquo; this page is the reference. Alberta diploma terms apply to all students; IB terms apply to the HL pathway.</p>""")}
{table_block("Method & reading terms", f"""<table {T}>
<thead><tr><th>Term</th><th>Definition</th></tr></thead>
<tbody>{method_rows}</tbody></table>""", "Part III · IB-ELA-Course-Guide-Context.md §2")}
{table_block("Topic, theme & organising principles", f"""<table {T}>
<thead><tr><th>Term</th><th>Definition</th></tr></thead>
<tbody>{organising_rows}</tbody></table>""", "IB-ELA-Course-Guide-Context.md §2")}
{table_block("Alberta diploma terms", f"""<table {T}>
<thead><tr><th>Term</th><th>Definition</th></tr></thead>
<tbody>{alberta_rows}</tbody></table>""", "Part V · Text Quick Guide · diploma study guides")}
{table_block("IB assessment terms", f"""<table {T}>
<thead><tr><th>Term</th><th>Definition</th></tr></thead>
<tbody>{ib_rows}</tbody></table>""", "IB-ELA-Course-Guide-Context.md §§5–11")}
{content_section("Where terms live in the guide", """<ul class="content-list">
<li><strong>Method</strong> — <a href="../part-iii-method/01-analytical-contract.html">§01 Analytical contract</a>, <a href="../part-iii-method/02-annotation.html">§02 Annotation</a>, <a href="../part-iii-method/06-literary-lenses.html">§06 Lenses</a></li>
<li><strong>Alberta</strong> — <a href="../part-v-diploma/01-cart.html">Part V · CART</a>, <a href="../part-v-diploma/02-prtt.html">PRTT</a>, <a href="../part-iv-texts/05-text-quick-guide.html">Text Quick Guide</a></li>
<li><strong>IB</strong> — <a href="../part-vi-ib/index.html">Part VI orientation</a> · <a href="https://ibguides.netlify.app/" target="_blank" rel="noopener">ibguides.netlify.app</a></li>
</ul>""")}
</div>""",
        },
        "part-viii-resources/04-rubrics-appendix": {
            "status": "draft",
            "note": "Rubric index — links to Part V method pages, Part VI orientations, ibguides, and Rubrics/ source files.",
            "html": f"""<div class="content-body">
{content_section("How to use this appendix", """<p>This page is an <strong>index</strong>, not a duplicate of full rubric language. Use it to find the right method page, orientation, external guide, or source document.</p>
<ul class="content-list">
<li><strong>Alberta (CART, PRTT):</strong> Full method, practical rubric definitions, and exemplars — <a href="../part-v-diploma/index.html">Part V · Diploma Hub</a>.</li>
<li><strong>IB (Paper 1, 2, Oral, HL Essay):</strong> Orientation in <a href="../part-vi-ib/index.html">Part VI</a>; full criteria prose, tools, and exemplars — <a href="https://ibguides.netlify.app/" target="_blank" rel="noopener">ibguides.netlify.app</a>.</li>
<li><strong>Extended Essay:</strong> <a href="https://osaeeguide.netlify.app/" target="_blank" rel="noopener">osaeeguide.netlify.app</a> · <a href="../part-vi-ib/06-extended-essay.html">Part VI · EE orientation</a>.</li>
</ul>""")}
{callout("Best-fit marking (IB)", """<p>Markers choose the band that <em>best describes</em> the work for each criterion — not an average across criteria. Revision should target <strong>one criterion at a time</strong>. Full band descriptors and &ldquo;what markers reward&rdquo; prose live in ibguides — not repeated here.</p>""")}
{table_block("Alberta rubrics · quick index", f"""<table {T}>
<thead><tr><th>Assessment</th><th>Criteria</th><th>Full method &amp; rubric detail</th><th>Source file</th></tr></thead>
<tbody>
<tr><td><strong>CART</strong></td><td>Thought &amp; Understanding · Supporting Evidence · Form &amp; Structure · Matters of Choice · Matters of Correctness</td><td><a href="../part-v-diploma/01-cart.html">Part V · CART</a> (summary + practical definitions)</td><td><a href="../Rubrics/Basic%20Cart%20Rubric.docx">Basic Cart Rubric.docx</a></td></tr>
<tr><td><strong>PRTT</strong></td><td>Ideas and Impressions · Presentation</td><td><a href="../part-v-diploma/02-prtt.html">Part V · PRTT</a> (summary table)</td><td><a href="../Rubrics/PRTT%20Rubric.xlsx">PRTT Rubric.xlsx</a></td></tr>
</tbody></table>""", "Rubrics/ · Part V diploma hub")}
{table_block("IB rubrics · quick index", f"""<table {T}>
<thead><tr><th>Component</th><th>Marks · weight</th><th>Orientation</th><th>Full prep guide</th><th>Official rubric file</th></tr></thead>
<tbody>
<tr><td><strong>Paper 1</strong></td><td>40 · 35%</td><td><a href="../part-vi-ib/02-paper-1.html">Part VI · Paper 1</a></td><td><a href="https://ibguides.netlify.app/Paper%201/" target="_blank" rel="noopener">ibguides · Paper 1</a></td><td><a href="../Rubrics/Paper%201%20Rubric.docx">Paper 1 Rubric.docx</a></td></tr>
<tr><td><strong>Paper 2</strong></td><td>30 · 25%</td><td><a href="../part-vi-ib/03-paper-2.html">Part VI · Paper 2</a></td><td><a href="https://ibguides.netlify.app/Paper%202/" target="_blank" rel="noopener">ibguides · Paper 2</a></td><td><a href="../Rubrics/Paper%202%20Rubric.docx">Paper 2 Rubric.docx</a></td></tr>
<tr><td><strong>Individual Oral</strong></td><td>40 · 20%</td><td><a href="../part-vi-ib/04-oral.html">Part VI · Oral</a></td><td><a href="https://ibguides.netlify.app/Oral/" target="_blank" rel="noopener">ibguides · Oral</a></td><td><a href="../Rubrics/Individual%20Oral%20Rubric.pdf">Individual Oral Rubric.pdf</a></td></tr>
<tr><td><strong>HL Essay</strong></td><td>20 · 20%</td><td><a href="../part-vi-ib/05-hl-essay.html">Part VI · HL Essay</a></td><td><a href="https://ibguides.netlify.app/HL%20Essay/" target="_blank" rel="noopener">ibguides · HL Essay</a></td><td><a href="../Rubrics/HL%20Essay%20Rubric.xlsx">HL Essay Rubric.xlsx</a></td></tr>
<tr><td><strong>Extended Essay</strong></td><td>A–E grade</td><td><a href="../part-vi-ib/06-extended-essay.html">Part VI · EE</a></td><td><a href="https://osaeeguide.netlify.app/" target="_blank" rel="noopener">osaeeguide.netlify.app</a></td><td>IB subject guide</td></tr>
</tbody></table>
<p class="body-copy-note">HL component weights and OSA timing: <a href="../part-vi-ib/01-ib-overview.html#hl-assessment-map">Part VI · HL assessment map</a> (canonical).</p>""", "Rubrics/ · ibguides.netlify.app")}
{table_block("Source documents · Rubrics folder", f"""<table {T}>
<thead><tr><th>File</th><th>Assessment</th></tr></thead>
<tbody>
<tr><td><a href="../Rubrics/Basic%20Cart%20Rubric.docx">Basic Cart Rubric.docx</a></td><td>Alberta CART · official five-level descriptors</td></tr>
<tr><td><a href="../Rubrics/CART%20Rubric%20Practical%20Definitions.docx">CART Rubric Practical Definitions.docx</a></td><td>Alberta CART · classroom translation of descriptors</td></tr>
<tr><td><a href="../Rubrics/PRTT%20Rubric.xlsx">PRTT Rubric.xlsx</a></td><td>Alberta PRTT · Ideas &amp; Impressions + Presentation</td></tr>
<tr><td><a href="../Guides/Alberta%20Diploma/Personal%20Response%20Writing/PRTT%20Rubric%20for%20Printing.docx">PRTT Rubric for Printing.docx</a></td><td>Alberta PRTT · printable classroom copy</td></tr>
<tr><td><a href="../Rubrics/Paper%201%20Rubric.docx">Paper 1 Rubric.docx</a></td><td>IB Paper 1 · Criteria A–D</td></tr>
<tr><td><a href="../Rubrics/Paper%202%20Rubric.docx">Paper 2 Rubric.docx</a></td><td>IB Paper 2 · Criteria A–D</td></tr>
<tr><td><a href="../Rubrics/Individual%20Oral%20Rubric.pdf">Individual Oral Rubric.pdf</a></td><td>IB Individual Oral · Criteria A–D</td></tr>
<tr><td><a href="../Rubrics/HL%20Essay%20Rubric.xlsx">HL Essay Rubric.xlsx</a></td><td>IB HL Essay · Criteria A–D</td></tr>
</tbody></table>""", "Rubrics/")}
</div>""",
        },
    }
