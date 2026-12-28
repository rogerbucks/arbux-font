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


def places(texts):
    """[(part, where it stands)] from part:x,y,width,height as written in the layout files."""
    return [(k, tuple(int(v) / d for v, d in zip(m.split(","), (10, 10, 1000, 1000)))) for k, m in (p.split(":") for p in texts)]


def countries(n):
    """[(character, countries, [(part, where it stands)])] of tools/han/countries_<n>.txt: the forms that differ from the one in the layout, which is the form of China."""
    f = f"{HERE}/countries_{n}.txt"
    return [(c, who, places(ps)) for line in (open(f, encoding="utf8") if os.path.exists(f) else ()) if line[0] != "#" for c, who, *ps in [line.split()]]


def layout(n):
    """{character: (what it is made of, [(part, where it stands)])} of tools/han/layout_<n>.txt."""
    out = {}
    for line in open(f"{HERE}/layout_{n}.txt", encoding="utf8"):
        if line[0] != "#":
            c, made, *ps = line.split(); out[c] = made, places(ps)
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
    edge = 2.6 + 0.046 * P.W; big = 1.025                  # a little larger than measured: round ends look shorter than the cut ends of the published fonts
    if hi - lo < 20:
        return None
    a, b = max(50 + (lo - 50) * big, edge), min(50 + (hi - 50) * big, 100 - edge)
    k = (b - a) / (hi - lo); return a - k * lo, 50 - 50 * big, a + k * (100 - lo), 50 + 50 * big


def corners(texts):
    """A straight stroke and another one that share an end become one stroke with a corner, which has no seam."""
    out = list(texts); at = lambda p: tuple(float(v) for v in p.split(",")); near = lambda p, q: abs(p[0] - q[0]) + abs(p[1] - q[1]) < 1.6
    point = lambda w: "," in w and not w[0].isalpha()
    for i in range(len(out)):
        for j in range(len(out)):
            a, b = (out[i] or "").split(), (out[j] or "").split()
            if i == j or len(a) != 2 or len(b) < 2 or not all(map(point, (*a, b[0], b[-1]))) or b[-1] == "z":
                continue
            if max(abs(u - v) for u, v in zip(at(a[0]), at(a[1]))) < 6:
                continue
            for x, y in (a, a[::-1]):                          # y is the shared end
                if near(at(y), at(b[0])):
                    out[i], out[j] = None, " ".join((x, *b)); break
                if near(at(y), at(b[-1])):
                    out[i], out[j] = None, " ".join((*b, x)); break
            if out[i] is None:
                break
    return [t for t in out if t]


def joined(texts):
    """Strokes that start or end on another one, moved to end just inside its middle line, so that no corner pokes out on the far side. The same at every weight."""
    import numpy as np
    from square import strokes, _sample
    texts = corners(texts); out = list(texts); lines = []
    for t in texts:
        v = [_sample(s, 24) for s in strokes(t, lambda x, y: (x * 10, y * 10)) if hasattr(s, "p")]
        lines.append(np.array(v[0])[:, :2] / 10 if v and len(v[0]) > 1 else None)
    for i, t in enumerate(texts):
        w = t.split(); P = lines[i]
        if P is None or "," not in w[0] or w[-1] == "z" or len(P) < 3:
            continue
        long = np.hypot(*np.diff(P, axis=0).T).sum()
        for end in (0, -1):
            e = P[end]; d = e - P[1 if end == 0 else -2]; d = d / (np.hypot(*d) or 1); hit = []
            for j, Q in enumerate(lines):
                if j == i or Q is None:
                    continue
                a, b = Q[:-1], Q[1:] - Q[:-1]; den = d[0] * b[:, 1] - d[1] * b[:, 0]; size = np.maximum(np.hypot(b[:, 0], b[:, 1]), 1e-6); ok = np.abs(den) > 0.3 * size; den = np.where(ok, den, 1); c = a - e
                far = (c[:, 0] * b[:, 1] - c[:, 1] * b[:, 0]) / den; at = (c[:, 0] * d[1] - c[:, 1] * d[0]) / den
                for k in np.flatnonzero(ok & (at >= 0) & (at <= 1) & (far > -min(4.2, 0.3 * long)) & (far < min(9, 3.6 + 0.12 * max(0, long - 15))) & (np.abs(far * den) < 4.6 * size)):
                    x = a[k] + at[k] * b[k]
                    if min(np.hypot(*(x - Q[0])), np.hypot(*(x - Q[-1]))) > 4:
                        hit.append(far[k])
            if hit:
                x, y = e + d * (min(hit) - 0.8); w[end] = f"{x:.1f},{y:.1f}"
        out[i] = " ".join(w)
    return out


LANGUAGES = dict(J=("JAN",), K=("KOR",), T=("ZHT", "ZHH"))              # OpenType's names. Hong Kong gets the forms of Taiwan


def local(abroad, codes):
    """The font rule that follows the language of the text: Japanese text gets the Japanese form, and so on. Text of no known language, and mainland Chinese, keeps the form of China."""
    if not abroad:
        return ""
    rows = "".join(f" language {lang};\n" + "".join(f"  sub {codes[c]} by {g};\n" for g, (c, whos, _) in abroad.items() if who in whos) for who, langs in LANGUAGES.items() if any(who in w for _, w, _ in abroad.values()) for lang in langs)
    return f"feature locl {{\n script hani;\n{rows}}} locl;\n"


def fill(module, n, light=1.0):
    """Gives a script module its letters, descriptions and settings for the checks."""
    from square import letter, ADVANCE
    parts, _ = load_parts(); chars = layout(n)

    def one(c, ps):
        text = "; ".join(joined([moved(s, m) for k, m in ps for s in parts[k]]))
        x = [float(a) for a, _ in NUM.findall(text)]; lo, hi = min(x), max(x)
        fine = n != "signs" and n > 5 and (text.count(";") > 46 or c in "𰻞𰻝")           # the most crowded characters: finer lines, or its gaps close
        return lambda P: (letter(P, [(text, clear(P, lo, hi))], (28 + 0.09 * P.W) / P.W if fine else light, 1 if fine else 0.6, even=True), {})
    codes = {c: f"uni{ord(c):04X}" if ord(c) < 0x10000 else f"u{ord(c):05X}" for c in chars}; abroad = {f"{codes[c]}.{who.lower()}": (c, who, ps) for c, who, ps in countries(n)}
    module.update(LETTERS={**{codes[c]: (ord(c), one(c, ps)) for c, (_, ps) in chars.items()}, **{g: (None, one(c, ps)) for g, (c, _, ps) in abroad.items()}}, FEATURES=local(abroad, codes), VERTICAL=True, MARKS={}, COMPOSED={}, SIDES={}, KERNED=[],
                  METRICS=(1000, -250), WORDS={ord(c): words(made) for c, (made, _) in chars.items()}, height=lambda P: P.cap, anchors=lambda *a: {}, advance=lambda n: ADVANCE, UNSEEN_OK=True, COUNT_ONLY=True, ONE_WIDTH=True, FOLD=True)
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
    span = lambda *spans: [chr(u) for a, b in spans for u in range(a, b + 1)]            # by number: these blocks have no gaps, and the newest are not in every copy of the Unicode data
    ext_b = span((0x20000, 0x2A6DF)); rare = {str(6 + i): set(ext_b[i * 8544:(i + 1) * 8544]) for i in range(5)}
    rare |= {"11": set(span((0x2A700, 0x2B73F), (0x2B740, 0x2B81E), (0x2B820, 0x2CEAD))), "12": set(span((0x2CEB0, 0x2EBE0), (0x2EBF0, 0x2EE5D), (0x2F800, 0x2FA1D))),
             "13": set(span((0x30000, 0x3134A), (0x31350, 0x323AF))), "14": set(span((0x323B0, 0x33479)))}
    return {**rare, "1": first, "2": second, "3": set(rest[:half]), "4": set(rest[half:]), "5": has((0x3400, 0x4DBF)), "signs": has((0x2E80, 0x2FD5), (0x31C0, 0x31E5), (0xF900, 0xFAFF))}


def checks(n, chars, words):
    """The settings of tools/qa_script.py for font n: `words` are lines of real text in these characters."""
    return dict(code="Hani", ocr="chi_sim" if n == 1 else None, letters=list(chars), wanted=sets()[str(n)], ref="口", joined=False, marks=[], rivals=rivals(chars), room=(-260, 1010), words="tesseract:chi_sim" if n == 1 else words,
                trusted=["npm/noto-sans-cjk-sc", "npm/noto-sans-cjk-jp", "npm/wqy-microhei"], pointed=words, strokes=True, charts=n > 5)
