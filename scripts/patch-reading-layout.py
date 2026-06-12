#!/usr/bin/env python3
"""Add main-columns layout and section ids to all section pages."""

import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location(
    "apply_content",
    Path(__file__).resolve().parent / "apply-content.py",
)
_apply = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_apply)

ROOT = Path(__file__).resolve().parent.parent


def main():
    patched = 0
    for path in sorted(ROOT.rglob("*.html")):
        html = path.read_text(encoding="utf-8")
        if 'class="page-section"' not in html:
            continue
        updated = _apply.ensure_main_columns(_apply.add_section_ids(html))
        if updated != html:
            path.write_text(updated, encoding="utf-8")
            patched += 1
            print(f"  patched {path.relative_to(ROOT)}")
    print(f"\nPatched {patched} section pages.")


if __name__ == "__main__":
    main()
