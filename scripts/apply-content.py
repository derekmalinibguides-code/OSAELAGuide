#!/usr/bin/env python3
"""Apply drafted content to section HTML pages."""

import re
from pathlib import Path

from guide_content import PAGE_CONTENT

ROOT = Path(__file__).resolve().parent.parent

STATUS_LABELS = {
    "draft": "Draft",
    "partial": "Partial · placeholders remain",
    "outline": "Outline / placeholder",
}


def slugify_heading(text: str) -> str:
    base = re.sub(r"[^\w\s-]", "", text.lower())
    base = re.sub(r"[\s_·]+", "-", base).strip("-")[:56]
    return base or "section"


def add_section_ids(html: str) -> str:
    """Assign per-page ids on content blocks for TOC anchor links."""
    counts: dict[str, int] = {}

    def repl(match: re.Match) -> str:
        heading = match.group(1).strip()
        base = slugify_heading(heading)
        counts[base] = counts.get(base, 0) + 1
        sec_id = base if counts[base] == 1 else f"{base}-{counts[base]}"
        return f'<section class="content-block" id="{sec_id}">\n  <h2 class="content-heading">{heading}</h2>'

    return re.sub(
        r'<section class="content-block">\s*<h2 class="content-heading">([^<]*)</h2>',
        repl,
        html,
    )


def ensure_main_columns(html: str) -> str:
    """Wrap post-header page body in content + sticky TOC columns."""
    if 'class="main-columns"' in html:
        return html
    header_match = re.search(r'<header class="page-header">.*?</header>', html, re.DOTALL)
    main_open = html.find('<main class="page-main">')
    main_close = html.rfind("</main>")
    if not header_match or main_open == -1 or main_close == -1:
        return html
    insert_at = header_match.end()
    inner = html[insert_at:main_close].strip()
    wrapped = f"""
      <div class="main-columns">
        <div class="main-content">
{inner}
        </div>
        <aside class="page-toc" aria-label="On this page">
          <div class="toc-label">On this page</div>
          <nav class="toc-nav"></nav>
        </aside>
      </div>"""
    return html[:insert_at] + wrapped + "\n\n    " + html[main_close:]


def replace_main_content(html: str, new_content: str) -> str:
    """Replace placeholder-grid or content-body block before page-nav."""
    start = -1
    for cls in ("content-body", "placeholder-grid"):
        marker = f'<div class="{cls}">'
        pos = html.find(marker)
        if pos != -1:
            start = pos
            break
    if start == -1:
        return html
    nav = html.find('<nav class="page-nav"')
    if nav == -1:
        return html
    last_close = html[start:nav].rfind("</div>")
    if last_close == -1:
        return html
    end = start + last_close + len("</div>")
    return html[:start] + new_content + html[end:]


def apply_page(path: Path, key: str, data: dict) -> None:
    html = path.read_text(encoding="utf-8")
    note = data.get("note", "Drafted sections use your existing materials. Remaining blocks are still placeholders.")

    html = replace_main_content(html, data["html"] + "\n\n      ")
    html = add_section_ids(html)
    html = ensure_main_columns(html)

    # Update page status badge
    status = STATUS_LABELS.get(data.get("status", "partial"), "Partial")
    html = re.sub(
        r'<span class="page-status(?: is-\w+)?">[^<]*</span>',
        f'<span class="page-status is-{data.get("status", "partial")}">{status}</span>',
        html,
        count=1,
    )

    # Update outline note
    html = re.sub(
        r'<p class="page-outline-note">[^<]*</p>',
        f'<p class="page-outline-note">{note}</p>',
        html,
        count=1,
    )

    path.write_text(html, encoding="utf-8")
    print(f"  updated {path.relative_to(ROOT)}")


def main():
    applied = 0
    for key, data in PAGE_CONTENT.items():
        folder, name = key.rsplit("/", 1)
        for path in (ROOT / folder).glob(f"{name}.html"):
            apply_page(path, key, data)
            applied += 1
            break
        else:
            # try numbered prefix glob
            matches = list((ROOT / folder).glob(f"*{name}.html"))
            if matches:
                apply_page(matches[0], key, data)
                applied += 1
            else:
                print(f"  MISSING {key}")

    print(f"\nApplied content to {applied} pages.")


if __name__ == "__main__":
    main()
