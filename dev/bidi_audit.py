#!/usr/bin/env python3
"""bidi_audit.py - find maths that sits in Arabic prose without a direction guard.

NOTE: run this on BUILT pages (site/*.html), never on site/_content/*.html.
Source files are pre-isolation on purpose, so auditing one exits 1 with a large
count (g2s-chem.html: 131 of 486) that means "not built yet", not "damaged".

A "defect" is a run of maths/Latin text that:
  - is not inside <div class="formula"> (those get their direction from the block logic),
  - is not inside any element with dir="ltr" (or an isolate span),
  - sits in an RTL context (no Arabic letter is required: a pure-maths line or
    a maths-only table cell counts too),
  - and needs isolation: a Latin letter together with a digit, a Latin letter
    together with a strong operator (= < > + × ÷ ≤ ≥ ^ √ ·) written either as a
    character or as an entity (&lt; &gt;), or a Latin-digit run that carries an
    operator/punctuation such as «(2, 2)», «(0, 5)», «1/8».

The same rule (needs_isolation + RUN) drives the isolator in build.py, so the
gate cannot undercount what the isolator failed to wrap: it counts the runs the
isolator would have to wrap and reports how many are guarded.

Usage:
  python3 bidi_audit.py site/g2s-math.html [more files]
Exit code 1 if any defect is found (used as a build gate).
"""
import re
import sys
from html.parser import HTMLParser

AR = re.compile(r"[\u0600-\u06FF]")
LATIN_LETTER = re.compile(r"[A-Za-z]")
LATIN_DIGIT = re.compile(r"[0-9]")
AR_DIGIT = re.compile(r"[\u0660-\u0669]")

ENTITY = r"&(?:lt|gt|amp|nbsp|quot|#\d{1,5}|#x[0-9a-fA-F]{1,5});"
MATH_CHARS = (r"\x20-\x7E"          # ASCII كله: حروف وأرقام وعلامات
              r"\u00A0-\u00FF"        # × ÷ ± ° ¼ ½ ¾ ² ³ µ
              r"\u0370-\u03FF"        # يوناني: π θ α β
              r"\u0660-\u0669"        # أرقام عربية-هندية
              r"\u2000-\u206F"        # ′ ″ ‰ … شرطات
              r"\u2070-\u209F"        # أسس ورموز سفلية
              r"\u2100-\u214F"        # ℝ ℕ ℤ ℚ ℂ
              r"\u2190-\u21FF"        # أسهم
              r"\u2200-\u22FF"        # ∞ ∪ ∩ ∈ ⊂ ∅ ∘ ∑ ∏ ∫ ≠ ≈ ≤ ≥ − √
              r"\u2300-\u23FF\u27E8-\u27EF\u2A00-\u2AFF"
              r"\s")
LONE_SYM = (r"∞∪∩∈∉⊂⊆⊃⊇∅→←↔⇒⇔∀∃ℝℕℤℚℂπθαβγλμσΔ∑∏∫∛∜∘≠≈±⌊⌋⟨⟩≤≥\u2212×÷√·°′″¼½¾⅓⅔")
# توكن من حرف واحد (زي «≤» واقف لوحده) برضه بيتقلب في سياق عربي: يتعزل زي أي رن رياضة
RUN = re.compile(r"(?:(?:[" + MATH_CHARS + r"])|" + ENTITY + r"){2,}|[" + LONE_SYM + r"]")

OP = re.compile(r"[=<>+\-\u00D7\u00F7*/\u2212\u2264\u2265.,%^\u221A\u00B7()\[\]{}\u00B0|‖]")
STRONG_OP = re.compile(r"[=<>+\-\u00D7\u00F7*/\u2212\u2264\u2265^\u221A\u00B7|‖]")
# رموز بيدي: أي توكن فيه واحد منها لازم يتعزل في سياق عربي، سواء فيه حرف لاتيني أو لأ
BIDI_SYM = re.compile(r"[∞∪∩∈∉⊂⊆⊃⊇∅|‖→←↔⇒⇔∀∃ℝℕℤℚℂπθαβγλμσΔ∑∏∫∛∜∘≠≈±⌊⌋⟨⟩≤≥\u2212×÷√·°′″¼½¾⅓⅔]")

GUARDED_TAGS = {"script", "style", "code", "pre", "svg"}
CODE_CLASSES = {"code", "code-block", "codeblock", "snippet"}


def needs_isolation(tok):
    """True when this run reorders or mirrors itself unless it is isolated."""
    t = tok.strip()
    if len(t) < 2:
        return False
    # رن فيه أرقام عربية-هندية بيتقري صح في سياق عربي (من اليمين)؛ عزله LTR بيقلب
    # ترتيب مقاطعه (٢٨ ÷ ١٤ = ٢ بتطلع ٢ = ١٤ ÷ ٢٨). فمفيش عزل LTR ليه خالص.
    if AR_DIGIT.search(t):
        return False
    if BIDI_SYM.search(t):
        return True
    letter = bool(LATIN_LETTER.search(t))
    digit = bool(LATIN_DIGIT.search(t))
    ardig = bool(AR_DIGIT.search(t))
    op = bool(OP.search(t)) or ("&lt;" in t) or ("&gt;" in t)
    strong = bool(STRONG_OP.search(t)) or ("&lt;" in t) or ("&gt;" in t)
    if letter and (digit or ardig):
        return True
    if letter and strong:
        return True
    if digit and op:
        return True
    return False


class Scan(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []          # (tag, guarded)
        self.lesson = "?"
        self.heading = None
        self.buf = []
        self.hits = []           # unguarded runs that need isolation
        self.guarded_runs = 0
        self.runs = 0

    def guarded(self):
        return any(g for _, g in self.stack)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        d = (a.get("dir") or "").lower()
        cls = a.get("class") or ""
        style = a.get("style") or ""
        g = (d == "ltr" or "formula" in cls.split() or "ltr" in cls.split()
             or "unicode-bidi" in style or tag in GUARDED_TAGS
             or bool(CODE_CLASSES & set(cls.split())))
        if tag in ("br", "img", "hr", "meta", "link", "input"):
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
        line = self.getpos()[0]
        for m in RUN.finditer(data):
            tok = m.group(0)
            if not needs_isolation(tok):
                continue
            self.runs += 1
            if self.guarded():
                self.guarded_runs += 1
                continue
            ctx = re.sub(r"\s+", " ", data.strip())
            self.hits.append((line, self.lesson, tok.strip()[:40], ctx[:70]))


def scan(path):
    p = Scan()
    p.feed(open(path, encoding="utf-8").read())
    isolate_spans = open(path, encoding="utf-8").read().count("unicode-bidi:isolate")
    return {"runs": p.runs, "guarded": p.guarded_runs, "unguarded": p.hits,
            "isolate_spans": isolate_spans}


def audit(path):
    return scan(path)["unguarded"]


if __name__ == "__main__":
    files = sys.argv[1:]
    total = 0
    spans = 0
    for f in files:
        st = scan(f)
        spans += st["isolate_spans"]
        if st["unguarded"]:
            print(f"\n== {f}: {len(st['unguarded'])} unguarded maths run(s)"
                  f" of {st['runs']} (guarded {st['guarded']})")
            for line, lesson, tok, ctx in st["unguarded"][:200]:
                print(f"  {f}:{line} [{lesson}] {tok!r}  <- {ctx!r}")
        total += len(st["unguarded"])
    print(f"\nTOTAL unguarded {total} | isolate spans {spans}")
    sys.exit(1 if total else 0)
