#!/usr/bin/env python3
"""Print the H2 headings and block order of the most recently published guides.

Used before writing (docs/DAILY_RUN.md step 3) so each new guide gets a shape
that differs from recent ones. Usage: python tools/recent_headings.py [N]
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
N = int(sys.argv[1]) if len(sys.argv) > 1 else 6

BLOCKS = [("takeaways", "Key takeaways"), ("toc", "In this guide"), ("dyk", "Did you know?"),
          ("table", "<table"), ("faq", "<details"), ("checklist", '<ol class="my-4">'),
          ("twocol", 'class="row g-3 my-4"'), ("svg", "<svg"), ("infographic", "{{infographic}}")]

items = []
for meta in ROOT.glob("articles/*/*/meta.json"):
    m = json.loads(meta.read_text(encoding="utf-8"))
    items.append((m.get("published", ""), m.get("sort_order", 0), meta.parent))
items.sort(reverse=True)

for pub, _, folder in items[:N]:
    html = (folder / "article.html").read_text(encoding="utf-8")
    heads = [re.sub(r"<[^>]+>", "", h) for h in re.findall(r"<h2[^>]*>(.*?)</h2>", html, re.S)]
    order = sorted(((html.find(k), name) for name, k in BLOCKS if k in html))
    words = len(re.sub(r"<[^>]+>", " ", html).split())
    print(f"{pub}  {folder.name}  ({len(heads)} H2, {words} words)")
    print("  blocks: " + " > ".join(n for _, n in order))
    for h in heads:
        print("  - " + h)
