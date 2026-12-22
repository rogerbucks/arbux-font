"""The test book: Alice's Adventures in Wonderland (Lewis Carroll, 1865, public domain) and short passages in
other languages. Read by make_test_page.py (Book tab) and qa_book.py (readability checks).

specimens/book/alice.txt      # chapter title / paragraphs split by blank lines / _italic_ / "> " verse / *** break
specimens/book/languages.txt  # code | language | source, then the passage
"""
import html, os, re

BOOK = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "specimens", "book")

TRIALS = os.path.join(os.path.dirname(os.path.dirname(BOOK)), "build", "options")

# The versions compared. dw = extra weight, ls / ws = extra space between letters / words (em).
# shapes = changes to the tiny (5px) and small (10px) designs, built as trial fonts by book_options.py:
# asc = height of tall letters (b d f h k l), xh = height of small letters (a c e n o), in 1/1000 em.
# fonts = the option whose trial fonts to use, when it isn't this one.
OPTIONS = [
    dict(id="today", name="Today", what="The font as it is now", dw=0, ls=0, ws=0),
    dict(id="taller", name="Option 1", what="Below 16px, tall letters such as h, d and l stand taller", dw=0, ls=0, ws=0,
         shapes={5: dict(asc=836), 10: dict(asc=790)}),
    dict(id="balanced", name="Option 2", what="Below 16px, tall letters stand a little taller and small letters a little lower",
         dw=0, ls=0, ws=0, shapes={5: dict(asc=800, xh=590), 10: dict(asc=775, xh=578)}),
    dict(id="bolder", name="Option 3", what="Option 2, slightly bolder at every size", dw=40, ls=0, ws=0, fonts="balanced"),
]

RECOMMENDED = "taller"      # Claude's pick after the scores in specimens/book/scores.json; Roger decides
RECOMMENDED_WHY = ("It removes most of the misreads by itself, and it keeps the weight and the large small letters already chosen. "
                   "Option 2 scores about the same but changes more. Option 3 does a little better at 8px, but makes all text bolder.")


def option_fonts(o):
    """(upright, italic) WOFF2 paths for an option; the trial fonts must have been built."""
    trial = o.get("fonts") or ("shapes" in o and o["id"])
    d = os.path.join(TRIALS, trial) if trial else os.path.join(os.path.dirname(os.path.dirname(BOOK)), "fonts", "variable")
    return f"{d}/ArbuxSans[opsz,wght].woff2", f"{d}/ArbuxSans-Italic[opsz,wght].woff2"


def _read(name):
    with open(os.path.join(BOOK, name), encoding="utf-8") as f:
        return f.read()


def _blocks(text):
    for b in re.split(r"\n\s*\n", text.strip("\n")):
        if b.strip() == "***":
            yield "break", ""
        elif b.startswith(">"):
            yield "verse", "\n".join(line[2:] for line in b.split("\n"))
        else:
            yield "p", b


def chapters():
    """[(title, [(kind, text)])]: kind is p, verse or break; text still has its _italic_ marks."""
    out = []
    for part in re.split(r"(?m)^# ", _read("alice.txt"))[1:]:
        title, body = part.split("\n", 1)
        out.append((title.strip(), list(_blocks(body))))
    return out


def languages():
    """[(code, language, source, [(kind, text)])]"""
    out = []
    for part in re.split(r"(?m)^# ", _read("languages.txt"))[1:]:
        head, body = part.split("\n", 1)
        code, name, source = (x.strip() for x in head.split("|"))
        out.append((code, name, source, list(_blocks(body))))
    return out


def to_html(kind, text):
    if kind == "break":
        return '<p class="brk" aria-hidden="true">* * *</p>'
    t = re.sub(r"_([^_]+)_", r"<em>\1</em>", html.escape(text, quote=False))
    return f'<p class="verse">{t}</p>' if kind == "verse" else f"<p>{t}</p>"


def plain(text):
    return text.replace("_", "")
