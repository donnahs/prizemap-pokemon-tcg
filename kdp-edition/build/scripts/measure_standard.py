"""Find Standard Log page block and copy as standalone test HTML."""
import re

with open('output/prize-map-v1.html') as f:
    html = f.read()

idx = html.find('STANDARD <span class="gold">LOG</span>')
print(f"found 'STANDARD LOG' at byte offset {idx}")

back = html.rfind('<div class="page', 0, idx)
# Find matching close — naive: find next '<div class="page' after this start
fwd_next = html.find('<div class="page', back + 5)
print(f"page block: bytes {back} → {fwd_next}")

block = html[back:fwd_next]

# Wrap in minimal doc
head_end = html.find('</head>') + len('</head>')
head = html[:head_end]
doc = head + '<body>' + block + '</body></html>'

with open('/tmp/standard_test.html', 'w') as f:
    f.write(doc)

print(f"wrote /tmp/standard_test.html ({len(doc)} chars)")

# Now render it
from weasyprint import HTML
pages = HTML('/tmp/standard_test.html').render().pages
print(f"\nRender: {len(pages)} page(s)")

if len(pages) >= 1:
    boxes = []

    def walk(b):
        if hasattr(b, 'position_y') and hasattr(b, 'height'):
            boxes.append((b.position_y, b.height, type(b).__name__))
        for c in getattr(b, 'children', []):
            walk(c)

    walk(pages[0]._page_box)
    if boxes:
        ymax = max(b[0] + b[1] for b in boxes)
        print(f"  page 0 content bottom: {ymax:.1f}pt = {ymax * 0.3528:.1f}mm")
        print(f"  A4 height: 297mm")
        if len(pages) > 1:
            walk2 = []

            def walk_p2(b):
                if hasattr(b, 'position_y') and hasattr(b, 'height'):
                    walk2.append((b.position_y, b.height, type(b).__name__))
                for c in getattr(b, 'children', []):
                    walk_p2(c)

            walk_p2(pages[1]._page_box)
            if walk2:
                # what's on page 2?
                texts = []

                def collect_text(b, out):
                    if hasattr(b, 'text') and b.text:
                        out.append(b.text)
                    for c in getattr(b, 'children', []):
                        collect_text(c, out)

                collect_text(pages[1]._page_box, texts)
                print(f"\n  Page 2 text content: {' | '.join(t.strip() for t in texts if t.strip())[:300]}")
