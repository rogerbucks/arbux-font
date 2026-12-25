"""Reads a script's description file, docs/scripts/<script>.txt. The drawing code takes each letter's shape and signs from it, and
tools/qa_describe.py measures the finished font against it."""
import os

DOCS = os.path.join(os.path.dirname(__file__), "..", "docs", "scripts")
FORMS = ("alone", "end", "middle", "start")


def read(script):
    """{shape: facts}, [(code, name, shape, signs)]."""
    part, shapes, letters = None, {}, []
    for line in open(f"{DOCS}/{script}.txt", encoding="utf8"):
        f = [x.strip() for x in line.rstrip("\n").split(" | ")]
        if line.strip() in ("SHAPES", "LETTERS"):
            part = line.strip()
        elif part == "SHAPES" and len(f) == 6 and f[0] != "shape":
            shapes[f[0]] = dict(joins=f[1], holes=f[2].split("/"), tall=f[3] == "tall", deep=set(f[4].split()) - {"-"})
        elif part == "LETTERS" and len(f) == 5 and f[0].startswith("U+"):
            letters.append((int(f[0][2:], 16), f[2], f[3], f[4]))
    return shapes, letters


def signs(text, form):
    """[(where, sign)] a letter carries in this form: a above, b below, i inside, on attached, side beside."""
    joined = form in ("middle", "start")
    if " instead " in text:
        text, _, other = text.partition("; at the start and in the middle instead "); text = other if joined else text
    text, _, more = text.partition("; at the start and in the middle also ")
    return [tuple(s.split(":")) for s in text.split(", ") + ([more] if more and joined else []) if ":" in s]


def simple(script):
    """The same for a script whose letters keep one form: [(code, where, loops, height, below, parts)], each as written."""
    rows = [[x.strip() for x in l.split(" | ")] for l in open(f"{DOCS}/{script}.txt", encoding="utf8") if l.startswith("U+")]
    return [(int(f[0][2:], 16), *f[2:7]) for f in rows]


def is_simple(script):
    return "code | character | where" in open(f"{DOCS}/{script}.txt", encoding="utf8").read()


def hanging(script):
    """For scripts that hang from a headline: [(code, where, headline, stem, loops, below, parts)] and
    the joined sequences [(text, parts, headline, wider, what it is)]."""
    rows = [[x.strip() for x in l.split(" | ")] for l in open(f"{DOCS}/{script}.txt", encoding="utf8")]; at = next((i for i, r in enumerate(rows) if r == ["SEQUENCES"]), len(rows))
    return [(int(f[0][2:], 16), *f[2:8]) for f in rows if f[0].startswith("U+")], [tuple(f) for f in rows[at + 2:] if len(f) == 5]


def is_hanging(script):
    return "code | character | where | headline" in open(f"{DOCS}/{script}.txt", encoding="utf8").read()
