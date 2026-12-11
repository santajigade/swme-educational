#!/usr/bin/env python3
"""Style check for new guides (Santaji, 11 December 2026).

Usage: python tools/check_style.py <slug> [...]
Checks the built article.html: takeaways box first, FAQ last, 4 to 7 H2 sections,
no paragraph over 3 sentences or 60 words, no H2 section over about 200 words.
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def words(fragment):
    return len(html.unescape(re.sub(r"<[^>]+>", " ", fragment)).split())


def check(slug):
    hits = list(ROOT.glob(f"articles/*/{slug}/article.html"))
    if not hits:
        return [f"{slug}: article.html not found, build it first"]
    h = hits[0].read_text(encoding="utf-8")
    body = re.sub(r"<svg.*?</svg>|<figure.*?</figure>|<iframe.*?</iframe>", " ", h, flags=re.S)
    errs = []
    if "Key takeaways" not in h[:1500]:
        errs.append("takeaways box must come first")
    if "<details" not in h or h.rfind("<details") < h.rfind("<h2"):
        errs.append("FAQ (faq block) must be the last section")
    elif len(re.findall(r"<details", h)) < 3:
        errs.append("FAQ needs at least 3 questions")
    n_h2 = len(re.findall(r"<h2\b", h))
    if not 4 <= n_h2 <= 7:
        errs.append(f"{n_h2} H2 sections, need 4 to 7")
    for para in re.findall(r"<p>(.*?)</p>", body, flags=re.S):
        text = html.unescape(re.sub(r"<[^>]+>", " ", para))
        w = len(text.split())
        s = len(re.findall(r"[.!?](?:\s|$)", text.strip()))
        if w > 60 or s > 3:
            errs.append(f"paragraph too long ({w} words, {s} sentences): {text.strip()[:70]}...")
    parts = re.split(r"<h2\b", body)[1:]
    for part in parts:
        title = html.unescape(re.sub(r"<[^>]+>", "", part.split("</h2>")[0].split(">", 1)[-1]))
        if "<details" in part:
            continue
        w = words(part)
        if w > 230:
            errs.append(f"section '{title}' has {w} words, keep it near 200 or split it")
    return [f"{slug}: {e}" for e in errs]


if __name__ == "__main__":
    all_errs = [e for s in sys.argv[1:] for e in check(s)]
    print("\n".join(all_errs) if all_errs else "OK")
    sys.exit(1 if all_errs else 0)
