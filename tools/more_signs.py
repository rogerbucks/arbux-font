"""Signs that Unicode added late, or that were still missing: currency, small forms, the replacement character, shapes and arrows.

Line signs that need no letters are in tools/signs/extra_lines.txt. Imported in glyphs.py after more_drawn.py.
"""
import math
import extras
from accents import _bounds, _shift, name_of
from glyphs import S, Dot, clear, pr
from more_alphabets import PLAIN, drawn, math_letter, params, lean, _leanarea
from more_arrows import _x, ar, block, hp, hw, mir, solid
from more_drawn import calm
from more_enclosed import _dashes, black, in_square, line, outlined, size
from more_fullwidth import BY_CODE, SIDE, wide
from more_letters import B, rev, turn
from more_maths import OR, r_
from more_shapes import C, D, H, L, at, dia, dsc, half, inside, out, poly, rect, ring_, shape, sq, union
from more_symbols import CAP, CAP_CUT, _hooked, add, gap, gapb, head, mk, rot, shaft, tick
from more_technical import at_mid
from solid import SAME, Area, disc, ink, soft
from symbols import arc, circle, xform

middle = lambda st: (lambda b: (b[0] + b[2]) / 2)(_bounds(st))


def struck(name, *heights, reach=0.10, fn=None):
    """A letter with level bars through it, at these parts of its height."""
    def draw(P):
        st = fn(P) if fn else B(name, P); a, _, b, _ = _bounds(st); e = P.nw * reach + P.w
        return st + [S(a - e, P.cap * y).L(b + e, P.cap * y) for y in heights]
    return draw


# ================================================================ currency and Roman signs
add(0x0E3F, lambda P: (lambda st, x: st + [S(x, P.cap + P.cap * 0.12).L(x, -P.cap * 0.12)])(B("B", P), P.capw * 0.40), "S", "R", cap=CAP_CUT)


def _dirham(P):
    st = B("D", P); a, _, b, _ = _bounds(st); e = P.nw * 0.22 + P.w; g = max(gapb(P), P.cap * 0.20) / 2; q = P.cap * 0.07
    return st + [S(a - e, y + q).C(a - e, y + q * 0.3, a - e * 0.75, y, a - e * 0.3, y).L(b + e * 0.3, y).C(b + e * 0.75, y, b + e, y - q * 0.3, b + e, y - q) for y in (P.cap / 2 + g, P.cap / 2 - g)]


add(0x20C3, _dirham, cap=CAP_CUT)
_back_s = lambda P: rev(B("S", P))
add(0x10193, _back_s, "O", "O"); add(0x10194, struck(None, 0.5, fn=_back_s), cap=CAP_CUT)
add(0x10196, struck("X", 0.5, reach=0.02), cap=CAP_CUT); add(0x10197, struck("V", 0.5, reach=0.02), cap=CAP_CUT); add(0x10199, struck("H", 0.5, reach=0.14), cap=CAP)


def _sestertius(P):
    h, s = B("H", P), B("S", P); d = _bounds(h)[2] + P.W + clear(P) * 1.1 - _bounds(s)[0]
    return h + _shift(s, d) + [S(-P.nw * 0.14 - P.w, P.cap / 2).L(_bounds(s)[2] + P.nw * 0.12 + P.w, P.cap / 2)]


add(0x10198, _sestertius, cap=CAP_CUT)
shape(0x1019C, lambda: poly([(-250, 60), (-60, 130), (20, -160), (-140, -320)]).rot(-14, -100, 0).grow(8) + ink([S(-130, 210).L(270, -250)], 82) + poly([(-60, 210), (60, 330), (150, 250), (20, 120)]) + dsc(58).move(-200, 230) + ink([S(-200, 230).L(-60, 160)], 60))

# ================================================================ punctuation: brackets with a ring
def _ringed(side):
    def fn(P):
        t, b = P.cap * 1.06, P.desc * 0.62; m = (t + b) / 2; r = P.nw * 0.17; w = P.nw * 0.44
        st = [circle(0, m, r)] + [S(0, m + s * r).C(P.nw * 0.02, m + s * (t - b) * 0.26, w * 0.44, m + s * (t - b) * 0.40, w, m + s * (t - b) / 2) for s in (1, -1)]
        return st if side == "L" else rev(st)
    return fn


add(0x2E62, _ringed("L"), "O", "O", cap=CAP); add(0x2E63, _ringed("R"), "O", "O", cap=CAP)

# ================================================================ small forms: ordinary signs at seven tenths, in a full-width square
SMALL = 0.72


def small_form(src):
    def fn(P):
        st = src(P) if callable(src) else __import__("glyphs").G[BY_CODE[src]][1](P)[0]
        return [Dot(s.x, s.y, s.r / SMALL * 0.9) if isinstance(s, Dot) else s for s in xform(st, SMALL, SMALL, 0, P.cap * (1 - SMALL) * 0.5)]
    return fn


_dun = lambda P: [S(0, P.cap * 0.24).C(P.nw * 0.16, P.cap * 0.18, P.nw * 0.26, P.cap * 0.09, P.nw * 0.34, 0)]      # the comma that lists things in Chinese
for _uv, _ch in zip([*range(0xFE50, 0xFE53), *range(0xFE54, 0xFE67), *range(0xFE68, 0xFE6C)], ",、.;:?!—(){}〔〕#&*+-<>=\\$%@"):
    _src = _dun if _ch == "、" else {"〔": 0x2772, "〕": 0x2773}.get(_ch, ord(_ch))
    wide(_uv, small_form(_src), side={"、": 0.27, "〔": 0.73, "〕": 0.27, ";": 0.27, ":": 0.27}.get(_ch, SIDE.get(_ch, 0.5)), like=None if _ch == "、" else BY_CODE[_src])
    extras.WSCALE[name_of(_uv)] = extras.WSCALE.get(name_of(_uv), 1.0) * 0.80; extras.SYM_CAP.setdefault(name_of(_uv), CAP)

# ================================================================ replacement characters, control pictures
black(0xFFFD, lambda R: (lambda r: (dia(r).grow(6) - (lambda a: a.move(-(a.box[0] + a.box[2]) / 2, -(a.box[1] + a.box[3]) / 2))(ink(xform(B("question", R), 0.62, 0.62, 0, 0), 62))).move(r, R.cap / 2))(388))
_obj, _obj_mono = in_square(["O", "B", "J"], 0.46, frame=_dashes), in_square(["O", "B", "J"], 0.24, frame=_dashes)
outlined(0xFFFC, lambda P: (_obj_mono if getattr(P, "mono_room", None) else _obj)(P), 0.72)


def board(uv, cols, rows, w, h, first=0):
    """A checker board, black at the top left if first is 0."""
    shape(uv, lambda: union(rect((x - cols / 2) * w, (rows / 2 - y - 1) * h, (x - cols / 2 + 1) * w, (rows / 2 - y) * h) for x in range(cols) for y in range(rows) if (x + y) % 2 == first), look=SAME)


board(0x2427, 5, 5, 104, 104); board(0x2428, 5, 7, 104, 104, 1); board(0x2429, 4, 8, 150, 92)
for _i in range(1, 9):
    def _on_black(P, n=_i):
        """Figures in a white circle on a black square."""
        cy, r = size(P); h = r * 0.92 + 29; items = [["one", "two", "three", "four", "five", "six", "seven", "eight"][n - 1], "zero"]
        return (rect(0, cy - h, 2 * h, cy + h) - disc(h, cy, h - 14)) + ink(line(P, items, 0.52, 92, h, cy, 0.46), 62)
    black(0x3248 + _i - 1, _on_black)

# ================================================================ a letter: slanted long s with a small s
_low = __import__("more_dialect")._low_sharp
math_letter(0x1D6A6, ("text", "low_sharp", False, True), lambda R, weight=400: (lambda P: drawn("low_sharp", lean(_low(P), P.xh), P.W))(params(PLAIN[weight])), lambda P: (None, "O", "O"), redraw=True)

# ================================================================ circles, squares and other shapes
at_mid(0x1F1AE, lambda P: (lambda r: [circle(0, 0, r), S(-r, 0).L(r, 0), S(0, 0).L(0, -r)])(P.cap * 0.46), cap=CAP, w=0.85)
_rhomb = lambda x, y: [(-x - y / 2 * 0.7, -y), (x - y / 2 * 0.7, -y), (x + y / 2 * 0.7 + 60, y), (-x + y / 2 * 0.7 + 60, y)]
shape(0x1F7DA, lambda: dsc(C + 33) - rect(-28, -C + 6, 28, C - 6))
shape(0x1F7DB, lambda: ring_(C + 30, 44) + ring_(C - 66, 44) + dsc(82))
_bars = lambda r, *l, w=54: union(l_ & dsc(r) for l_ in l)
shape(0x1F7F1, lambda: ring_(w=58) + _bars(C, rect(-C, -27, C, 27), rect(-94, -C, -40, C), rect(40, -C, 94, C)))
shape(0x1F7F2, lambda: ring_(w=54) + ring_(130, 54) + _bars(C, rect(-C, 38, C, 88), rect(-C, -88, C, -38)))
shape(0x1F7F3, lambda: ring_() + (dsc(170) & half(135)))
shape(0x1F7F4, lambda: out(dsc(C) & half(0)), None, "O", "R"); shape(0x1F7F5, lambda: out(dsc(C) & half(180)), None, "R", "O")
_ln = lambda *p, w=54: ink([_poly(p)], w)


def _poly(p):
    s = S(*p[0])
    for q in p[1:]:
        s.L(*q)
    return s


_a, _b = 180, 90                                        # half side of the cube's face, and its depth
shape(0x1F7F6, lambda: out(sq(_a).move(-_b, _b), 50) + out(sq(_a).move(_b, -_b), 50) + union(_ln((x * _a - _b, y * _a + _b), (x * _a + _b, y * _a - _b), w=50) for x in (-1, 1) for y in (-1, 1)))
shape(0x1F7F7, lambda: out(sq(_a).move(-_b, -_b), 50) + _ln((-_a - _b, _a - _b), (-_a + _b, _a + _b), (_a + _b, _a + _b), (_a + _b, -_a + _b), (_a - _b, -_a - _b), w=50) + _ln((_a - _b, _a - _b), (_a + _b, _a + _b), w=50))
shape(0x1F7F8, lambda: out(rect(-240, -120, 240, 120)) + rect(-33, -120, 33, 120)); shape(0x1F7F9, lambda: out(rect(-120, -240, 120, 240)) + rect(-120, -33, 120, 33))
shape(0x1F7FA, lambda: out(sq(H)) + rect(-H, -30, H, 30) + rect(-30, -H, 30, 0)); shape(0x1F7FB, lambda: out(sq(H)) + rect(-H, -30, H, 30) + rect(-30, 0, 30, H)); shape(0x1F7FC, lambda: out(sq(H)) + rect(-H, -30, H, 30) + rect(-30, -H, 30, H))
shape(0x1F7FD, lambda: out(poly([(-290, 130), (-290, -130), (290, -130)]))); shape(0x1F7FE, lambda: out(poly([(290, 130), (290, -130), (-290, -130)])))
shape(0x1F7FF, lambda: out(poly([(-290, -160), (90, -160), (290, 160), (-90, 160)])))

# ---------------------------------------------------------------- crosses in circles, half circles with dots, hooks
_petal = lambda: inside(S(36, 36).C(34, 130, 80, 206, 142, 214).C(172, 196, 196, 172, 214, 142).C(206, 80, 130, 34, 36, 36))


def _formee(dots):
    """A cross with arms that widen, in a black disc; the white parts between the arms hold dots."""
    a = dsc(C + 33) - union(_petal().rot(90 * k) for k in range(4))
    return a + union(dsc(41).move(*at(196, 45 + 90 * k)) for k in dots)


shape(0x1F900, lambda: _formee((0, 1, 2, 3))); shape(0x1F901, lambda: _formee((0, 1))); shape(0x1F902, lambda: _formee(()))
for _uv, _d in ((0x1F903, ((0.30, 0.34), (0.98, 0.34), (0.30, -0.34), (0.98, -0.34))), (0x1F904, ((0.28, 0.42), (0.28, -0.42), (0.90, 0))), (0x1F905, ((0.52, 0.36), (0.52, -0.36))), (0x1F906, ((0.66, 0),)), (0x1F907, ())):
    at_mid(_uv, lambda P, d=_d: (lambda r: [arc(r, 0, r, r, 90, 270)] + [Dot(r * x + P.nw * 0.10, r * y, min(min(pr(P), 60), 74)) for x, y in d])(P.cap * 0.44), cap=CAP, w=0.85)


def _hook(notch, dot):
    def fn(P):
        a = P.nw * 0.44; h = P.cap
        st = [S(-a, h * 0.56).C(-a * 1.06, h * 1.10, a, h * 1.12, a, h * 0.66).C(a, h * 0.34, a * 0.2, h * 0.10, -a, P.w)]
        if notch:
            st.append(S(-a * 0.42, h * 0.30).L(a * 0.10, P.w * 0.6))
        if dot:
            st.append(Dot(-a * 0.02, h * 0.63, min(pr(P), 64)))
        return st
    return fn


for _i in range(4):
    add(0x1F908 + _i, _hook(_i & 1, _i & 2), cap=CAP_CUT)

# ================================================================ arrows
solid(0x1F8B2, lambda Q=None: ink([S(-150, -150).C(-300, -150, -300, 70, -150, 70).L(250, 70), S(90, 230).L(250, 70).L(90, -90)], 84))
solid(0x1F8B3, lambda Q=None: block(150, 420, 230, 420)().rot(-90).move(0, 90) + rect(-240, -280, 240, -200))
for _i, _deg in enumerate((180, 90, 0, -90)):
    shape(0x1F8B4 + _i, lambda d=_deg: sq(H + 33) - (ink([_poly([(-300, 0), (150, 0)]), _poly([(10, 165), (175, 0), (10, -165)])], 72)).rot(d))
for _uv, _deg in ((0x1F8B8, 135), (0x1F8B9, 45), (0x1F8BA, -45), (0x1F8BB, -135)):
    at_mid(_uv, lambda P, d=_deg: rot([shaft(P, -1.1, 1.1), tick(P, -1.1, 0.26)] + head(P, 1.1), d), cap=CAP)


def _branch(P):
    """An arrow down with a smaller one leaving to the right."""
    h = P.nw * 0.86
    return rot([shaft(P, -1.35, 1.35)] + head(P, 1.35, 0.24), -90) + [S(0, h * 0.28).L(h * 0.72, h * 0.28)] + _shift(head(P, 0, 0.20), h * 0.72, h * 0.28)


at_mid(0x1F8C1, _branch, cap=CAP_CUT); at_mid(0x1F8C0, lambda P: mir(_branch(P)), cap=CAP_CUT)
LONG = 1.5
_two = lambda a, b: (lambda P: (lambda y: _shift(a(P), 0, y) + _shift(b(P), 0, -y))(max(P.xh * 0.17, gapb(P) * 0.62)))
_har = lambda r, side, k: (lambda P: (lambda st: st if r else mir(st))([shaft(P, -k, k)] + head(P, k, 0.28, side=side)))
at_mid(0x1F8D0, _two(lambda P: ar(P, LONG), lambda P: rot(ar(P, LONG), 180)), busy=True)
for _uv, _p, _q in ((0x1F8D1, (1, 1, LONG), (0, -1, LONG)), (0x1F8D2, (1, 1, LONG), (0, -1, 0.75)), (0x1F8D3, (1, 1, 0.75), (0, -1, LONG)), (0x1F8D4, (0, 1, LONG), (1, -1, 0.75)), (0x1F8D5, (0, 1, 0.75), (1, -1, LONG))):
    at_mid(_uv, _two(_har(*_p), _har(*_q)), busy=True)
_far = lambda P: [shaft(P, -LONG, LONG)] + head(P, LONG)
at_mid(0x1F8D6, lambda P: _far(P) + _x(P.nw * 0.32), cap=CAP_CUT)
at_mid(0x1F8D7, lambda P: _far(P) + [S(x - P.nw * 0.16, -P.nw * 0.38).L(x + P.nw * 0.16, P.nw * 0.38) for x in (-gapb(P) * 0.62, gapb(P) * 0.62)], cap=CAP_CUT)
at_mid(0x1F8D8, lambda P: _far(P) + rot(head(P, LONG), 180) + [(lambda r: S(0, 0).C(-r * 1.4, -r * 1.6, -r * 1.1, -r * 2.9, 0, -r * 2.9).C(r * 1.1, -r * 2.9, r * 1.4, -r * 1.6, 0, 0))(P.nw * 0.30)], cap=CAP_CUT)

# ================================================================ Leibniz: boxes that hold a letter; the sixteen geomantic figures
def _boxed(ch, left, right):
    def fn(P):
        st = B(ch, P); k = 0.76; st = xform(st, k, k, 0, 0); a, b, c, d = _bounds(st); e = P.W + clear(P) * 0.9; t = d + P.W + clear(P) * 0.7
        lo = min(b, P.w)
        return st + [S(a - e, lo if left else t - P.xh * 0.42).L(a - e, t).L(c + e, t).L(c + e, lo if right else t - P.xh * 0.42)]
    return fn


add(0x1DB02, _boxed("s", 1, 1), cap=CAP_CUT); add(0x1DB05, _boxed("p", 1, 0), cap=CAP_CUT); add(0x1DB06, _boxed("p", 0, 1), cap=CAP_CUT)


def geomantic(rows):
    def fn(P):
        r = min(pr(P), 78) * 0.98 * calm(P); d = P.nw * 0.27; ys = [P.cap - r - (P.cap - 2 * r) * i / 3 for i in range(4)]
        return [Dot(x, y, r) for n, y in zip(rows, ys) for x in ((0,) if n == 1 else (-d, d))]
    return fn


for _i in range(16):
    add(0x1CEE0 + _i, geomantic([1 if _i >> k & 1 else 2 for k in (3, 2, 1, 0)]), "S", "S")
