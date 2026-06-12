#!/usr/bin/env python3
"""Parse Text Quick Guide PDF into profile dicts."""

import json
import re
from pathlib import Path

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "Texts" / "OSA English Diploma Text Quick Guide (1).pdf"
OUT = ROOT / "scripts" / "text_profiles_data.json"


def normalize(text: str) -> str:
    return (
        text.replace("\u2019", "'")
        .replace("\u2018", "'")
        .replace("\u201c", '"')
        .replace("\u201d", '"')
        .replace("\u2014", "—")
        .replace("\u2013", "–")
    )


def parse_profile(block: str) -> dict:
    d: dict = {}
    m = re.search(r"Text \d+:\s*(.+?)(?:\nby |\nAuthor:)", block, re.S)
    if m:
        d["title"] = " ".join(m.group(1).split())

    m = re.search(r"Author:\s*(.+?)(?:\nGenre:)", block, re.S)
    if m:
        d["author_line"] = re.sub(r"\s+", " ", m.group(1).strip())
    else:
        m = re.search(r"Text \d+:\s*.+?\nby\s+(.+?)(?:\nGenre:)", block, re.S)
        if m:
            d["author_line"] = re.sub(r"\s+", " ", m.group(1).strip())

    m = re.search(r"Genre:\s*(.+?)(?:\nCART)", block, re.S)
    if m:
        d["genre"] = re.sub(r"\s+", " ", m.group(1).strip())

    m = re.search(r"CART Character\(s\):\s*(.+?)(?:\nTransformation)", block, re.S)
    if m:
        d["cart_chars"] = re.sub(r"\s+", " ", m.group(1).strip())

    m = re.search(r"Transformation Arc[^:]*:\s*(.+?)(?:\nUniversal Human Truth:)", block, re.S)
    if m:
        d["arc"] = re.sub(r"\s+", " ", m.group(1).strip())

    m = re.search(r"Universal Human Truth:\s*(.+?)(?:\nCART Themes:)", block, re.S)
    if m:
        d["uht"] = re.sub(r"\s+", " ", m.group(1).strip())

    m = re.search(r"CART Themes:\s*(.+?)(?:\nBest Diploma Topic)", block, re.S)
    if m:
        d["themes"] = re.sub(r"\s+", " ", m.group(1).strip())

    m = re.search(r"Best Diploma Topic Clusters:\s*(.+?)(?:\nGeneral Topic)", block, re.S)
    if m:
        d["clusters"] = re.sub(r"\s+\d+\s*$", "", re.sub(r"\s+", " ", m.group(1).strip()))

    m = re.search(r"General Topic Approach Ideas:\s*(.+?)(?:\nKey Quotes:)", block, re.S)
    if m:
        raw = m.group(1).strip()
        approaches = re.findall(r"Although.+?(?=(?:Although |$))", raw, re.S)
        d["approaches"] = [re.sub(r"\s+", " ", a.strip()) for a in approaches if a.strip()]

    m = re.search(r"Key Quotes:\s*(.+?)(?:\nCommon Student Mistakes:)", block, re.S)
    if m:
        raw = re.sub(r"\s+", " ", m.group(1).strip())
        quotes = re.findall(r'"[^"]+"\s*\([^)]+\)', raw)
        if not quotes:
            quotes = [raw]
        d["quotes"] = quotes

    m = re.search(r"Common Student Mistakes:\s*(.+?)(?:\n\d+\s*\n--|\Z)", block, re.S)
    if m:
        raw = m.group(1).strip()
        mistakes = re.split(r"\n(?=[A-Z\"])", raw)
        d["mistakes"] = [
            re.sub(r"\s+\d+\s*$", "", re.sub(r"\s+", " ", x.strip()))
            for x in mistakes
            if x.strip() and not re.fullmatch(r"\d+", x.strip())
        ]

    return d


def main():
    text = normalize("\n".join(p.extract_text() or "" for p in PdfReader(PDF).pages))

    blocks = re.split(r"(?=Text \d+:\s*)", text)
    profiles = []
    for block in blocks:
        if not block.strip().startswith("Text"):
            continue
        p = parse_profile(block)
        if p.get("title") and p.get("uht"):
            profiles.append(p)

    # Blindspotting lacks "Text 5:" header in PDF
    if not any(p["title"] == "Blindspotting" for p in profiles):
        m = re.search(
            r"Author: Carlos Lopez Estrada.+?Common Student Mistakes:.+?(?=\nText 6:)",
            text,
            re.S,
        )
        if m:
            bp = parse_profile("Text 5: Blindspotting\n" + m.group(0))
            bp["title"] = "Blindspotting"
            profiles.insert(4, bp)

    # sort by original text order from TOC
    order = [
        "Hamlet", "The Great Gatsby", "On the Rainy River", "The Things They Carried",
        "Blindspotting", "Born a Crime", "Kitchen", "Paul's Case", "Death of a Salesman",
        "The Yellow Wallpaper", "The Kite Runner", "Brave New World", "Persepolis",
        "La La Land", "Whiplash", "Boy", "Jojo Rabbit", "Beautiful Boy",
        "The Painted Door", "The Paper Menagerie",
    ]
    order_index = {t: i for i, t in enumerate(order)}
    profiles.sort(key=lambda p: order_index.get(p["title"], 999))

    OUT.write_text(json.dumps(profiles, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Wrote {len(profiles)} profiles to {OUT}")
    for p in profiles:
        print(f"  - {p['title']}")


if __name__ == "__main__":
    main()
