#!/usr/bin/env python3
"""Build part-iv-texts/05-text-quick-guide.html with jump chips and responsive wrappers."""

import json
from pathlib import Path
from text_profiles_render import render_all, slug

ROOT = Path(__file__).resolve().parent.parent
DATA = Path(__file__).resolve().parent / "text_profiles_data.json"

def build():
    profiles = json.loads(DATA.read_text(encoding="utf-8"))
    chips_html = "\n".join(
        f'            <a href="#{slug(p["title"])}" class="jump-chip">{p["title"]}</a>'
        for p in profiles
    )

    header_prefix = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Diploma Text Quick Guide · Part IV · OSA English Course Guide</title>
  <link rel="stylesheet" href="../assets/osa-course-guide.css">
</head>
<body class="page-section" data-part="part-iv">

  <div class="progress-bar" id="progress" aria-hidden="true"></div>

  <header class="topbar">
    <a class="topbar-brand" href="../index.html">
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
      <a href="../index.html">Home</a>
      <a href="../part-vi-ib/index.html">IB</a>
      <a href="https://ibguides.netlify.app/" class="nav-external" target="_blank" rel="noopener">IB Guides</a>
    </nav>
  </header>

  <button class="nav-toggle" id="nav-toggle" aria-expanded="false" aria-controls="side-nav">Sections</button>

  <div class="page-shell">
    <aside class="side-nav" id="side-nav" aria-label="Guide sections">
      <a class="side-nav-link" href="../index.html"><span class="side-nav-icon">⌂</span> Guide home</a>
      <div class="side-nav-group-label">Parts</div>
      <a class="side-nav-link side-nav-part" href="../part-i-program/index.html">Part I · Our ELA Program</a>
      <a class="side-nav-link side-nav-part" href="../part-ii-pathways/index.html">Part II · Pathways · Alberta & IB</a>
      <a class="side-nav-link side-nav-part" href="../part-iii-method/index.html">Part III · How We Read & Write</a>
      <a class="side-nav-link side-nav-part is-active" href="../part-iv-texts/index.html">Part IV · Texts & Reading Program</a>
      <a class="side-nav-link side-nav-section" href="../part-iv-texts/01-reading-program-overview.html">01 Reading Program Overview</a>
      <a class="side-nav-link side-nav-section" href="../part-iv-texts/02-grade-10.html">02 Grade 10 Texts</a>
      <a class="side-nav-link side-nav-section" href="../part-iv-texts/03-grade-11.html">03 Grade 11 Texts</a>
      <a class="side-nav-link side-nav-section" href="../part-iv-texts/04-grade-12.html">04 Grade 12 Texts</a>
      <a class="side-nav-link side-nav-section is-current" href="../part-iv-texts/05-text-quick-guide.html">05 Diploma Text Quick Guide</a>
      <a class="side-nav-link side-nav-part" href="../part-v-diploma/index.html">Part V · Alberta Diploma Hub</a>
      <a class="side-nav-link side-nav-part" href="../part-vi-ib/index.html">Part VI · IB Orientation</a>
      <a class="side-nav-link side-nav-part" href="../part-vii-signature/index.html">Part VII · Signature Experiences</a>
      <a class="side-nav-link side-nav-part" href="../part-viii-resources/index.html">Part VIII · Resources & Appendices</a>
    </aside>

    <main class="page-main">
      <header class="page-header">
        <p class="page-breadcrumb"><a href="index.html">Part IV</a> · <span>05 Diploma Text Quick Guide</span></p>
        <div class="page-header-watermark" aria-hidden="true">05</div>
        <h1 class="page-title">Diploma Text Quick Guide</h1>
        <p class="page-subtitle">Full CART-ready profiles for all twenty texts in the Quick Guide.</p>
        <div class="page-meta">
          <span class="pill pill-all">All Students</span>
        </div>
      </header>
      <div class="main-columns">
        <div class="main-content">
          <nav class="quick-jump-bar sticky-jump-bar" id="text-nav" aria-label="Jump to text profile">
            <div class="jump-chip-scroller">
              <span class="jump-bar-label">Jump to:</span>
{chips_html}
            </div>
          </nav>
"""

    footer_suffix = """
      <nav class="page-nav" aria-label="Section navigation">
        <a class="page-nav-prev" href="04-grade-12.html">← Grade 12 Texts</a>
        <a class="page-nav-index" href="index.html">Part IV index</a>
        <a class="page-nav-next" href="../part-v-diploma/index.html">Part V index →</a>
      </nav>

      <footer class="page-footer">
        <p>OSA English Course Guide · Part IV · Section 05 · <a href="../index.html">Home</a></p>
      </footer>
        </div>
        <aside class="page-toc" aria-label="On this page">
          <div class="toc-label">On this page</div>
          <nav class="toc-nav"></nav>
        </aside>
      </div>

    </main>
  </div>

  <script src="../assets/osa-course-guide.js"></script>
</body>
</html>
"""

    full_html = header_prefix + render_all() + footer_suffix
    out_file = ROOT / "part-iv-texts" / "05-text-quick-guide.html"
    out_file.write_text(full_html, encoding="utf-8")
    print(f"Built {out_file} ({len(full_html)} chars)")

if __name__ == "__main__":
    build()
