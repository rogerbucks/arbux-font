"""Arabic: dots, small signs, digits, and a word builder that joins our own letters at any size.

A sign function takes K and returns strokes with the middle at x = 0. put() stands a sign on a height, or hangs it from one.
"""
from glyphs import P
from skeleton import S, Dot, ring
from accents import _shift
from script_parts import scaled
from arabic_shapes import K, SHAPES, hamza_at, light, alef_after_lam, lam_before_alef

SIGNS = {}


def ink(k, st):
    """x0, y0, x1, y1 of the ink, near enough: the centre lines grown by half the stroke."""
    out = []
    for s in st:
        if isinstance(s, Dot):
            out.append((s.x - s.r, s.y - s.r, s.x + s.r, s.y + s.r))
        else:
            b = s.p.computeTightBounds(); h = k.P.w * s.wf; out.append((b.left() - h, b.top() - h, b.right() + h, b.bottom() + h))
    return min(o[0] for o in out), min(o[1] for o in out), max(o[2] for o in out), max(o[3] for o in out)


def put(k, st, x, y, up=True):
    """Move strokes so that they stand on y (up) or hang from it."""
    b = ink(k, st)
    return _shift(st, x, y - (b[1] if up else b[3]))


def centred(k, st):
    b = ink(k, st)
    return _shift(st, -(b[0] + b[2]) / 2, 0)


def sign(name):
    def deco(fn):
        SIGNS[name] = fn
        return fn
    return deco


def thin(k, st, f=1.0):
    for s in st:
        if not isinstance(s, Dot):
            s.wf = min(1.0, sw(k) * f / k.P.W)
    return st


def sw(k): return 50 + 0.42 * (k.P.W - 72)                 # stroke of small signs: 50 at Regular, 74 at ExtraBold
def dot_r(k): return (47 + 0.28 * (k.P.W - 72)) * k.dots
def pitch(k): return 2 * dot_r(k) + 42 * k.dots - (0.16 if k.dots == 1 else 0.04) * (k.P.W - 72)


def dots(k, pts):
    d = pitch(k); return [Dot(x * d, y * d, dot_r(k)) for x, y in pts]


for _n, _p in {"dot": [(0, 0)], "2 dots": [(-.5, 0), (.5, 0)], "2 dots upright": [(0, 0), (0, 1)], "3 dots": [(-.5, 0), (.5, 0), (0, .87)], "3 dots down": [(-.5, 0), (.5, 0), (0, -.87)],
               "3 dots level": [(-1, 0), (0, 0), (1, 0)], "4 dots": [(-.5, 0), (.5, 0), (-.5, 1), (.5, 1)]}.items():
    SIGNS[_n] = lambda k, p=_p: dots(k, p)


def e(k): return k.P.xh * 0.01 * (1 + k.more / 300)        # small unit for signs: about 5.6


@sign("hamza")
def s_hamza(k): return thin(k, hamza_at(k, 0, 0, 27 * e(k) + 0.25 * k.more))


@sign("wavy hamza")
def s_wavy(k):
    m = 27 * e(k) + 0.25 * k.more; c = hamza_at(k, 0, 0, m)[0]; a = m * 0.42
    return thin(k, [c, S(a * 0.95, m * 0.36).C(a * 0.2, m * 0.10, -a * 0.6, m * 0.02, -a * 1.2, m * 0.16).C(-a * 1.7, m * 0.28, -a * 2.2, m * 0.22, -a * 2.6, m * 0.02)])


def wave(k, a, h):
    return S(-a, 0).C(-a * 0.7, h, -a * 0.35, h, 0, h * 0.5).C(a * 0.35, 0, a * 0.7, 0, a, h)


@sign("madda")
def s_madda(k): return thin(k, [wave(k, k.u * 0.36, 11 * e(k))])


@sign("ring")
def s_ring(k): r = 11 * e(k) + 0.22 * k.more; return thin(k, [ring(0, r, r, r)])


@sign("small v")
def s_v(k): a = 15 * e(k) + 0.2 * k.more; return thin(k, [S(-a, a * 1.5).L(0, 0).L(a, a * 1.5)])


@sign("small v turned")
def s_vt(k): a = 15 * k.dots * e(k) + 0.2 * k.more; return thin(k, [S(-a, 0).L(0, a * 1.5).L(a, 0)])


@sign("damma")
def s_damma(k):
    r = 9.5 * e(k) + 0.22 * k.more; y = 26 * e(k)
    return thin(k, [ring(0, y, r, r), S(r, y).C(r, y - 10 * e(k), r * 0.2, y - 22 * e(k), -r * 1.7, y - 24 * e(k))])


@sign("small alef")
def s_alef(k): return thin(k, [S(0, 0).L(0, 32 * e(k))])


@sign("wasla")
def s_wasla(k):
    r = 9 * e(k) + 0.2 * k.more; x = r * 0.9
    return thin(k, [ring(x, r, r, r), S(x, 0).L(-r * 1.2, 0).C(-r * 2.0, 0, -r * 2.2, r * 0.4, -r * 2.4, r * 1.0)])


def bar(k, a=None, rise=None):
    a = k.u * 0.22 if a is None else a; rise = 9 * e(k) if rise is None else rise
    return S(-a, 0).L(a, rise)


@sign("fatha")
def s_fatha(k): return thin(k, [bar(k)])


@sign("small tah")
def s_tah(k): return small(k, "\u0637", 0.42 * k.dots)


@sign("small meem")
def s_meem(k): return small(k, "\u0645", 0.50)


@sign("small noon")
def s_noon(k): return small(k, "\u0646", 0.42)


@sign("small teh")
def s_teh(k): return small(k, "\u062A", 0.36)


# ---------------------------------------------------------------- digits
def digit(k, name, h=None):
    """Arabic digits, h high, standing on the line, middle at x = 0. p: the Persian and Urdu shape."""
    b = k.b; t = (k.P.cap * 0.88 if h is None else h) - k.w; h = t - b; q = k.u * 0.74 + k.more * 0.35; y = lambda f: b + h * f; x = lambda f: q * (f - 0.5)
    if name == "0":
        r = 62 + 0.36 * k.more; return [Dot(0, b + h * 0.36, r)]
    if name == "1":
        return [S(x(0.36), t).C(x(0.52), y(0.72), x(0.60), y(0.40), x(0.60), b)]
    if name in "23":
        st = [S(x(0.0), t).C(x(0.16), y(0.70), x(0.24), y(0.40), x(0.24), b)]
        if name == "2":
            return st + [S(x(0.07), y(0.80)).C(x(0.24), y(0.56), x(0.96), y(0.50), x(0.96), t)]
        return st + [S(x(0.06), y(0.82)).C(x(0.14), y(0.58), x(0.56), y(0.52), x(0.56), t * 0.97), S(x(0.56), t * 0.97).C(x(0.58), y(0.54), x(1.06), y(0.54), x(1.06), t)]
    if name == "4":
        return [S(x(0.86), t).C(x(0.40), y(0.98), x(0.12), y(0.88), x(0.12), y(0.74)).C(x(0.12), y(0.62), x(0.40), y(0.56), x(0.70), y(0.55)), S(x(0.70), y(0.55)).C(x(0.30), y(0.50), x(0.02), y(0.38), x(0.02), y(0.22)).C(x(0.02), y(0.04), x(0.40), b, x(0.92), b)]
    if name == "5":
        s = S(x(0.44), t).C(x(0.20), y(0.84), x(0.02), y(0.60), x(0.02), y(0.36)).C(x(0.02), y(0.12), x(0.24), b, x(0.50), b)
        return [s.C(x(0.78), b, x(0.98), y(0.12), x(0.98), y(0.38)).C(x(0.98), y(0.66), x(0.74), y(0.88), x(0.44), t)]
    if name == "6":
        return [S(x(0.04), t).C(x(0.06), y(0.78), x(0.24), y(0.74), x(0.42), y(0.76)).C(x(0.58), y(0.78), x(0.70), y(0.82), x(0.76), y(0.94)), S(x(0.76), y(0.94)).C(x(0.74), y(0.60), x(0.80), y(0.30), x(0.92), b)]
    if name in "78":
        f = (lambda v: v) if name == "7" else (lambda v: 1 - v)
        return [S(x(0.0), y(f(1))).C(x(0.22), y(f(0.72)), x(0.42), y(f(0.40)), x(0.50), y(f(0))).C(x(0.58), y(f(0.40)), x(0.78), y(f(0.72)), x(1.0), y(f(1)))]
    if name == "9":
        r = q * 0.33; cy = t - r
        return [ring(x(0.36), cy, r, r), S(x(0.36) + r, cy).C(x(0.36) + r, y(0.40), x(0.76), y(0.18), x(0.88), b)]
    if name == "p4":
        return [S(x(0.02), t).C(x(0.18), y(0.70), x(0.26), y(0.40), x(0.26), b), S(x(0.96), t).C(x(0.62), y(1.0), x(0.52), y(0.92), x(0.52), y(0.82)).C(x(0.52), y(0.72), x(0.64), y(0.68), x(0.96), y(0.68)), S(x(0.96), y(0.68)).C(x(0.66), y(0.62), x(0.30), y(0.60), x(0.14), y(0.72))]
    if name == "p5":
        s = S(x(0.50), t).C(x(0.22), y(0.82), x(-0.02), y(0.52), x(-0.02), y(0.24)).C(x(-0.02), y(0.06), x(0.10), b, x(0.24), b).C(x(0.40), b, x(0.50), y(0.10), x(0.50), y(0.26))
        return [s, S(x(0.50), y(0.26)).C(x(0.50), y(0.10), x(0.60), b, x(0.76), b).C(x(0.90), b, x(1.02), y(0.06), x(1.02), y(0.24)).C(x(1.02), y(0.52), x(0.78), y(0.82), x(0.50), t)]
    if name == "p6":
        return [S(x(0.90), t).C(x(0.34), y(1.02), x(0.10), y(0.88), x(0.10), y(0.70)).C(x(0.10), y(0.52), x(0.44), y(0.48), x(0.94), y(0.52)), S(x(0.94), y(0.52)).C(x(0.62), y(0.40), x(0.30), y(0.22), x(0.14), b)]
    raise KeyError(name)


@sign("digit two")
def s_two(k): return tiny(k, "2")


@sign("digit three")
def s_three(k): return tiny(k, "3")


@sign("digit four")
def s_four(k): return tiny(k, "p4")


def tiny(k, name, f=0.42):
    f *= k.dots
    q = K(P(**dict(k.P.__dict__, W=min(128, sw(k) / f)))); st = scaled(digit(q, name), f, 0, 0)
    return thin(k, st)


# ---------------------------------------------------------------- words
LETTER = {}                                                # code point: (shape, signs text), filled by script_arabic.py
JOINS = {}                                                 # shape: both, right or none


def letter(k, u, r, l, lig=False):
    """One letter in one form with its signs: (G, strokes). lig: the pair lam and alef."""
    from description import signs
    shape, text = LETTER[u]; form = "middle" if r and l else "end" if r else "start" if l else "alone"; todo = signs(text, form); A = k.A
    if shape == "alef" and any(w == "a" for w, _ in todo):
        k.A = A * 0.90                                      # room for the sign on top
    inside = [n for w, n in todo if w == "i"] if not l else []; D, DD = k.D, k.DD; air = k.P.xh * 0.095; under = k.W + air * 0.75
    if inside:                                              # the bowl opens as far as what stands in it needs
        k.dots = 0.86 if len(inside) == 1 and inside[0] in ("dot", "2 dots") else 0.76
        tall = sum((lambda b: b[3] - b[1])(ink(k, SIGNS[n](k))) + air * 0.75 for n in inside)
        top = 0 if shape == "waw" else -0.07 * k.P.xh - 0.25 * k.more if r else k.P.xh * 0.62 - 1.6 * k.W; low = top - tall - under + k.w
        k.D, k.DD = min(D, low) if shape == "waw" else D, min(DD, low); gap = (top - k.w - (k.D if shape == "waw" else k.DD) - tall + air * 0.75) / 2
    g = (alef_after_lam(k) if shape == "alef" else lam_before_alef(k, r)) if lig else SHAPES[shape](k, r, l); k.A, k.D, k.DD = A, D, DD; st = list(g.st); iy = None
    air = k.P.xh * 0.105; x, y = g.at["above"]; up = y + k.w + air; xb, y = g.at["below"]; low = y - k.w - air
    for where, name in todo:
        if where == "on":
            from arabic_attached import attach
            st += attach(k, name, g, shape, r, l); continue
        if where == "side":
            q = SIGNS[name](k); b = ink(k, q); x1 = max(ink(k, st)[2], x) - (k.u * 0.10 if shape == "yeh" else 0); hi = up if shape != "alef" else k.A - (b[3] - b[1]) * 0.55
            st += put(k, q, x1 + (b[2] - b[0]) / 2 + air * (0.6 if shape == "alef" else -1.4), hi); continue
        q = SIGNS[name](k)
        if where == "i" and not l:
            iy = top - gap if iy is None else iy
            q = put(k, q, g.at["inside"][0], iy, False); iy = ink(k, q)[1] - air * 0.75; st += q; continue
        if where == "a":
            q = put(k, q, x, up); up = ink(k, q)[3] + air * 0.8
        else:
            q = put(k, q, xb, low, False); low = ink(k, q)[1] - air * 0.8
        st += q
    k.dots = 1.0; b = ink(k, st); m = air * 0.55; near = [i for i in (ink(k, [s]) for s in st) if i[0] < x + k.u * 0.2 and i[2] > x - k.u * 0.2]; g.top = (x, max([i[3] for i in near] or [b[3]]) + m); g.bot = (xb, min(b[1], 0) - m)
    return g, st


VOWELS = {}                                                # code point: (top or bot, drawing), filled by script_arabic.py
ZWJ, STRETCH = 0x200D, 0x640


def word(k, text, air=0.55, edges=False, space=0.45):
    """Letters joined into one word, right to left, on the line: strokes with the right edge at x = 0. A joiner at either end leaves
    that end open; edges=True also gives the x of both ends, None where the end is not joined."""
    T = []                                                  # [code, its vowel marks]
    for u in map(ord, text):
        if u in VOWELS:
            T[-1][1].append(u)
        else:
            T.append([u, []])
    out, x, first, last = [], 0.0, None, None; gap = k.P.sb * air; n = len(T); links = (ZWJ, STRETCH)
    both = lambda i: 0 <= i < n and (T[i][0] in links or T[i][0] in LETTER and JOINS[LETTER[T[i][0]][0]] == "both")
    right = lambda i: 0 <= i < n and (T[i][0] in links or T[i][0] in LETTER and JOINS[LETTER[T[i][0]][0]] != "none")
    of = lambda i: LETTER.get(T[i][0], ("",))[0] if 0 <= i < n else ""
    for i, (u, vowels) in enumerate(T):
        if u == 0x20:
            x -= k.u * space; continue
        if u == ZWJ:
            first, last = (x, last) if i == 0 else (first, x); continue
        if u == STRETCH:
            w = k.u * 0.5; st = [S(x, k.b).L(x - w, k.b)]; top, bot = (x - w / 2, k.P.xh * 0.40), (x - w / 2, -k.P.xh * 0.1); x -= w
        else:
            r, l = both(i - 1) and right(i), both(i) and right(i + 1); lig = of(i) == "lam" and l and of(i + 1) == "alef" or of(i) == "alef" and r and of(i - 1) == "lam"
            g, st = letter(k, u, r, l, lig); a, _, b, _ = ink(k, st); x1 = g.xr if r else b + gap / 2; x0 = g.xl if l else a - gap / 2
            _shift(st, x - x1, 0); st = _dots(st, x - x1); top, bot = (g.top[0] + x - x1, g.top[1]), (g.bot[0] + x - x1, g.bot[1]); x -= x1 - x0
        for v in vowels:
            c, fn = VOWELS[v]; q = centred(k, fn(k)); q = put(k, q, *(top if c == "top" else bot), c == "top"); b = ink(k, q); st = st + q
            top, bot = ((top[0], b[3] + k.P.xh * 0.055), bot) if c == "top" else (top, (bot[0], b[1] - k.P.xh * 0.055))
        out += st
    return (out, last, first) if edges else out


def _dots(st, dx): return [Dot(s.x + dx, s.y, s.r) if isinstance(s, Dot) else s for s in st]


def small(k, text, f, t=None):
    """A small word: f its size, t the stroke it is drawn with. Middle at x = 0, standing on 0."""
    t = t or sw(k) * 0.94; q = K(P(**dict(k.P.__dict__, W=min(132, t / f)))); st = word(q, text)
    st = scaled(st, f, 0, 0)
    for s in st:
        if not isinstance(s, Dot):
            s.wf = min(1.0, t / k.P.W)
    b = ink(k, st)
    return _shift(st, -(b[0] + b[2]) / 2, -b[1])

