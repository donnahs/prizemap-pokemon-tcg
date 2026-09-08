#!/usr/bin/env python3
"""
pdf_inspect.py — Inspect a PDF: page count, size, metadata, fonts, corruption.
Usage: python pdf_inspect.py <path-to-pdf>
"""
import sys
import os
from pathlib import Path

try:
    import pymupdf as fitz
except ImportError:
    try:
        import fitz
    except ImportError:
        print("❌ pymupdf (fitz) not installed. Run: pip install pymupdf")
        sys.exit(1)


def inspect(path: str) -> None:
    p = Path(path)
    if not p.exists():
        print(f"❌ File not found: {path}")
        sys.exit(1)

    doc = fitz.open(str(p))
    n_pages = len(doc)
    page_w = doc[0].rect.width
    page_h = doc[0].rect.height
    size_kb = p.stat().st_size / 1024

    print(f"╔══════════════════════════════════════════╗")
    print(f"║           PDF INSPECTOR                   ║")
    print(f"╠══════════════════════════════════════════╣")
    print(f"║ Path:       {str(p)[:38]:<38} ║")
    print(f"║ Size:       {size_kb:>8.1f} KB                  ║")
    print(f"║ Pages:      {n_pages:>8}                       ║")
    print(f"║ Page size:  {page_w:.1f} × {page_h:.1f} pts           ║")
    print(f"║             ({page_w/72:.2f}\" × {page_h/72:.2f}\" @ 72dpi)    ║")
    print(f"╠══════════════════════════════════════════╣")

    # Metadata
    meta = doc.metadata
    if meta:
        print(f"║ Title:    {meta.get('title',''):<42} ║")
        print(f"║ Producer: {meta.get('producer',''):<42} ║")
        print(f"║ Creator:  {meta.get('creator',''):<42} ║")

    # Fonts (sampled from page 1)
    fonts_seen = set()
    for page_num in range(min(3, n_pages)):
        page = doc[page_num]
        for font in page.get_fonts():
            fonts_seen.add(font[3].split("/")[-1][:40])

    print(f"╠══════════════════════════════════════════╣")
    print(f"║ FONTS ({len(fonts_seen)} found, first 10 shown)          ║")
    for f in sorted(fonts_seen)[:10]:
        print(f"║   · {f:<44} ║")

    print(f"╠══════════════════════════════════════════╣")
    print(f"║ PAGE BREAKDOWN                          ║")
    # Sample sizes across pages
    varied = False
    for i in range(min(10, n_pages)):
        pw = doc[i].rect.width
        ph = doc[i].rect.height
        if abs(pw - page_w) > 1 or abs(ph - page_h) > 1:
            varied = True
            break
    if varied:
        print(f"║ ⚠ Mixed page sizes detected             ║")
        sizes = {}
        for i in range(n_pages):
            key = f"{doc[i].rect.width:.0f}x{doc[i].rect.height:.0f}"
            sizes[key] = sizes.get(key, 0) + 1
        for k, v in sorted(sizes.items()):
            print(f"║   {k} pts: {v} pages{' '*30} ║")
    else:
        print(f"║ ✓ Uniform page size                     ║")

    doc.close()

    # Sanity check against typical targets
    print(f"╠══════════════════════════════════════════╣")
    print(f"║ SANITY                                  ║")
    if n_pages == 0:
        print(f"║ ❌ ZERO PAGES — corrupted PDF?           ║")
    elif n_pages < 10:
        print(f"║ ⚠ Very short ({n_pages} pages)                   ║")
    elif n_pages > 200:
        print(f"║ ⚠ Very long ({n_pages} pages)                   ║")
    else:
        print(f"║ ✓ Page count OK                         ║")
    print(f"╚══════════════════════════════════════════╝")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python pdf_inspect.py <path-to-pdf>")
        sys.exit(1)
    inspect(sys.argv[1])
