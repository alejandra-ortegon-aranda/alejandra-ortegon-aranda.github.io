#!/usr/bin/env python3
"""Fails (exit 1) if the built site contains banned words, em dashes or double hyphens in visible text."""
import re, sys, pathlib, html
ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "site")
BANNED = ["elevate", "elevated", "nestled", "boasts", "seamless", "top-notch", "cutting-edge", "state-of-the-art", "world-class",
          "unparalleled", "rest assured", "look no further", "second to none", "in today's fast-paced world", "unlock", "journey",
          "your trusted partner", "the best", "#1", "number one", "guarantee", "guaranteed", "realtor"]
bad = 0
for f in [p for p in sorted(ROOT.rglob("*.html")) + sorted(ROOT.rglob("*.txt")) if "assets" not in p.parts]:
    raw = f.read_text(encoding="utf-8")
    txt = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw, flags=re.S | re.I)
    txt = html.unescape(re.sub(r"<[^>]+>", " ", txt))
    attrs = " ".join(html.unescape(a) for a in re.findall(r'(?:content|alt|title|aria-label)="([^"]*)"', raw))
    hay = txt + " " + attrs
    for w in BANNED:
        for m in re.finditer(r"(?<![\w-])" + re.escape(w) + r"(?![\w-])", hay, re.I):
            print(f"{f}: banned '{w}': ...{hay[max(0,m.start()-50):m.end()+50].strip()}..."); bad += 1
    for ch, name in (("—", "em dash"), ("--", "double hyphen")):
        for m in re.finditer(re.escape(ch), hay):
            print(f"{f}: {name}: ...{hay[max(0,m.start()-50):m.end()+50].strip()}..."); bad += 1
print(f"scan: {bad} problem(s)")
sys.exit(1 if bad else 0)
