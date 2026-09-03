# -*- coding: utf-8 -*-
"""Parts III–VIII content — imported by guide_content.py"""

from content_helpers import (
    callout,
    content_section,
    image_block,
    link_card,
    pending,
    table_block,
    text_card,
    text_cards_grid,
)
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
<p>Every high school English assessment evaluates the same core analytical standard:</p>
<ul class="content-list">
<li><strong>Description</strong> — what happens / what the text is about (plot summary alone is not analysis)</li>
<li><strong>Craft analysis</strong> — named authorial choice + specific textual moment + argued reader effect</li>
</ul>
<p><strong>Micro-claim (T · M · E):</strong> Technique · Moment · Effect — a micro-claim is the smallest complete analytical argument. Annotations should record claims, not decorative highlighting.</p>""",
                "Guides/IB/IB-ELA-Course-Guide-Context.md §2",
            ) + content_section(
                "Macro vs micro",
                """<p><strong>Macro</strong> — structure, narrative voice, chronology, form — choices shaping the whole text.</p>
<p><strong>Micro</strong> — syntax, diction, sound, figurative language — fine-grain choices at sentence level.</p>
<p>Top-band essays show how line-level diction and imagery build overall structural and thematic arcs.</p>""",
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
                """<p>Effective margin notes track narrative shifts, define key vocabulary, and identify how craft creates meaning.</p>
<p>Strong annotation tracks the <strong>what, how, and why</strong> of the text (about the text, in the text, beyond the text) with supporting details that develop understanding — not isolated highlights.</p>""",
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
                """<p>Literary analysis progresses through three stages — the same habits that strong margin notes rehearse:</p>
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
<p>Margin notes at this stage should produce <strong>micro-claims</strong> (technique · moment · effect), not decorative highlighting alone.</p>""",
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
                "The three stages in action",
                """<p><strong>Comprehension:</strong> Hare boasts; tortoise accepts; hare naps; tortoise wins.</p>
<p><strong>Interpretation:</strong> Hare&rsquo;s nap shows contempt (character); steady plodding vs. burst speed (contrast); moral stated plainly at close (author choice).</p>
<p><strong>Conclusion:</strong> Perseverance outlasts hubris — a simple fable, but the same three-stage analytical process scales to Hamlet, Gatsby, or a diploma unseen poem.</p>""",
            ) + pending("Image", "Optional", "Sample annotated page", "Teacher model with visible margin claims.", "In action/") + """</div>""",
        },
        "part-iii-method/03-paragraph-architecture": {
            "status": "partial",
            "html": """<div class="content-body">
""" + table_block(
                "The five-part paragraph",
                f"""<table {T}>
<thead><tr><th>Element</th><th>Function</th></tr></thead>
<tbody>
<tr><td><strong>1. Claim</strong></td><td>Topic sentence advancing the organising question or thesis</td></tr>
<tr><td><strong>2. Technique + evidence</strong></td><td>Named choice with quoted or line-referenced moment</td></tr>
<tr><td><strong>3. Effect</strong></td><td>What it does to meaning, tone, reader positioning</td></tr>
<tr><td><strong>4. Evaluation</strong></td><td>Why the choice matters for the argument</td></tr>
<tr><td><strong>5. Link</strong></td><td>Back to thesis, guiding question, global issue, or comparative thread</td></tr>
</tbody></table>
<p class="body-copy-note">In timed writing, you may combine these moves, but a complete analytical paragraph must contain all five elements.</p>
<p class="body-copy-note"><strong>Whole-essay transformation arcs:</strong> For how these individual paragraphs map across a full 4-body-paragraph essay, see <a href="../part-v-diploma/01-cart.html#essay-structure-a-character-transformation">Part V · CART Character Transformation Arc</a>.</p>""",
                "Guides/IB/IB-ELA-Course-Guide-Context.md §2",
            ) + pending("Examples", "Summary", "Weak vs strong topic sentences", "Modeled rewrites from diploma and IB exemplars.", "Guides/Alberta Diploma · ibguides") + """</div>""",
        },
        "part-iii-method/04-discussion": {
            "status": "draft",
            "html": """<div class="content-body">
""" + content_section(
                "Classroom discussion guidelines",
                """<ul class="content-list">
<li>Allow everyone an equitable chance to speak and contribute</li>
<li>Listen respectfully and actively without interruption</li>
<li>Critique ideas and arguments, never individuals</li>
<li>Commit to collaborative learning rather than winning a debate</li>
<li>Avoid blame, speculation, and inflammatory rhetoric</li>
<li>Be willing to revise your interpretation when textual evidence contradicts it</li>
<li>Distinguish personal opinion from textually grounded evidence; hold initial impressions lightly</li>
<li>Notice defensive reactions and examine what in the text or argument triggered them</li>
<li>Engaging with complex and challenging literary themes requires intellectual rigor and open, evidence-based debate</li>
<li>Consider how a character's social and historical context shapes their actions</li>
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
<tr><td>Mise-en-scène</td><td>The deliberate arrangement of scenery, props, lighting, costume, and actor blocking within the frame</td></tr>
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
                """<p>Use these critical lenses to generate lines of inquiry, not as decorative jargon. Lenses help you ask better questions — they do not replace the <a href="01-analytical-contract.html">analytical contract</a> (technique · moment · effect).</p>""",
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
<li><strong>Entry point question</strong> (any lens): Identify where the text contradicts itself, subverts expectations, or leaves crucial tensions unresolved.</li>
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
<tr><td>—</td><td>Blindspotting (F)</td><td>—</td></tr>
<tr><td>—</td><td>Interstellar (F)</td><td>—</td></tr>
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

    # Grade 10 Core Text Cards
    card_rj = text_card(
        title="Romeo and Juliet",
        creator="William Shakespeare",
        form="Play · Drama",
        badge_type="play",
        cover_src="../assets/covers/romeo-and-juliet.jpg",
        craft_focus=[
            "<strong>Dramatic irony &amp; prologic framing:</strong> The Act 1 Prologue fixes the fatal catastrophe before the action starts, positioning the audience as foreknowing witnesses.",
            "<strong>Character foil architecture:</strong> Mercutio's bawdy cynicism foils Romeo's Petrarchan melodrama; Tybalt's combustible aggression contrasts Benvolio's pacifism.",
            "<strong>Meter &amp; verse shifts:</strong> Blank verse for public rhetoric, embedded shared sonnets for romantic intimacy, and prose for comedic or lower-status speech.",
        ],
        themes=[
            "Fate vs. human agency and impulsive choice",
            "Tribal familial loyalty vs. individual autonomy",
            "The destructive velocity of unmediated passion",
        ],
        chips=["Dramatic Irony", "Shared Sonnet", "Character Foils", "Light/Dark Motif", "Prose vs Verse"],
    )

    card_pi = text_card(
        title="Life of Pi",
        creator="Yann Martel",
        form="Novel · Philosophical Fiction",
        badge_type="novel",
        cover_src="../assets/covers/life-of-pi.jpg",
        craft_focus=[
            "<strong>Frame narrative &amp; layered perspective:</strong> An authorial persona frames Pi's retrospective, multi-layered account of survival in the Pacific.",
            "<strong>Zoomorphic symbolism &amp; allegory:</strong> The animal passengers (Richard Parker, orangutan, zebra, hyena) operate as psychological projections and survival mechanisms.",
            "<strong>Dual-ending epistemological challenge:</strong> The narrative confronts the reader with two competing versions of reality, testing the role of faith in choosing 'the better story.'",
        ],
        themes=[
            "Survival instinct vs. moral conscience and spiritual discipline",
            "Storytelling as psychological preservation and meaning-making",
            "Faith, rationality, and the human need for transcendent narrative",
        ],
        chips=["Frame Narrative", "Allegory", "Unreliable Narration", "Zoomorphism", "Epistemology"],
    )

    card_alc = text_card(
        title="The Alchemist",
        creator="Paulo Coelho",
        form="Novel · Allegorical Fable",
        badge_type="novel",
        cover_src="../assets/covers/the-alchemist.jpg",
        craft_focus=[
            "<strong>Parabolic fable structure:</strong> Follows the classic Monomyth / Hero's Journey across Andalusian pastures and the North African desert.",
            "<strong>Recurring symbolic motifs:</strong> The <em>Personal Legend</em>, the <em>Soul of the World</em>, <em>Maktub</em> ('it is written'), and reading environmental omens.",
            "<strong>Aphoristic syntax &amp; stylistic economy:</strong> Clear, declarative sentences that distill complex philosophical propositions into accessible maxims.",
        ],
        themes=[
            "The courage to pursue one's purpose vs. the comfort of routine",
            "Listening to intuition and overcoming the fear of failure",
            "Spiritual transformation through connection with the natural world",
        ],
        chips=["Allegory / Fable", "Hero's Journey", "Motif Tracking", "Archetype", "Aphorism"],
    )

    card_bb = text_card(
        title="Batman Begins",
        creator="dir. Christopher Nolan (2005)",
        form="Film (F) · Cinematic Craft",
        badge_type="film",
        cover_src="../assets/covers/batman-begins.jpg",
        craft_focus=[
            "<strong>Chiaroscuro lighting &amp; visual motif:</strong> Chiaroscuro lighting and subterranean settings externalize Wayne's trauma and moral conflict.",
            "<strong>Non-linear cross-cutting:</strong> Interweaving childhood trauma with rigorous ascetic training in Bhutan to demonstrate internal metamorphosis.",
            "<strong>Acoustic leitmotif &amp; soundscape:</strong> Hans Zimmer and James Newton Howard's ascending dual-chord hero motif and ambient bat frequencies.",
        ],
        themes=[
            "Fear as weapon, motivator, and psychological threshold",
            "Justice vs. retributive vengeance and societal decay",
            "The construction of identity through deliberate action ('What I do defines me')",
        ],
        chips=["Mise-en-Scène", "Non-Linear Editing", "Leitmotif", "Visual Rhetoric", "Heroic Archetype"],
    )

    card_bp = text_card(
        title="Black Panther",
        creator="dir. Ryan Coogler (2018)",
        form="Film (F) · Cinematic Craft",
        badge_type="film",
        cover_src="../assets/covers/black-panther.jpg",
        craft_focus=[
            "<strong>Dialectical character conflict:</strong> T'Challa's defensive isolationism directly confronts Killmonger's revolutionary pan-African interventionism.",
            "<strong>Costume &amp; production design semiotics:</strong> Ruth Carter's Afrofuturist costuming and Hannah Beachler's architectural blending of traditional tribal forms with advanced technology.",
            "<strong>Auditory juxtaposition:</strong> Ludwig Göransson's score juxtaposes traditional Senegalese talking drums and Fula flutes with Western symphonic strings and modern 808 beats.",
        ],
        themes=[
            "Global moral responsibility vs. national self-preservation",
            "Historical trauma, colonial displacement, and the diaspora",
            "Legitimacy of power and ethical leadership in times of transition",
        ],
        chips=["Dialectical Conflict", "Production Design", "Soundscape", "Visual Semiotics", "Political Allegory"],
    )

    card_glad = text_card(
        title="Gladiator",
        creator="dir. Ridley Scott (2000)",
        form="Film (F) · Cinematic Craft",
        badge_type="film",
        cover_src="../assets/covers/gladiator.jpg",
        craft_focus=[
            "<strong>Color grading &amp; spatial contrast:</strong> Frigid, desaturated blue-greys of Germania vs. warm golden Elysian wheatfields vs. the sun-baked ochre and crimson of the Colosseum.",
            "<strong>Camera vantage &amp; spectator ethics:</strong> High-angle framing of imperial privilege contrasted against kinetic, low-angle handheld tracking shots during gladiatorial combat.",
            "<strong>Lyrical memory montage:</strong> Slow-motion sensory close-ups (brushing wheat, soil) paired with Lisa Gerrard's mournful score to articulate the longing for transcendence.",
        ],
        themes=[
            "Republican virtue and personal integrity vs. tyrannical decadence",
            "Honor, stoicism, and legacy ('What we do in life echoes in eternity')",
            "State spectacle, propaganda, and mass distraction",
        ],
        chips=["Color Grading", "Spectator Ethics", "Camera Framing", "Sensory Montage", "Epic Narrative"],
    )

    grade10_cards_html = "\n".join([card_rj, card_pi, card_alc, card_bb, card_bp, card_glad])

    # Grade 11 Core Text Cards
    card_mac = text_card(
        title="Macbeth",
        creator="William Shakespeare",
        form="Play · Tragic Drama",
        badge_type="play",
        cover_src="../assets/covers/macbeth.jpg",
        craft_focus=[
            "<strong>Equivocation &amp; paradoxical rhetoric:</strong> The Witches' chiasmus ('Fair is foul, and foul is fair') infects Macbeth's syntax, systematically blurring moral distinction and agency.",
            "<strong>Soliloquy as psychological dissection:</strong> From the speculative 'dagger of the mind' to the nihilistic cadence of 'Tomorrow, and tomorrow, and tomorrow', charting the progressive disintegration of conscience.",
            "<strong>Motifs of blood, darkness, &amp; inverted nature:</strong> Lady Macbeth's somnambulism and permanent bloodstaining ('All the perfumes of Arabia') physicalize unpardonable guilt and psychological breakdown.",
        ],
        themes=[
            "Unchecked ambition vs. moral disintegration and cosmic order",
            "Fate, prophecy, and the fatal self-fulfilling illusion of agency",
            "Tyranny, guilt, and the psychological corrosion of illegitimate power",
        ],
        chips=["Equivocation", "Soliloquy", "Hamartia", "Blood Motif", "Chiasmus", "Shakespearean Tragedy"],
    )

    card_per = text_card(
        title="Persepolis",
        creator="Marjane Satrapi",
        form="Graphic Memoir · Non-Fiction",
        badge_type="memoir",
        cover_src="../assets/covers/persepolis.jpg",
        craft_focus=[
            "<strong>Graphic syntax &amp; high-contrast woodcut aesthetic:</strong> Stark black-and-white panels strip away visual realism to emphasize ideological absolutism and emotional severity.",
            "<strong>Dual perspective / retrospective vantage:</strong> Juxtaposition between Marji's naive child narration and the adult author's knowing, ironic structural framing.",
            "<strong>Visual metaphor &amp; gutter transitions:</strong> The space between panels forces the reader to actively synthesize political violence, displacement, and personal trauma.",
        ],
        themes=[
            "Identity reconstruction across political rupture and cultural exile",
            "Private autonomy vs. totalitarian state surveillance and religious dogma",
            "Humor and irreverence as essential instruments of psychological resistance",
        ],
        chips=["Graphic Syntax", "Dual Vantage", "Gutter Transition", "Visual Metaphor", "Political Memoir"],
        link_href="05-text-quick-guide.html#persepolis",
        link_label="View Full Diploma Profile",
    )

    card_cruc = text_card(
        title="The Crucible",
        creator="Arthur Miller",
        form="Play · Historical Allegory",
        badge_type="play",
        cover_src="../assets/covers/the-crucible.jpg",
        craft_focus=[
            "<strong>Allegorical double-vision:</strong> The 1692 Salem witch trials systematically dramatize the hysteria, blacklists, and ideological paranoia of 1950s McCarthyism.",
            "<strong>Proctor's tragic arc &amp; courtroom dialectic:</strong> Escalation from private moral compromise (adultery with Abigail) to the ultimate defense of individual name and integrity.",
            "<strong>Authorial expository essays (overt narration):</strong> Miller's embedded historical commentary interrupts dramatic action to frame institutional dogmatism directly for the reader.",
        ],
        themes=[
            "Individual conscience and integrity vs. state-enforced mass conformity",
            "Mass hysteria, weaponized morality, and institutional preservation",
            "The sanctity of one's name and the price of ethical redemption",
        ],
        chips=["Allegory", "Authorial Aside", "Dialectic", "Tragic Flaw", "Institutional Paranoia"],
    )

    card_gats = text_card(
        title="The Great Gatsby",
        creator="F. Scott Fitzgerald",
        form="Novel · Modernist Fiction",
        badge_type="novel",
        cover_src="../assets/covers/the-great-gatsby.jpg",
        craft_focus=[
            "<strong>Retrospective participant-narrator (Nick Carraway):</strong> 'Simultaneously enchanted and repelled', Nick's ambivalent moral lens mediates Gatsby's constructed persona.",
            "<strong>Symbolic geography &amp; architectural contrast:</strong> East Egg (inherited aristocracy), West Egg (vulgar new money), and the Valley of Ashes (industrial exploitation under Dr. Eckleburg).",
            "<strong>Lyrical elegiac cadence &amp; temporal distortion:</strong> Shifting between chronological memory and mythic longing ('boats against the current') to expose the illusion of repeating the past.",
        ],
        themes=[
            "The American Dream as corrupting myth vs. romantic aspiration",
            "Class insulation, aristocratic cruelty, and the illusion of reinvention",
            "The destructive weight of idealizing memory over present reality",
        ],
        chips=["Unreliable Narrator", "Symbolic Geography", "Elegiac Cadence", "Green Light", "Modernism"],
        link_href="05-text-quick-guide.html#the-great-gatsby",
        link_label="View Full Diploma Profile",
    )

    card_doll = text_card(
        title="A Doll's House",
        creator="Henrik Ibsen",
        form="Play · Modern Realist Drama",
        badge_type="play",
        cover_src="../assets/covers/a-dolls-house.jpg",
        craft_focus=[
            "<strong>Subversion of the 'Well-Made Play' formula:</strong> Replaces the expected climactic reconciliation with a rigorous analytical debate and the legendary slammed door.",
            "<strong>Visual motifs &amp; stage properties:</strong> The locked letterbox, the hidden macaroons, the doll-like nursery setting, and the frantic, uninhibited <em>Tarantella</em> dance.",
            "<strong>Dialogue of progressive disillusionment:</strong> Nora's realization of Torvald's petty vanity shifts the play from domestic melodrama into a sociological reckoning with bourgeois patriarchy.",
        ],
        themes=[
            "Individual self-realization and human duty vs. patriarchal domestic cages",
            "Social respectability, fiscal deceit, and the performance of gender roles",
            "Sacrifice, hypocrisy, and the illusion of marital equality",
        ],
        chips=["Modern Realism", "Tarantella Motif", "Well-Made Play Subversion", "Stage Properties", "Feminist Critique"],
    )

    card_camus = text_card(
        title="The Outsider",
        creator="Albert Camus",
        form="Novel · Absurdist Fiction",
        badge_type="novel",
        cover_src="../assets/covers/the-outsider.jpg",
        craft_focus=[
            "<strong>Detached first-person narration &amp; syntactic parataxis:</strong> Camus uses flat, paratactic sentences to establish Meursault's emotional detachment from social conventions.",
            "<strong>The sun and sensory tyranny:</strong> The blinding, oppressive Algerian heat and glare function as physical triggers that shatter Meursault's passive equilibrium on the beach.",
            "<strong>Trial as existential satire / courtroom farce:</strong> The court condemns Meursault not for the killing itself, but for his refusal to weep at his mother's funeral and perform normative grief.",
        ],
        themes=[
            "The Absurd and the universe's 'benign indifference' to human meaning",
            "Society's terror of emotional non-conformity and radical honesty",
            "Physical immediacy vs. moral/religious rationalization",
        ],
        chips=["The Absurd", "Parataxis", "Existential Irony", "Sensory Motif", "First-Person Detachment"],
    )

    card_blind = text_card(
        title="Blindspotting",
        creator="dir. Carlos López Estrada (2018)",
        form="Film (F) · Contemporary Social Drama",
        badge_type="film",
        cover_src="../assets/covers/blindspotting.jpg",
        craft_focus=[
            "<strong>Spoken-word verse &amp; linguistic code-switching:</strong> Heightened rhythmic verse disrupts realism to allow Collin to reclaim agency and verbal power in the climactic confrontation.",
            "<strong>Visual semiotics of gentrification:</strong> Green juice, hipster barbershops, and changing Oakland streetscapes establish spatial displacement and cultural erasure.",
            "<strong>Sound design &amp; psychological trauma:</strong> Diegetic siren echoes, pulsating beats, and recurring auditory triggers simulate the claustrophobic dread of Collin's final probation days.",
        ],
        themes=[
            "Systemic racism, police brutality, and the criminalization of the Black body",
            "Gentrification, loss of cultural belonging, and urban identity",
            "Friendship, loyalty, and the differing costs of reckless behavior across racial lines",
        ],
        chips=["Spoken Word", "Code-Switching", "Sound Design", "Visual Semiotics", "Contemporary Drama"],
        link_href="05-text-quick-guide.html#blindspotting",
        link_label="View Full Diploma Profile",
    )

    card_inter = text_card(
        title="Interstellar",
        creator="dir. Christopher Nolan (2014)",
        form="Film (F) · Philosophical Sci-Fi",
        badge_type="film",
        cover_src="../assets/covers/interstellar.jpg",
        craft_focus=[
            "<strong>Cross-cutting across relativistic time:</strong> Parallel editing between Cooper experiencing minutes on Miller's planet and Murphy aging decades on Earth dramatizes the tragic velocity of time.",
            "<strong>Acoustic scale &amp; organ score:</strong> Hans Zimmer's pipe organ compositions alternate between overwhelming sonic wall and total vacuum silence, emphasizing cosmic vastness and human vulnerability.",
            "<strong>Symbolic tactile motifs:</strong> The mechanical wristwatch, falling dust patterns, and the tesseract construct bridge abstract physics with tangible parental love.",
        ],
        themes=[
            "Survival of the human species vs. individual love and familial promise",
            "Time as a physical constraint, tragic currency, and emotional dimension",
            "Scientific rationalism vs. transcendent intuition ('Love is the one thing that transcends dimensions of time and space')",
        ],
        chips=["Parallel Editing", "Acoustic Scale", "Relativistic Time", "Tactile Motifs", "Philosophical Sci-Fi"],
    )

    grade11_cards_html = "\n".join([
        card_mac,
        card_per,
        card_cruc,
        card_gats,
        card_doll,
        card_camus,
        card_blind,
        card_inter,
    ])

    # Grade 12 Core Text Cards
    card_ham = text_card(
        title="Hamlet",
        creator="William Shakespeare",
        form="Play · Shakespearean Tragedy",
        badge_type="play",
        cover_src="../assets/covers/hamlet.jpg",
        craft_focus=[
            "<strong>Soliloquy as hyper-intellection:</strong> The seven major soliloquies chart the paralyzing friction between moral conscience and active revenge (<em>'To be, or not to be'</em>, <em>'Thinking too precisely on the event'</em>).",
            "<strong>Antic disposition &amp; weaponized wordplay:</strong> Bitter ironies, puns, and subversive double-entendres function simultaneously as protective political camouflage and psychological erosion.",
            "<strong>Metatheater &amp; dramaturgical traps (<em>The Mousetrap</em>):</strong> The play-within-a-play serves as a moral testing ground, asserting the unique capacity of drama to expose hidden political guilt.",
        ],
        themes=[
            "The paralysis of over-intellection vs. the demand for decisive moral action",
            "Systemic corruption, espionage, and surveillance within the Danish court",
            "Mortality, existential decay, and fatalistic surrender (<em>'The readiness is all'</em>)",
        ],
        chips=["Soliloquy", "Metatheater", "Antic Disposition", "Hamartia", "Revenge Tragedy", "Existential Doubt"],
        link_href="05-text-quick-guide.html#hamlet",
        link_label="View Full Diploma Profile",
    )

    card_ttc = text_card(
        title="The Things They Carried",
        creator="Tim O'Brien",
        form="Short Story Cycle · Metafiction",
        badge_type="novel",
        cover_src="../assets/covers/the-things-they-carried.jpg",
        craft_focus=[
            "<strong>Metafictional narrative layering (<em>'Story-Truth'</em> vs. <em>'Happening-Truth'</em>):</strong> O'Brien blurs memoir and fiction to show that emotional truth often matters more than factual accuracy.",
            "<strong>Catalogue syntax &amp; dual-weight inventory:</strong> Systematically intertwining tangible military hardware (flak jackets, morphine) with intangible psychological burdens (guilt, embarrassment, grief).",
            "<strong>Fragmented non-linear chronology:</strong> Recursive shifts between pre-war moral cowardice (<em>'On the Rainy River'</em>), combat trauma, and post-war domestic isolation (<em>'Speaking of Courage'</em>).",
        ],
        themes=[
            "Social shame as the primary driver of conformity and military submission",
            "Storytelling as psychological confrontation, survival mechanism, and memorialization",
            "The moral ambiguity of trauma and the inadequacy of conventional heroic tropes",
        ],
        chips=["Metafiction", "Story-Truth", "Catalogue Syntax", "Trauma Narrative", "Fragmented Chronology"],
        link_href="05-text-quick-guide.html#the-things-they-carried",
        link_label="View Full Diploma Profile",
    )

    card_kite = text_card(
        title="The Kite Runner",
        creator="Khaled Hosseini",
        form="Novel · Retrospective Prose",
        badge_type="novel",
        cover_src="../assets/covers/the-kite-runner.jpg",
        craft_focus=[
            "<strong>Prolepsis &amp; retrospective first-person framing:</strong> Framing the narrative from 2001 San Francisco (<em>'There is a way to be good again'</em>), pre-loading every childhood memory with impending moral betrayal.",
            "<strong>Symbolic motifs (the kite):</strong> Kite flying and running operate as evolving markers of paternal longing, social dominance, cowardly abandonment, and active atonement.",
            "<strong>Micro-betrayal mirroring macro-history:</strong> Amir's personal abandonment of Hassan directly mirrors Afghanistan's descent from monarchy to Soviet invasion and Taliban tyranny.",
        ],
        themes=[
            "The persistent, lifelong velocity of unaddressed childhood cowardice",
            "The difficult boundary between passive remorse and active, costly redemption",
            "Ethnic discrimination (Pashtun vs. Hazara) and the insulation of class privilege",
        ],
        chips=["Prolepsis", "Retrospective Framing", "Kite Motif", "Atonement Arc", "Class Hierarchy"],
        link_href="05-text-quick-guide.html#the-kite-runner",
        link_label="View Full Diploma Profile",
    )

    card_born = text_card(
        title="Born a Crime",
        creator="Trevor Noah",
        form="Memoir · Autobiographical Prose",
        badge_type="memoir",
        cover_src="../assets/covers/born-a-crime.jpg",
        craft_focus=[
            "<strong>Linguistic code-switching &amp; chameleonic agency:</strong> Multi-lingual fluency (Zulu, Xhosa, Tsonga, Afrikaans, English) deployed as both protective armor and bridge across segregated worlds.",
            "<strong>Satiric irony &amp; comedic framing:</strong> Using sharp humor to expose the administrative absurdity and cruelty of apartheid without trivializing its generational trauma.",
            "<strong>Episodic vignettes anchored by maternal tribute:</strong> Structuring formative boyhood memories around Patricia Noah's fiercely independent, subversive love and spiritual defiance.",
        ],
        themes=[
            "Language as self-constructed identity and instrument of liberation",
            "Systemic institutional racism and the criminalization of mixed-race existence",
            "Resilience, imagination, and the boundless courage of maternal guidance",
        ],
        chips=["Code-Switching", "Satiric Irony", "Autobiographical Vignette", "Apartheid System", "Maternal Tribute"],
        link_href="05-text-quick-guide.html#born-a-crime",
        link_label="View Full Diploma Profile",
    )

    card_kit = text_card(
        title="Kitchen",
        creator="Banana Yoshimoto",
        form="Novella · Japanese Realist Fiction",
        badge_type="novel",
        cover_src="../assets/covers/kitchen.jpg",
        craft_focus=[
            "<strong>Domestic spatial symbolism:</strong> The kitchen as the sensory, humming sanctuary of nourishment, labor, and domestic survival following catastrophic bereavement.",
            "<strong>Lyrical impressionism &amp; understated interiority:</strong> Restrained, intimate first-person reflection that captures the non-linear, quiet texture of grief without sentimentality.",
            "<strong>Chosen family &amp; queer kinship:</strong> Eriko's vibrant transgender maternal presence offering Mikage a non-traditional blueprint for healing and self-reinvention.",
        ],
        themes=[
            "The sensory and emotional process of grief recovery through mundane rituals",
            "Chosen family and the courage to accept unexpected tenderness after loss",
            "Impermanence (<em>mono no aware</em>), domestic sanctuary, and resilience",
        ],
        chips=["Domestic Space", "Lyrical Impressionism", "Chosen Family", "Grief Recovery", "Sensory Motif"],
        link_href="05-text-quick-guide.html#kitchen",
        link_label="View Full Diploma Profile",
    )

    card_sales = text_card(
        title="Death of a Salesman",
        creator="Arthur Miller",
        form="Play · Modern American Tragedy",
        badge_type="play",
        cover_src="../assets/covers/death-of-a-salesman.jpg",
        craft_focus=[
            "<strong>Expressionistic mobile concurrency:</strong> Seamlessly dissolving boundaries between present domestic collapse and Willy's idealized past projections without scene breaks.",
            "<strong>Scenographic permeability &amp; spatial entrapment:</strong> The skeletal house enveloped by towering, suffocating apartment buildings physicalizing corporate claustrophobia.",
            "<strong>Dialectic of father-son mythology:</strong> Willy's tragic refusal to relinquish the myth of being <em>'well-liked'</em> contrasted against Biff's agonizing breakthrough to self-truth (<em>'He had the wrong dreams'</em>).",
        ],
        themes=[
            "The destructive mythology and human casualties of the commodified American Dream",
            "Self-deception, inherited generational damage, and the tragedy of unexamined ambition",
            "Capitalist exploitation of the disposable worker vs. essential human dignity",
        ],
        chips=["Expressionism", "Mobile Concurrency", "American Tragedy", "Father-Son Dialectic", "Commodity Critique"],
        link_href="05-text-quick-guide.html#death-of-a-salesman",
        link_label="View Full Diploma Profile",
    )

    grade12_cards_html = "\n".join([
        card_ham,
        card_ttc,
        card_kite,
        card_born,
        card_kit,
        card_sales,
    ])

    return {
        "part-iv-texts/01-reading-program-overview": {
            "status": "draft",
            "html": f"""<div class="content-body">
{content_section("How the reading list works", """<p>Teachers select course texts annually from this approved departmental reading list. Every course also includes short stories, poetry, and supplementary essays. <strong>(F)</strong> denotes film.</p>
<p><em>Reading selections are reviewed and updated annually.</em></p>""", "OSA FAQ")}
{table_block("Grade-band reading lists", reading_table, "OSA FAQ")}
{table_block("Alternative reading options", alt_table, "OSA FAQ")}
{callout("Classroom libraries", "<p>Rooms <strong>209</strong> and <strong>212</strong> — additional reading opportunities beyond the core list.</p>", "callout-green")}
</div>""",
        },
        "part-iv-texts/02-grade-10": {
            "status": "draft",
            "html": f"""<div class="content-body">
{table_block("Grade 10 core list", """<table """ + T + """><tbody>
<tr><td>Romeo and Juliet · Life of Pi · The Alchemist · Batman Begins (F) · Black Panther (F) · Gladiator (F)</td></tr>
</tbody></table>""", "OSA FAQ")}
{text_cards_grid("Grade 10 Core Text Profiles", grade10_cards_html, "Unit materials · OSA English Department", intro="Grade 10 introduces essential analytical tools across drama, prose, and film.")}
</div>""",
        },
        "part-iv-texts/03-grade-11": {
            "status": "draft",
            "html": f"""<div class="content-body">
{table_block("Grade 11 core list", """<table """ + T + """><tbody>
<tr><td>Macbeth · Persepolis · The Crucible · The Great Gatsby · A Doll's House · The Outsider · Blindspotting (F) · Interstellar (F)</td></tr>
</tbody></table>""", "OSA FAQ")}
{text_cards_grid("Grade 11 Core Text Profiles", grade11_cards_html, "Unit materials · OSA English Department", intro="Grade 11 focuses on tragedy, modernist prose, historical allegory, and visual storytelling.")}
{link_card("IB Text Profile tool", "https://ibguides.netlify.app/Paper%202/ib_text_profile_template.html", "Open text profile template", "Course-long observations for Paper 2, Oral, and HL Essay.", "ibguides.netlify.app")}
{table_block("Quick Guide profiles (grade 11 texts)", quick_guide_links, "Text Quick Guide")}
</div>""",
        },
        "part-iv-texts/04-grade-12": {
            "status": "draft",
            "html": f"""<div class="content-body">
{table_block("Grade 12 core list", """<table """ + T + """><tbody>
<tr><td>Hamlet · The Things They Carried · The Kite Runner · Born a Crime · Kitchen · Death of a Salesman</td></tr>
</tbody></table>""", "OSA FAQ")}
{text_cards_grid("Grade 12 Core Text Profiles", grade12_cards_html, "Unit materials · OSA English Department", intro="Grade 12 prepares students for diploma and IB analysis through advanced study of tragedy, metafiction, memoir, and modern drama.")}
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
                """<p>The CART essay analyzes the relationship between <strong>author → text → topic</strong>: what the author is arguing about the diploma topic and how craft constructs that message. This is not personal response (that is PRTT). Focus on authorial intent and literary architecture.</p>
<ul class="content-list">
<li><strong>Author → Text:</strong> What is the author arguing about the topic, and how does the text itself prove it?</li>
<li><strong>Your job:</strong> Build a specific argument about the topic using one text and one character. Analyze how the writing constructs that argument, tying every claim to authorial choice and reader effect.</li>
<li><strong>Not this:</strong> A plot summary, personal reaction, or broad thematic overview without craft analysis. Characters are artistic constructions the author uses to establish an idea, not real people.</li>
</ul>
<blockquote class="pull-quote">A specific, honest, well-argued thesis with competent evidence integration will always outscore a vague, beautifully worded essay that says nothing.</blockquote>""",
                "CART Writing Notes · ELA 30-1 Diploma Exam Study Guide CART Essay.docx §1",
            ) + content_section(
                "Decoding the diploma topic",
                """<p>Every diploma topic follows the same sentence structure. Define every key term in the prompt before planning your argument.</p>
<ol class="content-list ordered">
<li><strong>Step 1 — Look up every abstract noun:</strong> Dictionary definitions reveal connotations you may have missed. <em>Longing</em> implies absence; <em>construction</em> implies active building. These nuances direct your argument.</li>
<li><strong>Step 2 — Paraphrase the topic:</strong> Put the topic entirely in your own words before writing a single sentence of your essay. This is your comprehension checkpoint.</li>
<li><strong>Step 3 — Check the causal verb:</strong> The verb linking the two concepts (<em>affects</em>, <em>shapes</em>, <em>plays</em>, <em>influences</em>) tells you the relationship you must argue. Your thesis must show this link as cause → effect.</li>
<li><strong>Step 4 — Watch for And / Or:</strong> If two concepts appear in the topic, both must appear in your response. Check that your thesis addresses each one.</li>
</ol>
<p class="body-copy-note"><strong>Topic example (Jan 2025):</strong> <em>…an individual's longing for the comfort associated with a sense of place.</em> — <em>longing</em> signals desire for what is absent; <em>comfort</em> implies safety, psychological refuge, or contentment (not merely physical coziness); <em>sense of place</em> can mean belonging across identity, family, and community, not only physical geography.</p>""",
                "ELA 30-1 Diploma Exam Study Guide CART Essay.docx §2 · -1 CART Writing Notes (revised).docx",
            ) + table_block(
                "Four thesis structures",
                f"""<p>Your thesis is the anchor of your entire essay. A strong thesis states a specific argument, establishes cause → effect, and implies depth (how and why). Four structures are available to you as starting points or inspiration:</p>
<table {T}>
<thead><tr><th>Structure</th><th>When to use</th><th>Architectural Pattern</th></tr></thead>
<tbody>
<tr><td><strong>A · HOWEVER</strong></td><td>Character starts somewhere, faces disruption, ends differently</td><td>Under normal conditions, [X]; <em>however</em>, when [special circumstance], [result] because [underlying reason].</td></tr>
<tr><td><strong>B · WHEN / BECAUSE</strong></td><td>Direct cause-and-effect with a clear mechanism</td><td>[Effect] occurs <em>when</em> [condition] <em>because</em> [underlying human truth].</td></tr>
<tr><td><strong>C · COMPLICATION</strong></td><td>Argument hinges on paradox, irony, or extreme form</td><td>[Quality], when it reaches [extreme form], carries unexpected cost: rather than [expected], it produces [paradox] — revealing [deeper human truth].</td></tr>
<tr><td><strong>D · CRAFT</strong></td><td>Explicitly driven by literary architecture and craft devices</td><td>[Author] utilizes [craft choice(s)] to illustrate [condition/action]; <em>however</em>, this [choice/mechanism] ultimately reveals [deeper underlying truth] regarding [topic].</td></tr>
</tbody></table>
<p class="body-copy-note"><strong>Words to avoid:</strong> <em>shows / demonstrates</em> (plot summary words) · <em>can / may / might</em> (signals lack of conviction) · <em>good or bad / positive or negative</em> (oversimplified false dichotomies). <strong>Words to use:</strong> <em>when, because, however, exposes, destabilizes, weaponizes, paralyzes</em> — rigorous causal and analytical phrasing.</p>""",
                "ELA 30-1 Diploma Exam Study Guide CART Essay.docx §3",
            ) + content_section(
                "Thesis models in practice · Structures A, B, C & D",
                """<p>See how each thesis structure operates across Satisfactory, Proficient, and Excellent benchmark tiers on a sample topic (e.g., <em>an individual's response to moral responsibility and self-awareness</em>):</p>
<div class="table-wrap"><table class="content-table verb-table">
<thead><tr><th>Structure</th><th>Level</th><th>Exemplar Thesis Statement</th><th>Marker Rationale</th></tr></thead>
<tbody>
<tr><td rowspan="3"><strong>Structure A<br>(HOWEVER)</strong></td><td>Satisfactory</td><td>Individuals who are self-aware tend to understand their responsibilities; however, when they face difficult circumstances, that self-awareness can make it harder for them to act.</td><td>States a basic contrast, but the mechanism remains general.</td></tr>
<tr><td>Proficient</td><td>When an individual develops genuine self-awareness about their moral obligations, they are initially compelled to meet them; however, when that awareness exposes the personal cost of responsibility, they may choose avoidance because self-knowledge without courage produces paralysis rather than integrity.</td><td>Establishes a clear psychological turning point and causal mechanism.</td></tr>
<tr><td>Excellent</td><td>When an individual possesses the moral clarity to recognize injustice, they are driven to act in its name; however, when that drive transforms into consuming self-scrutiny, it corrupts the very capacity for action it was meant to enable — leaving the individual not more virtuous, but more complicit, because understanding without will is its own form of moral failure.</td><td>Deep philosophical insight into moral complicity and psychological collapse.</td></tr>
<tr><td rowspan="3"><strong>Structure B<br>(WHEN / BECAUSE)</strong></td><td>Satisfactory</td><td>An individual will struggle to deal with their responsibilities when they become too focused on themselves, because self-awareness can get in the way of action.</td><td>Direct cause and effect, but simplistic mechanism.</td></tr>
<tr><td>Proficient</td><td>An individual's ability to fulfill their responsibilities deteriorates when their self-awareness becomes fixated on the consequences of action rather than its necessity, because a mind trained on risk and cost will always find reasons to delay what it cannot face.</td><td>Clear explanation of the internal thought process driving avoidance.</td></tr>
<tr><td>Excellent</td><td>Moral collapse becomes inevitable when an individual allows self-awareness to deepen into self-absorption, because the shift from knowing one's obligations to cataloguing one's feelings about them replaces responsibility with introspection — and introspection, however sophisticated, is not the same as conscience.</td><td>Profound distinction between introspection and genuine moral conscience.</td></tr>
<tr><td rowspan="3"><strong>Structure C<br>(COMPLICATION)</strong></td><td>Satisfactory</td><td>Self-awareness, when it becomes too intense, can make dealing with responsibility harder — revealing that knowing yourself is not always a good thing.</td><td>Names a paradox, but resolves it with an overgeneralized cliché.</td></tr>
<tr><td>Proficient</td><td>Self-awareness, when it sharpens into an honest reckoning with one's own limitations, undermines an individual's confidence in their ability to act — revealing that the clearer a person sees their responsibilities, the more paralyzed they may become by the fear of failing them.</td><td>Explores the tension between clarity of vision and fear of failure.</td></tr>
<tr><td>Excellent</td><td>Self-awareness, when it deepens into unsparing clarity, carries a destructive potential: rather than equipping an individual to meet their responsibilities with greater integrity, it exposes the gap between what they know they must do and what they are capable of doing — revealing that moral intelligence, without the will to act on it, is not a virtue but a source of private devastation.</td><td>Synthesizes the tragic irony of intellectual clarity divorced from courage.</td></tr>
<tr><td rowspan="3"><strong>Structure D<br>(CRAFT)</strong></td><td>Satisfactory</td><td>In <em>Hamlet</em>, Shakespeare uses the motif of acting and performed identity to show that Hamlet is trying to trick Claudius; however, this choice makes it harder for him to take real responsibility for his actions.</td><td><strong>Why it's only Satisfactory:</strong> It states what the choice is, but treats the outcome as a simple plot point rather than an explored mechanism.</td></tr>
<tr><td>Proficient</td><td>Shakespeare utilizes Hamlet's performance of madness to shield the protagonist from the political dangers of Elsinore; however, this deliberate fragmentation of self ultimately paralyzes his capacity for authentic action, because a life built on illusion eventually erodes the clarity required for moral responsibility.</td><td><strong>Why it's Proficient:</strong> It establishes a clear cause-and-effect chain, showing exactly how the authorial choice impacts the character's internal state.</td></tr>
<tr><td>Excellent</td><td>Shakespeare weaponizes theatrical performance to expose the futility of calculated action; however, as Hamlet's strategic play-acting devolves into genuine psychological paralysis, his reliance on illusion becomes his prison. Ultimately, this reveals that substituting the performance of justice for the execution of duty renders an individual complicit in the very corruption they sought to cleanse.</td><td><strong>Why it's Excellent:</strong> It synthesizes why it matters, moving from the literary device to a profound, universal commentary on human nature and the specific cost of that craft choice.</td></tr>
</tbody></table></div>
<p class="body-copy-note"><strong>Why markers favor Structure D:</strong> Use Structure D when you want your essay to be explicitly driven by how the author constructs the text, directly linking literary architecture to thematic meaning. This structure ensures your essay never slips into a plot summary.</p>""",
                "ELA 30-1 Diploma Exam Study Guide CART Essay.docx §3",
            ) + content_section(
                "Levels of thinking in the thesis · The What, How & Why",
                """<p>The diploma rubric rewards depth of analysis over surface plot summary. Markers read hundreds of essays; here is how to distinguish your argument by shifting from simple plot recap to precise craft analysis:</p>
<div class="table-wrap"><table class="content-table verb-table">
<thead><tr><th>Tier &amp; Level</th><th>Analytical Focus</th><th>The Trap vs. Breakthrough</th><th>Exemplar Thinking</th></tr></thead>
<tbody>
<tr><td><strong>Tier 1: Satisfactory<br>(The &ldquo;What&rdquo;)</strong></td><td>Reporting from the sidelines — telling what happens and noting a basic cause-and-effect without explaining how it works.</td><td><strong>The Trap:</strong> Reads like a book report or plot summary with theme labels.</td><td><em>&ldquo;In Hamlet, Shakespeare uses Hamlet to explore the theme of revenge and its consequences.&rdquo;</em></td></tr>
<tr><td><strong>Tier 2: Proficient &amp; Thoughtful<br>(The &ldquo;How&rdquo;)</strong></td><td>Looking under the hood — explaining how the character got there and the exact psychological mechanism driving their choices. <em>(The HOWEVER structure lives here)</em>.</td><td><strong>The Breakthrough:</strong> Explains the specific conditions and pressures causing a character to shift or crack.</td><td><em>&ldquo;Hamlet enters the play with the moral clarity to name Claudius's crime; however, when that clarity becomes an obsession with certainty over action, it destroys not only Claudius but everyone Hamlet claims to protect — revealing that justice deferred is not justice refined, but justice abandoned.&rdquo;</em></td></tr>
<tr><td><strong>Tier 3: Excellent &amp; Insightful<br>(The &ldquo;Why&rdquo;)</strong></td><td>The gold standard — explaining plot, analyzing mechanics, then zooming out to synthesize why any of this matters on a universal level. <em>(The COMPLICATION structure shines brightest here)</em>.</td><td><strong>The Breakthrough:</strong> Moving from the specific character's story to a profound, universal commentary on human nature and moral costs.</td><td><em>&ldquo;Self-awareness, when it deepens into unsparing clarity, carries a destructive potential: rather than equipping Hamlet to act with greater integrity, it exposes the unbridgeable gap between what he knows he must do and what he is capable of doing — revealing that moral intelligence, without the will to act on it, is not a virtue but a source of paralysis and private devastation.&rdquo;</em></td></tr>
</tbody></table></div>
<div class="table-wrap"><table class="content-table verb-table">
<thead><tr><th>Rubric Tier</th><th>Summary Formula</th></tr></thead>
<tbody>
<tr><td><strong>Satisfactory</strong></td><td><em>&ldquo;This happened.&rdquo;</em></td></tr>
<tr><td><strong>Proficient</strong></td><td><em>&ldquo;This happened because this specific pressure changed the character's mindset.&rdquo;</em></td></tr>
<tr><td><strong>Excellent</strong></td><td><em>&ldquo;This happened, which proves a tragic, messy truth about how all humans handle pressure.&rdquo;</em></td></tr>
</tbody></table></div>""",
                "ELA 30-1 Diploma Exam Study Guide CART Essay.docx §3",
            ) + content_section(
                "Essay structure A · Character transformation arc",
                f"""<p>The character transformation arc structures the essay around how an individual moves through conflict — analyzing not just <em>what</em> happens, but <em>how</em> pressures force change and <em>why</em> that shift produces a universal lesson about the topic. Follow one character through time: who they were → the pressure that changed them → what they became → what that reveals.</p>
<figure class="content-figure">
  <img src="../In%20action/Arc%20of%20the%20CART.JPG" alt="Arc of the CART character transformation whiteboard diagram" loading="lazy">
  <figcaption class="image-caption">Arc of the CART: Where a character starts (BP1 · What) → Changing conditions &amp; pressures (BP2 · How) → The change / result (BP3 · How) → Extracted lesson about the topic (BP4 · Why).</figcaption>
</figure>
<div class="table-wrap"><table {T}>
<thead><tr><th>Stage / Paragraph</th><th>Analytical Focus</th><th>Function &amp; Question</th></tr></thead>
<tbody>
<tr><td><strong>Introduction</strong></td><td>Orientation &amp; thesis</td><td>General observation → text link → thesis → directional statement</td></tr>
<tr><td><strong>BP1 · Stage 1: Who they were</strong></td><td>Starting conditions</td><td>Where the character starts — traits, situation, beliefs, and status quo in relation to the topic (<em>What</em>)</td></tr>
<tr><td><strong>BP2 · Stage 2: Pressure point</strong></td><td>Catalyst for change</td><td>Examine changing conditions or pressures pushing the character to change — what disrupts the status quo? (<em>How</em>)</td></tr>
<tr><td><strong>BP3 · Stage 3: The result</strong></td><td>Transformation outcome</td><td>What is the change (or failure to change)? Why this particular result? Analyze the shift rather than retelling plot (<em>How</em>)</td></tr>
<tr><td><strong>BP4 · Stage 4: The lesson</strong></td><td>Philosophical synthesis</td><td>What is the lesson that can be extracted from observing this process? (<em>Why</em> · Excellent-level synthesis about the topic)</td></tr>
<tr><td><strong>Conclusion</strong></td><td>Significance</td><td>Restate thesis in new language; show how your stages built to the insight; end with broader significance, not summary</td></tr>
</tbody></table></div>
<p class="body-copy-note"><strong>The What → How → Why progression:</strong> The transformation arc moves from establishing who the character was (<em>What</em>), through the pressures and mechanics of change (<em>How</em>), to the underlying insight about the human condition (<em>Why</em>). Best for texts with a clear protagonist arc.</p>""",
                "In action/Arc of the CART.JPG · ELA 30-1 Diploma Exam Study Guide CART Essay.docx §4 · CART Writing Notes",
            ) + content_section(
                "Essay structure B · Thematic exploration",
                """<p>Follow an idea through layers of complexity rather than a character through time. Best when your argument hinges on a paradox, when two concepts are in tension, or when you write more naturally as an essayist.</p>
<div class="table-wrap"><table class="content-table verb-table">
<thead><tr><th>Paragraph</th><th>Layer</th><th>Analytical Function</th></tr></thead>
<tbody>
<tr><td><strong>Introduction</strong></td><td>Framework</td><td>General observation → text link → thesis (pairs with COMPLICATION structure) → directional statement.</td></tr>
<tr><td><strong>Body Paragraph 1</strong></td><td>Angle 1: Straightforward Form</td><td>Establish the idea in its straightforward form — what does the text show us about this concept under normal conditions?</td></tr>
<tr><td><strong>Body Paragraph 2</strong></td><td>Angle 2: The Complication</td><td>Introduce the complication — where does the text challenge, subvert, or deepen that initial idea? This is your &ldquo;however&rdquo; or &ldquo;and yet&rdquo; turn.</td></tr>
<tr><td><strong>Body Paragraph 3</strong></td><td>Angle 3: The Cost / Insight</td><td>Reveal the cost or insight — what does the complication ultimately reveal about human nature? This is your philosophical synthesis.</td></tr>
<tr><td><strong>Conclusion</strong></td><td>Resolution</td><td>Show how your three angles built to the insight. Connect back to the thesis explicitly and end with universal significance.</td></tr>
</tbody></table></div>
<p class="body-copy-note"><strong>Note:</strong> Both Structure A and Structure B reach the same Excellent-level synthesis. The difference is the path: chronological arc vs. layered idea. The Thematic model pairs naturally with the <strong>COMPLICATION</strong> thesis structure.</p>""",
                "ELA 30-1 Diploma Exam Study Guide CART Essay.docx §4",
            ) + content_section(
                "Essay structure C · Craft-driven analysis",
                """<p>Follow the mechanics of storytelling: Rather than chasing a character chronologically through time, organize your essay around <strong>how the author's deliberate choices construct the text's central argument</strong>.</p>
<p>This model is best when your thesis hinges on structural choices, recurring motifs, narrative framing, or stylistic layers. It is a foolproof way to ensure you never accidentally slide into a plot summary.</p>
<div class="table-wrap"><table class="content-table verb-table">
<thead><tr><th>Paragraph</th><th>Architectural Phase</th><th>Focus &amp; Analytical Move</th></tr></thead>
<tbody>
<tr><td><strong>Introduction</strong></td><td>The Blueprint Setup</td><td>General observation → text link → craft-focused thesis (Structure D) → directional statement outlining your chosen literary devices.</td></tr>
<tr><td><strong>Body Paragraph 1</strong></td><td>The Blueprint<br>(Establishing Motif / Choice)</td><td>Establish how and why the author introduces this specific craft choice or motif. What is its initial function in relation to character or setting under normal conditions? <em>Focus: Don't just name the device; prove what thematic reality the author is building right out of the gate.</em></td></tr>
<tr><td><strong>Body Paragraph 2</strong></td><td>The Stress Test<br>(Complication / Evolution)</td><td>Show how the author evolves or complicates this craft choice when the story's main tension or pressure point hits. How does the motif change, or how does the character's reliance on this choice backfire? <em>Focus: Analyze the shift in language or imagery. This is your &ldquo;however&rdquo; or &ldquo;and yet&rdquo; turning point in the essay.</em></td></tr>
<tr><td><strong>Body Paragraph 3</strong></td><td>The Collapse or Revelation<br>(The Final Impact)</td><td>Analyze the ultimate outcome of this authorial choice. When the text reaches its climax, what does this literary device look like now? <em>Focus: Expose the hidden paradox or cost — how the very mechanism the character used to survive or cope became their undoing.</em></td></tr>
<tr><td><strong>Conclusion</strong></td><td>Synthesis of Craft &amp; Meaning</td><td>Restate your thesis using fresh language. Trace how the author's structural choices built up to the ultimate thematic takeaway. End by zooming out to show why this specific craft choice makes the commentary on human nature unforgettable.</td></tr>
</tbody></table></div>
<p class="body-copy-note"><strong>Pairing:</strong> Pairs seamlessly with <strong>Structure D (CRAFT)</strong> thesis statements. Markers reward this structure because it grounds every stage of the argument in artistic architecture rather than mere sequence of events.</p>""",
                "ELA 30-1 Diploma Exam Study Guide CART Essay.docx §4",
            ) + content_section(
                "Incorporating evidence",
                """<p><strong>Target ratio:</strong> Aim for approximately <strong>70% analysis : 30% evidence</strong>. A paragraph dominated by quotations is not demonstrating analytical thinking — it is demonstrating that you read the book.</p>
<p><strong>Three forms of evidence:</strong></p>
<ul class="content-list">
<li><strong>Direct Quotation:</strong> Exact words — analyze the specific language and word choices immediately after quoting.</li>
<li><strong>Paraphrase:</strong> Accurate and detailed — then explain why the moment matters to your argument.</li>
<li><strong>Event Reference:</strong> &ldquo;When [character] does X in response to Y&rdquo; — brief and analytical, not narrative storytelling.</li>
</ul>
<p><strong>The Four-Step Formula:</strong></p>
<ol class="content-list ordered">
<li><strong>1. Introduce:</strong> Brief context (who, when, what situation).</li>
<li><strong>2. Present:</strong> Quote, paraphrase, or event reference.</li>
<li><strong>3. Analyze Language:</strong> For quotes, examine specific word choices. Why this word? What does it evoke?</li>
<li><strong>4. Connect:</strong> Tie back to thesis using phrases like <em>&ldquo;this reveals…&rdquo;</em>, <em>&ldquo;the effect of this is…&rdquo;</em>.</li>
</ol>
<p class="body-copy-note"><strong>Key reminder:</strong> Never drop a quote as a standalone sentence. Every piece of evidence needs a sentence before it (context) and a sentence after it (analysis connecting to thesis).</p>""",
                "ELA 30-1 Diploma Exam Study Guide CART Essay.docx §5 · CART Writing Notes",
            ) + callout(
                "Weak vs strong evidence integration",
                """<p><strong>❌ Weak:</strong> Hamlet says, &ldquo;To be or not to be.&rdquo; This shows he is thinking about death.</p>
<p><strong>✓ Strong:</strong> Hamlet&rsquo;s paralysis is most nakedly exposed in his soliloquy, where contemplating death becomes philosophical evasion: &ldquo;To be or not to be&rdquo; — the question of action dressed in the language of metaphysics, allowing him to delay the responsibility he cannot face.</p>""",
            ) + content_section(
                "CART rubric · how to read it",
                """<p>Markers score four categories. <strong>Thought and Understanding</strong> is weighted most heavily — a weak thesis cascades through the whole essay. <strong>Supporting Evidence</strong> judges both <em>how</em> you use evidence and <em>what</em> you chose. Errors in <strong>Matters of Choice and Correctness</strong> are evaluated against the complexity of your writing: ambitious prose with minor lapses outscores simple error-free prose. Take controlled risks.</p>
<p>The tables below translate official rubric language into what it means for your CART draft.</p>""",
                "ELA 30-1 Diploma Exam Study Guide CART Essay.docx §6 · CART Rubric Practical Definitions.docx",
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
                "Exam strategy, time management & planning page",
                """<p><strong>Suggested time split (2.5–3 hours total):</strong></p>
<ul class="content-list">
<li><strong>Decode &amp; paraphrase topic:</strong> 5 min</li>
<li><strong>Brainstorm &amp; select text/character:</strong> 5–10 min</li>
<li><strong>Plan thesis &amp; directional statement:</strong> 5–10 min</li>
<li><strong>Draft introduction:</strong> 10–20 min</li>
<li><strong>Draft body paragraphs:</strong> 60–80 min</li>
<li><strong>Draft conclusion:</strong> 10–15 min</li>
<li><strong>Review thesis, evidence analysis &amp; transitions:</strong> 5–10 min</li>
</ul>
<p><strong>Use the planning page: markers read it and resolve borderline marks in your favor.</strong> You cannot lose marks for what is on your planning page. Write your thesis support, directional plan, and key quotes here. A marker who sees your thinking will resolve ambiguity in your favour.</p>
<p><strong>Final Pre-Submission Checklist:</strong></p>
<ul class="content-list">
<li>✓ <strong>Thesis:</strong> States a specific argument with cause → effect.</li>
<li>✓ <strong>Introduction:</strong> Has general observation, text link, thesis, and directional statement.</li>
<li>✓ <strong>Body Paragraphs:</strong> Each body paragraph has a topic sentence connecting directly to the thesis.</li>
<li>✓ <strong>Evidence:</strong> Every piece of evidence is immediately followed by language analysis and reader effect.</li>
<li>✓ <strong>Conclusion:</strong> Restates the thesis in new language and ends with broader human significance.</li>
<li>✓ <strong>Topic Coverage:</strong> All concepts from the diploma topic question are fully addressed (especially if linked by <em>and</em> / <em>or</em>).</li>
<li>✓ <strong>Voice:</strong> Analytical register maintained throughout — no slipping into plot summary.</li>
</ul>""",
                "ELA 30-1 Diploma Exam Study Guide CART Essay.docx §8 · Diploma Exam Study Guide - CART.pdf §9",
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
<p>Use the provided text as a springboard for your own thematic response. You may respond <strong>personally, creatively, analytically, or in hybrid form</strong> — as long as you maintain clear focus and coherent development throughout.</p>
<blockquote class="pull-quote">The PRTT evaluates how effectively you develop your ideas, not whether you reach a predetermined interpretation. There is no single right response — only a more or less well-developed one.</blockquote>""",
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
<tr><td><strong>Hybrid</strong></td><td>You can support your textual analysis with a relevant personal experience</td><td>Intro → analysis → personal connection → conclusion. Keep voice consistent.</td></tr>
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
                """<p>Three classroom walkthroughs cover format options, marked samples across rubric levels, and how markers apply the scale. They will appear on <a href="04-exemplar-index.html"><strong>Section 04 · CART &amp; PRTT Exemplar Index</strong></a> (coming soon — videos temporarily offline for web deploy).</p>""",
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
<blockquote class="pull-quote">Diploma multiple-choice questions evaluate your ability to analyze specific authorial choices and their precise effects.</blockquote>""",
                "OSA FAQ · Diploma Exam Study Guide - Reading Comprehension.pdf",
            ) + content_section(
                "Active reading strategy",
                """<ol class="content-list ordered">
<li><strong>Read the questions first.</strong> Read the questions first so you know what specific details and line references to look for.</li>
<li><strong>Annotate as you read.</strong> Mark tone shifts, figurative language, structural choices, key images, and deliberate details — diploma questions almost always target authorial choice.</li>
<li><strong>Classify each question</strong> before answering: literary device? tone? imagery? cross-text synthesis? Each type has a different strategy.</li>
<li><strong>Always return to the text.</strong> Never answer from memory or general theme knowledge — every answer is in the passage.</li>
</ol>""",
                "Diploma Exam Study Guide - Reading Comprehension.pdf §2",
            ) + content_section(
                "Multiple-choice strategy",
                """<p><strong>Two common analytical traps students encounter:</strong></p>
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
                """<p>Study official benchmark essays from Alberta <em>Examples of the Standards for Students&rsquo; Writing</em> to understand rubric standards, not to memorize templates.</p>
<ol class="content-list ordered">
<li><strong>Read the diploma topic first</strong> — decode keywords before reading the essay</li>
<li><strong>Predict the level</strong> — mark Thought &amp; Understanding, Evidence, Structure, and Language before checking the label</li>
<li><strong>Compare across levels</strong> — read Satisfactory and Proficient on the same topic, or Excellent vs Proficient on the same text</li>
<li><strong>Analyze essay architecture</strong> — analyze how high-scoring essays structure arguments and integrate quotes, but always write in your own voice</li>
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
                """<article class="placeholder-block is-pending" data-type="video">
  <div class="placeholder-meta">
    <span class="placeholder-type">Video</span>
    <span class="placeholder-status">Coming soon</span>
  </div>
  <h3 class="placeholder-heading">PRTT format walkthrough</h3>
  <p class="placeholder-note">Overview of analytical, hybrid, creative, and personal PRTT formats. Classroom video temporarily unavailable while media is re-hosted for web deploy.</p>
  <div class="placeholder-box" aria-hidden="true"><span class="placeholder-box-label">Coming soon</span></div>
</article>""",
                "TODO: restore PRTT Format - All Levels.mp4 (compress + re-add; see TODO_DEREK_TASKS.md)",
            ) + content_section(
                "PRTT exemplar walkthrough · all levels",
                """<article class="placeholder-block is-pending" data-type="video">
  <div class="placeholder-meta">
    <span class="placeholder-type">Video</span>
    <span class="placeholder-status">Coming soon</span>
  </div>
  <h3 class="placeholder-heading">PRTT exemplar walkthrough · all levels</h3>
  <p class="placeholder-note">Marked samples across rubric levels — calibrate Ideas and Impressions vs Presentation. Classroom video temporarily unavailable while media is re-hosted for web deploy.</p>
  <div class="placeholder-box" aria-hidden="true"><span class="placeholder-box-label">Coming soon</span></div>
</article>""",
                "TODO: restore PRTT Exemplar - All Levels.mp4 (compress + re-add; see TODO_DEREK_TASKS.md)",
            ) + content_section(
                "PRTT rubric walkthrough · all levels",
                """<article class="placeholder-block is-pending" data-type="video">
  <div class="placeholder-meta">
    <span class="placeholder-type">Video</span>
    <span class="placeholder-status">Coming soon</span>
  </div>
  <h3 class="placeholder-heading">PRTT rubric walkthrough · all levels</h3>
  <p class="placeholder-note">How markers move between levels on Ideas and Impressions and Presentation. Classroom video temporarily unavailable while media is re-hosted for web deploy.</p>
  <div class="placeholder-box" aria-hidden="true"><span class="placeholder-box-label">Coming soon</span></div>
</article>""",
                "TODO: restore PRTT Rubric Walkthrough - All Levels.mp4 (compress + re-add; see TODO_DEREK_TASKS.md)",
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
