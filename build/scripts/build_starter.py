#!/usr/bin/env python3
"""
Prize Map Starter — smaller $7 impulse-buy version.
Uses the same templates/styles as the full workbook, but fewer repeats.
"""
from pathlib import Path
from jinja2 import Environment, FileSystemLoader, select_autoescape
from weasyprint import HTML, CSS
import re

ROOT = Path(__file__).resolve().parent.parent
TPL_DIR = ROOT / "templates"
CSS_PATH = ROOT / "assets" / "print.css"
OUT_DIR = ROOT / "output"
OUT_PDF = OUT_DIR / "prize-map-starter-v1.pdf"
OUT_HTML = OUT_DIR / "prize-map-starter-v1.html"
OUT_DIR.mkdir(parents=True, exist_ok=True)

PAGE_TOTAL = 26

env = Environment(
    loader=FileSystemLoader(str(TPL_DIR)),
    autoescape=select_autoescape(enabled_extensions=("html",)),
    trim_blocks=False,
    lstrip_blocks=False,
)

ROSTER = [
    ("cover.html",                 1, None),
    ("intro.html",                 1, None),
    ("how_to_use.html",            1, None),
    # 2 renders × 3 entries = 6 quick logs / 6 pages with current template.
    ("quick_log.html",             2, lambda i: {"start_num": i * 3 + 1, "entries_per_page": 3}),
    # 5 matches × 2-page spread = 10 pages.
    ("standard_log.html",          5, lambda i: {"page_num": 10 + i * 2, "page_total": PAGE_TOTAL}),
    ("misplay_journal.html",       2, None),
    ("weekly_review.html",         1, None),
    ("tournament_prep.html",       1, None),
    ("back_cover.html",            1, None),
]

PAGES_PER_RENDER = {
    "quick_log.html": 3,
    "standard_log.html": 2,
    "weekly_review.html": 2,
    "tournament_prep.html": 2,
}

DOC_HEAD = """<!DOCTYPE html>
<html lang="en">
<head><meta charset="utf-8"><title>Prize Map Starter v1.0</title></head>
<body>
"""
DOC_TAIL = "</body></html>"


def main() -> None:
    print("→ Prize Map Starter build starting")
    rendered_chunks = [DOC_HEAD]
    expected_pages = 0
    for tpl_name, count, ctx_fn in ROSTER:
        tpl = env.get_template(tpl_name)
        for i in range(count):
            ctx = ctx_fn(i) if callable(ctx_fn) else {}
            rendered_chunks.append(tpl.render(**ctx))
        pages_this = count * PAGES_PER_RENDER.get(tpl_name, 1)
        expected_pages += pages_this
        print(f"  ✓ {tpl_name:28s} ×{count} ({pages_this} pages)")

    rendered_chunks.append(DOC_TAIL)
    full_html = "\n".join(rendered_chunks)
    OUT_HTML.write_text(full_html, encoding="utf-8")

    raw_css = CSS_PATH.read_text() if CSS_PATH.exists() else ""
    css_no_page = re.sub(r'@page[^{]*\{[^}]+\}', '', raw_css)
    css_clean = css_no_page.replace('page-break-after: always', 'page-break-after: auto')
    patched_css_path = OUT_DIR / "print-patched-starter.css"
    patched_css_path.write_text(css_clean)

    full_html_clean = re.sub(
        r'style="[^"]*page-break-after:\s*always[^"]*"',
        'style="page-break-after: auto;"',
        full_html,
    )

    HTML(string=full_html_clean, base_url=str(ROOT)).write_pdf(
        str(OUT_PDF),
        stylesheets=[CSS(filename=str(patched_css_path)), CSS(string="@page { size: A4; margin: 0; }")],
    )
    print(f"\n✅ Starter PDF written: {OUT_PDF}")
    print(f"   expected pages: {expected_pages}")
    print(f"   size: {OUT_PDF.stat().st_size / 1024:,.1f} KB")


if __name__ == "__main__":
    main()
