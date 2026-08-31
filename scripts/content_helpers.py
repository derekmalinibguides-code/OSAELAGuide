"""HTML helpers for course guide content blocks."""

from html import escape


def content_section(heading: str, inner: str, source: str | None = None) -> str:
    return f"""<section class="content-block">
  <h2 class="content-heading">{escape(heading)}</h2>
  <div class="body-copy">{inner}</div>
</section>"""


def callout(title: str, inner: str, variant: str = "") -> str:
    cls = f"callout {variant}".strip()
    return f"""<aside class="{cls}">
  <p class="callout-title">{escape(title)}</p>
  <div class="callout-body">{inner}</div>
</aside>"""


def pending(typ: str, print_tier: str, heading: str, note: str, source: str = "") -> str:
    return f"""<article class="placeholder-block is-pending" data-type="{typ.lower()}">
  <div class="placeholder-meta">
    <span class="placeholder-type">{escape(typ)}</span>
    <span class="placeholder-print">Print: {escape(print_tier)}</span>
    <span class="placeholder-status">Still to build</span>
  </div>
  <h3 class="placeholder-heading">{escape(heading)}</h3>
  <p class="placeholder-note">{escape(note)}</p>
  <div class="placeholder-box" aria-hidden="true"><span class="placeholder-box-label">Content placeholder</span></div>
</article>"""


def table_block(heading: str, table_html: str, source: str | None = None) -> str:
    return content_section(heading, f'<div class="table-wrap">{table_html}</div>', source)


def image_block(heading: str, src: str, alt: str, caption: str = "", source: str | None = None) -> str:
    cap = f'<figcaption class="image-caption">{escape(caption)}</figcaption>' if caption else ""
    inner = f"""<figure class="content-figure">
  <img src="{src}" alt="{escape(alt)}" loading="lazy">
  {cap}
</figure>"""
    return content_section(heading, inner, source)


def pathway_diagram(
    heading: str = "Pathway Structure & Course Flow",
    source: str | None = "Original · Context Documents/OSA FAQ English.pdf · IB-ELA-Course-Guide-Context.md",
) -> str:
    inner = """<figure class="pathway-diagram" aria-labelledby="pathway-diagram-title">
  <p id="pathway-diagram-title" class="visually-hidden">OSA English: shared core for all students branching to Alberta Diploma assessments for everyone and elective IB HL assessments.</p>
  <div class="pathway-flow">
    <div class="pathway-step pathway-step--root">
      <span class="pathway-label">Program</span>
      <strong class="pathway-title">OSA English Language Arts</strong>
      <span class="pathway-meta">Alberta Education · English Language Arts 10-1, 20-1, 30-1</span>
    </div>
    <div class="pathway-join" aria-hidden="true"></div>
    <div class="pathway-step pathway-step--core">
      <span class="pathway-badge pathway-badge--all">All students</span>
      <strong class="pathway-title">Shared ELA core · Grades 10–12</strong>
      <ul class="pathway-chip-list">
        <li>Close reading · technique + moment + effect</li>
        <li>Argument architecture per assessment</li>
        <li>Annotation · text observations · rubric language</li>
      </ul>
      <p class="pathway-links"><a href="../part-iii-method/index.html">Part III · Method</a> · <a href="../part-iv-texts/index.html">Part IV · Texts</a></p>
    </div>
    <div class="pathway-join pathway-join--fork" aria-hidden="true"></div>
    <div class="pathway-fork">
      <article class="pathway-door pathway-door--alberta">
        <span class="pathway-badge pathway-badge--alberta">Baseline · all students</span>
        <h3 class="pathway-door-title">Alberta Diploma</h3>
        <p class="pathway-door-dek">Every OSA English student prepares for the grade 12 Alberta English Diploma Exam.</p>
        <ul class="pathway-door-list">
          <li><strong>CART</strong> · critical analytical response</li>
          <li><strong>PRTT</strong> · personal response to text</li>
          <li><strong>Reading Comprehension</strong> · Part B multiple choice</li>
        </ul>
        <p class="pathway-links"><a href="02-alberta-pathway.html">§02 Alberta pathway</a> · <a href="../part-v-diploma/index.html">Part V · Diploma Hub</a></p>
      </article>
      <article class="pathway-door pathway-door--ib">
        <span class="pathway-badge pathway-badge--ib">Elective · IB HL</span>
        <h3 class="pathway-door-title">IB Literature HL</h3>
        <p class="pathway-door-dek">Students who elect IB add HL assessments and <strong>ENG 35</strong> — they remain Alberta diploma candidates.</p>
        <ul class="pathway-door-list">
          <li>Paper 1 · Paper 2 · Individual Oral · HL Essay · Extended Essay</li>
        </ul>
        <p class="pathway-links"><a href="../part-vi-ib/01-ib-overview.html#hl-assessment-map">HL assessment map</a> · <a href="03-ib-pathway.html">§03 IB pathway</a> · <a href="../part-vi-ib/index.html">Part VI</a> · <a href="https://ibguides.netlify.app/" target="_blank" rel="noopener">ibguides</a></p>
      </article>
    </div>
  </div>
</figure>"""
    return content_section(heading, inner, source)


def link_card(heading: str, href: str, label: str, note: str, source: str | None = None) -> str:
    inner = f"""<p>{escape(note)}</p>
<p><a class="content-link-card" href="{href}" target="_blank" rel="noopener">{escape(label)} →</a></p>"""
    return content_section(heading, inner, source)


def text_profile(title: str, author: str, fields: dict, source: str) -> str:
    rows = "".join(
        f"<tr><th>{escape(k)}</th><td>{v}</td></tr>"
        for k, v in fields.items()
    )
    return content_section(
        title,
        f"""<p class="profile-meta"><strong>{escape(author)}</strong></p>
<table class="content-table profile-table"><tbody>{rows}</tbody></table>""",
        source,
    )


def text_card(
    title: str,
    creator: str,
    form: str,
    badge_type: str,
    cover_src: str,
    craft_focus: list[str],
    themes: list[str],
    chips: list[str] | None = None,
    link_href: str | None = None,
    link_label: str | None = None,
) -> str:
    badge_cls = f"text-card-badge badge-{badge_type}"
    craft_lis = "".join(f"<li>{item}</li>" for item in craft_focus)
    theme_lis = "".join(f"<li>{item}</li>" for item in themes)
    chip_spans = "".join(f'<span class="text-card-chip">{escape(c)}</span>' for c in (chips or []))
    chips_html = f'<div class="text-card-chips">{chip_spans}</div>' if chips else ""
    link_html = f'<p class="text-card-link"><a href="{escape(link_href)}">{escape(link_label or "View Text Profile")} →</a></p>' if link_href else ""

    return f"""<article class="text-card">
  <div class="text-card-visual">
    <img class="text-card-img" src="{escape(cover_src)}" alt="{escape(title)} cover" loading="lazy">
    <span class="{badge_cls}">{escape(form)}</span>
  </div>
  <div class="text-card-content">
    <h3 class="text-card-title">{escape(title)}</h3>
    <p class="text-card-creator">{escape(creator)}</p>
    
    <div class="text-card-section-label">Craft &amp; Form Focus</div>
    <ul class="text-card-list">{craft_lis}</ul>
    
    <div class="text-card-section-label">Core Themes &amp; Inquiry</div>
    <ul class="text-card-list">{theme_lis}</ul>
    
    {link_html}
    {chips_html}
  </div>
</article>"""


def text_cards_grid(heading: str, cards_html: str, source: str | None = None, intro: str = "") -> str:
    intro_html = f'<p class="text-card-grid-intro">{intro}</p>' if intro else ""
    inner = f"""{intro_html}
<div class="text-card-grid">
{cards_html}
</div>"""
    return content_section(heading, inner, source)

