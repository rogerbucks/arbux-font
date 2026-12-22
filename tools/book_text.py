"""The test book: Alice's Adventures in Wonderland (Lewis Carroll, 1865, public domain) and short passages in
other languages. Read by make_test_page.py (Book tab) and qa_book.py (readability checks).

specimens/book/alice.txt      # chapter title / paragraphs split by blank lines / _italic_ / "> " verse / *** break
specimens/book/languages.txt  # code | language | source, then the passage
"""
import html, os, re

BOOK = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "specimens", "book")

TRIALS = os.path.join(os.path.dirname(os.path.dirname(BOOK)), "build", "options")

# The versions compared. dw = extra weight, ls / ws = extra space between letters / words (em).
# A version uses the released fonts unless it has one of these, which book_options.py prepares:
# commit = the fonts as released at that commit.
# shapes = trial fonts with changes to the tiny (5px) and small (10px) designs, such as {5: dict(asc=836)}:
#          asc = height of tall letters (b d f h k l), xh = height of small letters (a c e n o), in 1/1000 em.
# fonts = the version whose prepared fonts to use, when it isn't this one.
OPTIONS = [
    dict(id="today", name="Today", what="The font as it is now", dw=0, ls=0, ws=0),
    dict(id="before", name="Before", what="The font before 22 December 2026: lighter, with shorter tall letters below 16px",
         dw=0, ls=0, ws=0, commit="5b8273d"),
]
RECOMMENDED = None          # while a choice is open: the id Claude recommends
RECOMMENDED_WHY = ""        # and why, in a sentence or two


def trial_id(o):
    """The folder in build/options/ this version's fonts are in, or None for the released fonts."""
    return o.get("fonts") or (o["id"] if "shapes" in o or "commit" in o else None)


def option_fonts(o, family="Sans"):
    """(upright, italic) WOFF2 paths for a version in Arbux Sans or Mono. Prepared ones exist once book_options.py has run."""
    trial = trial_id(o)
    d = os.path.join(TRIALS, trial) if trial else os.path.join(os.path.dirname(os.path.dirname(BOOK)), "fonts", "variable")
    return f"{d}/Arbux{family}[opsz,wght].woff2", f"{d}/Arbux{family}-Italic[opsz,wght].woff2"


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
