#!/usr/bin/env python3
"""
Prize Map — master build script using Jinja2 + WeasyPrint.
Renders all sheet templates into a single PDF with correct page counts.
"""
from pathlib import Path
from jinja2 import Environment, FileSystemLoader, select_autoescape
from weasyprint import HTML, CSS

ROOT = Path(__file__).resolve().parent.parent           # build/
TPL_DIR = ROOT / "templates"
CSS_PATH = ROOT / "assets" / "print.css"
OUT_DIR = ROOT / "output"
OUT_PDF = OUT_DIR / "prize-map-kdp-edition-interior.pdf"
OUT_HTML = OUT_DIR / "prize-map-kdp-edition-interior.html"

OUT_DIR.mkdir(parents=True, exist_ok=True)

env = Environment(
    loader=FileSystemLoader(str(TPL_DIR)),
    autoescape=select_autoescape(enabled_extensions=("html",)),
    trim_blocks=False,
    lstrip_blocks=False,
)

# (template_filename, count, jinja_context_factory)
# pass None for no context, or a callable(i) → dict
ROSTER = [
    # KDP interior upload excludes front/back cover. Cover wrap is uploaded separately.
    ("intro.html",                   1, None),
    ("how_to_use.html",              1, None),
    ("quick_log.html",               6, lambda i: {"start_num": i * 3 + 1, "entries_per_page": 3}),
    # Current design renders Standard Log as a 2-page spread per match.
    # prize-map-v1.pdf is a premium workbook; total pages are kept honest by PAGES_PER_RENDER.
    ("standard_log.html",           20, lambda i: {"page_num": 10 + i * 2, "page_total": 82}),
    ("deep_review.html",             4, None),
    ("ingame_notes.html",            4, None),
    ("misplay_journal.html",         4, None),
    ("weekly_review.html",           4, None),
    ("matchup_tracker_grid.html",    1, None),
    ("matchup_tracker_notes.html",   1, None),
    ("tournament_prep.html",         1, None),
    ("deck_change_log.html",         2, None),
    ("monthly_goals_setting.html",   1, None),
    ("monthly_goals_review.html",    1, None),
    # Back cover excluded from interior upload.
]

DOC_HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Prize Map — Competitive TCG Improvement Workbook</title>
</head>
<body>
"""

DOC_TAIL = """
</body>
</html>
"""

def main() -> None:
    print("→ Prize Map build starting (WeasyPrint)")
    print(f"   templates: {TPL_DIR}")
    print(f"   css:       {CSS_PATH}")
    print(f"   output:    {OUT_PDF}\n")

    rendered_chunks = [DOC_HEAD]
    total_renders   = 0
    expected_pages  = 0

    # Actual pages emitted by current templates. This keeps the build report honest.
    # Quick Log: 6 renders × 1 page, with 3 compact entries per page.
    # Standard Log: 20 renders × 2-page spread.
    # Deep Review: 4 renders × 2 pages after removing orphan Deck Change overflow.
    # Weekly Review: 4 renders × 2 pages.
    # Tournament Prep: 1 render × 2 pages.
    PAGES_PER_RENDER = {
        "quick_log.html": 1,
        "standard_log.html": 2,
        "deep_review.html": 2,
        "weekly_review.html": 2,
        "tournament_prep.html": 2,
    }

    for tpl_name, count, ctx_fn in ROSTER:
        tpl = env.get_template(tpl_name)
        for i in range(count):
            ctx = ctx_fn(i) if callable(ctx_fn) else {}
            html = tpl.render(**ctx)
            rendered_chunks.append(html)
            total_renders += 1
        pages_this = count * PAGES_PER_RENDER.get(tpl_name, 1)
        expected_pages += pages_this
        plural = "s" if pages_this != 1 else ""
        print(f"  ✓ {tpl_name:32s} ×{count}  ({pages_this} page{plural})")

    rendered_chunks.append(DOC_TAIL)
    full_html = "\n".join(rendered_chunks)
    OUT_HTML.write_text(full_html, encoding="utf-8")

    print(f"\n→ Combined HTML: {len(full_html):,} chars")
    print(f"→ Expected pages: {expected_pages}")

    # Strip ALL @page rules from print.css.
    # Also replace page-break-after: always in print.css with auto.
    raw_css = CSS_PATH.read_text() if CSS_PATH.exists() else ""
    import re
    css_no_page = re.sub(r'@page[^{]*\{[^}]+\}', '', raw_css)
    css_clean = css_no_page.replace('page-break-after: always', 'page-break-after: auto')

    # Load patched CSS from file so WeasyPrint handles cascade correctly
    patched_css_path = OUT_DIR / "print-patched.css"
    patched_css_path.write_text(css_clean)
    base_css = CSS(filename=str(patched_css_path))
    # KDP-safe workbook trim: A4 / 8.27 x 11.69 inches.
    # This preserves the existing write-on layout without reflow/clipping.
    page_css = CSS(string="@page { size: A4; margin: 0; }")

    # Fix ALL occurrences of page-break-after: always in the HTML
    # (inline styles in templates override CSS — fix them all with regex)
    full_html_clean = re.sub(
        r'style="[^"]*page-break-after:\s*always[^"]*"',
        'style="page-break-after: auto;"',
        full_html
    )

    print("\n→ Rendering PDF (KDP-safe A4 interior workbook)…")
    html_doc = HTML(string=full_html_clean, base_url=str(ROOT))
    html_doc.write_pdf(str(OUT_PDF), stylesheets=[base_css, page_css])

    size_kb = OUT_PDF.stat().st_size / 1024
    print(f"\n✅ PDF written: {OUT_PDF}")
    print(f"   size:         {size_kb:,.1f} KB  ({expected_pages} pages)")


if __name__ == "__main__":
    main()
