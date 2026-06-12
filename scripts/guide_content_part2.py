# -*- coding: utf-8 -*-
"""Parts III–VIII content — imported by guide_content.py"""

from content_helpers import callout, content_section, image_block, link_card, pending, table_block
from text_profiles_render import render_all as render_text_profiles

T = 'class="content-table verb-table"'


def part3():
    return {
        "part-iii-method/01-analytical-contract": {
            "status": "draft",
            "note": "Core method from IB Assessment Mastery Suite — shared across Alberta and IB.",
            "html": """<div class="content-body">
""" + content_section(
                "The central analytical move",
                """<blockquote class="pull-quote">Technique without effect is feature-spotting. Effect without technique is assertion.</blockquote>
<p>Across every assessment, the mark scheme rewards the same contract:</p>
<ul class="content-list">
<li><strong>Description</strong> — what happens / what the text is about</li>
<li><strong>Craft analysis</strong> — named authorial choice + specific textual moment + argued effect</li>
</ul>
<p><strong>Micro-claim (T · M · E):</strong> Technique · Moment · Effect — the smallest unit that still argues. Margin work should produce claims, not highlight colour.</p>""",
                "Guides/IB/IB-ELA-Course-Guide-Context.md §2",
            ) + content_section(
                "Macro vs micro",
                """<p><strong>Macro</strong> — structure, narrative voice, chronology, form — choices shaping the whole text.</p>
<p><strong>Micro</strong> — syntax, diction, sound, figurative language — fine-grain choices at sentence level.</p>
<p>High-scoring work connects levels: analyse how micro choices reinforce macro patterns.</p>""",
            ) + link_card(
                "Authorial choice checklist",
                "https://ibguides.netlify.app/authorial-choice-checklist.html",
                "Open shared checklist",
                "Technique reference used across Paper 1, Paper 2, Oral, and HL Essay prep.",
                "ibguides.netlify.app",
            ) + """</div>""",
        },
        "part-iii-method/02-annotation": {
            "status": "partial",
            "note": "Passage-analysis method drafted; sample annotated page still to add.",
            "html": """<div class="content-body">
""" + content_section(
                "What annotation should produce",
                """<p>Annotations should demonstrate thoughtful connection to the text’s premises and literary devices — comments that accomplish varied purposes: summary, questions, theme, vocabulary, structure, author’s craft.</p>
<p>Strong annotation reflects the <strong>what, how, and why</strong> of the text (about the text, in the text, beyond the text) with supporting details that develop understanding — not isolated highlights.</p>""",
                "In action/Annotation Checklist.docx",
            ) + table_block(
                "Annotation quality indicators",
                f"""<table {T}>
<thead><tr><th>At proficient / strong levels, annotations…</th></tr></thead>
<tbody>
<tr><td>Appear throughout the text — beginning, middle, and end</td></tr>
<tr><td>Move beyond surface plot to analysis and interpretation</td></tr>
<tr><td>Mark patterns, contrasts, and anomalies</td></tr>
<tr><td>Connect to theme or premise with considered understanding of devices and effects</td></tr>
<tr><td>Use a deliberate strategy serving multiple purposes</td></tr>
</tbody></table>""",
                "In action/Annotation Checklist.docx",
            ) + content_section(
                "How to analyze a literary passage",
                """<p>Literary analysis moves through three stages — the same moves strong annotation should rehearse in the margin:</p>
<ol class="content-list ordered">
<li><strong>Comprehension</strong> — basic understanding of how the story fits together</li>
<li><strong>Interpretation</strong> — close reading of stated and implied details</li>
<li><strong>Conclusions</strong> — synthesis into theme, author message, or argued claim</li>
</ol>
<p>This connects directly to the <a href="01-analytical-contract.html">analytical contract</a>: comprehension establishes <em>what</em> happens; interpretation names <em>how</em> craft produces effect; conclusions argue <em>why</em> it matters.</p>""",
                "Context Documents/How to analyze a literary passage.docx",
            ) + table_block(
                "Stage 1 · Comprehension (read once for the whole)",
                f"""<table {T}>
<thead><tr><th>Focus</th><th>Questions to answer</th></tr></thead>
<tbody>
<tr><td><strong>Setting</strong></td><td>Where and when? If unstated, what is implied (social context, atmosphere)?</td></tr>
<tr><td><strong>Characters</strong></td><td>Who matters? What are their defining traits at this stage?</td></tr>
<tr><td><strong>Plot</strong></td><td>What events link beginning → middle → end? Can you state the basic arc in one pass?</td></tr>
</tbody></table>
<p class="body-copy-note">Comprehension checks: Does the whole make sense? Do you understand the sequence of events before you interpret details?</p>""",
                "How to analyze a literary passage.docx",
            ) + table_block(
                "Stage 2 · Interpretation (close reading)",
                f"""<table {T}>
<thead><tr><th>Focus</th><th>What to examine</th></tr></thead>
<tbody>
<tr><td><strong>Setting (deeper)</strong></td><td>Implied time, place, social world — how does environment shape action?</td></tr>
<tr><td><strong>Characters (deeper)</strong></td><td>Motivation, contrast, change — what do choices and dialogue reveal beyond plot?</td></tr>
<tr><td><strong>Plot (deeper)</strong></td><td>Exposition, rising action, climax, resolution — which moments carry the most pressure?</td></tr>
<tr><td><strong>Author style &amp; language</strong></td><td>POV, imagery, symbolism, sound, syntax, repetition, irony — assume deliberate choices; ask what purpose each serves</td></tr>
</tbody></table>""",
                "How to analyze a literary passage.docx",
            ) + content_section(
                "Literary devices in interpretation",
                """<p>At the interpretation stage, name the device, then argue its effect — not just its presence. Common starting points:</p>
<ul class="content-list">
<li><strong>Point of view</strong> — who sees and who knows? (first, third limited, third omniscient)</li>
<li><strong>Imagery &amp; diction</strong> — what pictures or connotations does the language create?</li>
<li><strong>Symbolism &amp; motif</strong> — what recurs and what does it accumulate toward?</li>
<li><strong>Structure &amp; contrast</strong> — foils, suspense, hubris, irony — how do parts comment on each other?</li>
</ul>
<p>Margin notes at this stage should produce <strong>micro-claims</strong> (technique · moment · effect), not colour-coded highlights alone.</p>""",
                "How to analyze a literary passage.docx · Part III §01 analytical contract",
            ) + content_section(
                "Stage 3 · Drawing conclusions",
                """<p>Bring comprehension and interpretation together into an argued whole:</p>
<ul class="content-list">
<li><strong>Theme</strong> — what governing ideas emerge across setting, character, plot, and craft?</li>
<li><strong>Message or moral</strong> — what does the work suggest about human experience or values?</li>
<li><strong>Author commentary</strong> — what position does the text take on the topic or question you are pursuing?</li>
</ul>
<p>There is no single correct conclusion — but conclusions must be <em>earned</em> by the evidence and interpretation you have built. In diploma and IB writing, this stage becomes your thesis and directional plan.</p>""",
                "How to analyze a literary passage.docx",
            ) + callout(
                "Worked example · compression",
                """<p><strong>Comprehension:</strong> Hare boasts; tortoise accepts; hare naps; tortoise wins.</p>
<p><strong>Interpretation:</strong> Hare&rsquo;s nap shows contempt (character); steady plodding vs. burst speed (contrast); moral stated plainly at close (author choice).</p>
<p><strong>Conclusion:</strong> Perseverance outlasts hubris — a simple fable, but the same three-stage move scales to Hamlet, Gatsby, or a diploma unseen poem.</p>""",
            ) + pending("Image", "Optional", "Sample annotated page", "Teacher model with visible margin claims.", "In action/") + """</div>""",
        },
        "part-iii-method/03-paragraph-architecture": {
            "status": "partial",
            "html": """<div class="content-body">
""" + table_block(
                "The five-move paragraph",
                f"""<table {T}>
<thead><tr><th>Move</th><th>Function</th></tr></thead>
<tbody>
<tr><td><strong>1. Claim</strong></td><td>Topic sentence advancing the organising question or thesis</td></tr>
<tr><td><strong>2. Technique + evidence</strong></td><td>Named choice with quoted or line-referenced moment</td></tr>
<tr><td><strong>3. Effect</strong></td><td>What it does to meaning, tone, reader positioning</td></tr>
<tr><td><strong>4. Evaluation</strong></td><td>Why the choice matters for the argument</td></tr>
<tr><td><strong>5. Link</strong></td><td>Back to thesis, guiding question, global issue, or comparative thread</td></tr>
</tbody></table>
<p class="body-copy-note">Under time pressure, moves may compress — but all five should be present somewhere in the paragraph for full analytical credit.</p>""",
                "Guides/IB/IB-ELA-Course-Guide-Context.md §2",
            ) + image_block(
                "Arc of the CART",
                "../In%20action/Arc%20of%20the%20CART.JPG",
                "CART transformation arc diagram",
                "Visual model for character transformation in Alberta analytical writing.",
                "In action/Arc of the CART.JPG",
            ) + pending("Examples", "Summary", "Weak vs strong topic sentences", "Modeled rewrites from diploma and IB exemplars.", "Guides/Alberta Diploma · ibguides") + """</div>""",
        },
        "part-iii-method/04-discussion": {
            "status": "draft",
            "html": """<div class="content-body">
""" + content_section(
                "Classroom discussion guidelines",
                """<ul class="content-list">
<li>Allow everyone a chance to speak</li>
<li>Listen respectfully and actively</li>
<li>Criticize ideas, not individuals</li>
<li>Commit to learning, not debating</li>
<li>Avoid blame, speculation, and inflammatory language</li>
<li>Strive for intellectual humility — grapple with challenging ideas</li>
<li>Differentiate opinion from informed knowledge; hold opinions lightly</li>
<li>Let go of anecdotal evidence; look at broader patterns</li>
<li>Notice defensive reactions; use them for self-knowledge</li>
<li>Recognize how social positionality informs perspectives</li>
<li>Differentiate safety and comfort — accept discomfort for growth</li>
<li>Avoid assumptions about others based on perceived social group</li>
</ul>""",
                "In action/Classroom Discussion Guidelines.docx",
            ) + content_section(
                "Why discussion matters",
                """<p>Purposeful engagement with materials and class discussion helps students understand and retain knowledge. Study partners from the same class — checking in periodically about course work — can reinforce learning over the year.</p>""",
                "Context Documents/OSA FAQ English.pdf § Engagement",
            ) + """</div>""",
        },
        "part-iii-method/05-film-as-text": {
            "status": "partial",
            "html": """<div class="content-body">
""" + table_block(
                "Film study terminology · angles",
                f"""<table {T}>
<thead><tr><th>Term</th><th>Effect</th></tr></thead>
<tbody>
<tr><td>High angle</td><td>Camera above subject — vulnerability, weakness</td></tr>
<tr><td>Low angle</td><td>Camera below subject — strength, power</td></tr>
<tr><td>Neutral / flat</td><td>Level with subject — connection or default framing</td></tr>
<tr><td>Bird’s eye</td><td>Directly above — pattern, distance, fate</td></tr>
<tr><td>Worm’s eye</td><td>Extremely low — viewer feels small</td></tr>
<tr><td>Dutch / canted</td><td>Tilted frame — wrongness, disorientation</td></tr>
<tr><td>Angle of destiny</td><td>Corner-of-room elevated shot — decisive action ahead</td></tr>
</tbody></table>""",
                "In action/Film Study Terminology.docx",
            ) + table_block(
                "Shots & composition",
                f"""<table {T}>
<thead><tr><th>Term</th><th>Notes</th></tr></thead>
<tbody>
<tr><td>Extreme long shot</td><td>Subject small; environment dominates</td></tr>
<tr><td>Long shot</td><td>Full body visible; background influential</td></tr>
<tr><td>Medium shot</td><td>Waist up — intimacy with context</td></tr>
<tr><td>Close-up</td><td>Face dominates</td></tr>
<tr><td>Extreme close-up</td><td>Single detail isolated</td></tr>
<tr><td>Mise-en-scène</td><td>Arrangement of elements to tell the scene’s story</td></tr>
<tr><td>Depth of field / focus</td><td>What is sharp vs blurred — directs attention</td></tr>
</tbody></table>""",
                "In action/Film Study Terminology.docx",
            ) + pending("Worksheet", "Full", "Individual film scene analysis", "Full assignment template.", "In action/Individual Film Scene Analysis.docx") + """</div>""",
        },
        "part-iii-method/06-literary-lenses": {
            "status": "draft",
            "note": "One-page lens reference condensed from Literary Theory document and IB Paper 2 practice.",
            "html": """<div class="content-body">
""" + callout(
                "Scope note",
                """<p>This is a <strong>practical reference</strong>, not a full theory course. The complete Literary Theory document stays a teacher resource. Lenses help you ask better questions — they do not replace the <a href="01-analytical-contract.html">analytical contract</a> (technique · moment · effect).</p>""",
            ) + content_section(
                "What literary criticism is (here)",
                """<p>Literary criticism is <strong>interpretation</strong>, not a thumbs-up/thumbs-down review. Critics examine what a text means, how it produces meaning, and what philosophical or social questions it raises — with evidence from the text itself.</p>
<p>A lens is a <em>starting question</em>, not a label to paste onto a paragraph. No single theory explains a whole text; different texts invite different emphases.</p>""",
                "Literary Theory_ Major Critics and Movements.docx",
            ) + content_section(
                "When lenses appear in our program",
                """<ul class="content-list">
<li><strong>All students</strong> — lenses inform class discussion and richer reading; Alberta diploma writing still centres authorial craft and topic argument (CART/PRTT), not named theory.</li>
<li><strong>IB students · course-long</strong> — portable observations and Paper 2 lens thinking build <em>while studying each text</em>, not the night before the exam. You cannot retrofit a lens onto finished reading without rereading.</li>
<li><strong>Entry point question</strong> (any lens): Where does conflict exist? What is weird, contradictory, or unstated? What sticks out against the surface reading?</li>
</ul>""",
                "Literary Theory doc · IB-ELA-Course-Guide-Context.md §3",
            ) + table_block(
                "Major lenses · one-page reference",
                f"""<table {T}>
<thead><tr><th>Lens</th><th>Central question</th><th>What to notice in a text</th><th>Key names</th></tr></thead>
<tbody>
<tr><td><strong>Formalism / New Criticism</strong></td><td>How does the text work as a crafted object?</td><td>Close reading of patterns, imagery, structure; treat the text as self-contained</td><td>Bakhtin · Wimsatt &amp; Beardsley (<em>intentional fallacy</em>)</td></tr>
<tr><td><strong>Deconstruction</strong></td><td>Where do meanings contradict or destabilize?</td><td>Oppositions that tug against each other; gaps, ironies, &ldquo;accidental&rdquo; undermining of scene or tone</td><td>Derrida</td></tr>
<tr><td><strong>Postmodernism</strong></td><td>Whose truth is assumed? What differences are exposed?</td><td>Fragmentation, irony, distrust of single objective meaning; expanding whose stories count</td><td>(umbrella term)</td></tr>
<tr><td><strong>Feminist</strong></td><td>How are gender and power represented?</td><td>Marginalized or vilified women; objectification; recovering under-read female voices</td><td>—</td></tr>
<tr><td><strong>Queer</strong></td><td>How are sexuality and identity performed or coded?</td><td>Normativity, desire, stereotype and subversion; identity as performance</td><td>Judith Butler (<em>Gender Trouble</em>)</td></tr>
<tr><td><strong>Marxist</strong></td><td>How do class and material conditions shape the text?</td><td>Wealth, labour, hierarchy; how social conditions at time of writing surface in plot and setting</td><td>Marx</td></tr>
<tr><td><strong>Post-colonial</strong></td><td>How do colonizer / colonized dynamics appear?</td><td>The Other; cultural dominance; silenced or exoticized peoples and places</td><td>Edward Said (<em>Orientalism</em>)</td></tr>
</tbody></table>
<p class="body-copy-note">Not every text calls for every lens. <em>Jane Eyre</em> invites post-colonial reading; a lyric poem may reward formalist close reading first.</p>""",
                "Literary Theory_ Major Critics and Movements.docx",
            ) + content_section(
                "Using lenses without lens bingo",
                """<p><strong>Lens bingo</strong> is naming a theory without arguing from the text — &ldquo;this is a feminist reading because there is a woman in it.&rdquo; Avoid it by keeping three rules:</p>
<ol class="content-list ordered">
<li><strong>One lens, one line of inquiry.</strong> Choose the approach that opens the text most productively; do not stack every -ism in one paragraph.</li>
<li><strong>Evidence still wins.</strong> Every lens claim needs technique · moment · effect — the same contract as CART, Paper 1, and Paper 2.</li>
<li><strong>Author intent is not the ceiling.</strong> Formalism and postmodern thought both allow readings the author may not have planned — but you must <em>prove</em> the pattern in the language, not assert it.</li>
</ol>
<p>Strong lens work sounds like: <em>Because Bertha Mason is confined above the marriage plot, Brontë exposes how empire returns as the repressed Other in domestic fiction</em> — not: <em>This is post-colonial because Jamaica</em>.</p>""",
                "IB-ELA-Course-Guide-Context.md · classroom practice",
            ) + link_card(
                "IB Paper 2 · reading through a lens",
                "https://ibguides.netlify.app/Paper%202/",
                "Open Paper 2 guide · Section 02",
                "Portable observations, topic vs theme, and STEAL — start with Section 02 in the mastery suite.",
                "ibguides.netlify.app",
            ) + link_card(
                "Full literary theory document",
                "../Context%20Documents/Literary%20Theory_%20Major%20Critics%20and%20Movements.docx",
                "Open source document",
                "Extended teacher reference with historical context for each movement.",
                "Context Documents/Literary Theory_ Major Critics and Movements.docx",
            ) + """</div>""",
        },
    }


def part4():
    reading_table = f"""<table {T}>
<thead><tr><th>Grade 10</th><th>Grade 11</th><th>Grade 12</th></tr></thead>
<tbody>
<tr><td>Romeo and Juliet</td><td>Macbeth</td><td>Hamlet</td></tr>
<tr><td>Life of Pi</td><td>Persepolis</td><td>The Things They Carried</td></tr>
<tr><td>The Alchemist</td><td>The Crucible</td><td>The Kite Runner</td></tr>
<tr><td>Batman Begins (F)</td><td>The Great Gatsby</td><td>Born a Crime</td></tr>
<tr><td>Black Panther (F)</td><td>A Doll's House</td><td>Kitchen</td></tr>
<tr><td>Gladiator (F)</td><td>The Outsider</td><td>Death of a Salesman</td></tr>
<tr><td>Interstellar (F)</td><td>Blindspotting (F)</td><td>—</td></tr>
</tbody></table>"""

    alt_table = f"""<table {T}>
<thead><tr><th>Alternative / extension texts</th></tr></thead>
<tbody>
<tr><td>1984 · Frankenstein · Great Expectations · Wuthering Heights · Othello · A Streetcar Named Desire · Lord of the Flies · Night · Inconvenient Indian · Crow Lake · A Tale of Two Cities · Waiting For Godot · The Glass Castle</td></tr>
</tbody></table>"""

    quick_guide_links = f"""<table {T}>
<thead><tr><th>Text</th><th>Quick Guide profile</th></tr></thead>
<tbody>
<tr><td>The Great Gatsby</td><td><a href="05-text-quick-guide.html#the-great-gatsby">Profile</a></td></tr>
<tr><td>Persepolis</td><td><a href="05-text-quick-guide.html#persepolis">Profile</a></td></tr>
<tr><td>Blindspotting (F)</td><td><a href="05-text-quick-guide.html#blindspotting">Profile</a></td></tr>
</tbody></table>"""

    grade12_links = f"""<table {T}>
<thead><tr><th>Grade 12 core text</th><th>Quick Guide profile</th></tr></thead>
<tbody>
<tr><td>Hamlet</td><td><a href="05-text-quick-guide.html#hamlet">Profile</a></td></tr>
<tr><td>The Things They Carried</td><td><a href="05-text-quick-guide.html#the-things-they-carried">Profile</a></td></tr>
<tr><td>The Kite Runner</td><td><a href="05-text-quick-guide.html#the-kite-runner">Profile</a></td></tr>
<tr><td>Born a Crime</td><td><a href="05-text-quick-guide.html#born-a-crime">Profile</a></td></tr>
<tr><td>Kitchen</td><td><a href="05-text-quick-guide.html#kitchen">Profile</a></td></tr>
<tr><td>Death of a Salesman</td><td><a href="05-text-quick-guide.html#death-of-a-salesman">Profile</a></td></tr>
</tbody></table>"""

    return {
        "part-iv-texts/01-reading-program-overview": {
            "status": "draft",
            "html": f"""<div class="content-body">
{content_section("How the reading list works", """<p>Not every text is read in every course each year. Each teacher selects from the program list. Every course also includes short stories and poems. <strong>(F)</strong> denotes film.</p>
<p><em>This list is subject to change and is constantly being updated.</em></p>""", "OSA FAQ")}
{table_block("Grade-band reading lists", reading_table, "OSA FAQ")}
{table_block("Alternative reading options", alt_table, "OSA FAQ")}
{callout("Classroom libraries", "<p>Rooms <strong>209</strong> and <strong>212</strong> — additional reading opportunities beyond the core list.</p>", "callout-green")}
</div>""",
        },
        "part-iv-texts/02-grade-10": {
            "status": "partial",
            "html": f"""<div class="content-body">
{table_block("Grade 10 core list", """<table """ + T + """><tbody>
<tr><td>Romeo and Juliet · Life of Pi · The Alchemist · Batman Begins (F) · Black Panther (F) · Gladiator (F) · Interstellar (F)</td></tr>
</tbody></table>""", "OSA FAQ")}
{pending("Card grid", "Per text", "Text profile placeholders", "One card per major work — genre, skills focus, link to profile when written.", "Unit materials")}
</div>""",
        },
        "part-iv-texts/03-grade-11": {
            "status": "partial",
            "html": f"""<div class="content-body">
{table_block("Grade 11 core list", """<table """ + T + """><tbody>
<tr><td>Macbeth · Persepolis · The Crucible · The Great Gatsby · A Doll's House · The Outsider · Blindspotting (F)</td></tr>
</tbody></table>""", "OSA FAQ")}
{link_card("IB Text Profile tool", "https://ibguides.netlify.app/Paper%202/ib_text_profile_template.html", "Open text profile template", "Course-long observations for Paper 2, Oral, and HL Essay.", "ibguides.netlify.app")}
{table_block("Quick Guide profiles (grade 11 texts)", quick_guide_links, "Text Quick Guide")}
{pending("Card grid", "Per text", "Macbeth · Crucible · Doll's House profiles", "Not in Quick Guide — unit profiles still to build.", "Unit materials")}
</div>""",
        },
        "part-iv-texts/04-grade-12": {
            "status": "draft",
            "html": f"""<div class="content-body">
{table_block("Grade 12 core list", """<table """ + T + """><tbody>
<tr><td>Hamlet · The Things They Carried · The Kite Runner · Born a Crime · Kitchen · Death of a Salesman</td></tr>
</tbody></table>""", "OSA FAQ")}
{content_section("Diploma text profiles", """<p>Full CART-ready profiles for all twenty Quick Guide texts — including films and stories taught in other grades — live on <a href="05-text-quick-guide.html"><strong>Section 05 · Diploma Text Quick Guide</strong></a>.</p>""", "Text Quick Guide")}
{table_block("Profiles for grade 12 core texts", grade12_links, "Text Quick Guide")}
</div>""",
        },
        "part-iv-texts/05-text-quick-guide": {
            "status": "draft",
            "note": "All twenty profiles ported from the Text Quick Guide PDF.",
            "html": render_text_profiles(),
        },
    }


def part5():
    return {
        "part-v-diploma/01-cart": {
            "status": "draft",
            "note": "Study guide, writing notes, and full CART rubric practical definitions.",
            "html": """<div class="content-body">
""" + content_section(
                "What CART is really asking",
                """<p>The CART essay analyzes the relationship between <strong>author → text → topic</strong>: what the author is arguing about the diploma topic and how craft constructs that message. This is not personal response (that is PRTT).</p>
<ul class="content-list">
<li><strong>Your job:</strong> Build a specific argument using one text and one character; tie every claim to authorial choice and effect</li>
<li><strong>Not this:</strong> Plot summary, personal reaction, or broad thematic overview without craft analysis</li>
<li><strong>Remember:</strong> You are not analyzing characters as people but as tools the author uses to establish an idea</li>
</ul>
<blockquote class="pull-quote">A specific, honest, well-argued thesis with competent evidence integration will always outscore a vague, beautifully worded essay that says nothing.</blockquote>""",
                "CART Writing Notes · Diploma Exam Study Guide - CART.pdf",
            ) + content_section(
                "Decoding the diploma topic",
                """<p>Every topic follows the same sentence structure. Treat each keyword as a locked door you must open before writing.</p>
<ol class="content-list ordered">
<li><strong>Look up every abstract noun.</strong> Dictionary definitions reveal connotations — <em>longing</em> implies absence; <em>construction</em> implies active building.</li>
<li><strong>Paraphrase the topic</strong> in your own words before writing. This is your comprehension checkpoint.</li>
<li><strong>Check relationships between all words.</strong> Missing an element greatly impacts your grade.</li>
<li><strong>Check the causal verb</strong> (affects, shapes, influences). Your thesis must show cause → effect — state cause before effect.</li>
<li><strong>Watch for and / or.</strong> If two concepts appear, both must appear in your thesis.</li>
</ol>
<p class="body-copy-note"><strong>Topic example (Jan 2025):</strong> <em>…an individual's longing for the comfort associated with a sense of place.</em> — <em>longing</em> signals desire for what is absent; <em>comfort</em> implies safety or contentment (not only coziness); <em>sense of place</em> can mean belonging across identity, family, and community, not only physical location.</p>""",
                "-1 CART Writing Notes (revised).docx",
            ) + table_block(
                "Three thesis structures",
                f"""<table {T}>
<thead><tr><th>Structure</th><th>When to use</th><th>Pattern</th></tr></thead>
<tbody>
<tr><td><strong>A · HOWEVER</strong></td><td>Character starts somewhere, faces disruption, ends differently</td><td>Under normal conditions, [X]; <em>however</em>, when [circumstance], [result] because [reason].</td></tr>
<tr><td><strong>B · WHEN / BECAUSE</strong></td><td>Direct cause-and-effect with a clear mechanism</td><td>[Effect] occurs <em>when</em> [condition] <em>because</em> [human truth].</td></tr>
<tr><td><strong>C · COMPLICATION</strong></td><td>Argument hinges on paradox or irony in the topic</td><td>[Quality], at [extreme], carries unexpected cost: rather than [expected], it produces [paradox] — revealing [deeper truth].</td></tr>
</tbody></table>
<p class="body-copy-note"><strong>Words to avoid:</strong> shows / demonstrates (plot-summary signals) · can / may / might (lack of conviction) · good/bad dichotomies. <strong>Words to use:</strong> when, because, however — specific causal language. Thesis structures are entrance points; nuance of ideas matters more than the exact template.</p>""",
                "Diploma Exam Study Guide - CART.pdf §3",
            ) + table_block(
                "Levels of thinking in the thesis",
                f"""<table {T}>
<thead><tr><th>Level</th><th>What the thesis does</th></tr></thead>
<tbody>
<tr><td><strong>Satisfactory · Relevant</strong></td><td>States <em>what</em> happens — cause and effect exists but mechanism is thin</td></tr>
<tr><td><strong>Proficient · Thoughtful</strong></td><td>Explains <em>how</em> and under what conditions — why this combination produces this result</td></tr>
<tr><td><strong>Excellent · Insightful</strong></td><td>Synthesizes <em>why</em> it matters — what the pattern reveals about human nature or moral cost</td></tr>
</tbody></table>""",
                "CART Writing Notes · Diploma Exam Study Guide - CART.pdf",
            ) + image_block(
                "Arc of the CART",
                "../In%20action/Arc%20of%20the%20CART.JPG",
                "CART character transformation arc",
                "Who they were → pressure point → result → lesson about the topic.",
                "In action/",
            ) + table_block(
                "Essay structure A · Character transformation",
                f"""<table {T}>
<thead><tr><th>Stage</th><th>Function</th></tr></thead>
<tbody>
<tr><td><strong>Introduction</strong></td><td>General observation → text link → thesis → directional statement</td></tr>
<tr><td><strong>Stage 1 · Who they were</strong></td><td>Starting conditions in relation to the topic</td></tr>
<tr><td><strong>Stage 2 · Pressure point</strong></td><td>What disrupts the status quo and why it hits this character</td></tr>
<tr><td><strong>Stage 3 · Result</strong></td><td>What changed or failed to change — analyze, do not retell</td></tr>
<tr><td><strong>Stage 4 · Lesson</strong></td><td>What the transformation reveals about the topic (Excellent-level synthesis)</td></tr>
<tr><td><strong>Conclusion</strong></td><td>Restate thesis in new language; end with significance, not summary</td></tr>
</tbody></table>""",
                "Diploma Exam Study Guide - CART.pdf §4a · CART Writing Notes",
            ) + content_section(
                "Essay structure B · Thematic exploration",
                """<p>Follow an idea through layers of complexity rather than a character through time. Best when your argument hinges on a paradox, when two concepts are in tension, or when you write more naturally as an essayist.</p>
<ul class="content-list">
<li><strong>Angle 1</strong> — establish the idea in its straightforward form under normal conditions</li>
<li><strong>Angle 2</strong> — introduce the complication (<em>however</em> / <em>and yet</em> turn)</li>
<li><strong>Angle 3</strong> — reveal the cost or insight (synthesis about human nature)</li>
</ul>
<p class="body-copy-note">Pairs naturally with the <strong>COMPLICATION</strong> thesis structure. Both models reach the same Excellent-level synthesis — chronological arc vs. layered idea.</p>""",
                "Diploma Exam Study Guide - CART.pdf §4b",
            ) + content_section(
                "Incorporating evidence",
                """<p><strong>Target ratio:</strong> ~70% analysis : 30% evidence. A paragraph dominated by quotations demonstrates that you read the book, not that you can argue.</p>
<p><strong>Three forms:</strong> direct quotation (then analyze specific language) · paraphrase (accurate, then explain why the moment matters) · event reference (brief and analytical, not narrative).</p>
<p><strong>Four-step formula:</strong> 1. Introduce (who, when, situation) → 2. Present (quote, paraphrase, or event) → 3. Analyze language → 4. Connect to thesis (<em>this reveals…</em>, <em>the effect of this is…</em>).</p>
<p>Never drop a quote as a standalone sentence. Every piece of evidence needs context before and analysis after.</p>""",
                "CART Writing Notes · Diploma Exam Study Guide - CART.pdf §5",
            ) + callout(
                "Weak vs strong evidence integration",
                """<p><strong>Weak:</strong> Hamlet says, &ldquo;To be or not to be.&rdquo; This shows he is thinking about death.</p>
<p><strong>Strong:</strong> Hamlet&rsquo;s paralysis is most nakedly exposed in his soliloquy, where contemplating death becomes philosophical evasion: &ldquo;To be or not to be&rdquo; — the question of action dressed in metaphysics, allowing him to delay the responsibility he cannot face.</p>""",
            ) + content_section(
                "CART rubric · how to read it",
                """<p>Markers score four categories. <strong>Thought and Understanding</strong> is weighted most heavily — a weak thesis cascades through the whole essay. <strong>Supporting Evidence</strong> judges both <em>how</em> you use evidence and <em>what</em> you chose. Errors in <strong>Matters of Choice and Correctness</strong> are evaluated against the complexity of your writing: ambitious prose with minor lapses outscores simple error-free prose.</p>
<p>The tables below translate official rubric language into what it means for your CART draft.</p>""",
                "CART Rubric Practical Definitions.docx",
            ) + table_block(
                "Rubric at a glance · levels 5–1",
                f"""<table {T}>
<thead><tr><th>Category</th><th>5 Excellent</th><th>4 Proficient</th><th>3 Satisfactory</th><th>2 Limited</th><th>1 Poor</th></tr></thead>
<tbody>
<tr><td><strong>Thought &amp; Understanding</strong></td><td>Insightful ideas; subtle comprehension; perceptive, illuminating interpretations</td><td>Thoughtful ideas; competent comprehension; revealing, sensible interpretations</td><td>Relevant ideas; generalized comprehension; general but plausible interpretations</td><td>Superficial ideas; weak comprehension; incomplete or literal interpretations</td><td>Ideas absent or irrelevant; little comprehension demonstrated</td></tr>
<tr><td><strong>Supporting Evidence</strong></td><td>Precise support; astute evidence; valid connection maintained</td><td>Specific support; well-chosen evidence; sound connection maintained</td><td>General/adequate support; appropriate evidence; reasonable connection</td><td>Inadequate support or plot restatement; inappropriate evidence; weak connection</td><td>Irrelevant or absent support; little or no connection to ideas</td></tr>
<tr><td><strong>Form &amp; Structure</strong></td><td>Judicious arrangement; skillful development; controlling idea effectively sustained</td><td>Purposeful arrangement; capable development; controlling idea coherently sustained</td><td>Straightforward arrangement; appropriate development; controlling idea generally maintained</td><td>Discernible but ineffectual arrangement; underdeveloped; controlling idea inconsistent</td><td>Haphazard arrangement; development lacking; controlling idea absent</td></tr>
<tr><td><strong>Matters of Choice</strong></td><td>Precise diction; effective, polished syntax; convincing voice</td><td>Specific diction; generally effective syntax; capable voice</td><td>Adequate diction; straightforward syntax; appropriate voice</td><td>Imprecise diction; awkward syntax; undiscerning voice</td><td>Overgeneralized diction; uncontrolled syntax; ineffective voice</td></tr>
<tr><td><strong>Matters of Correctness</strong></td><td>Confident control; impressive absence of error given complexity</td><td>Competent control; minor errors understandable given complexity</td><td>General control; occasional lapses; communication remains clear</td><td>Faltering control; errors blur clarity</td><td>Lack of control; jarring errors impair communication</td></tr>
</tbody></table>""",
                "Rubrics/Basic Cart Rubric.docx",
            ) + table_block(
                "Thought and Understanding · Ideas",
                f"""<table {T}>
<thead><tr><th>Descriptor</th><th>What it means practically</th></tr></thead>
<tbody>
<tr><td><strong>Superficial</strong></td><td>Only the obvious — more description than analysis</td></tr>
<tr><td><strong>Relevant</strong></td><td>Working understanding beyond plot recognition; coherent discussion of the text</td></tr>
<tr><td><strong>Thoughtful</strong></td><td>Connections to nuanced ideas; you see <em>how</em> conditions act on characters and <em>how</em> craft builds meaning</td></tr>
<tr><td><strong>Insightful</strong></td><td>Synthesizes <em>why</em> the author constructed the text this way — deeper meaning, not just mechanism</td></tr>
</tbody></table>""",
                "CART Rubric Practical Definitions.docx",
            ) + table_block(
                "Thought and Understanding · Comprehension",
                f"""<table {T}>
<thead><tr><th>Descriptor</th><th>What it means practically</th></tr></thead>
<tbody>
<tr><td><strong>Weak</strong></td><td>Tenuous connections to events; surface knowledge without certainty; possible plot or character errors</td></tr>
<tr><td><strong>Generalized</strong></td><td>Solid grasp of events but no nuance in what they mean</td></tr>
<tr><td><strong>Competent</strong></td><td>Intuitive leaps between what happened and what can be gleaned from the text</td></tr>
<tr><td><strong>Subtle</strong></td><td>Connections not obvious on the surface — you show how parts work together to create meaning</td></tr>
</tbody></table>""",
                "CART Rubric Practical Definitions.docx",
            ) + table_block(
                "Thought and Understanding · Interpretations",
                f"""<table {T}>
<thead><tr><th>Descriptor</th><th>What it means practically</th></tr></thead>
<tbody>
<tr><td><strong>Incomplete or literal</strong></td><td>Important events named but meaning or significance not fully established</td></tr>
<tr><td><strong>General but plausible</strong></td><td>References connect to ideas but not thoroughly or convincingly</td></tr>
<tr><td><strong>Revealing and sensible</strong></td><td>Complete, solid connections — not reaching, not underdeveloped</td></tr>
<tr><td><strong>Perceptive and illuminating</strong></td><td>Solid connections that show nuanced understanding of how text parts advance your argument</td></tr>
</tbody></table>""",
                "CART Rubric Practical Definitions.docx",
            ) + table_block(
                "Supporting Evidence · Support (how you use it)",
                f"""<table {T}>
<thead><tr><th>Descriptor</th><th>What it means practically</th></tr></thead>
<tbody>
<tr><td><strong>Inadequate / restatement</strong></td><td>Plot summary without firm connections to what the text <em>means</em> or <em>accomplishes</em></td></tr>
<tr><td><strong>General / adequate</strong></td><td>Basic connections to ideas; may include unnecessary detail; lacks enhancing nuance</td></tr>
<tr><td><strong>Specific</strong></td><td>Selective evidence; no extraneous detail; accurate and relatively convincing</td></tr>
<tr><td><strong>Precise</strong></td><td>Judicious and concise — too much evidence disqualifies precision; every detail earns its place</td></tr>
</tbody></table>
<p class="body-copy-note">Support includes quotations, paraphrase, and analytical event references.</p>""",
                "CART Rubric Practical Definitions.docx",
            ) + table_block(
                "Supporting Evidence · Chosen evidence (what you select)",
                f"""<table {T}>
<thead><tr><th>Descriptor</th><th>What it means practically</th></tr></thead>
<tbody>
<tr><td><strong>Inappropriate</strong></td><td>Misses the mark or is misinterpreted — does not serve your argument</td></tr>
<tr><td><strong>Appropriate</strong></td><td>Connects to your position but may not be the <em>best</em> available option; scope may be too broad</td></tr>
<tr><td><strong>Well chosen</strong></td><td>Suits your position; narrowed to be specific and concise</td></tr>
<tr><td><strong>Astute</strong></td><td>Nuanced detail — a phrase or word, not a whole scene; evidence <em>enhances</em> rather than supplements</td></tr>
</tbody></table>""",
                "CART Rubric Practical Definitions.docx",
            ) + table_block(
                "Supporting Evidence · Connection",
                f"""<table {T}>
<thead><tr><th>Descriptor</th><th>What it means practically</th></tr></thead>
<tbody>
<tr><td><strong>Weak</strong></td><td>Minimal explanation; evidence &ldquo;floats&rdquo; without tying to a claim</td></tr>
<tr><td><strong>Reasonable</strong></td><td>Appropriately connected but needs more elaboration to convince</td></tr>
<tr><td><strong>Sound</strong></td><td>Importance of the textual moment elaborated and linked to your position</td></tr>
<tr><td><strong>Valid</strong></td><td>Blends into argument smoothly; elaboration thorough enough to be convincing</td></tr>
</tbody></table>""",
                "CART Rubric Practical Definitions.docx",
            ) + table_block(
                "Form and Structure · Arrangement",
                f"""<table {T}>
<thead><tr><th>Descriptor</th><th>What it means practically</th></tr></thead>
<tbody>
<tr><td><strong>Discernible but ineffectual</strong></td><td>Basic structure wavers; tangents; underdeveloped sections</td></tr>
<tr><td><strong>Straightforward / appropriate</strong></td><td>Consistent structure — often chronological rather than conceptual</td></tr>
<tr><td><strong>Purposeful / capable</strong></td><td>Clear, consistent structure that moves marker idea-to-idea beyond chronology</td></tr>
<tr><td><strong>Judicious / skillful</strong></td><td>Structure chosen to enhance the discussion — each stage builds the argument</td></tr>
</tbody></table>""",
                "CART Rubric Practical Definitions.docx",
            ) + table_block(
                "Form and Structure · Control",
                f"""<table {T}>
<thead><tr><th>Descriptor</th><th>What it means practically</th></tr></thead>
<tbody>
<tr><td><strong>Inconsistent</strong></td><td>Discussion related but not advancing the core position — macro or micro level</td></tr>
<tr><td><strong>General</strong></td><td>Maintains focus with little extraneous detail or diversion</td></tr>
<tr><td><strong>Coherent</strong></td><td>Each portion connected to ideas; consistent links back to thesis</td></tr>
<tr><td><strong>Effective</strong></td><td>Thesis controls the whole essay; connections between points and ideas are obvious</td></tr>
</tbody></table>""",
                "CART Rubric Practical Definitions.docx",
            ) + table_block(
                "Matters of Choice · diction, syntax, voice",
                f"""<table {T}>
<thead><tr><th>Level</th><th>What it means practically</th></tr></thead>
<tbody>
<tr><td><strong>Excellent</strong></td><td>Precise word choice for intended effect; varied, effective sentences; skillful analytical voice</td></tr>
<tr><td><strong>Proficient</strong></td><td>Specific diction; generally effective syntax; capable voice with some polish</td></tr>
<tr><td><strong>Satisfactory</strong></td><td>Accurate diction; straightforward syntax (complex attempts may be awkward); appropriate voice</td></tr>
<tr><td><strong>Limited / Poor</strong></td><td>Imprecise or overgeneralized diction; awkward or uncontrolled syntax; vague or ineffective voice</td></tr>
</tbody></table>""",
                "CART Rubric Practical Definitions.docx · Basic Cart Rubric.docx",
            ) + table_block(
                "Matters of Correctness · grammar and mechanics",
                f"""<table {T}>
<thead><tr><th>Level</th><th>What it means practically</th></tr></thead>
<tbody>
<tr><td><strong>Excellent</strong></td><td>Confident sentence control; relative absence of error is impressive given complexity</td></tr>
<tr><td><strong>Proficient</strong></td><td>Competent control; minor errors in complex structures are understandable</td></tr>
<tr><td><strong>Satisfactory</strong></td><td>Basics controlled; occasional lapses; communication remains clear</td></tr>
<tr><td><strong>Limited</strong></td><td>Faltering control; range of errors blurs clarity</td></tr>
<tr><td><strong>Poor</strong></td><td>Lack of control; jarring errors impair communication</td></tr>
</tbody></table>""",
                "CART Rubric Practical Definitions.docx · Basic Cart Rubric.docx",
            ) + link_card(
                "CART rubric practical definitions (source doc)",
                "../Rubrics/CART%20Rubric%20Practical%20Definitions.docx",
                "Open practical definitions",
                "Full teacher cross-reference document — same content as the tables above, with additional prose detail.",
                "Rubrics/CART Rubric Practical Definitions.docx",
            ) + content_section(
                "Diploma topic clusters",
                """<p>Nearly all CART topics test a single individual facing tension that reveals something about human experience. Five clusters account for most past prompts:</p>
<ul class="content-list">
<li><strong>Identity and self-knowledge</strong> — self-awareness, self-perception, adversity and identity · Hamlet, Salesman, Paul&rsquo;s Case, Blindspotting, Born a Crime</li>
<li><strong>Moral obligation and action</strong> — ethical crisis, convictions vs. expectations, fear and foresight · Hamlet, TTC, Blindspotting, Born a Crime</li>
<li><strong>Loss, recovery, and resilience</strong> — generosity, emotional courage, reconciling past and present · Kitchen, Born a Crime, TTC</li>
<li><strong>Belonging and social pressure</strong> — sense of place, conformity, independence vs. relationships · Kitchen, Born a Crime, Blindspotting, Paul&rsquo;s Case</li>
<li><strong>Legacy, purpose, meaningful life</strong> — integrity, ambition, opportunity · Salesman, Hamlet, Paul&rsquo;s Case, Born a Crime</li>
</ul>
<p>Full CART-ready text profiles — character arcs, topic clusters, thesis angles — live on <a href="../part-iv-texts/05-text-quick-guide.html"><strong>Part IV · Diploma Text Quick Guide</strong></a>.</p>""",
                "Diploma Exam Study Guide - CART.pdf §7–8",
            ) + content_section(
                "Exam strategy and planning page",
                """<p><strong>Suggested time split:</strong> Decode & paraphrase (5 min) → Brainstorm text/character (5–10 min) → Plan thesis + directional statement (5–10 min) → Intro (10–20 min) → Body (60–80 min) → Conclusion (10–15 min) → Review (5–10 min).</p>
<p><strong>Weaponize the planning page.</strong> You cannot lose marks for what is on it. Write thesis support, directional plan, and key evidence moments — markers resolve ambiguity in your favour when your thinking is visible.</p>
<ul class="content-list">
<li>Thesis states specific argument with cause → effect</li>
<li>Intro: general observation, text link, thesis, directional statement</li>
<li>Each body paragraph has a topic sentence tied to thesis</li>
<li>Every piece of evidence followed by analysis</li>
<li>Conclusion in new language; both topic concepts addressed if two appear</li>
</ul>""",
                "Diploma Exam Study Guide - CART.pdf §9",
            ) + table_block(
                "CART exemplars (2019–2024)",
                f"""<table {T}>
<thead><tr><th>Year</th><th>Text</th><th>Level</th><th>File</th></tr></thead>
<tbody>
<tr><td>2019</td><td>The Painted Door</td><td>Proficient</td><td><a href="../Guides/Alberta%20Diploma/Critical%20Analytical%20Writing/Exemplars/2019%20Painted%20Door%20PF.pdf">Open PDF</a></td></tr>
<tr><td>2020</td><td>The Great Gatsby</td><td>Excellent</td><td><a href="../Guides/Alberta%20Diploma/Critical%20Analytical%20Writing/Exemplars/2020%20Gatsby%20E.pdf">Open PDF</a></td></tr>
<tr><td>2020</td><td>A Rose for Emily</td><td>Satisfactory</td><td><a href="../Guides/Alberta%20Diploma/Critical%20Analytical%20Writing/Exemplars/2020%20Roses%20S.pdf">Open PDF</a></td></tr>
<tr><td>2023</td><td>The Metal Bowl</td><td>Satisfactory</td><td><a href="../Guides/Alberta%20Diploma/Critical%20Analytical%20Writing/Exemplars/2023%20Metal%20S.pdf">Open PDF</a></td></tr>
<tr><td>2024</td><td>The Cellist of Sarajevo</td><td>Proficient</td><td><a href="../Guides/Alberta%20Diploma/Critical%20Analytical%20Writing/Exemplars/2024%20Cellist%20PF.pdf">Open PDF</a></td></tr>
<tr><td>2024</td><td>Death of a Salesman</td><td>Excellent</td><td><a href="../Guides/Alberta%20Diploma/Critical%20Analytical%20Writing/Exemplars/2024%20Salesman%20E.pdf">Open PDF</a></td></tr>
</tbody></table>
<p class="body-copy-note">Full catalog with diploma topics and study method: <a href="04-exemplar-index.html"><strong>Section 04 · CART &amp; PRTT Exemplar Index</strong></a>.</p>""",
                "Guides/Alberta Diploma/Critical Analytical Writing/Exemplars/",
            ) + link_card(
                "Full CART study guide (PDF)",
                "../Guides/Alberta%20Diploma/Critical%20Analytical%20Writing/ELA%2030-1%20Diploma%20Exam%20Study%20Guide%20-%20CART.pdf",
                "Open study guide PDF",
                "Nine-section printable reference — thesis banks, topic clusters, evidence formula, rubric navigation, and exam checklist.",
                "Guides/Alberta Diploma/Critical Analytical Writing/",
            ) + link_card(
                "CART writing notes (source doc)",
                "../Guides/Alberta%20Diploma/Critical%20Analytical%20Writing/-1%20CART%20Writing%20Notes%20(revised).docx",
                "Open writing notes",
                "Full teacher handout — brainstorming prompts, rubric practical definitions, and evidence integration detail.",
                "-1 CART Writing Notes (revised).docx",
            ) + """</div>""",
        },
        "part-v-diploma/02-prtt": {
            "status": "draft",
            "note": "Writing notes, study guide, and rubric ported from Alberta Diploma PRTT materials.",
            "html": """<div class="content-body">
""" + content_section(
                "What PRTT is really asking",
                """<p>You receive an unseen text (prose, poem, or image) and a topic question. Your job is to monitor <strong>your reactions to the text in relation to the topic</strong> — not authorial intent (that is CART).</p>
<p>The prompting text becomes inspiration for ideas you generate and express in writing of your own. You may respond <strong>personally, creatively, analytically, or in hybrid form</strong> — as long as you maintain clear focus and coherent development throughout.</p>
<blockquote class="pull-quote">The PRTT rewards genuine thinking over correct thinking. There is no single right response — only a more or less well-developed one.</blockquote>""",
                "PRTT Writing Notes · Diploma Exam Study Guide - PRTT.pdf",
            ) + content_section(
                "Before you write: three steps",
                """<ol class="content-list ordered">
<li><strong>Decode the topic.</strong> Look up every important word — dictionary definitions reveal connotations you may have missed. Watch for <em>and</em>/<em>or</em> (both concepts may need addressing). Note whether the topic specifies an <em>individual</em> vs. a collective.</li>
<li><strong>Select one text.</strong> Annotate each option for significant word choices, imagery, motifs, and relationship to the topic. Choose the text that <em>inspires an idea</em> — not necessarily the easiest or most obvious. Your connection can focus on a specific moment, not the whole text.</li>
<li><strong>Plan on the planning page.</strong> Map connections between text and topic; note elements that will emphasize your idea. For creative or personal formats, write a <strong>Statement of Intent</strong> (~100 words). You cannot lose marks for planning content, but it can tip markers between rubric scores.</li>
</ol>
<p class="body-copy-note"><strong>Topic example (Jan 2025):</strong> <em>What do these texts suggest to you about an individual's construction of a sense of place?</em> — <em>construction</em> implies active building; <em>sense of place</em> can mean belonging across family, class, identity, and community, not only physical location.</p>""",
                "-1 PRTT Writing Notes.docx",
            ) + table_block(
                "Quick annotation by text type",
                f"""<table {T}>
<thead><tr><th>Text type</th><th>Mark for…</th></tr></thead>
<tbody>
<tr><td><strong>Poem</strong></td><td>Speaker and tone · imagery · figurative language · mood and emotional arc · phrases that connect to the topic</td></tr>
<tr><td><strong>Prose</strong></td><td>Narrative voice · setting and atmosphere · tension or change · recurring motifs · topic echoes</td></tr>
<tr><td><strong>Image</strong></td><td>Subject and composition · colour and lighting · symbolism · what the image makes you feel, and why</td></tr>
</tbody></table>
<p class="body-copy-note">Spend 5–8 minutes annotating before you plan.</p>""",
                "Diploma Exam Study Guide - PRTT.pdf §3",
            ) + table_block(
                "Choosing your format",
                f"""<table {T}>
<thead><tr><th>Format</th><th>When to use it</th><th>Structure</th></tr></thead>
<tbody>
<tr><td><strong>Analytical</strong></td><td>Your idea is best <em>argued</em>, not shown — focused on what the text develops about the topic and how</td><td>Intro (thesis) → 2–3 body paragraphs (by concept, not chronology) → conclusion. 4–5 paragraphs total.</td></tr>
<tr><td><strong>Hybrid</strong></td><td>You have both a textual insight and a genuine personal connection</td><td>Intro → analysis → personal connection → conclusion. Keep voice consistent.</td></tr>
<tr><td><strong>Creative</strong></td><td>You have a narrative idea that weaves the topic throughout (not only at the end)</td><td>Short story, letter, monologue, diary, speech, article, etc. — not poetry. Statement of Intent required.</td></tr>
<tr><td><strong>Personal</strong></td><td>You have a genuine experience that casts light on the topic</td><td>Intro → anecdote → reflection (experience + text + topic) → conclusion. Authenticity is the strength.</td></tr>
</tbody></table>""",
                "-1 PRTT Writing Notes.docx · Diploma Exam Study Guide - PRTT.pdf §4",
            ) + content_section(
                "Analytical PRTT: structure and pitfalls",
                """<p><strong>Introduction</strong> — Establish a clear, specific claim about what the text reveals regarding the topic. Personal pronouns (<em>I</em>) are permitted and often strengthen the response.</p>
<p><strong>Body (2–3 paragraphs)</strong> — Develop one dimension of your idea per paragraph using textual evidence. Organize by <em>concept or interpretive claim</em>, not chronological retelling. Analysis traces how language, imagery, structure, or motif produces the meaning you argue.</p>
<p><strong>Conclusion</strong> — Synthesize rather than summarize; deepen or complicate the thesis rather than restate it.</p>
<ul class="content-list">
<li><strong>Shopping-list analysis:</strong> listing devices without a focused argument</li>
<li><strong>Chronological retelling:</strong> walking event-by-event instead of organizing around ideas</li>
<li><strong>Authorial intent creep:</strong> framing as “the author wants us to feel…” — PRTT is your encounter with the text</li>
<li><strong>Weak topic connection:</strong> analysis that never links back to the topic question</li>
</ul>""",
                "-1 PRTT Writing Notes.docx",
            ) + content_section(
                "Echoes and Statement of Intent",
                """<p><strong>Echoes</strong> weave textual threads into your writing — borrowed diction, imagery, motifs, or emotional register from the given text — without quoting directly. Adapt and integrate; echoes should feel organic, not grafted on.</p>
<p><strong>Statement of Intent</strong> (required for creative and personal responses): ~100 words on your planning page covering format chosen and why, main idea, connection to text and topic, and key stylistic decisions (POV, tone, echoes used). On Vretta, only typed planning is visible to markers.</p>""",
                "Diploma Exam Study Guide - PRTT.pdf §5–6",
            ) + table_block(
                "PRTT rubric · Ideas and Impressions & Presentation",
                f"""<table {T}>
<thead><tr><th>Level</th><th>Ideas and Impressions</th><th>Presentation</th></tr></thead>
<tbody>
<tr><td><strong>5 · Excellent</strong></td><td>Exploration is <em>insightful</em>. Perceptions/ideas are confident and discerning. Support is precise and aptly reinforces ideas.</td><td>Voice is <em>convincing</em>. Stylistic choices are precise; tone is adept. Unifying effect is skillfully developed.</td></tr>
<tr><td><strong>4 · Proficient</strong></td><td>Exploration is <em>purposeful</em>. Perceptions/ideas are thoughtful and considered. Support is specific and strengthens ideas.</td><td>Voice is <em>distinct</em>. Stylistic choices are specific; tone is competent. Unifying effect is capably developed.</td></tr>
<tr><td><strong>3 · Satisfactory</strong></td><td>Exploration is <em>generalized</em>. Perceptions/ideas are straightforward and relevant. Support is adequate and clarifies ideas.</td><td>Voice is <em>apparent</em>. Stylistic choices are adequate; tone is conventional. Unifying effect is appropriately developed.</td></tr>
<tr><td><strong>2 · Limited</strong></td><td>Exploration is <em>vague</em>. Perceptions/ideas are superficial and/or ambiguous. Support is imprecise and/or ineffectively related.</td><td>Voice is <em>indistinct</em>. Stylistic choices are imprecise; tone is inconsistent. Unifying effect is inadequately developed.</td></tr>
<tr><td><strong>1 · Poor</strong></td><td>Exploration is <em>minimal</em>. Ideas are underdeveloped and/or irrelevant. Support is lacking and/or unrelated.</td><td>Voice is <em>obscure</em>. Stylistic choices impede communication; tone is ineffective. Unifying effect is absent.</td></tr>
</tbody></table>
<p class="body-copy-note"><strong>Ideas and Impressions</strong> weights topic exploration, personal reflections, and textual support. <strong>Presentation</strong> weights voice, stylistic choices (including grammar and syntax), and unifying/aesthetic effect — even in analytical format.</p>""",
                "PRTT Rubric for Printing.docx · Rubrics/PRTT Rubric.xlsx",
            ) + content_section(
                "Length and time management",
                """<p><strong>Target length:</strong> 600–1200 words. Expression of your idea matters more than word count — but plan toward the upper end.</p>
<p><strong>Suggested time split:</strong> Decode + annotate (10–15 min) → Plan + SoI (5–10 min) → Write (40–50 min) → Revise (5–10 min).</p>
<ul class="content-list">
<li>Topic paraphrased before reading</li>
<li>Text annotated for echoes and connections</li>
<li>Format chosen to fit your idea</li>
<li>SoI on planning page (creative/personal)</li>
<li>Idea developed throughout — not dumped at the end</li>
<li>Voice consistent with chosen format</li>
</ul>""",
                "Diploma Exam Study Guide - PRTT.pdf §8",
            ) + link_card(
                "Full PRTT study guide (PDF)",
                "../Guides/Alberta%20Diploma/Personal%20Response%20Writing/ELA%2030-1%20Diploma%20Exam%20Study%20Guide%20-%20PRTT.pdf",
                "Open study guide PDF",
                "Six-page printable reference — topic decoding, format comparison, echoes, rubric criteria, and checklist.",
                "Guides/Alberta Diploma/Personal Response Writing/",
            ) + content_section(
                "PRTT walkthrough videos",
                """<p>Three classroom walkthroughs cover format options, marked samples across rubric levels, and how markers apply the scale. All are on <a href="04-exemplar-index.html"><strong>Section 04 · CART &amp; PRTT Exemplar Index</strong></a> with embedded players.</p>""",
            ) + """</div>""",
        },
        "part-v-diploma/03-reading-comprehension": {
            "status": "draft",
            "note": "Study guide and FAQ resources ported for Part B Reading Comprehension.",
            "html": """<div class="content-body">
""" + content_section(
                "What Part B assesses",
                """<p><strong>Part B · Reading Comprehension</strong> is 70 multiple-choice questions across several passages — literary prose or poetry, visual/photographic texts, and sometimes informational essays or articles. Questions may target one text or require <strong>cross-text synthesis</strong> (the hardest type on the exam).</p>
<p>Every question asks about the relationship between a <strong>specific textual or visual detail</strong> and a broader idea. Your job is always the same: return to the text, find the exact detail the question names, and ask what that detail is <em>doing</em>.</p>
<blockquote class="pull-quote">The diploma MC is not testing whether you understood the passage. It is testing whether you can identify the precise effect of a specific detail.</blockquote>""",
                "OSA FAQ · Diploma Exam Study Guide - Reading Comprehension.pdf",
            ) + content_section(
                "Active reading strategy",
                """<ol class="content-list ordered">
<li><strong>Read the questions first.</strong> Note line references; mark those lines as you read. Know what you are hunting before you start.</li>
<li><strong>Annotate as you read.</strong> Mark tone shifts, figurative language, structural choices, key images, and deliberate details — diploma questions almost always target authorial choice.</li>
<li><strong>Classify each question</strong> before answering: literary device? tone? imagery? cross-text synthesis? Each type has a different strategy.</li>
<li><strong>Always return to the text.</strong> Never answer from memory or general theme knowledge — every answer is in the passage.</li>
</ol>""",
                "Diploma Exam Study Guide - Reading Comprehension.pdf §2",
            ) + content_section(
                "Multiple-choice strategy",
                """<p><strong>Two wrong moves students make repeatedly:</strong></p>
<ul class="content-list">
<li>Choosing an answer that is <em>true</em> but does not answer the specific question</li>
<li>Answering from general knowledge of the theme instead of the named detail</li>
</ul>
<p><strong>Elimination process:</strong> Cross out anything that contradicts the text, goes beyond what the text says, or is too broad. Usually two options can be eliminated immediately.</p>
<p><strong>Best answer vs. correct answer:</strong> An answer can be partially true and still wrong. The best answer accounts for the <em>full context</em> of the named detail.</p>
<p><strong>Watch qualifier words:</strong> <em>Most accurately</em>, <em>most directly</em>, <em>primarily</em>, <em>most likely</em>, <em>most strongly</em> — find the strongest, most specific fit, not just any reasonable answer.</p>
<p><strong>If stuck:</strong> Eliminate the two most extreme options (the diploma rarely rewards extreme readings), then choose between the remaining two based on the specific language of the named lines only. Never leave a question blank — no penalty for guessing.</p>""",
                "Diploma Exam Study Guide - Reading Comprehension.pdf §3",
            ) + table_block(
                "Question types · what to look for",
                f"""<table {T}>
<thead><tr><th>Question type</th><th>Strategy</th><th>Difficulty note</th></tr></thead>
<tbody>
<tr><td><strong>Tone / stylistic choices</strong></td><td>Go to the named section; read diction, sentence length, and imagery <em>together</em> — tone is the sum of choices</td><td>~83% provincial average</td></tr>
<tr><td><strong>Figurative language / device + effect</strong></td><td>Name the device; ask what it accomplishes that plain statement could not — answer is about <em>effect</em>, not description</td><td>70–80%</td></tr>
<tr><td><strong>Vocabulary in context</strong></td><td>Do not use dictionary definition — use surrounding sentences and situation</td><td>—</td></tr>
<tr><td><strong>Characterization</strong></td><td>Look for patterns across multiple moments, not one incident</td><td>—</td></tr>
<tr><td><strong>Irony / paradox</strong></td><td>What would you normally expect vs. what actually happens — the gap is the irony</td><td>~56% — take your time</td></tr>
<tr><td><strong>Cross-text synthesis</strong></td><td>Answer must be true of <em>both</em> texts — do not answer from one alone</td><td>53–71% — hardest type</td></tr>
</tbody></table>""",
                "Diploma Exam Study Guide - Reading Comprehension.pdf §4",
            ) + content_section(
                "Common traps",
                """<ul class="content-list">
<li><strong>True-but-wrong:</strong> factually accurate about the text but does not answer the specific question (e.g. simile question asks about the simile&rsquo;s effect, not the broader theme)</li>
<li><strong>Too-big:</strong> correct about the passage in general but too broad for the specific lines referenced — if the question names lines 40–41, your answer lives there</li>
<li><strong>Theme-creep:</strong> choosing an answer because it matches your general understanding, when the question asks about a specific device</li>
<li><strong>Extreme-answer:</strong> options with &ldquo;naive,&rdquo; &ldquo;mindless,&rdquo; or &ldquo;permanently&rdquo; are usually wrong — favour nuanced readings</li>
</ul>""",
                "Diploma Exam Study Guide - Reading Comprehension.pdf §5",
            ) + table_block(
                "Visual and photographic texts",
                f"""<table {T}>
<thead><tr><th>Question type</th><th>What to check</th></tr></thead>
<tbody>
<tr><td><strong>Composition</strong></td><td>Low angle = power/significance · high angle = diminished · close-up = intimacy · long shot = context and environment</td></tr>
<tr><td><strong>Subject + context</strong></td><td>Read caption and commentary before answering — context changes meaning entirely</td></tr>
<tr><td><strong>Photo + commentary synthesis</strong></td><td>Commentary is not decoration — it frames how to read the image; best answer integrates both</td></tr>
</tbody></table>""",
                "Diploma Exam Study Guide - Reading Comprehension.pdf §6",
            ) + content_section(
                "Time management",
                """<p>Part B is time-pressured but manageable. You have six hours total for 70 questions across 6–10 readings.</p>
<p><strong>Suggested split per passage:</strong> Read questions (2 min) → read and annotate passage (5–10 min) → answer questions (~1–1.5 min each) → flag uncertain ones and return at end.</p>
<p><strong>When to move on:</strong> If you have read a question twice and still cannot decide, circle your best guess, flag it, and move on — do not spend four minutes on one question.</p>
<p><strong>On review:</strong> Re-read the specific lines referenced, not the whole passage. Trust your first instinct unless you find a concrete reason to change it.</p>
<p class="body-copy-note"><strong>Practice priority:</strong> Provincial averages range from 47% to 83% on the same exam. The gap is almost always between single-detail questions (easier) and cross-text synthesis or paradox questions (harder). Prioritize those two skills in practice.</p>""",
                "Diploma Exam Study Guide - Reading Comprehension.pdf §7",
            ) + table_block(
                "Practice resources",
                f"""<table {T}>
<thead><tr><th>Resource</th><th>Use</th></tr></thead>
<tbody>
<tr><td><strong>Solaro</strong></td><td>Reading comprehension practice — available via Edmonton Public Library</td></tr>
<tr><td><strong>Alberta Exam Bank</strong></td><td>Full practice exams (fee required)</td></tr>
</tbody></table>""",
                "OSA FAQ § Extra Resources",
            ) + link_card(
                "Full Reading Comprehension study guide (PDF)",
                "../Guides/Alberta%20Diploma/Reading%20Comprehension/ELA%2030-1%20Diploma%20Exam%20Study%20Guide%20-%20Reading%20Comprehension.pdf",
                "Open study guide PDF",
                "Four-page printable reference — active reading, MC strategy, question types, visual texts, traps, and time management.",
                "Guides/Alberta Diploma/Reading Comprehension/",
            ) + """</div>""",
        },
        "part-v-diploma/04-exemplar-index": {
            "status": "draft",
            "note": "Unified CART and PRTT exemplar catalog with study method and embedded PRTT walkthroughs.",
            "html": """<div class="content-body">
""" + content_section(
                "How to use diploma exemplars",
                """<p>Alberta <em>Examples of the Standards for Students&rsquo; Writing</em> show real responses at each rubric level. Use them to calibrate — not to memorize.</p>
<ol class="content-list ordered">
<li><strong>Read the diploma topic first</strong> — decode keywords before reading the essay</li>
<li><strong>Predict the level</strong> — mark Thought &amp; Understanding, Evidence, Structure, and Language before checking the label</li>
<li><strong>Compare across levels</strong> — read Satisfactory and Proficient on the same topic, or Excellent vs Proficient on the same text</li>
<li><strong>Steal structure, not sentences</strong> — note thesis shape, paragraph moves, and evidence integration — never copy phrasing</li>
</ol>
<p>Method pages: <a href="01-cart.html">CART</a> · <a href="02-prtt.html">PRTT</a> · <a href="../part-viii-resources/03-glossary.html">Glossary</a></p>""",
            ) + table_block(
                "Alberta writing level codes",
                f"""<table {T}>
<thead><tr><th>Code</th><th>Level</th><th>Score</th><th>What to look for</th></tr></thead>
<tbody>
<tr><td><strong>E</strong></td><td>Excellent</td><td>5</td><td>Insightful thesis; precise evidence; judicious structure; convincing voice</td></tr>
<tr><td><strong>PF</strong></td><td>Proficient</td><td>4</td><td>Thoughtful argument; specific support; purposeful structure; capable voice</td></tr>
<tr><td><strong>S</strong></td><td>Satisfactory</td><td>3</td><td>Relevant ideas; adequate support; straightforward structure; appropriate voice</td></tr>
<tr><td><strong>L</strong></td><td>Limited</td><td>2</td><td>Superficial or vague; plot restatement; weak connection to thesis</td></tr>
<tr><td><strong>P</strong></td><td>Poor</td><td>1</td><td>Ideas absent or irrelevant; little comprehension demonstrated</td></tr>
</tbody></table>""",
                "Rubrics/Basic Cart Rubric.docx · PRTT Rubric for Printing.docx",
            ) + table_block(
                "CART exemplar catalog (2019–2024)",
                f"""<table {T}>
<thead><tr><th>Year</th><th>Student text</th><th>Level</th><th>Exam topic (summary)</th><th>Response</th></tr></thead>
<tbody>
<tr><td>2019</td><td><em>The Painted Door</em></td><td>PF · 4</td><td>Satisfaction and regret influencing an individual&rsquo;s actions</td><td><a href="../Guides/Alberta%20Diploma/Critical%20Analytical%20Writing/Exemplars/2019%20Painted%20Door%20PF.pdf">Open PDF</a></td></tr>
<tr><td>2020</td><td><em>The Great Gatsby</em></td><td>E · 5</td><td>Strength of convictions vs expectations of others</td><td><a href="../Guides/Alberta%20Diploma/Critical%20Analytical%20Writing/Exemplars/2020%20Gatsby%20E.pdf">Open PDF</a></td></tr>
<tr><td>2020</td><td><em>A Rose for Emily</em></td><td>S · 3</td><td>Strength of convictions vs expectations of others</td><td><a href="../Guides/Alberta%20Diploma/Critical%20Analytical%20Writing/Exemplars/2020%20Roses%20S.pdf">Open PDF</a></td></tr>
<tr><td>2023</td><td><em>The Metal Bowl</em></td><td>S · 3</td><td>See PDF — Alberta Standards booklet format</td><td><a href="../Guides/Alberta%20Diploma/Critical%20Analytical%20Writing/Exemplars/2023%20Metal%20S.pdf">Open PDF</a></td></tr>
<tr><td>2024</td><td><em>The Cellist of Sarajevo</em></td><td>PF · 4</td><td>See PDF — Alberta Standards booklet format</td><td><a href="../Guides/Alberta%20Diploma/Critical%20Analytical%20Writing/Exemplars/2024%20Cellist%20PF.pdf">Open PDF</a></td></tr>
<tr><td>2024</td><td><em>Death of a Salesman</em></td><td>E · 5</td><td>See PDF — Alberta Standards booklet format</td><td><a href="../Guides/Alberta%20Diploma/Critical%20Analytical%20Writing/Exemplars/2024%20Salesman%20E.pdf">Open PDF</a></td></tr>
</tbody></table>
<p class="body-copy-note"><strong>Study pairs:</strong> 2020 Gatsby (E) + Rose for Emily (S) on the same topic · 2024 Salesman (E) + Cellist (PF) for level contrast.</p>""",
                "Guides/Alberta Diploma/Critical Analytical Writing/Exemplars/",
            ) + content_section(
                "What to notice in CART exemplars",
                """<ul class="content-list">
<li><strong>Thesis</strong> — Does it show cause → effect with a specific character? Is it insightful (E) or only relevant (S)?</li>
<li><strong>Evidence</strong> — Precise moments with analysis, or plot summary?</li>
<li><strong>Structure</strong> — Organized by concept/arc, or chronological retelling?</li>
<li><strong>Topic connection</strong> — Does every paragraph earn its place against the diploma prompt?</li>
</ul>
<p>Core texts with profiles in our program: Gatsby, Salesman, Painted Door — see <a href="../part-iv-texts/05-text-quick-guide.html">Text Quick Guide</a>.</p>""",
            ) + table_block(
                "PRTT calibration resources",
                f"""<table {T}>
<thead><tr><th>Resource</th><th>What it shows</th></tr></thead>
<tbody>
<tr><td><strong>Format walkthrough</strong></td><td>Analytical, hybrid, creative, and personal structures — when each fits</td></tr>
<tr><td><strong>Exemplar walkthrough</strong></td><td>Marked samples across Ideas &amp; Impressions and Presentation levels</td></tr>
<tr><td><strong>Rubric walkthrough</strong></td><td>How markers apply the five-level scale to both criteria</td></tr>
</tbody></table>""",
                "Guides/Alberta Diploma/Personal Response Writing/",
            ) + content_section(
                "PRTT format walkthrough",
                """<figure class="content-figure">
  <video controls preload="metadata" src="../Guides/Alberta%20Diploma/Personal%20Response%20Writing/PRTT%20Format%20-%20All%20Levels.mp4">Your browser does not support video playback.</video>
  <figcaption class="image-caption">Overview of analytical, hybrid, creative, and personal PRTT formats.</figcaption>
</figure>""",
                "PRTT Format - All Levels.mp4",
            ) + content_section(
                "PRTT exemplar walkthrough · all levels",
                """<figure class="content-figure">
  <video controls preload="metadata" src="../Guides/Alberta%20Diploma/Personal%20Response%20Writing/PRTT%20Exemplar%20-%20All%20Levels.mp4">Your browser does not support video playback.</video>
  <figcaption class="image-caption">Marked samples across rubric levels — calibrate Ideas and Impressions vs Presentation.</figcaption>
</figure>""",
                "PRTT Exemplar - All Levels.mp4",
            ) + content_section(
                "PRTT rubric walkthrough · all levels",
                """<figure class="content-figure">
  <video controls preload="metadata" src="../Guides/Alberta%20Diploma/Personal%20Response%20Writing/PRTT%20Rubric%20Walkthrough%20-%20All%20Levels.mp4">Your browser does not support video playback.</video>
  <figcaption class="image-caption">How markers move between levels on Ideas and Impressions and Presentation.</figcaption>
</figure>""",
                "PRTT Rubric Walkthrough - All Levels.mp4",
            ) + content_section(
                "What to notice in PRTT exemplars",
                """<ul class="content-list">
<li><strong>Ideas and Impressions</strong> — Is exploration insightful or only generalized? Is support precise or plot-heavy?</li>
<li><strong>Presentation</strong> — Is voice convincing and consistent with the chosen format?</li>
<li><strong>Topic thread</strong> — Is the idea developed throughout, or introduced only at the end?</li>
<li><strong>Format fit</strong> — Does the structure serve the idea (analytical vs creative vs personal)?</li>
</ul>""",
                "Part V · PRTT rubric · Diploma Exam Study Guide - PRTT.pdf",
            ) + """</div>""",
        },
    }
