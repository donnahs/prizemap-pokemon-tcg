#!/usr/bin/env python3
"""
PDF Vision Checker — automated visual QA for Prize Map PDF pages.
Runs see-image across any page range, collects scores/issues, dumps a report.
No WeasyPrint dependency — just pdftoppm + see-image + a scoring model.

Usage:
    python3 scripts/pdf_vision_check.py [--pages 4-22] [--watch]
    python3 scripts/pdf_vision_check.py --quick-log  # pages 4-21
    python3 scripts/pdf_vision_check.py --standard-log  # pages 22-61
"""
import subprocess
import sys
import os
import time
import re
from pathlib import Path
from collections import defaultdict

# ─── Config ───────────────────────────────────────────────
PROJECT = Path("/home/donnahs/projects/_active/PrizeMap_PokemonTCG/build")
PDF     = PROJECT / "output/prize-map-v1.pdf"
PNG_DIR = PROJECT / "output/_vision_check"
SEE_BIN = Path("/home/donnahs/bin/see-image")

# Quality rubric (what the model rates on)
RUBRIC = (
    "Rate this Pokemon TCG journal page out of 10 for visual design quality. "
    "Then list: (1) ONE specific thing to fix, and (2) one thing that looks great. "
    "Be specific — name the section and what's wrong or right."
)

# Ranges (0-indexed page numbers for pdftoppm)
PAGE_RANGES = {
    "ql":    (4, 21),   # Quick Log pages 4-21
    "sl":    (22, 61),  # Standard Log pages 22-61 (approx)
    "dr":    (62, 69),  # Deep Review
    "all":   (4, 95),   # Everything interior
}
# ────────────────────────────────────────────────────────────

def ensure_png_dir():
    PNG_DIR.mkdir(parents=True, exist_ok=True)

def render_pages(pdf_path: Path, start: int, end: int, prefix: str = "p"):
    """Render PDF pages [start..end] to PNG at 150dpi."""
    ensure_png_dir()
    out_pattern = str(PNG_DIR / f"{prefix}_%02d.png")
    cmd = [
        "pdftoppm", "-png", "-r", "150",
        "-f", str(start), "-l", str(end),
        str(pdf_path), out_pattern.rstrip(".png")
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"[pdftoppm ERROR] {result.stderr}", file=sys.stderr)
    # Collect generated files
    files = sorted(PNG_DIR.glob(f"{prefix}_*.png"))
    print(f"  Rendered {len(files)} pages ({start}-{end})")
    return files

def score_image(png_path: Path) -> dict:
    """Run see-image on one PNG, parse the rating + findings."""
    result = subprocess.run(
        [str(SEE_BIN), str(png_path), RUBRIC],
        capture_output=True, text=True, timeout=120
    )
    text = result.stdout.strip()

    # Parse rating: "7/10" or "Rating: 7/10" etc.
    rating = None
    issue = None
    good = None

    m = re.search(r"(\d+\.?\d?)\s*/\s*10", text)
    if m:
        rating = float(m.group(1))

    # Try to split on "fix" / "improve" / "thing to fix" / "specific thing"
    lines = text.split("\n")
    for i, line in enumerate(lines):
        ll = line.lower()
        if any(k in ll for k in ["fix:", "improve:", "thing to fix", "specific thing", "fix —", "specific improvement"]):
            issue = line.strip()
        if any(k in ll for k in ["looks great", "looks good", "thing that looks", "positive:", "well-designed", "looks solid"]):
            good = line.strip()

    return {
        "rating": rating,
        "issue": issue or text[:200],
        "good": good or "see report",
        "raw": text[:500],
    }

def check_pages(pdf_path: Path, start: int, end: int, name: str) -> dict:
    """Render + score a range of pages, return aggregated report."""
    print(f"\n{'='*50}")
    print(f"  Checking: {name} (pages {start}-{end})")
    print(f"{'='*50}")
    pages = render_pages(pdf_path, start, end, prefix=name.lower().replace(" ","_"))
    scores = []
    issues_by_score = defaultdict(list)

    for png in pages:
        print(f"  Checking {png.name}...", end=" ", flush=True)
        try:
            result = score_image(png)
            score = result["rating"]
            scores.append(score)
            bucket = int(score) if score else 0
            issues_by_score[bucket].append((png.name, result["issue"]))
            status = "✓" if (score and score >= 7) else "✗"
            print(f"{status} {score}/10")
            if score and score < 7:
                print(f"    → {result['issue'][:100]}")
        except Exception as e:
            print(f"ERROR: {e}")

    if not scores:
        print("  No pages scored.")
        return {}

    avg = sum(scores) / len(scores)
    print(f"\n  Average score: {avg:.1f}/10 ({len(scores)} pages)")
    print(f"  Score distribution:")
    for s in sorted(issues_by_score.keys(), reverse=True):
        count = len(issues_by_score[s])
        bar = "█" * count
        print(f"    {s}/10  {bar}  ({count}p)")

    return {
        "average": avg,
        "scores": scores,
        "issues": issues_by_score,
    }

def main():
    import argparse
    parser = argparse.ArgumentParser(description="PDF Vision QA")
    parser.add_argument("--pages", default="ql", help=f"Page range key: {list(PAGE_RANGES.keys())}")
    parser.add_argument("--watch", action="store_true", help="Watch mode: rebuild on file change")
    parser.add_argument("--name", default=None, help="Custom range name")
    args = parser.parse_args()

    key = args.pages.lower()
    if key not in PAGE_RANGES:
        print(f"Unknown range '{key}'. Options: {list(PAGE_RANGES.keys())}")
        sys.exit(1)

    start, end = PAGE_RANGES[key]
    name = args.name or f"pages {start}-{end}"

    if args.watch:
        print("Watch mode — press Ctrl+C to stop. Watching build folder...")
        last_mtime = 0
        while True:
            html_mtime = (PROJECT / "output/prize-map-v1.html").stat().st_mtime
            css_mtime  = (PROJECT / "assets/print.css").stat().st_mtime
            tpl_mtime  = max(
                (PROJECT / "templates/quick_log.html").stat().st_mtime,
                (PROJECT / "templates/standard_log.html").stat().st_mtime,
            )
            latest = max(html_mtime, css_mtime, tpl_mtime)
            if latest > last_mtime:
                last_mtime = latest
                print(f"\n[ $(date +%H:%M) ] Change detected — rebuilding...")
                result = subprocess.run(
                    ["/usr/bin/python3", str(PROJECT / "scripts/build.py")],
                    capture_output=True, text=True, timeout=180
                )
                if result.returncode != 0:
                    print(f"Build failed:\n{result.stderr[-500:]}")
                    time.sleep(5)
                    continue
                print(f"  Build OK — checking pages {start}-{end}...")
                check_pages(PDF, start, end, name)
            time.sleep(10)
    else:
        check_pages(PDF, start, end, name)

if __name__ == "__main__":
    main()
