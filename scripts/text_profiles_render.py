#!/usr/bin/env python3
"""Render text profile HTML from parsed JSON."""

import json
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = Path(__file__).resolve().parent / "text_profiles_data.json"
SOURCE = "Texts/OSA English Diploma Text Quick Guide (1).pdf"


def slug(title: str) -> str:
    s = title.lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s


def fmt_clusters(text: str) -> str:
    items = re.findall(r"Cluster \d+ \([^)]+\):.+?(?=Cluster \d+ \(|$)", text)
    if not items:
        return f"<p>{escape(text)}</p>"
    lis = "".join(f"<li>{escape(i.strip())}</li>" for i in items)
    return f'<ul class="content-list cluster-list">{lis}</ul>'


def render_profile(p: dict) -> str:
    sid = slug(p["title"])
    approaches = "".join(f"<li>{escape(a)}</li>" for a in p.get("approaches", []))
    quotes = "".join(f"<li>{escape(q)}</li>" for q in p.get("quotes", []))
    mistakes = "".join(f"<li>{escape(m)}</li>" for m in p.get("mistakes", []))
    clusters = fmt_clusters(p.get("clusters", ""))

    return f"""<section class="content-block text-profile-block" id="{sid}">
  <h2 class="content-heading">{escape(p['title'])}</h2>
  <div class="body-copy">
    <p class="profile-meta"><strong>{escape(p.get('author_line', ''))}</strong> · {escape(p.get('genre', ''))}</p>
    <div class="table-responsive">
      <table class="content-table profile-table"><tbody>
        <tr><th>CART character(s)</th><td>{escape(p.get('cart_chars', ''))}</td></tr>
        <tr><th>Transformation arc</th><td>{escape(p.get('arc', ''))}</td></tr>
        <tr><th>Universal human truth</th><td><em>{escape(p.get('uht', ''))}</em></td></tr>
        <tr><th>CART themes</th><td>{escape(p.get('themes', ''))}</td></tr>
      </tbody></table>
    </div>
    <h3 class="profile-subhead">Best diploma topic clusters</h3>
    {clusters}
    <h3 class="profile-subhead">General topic approach ideas</h3>
    <ul class="content-list">{approaches}</ul>
    <h3 class="profile-subhead">Key quotes</h3>
    <ul class="content-list quotes-list">{quotes}</ul>
    <h3 class="profile-subhead">Common student mistakes</h3>
    <ul class="content-list mistakes-list">{mistakes}</ul>
    <div class="card-back-to-top">
      <a href="#text-nav" class="back-to-top-link"><span aria-hidden="true">↑</span> Back to Top / Text Index</a>
    </div>
  </div>
</section>"""


def render_all() -> str:
    profiles = json.loads(DATA.read_text(encoding="utf-8"))
    toc = "".join(
        f'<li><a href="#{slug(p["title"])}">{escape(p["title"])}</a></li>'
        for p in profiles
    )
    chips = "".join(
        f'<a href="#{slug(p["title"])}" class="jump-chip">{escape(p["title"])}</a>'
        for p in profiles
    )
    body = "".join(render_profile(p) for p in profiles)
    return f"""<div class="content-body">
<section class="content-block" id="diploma-text-profiles-quick-reference">
  <h2 class="content-heading">Diploma text profiles · quick reference</h2>
  <div class="body-copy">
    <p>Twenty texts from the OSA Text Quick Guide — CART-ready profiles with transformation arcs, universal human truths, topic clusters, approach ideas, anchor quotes, and common mistakes.</p>
    <nav class="profile-toc" aria-label="Text profiles">
      <p class="profile-toc-label">Jump to text</p>
      <ul class="profile-toc-list">{toc}</ul>
    </nav>
  </div>
</section>
{body}
</div>"""


if __name__ == "__main__":
    print(render_all()[:500])
