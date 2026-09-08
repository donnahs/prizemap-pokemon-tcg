#!/usr/bin/env python3
"""
Prize Map — build script using Chromium headless (no WeasyPrint needed).
Renders all sheet templates into a single HTML then prints to PDF via chromium --print-to-pdf.
"""
from pathlib import Path
import subprocess, tempfile, os, sys

ROOT = Path(__file__).resolve().parent.parent
TPL_DIR = ROOT / "templates"
CSS_PATH = ROOT / "assets" / "print.css"
OUT_DIR = ROOT / "output"
OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT_PDF = OUT_DIR / "prize-map-v1.pdf"
OUT_HTML = OUT_DIR / "prize-map-v1.html"

CHROMIUM = "/snap/bin/chromium"
if not Path(CHROMIUM).exists():
    CHROMIUM = "chromium"

TEMPLATE_FILES = [
    ("cover.html", 1, None),
    ("intro.html", 1, None),
    ("how_to_use.html", 1, None),
    ("quick_log.html", 18, None),
    ("standard_log.html", 20, None),
    ("deep_review.html", 4, None),       # 2 pages each = 8
    ("ingame_notes.html", 4, None),
    ("misplay_journal.html", 4, None),
    ("weekly_review.html", 4, None),
    ("matchup_tracker_grid.html", 1, None),
    ("matchup_tracker_notes.html", 1, None),
    ("tournament_prep.html", 1, None),
    ("deck_change_log.html", 2, None),
    ("monthly_goals_setting.html", 1, None),
    ("monthly_goals_review.html", 1, None),
    ("back_cover.html", 1, None),
]

CSS_CONTENT = CSS_PATH.read_text() if CSS_PATH.exists() else ""

DOC_HEAD = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Prize Map v1.0</title>
  <style>{CSS_CONTENT}</style>
</head>
<body>
"""

DOC_TAIL = """
</body>
</html>
"""

def load_template(name: str) -> str:
    return (TPL_DIR / name).read_text(encoding="utf-8")

def main() -> None:
    print("→ Prize Map build starting (Chromium headless)")

    # Read all templates
    pages_html = []
    total_expected = 0

    for tpl_name, count, _ in TEMPLATE_FILES:
        tpl_content = load_template(tpl_name)
        for i in range(count):
            pages_html.append(tpl_content)
            pages = 2 if tpl_name == "deep_review.html" else 1
            total_expected += pages
            print(f"  ✓ {tpl_name} ×{count} ({pages} page{'s' if pages>1 else ''})")

    full_html = DOC_HEAD + "\n".join(pages_html) + DOC_TAIL
    OUT_HTML.write_text(full_html, encoding="utf-8")
    print(f"\n→ HTML written: {len(full_html):,} chars")

    # Print to PDF using Chromium headless
    tmp_html = OUT_HTML
    tmp_pdf = OUT_DIR / "prize-map-v1-tmp.pdf"

    cmd = [
        CHROMIUM,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        f"--print-to-pdf={tmp_pdf}",
        "--print-to-pdf-no-header",
        f"--print-to-pdf-paper-width=210",
        f"--print-to-pdf-paper-height=297",
        tmp_html,
    ]

    print(f"\n→ Running Chromium → PDF…")
    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode != 0:
        print(f"❌ Chromium failed:\nSTDOUT: {result.stdout[-500:]}")
        print(f"STDERR: {result.stderr[-500:]}")
        sys.exit(1)

    if tmp_pdf.exists():
        tmp_pdf.rename(OUT_PDF)
        size_kb = OUT_PDF.stat().st_size / 1024
        print(f"\n✅ PDF written: {OUT_PDF}")
        print(f"   size: {size_kb:,.1f} KB")
        print(f"   expected pages: {total_expected}")
    else:
        print(f"❌ PDF not created. Chromium output: {result.stdout[-300:]}")
        sys.exit(1)

if __name__ == "__main__":
    main()
