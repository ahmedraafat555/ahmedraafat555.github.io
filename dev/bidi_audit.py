#!/usr/bin/env python3
"""bidi_audit.py - find maths that sits in Arabic prose without a direction guard.

A "defect" is a run of maths/Latin text that:
  - is not inside <div class="formula"> (those get their direction from the block logic),
  - is not inside any element with dir="ltr" (or a .ltr/isolated span),
  - sits in Arabic text (the surrounding text has Arabic letters),
  - and contains a Latin digit or sub/superscript next to Latin letters,
    which is the combination that reorders or mirrors a bracket under RTL bidi.
    Arabic-Indic digits in Arabic prose (T1 = ٢٧٣) are the book's own convention
    and render in the right order, so they are not flagged.

Usage:
  python3 bidi_audit.py site/_content/g2s-math.html [more files]
Exit code 1 if any defect is found (used as a build gate).
"""
import re
import sys
from html.parser import HTMLParser

AR = re.compile(r"[\u0600-\u06FF]")
# maths-ish run: Latin letters, digits (Latin + Arabic-Indic), brackets, sub/superscripts, operators
RUN = re.compile(
    r"[A-Za-z0-9\u0660-\u0669\u2080-\u209C\u00B2\u00B3()\[\]{}^√·]"
    r"(?:[A-Za-z0-9\u0660-\u0669\u2080-\u209C\u00B2\u00B3()\[\]{}^√·\s=<>+\-×÷*/.,−≤≥]{0,80})"
)
OP = re.compile(r"[=<>+\-×÷*/−≤≥]")


class Audit(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []          # (tag, guarded)
        self.lesson = "?"
        self.heading = None
        self.buf = []
        self.hits = []

    def guarded(self):
        return any(g for _, g in self.stack)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        d = (a.get("dir") or "").lower()
        cls = a.get("class") or ""
        g = d == "ltr" or "formula" in cls.split() or "ltr" in cls.split() or tag in ("script", "style", "code", "pre")
        if tag in ("br", "img", "hr", "meta", "link"):
            return
        if tag in ("h2", "h3"):
            self.heading = tag
            self.buf = []
        self.stack.append((tag, g))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break
        if tag in ("h2", "h3") and self.heading == tag:
            self.lesson = re.sub(r"\s+", " ", "".join(self.buf)).strip()[:60] or self.lesson
            self.heading = None
            self.buf = []

    def handle_data(self, data):
        if self.heading:
            self.buf.append(data)
        if self.guarded():
            return
        if not AR.search(data):
            return
        for m in RUN.finditer(data):
            tok = m.group(0).strip()
            if len(tok) < 2:
                continue
            latin = re.search(r"[A-Za-z]", tok)
            if not latin and not OP.search(tok):
                continue
            if not (OP.search(tok) or len(re.findall(r"[A-Za-z]", tok)) >= 2):
                continue
            # only runs that carry Latin letters AND a digit or an operator can reorder;
            # a glossary word like (Domain) or an Arabic-Indic lesson number ١-٢ is fine as it is
            if not re.search(r"[A-Za-z]", tok):
                continue
            strong = re.search(r"[0-9\u2080-\u209C\u00B9\u00B2\u00B3]", tok)
            if not strong:
                continue
            ctx = re.sub(r"\s+", " ", data.strip())
            self.hits.append((self.lesson, tok[:40], ctx[:70]))


def audit(path):
    p = Audit()
    p.feed(open(path, encoding="utf-8").read())
    return p.hits


if __name__ == "__main__":
    files = sys.argv[1:]
    total = 0
    for f in files:
        hits = audit(f)
        if hits:
            print(f"\n== {f}: {len(hits)} unguarded maths run(s)")
            for lesson, tok, ctx in hits[:200]:
                print(f"  [{lesson}] {tok!r}  <- {ctx!r}")
        total += len(hits)
    print(f"\nTOTAL {total}")
    sys.exit(1 if total else 0)
