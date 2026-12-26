"""Chinese characters from drawn parts. tools/han/parts.txt holds the parts, each drawn once as centre lines in a square 100 wide and high, y down.
tools/han/layout.txt says which parts a character is made of and where they stand.

A part is a list of strokes with ; between them, written as in tools/square.py or with these short forms:
    H50 6 94            a level stroke at height 50 from x 6 to x 94
    V50 5 95            an upright at x 50 from y 5 to y 95
    J55 6 90            an upright that ends in a hook to the left;   U30 8 88 90   one that turns to the right at y 88 and runs to x 90, then up
    P 50,6 6,93         a stroke that falls to the left;   N 50,30 94,93   one that falls to the right;   Q 20,10 8,94   one that starts upright
    T 40,34 60,66       a short straight stroke, a dot
    B 13 15 87 87       a closed box: left, top, right, bottom
"""
import os, re
from fontTools import unicodedata
HERE = os.path.dirname(os.path.abspath(__file__)) + "/han"


def expand(stroke):
    """One stroke in the short forms as points for tools/square.py."""
    s = stroke.strip(); k = s[0]
    if k in "PNQT":
        a, b = s[1:].split(); (x0, y0), (x1, y1) = (tuple(map(float, p.split(","))) for p in (a, b)); w, h = x1 - x0, y1 - y0
        q = {"P": f"q{x0 + .16 * w:g},{y0 + .66 * h:g} ", "N": f"q{x0 + .38 * w:g},{y0 + .62 * h:g} ", "Q": f"c{x0:g},{y0 + .52 * h:g} {x0 - .02 * w:g},{y0 + .78 * h:g} ", "T": ""}[k]
        return f"{a} {q}{b}"
    if k in "HVJUB":
        v = [float(x) for x in s[1:].split()]
        if k == "H": return f"{v[1]:g},{v[0]:g} {v[2]:g},{v[0]:g}"
        if k == "V": return f"{v[0]:g},{v[1]:g} {v[0]:g},{v[2]:g}"
        if k == "J": return f"{v[0]:g},{v[1]:g} r{v[0]:g},{v[2]:g} {v[0] - 20:g},{v[2] - 2:g}"
        if k == "U": return f"{v[0]:g},{v[1]:g} r{v[0]:g},{v[2]:g} {v[3] + 3:g},{v[2]:g} {v[3] + 3:g},{v[2] - 18:g}"
        return f"{v[0]:g},{v[1]:g} {v[2]:g},{v[1]:g} {v[2]:g},{v[3]:g} {v[0]:g},{v[3]:g} z"
    return s


def load_parts(path=None):
    """{part: its strokes}, {part: the room inside it for another part}"""
    parts, room = {}, {}
    for f in ([path] if path else sorted(f"{HERE}/{n}" for n in os.listdir(HERE) if n.startswith("parts"))):
        for line in open(f, encoding="utf8"):
            if not line.strip() or line[0] == "#":
                continue
            name, text = line.strip().split(" ", 1); text, _, box = text.partition("@")
            parts[name] = [expand(s) for s in text.split(";")]
            if box:
                room[name] = tuple(float(v) for v in box.split(","))
    return parts, room


NUM = re.compile(r"(-?[\d.]+),(-?[\d.]+)")


def moved(stroke, m):
    """A stroke moved and stretched: m = (x offset, y offset, x factor, y factor)."""
    if " r" in stroke:                                     # rounded corners shrink with the part
        stroke = re.sub(r" r(-?[\d.]+,)", lambda p: f" r{8 * min(1, 0.25 + 0.75 * min(m[2], m[3])):.1f}:{p[1]}", stroke)
    return NUM.sub(lambda p: f"{m[0] + m[2] * float(p[1]):.1f},{m[1] + m[3] * float(p[2]):.1f}", stroke)


# ---------------------------------------------------------------- a font of Chinese characters: tools/script_chinese_<n>.py takes everything from here
HOW = {"⿰": "{0} on the left, {1} on the right", "⿱": "{0} above {1}", "⿲": "{0}, {1} and {2} side by side", "⿳": "{0}, {1} and {2} from top to bottom", "⿴": "{1} inside {0}",
       "⿵": "{1} under the frame of {0}", "⿶": "{1} in the bowl of {0}", "⿷": "{1} in {0}, open to the right", "⿸": "{0} over the top and left of {1}", "⿹": "{0} over the top and right of {1}",
       "⿺": "{0} under the left and foot of {1}", "⿻": "{0} and {1} laid over each other", "⿼": "{1} in {0}, open to the left", "⿽": "{0} under the right and foot of {1}"}
SPLIT = {k: 3 if k in "⿲⿳" else 2 for k in HOW}


def layout(n):
    """{character: (what it is made of, [(part, where it stands)])} of tools/han/layout_<n>.txt."""
    out = {}
    for line in open(f"{HERE}/layout_{n}.txt", encoding="utf8"):
        if line[0] != "#":
            c, made, *ps = line.split(); out[c] = made, [(k, tuple(int(v) / d for v, d in zip(m.split(","), (10, 10, 1000, 1000)))) for k, m in (p.split(":") for p in ps)]
    return out


def words(made):
    """A composition such as ⿰日月 in plain words. A part that is no character is named by its own parts."""
    if made in ("-", ""):
        return "drawn whole"
    t = list(made)

    def read():
        x = t.pop(0)
        if x not in SPLIT:
            return x
        kids = [read() for _ in range(SPLIT[x])]
        return HOW[x].format(*(f"({k})" if len(k) > 1 else k for k in kids))
    return read()


def clear(P, lo, hi):
    """The box for tools/square.py that keeps the ink of a character, x from lo to hi, inside its square, so that bold neighbours do not touch."""
    edge = 2.6 + 0.046 * P.W; a, b = max(lo, edge), min(hi, 100 - edge)
    if hi - lo < 20:
        return None
    k = (b - a) / (hi - lo); return a - k * lo, 0, a + k * (100 - lo), 100


def fill(module, n, light=1.0):
    """Gives a script module its letters, descriptions and settings for the checks."""
    from square import letter, ADVANCE
    parts, _ = load_parts(); chars = layout(n)

    def one(ps):
        text = "; ".join(moved(s, m) for k, m in ps for s in parts[k])
        x = [float(a) for a, _ in NUM.findall(text)]; lo, hi = min(x), max(x)
        return lambda P: (letter(P, [(text, clear(P, lo, hi))], light, even=True), {})
    module.update(LETTERS={f"uni{ord(c):04X}" if ord(c) < 0x10000 else f"u{ord(c):05X}": (ord(c), one(ps)) for c, (_, ps) in chars.items()}, MARKS={}, COMPOSED={}, SIDES={}, KERNED=[],
                  METRICS=(1000, -250), WORDS={ord(c): words(made) for c, (made, _) in chars.items()}, height=lambda P: P.cap, anchors=lambda *a: {}, advance=lambda n: ADVANCE, UNSEEN_OK=True, COUNT_ONLY=True, ONE_WIDTH=True)
    return chars


def rivals(chars):
    """{character: the characters it could be taken for}: those that differ from it in one part, the closest first, at most 24."""
    import collections
    has = collections.defaultdict(set); key = {c: frozenset(k for k, _ in ps) for c, (_, ps) in chars.items()}
    for c, ks in key.items():
        for k in ks:
            has[k].add(c)

    def near(c):
        score = collections.Counter()
        for k in sorted(key[c]):
            for d in has[k]:
                score[d] += 1 / len(has[k]) ** 0.5
        return [c] + [d for d, _ in sorted(((d, 2 * v - 0.2 * len(key[d] ^ key[c])) for d, v in score.items() if d != c), key=lambda x: (-x[1], x[0]))[:23]]
    return near


def coded(codec, lead, trail):
    return {c for a in lead for b in trail for c in [bytes([a, b]).decode(codec, "ignore")] if len(c) == 1 and ord(c) >= 0x3400}


def sets():
    """The characters of each font: the everyday ones first."""
    T = range(0xA1, 0xFF); first = coded("gb2312", range(0xB0, 0xD8), T) | coded("euc_jp", range(0xB0, 0xD0), T)
    second = (coded("gb2312", range(0xD8, 0xF8), T) | coded("euc_jp", range(0xD0, 0xF5), T) | set(sorted(coded("big5", range(0xA4, 0xC7), [*range(0x40, 0x7F), *T])))) - first
    rest = sorted({chr(u) for u in range(0x4E00, 0xA000)} - first - second); half = len(rest) // 2
    has = lambda *spans: {chr(u) for a, b in spans for u in range(a, b + 1) if unicodedata.category(chr(u)) != "Cn"}
    return {"1": first, "2": second, "3": set(rest[:half]), "4": set(rest[half:]), "5": has((0x3400, 0x4DBF)), "signs": has((0x2E80, 0x2FD5), (0x31C0, 0x31E5), (0xF900, 0xFAFF))}


def checks(n, chars, words):
    """The settings of tools/qa_script.py for font n: `words` are lines of real text in these characters."""
    return dict(code="Hani", ocr="chi_sim" if n == 1 else None, letters=list(chars), wanted=sets()[str(n)], ref="口", joined=False, marks=[], rivals=rivals(chars), room=(-260, 1010), words="tesseract:chi_sim" if n == 1 else words,
                trusted=["npm/noto-sans-cjk-sc", "npm/noto-sans-cjk-jp", "npm/wqy-microhei"], pointed=words)
